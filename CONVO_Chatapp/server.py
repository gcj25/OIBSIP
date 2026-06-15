import socket
import threading

HOST = '127.0.0.1'
PORT = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
nicknames = []

def broadcast(message, sender_conn=None):
    """Send message to all clients except the sender."""
    for client in clients:
        if client != sender_conn:
            try:
                client.send(message)
            except:
                remove_client(client)

def remove_client(client):
    if client in clients:
        index = clients.index(client)
        nickname = nicknames[index]
        clients.remove(client)
        nicknames.remove(nickname)
        client.close()
        broadcast(f"[Server] {nickname} has left the chat.".encode('utf-8'))
        print(f"{nickname} disconnected.")

def handle_client(client, address):
    # First message from client is always the nickname
    try:
        nickname = client.recv(1024).decode('utf-8')
        nicknames.append(nickname)
        clients.append(client)
        print(f"{nickname} connected from {address}")
        broadcast(f"[Server] {nickname} joined the chat!".encode('utf-8'), sender_conn=client)
        client.send("[Server] Connected! Start chatting.".encode('utf-8'))

        while True:
            message = client.recv(2048).decode('utf-8')
            if not message:
                break
            full_message = f"{nickname}: {message}"
            print(full_message)
            # Broadcast to everyone else; sender sees their own message locally
            broadcast(full_message.encode('utf-8'), sender_conn=client)
    except:
        pass
    finally:
        remove_client(client)

print(f"Server running on {HOST}:{PORT}...")
while True:
    client_conn, client_address = server.accept()
    thread = threading.Thread(target=handle_client, args=(client_conn, client_address))
    thread.daemon = True
    thread.start()