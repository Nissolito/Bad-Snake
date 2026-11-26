

def playbox(screenrows: list, width:int):
	"""Print the play area in the terminal"""
	print("[]"*(width+2))
	for i in screenrows:
		print("[]" + "".join(i) + "[]")
	print("[]"*(width+2))

def make_gamebox(height:int,width:int):
	"""Creates the play area for the game in the form of a two dimensional list"""
	gamebox = []
	for i in range(height):
		gamebox.append([])
		for j in range(width):
			gamebox[i].append("..")
	return gamebox

def screenOutput(gamebox,width,score,speed):
	playbox(gamebox,width)
	print(f"Score: {score}")
	print(f"Speed: {speed}")

def coolSnake(oldDir:str, newDir:str, bodyPosList:list,body_turns:dict):
	if oldDir== newDir:
		if newDir == "right" or newDir == "left":
			bodyPosList.append(body_turns["hor"])
		elif newDir == "up" or newDir == "down":
			bodyPosList.append(body_turns["ver"])
	else:
		if (oldDir == "down" and newDir  == "right") or (oldDir =="left" and newDir =="up"):
			bodyPosList.append(body_turns["downright"])
		elif (oldDir == "down" and newDir  == "left") or (oldDir =="right" and newDir =="up"):
			bodyPosList.append(body_turns["downleft"])
		elif (oldDir == "up" and newDir  == "right") or (oldDir =="left" and newDir =="down"):
			bodyPosList.append(body_turns["upright"])
		elif (oldDir == "up" and newDir  == "left") or (oldDir =="right" and newDir =="down"):
			bodyPosList.append(body_turns["upleft"])
