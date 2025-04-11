"""
Created on Feb 8, 2021

@author: briank

https://www.learnpyqt.com/tutorials/multithreading-pyqt-applications-qthreadpool/

https://www.learnpyqt.com/

"""

__updated__ = '2021-04-26'

import sys
import asyncio

from PySide2.QtGui import \
    QFont
from PySide2.QtWidgets import \
    QApplication, \
    QMainWindow, \
    QWidget, \
    QStatusBar, \
    QLabel, \
    QLineEdit, \
    QPushButton, \
    QFormLayout, \
    QVBoxLayout, \
    QHBoxLayout, \
    QFontComboBox, \
    QCheckBox, \
    QGridLayout
from PySide2.QtCore import \
    Slot

from ptouch_common import PtouchDeviceData


class GuiForm:
    """ The main window form data
    """

    def __init__(self):
        self.info: GuiInformation = GuiInformation()
        self.font = GuiFont()
        self.options = GuiOptions()
        self.text = GuiText()
        self.actions = GuiActions()

    def __str__(self):
        l_title = 'GuiForm (_gui:35)'
        l2 = "=" * (60 - len(l_title))
        return f"~~{l_title} {l2}\n" + \
            f"\tInfo:    {self.info}\n" + \
            f"\tFont:    {self.font}\n" + \
            f"\tOptions: {self.options}\n" + \
            f"\tText:    {self.text}\n" + \
            f"\tActions: {self.actions}\n" + \
            f"------ GuiForm\n"


class GuiInformation:
    """ The data for the information of the form.
    """

    def __init__(self):
        self.name: str = 'Printer name needed.'

    def __str__(self):
        l_title = 'GuiInformation (_gui:58)'
        l2 = "=" * (60 - len(l_title))
        return f"~~{l_title} {l2}\n" + \
            f"\tName: {self.name}\n" + \
            f"------ GuiInformation\n"


class GuiFont:
    """ The data for the font section of the form
    """

    def __init__(self):
        self.name: str = ''
        self.size: int = 14


class GuiOptions:
    """ The data for the options section of the form.
    """

    def __init__(self):
        self.vertical: bool = False
        self.cut_mark: bool = False


class GuiText:
    """ The text to be printed on the label.  From 1 to 4 lines.
    """

    def __init__(self):
        self.line1: str = ''
        self.line2: str = ''
        self.line3: str = ''
        self.line4: str = ''


class GuiActions:
    """ The action buttons at the bottom of the form.
    """

    def __init__(self):
        self.print = 0
        self.quit = 0


class GuiData:

    def __init__(self):
        print(f"  GuiInformation.__init__().")
        self.window = None
        self.app = None
        self.main_window = None

    def __str__(self):
        l_title = 'GuiData (_gui:111)'
        l2 = "=" * (60 - len(l_title))
        return f"~~{l_title} {l2}\n" + \
            f"\tWindow: {self.window}\n" + \
            f"\tApp: {self.app}\n" + \
            f"\tMain_Window: {self.main_window}\n" + \
            f"------ GuiData\n"


class MainWindowBlock(QMainWindow):
    """ The main window is a vertical layout of blocks.
    """

    def __init__(self, p_data: PtouchDeviceData, p_form: GuiForm, parent=None):
        print(f"  MainWindowBlock.__init__().")
        super(MainWindowBlock, self).__init__(parent)
        self.g_data = p_data
        self.g_form = p_form
        self.construct_main_window()

    def __str__(self):
        l_title = '\nMainWindowBlock (_gui:116)'
        l2 = "=" * (60 - len(l_title))
        return f"~~{l_title} {l2}\n" + \
            f"\tg_data: {self.g_data}\n" + \
            f"\tg_form: {self.g_form}\n" + \
            f"------ MainWindowBlock\n"

    def main_section(self):
        """ The top level window.
        All sections are laid out within this main section.
        """
        l_layout = QFormLayout()
        return l_layout

    def info_section(self):
        """ The top of the window. Select theprinter and tape size.
        """
        l_layout = QFormLayout()
        self.printer_name = QLineEdit(self.g_form.info.name)
        l_layout.addRow("Printer", self.printer_name)
        self.tape_width = QLineEdit()
        l_layout.addRow("Tape Width (mm)", self.tape_width)
        return l_layout

    def font_section(self):
        """ The 2nd area of the form - Font selection
        """
        l_layout = QVBoxLayout()
        self.font_default = QFont(self.g_form.font.name, self.g_form.font.size)
        self.font_selection_box = QFontComboBox()
        self.font_selection_box.setCurrentFont(self.font_default)
        self.printer = QLabel("Print")
        self.font_selection_box.currentFontChanged.connect(
            self.font_has_changed)
        l_layout.addWidget(self.font_selection_box)
        self.font_selection_box.currentFontChanged.connect(
            self.font_has_changed)
        return l_layout

    def options_section(self):
        """
        """
        l_layout = QGridLayout()
        self.printer = QLabel("Options")
        self.cut_mark_check = QCheckBox("Cut Mark")
        l_layout.addWidget(self.cut_mark_check, 0, 0)
        self.vertical_check = QCheckBox("Vertical")
        l_layout.addWidget(self.vertical_check, 0, 1)
        return l_layout

    def text_section(self):
        """
        """
        l_layout = QFormLayout()
        self.line1 = QLineEdit()
        l_layout.addRow("Line 1", self.line1)
        self.line1.textChanged.connect(self.line1_text)
        self.line2 = QLineEdit()
        l_layout.addRow("Line 2", self.line2)
        self.line2.textChanged.connect(self.line2_text)
        self.line3 = QLineEdit()
        l_layout.addRow("Line 3", self.line3)
        self.line3.textChanged.connect(self.line3_text)
        self.line4 = QLineEdit()
        l_layout.addRow("Line 4", self.line4)
        self.line4.textChanged.connect(self.line4_text)
        return l_layout

    def actions_section(self):
        """
        """
        l_layout = QHBoxLayout()
        self.print_button = QPushButton("Print")
        l_layout.addWidget(self.print_button)
        self.quit_button = QPushButton("Quit")
        l_layout.addWidget(self.quit_button)
        self.print_button.clicked.connect(self.onPrintButtonClicked)
        self.quit_button.clicked.connect(self.onQuitButtonClicked)
        return l_layout

    def construct_main_window(self):
        print(f"    MainWindowBlock.construct_main_window().")
        self.setWindowTitle("P-Touch Label Print")
        self.main_widget = QWidget(self)
        self.setCentralWidget(self.main_widget)
        g_layout = QVBoxLayout()
        self.main_widget.setLayout(g_layout)
        g_layout.addLayout(self.main_section())
        g_layout.addLayout(self.info_section())
        g_layout.addLayout(self.font_section())
        g_layout.addLayout(self.options_section())
        g_layout.addLayout(self.text_section())
        g_layout.addLayout(self.actions_section())
        self.setStatusBar(QStatusBar(self))
        # g_layout.addLayout(self.action_layout)

    @Slot(str)
    def font_has_changed(self, p_font):
        print(f"  font changed")
        self.g_data.current_font = p_font

    @Slot()
    def onQuitButtonClicked(self):
        self.g_data.exit_button = 2
        print(f"  Quitting.")
        return
        # self.exit()

    @Slot()
    def onPrintButtonClicked(self):
        self.g_data.exit_button = 1
        print(f"{self.g_data}")

    @Slot(str)
    def line1_text(self, text):
        self.g_form.text.line1 = text

    @Slot(str)
    def line2_text(self, text):
        self.g_form.text.line2 = text

    @Slot(str)
    def line3_text(self, text):
        self.g_form.text.line3 = text

    @Slot(str)
    def line4_text(self, text):
        self.g_form.text.line4 = text


class GuiApplication(QApplication):

    def __init__(self, p_data: PtouchDeviceData):
        print(f"  GuiApplication.__init__().")
        super(GuiApplication, self).__init__()
        self.g_data = p_data
        self.g_info = GuiData()
        self.g_form = GuiForm()
        self.g_data.gui = self.g_info
        # self.g_info.form = MainWindowBlock(self.g_data, self.g_form)

    def gui_create(self):
        """ Create the label form window.
        """
        print(f"  GuiApplication.gui_create().")
        self.g_info.main_window = MainWindowBlock(self.g_data, self.g_form)
        # self.g_data.gui.form.show()
        # l_erc = self.exec_()
        # print(f"  GuiApplication.gui_open(1). erc={l_erc}")
        # sys.exit(l_erc)
        return self

    def gui_display(self):
        """ Display the form with current data.
        """
        print(f"  GuiApplication.gui_display().")
        self.g_info.main_window.show()
        self.exec_()
        print(f"  {self.g_info.main_window}")

    def gui_read(self):
        """ Fetch the current data from the form.
        """
        print(f"  GuiApplication.gui_read()")
        l_erc = self.exec_()
        print(f"  GuiApplication.gui_open(1). erc={l_erc}")
        sys.exit(l_erc)
        pass

    def gui_warn(self):
        """ display a warning box when needed.
        """
        pass

    def gui_halt(self):
        """
        """
        self.exit()

# ## END DBK
