import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import numpy as np
import hashlib
import os


# ---------------- ENCRYPT ----------------
def encrypt_image(path, key):
    img = Image.open(path)
    arr = np.array(img).astype(np.int16)

    encrypted = (arr + key) % 256

    np.random.seed(key)
    np.random.shuffle(encrypted)

    output_path = os.path.join(os.path.dirname(path), "encrypted.png")
    Image.fromarray(encrypted.astype('uint8')).save(output_path)

    return output_path


# ---------------- DECRYPT ----------------
def decrypt_image(path, key):
    img = Image.open(path)
    arr = np.array(img).astype(np.int16)

    np.random.seed(key)
    indices = np.arange(len(arr))
    np.random.shuffle(indices)

    unshuffled = np.zeros_like(arr)
    unshuffled[indices] = arr

    decrypted = (unshuffled - key) % 256

    output_path = os.path.join(os.path.dirname(path), "decrypted.png")
    Image.fromarray(decrypted.astype('uint8')).save(output_path)

    return output_path


# ---------------- UI FUNCTIONS ----------------
def select_file():
    file_path = filedialog.askopenfilename(filetypes=[("PNG Images", "*.png")])
    entry_file.delete(0, tk.END)
    entry_file.insert(0, file_path)


def generate_key(password):
    return int(hashlib.sha256(password.encode()).hexdigest(), 16) % 256


def encrypt_action():
    path = entry_file.get()
    password = entry_password.get()

    if not path or not password:
        messagebox.showerror("Error", "Select file and enter password")
        return

    key = generate_key(password)
    output = encrypt_image(path, key)

    messagebox.showinfo("Success", f"Encrypted saved at:\n{output}")


def decrypt_action():
    path = entry_file.get()
    password = entry_password.get()

    if not path or not password:
        messagebox.showerror("Error", "Select file and enter password")
        return

    key = generate_key(password)
    output = decrypt_image(path, key)

    messagebox.showinfo("Success", f"Decrypted saved at:\n{output}")


# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.title("Image Encryption Tool")
root.geometry("400x250")
root.resizable(False, False)


# File Selection
tk.Label(root, text="Select Image (PNG):").pack(pady=5)
entry_file = tk.Entry(root, width=40)
entry_file.pack()
tk.Button(root, text="Browse", command=select_file).pack(pady=5)


# Password
tk.Label(root, text="Enter Password:").pack(pady=5)
entry_password = tk.Entry(root, show="*", width=30)
entry_password.pack()


# Buttons
tk.Button(root, text="Encrypt", bg="green", fg="white", width=15, command=encrypt_action).pack(pady=10)
tk.Button(root, text="Decrypt", bg="blue", fg="white", width=15, command=decrypt_action).pack()


root.mainloop()
