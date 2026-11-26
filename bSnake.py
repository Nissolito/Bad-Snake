from time import sleep
from random import randint
import keyboard
from Controlls import Controlls, Difficulty
from Collisions import Collision, SuicidePrevention
from Screen import *
RED = '\033[91m'
GREEN = '\033[92m'
BLUE = '\033[94m'
RESET = '\033[0m'

height = 12
width = 12
gamebox = make_gamebox(height, width)
print(f"{height} x {width}")
base_speed = 32
wait_speed = 1/(base_speed*1.2)/2
speed = base_speed
score = 0

fruit_head = f"{RED}\U0001FBE9\U0001FBEB{RESET}"
character_body = f"{GREEN}\U0001FBE9\U0001FBEB{RESET}"
character_head = f"{GREEN}\U0001FB34\U0001FB38{RESET}"
character_tail = {
    "right": f"{GREEN}\U0001FB6E\U00002588{RESET}",
    "left": f"{GREEN}\U00002588\U0001FB6C{RESET}",
    "up": f"{GREEN}\U0001FB53\U0001FB5E{RESET}",
    "down": f"{GREEN}\U0001FB42\U0001FB4D{RESET}",
}
body_turns = {
	"hor": f"{GREEN}\U00002588\U00002588{RESET}",
	"ver": f"{GREEN}\U00002588\U00002588{RESET}", #\U0001FB8B\U0001FB8B
	"upright": f"{GREEN}\U0001FB44\U00002588{RESET}",
	"upleft": f"{GREEN}\U00002588\U0001FB4F{RESET}",
	"downright": f"{GREEN}\U0001FB55\U00002588{RESET}",
	"downleft": f"{GREEN}\U00002588\U0001FB60{RESET}"
	}
pos_y, pos_x = 5, 2
fruit_pos_y, fruit_pos_x = height//2 -1,  width - (width//4)
body_pos = []
body_pos_dir = []
body_parts_directions = ["right"]
body_len = 5
old_dir = None
dir = "right"
Input_Y, Input_X = (0,1)


while True:
	print()
	gamebox = make_gamebox(height,width)
	print("\n"*1)
	if (pos_y, pos_x) in body_pos[1:]:
			break
	if (pos_y, pos_x) == (fruit_pos_y, fruit_pos_x):
			body_len += 1
			while True:
				try:
					fruit_pos_y = randint(0, height-1)
					fruit_pos_x = randint(0, width-1)
					print(body_pos)
					print((fruit_pos_y,fruit_pos_x))
					if (fruit_pos_y,fruit_pos_x) not in body_pos:
						break
				except KeyError:
					pass

	score = body_len-5

	gamebox[fruit_pos_y][fruit_pos_x] = fruit_head
	body_pos.append((pos_y,pos_x))

	if len(body_pos) >= body_len:
		body_pos.pop(0)
		body_pos_dir.pop(0)
		body_parts_directions.pop(0)
	
	for num, i in enumerate(body_pos):
		if i == body_pos[len(body_pos)-1]:
			gamebox[i[0]][i[1]] = character_head
		elif num == 0:
			print(body_parts_directions)
			gamebox[i[0]][i[1]] = character_tail[body_parts_directions[1]]
		else:
			gamebox[i[0]][i[1]] = body_pos_dir[num]
	
	screenOutput(gamebox,width,score,speed)
	old_Y, old_X, old_dir = Input_Y, Input_X, dir
	for i in range(speed):
		Input_Y, Input_X, dir = Controlls((Input_Y, Input_X, dir))
		sleep(wait_speed)

	Input_Y, Input_X, dir = SuicidePrevention((old_Y,old_X,old_dir),(Input_Y,Input_X,dir))
	checkCollision = Collision(pos_y, pos_x, dir, height, width)
	if checkCollision != None:
		Input_Y, Input_X = checkCollision
	coolSnake(old_dir,dir,body_pos_dir,body_turns)
	body_parts_directions.append(dir)
	print(body_pos_dir)
	speed = Difficulty(base_speed, score)
	pos_y += Input_Y
	pos_x += Input_X
	
