import socket
import threading
import tkinter as tk
from tkinter import simpledialog, scrolledtext, messagebox

HOST = '127.0.0.1'
PORT = 5555


class ConvoChatApp:
    """
    All GUI widgets and socket logic live inside this class.
    This means the receive() thread can safely access self.chat_area
    without any NameError — it's always defined before the thread starts.
    """

    def __init__(self, root):
        self.root = root
        self.root.title("Chat App")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        # Ask for nickname before building the rest of the UI
        self.nickname = simpledialog.askstring(
            "Nickname", "Enter your nickname:", parent=self.root
        )
        if not self.nickname or not self.nickname.strip():
            self.nickname = "Anonymous"
        self.nickname = self.nickname.strip()
        self.root.title(f"Chat App — {self.nickname}")

        self._build_ui()
        self._connect()

    # ------------------------------------------------------------------ #
    #  UI
    # ------------------------------------------------------------------ #
    def _build_ui(self):
        # Header
        header = tk.Label(
            self.root, text="💬 Chat Room",
            bg="#313244", fg="#cdd6f4",
            font=("Segoe UI", 14, "bold"), pady=10
        )
        header.pack(fill=tk.X)

        # Chat display area
        self.chat_area = scrolledtext.ScrolledText(
            self.root,
            state=tk.DISABLED,
            bg="#181825", fg="#cdd6f4",
            font=("Consolas", 11),
            wrap=tk.WORD,
            bd=0, padx=10, pady=10
        )
        self.chat_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10, 5))

        # Colour tags
        self.chat_area.tag_config("server", foreground="#a6e3a1", font=("Consolas", 11, "italic"))
        self.chat_area.tag_config("self",   foreground="#89b4fa", font=("Consolas", 11, "bold"))
        self.chat_area.tag_config("other",  foreground="#cdd6f4")

        # Input row
        input_frame = tk.Frame(self.root, bg="#1e1e2e")
        input_frame.pack(fill=tk.X, padx=10, pady=(0, 10))

        self.msg_entry = tk.Entry(
            input_frame,
            bg="#313244", fg="#cdd6f4",
            insertbackground="#cdd6f4",
            font=("Segoe UI", 12),
            bd=0, relief=tk.FLAT
        )
        self.msg_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8, padx=(0, 8))
        self.msg_entry.bind("<Return>", self._send_message)
        self.msg_entry.focus()

        send_btn = tk.Button(
            input_frame, text="Send",
            bg="#89b4fa", fg="#1e1e2e",
            font=("Segoe UI", 11, "bold"),
            bd=0, padx=16, pady=8,
            cursor="hand2",
            activebackground="#74c7ec",
            command=self._send_message
        )
        send_btn.pack(side=tk.RIGHT)

    # ------------------------------------------------------------------ #
    #  Networking
    # ------------------------------------------------------------------ #
    def _connect(self):
        try:
            self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client.connect((HOST, PORT))
            # Send nickname immediately — server expects this as the first message
            self.client.send(self.nickname.encode('utf-8'))
        except ConnectionRefusedError:
            messagebox.showerror("Connection failed", f"Cannot reach server at {HOST}:{PORT}.\nMake sure server.py is running first.")
            self.root.destroy()
            return

        # Start background thread to listen for incoming messages
        recv_thread = threading.Thread(target=self._receive, daemon=True)
        recv_thread.start()

    def _receive(self):
        """Runs in a background thread. Posts messages to the GUI via root.after()."""
        while True:
            try:
                message = self.client.recv(2048).decode('utf-8')
                if not message:
                    break
                # Schedule GUI update on the main thread — thread-safe
                self.root.after(0, self._display_message, message)
            except:
                break

    # ------------------------------------------------------------------ #
    #  Message helpers
    # ------------------------------------------------------------------ #
    def _send_message(self, event=None):
        message = self.msg_entry.get().strip()
        if not message:
            return
        self.msg_entry.delete(0, tk.END)
        try:
            self.client.send(message.encode('utf-8'))
            # Show own message immediately (server only echoes to others)
            self._display_message(f"{self.nickname}: {message}", tag="self")
        except:
            self._display_message("[Error] Could not send message.", tag="server")

    def _display_message(self, message, tag=None):
        """Append a message to the chat area. Always called on the main thread."""
        self.chat_area.config(state=tk.NORMAL)

        # Auto-detect tag if not provided
        if tag is None:
            if message.startswith("[Server]"):
                tag = "server"
            elif message.startswith(f"{self.nickname}:"):
                tag = "self"
            else:
                tag = "other"

        self.chat_area.insert(tk.END, message + "\n", tag)
        self.chat_area.config(state=tk.DISABLED)
        self.chat_area.see(tk.END)          # auto-scroll to latest message


# ------------------------------------------------------------------ #
#  Entry point
# ------------------------------------------------------------------ #
if __name__ == "__main__":
    root = tk.Tk()
    app = ConvoChatApp(root)
    root.mainloop()