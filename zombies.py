import turtle
import enemies as en

wn = turtle.Screen()
wn.setup(702,447)
wn.bgpic("road.gif")

#enemies
active_enemies = []
unactive_enemies = []

#timer
timer = 100 #1000 is a second

def spawn_enemy():
    new_enemy = en.enemies()

def enemy_turn():
    spawn_enemy()
    for active in active_enemies:
        active.turn()

def turn():
    enemy_turn()
    wn.ontimer(turn, timer)

wn.ontimer(turn, timer)
wn.mainloop()