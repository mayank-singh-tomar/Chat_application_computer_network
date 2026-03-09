import socket
import threading
from colorama import Fore, Style, init

init(autoreset=True)

SERVER_IP = "127.0.0.1"
PORT = 5555


def receive_messages(sock):

    while True:
        try:
            message = sock.recv(1024).decode()

            if not message:
                break

            print(Fore.CYAN + "\n" + message)
            print(Fore.YELLOW + "You: ", end="", flush=True)

        except:
            print(Fore.RED + "\nDisconnected from server")
            sock.close()
            break


def start_client():
    print(Fore.GREEN + "      TERMINAL CHAT APP")
 
    username = input("Enter username: ")

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((SERVER_IP, PORT))
        print(Fore.GREEN + "Connected to server\n")
    except:
        print(Fore.RED + "Connection failed")
        return

    client.send(f"JOIN {username}".encode())

    thread = threading.Thread(target=receive_messages, args=(client,))
    thread.daemon = True
    thread.start()

    while True:

        message = input(Fore.YELLOW + "You: ")

        if message == "/quit":
            client.send("QUIT".encode())
            print(Fore.RED + "Leaving chat...")
            break

        elif message == "/users":
            client.send("USERS".encode())

        else:
            client.send(f"MSG {message}".encode())


if __name__ == "__main__":
    start_client()