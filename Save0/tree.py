def is_even(n):
	return n % 2 == 0
	
while True:
	for i in range (get_world_size()):
		move(North)
		for j in range (get_world_size()):
			if is_even(i):
				if is_even(j):
					harvest()
				
			move(East)