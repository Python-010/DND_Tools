import customtkinter as ctk
import random


class Window:
    def __init__(self):
        self.window = ctk.CTk()
        self.window.title("Rex's Dice Roller")
        self.window.resizable(False, False)

        self.row = 1
        self.frame = ctk.CTkFrame(master=self.window)
        self.frame.grid(row=1, column=0, padx=20)
        self.dice_no = self.label_entry("Number of Dice", 1)
        self.dice_type = self.label_entry("Type of Dice", 2)
        self.dice_modifier = self.label_entry("Modifier", 3)
        self.health = self.label_entry("Health subtracting from", 4, "Optional")

        button = ctk.CTkButton(self.window, text="Roll", width=350, command=self.roll)
        button.grid(row=2, column=0, padx=20,pady=5)

        self.window.mainloop()

    def label_entry(self, text, row, placeholder=None):
        ctk.CTkLabel(self.frame, text=text).grid(row=row, column=0, padx=20)
        thing = ctk.CTkEntry(self.frame, placeholder_text=placeholder)
        thing.grid(row=row, column=1, padx=20)
        return thing

    def roll(self):
        self.endwindow = ctk.CTkToplevel(self.window)
        self.endwindow.title("Rex's Dice Roller")
        self.endwindow.resizable(False, False)

        sum = 0
        dice = []
        dice_no = int(self.dice_no.get())
        dice_type = int(self.dice_type.get())
        modifier = int(self.dice_modifier.get())
        health = self.health.get()
        for i in range(dice_no):
            current_dice = random.randint(1, dice_type)
            sum += current_dice
            dice.append(current_dice)

        row = 0
        try:
            health = int(health)
        except ValueError:
            health = 0

        ctk.CTkLabel(self.endwindow, text=f"You rolled a {dice_no if dice_no != 1 else ""}d{dice_type}+{modifier}!").grid(row=0, column=0, padx=20)
        ctk.CTkLabel(self.endwindow, text=f"Sum of dice ({sum}) + Modifier ({modifier}): {sum + modifier}").grid(row=1, column=0, padx=20)
        if health > 0:
            if health - sum - modifier <= 0:
                ctk.CTkLabel(self.endwindow, text=f"They are dead!").grid(row=2, column=0, padx=20)
                row = 1
            ctk.CTkLabel(self.endwindow, text=f"Original Health: {health}").grid(row=2+row, column=0, padx=20)
            ctk.CTkLabel(self.endwindow, text=f"Health left: {health - sum - modifier}").grid(row=3+row, column=0, padx=20)
        textbox = ctk.CTkTextbox(master=self.endwindow, wrap="word")
        textbox.grid(row=4+row, column=0, padx=10)
        textbox.insert("0.0", f"Dice:\n{"   ".join([str(x) for x in dice])}\n + {self.dice_modifier.get()} Modifier")
        textbox.configure(state="disabled")
        button = ctk.CTkButton(self.endwindow, text="Close", width=175, command=self.repeat)
        button.grid(row=5+row, column=0, padx=20, pady=5)

    def repeat(self):
        self.endwindow.destroy()

root = Window()