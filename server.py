#!/usr/bin/env python3
"""
Uses a helper function to handle each client connection.
"""
import socket

HOST = "127.0.0.1"
PORT = 65432


def handle_client(client_socket: socket.socket, addr) -> None:
    print(f"[SERVER 3] Handling client {addr}")

    with client_socket:
        while True:
            data = client_socket.recv(1024)
            if not data:
                print(f"[SERVER 3] Client {addr} disconnected.")
                break

            msg = data.decode("utf-8", errors="ignore").strip()
            print(f"[SERVER 3] Received from {addr}: {msg}")

            if msg.lower() == "quit":
                client_socket.sendall(b"[SERVER 3] Bye!\n")
                break
            else:
                reply = f"[SERVER 3] Echo: {msg}\n"
                client_socket.sendall(reply.encode("utf-8"))

    print(f"[SERVER 3] Finished handling {addr}")


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        print(f"[SERVER 3] Listening on {HOST}:{PORT}")

        while True:
            try:
                client_socket, addr = s.accept()
                handle_client(client_socket, addr)
            except KeyboardInterrupt:
                print("\n[SERVER 3] Stopping server due to keyboard interrupt.")
                break


if __name__ == "__main__":
    main()
