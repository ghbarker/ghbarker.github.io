import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText
from sqlalchemy.exc import SQLAlchemyError

from game import Game
from database import Database


class GameUI:
    def __init__(self, root):
        self.root = root
        self.database = Database()
        self.game = Game()
        root.title("Mishka's Dog-Walking Game")
        root.protocol("WM_DELETE_WINDOW", self.close)

        panel = ttk.Frame(root, padding=20)
        panel.pack(fill="both", expand=True)

        self.room_label = ttk.Label(panel, font=("Segoe UI", 16))
        self.room_label.pack(pady=(0, 8))

        self.item_label = ttk.Label(panel)
        self.item_label.pack()

        controls = ttk.Frame(panel)
        controls.pack(pady=12)

        self.direction_buttons = {}
        for direction in ("North", "South", "East", "West"):
            button = ttk.Button(
                controls,
                text=direction,
                command=lambda d=direction: self.move(d),
            )
            button.pack(side="left", padx=3)
            self.direction_buttons[direction] = button

        self.message_label = ttk.Label(panel, text="Choose a direction.")
        self.message_label.pack()

        self.pickup_button = ttk.Button(
            panel, text="Pick Up", command=self.pick_up
        )
        self.pickup_button.pack(pady=8)

        self.inventory_label = ttk.Label(panel)
        self.inventory_label.pack()

        actions = ttk.Frame(panel)
        actions.pack(pady=(12, 0))

        # Create the game and database buttons together
        for text, action in (
            ("New Game", self.new_game),
            ("Save", self.save_game),
            ("Load", self.load_game),
            ("Game History", self.show_history),
            ("Exit", self.close),
        ):
            ttk.Button(actions, text=text, command=action).pack(side="left", padx=4)

        map_frame = ttk.LabelFrame(panel, text="Explored rooms", padding=6)
        map_frame.pack(pady=10)

        self.map_canvas = tk.Canvas(
            map_frame,
            width=400,
            height=210,
            background="white",
            highlightthickness=0,
        )
        self.map_canvas.pack()

        self.refresh()

    # Move the player and save the result when the game ends
    def move(self, direction):
        was_playing = self.game.status == "playing"
        message = self.game.move(direction)

        if was_playing and self.game.status in ("won", "lost"):
            if self.save_game():
                message += " Game saved."

        self.message_label.config(text=message)
        self.refresh()

    def pick_up(self):
        message = self.game.pick_up()
        self.message_label.config(text=message)
        self.refresh()

    def new_game(self):
        self.game.new_game()
        self.message_label.config(text="New game started. Choose a direction.")
        self.refresh()

    # Save the game
    def save_game(self):
        try:
            self.database.save_game(self.game)
        except (ValueError, SQLAlchemyError) as error:
            self.database_error("save the game", error)
            return False

        self.message_label.config(text="Game saved.")
        return True

    # Show the saved games
    def load_game(self):
        try:
            games = self.database.list_saved_games()
        except SQLAlchemyError as error:
            self.database_error("list saved games", error)
            return

        if not games:
            messagebox.showinfo("Load Game", "No saved games yet.", parent=self.root)
            return

        window = tk.Toplevel(self.root)
        window.title("Load Game")
        window.transient(self.root)

        frame = ttk.Frame(window, padding=10)
        frame.pack(fill="both", expand=True)
        choices = tk.Listbox(frame, width=75, height=10, exportselection=False)
        scrollbar = ttk.Scrollbar(frame, command=choices.yview)
        choices.config(yscrollcommand=scrollbar.set)
        choices.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for saved in games:
            choices.insert(
                "end",
                f"Game {saved['id']} | {saved['saved_at']} UTC | "
                f"{saved['current_room']} | {saved['status']}",
            )

        choices.selection_set(0)
        ttk.Button(
            window, text="Load Selected Game",
            command=lambda: self.load_selected(window, choices, games),
        ).pack(pady=10)
        window.grab_set()

    # Restore the selected game
    def load_selected(self, window, choices, games):
        selection = choices.curselection()
        if not selection:
            return

        saved_id = games[selection[0]]["id"]
        try:
            self.database.load_game(self.game, saved_id)
        except (ValueError, SQLAlchemyError) as error:
            self.database_error("load the game", error, window)
            return

        window.destroy()
        self.message_label.config(text=f"Game loaded. Status: {self.game.status}.")
        self.refresh()

    # Display completed games and metrics
    def show_history(self):
        try:
            history = self.database.game_history()
        except SQLAlchemyError as error:
            self.database_error("read game history", error)
            return

        average = history["average_winning_moves"]
        if average is None:
            average = "No wins yet"

        lines = [
            f"Completed games: {history['completed']}",
            f"Wins: {history['wins']} | Losses: {history['losses']}",
            f"Win rate: {history['win_rate']}%",
            f"Average winning moves: {average}",
            "",
        ]

        if not history["games"]:
            lines.append("No completed games yet.")

        for saved in history["games"]:
            lines.append(
                f"Game {saved['id']} | {saved['status']} | "
                f"{saved['move_count']} moves | {saved['saved_at']} UTC"
            )

        window = tk.Toplevel(self.root)
        window.title("Game History")
        window.transient(self.root)
        text = ScrolledText(window, width=75, height=16, wrap="word")
        text.pack(fill="both", expand=True, padx=10, pady=10)
        text.insert("end", "\n".join(lines))
        text.config(state="disabled")

    # Error handling for the database
    def database_error(self, action, error, parent=None):
        if parent is None:
            parent = self.root
        print(f"Could not {action}: {error}")
        messagebox.showerror(
            "Database error", f"Could not {action}. Please try again.", parent=parent
        )

    # Close the database on exit
    def close(self):
        try:
            self.database.close()
        finally:
            self.root.destroy()

    def refresh(self):
        room = self.game.rooms[self.game.current_room]
        self.room_label.config(text=f"{room.name} | Moves: {self.game.move_count}")
        self.item_label.config(text=f"Item here: {room.item or 'None'}")

        inventory_text = ", ".join(self.game.inventory) or "Empty"
        self.inventory_label.config(text=f"Inventory: {inventory_text}")

        can_pick_up = self.game.status == "playing" and room.item is not None
        self.pickup_button.config(state="normal" if can_pick_up else "disabled")

        for direction, button in self.direction_buttons.items():
            can_move = self.game.status == "playing" and direction in room.exits
            button.config(state="normal" if can_move else "disabled")

        self.draw_map()

    def draw_map(self):
        canvas = self.map_canvas
        canvas.delete("all")

        rooms = self.game.rooms
        explored = self.game.explored_rooms

        # Use the whole house to keep each room in a fixed map position.
        left = min(room.position[0] for room in rooms.values())
        top = min(room.position[1] for room in rooms.values())

        centers = {}
        for name in explored:
            x, y = rooms[name].position
            centers[name] = (68 + (x - left) * 132, 26 + (y - top) * 52)

        # Draw doorways behind the rooms once both ends have been explored.
        for name in explored:
            for direction in ("North", "East"):
                neighbor = rooms[name].exits.get(direction)
                if neighbor in explored:
                    canvas.create_line(
                        *centers[name],
                        *centers[neighbor],
                        fill="#52665c",
                        width=3,
                    )

        for name, (x, y) in centers.items():
            current = name == self.game.current_room
            canvas.create_rectangle(
                x - 55, y - 16, x + 55, y + 16,
                fill="#225c45" if current else "#e5eee8",
                outline="#225c45",
            )
            canvas.create_text(
                x, y,
                text=name,
                fill="white" if current else "#172b20",
            )


if __name__ == "__main__":
    root = tk.Tk()
    try:
        GameUI(root)
    except (SQLAlchemyError, OSError) as error:
        print(f"Could not open the database: {error}")
        messagebox.showerror(
            "Database error", "The database could not be opened.", parent=root
        )
        root.destroy()
    else:
        root.mainloop()