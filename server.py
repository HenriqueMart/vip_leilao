#!/usr/bin/env python3
import socket
import threading

# Lista de clientes
clients = []
clients_lock = threading.Lock()


def broadcast(message, sender_conn):
    """Envia mensagem para todos os clientes conectados, exceto o remetente"""
    with clients_lock:
        for client in clients:
            if client != sender_conn:
                try:
                    client.sendall(message)
                except:
                    client.close()
                    clients.remove(client)


def handle_client(connection, client_address):
    print(f"[NOVA CONEXÃO] {client_address}")

    # Adiciona cliente na lista global
    with clients_lock:
        clients.append(connection)

    try:
        while True:
            data = connection.recv(1024)
            if not data:
                break

            mensagem = data.decode()
            print(f"[{client_address}] {mensagem}")

            # Broadcast para os outros clientes
            broadcast(f"{client_address}: {mensagem}".encode(), connection)

    except Exception as e:
        print(f"[ERRO] {client_address}: {e}")

    finally:
        print(f"[DESCONECTADO] {client_address}")

        # Remove cliente da lista
        with clients_lock:
            if connection in clients:
                clients.remove(connection)

        connection.close()


# Configuração do servidor
address = input("Endereço (default localhost): ") or 'localhost'
port = int(input("Porta (default 10000): ") or 10000)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((address, port))
server.listen()

print(f"[SERVIDOR] Escutando em {address}:{port}")

try:
    while True:
        connection, client_address = server.accept()

        thread = threading.Thread(
            target=handle_client,
            args=(connection, client_address),
            daemon=True
        )
        thread.start()

except KeyboardInterrupt:
    print("\n[ENCERRANDO SERVIDOR]")

finally:
    server.close()
