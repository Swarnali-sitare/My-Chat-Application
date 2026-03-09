## Project Overview

This chat application allows multiple users to connect to a central server and exchange messages in real-time. It's a great learning project for understanding network programming, socket communication, and concurrent client handling in Python.

## Features

- **Multi-client support** - Handle multiple users chatting simultaneously
- **Real-time messaging** - Messages are instantly broadcast to all connected clients
- **Message timestamps** - Every message includes a timestamp showing when it was sent
- **Server logging** - Comprehensive logging system that saves events to `server.log` and displays them in the console
- **Graceful disconnection** - Users can leave using `/leavechat` command
- **Thread-based architecture** - Each client connection runs in its own thread for concurrent handling
- **Error handling** - Robust error handling for connection issues and message processing

## Tech Stack

- **Python 3** - Core programming language
- **socket** - Python module for network communication
- **threading** - Python module for concurrent client handling
- **logging** - Python module for server event tracking
- **datetime** - Python module for showing message timestamps

## Project Structure

```
chat-app/
├── server.py          # Server application
├── client.py          # Client application
├── server.log         # Server log file (created automatically when conversation starts)
└── README.md          
```

### Prerequisites

- Python 3.6 or higher

### How To Run

1. **Clone or download the project**
   ```bash
   cd chat-app
   ```

2. **Start the server**
   ```bash
   python3 server.py
   ```
   You should see: `Server is listening...`

3. **Start clients** (in separate terminal windows)
   ```bash
   python3 client.py
   ```
   Enter your name when prompted, then start chatting!

4. **To exit a client**
   - Type `/leavechat` in the client terminal
   - The client will disconnect from the server

5. **To stop the server**
   - Press `Ctrl+C` in the server terminal
   - All connected clients will be disconnected

## Usage Guide

1. **Launch the server first** - Run `python3 server.py` in one terminal
2. **Connect clients** - Run `python3 client.py` in multiple terminals (one per user)
3. **Enter your name** - When prompted, type your username
4. **Start chatting** - Type messages and press Enter to send
5. **Leave the chat** - Type `/leavechat` to disconnect gracefully

### How It Works

- Messages you send are broadcast to all other connected users
- Messages from others appear automatically in your terminal
- All messages include timestamps showing when they were sent
- The server logs all activity to `server.log` for monitoring

## System Design / Architecture

The application follows a **client-server architecture** with the following design decisions:

**Server-side:**
- Uses TCP sockets for reliable, connection-oriented communication
- Thread-per-client model - each connected client gets its own thread
- Central message broadcasting - server receives messages and forwards them to all other clients
- Client management - Uses dictionary to map socket connections to usernames for easy lookup

**Client-side:**
- Separate threads for sending and receiving - allows simultaneous input and message display
- Blocking I/O - uses blocking socket operations for simplicity
- Simple command interface - `/leavechat` triggers graceful disconnection

## Protocols

### Connection Flow

1. **Client connects** - Client creates socket and connects to server at `127.0.0.1:5000`
2. **Username exchange** - Client immediately sends their id to server
3. **Server registration** - Server stores client socket and id in `clients` dictionary
4. **Join notification** - Server broadcasts e.g.: "Swarnali joined the chat" to all clients
5. **Thread creation** - Server spawns a new thread to handle this client

### Message Flow

1. **User types message** - Client reads input from terminal
2. **Send to server** - Client encodes and sends message via socket
3. **Server receives** - Server's thread receives the message
4. **Broadcast** - Server adds timestamp and sends to all other clients (not the sender)
5. **Clients display** - All other clients receive and print the message

### Disconnection Flow

1. **User types `/leavechat`** - Client sends "QUIT" command to server
2. **Server cleanup** - Server removes client from dictionary and closes socket
3. **Broadcast leave message** - Server notifies all remaining clients
4. **Thread exits** - Client's handler thread terminates

## Future Improvements

Here are some enhancements that could make this project even better:

- **Persistent chat history** - Save messages to a database or file so new users can see previous conversations
- **User list command** - Add `/users` command to show who's currently online
- **Emoji support** - Better handling and display of emojis in messages
- **Private messaging** - Allow users to send direct messages to specific users
- **Message formatting** - Support for bold, italic, or colored text
- **File sharing** - Enable users to send files to each other
