import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QApplication, QMainWindow

class MyWindow(QMainWindow):
    def __init__(self):
        super(MyWindow, self).__init__()

        self.setWindowTitle("Calculator")
        self.setGeometry(200, 200, 500, 500)
        self.initUI()

    def initUI(self):  
        self.lbl_sayi1 = QtWidgets.QLabel(self)
        self.lbl_sayi1.setText("Sayi 1:")        
        self.lbl_sayi1.move(50, 30)

        self.txt_sayi1 = QtWidgets.QLineEdit(self)
        self.txt_sayi1.move(150, 30)
        self.txt_sayi1.resize(200, 32)

        self.lbl_sayi2 = QtWidgets.QLabel(self)
        self.lbl_sayi2.setText("Sayi 2:")  
        self.lbl_sayi2.move(50, 80)

        self.txt_sayi2 = QtWidgets.QLineEdit(self)
        self.txt_sayi2.move(150, 80)
        self.txt_sayi2.resize(200, 32)

        self.btn_topla = QtWidgets.QPushButton(self)
        self.btn_topla.setText("Topla:")
        self.btn_topla.move(150, 130)
        self.btn_topla.clicked.connect(self.hesaplama)

        self.btn_cikar = QtWidgets.QPushButton(self)
        self.btn_cikar.setText("Çikarma:")
        self.btn_cikar.move(150, 180)
        self.btn_cikar.clicked.connect(self.hesaplama)

        self.btn_carp = QtWidgets.QPushButton(self)
        self.btn_carp.setText("Çarpma:")
        self.btn_carp.move(150, 230)
        self.btn_carp.clicked.connect(self.hesaplama)

        self.btn_bol = QtWidgets.QPushButton(self)
        self.btn_bol.setText("Bölme:")
        self.btn_bol.move(150, 280)
        self.btn_bol.clicked.connect(self.hesaplama)

        self.lbl_sonuc = QtWidgets.QLabel(self)
        self.lbl_sonuc.setText("Sonuç:")
        self.lbl_sonuc.move(150, 330)
        self.lbl_sonuc.resize(250, 32) # Sonucun tam görünmesi için genişliği artırıldı

    def hesaplama(self):
        sender = self.sender()
        result = 0
        
        # Eğer kutulara sayı yazılmadan butona basılırsa program çökmesin diye kontrol ediyoruz
        if self.txt_sayi1.text() == "" or self.txt_sayi2.text() == "":
            self.lbl_sonuc.setText("Sonuç: Lütfen sayı giriniz!")
            return

        # İşlemler (İki noktalar ve .text() kullanımları tamamen düzeltildi)
        if sender.text() == "Topla:":
            result = int(self.txt_sayi1.text()) + int(self.txt_sayi2.text())
            
        elif sender.text() == "Çikarma:":
            result = int(self.txt_sayi1.text()) - int(self.txt_sayi2.text())    
            
        elif sender.text() == "Çarpma:":
            result = int(self.txt_sayi1.text()) * int(self.txt_sayi2.text())
            
        elif sender.text() == "Bölme:":
            if int(self.txt_sayi2.text()) != 0:
                result = int(self.txt_sayi1.text()) / int(self.txt_sayi2.text())
            else:
                self.lbl_sonuc.setText("Sonuç: Sıfıra bölünemez!")
                return 

        self.lbl_sonuc.setText("Sonuç: " + str(result))  

def app():
    app = QApplication(sys.argv)
    win = MyWindow()
    win.show()
    sys.exit(app.exec_())         

if __name__ == "__main__":
    app()