import turtle as trtl
import random as rand

#-----setup-----
apple_image = "apple.gif"
wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)
wn.addshape(apple_image)
wn.bgpic("background.gif")

ground_height = -200
apple = trtl.Turtle()
apple.penup()

drawer = trtl.Turtle()
drawer.penup()
drawer.hideturtle()

letter_list = [
    "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
    "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"
]
current_letter = "A"

#-----functions-----
def reset_apple(active_apple):
    global current_letter, letter_list
    if len(letter_list) != 0:
        active_apple.goto(rand.randint(-265, 300), rand.randint(50, 170))
        current_letter = rand.choice(letter_list)
        draw_apple(active_apple, current_letter)

def draw_letter(active_apple, letter):
    drawer.clear()
    drawer.goto(active_apple.xcor() -10, active_apple.ycor() - 25)
    drawer.color("white")
    drawer.write(letter, font=("Arial", 25, "bold"))

def draw_apple(active_apple, letter):
    active_apple.shape(apple_image)
    active_apple.showturtle()
    draw_letter(active_apple, letter)
    wn.update()

def drop_apple():
    wn.tracer(True)
    apple.goto(apple.xcor(), ground_height)
    drawer.clear()
    apple.hideturtle()
    wn.tracer(False)
    reset_apple(apple)

def handle_click(x, y):
    reset_apple(apple)

def type_a():
    if current_letter == "A": drop_apple()
def type_b():
    if current_letter == "B": drop_apple()
def type_c():
    if current_letter == "C": drop_apple()
def type_d():
    if current_letter == "D": drop_apple()
def type_e():
    if current_letter == "E": drop_apple()
def type_f():
    if current_letter == "F": drop_apple()
def type_g():
    if current_letter == "G": drop_apple()
def type_h():
    if current_letter == "H": drop_apple()
def type_i():
    if current_letter == "I": drop_apple()
def type_j():
    if current_letter == "J": drop_apple()
def type_k():
    if current_letter == "K": drop_apple()
def type_l():
    if current_letter == "L": drop_apple()
def type_m():
    if current_letter == "M": drop_apple()
def type_n():
    if current_letter == "N": drop_apple()
def type_o():
    if current_letter == "O": drop_apple()
def type_p():
    if current_letter == "P": drop_apple()
def type_q():
    if current_letter == "Q": drop_apple()
def type_r():
    if current_letter == "R": drop_apple()
def type_s():
    if current_letter == "S": drop_apple()
def type_t():
    if current_letter == "T": drop_apple()
def type_u():
    if current_letter == "U": drop_apple()
def type_v():
    if current_letter == "V": drop_apple()
def type_w():
    if current_letter == "W": drop_apple()
def type_x():
    if current_letter == "X": drop_apple()
def type_y():
    if current_letter == "Y": drop_apple()
def type_z():
    if current_letter == "Z": drop_apple()

#-----function calls-----
draw_apple(apple, current_letter)

wn.onclick(handle_click)

wn.onkeypress(type_a, "a")
wn.onkeypress(type_b, "b")
wn.onkeypress(type_c, "c")
wn.onkeypress(type_d, "d")
wn.onkeypress(type_e, "e")
wn.onkeypress(type_f, "f")
wn.onkeypress(type_g, "g")
wn.onkeypress(type_h, "h")
wn.onkeypress(type_i, "i")
wn.onkeypress(type_j, "j")
wn.onkeypress(type_k, "k")
wn.onkeypress(type_l, "l")
wn.onkeypress(type_m, "m")
wn.onkeypress(type_n, "n")
wn.onkeypress(type_o, "o")
wn.onkeypress(type_p, "p")
wn.onkeypress(type_q, "q")
wn.onkeypress(type_r, "r")
wn.onkeypress(type_s, "s")
wn.onkeypress(type_t, "t")
wn.onkeypress(type_u, "u")
wn.onkeypress(type_v, "v")
wn.onkeypress(type_w, "w")
wn.onkeypress(type_x, "x")
wn.onkeypress(type_y, "y")
wn.onkeypress(type_z, "z")

wn.listen()
wn.mainloop()
