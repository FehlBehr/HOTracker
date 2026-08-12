import tkinter as tk
from displayContentsOfSaveFile import *
from writeToFile import *

class GUITemplate:
    def __init__(self, title="HO-Tracker", width="500", height="500"):
        self.window = tk.Tk()
        self.window.title(title)
        self.window.geometry(width + "x" + height)

        self.textField = None
        self.createButtons()
        self.createTextField()

    def createButtons(self):
        def addDayClick():
            writeDateToFile()
            self.refreshTextField()

        def showDayClick():
            self.refreshTextField()

        addDayButton = tk.Button(
            self.window,
            text="Add another Day",
            command=addDayClick
        )
        addDayButton.pack(pady=20)

        showAmountOfDaysButton = tk.Button(
            self.window,
            text="Display amount of Days",
            command=showDayClick
        )
        showAmountOfDaysButton.pack(pady=20)

    def createTextField(self):
        # Create a Frame to hold both Text widget and Scrollbar
        text_frame = tk.Frame(self.window)
        text_frame.pack(padx=10, pady=10)

        # Create the Text widget
        self.textField = tk.Text(
            text_frame,
            wrap="word",
            height=15,
            width=50
        )
        self.textField.pack(side=tk.LEFT)

        # Create a Scrollbar and link it to the Text widget
        scrollbar = tk.Scrollbar(
            text_frame,
            command=self.textField.yview
        )
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Link the Text widget to the Scrollbar
        self.textField.config(yscrollcommand=scrollbar.set)

        # Initially display file content
        self.textField.insert(tk.END, displayContentsOfFile())

        # Scroll to bottom initially
        self.textField.see(tk.END)

    def refreshTextField(self):
        self.textField.delete(1.0, tk.END)
        self.textField.insert(tk.END, displayContentsOfFile())

        # Scroll to bottom
        self.textField.see(tk.END)

    def start(self):
        self.window.mainloop()