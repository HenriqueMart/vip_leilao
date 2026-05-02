import socket
import threading
import sys


def escutar_servidor(client_socket):
    # Thread responsável por receber mensagem
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                print("\n[INFOR] Conexão encerrada pelo servidor")
                break
            print(f"\n[ATUALIZAÇÃO] {data.decode()}\nCLIENTE> ", end="")
        except:
            break


address = (
    input("Digite o endereço do servidor (deixe em branco para 'localhost'): ")
    or "localhost"
)
port = input("Digite a porta do servidor (deixe em branco para '10000'): ") or 10000
nick = input("Digite seu nome: ")
port = int(port)
server_address = (address, port)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    client.connect(server_address)
    # Enviando o nome para o servidor
    client.sendall(f"ID:{nick}".encode())

    # Iniciando a Thread para ouvir o servidor
    thread_escuta = threading.Thread(
        target=escutar_servidor, args=(client,), daemon=True
    )
    thread_escuta.start()

    print(f"--- Bem-vindo ao Leilão, {nick}! ---")

    while True:
        # Fica aguardando o Lance
        lance = input("cliente> ")
        if lance.lower() == "sair":
            break
        client.sendall(f"{lance}\n".encode())

except Exception as e:
    print(f"Erro de conexão: {e}")
finally:
    client.close()
    print("Conexão finalizada.")
