# Grant Barker
def show_instructions(): #print a main menu and the commands
    print("Welcome to the Mishka Dog Walking Game!")
    print("Collect 6 items to win the game and walk your dog, Mishka, or else he will run away!")
    print("The move commands are: South, North, East or West")
    print("The inventory commands are: Yes or No")
    print("Type 'Exit' to quit the game.")
    print("-" * 80)


def show_status(current_room, current_inventory): #allows shorter main by splitting the code up
        if not current_inventory:
            print(f"You are currently at the {current_room} and your inventory contains nothing.")
        else:
            print(f"You are currently at the {current_room} and your inventory contains {current_inventory}.")


def movement(current_room_name, rooms_map): #this enables the user to see where they can move
    room_info = rooms_map[current_room_name]
    available_moves_list = []
    for key in room_info.keys():
        if key != 'item' and key != 'Mishka':
            available_moves_list.append(key)
    print(f"From here, you can go: {', '.join(available_moves_list)}")
    player_move = input("Please enter your move: ").capitalize()
    return player_move


def main(): #this is the main game

    game_status = 'playing' #set status to playing so that game doesn't exit
    current_room = 'Entryway' #set user to first room
    current_inventory = [] #sets inventory to nothing

    rooms_map = {
        'Entryway': {'North': 'Dining Room', 'East': 'Bedroom'},
        'Bedroom': {'West': 'Entryway', 'item': 'Tennis Ball'},
        'Dining Room': {'South': 'Entryway', 'North': 'Hallway', 'East': 'Kitchen', 'item': 'Water Dish'},
        'Kitchen': {'West': 'Dining Room', 'North': 'Pantry', 'item': 'Water Cup'},
        'Pantry': {'South': 'Kitchen', 'item': 'Treats'},
        'Hallway': {'South': 'Dining Room', 'North': 'Backyard', 'West': 'Laundry Room', 'item': 'Walking Leash'},
        'Laundry Room': {'East': 'Hallway', 'item': 'Poop Bags'},
        'Backyard': {'Mishka': True}
    } #this is the map of the house/backyard

    show_instructions() #give users the instructions

    while game_status == 'playing': #Loops the game until lost, won or exit

        show_status(current_room, current_inventory) #shows user status from show_status

        if 'item' in rooms_map[current_room]: #retrieves the item name if there is one from the rooms_map
            item_name = rooms_map[current_room]['item']
            print(f'You see the {item_name}. Would you like to add it to your inventory? Type "Yes" or "No"')
            pickup_choice = input().capitalize() #saves the users choice

            if pickup_choice == 'Yes':
                current_inventory.append(rooms_map[current_room]['item']) #adds item to inventory
                del rooms_map[current_room]['item'] #deletes item from rooms_map so it is no longer there
                print(f"You have picked up the {item_name}.")
            elif pickup_choice == 'No': #nothing happens and the item is still in the room
                print(f"You have left the {item_name}.")
            else:
                print("Invalid response. Item was left behind.") #input was invalid and item was left

        player_choice = movement(current_room, rooms_map)

        if player_choice == 'Exit':
            game_status = 'Exit' #sets game to exit
        elif player_choice in rooms_map[current_room] and player_choice not in ['item', 'Mishka']:
            current_room = rooms_map[current_room][player_choice]  # Update current room
            print(f"You move to the {current_room}.")
        else:
            print("Invalid move. Please choose a valid direction or 'Exit'.") # Invalid move entered

        if current_room == 'Backyard':
            if len(current_inventory) == 6: # 6 items are required to win
                game_status = 'won'  # Set status to won
            else:
                game_status = 'lost'  # Set status to lost
        print("-" * 80) # Full separator for game end

        if game_status == 'won': #gives the winning message
            print("Congratulations! You've collected all 6 items and found Mishka in the Backyard! Time for a walk!")
        elif game_status == 'lost': #user found Mishka too soon and has lost
            print("Oh no! You found Mishka in the Backyard, but you don't have all the items.")
            print("Mishka looks sad and runs away! You lose.")


#ensures main() is called only when the script is executed directly
if __name__ == "__main__":
    main()