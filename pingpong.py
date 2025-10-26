from tkinter import *
import tkinter as tk
import random
from tkinter import messagebox

class Paddle():
    def __init__ (self,canvas, colour, x):
        self.canvas = canvas
        self.id = canvas.create_rectangle(0,0,20,100, fill = colour)
        self.speed = 0
        self.canvas.move(self.id, x,370)
    
    def Up(self,evt = None):
        self.speed = -5

    def Down(self, evt = None):
        self.speed = 5     

    def Stop(self, evt = None):
        self.speed = 0

    def Update(self):
        pos = self.canvas.coords(self.id)
        if pos[1] + self.speed >=0 and pos[3] + self.speed <=780:
            self.canvas.move(self.id, 0, self.speed)

class Ball():
    def __init__ (self, canvas, colour, paddle_left, paddle_right):
        self.canvas = canvas
        self.id = canvas.create_oval(10,10,30,30, fill = colour)
        self.canvas.move(self.id, 310, 400)
        self.paddle_left = paddle_left
        self.paddle_right = paddle_right
        self.x_speed = random.choice([-2,2])
        self.y_speed = random.choice([-2,2])
        self.is_moving = True

    def Update(self):
        if not self.is_moving:
            return
        self.canvas.move(self.id, self.x_speed, self.y_speed)
        ball_coords = self.canvas.coords(self.id)

        if ball_coords[1] <= 0 or ball_coords[3] >= 800:
            self.y_speed = -self.y_speed

        if ball_coords[0] <= 0:
            self.parent.score_right += 1
            self.parent.canvas.itemconfig(self.parent.score_text, text=f"{self.parent.score_left} : {self.parent.score_right}")
            self.canvas.coords(self.id, 310, 400, 330, 420)
            self.x_speed = random.choice([-2, 2])
            self.y_speed = random.choice([-2, 2])
            if self.parent.score_right == 5 or self.parent.score_left == 5:
                messagebox.showinfo("Game Over", "Game Over! Resetting...")
                self.parent.Reset()

        elif ball_coords[2] >= 700:
            self.parent.score_left += 1
            self.parent.canvas.itemconfig(self.parent.score_text, text=f"{self.parent.score_left} : {self.parent.score_right}")
            self.canvas.coords(self.id, 310, 400, 330, 420)
            self.x_speed = random.choice([-2, 2])
            self.y_speed = random.choice([-2, 2])
            if self.parent.score_right == 5 or self.parent.score_left == 5:
                messagebox.showinfo("Game Over", "Game Over! Resetting...")
                self.parent.Reset()

        if self.hit_paddle(self.paddle_left, ball_coords):
            self.x_speed = abs(self.x_speed)
        if self.hit_paddle(self.paddle_right, ball_coords):
            self.x_speed = -abs(self.x_speed)

    def hit_paddle(self, paddle, ball_coords):
        paddle_pos = self.canvas.coords(paddle.id)
        if (ball_coords[2] >= paddle_pos[0] and ball_coords[0] <= paddle_pos[2]):
            if (ball_coords[3] >= paddle_pos[1] and ball_coords[1] <= paddle_pos[3]):
                return True
        return False

class PongGame():
    def __init__ (self,root):
        self.GUI = root
        self.GUI.config(background = "pink")
        self.GUI.title("PingPong")
        self.GUI.geometry("700x900")
        self.canvas=Canvas(root,width = 650, height = 800, bg = "white")
        self.canvas.pack()
        for y in range(0,800,20):
            self.canvas.create_line(330,y,330,y+10,fill = "black", width = 3)
        self.score_left = 0
        self.score_right = 0
        self.max_score = 5,
        self.game_over = False
        self.score_text = self.canvas.create_text(330,30,text = f"{self.score_left} : {self.score_right}",fill = "black", font = ("Helvetica", 20))
        self.paddle_left = Paddle(self.canvas,"red",20)
        self.paddle_right = Paddle(self.canvas, "blue",600)
        self.ball = Ball(self.canvas, "black",self.paddle_left, self.paddle_right)
        self.ball.parent = self
        self.GUI.bind("w",self.paddle_left.Up)
        self.GUI.bind("s",self.paddle_left.Down)
        self.GUI.bind("<Up>",self.paddle_right.Up)
        self.GUI.bind("<Down>",self.paddle_right.Down)
        self.run_game()
    
    def run_game(self):
        if not self.game_over:
            self.paddle_left.Update()
            self.paddle_right.Update()
            self.ball.Update()
            self.GUI.after(20, self.run_game)

    def Reset(self):
        self.score_left = 0
        self.score_right = 0
        self.canvas.itemconfig(self.score_text, text=f"{self.score_left} : {self.score_right}")
        self.canvas.coords(self.paddle_left.id, 20, 370, 40, 470)
        self.canvas.coords(self.paddle_right.id, 600, 370, 620, 470)
        self.canvas.coords(self.ball.id, 310, 400, 330, 420)
        self.ball.x_speed = random.choice([-2, 2])
        self.ball.y_speed = random.choice([-2, 2])
        self.ball.is_moving = True
        self.game_over = False

root = Tk()
game = PongGame(root)
root.mainloop()
