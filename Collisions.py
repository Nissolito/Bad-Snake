

def SuicidePrevention(old_point:tuple, new_point:tuple):
	if old_point[0] == 0 == new_point[0] and old_point[1] != new_point[1]:
		return old_point
	if old_point[1] == 0 == new_point[1] and old_point[0] != new_point[0]:
		return old_point
	return new_point
	
def Collision(Y,X,dir,height,width):
	print(f"{dir} {height}x{width} ({Y},{X})")
	if (dir == "right" and X == width-1) or (dir == "left" and X == 0) or (dir == "up" and Y == 0) or (dir == "down" and Y == height-1):
		return (0,0)
	return None
