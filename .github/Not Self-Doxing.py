import tkinter
import tkinter.messagebox

class NotMyAddress:
    def __init__(self):
        self.main_window = tkinter.Tk()
        self.main_window.title("Not Self Doxing")
        self.my_button = tkinter.Button(self.main_window,
                                        text="My Address",
                                        command = self.my_address)

        self.quit_button = tkinter.Button(self.main_window,
                                          text="Quit",
                                          command = self.main_window.destroy)

        self.my_button.pack()
        self.quit_button.pack()

        tkinter.mainloop()

    def my_address(self):
        tkinter.messagebox.showinfo("My Fake Address", "Logan Gibson\n"
                                  "4256 Lazar Lane\n"
                                "Alberquerque NM, 97101")



fake_address = NotMyAddress()

#This program was written by Logan Gibson on 11/13/25
#Its name is "Not Self Doxing"

