# 🔨 VIP Leilão - Sistema de Leilão em Tempo Real via Sockets

Este projeto consiste num sistema de leilão distribuído desenvolvido em **Python**, utilizando a biblioteca `socket` para comunicação e `threading` para gestão de múltiplos clientes em simultâneo. O objetivo é permitir que vários utilizadores disputem um item em tempo real com integridade de dados.

---

## 🚀 Funcionalidades Implementadas

- **Comunicação Multithread:** O servidor gere múltiplos proponentes ligados ao mesmo tempo através de threads independentes.
- **Identificação de Utilizador:** Cada cliente regista um "nickname" ao iniciar a conexão, que é associado a todos os seus lances.
- **Broadcast em Tempo Real:** Sempre que um lance é aceite, o servidor notifica instantaneamente todos os participantes ligados.
- **Controlo de Concorrência:** Implementação de `Locks` para evitar "Race Conditions" (conflitos quando dois lances chegam no mesmo milissegundo).
- **Extensão de Tempo (Sniper Protection):** Regra que adiciona tempo extra (ex: +15s) se um lance for feito nos segundos finais, simulando leilões reais.
- **Robustez de Rede:** Tratamento de erros para `Broken Pipe` e limpeza de conexões inativas.

---

## 📊 Variáveis Globais Utilizadas

Estas são as variáveis que mantêm o estado do leilão no servidor:

| Variável | Tipo | Descrição |
| :--- | :--- | :--- |
| `preco_atual` | `float` | Armazena o valor do lance mais alto aceite. |
| `vencedor_atual` | `string` | Nome do participante que detém o lance vencedor. |
| `tempo_restante` | `int` | Contador regressivo para o encerramento do leilão. |
| `leilao_ativo` | `bool` | Flag que controla se o servidor ainda processa lances. |
| `clients` | `list` | Lista de conexões ativas para envio de mensagens (broadcast). |

---

## 🛠️ Detalhes Técnicos

### 1. Sincronização (`threading.Lock`)
Para garantir que o servidor não se perca ao receber muitos lances ao mesmo tempo, foram utilizados:
- **`leilao_lock`**: Garante que apenas um lance seja validado e gravado por vez.
- **`clients_lock`**: Protege a lista de clientes durante a entrada ou saída de utilizadores, evitando erros de iteração.

### 2. Protocolo de Comunicação
O sistema utiliza **TCP (SOCK_STREAM)**, escolhido pela sua fiabilidade. Em leilões, a ordem dos lances e a confirmação de entrega são cruciais, o que torna o TCP superior ao UDP para esta aplicação.

---

## 🌐 Guia de Configuração de Rede

Para ligar computadores diferentes na mesma rede:

1. **Configuração do Servidor:**
   - Realizar o `bind` no IP `0.0.0.0` para ouvir todas as interfaces.
   - Porta recomendada: `5000` ou `10000`.
   - Comando: `python3 server.py`

2. **Configuração do Cliente:**
   - Endereço: Deve ser o IP local do servidor (verificado via `ip addr`).
   - Porta: Deve coincidir com a do servidor.
   - Comando: `python3 client.py`

---

## 📝 Exemplo de Execução

1. **Servidor:** Inicia o item "Notebook" com lance inicial de R$ 1000.
2. **Cliente 1 (Ariane):** Conecta-se e envia o lance `1200`.
3. **Servidor:** Valida que `1200 > 1000`, atualiza o vencedor e dispara o broadcast.
4. **Broadcast Geral:** *"LANCE ACEITO! Novo Preço R$ 1200.0 por ariane (+15s adicionados!)"*

---

## ⚙️ Requisitos
- Python 3.x
- Bibliotecas nativas: `socket`, `threading`, `time`.
