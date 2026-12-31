"""Main module for the taglines game."""

import tkinter as tk
from tkinter import messagebox, font
import random
from questions import Questions

class GUI:
    """Class to handle the graphical user interface for the taglines game."""
    def __init__(self):
        self.team_1_score_value = 0
        self.team_2_score_value = 0
        self.current_questions = []
        self.current_question_index = 0
        self.timer_id = None # Store the ID of the timer for cancellation
        self.time_left = 0

        self.which_team_holds = 1 # we don't really use this, but it's good to keep track of anyways

        self.root = tk.Tk()
        self.root.title("Taglines")

        self.default_font_size = font.nametofont("TkDefaultFont")["size"]
        self.quadruple_font_size = 4 * self.default_font_size

        self.default_text_font_size = font.nametofont("TkTextFont")["size"]
        self.quadruple_text_font_size = 4 * self.default_text_font_size

        self.questions = Questions()

        self.fullscreen_var = tk.BooleanVar(self.root)
        self.fullscreen_checkbox = tk.Checkbutton(self.root,
                                                  text="Fullscreen", variable=self.fullscreen_var,
                                                  command=self.toggle_fullscreen)

        self.fullscreen_checkbox.pack()

        self.select_label = tk.Label(self.root, text="Select a question type:")
        self.select_label.pack()

        self.question_type_var = tk.StringVar(self.root)
        self.question_type_menu = tk.OptionMenu(self.root, self.question_type_var,
                                                *self.questions.question_types.keys())
        self.question_type_menu.pack()

        self.start_button = tk.Button(self.root, text="Start", command=self.start)
        self.start_button.pack()

        self.question_label = tk.Label(self.root, text="")
        self.question_label.pack()

        self.timer_label = tk.Label(self.root, text="Time Left: 60")
        self.timer_label.pack()

        self.team_scores_frame = tk.Frame(self.root)
        self.team_scores_frame.pack()

        self.team_buttons_frame = tk.Frame(self.root)
        self.team_buttons_frame.pack()

        self.team_1_label = tk.Label(self.team_scores_frame, text="Team 1 Score: 0")
        self.team_1_label.pack(side=tk.LEFT)

        self.team_1_button = tk.Button(self.team_buttons_frame,
                                       text="Team 1 +1", command=self.team_1_score)

        self.team_1_button.pack(side=tk.LEFT)

        self.team_2_label = tk.Label(self.team_scores_frame, text="Team 2 Score: 0")
        self.team_2_label.pack(side=tk.RIGHT)

        self.team_2_button = tk.Button(self.team_buttons_frame,
                                       text="Team 2 +1", command=self.team_2_score)

        self.team_2_button.pack(side=tk.RIGHT)

        self.next_button = tk.Button(self.root, text="Next Question", command=self.next_question)
        self.next_button.pack()

        self.root.bind("f", lambda event: self.toggle_fullscreen_var())
        self.root.bind("<space>", lambda event: self.next_question())
        self.root.bind("1", lambda event: self.team_1_score())
        self.root.bind("2", lambda event: self.team_2_score())
        self.root.bind("<Return>", lambda event: self.start())

    def start(self):
        """Start the game
        """
        self.current_question_index = 0
        self.team_1_score_value = 0
        self.team_2_score_value = 0
        self.current_questions = []
        self.team_1_label.config(text="Team 1 Score: 0")
        self.team_2_label.config(text="Team 2 Score: 0")
        self.team_1_button.config(state=tk.NORMAL)
        self.team_2_button.config(state=tk.NORMAL)
        self.next_button.config(state=tk.NORMAL)
        self.which_team_holds = 1 # which team holds the game
        question_type = self.question_type_var.get()
        if self.timer_id:
            self.cancel_timer()
        if question_type in self.questions.question_types:
            # for question in self.questions.question_types[question_type]:
            #     print(question)
            self.current_questions = self.questions.question_types[question_type]
            random.shuffle(self.current_questions)
            if self.current_questions:
                self.question_label.config(text=self.current_questions[self.current_question_index])
                self.start_timer()
                self.next_question() # move to the next question after starting the game

    def team_1_score(self):
        """Increment team 1 score
        """
        self.team_1_score_value += 1
        self.team_1_label.config(text=f"Team 1 Score: {self.team_1_score_value}")
        if self.team_1_score_value >= 7:
            self.team_1_button.config(state=tk.DISABLED)
            self.team_2_button.config(state=tk.DISABLED)
            self.next_button.config(state=tk.DISABLED)
            self.cancel_timer()
            messagebox.showinfo("Game Over", "Team 1 Wins!")

    def team_2_score(self):
        """Increment team 2 score
        """
        self.team_2_score_value += 1
        self.team_2_label.config(text=f"Team 2 Score: {self.team_2_score_value}")
        if self.team_2_score_value >= 7:
            self.team_1_button.config(state=tk.DISABLED)
            self.team_2_button.config(state=tk.DISABLED)
            self.next_button.config(state=tk.DISABLED)
            self.timer_label.config(text="Time Left: 0")
            self.cancel_timer()
            messagebox.showinfo("Game Over", "Team 2 Wins!")

    def next_question(self):
        """Move to the next question and update which team holds it
        """
        if not self.timer_id:
            self.start_timer() # start the timer if it's not already running
        if self.current_questions and self.current_question_index < len(self.current_questions):
            question = self.current_questions[self.current_question_index]
            self.current_question_index += 1
            # print(question)
            if self.which_team_holds == 1:
                self.which_team_holds = 2
            else:
                self.which_team_holds = 1
            self.question_label.config(text=question)

    def start_timer(self):
        """Start the countdown timer for the current question
        """
        self.time_left = 60  # 60 seconds for each question
        self.timer_id = None
        self.update_timer()

    def update_timer(self):
        """Update the countdown timer every second
        """
        if self.time_left > 0:
            self.time_left -= 1
            self.timer_label.config(text=f"Time Left: {self.time_left}")
            self.timer_id = self.root.after(1000, self.update_timer)
        else:
            messagebox.showinfo("Time's Up", "Time's up for this question!")
            # we just want to sit here until the user clicks next or the game ends
            self.cancel_timer()

    def cancel_timer(self):
        """Cancel the countdown timer for the current question
        """
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
            self.timer_label.config(text="Time Left: 0")

    def toggle_fullscreen(self):
        """Toggle fullscreen mode for the game window
        """

        if self.fullscreen_var.get():
            self.root.attributes("-fullscreen", True)
            # labels, buttons, etc
            default_font = font.nametofont("TkDefaultFont")
            default_font.configure(size=self.quadruple_font_size)

            # text, entry widgets, etc
            text_font = font.nametofont("TkTextFont")
            text_font.configure(size=self.quadruple_text_font_size)
        else:
            self.root.attributes("-fullscreen", False)
            default_font = font.nametofont("TkDefaultFont")
            default_font.configure(size=self.default_font_size)

            text_font = font.nametofont("TkTextFont")
            text_font.configure(size=self.default_text_font_size)

    def toggle_fullscreen_var(self):
        """Toggle the fullscreen variable for the game window
        """
        self.fullscreen_var.set(not self.fullscreen_var.get())
        self.toggle_fullscreen()

def main():
    """Main function for taglines game
    """
    gui = GUI()
    gui.root.mainloop()

if __name__ == "__main__":
    main()
