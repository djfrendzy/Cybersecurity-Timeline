import string
import tkinter as tk
from tkinter import messagebox

def is_palindrome(text):
    # Convert to lowercase
    text = text.lower()

    # Remove punctuation and spaces
    cleaned_text = ''.join(char for char in text if char not in string.punctuation and not char.isspace())

    # Check palindrome
    return cleaned_text == cleaned_text[::-1]

def check_palindrome():
    user_input = entry.get()  # Get text from the input box
    if is_palindrome(user_input):
        messagebox.showinfo("Result", f"✅ '{user_input}' is a palindrome!")
    else:
        messagebox.showwarning("Result", f"❌ '{user_input}' is NOT a palindrome.")

# Create main window
window = tk.Tk()
window.title("Palindrome Checker")
window.geometry("400x250")
window.config(bg="#e8f0fe")

# Add label
label = tk.Label(window, text="Enter a word or phrase:", font=("Arial", 12), bg="#e8f0fe")
label.pack(pady=10)

# Input field
entry = tk.Entry(window, font=("Arial", 14), width=30)
entry.pack(pady=10)

# Button
button = tk.Button(window, text="Check", font=("Arial", 12), bg="#4CAF50", fg="white", command=check_palindrome)
button.pack(pady=10)

# Run the GUI
window.mainloop()
