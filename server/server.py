import socket
import threading
from datetime import datetime

HOST = "0.0.0.0"
PORT = 5555

clients = {}
lock = threading.Lock()


def timestamp():
    return datetime.now().strftime("%H:%M:%S")


def broadcast(message, sender=None):
    with lock:
        for client in list(clients.keys()):
            if client != sender:
                try:
                    client.send(message.encode())
                except:
                    remove_client(client)


def remove_client(client):
    with lock:
        username = clients.get(client, "Unknown")

        print(f"[{timestamp()}] {username} disconnected")

        if client in clients:
            del clients[client]

    broadcast(f"[{timestamp()}]  {username} left the chat")

    try:
        client.close()
    except:
        pass


def handle_client(client):

    try:
        data = client.recv(1024).decode()

        if data.startswith("JOIN"):
            username = data.split(" ", 1)[1]

            with lock:
                clients[client] = username

            print(f"[{timestamp()}] {username} joined")

            broadcast(f"[{timestamp()}] {username} joined the chat")

        while True:

            message = client.recv(1024).decode()

            if not message:
                break

            if message.startswith("MSG"):

                text = message.split(" ", 1)[1]
                username = clients[client]

                print(f"[{timestamp()}] {username}: {text}")

                broadcast(f"[{timestamp()}] {username}: {text}", client)

            elif message == "USERS":

                with lock:
                    user_list = ", ".join(clients.values())

                client.send(f"Online users: {user_list}".encode())

            elif message == "QUIT":
                remove_client(client)
                break

    except:
        remove_client(client)


def start_server():

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(20)

    print("   CHAT SERVER STARTED")
    print(f"Listening on port {PORT}\n")

    while True:
        client, addr = server.accept()

        print(f"[{timestamp()}] Connection from {addr}")

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.daemon = True
        thread.start()


if __name__ == "__main__":
    start_server()