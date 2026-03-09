import socket
import threading
from datetime import datetime
import logging

# Server bind address and port
HOST = '127.0.0.1'
PORT = 5000

# Configure logging to file and console
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('server.log'),
        logging.StreamHandler()
    ]
)

# Create TCP socket, bind to port, and listen for connections
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)

# Map client sockets to their usernames
clients = {}
logging.info("Server is listening...")


def broadcast(message, sender=None):
    # Add timestamp to message
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    timestamped_message = f"[{timestamp}] {message}"
    logging.info(f"{message}")

    for client in clients:
        if client != sender:
            client.send(timestamped_message.encode())


def handle_client(client_socket, address):

    # Logs new client connection attempts: helps monitor who is trying to connect to the server
    logging.info(f"New connection from {address}")

    client_id = client_socket.recv(1024).decode()
    clients[client_socket] = client_id
    
    # Logs successful user registration: records which users successfully joined the chat
    logging.info(f"User '{client_id}' registered from {address}")

    broadcast(client_id + " joined the chat")

    # Message loop: receive and broadcast until client sends QUIT (/leavechat command)
    while True:
        try:
            message = client_socket.recv(1024).decode()
            message = message.strip()
            if not message:  # Skip empty messages after stripping
                continue
                
            if message == "QUIT":
                break
            broadcast(client_id + ": " + message, client_socket)

        except Exception as e:
            logging.error(f"Error handling message from {client_id} ({address}): {e}")
            break

    broadcast(client_id + " left the chat")
    logging.info(f"User '{client_id}' disconnected from {address}")

    del clients[client_socket]
    client_socket.close()


# Accept connections and create a thread for each client
while True:
    try:
        client_socket, address = server.accept()
        threading.Thread(target=handle_client, args=(client_socket, address)).start()

    except Exception as e:
        logging.error(f"Error accepting client connection: {e}")