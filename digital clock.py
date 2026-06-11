import tkinter as tk
from time import strftime

def update_time():
    # Format the current time string (change %I to %H for 24-hour format)
    string_time = strftime('%I:%M:%S %p')
    
    # Update the text label
    clock_label.config(text=string_time)
    
    # Call this function again after 1000ms (1 second)
    clock_label.after(1000, update_time)

# Initialize the main window
root = tk.Tk()
root.title("Digital Clock")

# Configure the look of the numbers
clock_label = tk.Label(
    root, 
    font=('calibri', 50, 'bold'), 
    background='black', 
    foreground='white'
)

# Position the clock in the window
clock_label.pack(anchor='center')

# Run the update function once to kick off the loop
update_time()

# Keep the window open
root.mainloop()