import sys

from PyQt6.QtWidgets import QWidget, QGridLayout, QTextEdit, QLineEdit, QPushButton, QApplication

from Client import Client, Communication


class ChatWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

        self.communication = Communication()
        self.communication.messageSignal.connect(self.updateChatField)

        self.client = Client(self.communication)

        self.show()


    def initUI(self):
        self.setWindowTitle("Чат")
        layout = QGridLayout()

        self.chatField = QTextEdit()
        self.chatField.setReadOnly(True)

        self.inputField = QLineEdit()

        sendButton = QPushButton("Отправить")
        sendButton.clicked.connect(self.sendMessage)

        layout.addWidget(self.chatField, 0, 0, 3, 3)
        layout.addWidget(self.inputField, 3, 0, 1, 2)
        layout.addWidget(sendButton, 3, 2)
        self.setLayout(layout)

    def sendMessage(self):
        text = self.inputField.text().strip()
        if text:
            message = {
                "type": "send",
                "text": text,
            }
            self.client.sendMessage(message)
        self.inputField.clear()

    def updateChatField(self, text):
        self.chatField.append(text)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    chatWindow = ChatWindow()
    app.exec()
