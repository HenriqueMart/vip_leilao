import socket
import threading
import time
import datetime # Necessário para registrar data e hora nos logs

# Função de Logs 
def registrar_log(mensagem):
    # Gera o nome do arquivo baseado no item e data atual
    data_log = datetime.datetime.now().strftime("%Y-%m-%d")
    nome_arquivo = f"log_{ITEM_NOME}_{data_log}.txt"

    # Obtém o horário exato do evento
    hora_atual = datetime.datetime.now().strftime("%H:%M:%S")

    # Abre o arquivo em modo 'append' (adicionar) para não apagar registros anteriores
    with open(nome_arquivo, "a", encoding="utf-8") as f:
        f.write(f"[{hora_atual}] {mensagem}\n")


# Configuração Inicial
print("==== Configuração de Leilão ===")
ITEM_NOME = input("Nome do Item: ")
PRECO_INICIAL = float(input("valor inicial: "))
TEMPO_LEILAO = int(input("Tempo de leilão (segundo): "))

# Variável Globais
preco_atual = PRECO_INICIAL
vencedor_atual = "Nenhum"
tempo_restante = TEMPO_LEILAO
leilao_ativo = True

# Registro de Log Inicial
registrar_log(f"INÍCIO DO LEILÃO: Item '{ITEM_NOME}' aberto por R$ {PRECO_INICIAL}")

# Lista de clientes
clients = []
# Protegendo cliente e variáveis
clients_lock = threading.Lock()
leilao_lock = threading.Lock()


def cronometro():
    # Thread Responsável pelo gerenciamento do Time
    global tempo_restante, leilao_ativo
    while tempo_restante > 0:
        time.sleep(1)
        tempo_restante -= 1
        # Avido do tempo de 10 Segundo
        if tempo_restante % 10 == 0:
            broadcast(
                f"TEMPO: {tempo_restante}s restante | Preço Atual: R$ {preco_atual}"
            )
    leilao_ativo = False
    mensagem_final = f"\n=== LEILÃO ENCERRADO ===\nItem: {ITEM_NOME}\nVencedor: {vencedor_atual}\nValor Final: R$ {preco_atual}"
    print(mensagem_final)
    broadcast(mensagem_final)

    # Registro de Log do Encerramento
    registrar_log(f"LEILÃO ENCERRADO: Vencedor: {vencedor_atual} | Valor Final: R$ {preco_atual}")


def broadcast(message):
    if isinstance(message, str):
        message = message.encode()

    with clients_lock:
        for client in clients[:]:
            try:
                client.sendall(message)
            except Exception as e:
                print(f"[ERRO CLIENTE] {e}")
                try:
                    client.shutdown(socket.SHUT_RDWR)
                except:
                    pass
                try:
                    client.close()
                except:
                    pass
                if client in clients:
                    clients.remove(client)


def handle_client(connection, addr):
    global preco_atual, vencedor_atual, tempo_restante

    print(f"[NOVA CONEXÃO] {addr}")
    with clients_lock:
        clients.append(connection)

    connection.sendall(
        f"Bem-vindo! Item: {ITEM_NOME} | Preço: R$ {preco_atual} | Tempo: {tempo_restante}s".encode()
    )

    try:
        nome_raw = connection.recv(1024).decode().strip()

        if nome_raw.startswith("ID:"):
            nome = nome_raw.replace("ID:", "").strip()
        else:
            nome = nome_raw

        print(f"[Identificação] {addr} é {nome}")
        broadcast(f"O participante {nome} entrou no leilão")

        # Registro de Log de Entrada
        registrar_log(f"ENTRADA: O participante '{nome}' (IP: {addr}) conectou-se.")

    except:
        connection.close()
        return

    try:
        while leilao_ativo:
            data = connection.recv(1024)
            if not data:
                break
            try:
                lance = float(data.decode().strip())

                with leilao_lock:  # Sincronia de Concorrência
                    if lance > preco_atual:
                        preco_atual = lance
                        vencedor_atual = str(nome)

                        if tempo_restante < 10:
                            tempo_restante += 15
                            aviso_tempo = "(+15s adicionados!)"
                        else:
                            aviso_tempo = ""

                        msg = f"LANCE ACEITO! novo Preço R$ {preco_atual} por {vencedor_atual}{aviso_tempo}"
                        print(msg)
                        broadcast(msg)

                        # Registro de Log de Lance
                        registrar_log(f"LANCE ACEITO: {vencedor_atual} ofertou R$ {preco_atual} {aviso_tempo}")

                    else:
                        connection.sendall(
                            f"LANCE REJEITADO! o valor R$ {lance} é menor ou igual ao atual.".encode()
                        )
            except ValueError:
                connection.sendall(
                    "ERRO: Digite apenas valores numéricos para o lance.".encode()
                )
    finally:
        with clients_lock:
            if connection in clients:
                clients.remove(connection)
        connection.close()


# Configuração do servidor
address = input("Endereço (default localhost): ") or "localhost"
port = int(input("Porta (default 10000): ") or 10000)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(
    socket.SOL_SOCKET, socket.SO_REUSEADDR, 1
)  # EVITA ERRO NA PORTA OCUPADA
server.bind((address, port))
server.listen()

# Iniciando o Cronômetro antes de aceitar a conexão
threading.Thread(target=cronometro, daemon=True).start()

print(f"[SERVIDOR] Leilão de '{ITEM_NOME}' iniciado em {address}:{port}")

try:
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
        thread.start()
except KeyboardInterrupt:
    print("\n[SERVIDOR ENCERRADO]")
finally:
    server.close()