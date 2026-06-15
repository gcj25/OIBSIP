# CONVO — Real-Time Chat Application

A real-time multi-user chat application built using Python sockets and a Tkinter GUI, enabling seamless communication between multiple clients over a local network.

---

## Features

* Dark-themed Tkinter graphical interface
* Real-time messaging using Python sockets
* Supports multiple users simultaneously
* Scrollable chat area displaying full message history
* Color-coded messages for better readability
* Automatic scrolling to the latest message
* Nickname-based user identification
* Server-client architecture for efficient communication

---

## Message Color Coding

| Message Type          | Color |
| --------------------- | ----- |
| Your messages         | Blue  |
| Other users' messages | White |
| Server notifications  | Green |

---

## How to Run

### Step 1 — Clone the repository

```bash
git clone https://github.com/gcj25/OIBSIP.git
cd OIBSIP/convo_chatapp
```

### Step 2 — Create and activate a virtual environment

```bash
python -m venv venv
```

Activate it:

* **Windows:**

```bash
venv\Scripts\activate
```

* **Mac/Linux:**

```bash
source venv/bin/activate
```

You should see `(venv)` appear at the beginning of your terminal.

### Step 3 — Install dependencies

This project uses only Python's built-in libraries and Tkinter.

No additional packages are required.

> **Note:** Tkinter comes pre-installed with most Python distributions.

### Step 4 — Start the server

Open a terminal and run:

```bash
python server.py
```

You should see:

```text
Server running on 127.0.0.1:5555...
```

The server is now ready to accept client connections.

### Step 5 — Launch client instances

Open one or more terminals and run:

```bash
python client.py
```

Each client window will:

* Ask for a nickname
* Connect to the server
* Join the chat room instantly

Open multiple client windows to simulate multiple users chatting simultaneously.

---

## File Structure

## File Structure

```text
convo_chatapp/
├── server.py     # Handles client connections and broadcasts messages
├── client.py     # Tkinter GUI chat client
├── .gitignore    # Prevents unnecessary files from being tracked
└── README.md     # Project documentation
```
---

## How It Works

| Component            | Implementation                                                |
| -------------------- | ------------------------------------------------------------- |
| Networking           | Python `socket` module enables server-client communication    |
| Multi-user Support   | `threading` handles multiple clients concurrently             |
| GUI                  | `Tkinter` provides an interactive chat interface              |
| Message Broadcasting | Server relays messages to all connected clients               |
| Safe GUI Updates     | `root.after()` updates the GUI safely from background threads |

---

## Technical Challenges Solved

| Problem                                      | Solution                                                                      |
| -------------------------------------------- | ----------------------------------------------------------------------------- |
| `NameError: name 'chat_area' is not defined` | Encapsulated widgets inside a `ChatApp` class to ensure proper initialization |
| Messages not appearing from other users      | Used `root.after(0, ...)` for thread-safe GUI updates                         |
| Own messages not visible                     | Client displays local messages while server broadcasts to others              |
| GUI freezing during communication            | Implemented background receive threads using `threading`                      |

---

## Development Setup

Create a `.gitignore` file to exclude generated files and virtual environments:

```gitignore
venv/
__pycache__/
*.pyc
```

This ensures that only the source code and documentation are pushed to GitHub, keeping the repository lightweight and professional.

## Tech Stack

* **Python 3.x**
* **Tkinter** — Graphical User Interface
* **Socket** — Real-time networking
* **Threading** — Concurrent client handling
* **Queue (Optional)** — Event management
* **Standard Python Libraries**

---

## Future Enhancements

* Private messaging between users
* File sharing support
* Emoji integration
* Chat room functionality
* User authentication and login system
* End-to-end message encryption

---

## Author

**Grace Catherine J**
GitHub: https://github.com/gcj25

---

## License

This project is open source under the MIT License.
