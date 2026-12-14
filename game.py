"""import customtkinter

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
        self.grid_rowconfigure(2, weight=1) 
        self.player_frame = customtkinter.CTkFrame(
                    self,
                    fg_color="#2d0a42",
                    border_color="#ff007f",  # Neon pink border
                    border_width=3,
                    corner_radius=15
                )
        self.player_frame.grid(row=0, column=0, padx=40, pady=20, sticky="n")



        self.label = customtkinter.CTkLabel(
                    self.player_frame,
                    text="🏎️ Select number of players 🏁",
                    font=("Impact", 46),       
                    text_color="#00f2ff",      
                    fg_color="transparent"
                )
        self.label.pack(padx=25, pady=15)
        self.button1 = customtkinter.CTkButton(
            self,
            text="1 Player",
            font=("Arial", 20, "bold"),
            fg_color="#ff007f",
            hover_color="#c90063",
            height=50,
            width=220,
            corner_radius=25
        )
        # Placed in row=1, just below the frame
        self.button1.grid(row=1, column=0, padx=40, pady=10, sticky="nw")
        self.button2 = customtkinter.CTkButton(
            self,
            text="2 Players",
            font=("Arial", 20, "bold"),
            fg_color="#ff007f",
            hover_color="#c90063",
            height=50,
            width=220,
            corner_radius=25
        )
        self.button2.grid(row=2, column=0, padx=40, pady=10, sticky="nw")
        self.button3 = customtkinter.CTkButton(
            self,
            text="3 Players",
            font=("Arial", 20, "bold"),
            fg_color="#ff007f",
            hover_color="#c90063",
            height=50,
            width=220,
            corner_radius=25
        )
        self.button3.grid(row=3, column=0, padx=40, pady=10, sticky="nw")
        self.button4 = customtkinter.CTkButton(
            self,
            text="4 Players",
            font=("Arial", 20, "bold"),
            fg_color="#ff007f",
            hover_color="#c90063",
            height=50,
            width=220,
            corner_radius=25
        )
        self.button4.grid(row=4, column=0, padx=40, pady=10, sticky="nw")
        self.button5 = customtkinter.CTkButton(
            self,
            text="5 Players",
            font=("Arial", 20, "bold"),
            fg_color="#ff007f",
            hover_color="#c90063",
            height=50,
            width=220,
            corner_radius=25
        )
        self.button5.grid(row=5, column=0, padx=40, pady=10, sticky="nw")

app = App()
app.mainloop()"""


import random
import tkinter as tk
import customtkinter


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.configure(fg_color="purple")
        self.geometry("600x500")
        self.title("Grid Racers")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure((0, 3), weight=1)

        self.title_frame = customtkinter.CTkFrame(
            self,
            fg_color="#2d0a42",
            border_color="#ff007f",
            border_width=3,
            corner_radius=15,
        )
        self.title_frame.grid(row=1, column=0, padx=40, pady=(0, 30))

        self.label = customtkinter.CTkLabel(
            self.title_frame,
            text="🏎️ GRID RACERS 🏁",
            font=("Impact", 46),
            text_color="#00f2ff",
            fg_color="transparent",
        )
        self.label.pack(padx=35, pady=20)

        self.button = customtkinter.CTkButton(
            self,
            text="START GAME!",
            font=("Arial", 20, "bold"),
            fg_color="#ff007f",
            hover_color="#c90063",
            height=50,
            width=220,
            corner_radius=25,
            command=self.start_button_click,
        )
        self.button.grid(row=2, column=0, pady=10)

    def start_button_click(self):
        self.destroy()
        player_screen = PlayerCount()
        player_screen.mainloop()


class PlayerCount(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.configure(fg_color="purple")
        self.geometry("600x420")
        self.title("Grid Racers - Select Players")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(4, weight=1)

        self.player_frame = customtkinter.CTkFrame(
            self,
            fg_color="#2d0a42",
            border_color="#ff007f",
            border_width=3,
            corner_radius=15,
        )
        self.player_frame.grid(row=0, column=0, padx=40, pady=20, sticky="n")

        self.label = customtkinter.CTkLabel(
            self.player_frame,
            text="🏎️ Select number of players 🏁",
            font=("Impact", 34),
            text_color="#00f2ff",
            fg_color="transparent",
        )
        self.label.pack(padx=25, pady=15)

        # GDD Rule: Minimum 3 players, Maximum 5 players
        for idx, count in enumerate([3, 4, 5], start=1):
            btn = customtkinter.CTkButton(
                self,
                text=f"{count} Players",
                font=("Arial", 20, "bold"),
                fg_color="#ff007f",
                hover_color="#c90063",
                height=50,
                width=220,
                corner_radius=25,
                command=lambda c=count: self.select_players(c),
            )
            btn.grid(row=idx, column=0, padx=40, pady=10, sticky="nw")

    def select_players(self, num_players):
        self.destroy()
        shape_screen = ShapeSelect(num_players)
        shape_screen.mainloop()


class ShapeSelect(customtkinter.CTk):
    def __init__(self, num_players):
        super().__init__()
        self.num_players = num_players
        self.current_player = 1
        self.player_shapes = {}

        self.configure(fg_color="purple")
        self.geometry("600x520")
        self.title("Grid Racers - Choose Your Shape")
        self.grid_columnconfigure((0, 1), weight=1)

        self.header_frame = customtkinter.CTkFrame(
            self,
            fg_color="#2d0a42",
            border_color="#ff007f",
            border_width=3,
            corner_radius=15,
        )
        self.header_frame.grid(row=0, column=0, columnspan=2, padx=40, pady=20, sticky="ew")

        self.turn_label = customtkinter.CTkLabel(
            self.header_frame,
            text=f"Player {self.current_player}: Choose Your Shape",
            font=("Impact", 32),
            text_color="#00f2ff",
            fg_color="transparent",
        )
        self.turn_label.pack(padx=20, pady=15)

        shapes = [
            "Triangle",
            "Square",
            "Circle",
            "Diamond",
            "Star",
            "Hexagon",
            "Plus",
            "Pentagon",
        ]

        self.shape_buttons = {}

        for index, shape_name in enumerate(shapes):
            row = (index // 2) + 1
            col = index % 2

            btn = customtkinter.CTkButton(
                self,
                text=shape_name,
                font=("Arial", 20, "bold"),
                fg_color="#ff007f",
                hover_color="#c90063",
                height=55,
                width=220,
                corner_radius=20,
                command=lambda s=shape_name: self.pick_shape(s),
            )
            btn.grid(row=row, column=col, padx=20, pady=10)
            self.shape_buttons[shape_name] = btn

    def pick_shape(self, shape_name):
        self.player_shapes[self.current_player] = shape_name

        btn = self.shape_buttons[shape_name]
        btn.configure(
            state="disabled",
            fg_color="#3b1d52",
            text=f"{shape_name} (P{self.current_player})",
        )

        if self.current_player < self.num_players:
            self.current_player += 1
            self.turn_label.configure(text=f"Player {self.current_player}: Choose Your Shape")
        else:
            self.destroy()
            board = GameBoard(self.player_shapes)
            board.mainloop()


class GameBoard(customtkinter.CTk):
    ROWS = 20
    COLS = 20
    TILE_SIZE = 32  # 20 * 32 = 640x640 checkerboard
    TOTAL_TILES = ROWS * COLS  # 400 squares (index 0 to 399)

    PLAYER_COLORS = {
        1: "#ff007f",  # Neon Pink
        2: "#00f2ff",  # Electric Cyan
        3: "#ffe600",  # Cyber Yellow
        4: "#39ff14",  # Neon Green
        5: "#ff6b00",  # Bright Orange
    }

    def __init__(self, player_shapes):
        super().__init__()
        self.player_shapes = player_shapes
        self.num_players = len(player_shapes)
        self.current_turn = 1
        self.game_over = False

        # Track each player's state (index 0 = Start square, 399 = Finish square)
        self.players = {
            p_num: {
                "shape": shape,
                "color": self.PLAYER_COLORS[p_num],
                "pos": 0,
                "booster": None,
                "frozen": False,
                "immune": False,
                "reflect": False,
                "invincible": False,
            }
            for p_num, shape in player_shapes.items()
        }

        self.configure(fg_color="#1a0526")
        self.geometry("1020x700")
        self.title("GRID RACERS - Race Board")

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- LEFT: 20x20 CHECKERBOARD CANVAS ---
        board_px = self.COLS * self.TILE_SIZE
        self.board_frame = customtkinter.CTkFrame(
            self,
            fg_color="#2d0a42",
            border_color="#ff007f",
            border_width=4,
            corner_radius=10,
        )
        self.board_frame.grid(row=0, column=0, padx=20, pady=20)

        self.canvas = tk.Canvas(
            self.board_frame,
            width=board_px,
            height=board_px,
            bg="black",
            highlightthickness=0,
        )
        self.canvas.pack(padx=6, pady=6)

        # --- RIGHT: PLAYER HUD & CONTROLS ---
        self.side_panel = customtkinter.CTkFrame(
            self,
            fg_color="#2d0a42",
            border_color="#00f2ff",
            border_width=3,
            corner_radius=15,
        )
        self.side_panel.grid(row=0, column=1, padx=(0, 20), pady=20, sticky="nsew")
        self.side_panel.grid_columnconfigure(0, weight=1)

        self.header_lbl = customtkinter.CTkLabel(
            self.side_panel,
            text="🏁 GRID RACERS 🏁",
            font=("Impact", 32),
            text_color="#00f2ff",
        )
        self.header_lbl.grid(row=0, column=0, pady=(20, 10))

        self.turn_banner = customtkinter.CTkLabel(
            self.side_panel,
            text=f"Player {self.current_turn}'s Turn ({self.players[self.current_turn]['shape']})",
            font=("Arial", 20, "bold"),
            text_color=self.players[self.current_turn]["color"],
        )
        self.turn_banner.grid(row=1, column=0, pady=5)

        self.dice_status = customtkinter.CTkLabel(
            self.side_panel,
            text="Roll the dice to move!",
            font=("Arial", 16),
            text_color="white",
            wraplength=280,
        )
        self.dice_status.grid(row=2, column=0, pady=10, padx=15)

        self.roll_btn = customtkinter.CTkButton(
            self.side_panel,
            text="🎲 ROLL DICE",
            font=("Arial", 20, "bold"),
            fg_color="#ff007f",
            hover_color="#c90063",
            height=50,
            width=220,
            corner_radius=25,
            command=self.roll_dice_turn,
        )
        self.roll_btn.grid(row=3, column=0, pady=10)

        # Player Standings & Inventory Cards
        self.cards_frame = customtkinter.CTkFrame(self.side_panel, fg_color="transparent")
        self.cards_frame.grid(row=4, column=0, padx=15, pady=15, sticky="nsew")
        self.cards_frame.grid_columnconfigure(0, weight=1)

        self.player_labels = {}
        for idx, (p_num, p_data) in enumerate(self.players.items()):
            lbl = customtkinter.CTkLabel(
                self.cards_frame,
                text="",
                font=("Arial", 15, "bold"),
                text_color=p_data["color"],
                fg_color="#1a0526",
                corner_radius=10,
                anchor="w",
                padx=12,
                pady=8,
            )
            lbl.grid(row=idx, column=0, pady=5, sticky="ew")
            self.player_labels[p_num] = lbl












