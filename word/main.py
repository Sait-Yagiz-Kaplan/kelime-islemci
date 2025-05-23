import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QTextEdit, QAction, QFileDialog,
    QComboBox, QSpinBox, QToolBar, QColorDialog
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from PyQt5.QtPrintSupport import QPrinter

class WordApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.filename = None
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Word Ödevi")
        self.setGeometry(100, 100, 800, 600)

        self.text_edit = QTextEdit()
        self.setCentralWidget(self.text_edit)

        # Kelime sayacı
        self.statusBar().showMessage("Kelime: 0")
        self.text_edit.textChanged.connect(self.update_word_count)

        self.create_actions()
        self.create_menu()
        self.create_toolbar()

        # Undo/Redo sinyallerine bağlantı
        self.text_edit.document().undoAvailable.connect(self.undo_action.setEnabled)
        self.text_edit.document().redoAvailable.connect(self.redo_action.setEnabled)
        self.undo_action.setEnabled(False)
        self.redo_action.setEnabled(False)

    def create_actions(self):
        # Dosya işlemleri
        self.new_action = QAction("Yeni", self)
        self.new_action.setShortcut("Ctrl+N")
        self.new_action.triggered.connect(self.new_file)

        self.open_action = QAction("Aç", self)
        self.open_action.setShortcut("Ctrl+O")
        self.open_action.triggered.connect(self.open_file)

        self.save_action = QAction("TXT Kaydet", self)
        self.save_action.setShortcut("Ctrl+S")
        self.save_action.triggered.connect(self.save_file)

        self.save_as_action = QAction("Farklı Kaydet", self)
        self.save_as_action.triggered.connect(self.save_file_as)

        self.pdf_action = QAction("PDF Olarak Kaydet", self)
        self.pdf_action.triggered.connect(self.export_pdf)

        self.exit_action = QAction("Çıkış", self)
        self.exit_action.setShortcut("Ctrl+Q")
        self.exit_action.triggered.connect(self.close)

        # Düzen işlemleri
        self.undo_action = QAction("Geri Al", self)
        self.undo_action.setShortcut("Ctrl+Z")
        self.undo_action.triggered.connect(self.text_edit.undo)

        self.redo_action = QAction("Yinele", self)
        self.redo_action.setShortcut("Ctrl+Y")
        self.redo_action.triggered.connect(self.text_edit.redo)

        self.cut_action = QAction("Kes", self)
        self.cut_action.setShortcut("Ctrl+X")
        self.cut_action.triggered.connect(self.text_edit.cut)

        self.copy_action = QAction("Kopyala", self)
        self.copy_action.setShortcut("Ctrl+C")
        self.copy_action.triggered.connect(self.text_edit.copy)

        self.paste_action = QAction("Yapıştır", self)
        self.paste_action.setShortcut("Ctrl+V")
        self.paste_action.triggered.connect(self.text_edit.paste)

        # Biçimlendirme
        self.color_action = QAction("Renk", self)
        self.color_action.triggered.connect(self.choose_color)

        self.bold_action = QAction("Kalın", self)
        self.bold_action.setShortcut("Ctrl+B")
        self.bold_action.setCheckable(True)
        self.bold_action.triggered.connect(self.toggle_bold)

        self.italic_action = QAction("İtalik", self)
        self.italic_action.setShortcut("Ctrl+I")
        self.italic_action.setCheckable(True)
        self.italic_action.triggered.connect(self.toggle_italic)

        self.underline_action = QAction("Altı Çizili", self)
        self.underline_action.setShortcut("Ctrl+U")
        self.underline_action.setCheckable(True)
        self.underline_action.triggered.connect(self.toggle_underline)

    def create_menu(self):
        menubar = self.menuBar()

        file_menu = menubar.addMenu("Dosya")
        for act in [self.new_action, self.open_action, self.save_action, self.save_as_action, self.pdf_action, None, self.exit_action]:
            if act: file_menu.addAction(act)
            else: file_menu.addSeparator()

        edit_menu = menubar.addMenu("Düzen")
        for act in [self.undo_action, self.redo_action, None, self.cut_action, self.copy_action, self.paste_action]:
            if act: edit_menu.addAction(act)
            else: edit_menu.addSeparator()

        format_menu = menubar.addMenu("Biçim")
        for act in [self.color_action, None, self.bold_action, self.italic_action, self.underline_action]:
            if act: format_menu.addAction(act)
            else: format_menu.addSeparator()

    def create_toolbar(self):
        tb = QToolBar("Araç Çubuğu")
        self.addToolBar(tb)
        for act in [
            self.new_action, self.open_action, self.save_action, self.pdf_action, None,
            self.undo_action, self.redo_action, None,
            self.cut_action, self.copy_action, self.paste_action, None,
            self.color_action, self.bold_action, self.italic_action, self.underline_action
        ]:
            if act: tb.addAction(act)
            else: tb.addSeparator()

        # 10 adet font listesi
        self.font_combo = QComboBox(self)
        fonts = ["Arial", "Times New Roman", "Courier New", "Verdana", "Tahoma", "Georgia", "Comic Sans MS", "Helvetica", "Trebuchet MS", "Impact"]
        self.font_combo.addItems(fonts)
        self.font_combo.currentTextChanged.connect(self.set_font_name)
        tb.addWidget(self.font_combo)

        # Font boyutu
        self.font_size = QSpinBox(self)
        self.font_size.setRange(8, 48)
        self.font_size.setValue(12)
        self.font_size.valueChanged.connect(self.set_font_size)
        tb.addWidget(self.font_size)

    # Dosya fonksiyonları
    def new_file(self):
        self.text_edit.clear()
        self.filename = None
        self.setWindowTitle("Yeni Belge - PyQt5 Word Uygulaması")

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Dosya Aç", "", "Metin (*.txt);;Tüm Dosyalar (*)")
        if path:
            with open(path, 'r', encoding='utf-8') as f:
                self.text_edit.setPlainText(f.read())
            self.filename = path
            self.setWindowTitle(f"{self.filename} - PyQt5 Word Uygulaması")

    def save_file(self):
        if self.filename:
            with open(self.filename, 'w', encoding='utf-8') as f:
                f.write(self.text_edit.toPlainText())
        else:
            self.save_file_as()

    def save_file_as(self):
        path, _ = QFileDialog.getSaveFileName(self, "Farklı Kaydet", "", "Metin (*.txt);;Tüm Dosyalar (*)")
        if path:
            self.filename = path
            self.save_file()
            self.setWindowTitle(f"{self.filename} - PyQt5 Word Uygulaması")

    def export_pdf(self):
        path, _ = QFileDialog.getSaveFileName(self, "PDF Kaydet", "", "PDF (*.pdf)")
        if path:
            printer = QPrinter(QPrinter.HighResolution)
            printer.setOutputFormat(QPrinter.PdfFormat)
            printer.setOutputFileName(path)
            self.text_edit.document().print_(printer)

    # Biçimlendirme fonksiyonları
    def choose_color(self):
        col = QColorDialog.getColor(self.text_edit.textColor(), self)
        if col.isValid():
            fmt = self.text_edit.currentCharFormat()
            fmt.setForeground(col)
            self.merge_format(fmt)

    def toggle_bold(self):
        fmt = self.text_edit.currentCharFormat()
        fmt.setFontWeight(QFont.Bold if self.bold_action.isChecked() else QFont.Normal)
        self.merge_format(fmt)

    def toggle_italic(self):
        fmt = self.text_edit.currentCharFormat()
        fmt.setFontItalic(self.italic_action.isChecked())
        self.merge_format(fmt)

    def toggle_underline(self):
        fmt = self.text_edit.currentCharFormat()
        fmt.setFontUnderline(self.underline_action.isChecked())
        self.merge_format(fmt)

    def set_font_name(self, name):
        font = QFont(name, self.font_size.value())
        self.text_edit.setCurrentFont(font)
        self.merge_format(self.text_edit.currentCharFormat())

    def set_font_size(self, size):
        self.text_edit.setFontPointSize(size)
        self.merge_format(self.text_edit.currentCharFormat())

    def merge_format(self, fmt):
        cursor = self.text_edit.textCursor()
        if not cursor.hasSelection():
            cursor.select(cursor.WordUnderCursor)
        cursor.mergeCharFormat(fmt)
        self.text_edit.mergeCurrentCharFormat(fmt)

    def update_word_count(self):
        text = self.text_edit.toPlainText().strip()
        count = len(text.split()) if text else 0
        self.statusBar().showMessage(f"Kelime: {count}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setFont(QFont("Arial", 10))
    window = WordApp()
    window.show()
    sys.exit(app.exec_())
