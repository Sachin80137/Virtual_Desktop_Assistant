from tkinter import*
from PIL import Image , ImageTk
import Action
import speechToText




def User_send():
    send = entry1.get()
    bot = Action.Action(send)
    text.insert(END, "Me--->"+ send+"\n")
    if bot != None:
        text.insert(END, "BOT <---"+str(bot)+"\n")
    if bot =="ok sir":
        root.destroy()


def ask():
    ask_val = speechToText.speechToText()
    bot_val = Action.Action(ask_val)
    text.insert(END, 'Me--->'+ ask_val+"\n")
    if bot_val != None:
        text.insert(END, "BOT <---"+str(bot_val)+"\n")
    if bot_val =="ok sir":
        root.destroy()


def delete_text():
    text.delete('1.0', "end")   

root = Tk()
root.geometry("550x675")
root.title("AI Assistant")
root.resizable(False, False)
root.config(bg="#6F8FAF")


#frame
Main_frame = LabelFrame(root, padx=100, pady= 7, borderwidth=3, relief="raised")
Main_frame.config(bg="#6f8fAf")
Main_frame.grid(row=0, column=1, padx=55, pady=10)

#text Label

Text_label= Label(Main_frame, text="AI Assistant", font=("comic Sans ms", 14, "bold"), fg="#356696")
Text_label.grid(row =0, column=0, padx=20, pady=10)


#image
Display_image = ImageTk.PhotoImage(Image.open("image/assistant copy.png"))
Image_Label= Label(Main_frame, image=Display_image)
Image_Label.grid(row =1, column=0,padx=10 , pady=10)


#adding a text widget
text = Text(root, font = ('courier 10 bold'), bg="#356696")
text.grid(row=2, column=0)
text.place(x=100, y=375, width=375, height=100 )


#Entry widget
entry1 = Entry(root, justify = CENTER)
entry1.place(x=100,y=500, width=350, height=30)

#button 1
button1 = Button(root,text="ASK", bg="#356696", pady=16, padx=40, borderwidth=3, relief=SOLID, command=ask)
button1.place(x=70, y=575)

#button2
button2 = Button(root,text="Send", bg="#356696", pady=16, padx=40, borderwidth=3, relief=SOLID, command=User_send)
button2.place(x=400, y=575)

#button3
button3 = Button(root,text="Delete", bg="#356696", pady=16, padx=40, borderwidth=3, relief=SOLID, command=delete_text)
button3.place(x=225, y=575)



root.mainloop()