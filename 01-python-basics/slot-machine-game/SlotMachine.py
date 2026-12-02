# My project - Slot Machine App
import os
import random
import sys
import pygame
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, QPushButton,
                             QVBoxLayout, QHBoxLayout, QGridLayout)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt

def resource(name):
    base = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base, name)

def spin_row():
    symbols = ['🍉', '🍋', '🍒', '⭐', '💎']
    return [random.choice(symbols) for _ in range(3)]

def play_sound():
    pygame.mixer.init()
    pygame.mixer.music.load(resource("DeluluDancer.mp3"))
    pygame.mixer.music.set_volume(0.1)
    pygame.mixer.music.play(-1)

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍉':
            return bet * 3
        elif row[0] == '🍋':
            return bet * 4
        elif row[0] == '🍒':
            return bet * 5
        elif row[0] == '⭐':
            return bet * 10
        elif row[0] == '💎':
            return bet * 20
        # multipliers = {'🍉': 3, '🍋': 4, '🍒': 5, '⭐': 10, '💎': 20}
        # return bet * multipliers[row[0]]
    return 0

# win_sound = None

def play_win_sound():
# global win_sound
    pygame.mixer.init()
    win_sound = pygame.mixer.Sound(resource("jackpot.mp3"))
    win_sound.set_volume(1)
    win_sound.play()

# def stop_win_sound():
#     if win_sound:
#         win_sound.stop()         # plays once, no -1

class SlotMachineApp(QWidget):
    def __init__(self):
        super().__init__()
        self.balance = 100
        self.slot_label = QLabel("Welcome to Jackpot,\nLuckyman!", self) #\nSymbols: 🍉 🍋 🍒 ⭐ 💎
        self.balance_label = QLabel(f"Current balance: ${self.balance}", self)
        self.bet_input = QLineEdit(self)
        self.description = QLabel(self)
        self.spin_button = QPushButton("Spin", self)
        self.stop_button = QPushButton("Stop", self)
        self.emoji_row1 = QLabel("🍉", self)
        self.emoji_row2 = QLabel("🍉", self)
        self.emoji_row3 = QLabel("🍉", self)
        self.initUI()
        play_sound()

    def initUI(self):
        self.setWindowTitle("Slot Machine App")
        self.setWindowIcon(QIcon(resource('icon-slot.png')))
        self.bet_input.setPlaceholderText("Enter your bet")

        vbox = QVBoxLayout()

        vbox.addWidget(self.slot_label)

        hbox1 = QHBoxLayout()
        hbox1.addWidget(self.emoji_row1)
        hbox1.addWidget(self.emoji_row2)
        hbox1.addWidget(self.emoji_row3)
        vbox.addLayout(hbox1)

        hbox2 = QHBoxLayout()
        hbox2.addWidget(self.balance_label)
        hbox2.addWidget(self.bet_input)
        vbox.addLayout(hbox2)

        vbox.addWidget(self.description)

        hbox3 = QHBoxLayout()
        hbox3.addWidget(self.spin_button)
        hbox3.addWidget(self.stop_button)
        vbox.addLayout(hbox3)

        self.setLayout(vbox)
        # self.slot_label.setAlignment(Qt.AlignCenter)

        # Center text and enlarge the emojis
        self.setObjectName("main")
        self.setAttribute(Qt.WA_StyledBackground, True)

        for w in (self.slot_label, self.description,
                  self.emoji_row1, self.emoji_row2, self.emoji_row3):
            w.setAlignment(Qt.AlignCenter)

        self.slot_label.setObjectName("slot_label")
        self.description.setObjectName("description")
        self.spin_button.setObjectName("spin_button")
        self.stop_button.setObjectName("stop_button")
        for w in (self.emoji_row1, self.emoji_row2, self.emoji_row3):
            w.setObjectName("emoji")

        bg = resource("Ray.png").replace("\\", "/")

        self.setStyleSheet(f"QWidget#main {{ border-image: url({bg}) 0 0 0 0 stretch stretch; }}"
                           + """
            QLabel, QPushButton {
                font-family: Georgia;
                font-size: 25px;
            }
            QLabel#slot_label {
                font-size: 40px;
                font-style: italic;
                font-weight: bold;
                color: hsl(251, 89%, 47%);
            }
            QPushButton#spin_button {
                font-size: 35px;
                font-family: Cooper Black;
                padding: 10px;
                margin: 25px;
                border: 4px outset #888;
                border-radius: 30px;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #ffffff, stop:1 #b0b0b0);
                background-color: hsl(115, 65%, 44%);
            }
            QPushButton#stop_button {
                font-size: 35px;
                font-family: Cooper Black;
                padding: 10px;
                margin: 25px;
                border: 4px outset #888;
                border-radius: 30px;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #ffffff, stop:1 #b0b0b0);
                background-color: hsl(347, 74%, 47%);
            }
            QPushButton#spin_button:hover{background-color: hsl(115, 65%, 64%);}
            QPushButton#stop_button:hover{background-color: hsl(347, 74%, 67%);}
            QLabel#emoji {
                font-size: 100px;
                background-color: hsl(267, 51%, 68%);
                border: 3px solid black;
                border-radius: 25px;
            }
            QLabel#description {
                font-size: 24px;
                color: navy;
            }
            QLineEdit {
                padding: 5px;
                background-color:white;
                font-family: Georgia;
                font-size: 20px;
            }
        """)
#41, 89%, 47%, 52, 55%, 60% image: url(Diamond.png); image-position: bottom left; padding: 10px;
        # QWidget{background-color: hsl(41, 89%, 47%);}
        # This is what makes the buttons work
    #     QWidget  # main {
    #     border - image: url(Ray.png)
    #     0
    #     0
    #     0
    #     0
    #     stretch
    #     stretch;
    #
    # }
        self.spin_button.clicked.connect(self.spin)
        self.stop_button.clicked.connect(self.stop)

    def spin(self):
        # stop_win_sound()
        bet_text = self.bet_input.text()
        if not bet_text.isdigit() or int(bet_text) <= 0:
            self.description.setText("Please enter a valid bet")
            return
        bet = int(bet_text)
        if bet > self.balance:
            self.description.setText("Insufficient funds")
            return

        self.balance -= bet
        row = spin_row()
        self.emoji_row1.setText(row[0])
        self.emoji_row2.setText(row[1])
        self.emoji_row3.setText(row[2])

        payout = get_payout(row, bet)
        self.balance += payout
        self.balance_label.setText(f"Balance: ${self.balance}")

        if payout > 0:
            play_win_sound()
            self.description.setText(f"You won ${payout}")
        elif self.balance == 0:
            self.game_over()
        else:
            self.description.setText(
                'Sorry. You lost this round\n'
                'Play again? Input bet & click "Spin".\nIf "No", click "Stop"')

    def stop(self):
        self.game_over()

    def game_over(self):
        self.description.setText(f"Game over!\nYour final balance is ${self.balance}")
        self.spin_button.setEnabled(False)

def show_error(exc_type, exc, tb):
    import traceback
    traceback.print_exception(exc_type, exc, tb)

sys.excepthook = show_error

if __name__ == "__main__":
    app = QApplication(sys.argv)
    slot_app = SlotMachineApp()
    slot_app.show()
    sys.exit(app.exec_())