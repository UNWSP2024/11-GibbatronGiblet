
import tkinter

class WiseWords:
    def __init__(self):
        self.main_window = tkinter.Tk()
        self.top_frame = tkinter.Frame(self.main_window)
        self.label1 = tkinter.Label(self.top_frame,
            text='2 Corinthians 5:15 (NIV) "And he died for all, '
            'that those who live should no longer live for themselves '
            'but for him who died for them and was raised again."'
            , borderwidth=4, relief="raised")



        self.main_window.title("Logan's Favorite Saying")
        self.top_frame.pack()
        self.label1.pack(ipadx=10, ipady=10)
        # self.main_window.mainloop()
        tkinter.mainloop()

my_favorite_saying = WiseWords()



#This program was written on 11/13/25 by Logan Gibson
#Its name is "My Favorite Saying"