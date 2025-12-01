
from tkinter import *
import pandas as pd
import random
BACKGROUND_COLOR = "#B1DDC6"
current_card={}
to_learn={}


try:
    df=pd.read_csv("data/to_learn.csv")
except FileNotFoundError:
    og_data=pd.read_csv("data/french_words.csv")
    to_learn=og_data.to_dict(orient="records")
else:
    to_learn=df.to_dict(orient="records")



def next_card():
    global current_card,flip_timer,all_card
    window.after_cancel(flip_timer)
    current_card=random.choice(to_learn)
    canvas.itemconfig(title,text="French",fill="black")
    canvas.itemconfig(word,text=current_card["French"],fill="black")
    canvas.itemconfig(image_bg,image=fg_image)
    flip_timer=window.after(3000,func=flip_card)

def flip_card():
    canvas.itemconfig(image_bg,image=bg_image)

    canvas.itemconfig(title,text="English",fill="white")
    canvas.itemconfig(word,text=current_card["English"],fill="white")
    canvas.config(highlightthickness=0)

def is_known():
    to_learn.remove(current_card)

    data=pd.DataFrame(to_learn)
    data.to_csv("data/to_learn.csv",index=False)
    next_card()










#--------------------------------UI _---------------------------------------#
window=Tk()
window.title("Flash Card")
window.config(pady=50,padx=50,bg=BACKGROUND_COLOR)
flip_timer=window.after(3000, func=flip_card)

bg_image=PhotoImage(file="images/card_back.png")
fg_image=PhotoImage(file="images/card_front.png")

canvas=Canvas(height=526,width=800)




image_bg=canvas.create_image(400,263,image=fg_image)
canvas.config(bg=BACKGROUND_COLOR,highlightthickness=0)

title=canvas.create_text(400,150,text="Title",font=("Arial",32,"italic"))
word=canvas.create_text(400,263,text="Word",font=("Arial",32,"bold"))
canvas.grid(column=0,row=0,columnspan=2)







cross_image=PhotoImage(file="images/wrong.png")
cross_button=Button(image=cross_image,highlightthickness=0,command=next_card)
cross_button.grid(column=0,row=1)

right_image=PhotoImage(file="images/right.png")
right_button=Button(image=right_image,highlightthickness=0,command=is_known)
right_button.grid(column=1,row=1)

next_card()





window.mainloop()

