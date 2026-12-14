from pathlib import Path

from sqlalchemy import (
    Column, ForeignKey, ForeignKeyConstraint, Integer, String,
    UniqueConstraint, URL, create_engine, delete, event, func, select,
)
from sqlalchemy.orm import Session, declarative_base

from room import Room

Base = declarative_base()

# Ensure each room belongs to the same saved game
def room_reference(column):
    return ForeignKeyConstraint(
        ["session_id", column], ["rooms.session_id", "rooms.name"],
        ondelete="CASCADE",
    )

# Define the saved game columns
class SavedGame(Base):
    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True)
    current_room = Column(String, nullable=False)
    move_count = Column(Integer, nullable=False)
    status = Column(String, nullable=False)
    saved_at = Column(String, nullable=False, server_default=func.current_timestamp())

# Contains the room states and ensure they dont overlap
class SavedRoom(Base):
    __tablename__ = "rooms"

    session_id = Column(Integer, ForeignKey("sessions.id", ondelete="CASCADE"), primary_key=True)
    name = Column(String, primary_key=True)
    x = Column(Integer, nullable=False)
    y = Column(Integer, nullable=False)
    contains_mishka = Column(Integer, nullable=False)
    explored = Column(Integer, nullable=False)

    __table_args__ = (UniqueConstraint("session_id", "x", "y"),)

# Table for the room connections throughout the map
class RoomConnection(Base):
    __tablename__ = "connections"

    session_id = Column(Integer, primary_key=True)
    room_name = Column(String, primary_key=True)
    direction = Column(String, primary_key=True)
    next_room = Column(String, nullable=False)

    __table_args__ = (room_reference("room_name"), room_reference("next_room"))

# Table for the items, locations and states
class SavedItem(Base):
    __tablename__ = "items"

    session_id = Column(Integer, ForeignKey("sessions.id", ondelete="CASCADE"), primary_key=True)
    name = Column(String, primary_key=True)
    room_name = Column(String)
    inventory_order = Column(Integer)

    __table_args__ = (
        UniqueConstraint("session_id", "room_name"),
        UniqueConstraint("session_id", "inventory_order"),
        room_reference("room_name"),
    )

# SQLAlchemy controls the transactions and checks the foreign keys
def configure_connection(connection, record):
    connection.isolation_level = None
    connection.execute("PRAGMA foreign_keys = ON").close()

# Starts the transaction so that changes either will change everything or rolled back
def begin_transaction(connection):
    connection.exec_driver_sql("BEGIN")

# Sets the database connections, creates any missing tables and closes the connection
class Database:
    def __init__(self, path=None):
        if path is None:
            path = Path(__file__).with_name("mishka.db")

        self.engine = create_engine(URL.create("sqlite", database=str(path)))
        event.listen(self.engine, "connect", configure_connection)
        event.listen(self.engine, "begin", begin_transaction)

        try:
            Base.metadata.create_all(self.engine)
        except Exception:
            self.engine.dispose()
            raise

    def save_game(self, game):
        # Check the game values before changing saved data
        if game.status not in ("playing", "won", "lost"):
            raise ValueError("Invalid game status.")

        if type(game.move_count) != int or game.move_count < 0:
            raise ValueError("Move count must be a whole number of 0 or more.")

        if game.current_room not in game.rooms or game.current_room not in game.explored_rooms:
            raise ValueError("The current room must exist and be explored.")

        for name in game.explored_rooms:
            if name not in game.rooms:
                raise ValueError("An explored room does not exist.")

        if game.session_id is not None:
            if type(game.session_id) != int or game.session_id < 1:
                raise ValueError("Invalid saved-game ID.")

         # Save everything together or undo the changes if something fails
        with Session(self.engine) as session, session.begin():
            if game.session_id is None:
                saved = SavedGame()
            else:
                saved = session.get(SavedGame, game.session_id)
                if saved is None:
                    raise ValueError("Saved game not found.")

            # Save the progress and get the game's database ID
            saved.current_room = game.current_room
            saved.move_count = game.move_count
            saved.status = game.status
            saved.saved_at = func.current_timestamp()
            session.add(saved)
            session.flush()
            saved_id = saved.id

            # Replace this game's old items and rooms
            session.execute(
                delete(SavedItem).where(SavedItem.session_id == saved_id)
            )
            session.execute(
                delete(SavedRoom).where(SavedRoom.session_id == saved_id)
            )

            # Save each room position and if it was explored
            for name, room in game.rooms.items():
                session.add(SavedRoom(
                    session_id=saved_id,
                    name=name,
                    x=room.position[0],
                    y=room.position[1],
                    contains_mishka=int(room.contains_mishka),
                    explored=int(name in game.explored_rooms),
                ))
            session.flush()

            # Save the connections and items still in the rooms
            item_count = len(game.inventory)

            for name, room in game.rooms.items():
                for direction, next_room in room.exits.items():
                    if direction not in ("North", "South", "East", "West"):
                        raise ValueError("Invalid room direction.")

                    session.add(RoomConnection(
                        session_id=saved_id,
                        room_name=name,
                        direction=direction,
                        next_room=next_room,
                    ))

                if room.item is not None:
                    item_count += 1
                    session.add(SavedItem(
                        session_id=saved_id,
                        name=room.item,
                        room_name=name,
                    ))

            if item_count != 6:
                raise ValueError("The game must contain six items.")

            # Save collected items
            position = 0

            for item in game.inventory:
                session.add(SavedItem(
                    session_id=saved_id,
                    name=item,
                    inventory_order=position,
                ))
                position += 1

        # Set the game ID after saving
        game.session_id = saved_id
        return saved_id

    def list_saved_games(self):
        with Session(self.engine) as session:
            saved_games = session.scalars(
                select(SavedGame).order_by(
                    SavedGame.saved_at.desc(),
                    SavedGame.id.desc(),
                )
            ).all()

            games = []

            for saved in saved_games:
                games.append({
                    "id": saved.id,
                    "current_room": saved.current_room,
                    "move_count": saved.move_count,
                    "status": saved.status,
                    "saved_at": saved.saved_at,
                })

            return games

    # Load the saved game
    def load_game(self, game, saved_id):
        if type(saved_id) != int or saved_id < 1:
            raise ValueError("Invalid saved-game ID.")

        with Session(self.engine) as session:
            saved = session.get(SavedGame, saved_id)
            if saved is None:
                raise ValueError("Saved game not found.")

            # Get the rooms, connections and items
            room_rows = session.scalars(select(SavedRoom).filter_by(session_id=saved_id)).all()
            connections = session.scalars(select(RoomConnection).filter_by(session_id=saved_id)).all()
            items = session.scalars(
                select(SavedItem).filter_by(session_id=saved_id)
                .order_by(SavedItem.inventory_order)
            ).all()

            # Rebuild the rooms and explored locations
            rooms = {}
            explored = set()
            mishka_count = 0

            for row in room_rows:
                if (type(row.x) != int or type(row.y) != int
                        or row.contains_mishka not in (0, 1) or row.explored not in (0, 1)):
                    raise ValueError("Invalid room data.")

                rooms[row.name] = Room(
                    name=row.name, position=(row.x, row.y),
                    contains_mishka=bool(row.contains_mishka),
                )
                mishka_count += row.contains_mishka
                if row.explored == 1:
                    explored.add(row.name)

            if len(rooms) != 8 or mishka_count != 1 or "Entryway" not in rooms:
                raise ValueError("The saved map is incomplete.")

            # Restore the connections between rooms
            for row in connections:
                if (row.room_name not in rooms or row.next_room not in rooms
                        or row.direction not in ("North", "South", "East", "West")):
                    raise ValueError("Invalid room connection.")
                rooms[row.room_name].exits[row.direction] = row.next_room

            # Restore the items and inventory
            inventory = []
            if len(items) != 6:
                raise ValueError("The saved game must contain six items.")

            for row in items:
                if row.room_name is None:
                    if type(row.inventory_order) != int or row.inventory_order != len(inventory):
                        raise ValueError("Invalid inventory order.")
                    inventory.append(row.name)
                else:
                    if (row.room_name not in rooms or row.inventory_order is not None
                            or rooms[row.room_name].contains_mishka):
                        raise ValueError("Invalid item location.")
                    rooms[row.room_name].item = row.name

            if (saved.status not in ("playing", "won", "lost")
                    or type(saved.move_count) != int or saved.move_count < 0
                    or saved.current_room not in rooms or saved.current_room not in explored):
                raise ValueError("Invalid saved progress.")

            # Verify the saved game matches
            expected_status = "playing"
            if rooms[saved.current_room].contains_mishka:
                expected_status = "lost"
                if len(inventory) == 6:
                    expected_status = "won"
            if saved.status != expected_status:
                raise ValueError("The saved result does not match the game.")

        # Update the game after every check passes
        game.rooms = rooms
        game.current_room = saved.current_room
        game.inventory = inventory
        game.explored_rooms = explored
        game.move_count = saved.move_count
        game.status = saved.status
        game.session_id = saved_id

    # Get completed games and metrics
    def game_history(self):
        with Session(self.engine) as session:
            completed = session.scalars(
                select(SavedGame)
                .where(SavedGame.status.in_(("won", "lost")))
                .order_by(SavedGame.saved_at.desc(), SavedGame.id.desc())
            ).all()

            # Count the wins and average their move counts
            wins, average_moves = session.execute(
                select(func.count(SavedGame.id), func.avg(SavedGame.move_count))
                .where(SavedGame.status == "won")
            ).one()

            games = []
            for saved in completed:
                games.append({
                    "id": saved.id,
                    "status": saved.status,
                    "move_count": saved.move_count,
                    "saved_at": saved.saved_at,
                })

        # Calculate the win percentage
        total = len(games)
        win_rate = 0.0
        if total > 0:
            win_rate = round(wins / total * 100, 1)

        if average_moves is not None:
            average_moves = round(average_moves, 1)

        return {
            "games": games,
            "completed": total,
            "wins": wins,
            "losses": total - wins,
            "win_rate": win_rate,
            "average_winning_moves": average_moves,
        }

    def close(self):
        self.engine.dispose()
