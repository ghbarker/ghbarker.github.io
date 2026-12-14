import random

def solvable_map(rooms):
	queue = ["Entryway"]
	visited = {"Entryway"}

	# Go through the rooms without going through Mishka's room
	while queue:
		current = queue.pop(0)

		for nextRooms in rooms[current].exits.values():
			if nextRooms not in visited and not rooms[nextRooms].contains_mishka:
				visited.add(nextRooms)
				queue.append(nextRooms)

	# Check that all of the items can be reached
	items_reachable = all(
		name in visited
		for name, room in rooms.items()
		if room.item is not None
	)

	# Check that Mishka can be reached after the item collection
	mishka_reachable = any(
		rooms[nextRooms].contains_mishka
		for name in visited
		for nextRooms in rooms[name].exits.values()
	)

	return items_reachable and mishka_reachable

def generate_map(build_rooms):
	directions = {
		"North": (0, -1),
		"South": (0, 1),
		"East": (1, 0),
		"West": (-1,0),
	}

	grid = [(x, y) for x in range(3) for y in range(4)]

	# Create a playable map up to 100 times
	for attempt in range(100):
		rooms = build_rooms()
		positions = random.sample(grid, len(rooms))

		items = [
			room.item
			for room in rooms.values() 
			if room.item is not None
		]
		random.shuffle(items)

		# Assign room positions and establish their items
		for room in rooms.values():
			room.position = positions.pop()
			room.exits = {}

			if room.item is not None:
				room.item = items.pop()

		locations = {
			room.position: room.name
			for room in rooms.values()
		}

		# Connect the adjacent rooms
		for room in rooms.values():
			x, y = room.position

			for direction, (dx, dy) in directions.items():
				nextRooms = locations.get(( x + dx, y + dy))

				if nextRooms is not None:
					room.exits[direction] = nextRooms

		if solvable_map(rooms):
			return rooms

	# Use the original map if the 100 tries fail
	return build_rooms()

