import time
import tkinter as tk
from inventory import Inventory
from gui import InventoryGUI

def intro():
    print("MiniMarket Inventory - memuat...", end="", flush=True)
    time.sleep(0.4)
    print(" siap")

def run():
    intro()
    inv = Inventory()
    root = tk.Tk()
    InventoryGUI(root, inv)
    root.mainloop()

if __name__ == "__main__":
    run()
