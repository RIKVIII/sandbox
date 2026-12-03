# SERVER
import socket

# 1. Creazione della socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Binding
local_host = "127.0.0.1"
local_port = 8000
s.bind((local_host, local_port))
print(f'Socket creata e associata a {local_host} : {local_port}')

# 3. Ascolto
s.listen(10)
print('Socket in ascolto')

# 4. Accettare la connessione
print('Attesa ...')
conn, addr = s.accept()
ip_remote = addr[0]
port_remote = str(addr[1])
print(f'Connessione da {ip_remote} : {port_remote}')

# 5. Ricezione e invio messaggio
while True:
    msg = conn.recv(4096).strip()
    msg = msg.decode()

    if msg == 'exit':
        break

    print(msg)

    risposta = input('Risposta >> ')
    conn.sendall(risposta.encode())
    if risposta == "exit"
        print ("Chiusura della connesione in corso")
        break

# 6. Chiusura delle socket
conn.close()
s.close()
