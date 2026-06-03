while True:
	for i in range (get_world_size()):
		move(North)
		for j in range (get_world_size()):
			plant(Entities.Bush)
		
			if can_harvest():
				harvest()
				plant(Entities.Bush)
				
			move(East)