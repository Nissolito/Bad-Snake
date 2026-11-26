import keyboard


def Controlls(direction: tuple):
	""" checks input and returns direction the snake should be moving if it can move"""
	# print(OG_Y,OG_X, f"size {height}x{width}")
	newPoint = direction
	if keyboard.is_pressed('d') or keyboard.is_pressed('right'):
		newPoint = (0,1,"right")

	elif keyboard.is_pressed('a') or keyboard.is_pressed('left'):
		newPoint = (0,-1,"left")

	elif keyboard.is_pressed('w') or keyboard.is_pressed('up'):
		newPoint = (-1,0,"up")

	elif keyboard.is_pressed('s') or keyboard.is_pressed('down'):
		newPoint= (1,0,"down")
	
	return newPoint

def Difficulty(baseSpd, score):
	spd = baseSpd
	if score//5 == 0:
		return spd
	spd = spd-(score//5)*2
	spd = max(spd, 1)
	return spd
