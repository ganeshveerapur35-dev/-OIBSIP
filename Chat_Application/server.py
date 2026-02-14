import socket
import threading
from encryption import encrypt_message, decrypt_message

HOST = '127.0.0.1'
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
usernames = []

def broadcast(message):
    for client in clients:
        try:
            client.send(message)
        except:
            pass

def handle(client):
    while True:
        try:
            # Receive encrypted message
            message = client.recv(1024)

            if not message:
                break

            # Decrypt safely
            try:
                decrypted = decrypt_message(message)
                print("Message:", decrypted)
            except:
                print("Decryption failed")
                continue

            # Broadcast encrypted message to all clients
            broadcast(message)

        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()

            username = usernames[index]
            usernames.remove(username)
            print(f"{username} disconnected")
            break

def receive():
    print("Server Running...")
    while True:
        client, address = server.accept()
        print(f"Connected with {address}")

        # Receive username (not encrypted)
        username = client.recv(1024).decode()

        usernames.append(username)
        clients.append(client)

        print(f"Username: {username}")

        thread = threading.Thread(target=handle, args=(client,))
        thread.start()

receive()
