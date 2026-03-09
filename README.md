Simple Chat Application 

Author:- Mayank Singh Tomar
Computer Networks – B.Tech Semester 6

Project Overview:-
This project is a multi-client chat application built using Python and TCP socket programming.
Multiple users can connect to a server and send messages to each other in real time through the terminal.
The project demonstrates basic networking concepts like client–server communication and multi-threading.

How It Works
The system has two parts:

Server
The server manages the chat.
Accepts connections from clients
Keeps track of connected users
Sends messages to all users
Notifies when users join or leave

Client
The client is used by each user.
It allows users to:
Connect to the server
Choose a username
Send messages
Receive messages

Project Structure
chat-app
│
├── server
│   └── server.py
│
├── client
│   └── client.py
│
└── README.md

How to Run
Start Server
cd server
python server.py
Start Client

Open another terminal:
cd client
python client.py
Enter username and start chatting.

Technologies Used:-
Python
TCP Socket Programming
Multi-threading

What I Learned:-
How computers communicate using sockets
Client–server architecture
Handling multiple users using threads
Real-time messaging systems
