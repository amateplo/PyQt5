from PyQt5. QtCore import Qt
from PyQt5. QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QTextEdit, QLineEdit, QListWidget, QInputDialog
import json

app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Умные заметки')
main_win.resize(900, 600)

#Замитки в json
'''
notes = {
    "Добро пожаловать!" : {
        "текст" : "Это самое лучшее приложение для заметок в мире!",
        "теги" : ["добро", "инструкция"]
    },
    "Добро пожаловать2!" : {
        "текст" : "Это самое лучшее приложение для заметок в мире!2",
        "теги" : ["добро2", "инструкция2"]
    },
}
with open("notes_data.json", "w", encoding="utf-8") as file:
    json.dump(notes, file)

'''
#Главная линия
main_line = QHBoxLayout()

# Линия с тексотм
line_text = QVBoxLayout()
notes_line1 = QHBoxLayout()
notes_line2 = QHBoxLayout()
field_text = QTextEdit()

# линия добавления
search_line = QVBoxLayout()
tag_line1 = QHBoxLayout()
tag_line2 = QHBoxLayout()
#       ЗАМЕТКИ
list_notes = QListWidget()
notes_name = QLabel('Список заметок')
#            кнопки
create_notes = QPushButton('Создать замеку')
delete_notes = QPushButton('Удалить заметку')
save_notes = QPushButton('Сохранить заметку')
#       ТЕГИ
tags_name = QLabel("Список тегов")
list_tags = QListWidget()
input_tags = QLineEdit()
input_tags.setPlaceholderText('Введите тег...')
#            кнопки
add_tags = QPushButton('Добавить к заметке')
delete_tags = QPushButton('Открепить от заметки')
find_tag = QPushButton('Искать заметки по тегу')



#ЛЕВАЯ ЧАСТЬ
line_text.addWidget(field_text)

#ПРАВАЯ ЧАСТЬ
#       заметки
search_line.addWidget(notes_name)
search_line.addWidget(list_notes)

notes_line1.addWidget(create_notes)
notes_line1.addWidget(delete_notes)

notes_line2.addWidget(save_notes)

search_line.addLayout(notes_line1)
search_line.addLayout(notes_line2)

#       теги
search_line.addWidget(tags_name)
search_line.addWidget(list_tags)
search_line.addWidget(input_tags)

tag_line1.addWidget(add_tags)
tag_line1.addWidget(delete_tags)

tag_line2.addWidget(find_tag)

search_line.addLayout(tag_line1)
search_line.addLayout(tag_line2)


main_line.addLayout(line_text)
main_line.addLayout(search_line)

main_win.setLayout(main_line)

#цвет

main_win.setStyleSheet('background-color: Black ; font-size: 22px; color: Crimson')



#Функционал приложения
def show_note():
    name = list_notes.selectedItems()[0].text()
    field_text.setText(notes[name]["текст"])
    list_tags.clear()
    list_tags.addItems(notes[name]["теги"])


def add_note():
    note_name, ok = QInputDialog.getText(
    main_win, 'Добавить заметку', 'Название заметки:'
    )
    if ok and note_name != '':
        notes[note_name] = {'текст' :'', 'теги': []}
        list_notes.addItem(note_name)

def del_note():
    if list_notes.selectedItems():
        name = list_notes.selectedItems()[0].text()
        del notes [name]
        list_notes.clear()
        list_tags.clear()
        field_text.clear()
        list_notes.addItems(notes)
        with open('notes_data.json', 'w', encoding= 'utf-8') as file:
            json.dump(notes, file, sort_keys=True, ensure_ascii= False)
        print(notes)
    else:
        print('Заметка для удаления не выюрана')

def save_note():
    if list_notes.selectedItems():
        name = list_notes.selectedItems()[0].text()
        notes[name]['текст'] = field_text.toPlainText()
        with open('notes_data.json', 'w', encoding= 'utf-8') as file:
            json.dump(notes, file, sort_keys=True, ensure_ascii= False)
        print(notes)
    else:
        print('Заметка для удаления не выюрана')

def add_tag():
    if list_notes.selectedItems():
        name = list_notes.selectedItems()[0].text()
        tag = input_tags.text()
        if not tag in notes[name]['теги']:
            notes[name]['теги'].append(tag)
            list_tags.addItem(tag)
            input_tags.clear()
        with open('notes_data.json', 'w', encoding= 'utf-8') as file:
            json.dump(notes, file, sort_keys=True, ensure_ascii= False)
    else:
        print('Тег не добавлен')

def del_tag():
    if list_notes.selectedItems():
        name = list_notes.selectedItems()[0].text()
        tag = list_tags.selectedItems()[0].text()
        notes[name]['теги'].remove(tag)
        list_tags.clear()
        list_notes.addItems(notes[name]['теги'])
        with open('notes_data.json', 'w', encoding= 'utf-8') as file:
            json.dump(notes, file, sort_keys=True, ensure_ascii= False)
        print(notes)
    else:
        print('Тег для удаления не выбран')

def search_tag():
    tag = input_tags.text()
    if find_tag.text() == 'Искать заметки по тегу' and tag:
        notes_filtreded = {} #фильтр заметок
        for note in notes:
            if tag in notes [note]['теги']:
                notes_filtreded[note] = notes[note]
        find_tag.setText('Сбросить поиск')
        list_notes.clear()
        list_tags.clear()
        list_notes.addItems(notes_filtreded)
    elif find_tag.text() == 'Сбросить поиск':
        input_tags.clear()
        list_notes.clear()
        list_tags.clear()
        list_notes.addItems(notes)
        find_tag.setText('Искать заметки по тегу')



list_notes.itemClicked.connect(show_note)
create_notes.clicked.connect(add_note)
delete_notes.clicked.connect(del_note)
save_notes.clicked.connect(save_note)
add_tags.clicked.connect(add_tag)
delete_tags.clicked.connect(del_tag)
find_tag.clicked.connect(search_tag)

main_win.show()

with open("notes_data.json", "r", encoding="utf-8") as file:
    notes = json.load(file)
list_notes.addItems(notes)

app.exec_()
