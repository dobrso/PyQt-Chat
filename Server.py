import datetime
import pickle
import socket
import threading


class Server:
    def __init__(self, host="localhost", port=8888):
        self.host = host
        self.port = port

        self.clients = {}
        self.clientsLock = threading.Lock()

        self.startServer()

    def startServer(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        with sock:
            sock.bind((self.host, self.port))
            sock.listen()

            print("СЕРВЕР ЗАПУЩЕН")

            while True:
                conn, addr = sock.accept()
                clientHandler = threading.Thread(target=self.handleClient, args=(conn, addr))
                clientHandler.start()

    def handleClient(self, conn, addr):
        print(f"НОВОЕ ПОДКЛЮЧЕНИЕ {addr}")

        username = f"Пользователь{addr[1]}"

        with self.clientsLock:
            self.clients[conn] = username

        try:
            while True:
                message = pickle.loads(conn.recv(1024))
                if not message:
                    print(f"ОШИБКА Разорвано соединение с клиентом {addr}")
                    break

                self.parseMessage(message, conn)

        except ConnectionResetError:
            print(f"ОШИБКА клиент {addr} отключился некорректно")

        finally:
            with self.clientsLock:
                if conn in self.clients:
                    del self.clients[conn]

            conn.close()

    def parseMessage(self, message, conn):
        messageType = message["type"]

        if messageType == "send":
            text = message["text"]
            time = datetime.datetime.now().strftime("%H:%M:%S")
            newText = f"[{time}] [{self.clients[conn]}]: {text}"
            message = pickle.dumps({
                "type": "message_from_user",
                "text": newText
            })

            for client in self.clients.keys():
                client.send(message)


if __name__ == "__main__":
    server = Server()
