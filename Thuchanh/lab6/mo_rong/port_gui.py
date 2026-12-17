import tkinter as tk
import socket
from os import getenv

PORT = int(getenv("LAB6_PORT", "8080"))
HOST = "127.0.0.1"


def scan():
    result.delete("1.0", tk.END)
    for port in [80, 443, PORT]:
        try:
            with socket.create_connection((HOST, port), timeout=3):
                status = "OPEN"
        except ConnectionRefusedError:
            status = "CLOSED (refused)"
        except OSError as error:
            status = f"UNKNOWN ({error})"
        result.insert(tk.END, f"{HOST}:{port} -> {status}\n")


root = tk.Tk()
root.title("Lab 6 - Port Scanner")
root.geometry("500x250")
button = tk.Button(root, text="Quet", command=scan)
button.pack(pady=10)
result = tk.Text(root, height=8, width=55)
result.pack(padx=10, pady=10)
root.mainloop()