#!/usr/bin/env python3
"""
Connects to server and sends user input until 'quit'.
"""

import socket

HOST = "127.0.0.1"
PORT = 65432


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        try:
            client.connect((HOST, PORT))
            print(f"[CLIENT 1] Connected to {HOST}:{PORT}")
        except ConnectionRefusedError:
            print("[CLIENT 1] Connection refused. Is the server running?")
            return
        except Exception as e:
            print(f"[CLIENT 1] Connection error: {e}")
            return

        while True:
            text = input("Enter message (type 'quit' to exit): ").strip()
            if not text:
                continue

            client.sendall((text + "\n").encode("utf-8"))

            data = client.recv(1024)
            if not data:
                print("[CLIENT 1] Server closed the connection.")
                break

            print("Server:", data.decode("utf-8", errors="ignore").strip())

            if text.lower() == "quit":
                print("[CLIENT 1] Quit requested, closing.")
                break


if __name__ == "__main__":
    main()
