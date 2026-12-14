from room import Room
from map_generator import generate_map


def build_rooms():
    entryway = Room(
        name="Entryway",
        position=(0, 0),
        exits={"North": "Dining Room", "East": "Bedroom"},
    )

    bedroom = Room(
        name="Bedroom",
        position=(1, 0),
        exits={"West": "Entryway"},
        item="Tennis Ball",
    )

    dining_room = Room(
        name="Dining Room",
        position=(0, -1),
        exits={"South": "Entryway", "North": "Hallway", "East": "Kitchen"},
        item="Water Dish",
    )

    kitchen = Room(
        name="Kitchen",
        position=(1, -1),
        exits={"West": "Dining Room", "North": "Pantry"},
        item="Water Cup",
    )

    pantry = Room(
        name="Pantry",
        position=(1, -2),
        exits={"South": "Kitchen"},
        item="Treats",
    )

    hallway = Room(
        name="Hallway",
        position=(0, -2),
        exits={"South": "Dining Room", "North": "Backyard", "West": "Laundry Room"},
        item="Walking Leash",
    )

    laundry_room = Room(
        name="Laundry Room",
        position=(-1, -2),
        exits={"East": "Hallway"},
        item="Poop Bags",
    )

    backyard = Room(
        name="Backyard",
        position=(0, -3),
        contains_mishka=True,
    )

    rooms = [
        entryway, bedroom, dining_room, kitchen,
        pantry, hallway, laundry_room, backyard,
    ]
    return {room.name: room for room in rooms}


class Game:
    def __init__(self):
        self.new_game()

    def new_game(self):
        self.rooms = generate_map(build_rooms)
        self.current_room = "Entryway"
        self.inventory = []
        self.explored_rooms = {"Entryway"}
        self.status = "playing"
        self.session_id = None
        self.move_count = 0

    def move(self, direction):
        if self.status != "playing":
            return "This game has ended."

        room = self.rooms[self.current_room]
        if direction not in room.exits:
            return f"You can't go {direction} from the {room.name}."

        self.current_room = room.exits[direction]
        self.move_count += 1
        self.explored_rooms.add(self.current_room)

        if self.rooms[self.current_room].contains_mishka:
            if len(self.inventory) == 6:
                self.status = "won"
                return "You found Mishka with all six items. Time for a walk!"

            self.status = "lost"
            return "You found Mishka before collecting all six items. Mishka thinks you are a bad owner and ran away!"

        return f"You entered the {self.current_room}."

    def pick_up(self):
        if self.status != "playing":
            return "This game has ended."

        room = self.rooms[self.current_room]
        if room.item is None:
            return "There is nothing to pick up."

        item = room.item
        self.inventory.append(item)
        room.item = None
        return f"You picked up the {item}."