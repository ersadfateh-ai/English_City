# In the name of ALLAH
# By : Mohammad Ersad Fateh
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QListWidget, QVBoxLayout, QListWidgetItem,QMainWindow
from PyQt6.QtGui import QIcon, QPixmap, QFont
from PyQt6.QtCore import Qt
import sys
import os

def resource_path(filename):
    try:
        base_path = sys._MEIPASS
    except:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, filename)        
    

app = QApplication(sys.argv)

class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("English_City ")
        self.setFixedHeight(700)
        self.setFixedWidth(900)
        self.setWindowIcon(QIcon(resource_path("icon.png")))
        
        # Background
        self.label = QLabel(self)
        image = QPixmap(resource_path('background.jpg'))
        image = image.scaled(self.width(),self.height())
        self.label.setPixmap(image)
        self.label.setGeometry(0, 0, self.width(), self.height())
        # Text
        self.label_2 = QLabel("Wellcome to English City",self)
        self.label_2.setStyleSheet("color: red;")
        font = QFont("Times New Roman", 25)
        self.label_2.setFont(font)
        self.label_2.setGeometry(0, 50, self.width(),50)
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        #Logo
        self.label_3 = QLabel(self)
        image_2 = QPixmap(resource_path('icon.png'))
        image_2 = image_2.scaled(100,100)
        self.label_3.setPixmap(image_2)
        self.label_3.move(400,100)
        # Search box
        self.searsh_box = QLineEdit(self)
        self.searsh_box.setPlaceholderText("Research...")
        self.searsh_box.move(260,200)
        self.searsh_box.setStyleSheet("background-color: black;" \
        "color: white;" \
        "border-radius: 25px;")
        self.searsh_box.resize(400,50)
        # Scrll Bar
        self.word_list = QListWidget(self)
        self.word_list.setStyleSheet("""QListWidget{border: 1px solid #888888; color: white; font-family: Tahoma; font-size: 15px; background: black; background-position: center; }""")

        
        with open(resource_path("word.txt"),"r",encoding="utf-8") as f:
            for line in f:
                word = line.strip().title()
                if word:
                    self.word_list.addItem(word)
                 
                    
        self.all_words = []
        for index in range(self.word_list.count()):
            self.all_words.append(self.word_list.item(index).text())
        self.searsh_box.textChanged.connect(lambda text:(self.word_list.clear(),[self.word_list.addItem(word)for word in self.all_words if text.lower() in word.lower()]))    

            
        self.word_list.setGeometry(260,300,400,300)
        
        self.label_4 = QLabel("By : Mohammad Ersad Fateh",self)
        self.label_4.setStyleSheet("color: white;")
        font = QFont("Times New Roman", 10)
        self.label_4.setFont(font)
        self.label_4.move(6,675)

        self.label_4 = QLabel("Teacher : Payman Ahmady",self)
        self.label_4.setStyleSheet("color: white;")
        font = QFont("Times New Roman", 10)
        self.label_4.setFont(font)
        self.label_4.move(300,675)

        self.label_5 = QLabel("word : 1000",self)
        self.label_5.setStyleSheet("color: white;")
        font = QFont("Times New Roman", 12)
        self.label_5.setFont(font)
        self.label_5.move(700,675)
        
        

        

                


window = MyApp()

window.show()
sys.exit(app.exec())



