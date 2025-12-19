"""
App is the main container of the system.
When it is constructed creates grid, widgets, and all global variables

ttk - Add themes to the tk widgets (Notebook)
filedialog - Open files
dbfread - Read DBF files
"""

import os
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from tkinter.font import Font


class App(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)

        # Fonts
        self.title_font = Font(family="Times", size=16)
        self.msg_font = Font(family="System", size=12)
        self.normal_font = Font(family="Times", size=12)

        # Variables
        self.var1_tab1 = tk.StringVar(
            value="ttn-account-v2.s6SeXnXz3igcEMNHGOiwuEguO-DDFDo0-d2dL-MNnF4"
        )
        self.var2_tab1 = tk.StringVar(value="lcd_mapper_app")

        self.grid()

        # Tabs container
        self.container_tabs = ttk.Notebook(self, width=1200, height=550)
        self.container_tabs.grid(row=0, column=0, padx=5, pady=5)

        self.create_tabs()

    ##########################
    # Tabs related Functions #
    ##########################
    def create_tabs(self):
        self.add_tab1()

    #########
    # Tab 1 #
    #########
    def add_tab1(self):
        self.tab1_frame = tk.Frame(self.container_tabs)
        self.container_tabs.add(self.tab1_frame, text="Read from ttn")
        self.container_tabs.grid(columnspan=5, rowspan=15)

        rowcount = 0

        # Title
        title_tab1 = tk.Label(
            self.tab1_frame, text="Data", font=self.title_font
        )
        title_tab1.grid(row=rowcount, column=0, padx=5, pady=5, sticky=tk.W)
        rowcount += 1

        # TTN Account Key
        l4_tab1 = tk.Label(
            self.tab1_frame,
            text="TTN-Account Key:",
            font=self.normal_font
        )
        l4_tab1.grid(row=rowcount, column=0, sticky=tk.W, padx=5, pady=5)

        self.e1_tab1 = tk.Entry(
            self.tab1_frame,
            textvariable=self.var1_tab1,
            width=55
        )
        self.e1_tab1.grid(row=rowcount, column=1)
        rowcount += 1

        # Application ID
        l5_tab1 = tk.Label(
            self.tab1_frame,
            text="Application ID:",
            font=self.normal_font
        )
        l5_tab1.grid(row=rowcount, column=0, sticky=tk.W, padx=5, pady=5)

        self.e2_tab1 = tk.Entry(
            self.tab1_frame,
            textvariable=self.var2_tab1,
            width=55
        )
        self.e2_tab1.grid(row=rowcount, column=1, sticky=tk.W)
        rowcount += 1

        # Generate DB
        l1_tab1 = tk.Label(
            self.tab1_frame,
            text="Generate new database in file",
            font=self.normal_font
        )
        l1_tab1.grid(row=rowcount, column=0, sticky=tk.W, padx=5, pady=5)
        rowcount += 1

        # Load DB
        l2_tab1 = tk.Label(
            self.tab1_frame,
            text="Load database file",
            font=self.normal_font
        )
        l2_tab1.grid(row=rowcount, column=0, sticky=tk.W, padx=5, pady=5)
        rowcount += 1

        # Update DB
        l3_tab1 = tk.Label(
            self.tab1_frame,
            text="Update database file:",
            font=self.normal_font
        )
        l3_tab1.grid(row=rowcount, column=0, sticky=tk.W, padx=5, pady=5)

    #########################
    # Shared by top windows #
    #########################
    def close_window(self, parent):
        parent.destroy()

