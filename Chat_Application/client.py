import socket
import threading
import tkinter as tk
from tkinter import messagebox
from encryption import encrypt_message, decrypt_message

HOST = '127.0.0.1'
PORT = 5000

class ChatApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Advanced Chat App")

        self.username = ""

        self.login_screen()

        self.window.mainloop()

    def login_screen(self):
        self.clear()

        tk.Label(self.window, text="Username").pack()
        self.username_entry = tk.Entry(self.window)
        self.username_entry.pack()

        tk.Button(self.window, text="Enter Chat", command=self.start_chat).pack()

    def start_chat(self):
        self.username = self.username_entry.get()

        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect((HOST, PORT))
        self.sock.send(self.username.encode())

        self.chat_screen()
        threading.Thread(target=self.receive).start()

    def chat_screen(self):
        self.clear()

        self.text_area = tk.Text(self.window)
        self.text_area.pack()

        self.message_entry = tk.Entry(self.window)
        self.message_entry.pack()

        tk.Button(self.window, text="Send", command=self.send_message).pack()

    def send_message(self):
        message = f"{self.username}: {self.message_entry.get()}"
        encrypted = encrypt_message(message)
        self.sock.send(encrypted)
        self.message_entry.delete(0, tk.END)

    def receive(self):
        while True:
            try:
                message = self.sock.recv(1024)
                decrypted = decrypt_message(message)
                self.text_area.insert(tk.END, decrypted + "\n")
            except:
                break

    def clear(self):
        for widget in self.window.winfo_children():
            widget.destroy()

ChatApp()
