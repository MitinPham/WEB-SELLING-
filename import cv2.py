import cv2
import numpy as np
import tkinter as tk
from PIL import Image, ImageTk

def detect_color(frame):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    # Red color range
    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])
    # Yellow color range
    lower_yellow = np.array([20, 100, 100])
    upper_yellow = np.array([30, 255, 255])
    # Blue color range
    lower_blue = np.array([100, 150, 0])
    upper_blue = np.array([140, 255, 255])

    mask_red1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask_red2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask_red = mask_red1 + mask_red2
    mask_yellow = cv2.inRange(hsv, lower_yellow, upper_yellow)
    mask_blue = cv2.inRange(hsv, lower_blue, upper_blue)

    red_count = cv2.countNonZero(mask_red)
    yellow_count = cv2.countNonZero(mask_yellow)
    blue_count = cv2.countNonZero(mask_blue)

    if red_count > yellow_count and red_count > blue_count and red_count > 500:
        return "Đỏ"
    elif yellow_count > red_count and yellow_count > blue_count and yellow_count > 500:
        return "Vàng"
    elif blue_count > red_count and blue_count > yellow_count and blue_count > 500:
        return "Xanh dương"
    else:
        return "Không xác định"

class ColorClassifierApp:
    def __init__(self, window):
        self.window = window
        self.window.title("Phân loại màu sắc qua camera")
        self.label = tk.Label(window, text="Màu sắc: ", font=("Arial", 20))
        self.label.pack()
        self.canvas = tk.Label(window)
        self.canvas.pack()
        self.cap = cv2.VideoCapture(0)
        self.update_frame()

    def update_frame(self):
        ret, frame = self.cap.read()
        if ret:
            color = detect_color(frame)
            self.label.config(text=f"Màu sắc: {color}")
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            self.canvas.imgtk = imgtk
            self.canvas.configure(image=imgtk)
        self.window.after(30, self.update_frame)

    def __del__(self):
        if self.cap.isOpened():
            self.cap.release()

if __name__ == "__main__":
    root = tk.Tk()
    app = ColorClassifierApp(root)
    root.mainloop()