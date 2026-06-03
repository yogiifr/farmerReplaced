for i in range (get_world_size()):
	for j in range (get_world_size()):
		while True:
			if can_harvest():
				harvest()
			move(East)
		move(North)

