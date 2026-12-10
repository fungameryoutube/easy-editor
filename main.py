# Easy Editor
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QHBoxLayout, QListWidget, QFileDialog
from PyQt5.QtGui import QPixmap
import os
from PIL import Image
from PIL.ImageFilter import SHARPEN, BLUR, CONTOUR, EMBOSS
app = QApplication([])
main_win = QWidget()
main_win.resize(1280, 720)
main_win.setWindowTitle('Easy Editor')



folder_button = QPushButton('Папка')
left_button = QPushButton('Лево')
right_button = QPushButton('Право')
mirror_button = QPushButton('Зеркало')
sharp_button = QPushButton('Резкость')
bw_button = QPushButton('Ч/Б')
blur_button = QPushButton('Размытие')
contour_button = QPushButton('Контур')
emboss_button = QPushButton('Выпуклость')
save_button = QPushButton('Сохранить')
reset_button = QPushButton('Сбросить фильтры')

picture = QLabel('Картинка')
picture.setAlignment(Qt.AlignCenter)

folders_list = QListWidget()

left_line = QVBoxLayout()
middle_line = QVBoxLayout()
hor_line = QHBoxLayout()
down_line = QHBoxLayout()


left_line.addWidget(folder_button)
left_line.addWidget(folders_list)

down_line.addWidget(left_button)
down_line.addWidget(right_button)
down_line.addWidget(mirror_button)
down_line.addWidget(sharp_button)
down_line.addWidget(bw_button)
down_line.addWidget(contour_button)
down_line.addWidget(blur_button)
down_line.addWidget(emboss_button)
down_line.addWidget(save_button)
down_line.addWidget(reset_button)

middle_line.addWidget(picture)
middle_line.addLayout(down_line)


hor_line.addLayout(left_line, 15)
hor_line.addLayout(middle_line, 80)

workdir = ''

def chooseWorkdir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()

def filter(files, extensions):
    result = list()
    for filename in files:
        for exception in extensions:
            if filename.endswith(exception):
                result.append(filename)
    return result

def showFilenamelist():
    chooseWorkdir()
    if not workdir:
        return
    extensions = ['.png','.jpg', '.jpeg','.webp']
    result = filter(os.listdir(workdir), extensions)
    folders_list.clear()
    for name in result:
        folders_list.addItem(name)

folder_button.clicked.connect(showFilenamelist)


class ImageProcessor():
    def __init__(self):
        self.image = None
        self.filename = None
        self.subfolder_name = 'modified/'
        self.original_image = None
    def loadimage(self, filename):
        self.filename = filename
        image_path = os.path.join(workdir, filename)
        self.image = Image.open(image_path)
        self.original_image = self.image.copy()
    def showImage(self, path):
        pixmapimage = QPixmap(path)
        label_width, label_height = picture.width(), picture.height()
        scaled_pixmap = pixmapimage.scaled(label_width, label_height, Qt.KeepAspectRatio)
        picture.setPixmap(scaled_pixmap)
        picture.setVisible(True)
    def saveImage(self):
        path = os.path.join(workdir, self.subfolder_name)
        if not os.path.exists(path):
            os.mkdir(path)
        image_path = os.path.join(path, self.filename)
        self.image.save(image_path)
    def resetImage(self):
        self.image = self.original_image.copy()
        self.showImage(os.path.join(workdir, self.filename))

    def do_bw(self):
        self.image = self.image.convert('L')
        self.saveImage()
        path = os.path.join(workdir, self.subfolder_name, self.filename)
        self.showImage(path)
    def do_mirror(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.saveImage()
        path = os.path.join(workdir, self.subfolder_name, self.filename)
        self.showImage(path)
    def do_left(self):
        self.image = self.image.transpose(Image.ROTATE_90)
        self.saveImage()
        path = os.path.join(workdir, self.subfolder_name, self.filename)
        self.showImage(path)
    def do_right(self):
        self.image = self.image.transpose(Image.ROTATE_270)
        self.saveImage()
        path = os.path.join(workdir, self.subfolder_name, self.filename)
        self.showImage(path)
    def do_sharp(self):
        self.image = self.image.filter(SHARPEN)
        self.saveImage()
        path = os.path.join(workdir, self.subfolder_name, self.filename)
        self.showImage(path)
    def do_blur(self):
        self.image = self.image.filter(BLUR)
        self.saveImage()
        path = os.path.join(workdir, self.subfolder_name, self.filename)
        self.showImage(path)
    def do_contour(self):
        self.image = self.image.filter(CONTOUR)
        self.saveImage()
        path = os.path.join(workdir, self.subfolder_name, self.filename)
        self.showImage(path)
    def do_emboss(self):
        self.image = self.image.filter(EMBOSS)
        self.saveImage()
        path = os.path.join(workdir, self.subfolder_name, self.filename)
        self.showImage(path)

workimage = ImageProcessor()

def showChosenImage():
    if folders_list.currentRow() >= 0:
        filename = folders_list.currentItem().text()
        workimage.loadimage(filename)
        image_path = os.path.join(workdir, workimage.filename)
        workimage.showImage(image_path)
folders_list.currentRowChanged.connect(showChosenImage)

folders_list.currentRowChanged.connect(showChosenImage)
left_button.clicked.connect(workimage.do_left)
right_button.clicked.connect(workimage.do_right)
mirror_button.clicked.connect(workimage.do_mirror)
sharp_button.clicked.connect(workimage.do_sharp)
bw_button.clicked.connect(workimage.do_bw)
blur_button.clicked.connect(workimage.do_blur)
contour_button.clicked.connect(workimage.do_contour)
emboss_button.clicked.connect(workimage.do_emboss)
save_button.clicked.connect(workimage.saveImage)
reset_button.clicked.connect(workimage.resetImage)

main_win.setLayout(hor_line)
main_win.show()
app.exec()


#BLUR; CONTOUR; emboss
