import customtkinter

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.configure(fg_color='purple')
        self.geometry("600x500")
        self.title("Grid Racer")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure((0, 3), weight=1)
        self.title_frame = customtkinter.CTkFrame(
            self,
            fg_color="#2d0a42",
            border_color="#ff007f",  # Neon pink border
            border_width=3,
            corner_radius=15
        )
        self.title_frame.grid(row=1, column=0, padx=40, pady=(0, 30))




        # add widgets to app
        self.label = customtkinter.CTkLabel(
            self.title_frame,
            text="🏎️ GRID RACING 🏁",
            font=("Impact", 46),       # Chunky arcade-style font
            text_color="#00f2ff",      # Electric cyan text
            fg_color="transparent"
        )


        self.label.pack(padx=35, pady=20)
        #self.label.grid(row=0, column=0, padx=20, pady=(40, 10))
        self.button = customtkinter.CTkButton(
            self,
            text="START GAME!",
            font=("Arial", 20, "bold"),
            fg_color="#ff007f",
            hover_color="#c90063",
            height=50,
            width=220,
            corner_radius=25,
            command=self.start_button_click
        )
        # now set position of button
        self.button.grid(row=2, column=0, pady=10)








# make the button do something
    def start_button_click(self):
        print("Button clicked! Switching windows...")
        self.destroy()          
        game = Chracter()    
        game.mainloop()









class Chracter(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.configure(fg_color='purple')
        self.geometry("600x500")
        self.title("Grid Racer - Choose Your Chracter")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.player_frame = customtkinter.CTkFrame(
                    self,
                    fg_color="#2d0a42",
                    border_color="#ff007f",  # Neon pink border
                    border_width=3,
                    corner_radius=15
                )
        self.player_frame.grid(row=1, column=0, padx=40, pady=(0, 30))



        self.label = customtkinter.CTkLabel(
                    self.player_frame,
                    text="🏎️ Select number of players 🏁",
                    font=("Impact", 46),       
                    text_color="#00f2ff",      
                    fg_color="transparent"
                )
        self.label.pack(padx=35, pady=20)
    



app = App()
app.mainloop()
