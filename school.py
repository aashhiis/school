from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QLineEdit, QLabel, QPushButton
import random
import json

app = QApplication([])

window = QWidget()
window.setWindowTitle('Рандомайзер')
window.resize(500, 400)

main_layout = QVBoxLayout()

title = QLabel('Рандомайзер')
input_name = QLineEdit()
input_name.setPlaceholderText('Введите имя')

list_names = QListWidget()

add_button = QPushButton('Добавить')
delete_button = QPushButton('Удалить')
winner_button = QPushButton('Выбрать')
result = QLabel('Победитель: ')

buttons = QHBoxLayout()
buttons.addWidget(add_button)
buttons.addWidget(delete_button)
buttons.addWidget(winner_button)

main_layout.addWidget(title)
main_layout.addWidget(input_name)
main_layout.addWidget(list_names)
main_layout.addLayout(buttons)
main_layout.addWidget(result)

window.setLayout(main_layout)


def add_name():
    name = input_name.text()
    if name != '':
        list_names.addItem(name)
        input_name.clear()
        save_names()


def delete_name():
    current_row = list_names.currentRow()
    if current_row >= 0:
        list_names.takeItem(current_row)
        save_names()


def choose_winner():
    names = []
    for i in range(list_names.count()):
        names.append(list_names.item(i).text())

    if len(names) > 0:
        winner = random.choice(names)
        result.setText('Победитель: ' + winner)


def save_names():
    names = []
    for i in range(list_names.count()):
        names.append(list_names.item(i).text())

    file = open('names.json', 'w', encoding='utf-8')
    json.dump(names, file, ensure_ascii=False)
    file.close()


def load_names():
    try:
        file = open('names.json', 'r', encoding='utf-8')
        names = json.load(file)
        file.close()

        for name in names:
            list_names.addItem(name)
    except:
        pass


add_button.clicked.connect(add_name)
delete_button.clicked.connect(delete_name)
winner_button.clicked.connect(choose_winner)

load_names()

window.show()
app.exec()