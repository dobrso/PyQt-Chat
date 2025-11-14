import datetime
import pickle
import socket
import threading

from PyQt6.QtCore import QObject, pyqtSignal


class Communication(QObject):
    messageSignal = pyqtSignal(str)


class Client(threading.Thread):
    def __init__(self, communication, host="localhost", port=8888):
        super().__init__()
        self.communication = communication
        self.host = host
        self.port = port

        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect((self.host, self.port))

        self.communication.messageSignal.emit(f"[{datetime.datetime.now().strftime("%H:%M:%S")}]: Добро пожаловать в чат!")

        self.start()

    def run(self):
        while True:
            message = pickle.loads(self.sock.recv(1024))
            if not message:
                break

            self.parseMessage(message)

    def sendMessage(self, message):
        try:
            message = pickle.dumps(message)
            self.sock.send(message)
        except (ConnectionResetError, BrokenPipeError):
            print("ОШИБКА Разорвано соединение с сервером")

    def parseMessage(self, message):
        messageType = message["type"]

        if messageType == "message_from_user":
            text = message["text"]
            self.communication.messageSignal.emit(text)
