import socket
import threading

# Server address to connect to
HOST = '127.0.0.1'
PORT = 5000

# Connect to chat server and send username
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
name = input("Enter your name: ")
client.send(name.encode())

# Listen for incoming messages and print them
def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            print("\n" + message)
            
        except:
            break

# Read user input and send to server; /leavechat sends QUIT and exits.
def send():
    while True:
        message = input("You: ")
        if message == "/leavechat":
            client.send("QUIT".encode())
            break
        client.send(message.encode())
    client.close()
    
threading.Thread(target=receive).start()
send()