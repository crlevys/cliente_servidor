import socket
import threading

HOST = '0.0.0.0'
PORT = 5000

def manejar_cliente(conn, addr):
    print("Conectado por:", addr)

    while True:
        try:
            mensaje = conn.recv(1024).decode()
            if not mensaje:
                break

            print(f"Mensaje de {addr}: {mensaje}")

            respuesta = "Mensaje recibido por el servidor"
            conn.send(respuesta.encode())

        except:
            break

    print("Cliente desconectado:", addr)
    conn.close()


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Servidor esperando conexiones...")

while True:
    conn, addr = server.accept()

    hilo = threading.Thread(target=manejar_cliente, args=(conn, addr))
    hilo.start()

    print("Clientes conectados:", threading.active_count() - 1)
