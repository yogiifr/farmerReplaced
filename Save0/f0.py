def is_even(n):
	return n % 2 == 0
	
while True:
	for i in range (get_world_size()):
		if is_even(i):
			plant(Entities.Tree)
		

		move(North)
		for j in range (get_world_size()):
			move(East)
			
			if is_even(j):
				move(East)
				plant(Entities.Tree)
			
			if can_harvest():
				harvest()
			
			