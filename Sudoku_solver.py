# -*- coding: utf-8 -*-
"""
Created on Fri Dec 30 17:18:49 2022

Copyright (c) 2026, Campolo Marco
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

  * Redistributions of source code must retain the above copyright notice,
    this list of conditions and the following disclaimer.
  * Redistributions in binary form must reproduce the above copyright
    notice, this list of conditions and the following disclaimer in the
    documentation and/or other materials provided with the distribution.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE
LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
POSSIBILITY OF SUCH DAMAGE.

"""

#----------------------------------------
# Sudoku Solver
# 
#----------------------------------------
# Author : Marco Campolo 2026/06/13

import tkinter as tk
from tkinter import messagebox
import copy

# The initial puzzle data
INITIAL_GRID = [
    [1, 5, 0, 0, 9, 2, 0, 0, 0],
    [3, 0, 0, 0, 7, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 7, 5, 3],
    [0, 0, 0, 5, 2, 4, 6, 0, 9],
    [0, 0, 0, 0, 0, 0, 5, 0, 0],
    [0, 4, 0, 0, 6, 3, 8, 0, 7],
    [4, 0, 0, 0, 0, 8, 0, 0, 0],
    [6, 0, 3, 0, 4, 0, 1, 0, 0],
    [0, 0, 8, 6, 0, 0, 3, 0, 0]
]

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Visualizer")
        
        # Keep track of the working board and the GUI labels
        self.board = copy.deepcopy(INITIAL_GRID)
        self.cells = [[None for _ in range(9)] for _ in range(9)]
        
        self.create_grid()
        self.create_buttons()

    def create_grid(self):
        # A background frame to help draw the grid lines
        grid_frame = tk.Frame(self.root, bg="black", bd=2)
        grid_frame.pack(padx=20, pady=20)

        for i in range(9):
            for j in range(9):
                # Calculate padding to create thicker borders for the 3x3 subgrids
                pad_bottom = 3 if i % 3 == 2 and i != 8 else 1
                pad_right = 3 if j % 3 == 2 and j != 8 else 1
                pad_top = 3 if i == 0 else 1
                pad_left = 3 if j == 0 else 1

                # Frame for individual cell
                cell_frame = tk.Frame(grid_frame, bg="white", width=45, height=45)
                cell_frame.grid(row=i, column=j, 
                                padx=(pad_left, pad_right), 
                                pady=(pad_top, pad_bottom))
                cell_frame.grid_propagate(False) # Prevent frame from shrinking to fit text

                # Determine styling based on whether it's an initial number or empty
                val = self.board[i][j]
                text = str(val) if val != 0 else ""
                text_color = "blue" if val != 0 else "black"
                font_style = ("Arial", 18, "bold") if val != 0 else ("Arial", 18, "normal")

                # The label that holds the number
                label = tk.Label(cell_frame, text=text, fg=text_color, font=font_style, bg="white")
                label.place(relx=0.5, rely=0.5, anchor="center")
                self.cells[i][j] = label

    def create_buttons(self):
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=(0, 20))

        solve_btn = tk.Button(btn_frame, text="Solve", command=self.on_solve, 
                              font=("Arial", 14, "bold"), bg="#4CAF50", fg="black", width=10)
        solve_btn.pack(side=tk.LEFT, padx=10)

        reset_btn = tk.Button(btn_frame, text="Reset", command=self.on_reset, 
                              font=("Arial", 14), width=10)
        reset_btn.pack(side=tk.RIGHT, padx=10)

    # --- Algorithm Logic ---
    def is_possible(self, row, column, number):
        # Check row
        if number in self.board[row]:
            return False

        # Check column
        for i in range(9):
            if self.board[i][column] == number:
                return False
        
        # Check 3x3 square
        x0 = (column // 3) * 3
        y0 = (row // 3) * 3
        for i in range(3):
            for j in range(3):
                if self.board[y0+i][x0+j] == number:
                    return False
        return True

    def solve(self):
        for row in range(9):
            for column in range(9):
                if self.board[row][column] == 0:
                    for number in range(1, 10):
                        if self.is_possible(row, column, number):
                            self.board[row][column] = number
                            if self.solve():
                                return True
                            self.board[row][column] = 0
                    return False
        return True

    # --- Button Actions ---
    def on_solve(self):
        if self.solve():
            # Update the GUI with the solved board
            for i in range(9):
                for j in range(9):
                    if INITIAL_GRID[i][j] == 0: # Only update cells that were initially empty
                        self.cells[i][j].config(text=str(self.board[i][j]), fg="black")
        else:
            messagebox.showerror("Error", "No solution exists for this board.")

    def on_reset(self):
        # Reset the board array and the GUI
        self.board = copy.deepcopy(INITIAL_GRID)
        for i in range(9):
            for j in range(9):
                val = self.board[i][j]
                if val == 0:
                    self.cells[i][j].config(text="")

if __name__ == "__main__":
    # Initialize the Tkinter window
    root = tk.Tk()
    
    # Optional: Set a fixed window size and make it non-resizable
    root.geometry("550x550")
    root.resizable(False, False)
    
    app = SudokuGUI(root)
    root.mainloop()
