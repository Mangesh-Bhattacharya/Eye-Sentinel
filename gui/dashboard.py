import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
import numpy as np
from PIL import Image, ImageTk
import sqlite3
import os

# Import necessary modules for eye detection and recognition
from app.detection import detect_eyes
from recognition import recognize_eye
from database import connect_database

# Initialize the Tkinter window
root = tk.Tk()
root.title("EyeSentinel Dashboard")
root.geometry("600x400")

# Store the image and extracted eye features globally for later processing
current_image_path = ""
current_image = None

# Function to upload an image and display it in the dashboard
def upload_image():
    global current_image_path, current_image

    # Open file dialog to choose image
    file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg;*.png;*.jpeg")])
    if file_path:
        current_image_path = file_path
        img = cv2.imread(file_path)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        # Resize image to fit the dashboard window
        img_pil = Image.fromarray(img)
        img_pil = img_pil.resize((400, 300))  # Resize for display
        current_image = ImageTk.PhotoImage(img_pil)

        # Display the image in the GUI
        img_label.config(image=current_image)
        img_label.image = current_image

# Function to detect and recognize the eyes
def detect_and_recognize():
    global current_image_path

    if not current_image_path:
        messagebox.showerror("Error", "Please upload an image first.")
        return

    # Step 1: Eye detection
    eyes = detect_eyes(current_image_path)
    if eyes is None:
        messagebox.showerror("Error", "No eyes detected in the image.")
        return

    # Step 2: Recognition (matching with the database)
    recognized_identity = recognize_eye(eyes)
    if recognized_identity:
        messagebox.showinfo("Recognition Result", f"Identified as: {recognized_identity}")
    else:
        messagebox.showinfo("Recognition Result", "No match found in the database.")

    # Step 3: Save eye data to the database
def close_application():
    root.quit()

# Layout of the dashboard
frame = tk.Frame(root)
frame.pack(pady=20)

# Image display label
img_label = tk.Label(frame)
img_label.grid(row=0, column=0, columnspan=3)

# Upload image button
upload_button = tk.Button(root, text="Upload Image", command=upload_image, width=20)
upload_button.pack(pady=10)

# Detect and Recognize button
detect_button = tk.Button(
    root, text="Detect and Recognize", command=detect_and_recognize, width=20)
detect_button.pack(pady=10)

# Exit button
exit_button = tk.Button(root, text="Exit", command=close_application, width=20)
exit_button.pack(pady=10)

# Run the Tkinter main loop
root.mainloop()
