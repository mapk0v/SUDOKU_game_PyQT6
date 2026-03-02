import sys
import random
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QGridLayout,
                             QLineEdit, QMenuBar, QMenu, QMessageBox,
                             QInputDialog, QFrame, QPushButton, QLabel,
                             QVBoxLayout, QHBoxLayout, QDialog, QScrollArea,
                             QSizePolicy)
from PyQt6.QtCore import Qt, QRegularExpression
from PyQt6.QtGui import QRegularExpressionValidator, QFont, QAction, QScreen


class WelcomeWindow(QDialog):
    """Окно приветствия с выбором сложности на весь экран"""

    def __init__(self):
        super().__init__()
        self.difficulty = None
        self.initUI()

    def initUI(self):
        self.setWindowTitle("SUDOKU GAME")

        # Получаем размер экрана и устанавливаем окно на весь экран
        screen = QApplication.primaryScreen().availableGeometry()
        self.setGeometry(screen)

        # Устанавливаем стиль для всего окна
        self.setStyleSheet("""
            QDialog {
                background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 1,
                                          stop: 0 #4158D0, stop: 0.5 #C850C0, stop: 1 #FFCC70);
            }
            QScrollArea {
                background: transparent;
                border: none;
            }
            QWidget {
                background: transparent;
            }
            QLabel {
                color: white;
                background: transparent;
            }
        """)

        main_widget = QWidget()
        main_widget.setObjectName("mainWidget")
        main_widget.setStyleSheet("QWidget#mainWidget { background: transparent; }")

        main_layout = QVBoxLayout(main_widget)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.setSpacing(30)

        # Заголовок
        title_label = QLabel("SUDOKU")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 100px;
                font-weight: bold;
                background: transparent;
                text-shadow: 0px 0px 20px rgba(255,255,255,0.8),
                           0px 0px 40px rgba(255,255,255,0.5),
                           2px 2px 2px rgba(0,0,0,0.2);
                margin-bottom: 20px;
            }
        """)
        title_label.setMinimumHeight(120)
        title_label.setMaximumHeight(200)
        main_layout.addWidget(title_label)

        # Подзаголовок
        subtitle_label = QLabel("Выберите уровень сложности:")
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle_label.setStyleSheet("""
            QLabel {
                color: rgba(255,255,255,0.95);
                background: transparent;
                font-size: 36px;
                font-weight: 500;
                margin-bottom: 30px;
                text-shadow: 1px 1px 2px rgba(0,0,0,0.3);
            }
        """)
        subtitle_label.setMinimumHeight(60)
        subtitle_label.setMaximumHeight(100)
        main_layout.addWidget(subtitle_label)

        # Контейнер для кнопок
        button_container = QWidget()
        button_container.setObjectName("buttonContainer")
        button_container.setStyleSheet("QWidget#buttonContainer { background: transparent; }")
        button_container.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        button_layout = QVBoxLayout(button_container)
        button_layout.setSpacing(20)
        button_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        button_layout.setContentsMargins(20, 10, 20, 10)

        # Функция для создания стиля кнопок с красивыми эффектами
        def create_button_style(color, hover_color):
            return f"""
                QPushButton {{
                    background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 1,
                                              stop: 0 rgba({color[0]}, {color[1]}, {color[2]}, 0.3),
                                              stop: 1 rgba({color[0]}, {color[1]}, {color[2]}, 0.5));
                    color: white;
                    font-size: 32px;
                    font-weight: bold;
                    border: 3px solid rgba({color[0]}, {color[1]}, {color[2]}, 0.8);
                    border-radius: 25px;
                    padding: 25px 60px;
                    margin: 5px;
                    min-width: 400px;
                    max-width: 700px;
                    min-height: 90px;
                    max-height: 130px;
                    text-shadow: 2px 2px 8px rgba(0,0,0,0.5);
                }}
                QPushButton:hover {{
                    background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 1,
                                              stop: 0 rgba({hover_color[0]}, {hover_color[1]}, {hover_color[2]}, 0.5),
                                              stop: 1 rgba({hover_color[0]}, {hover_color[1]}, {hover_color[2]}, 0.7));
                    border: 4px solid rgba({hover_color[0]}, {hover_color[1]}, {hover_color[2]}, 1);
                    font-size: 34px;
                    min-width: 420px;
                    min-height: 100px;
                }}
            """

        # Легкий уровень
        easy_btn = QPushButton("ЛЕГКИЙ")
        easy_btn.setStyleSheet(create_button_style((76, 175, 80), (56, 142, 60)))
        easy_btn.clicked.connect(lambda: self.set_difficulty("easy"))
        button_layout.addWidget(easy_btn)

        # Средний уровень
        medium_btn = QPushButton("СРЕДНИЙ")
        medium_btn.setStyleSheet(create_button_style((255, 152, 0), (230, 126, 34)))
        medium_btn.clicked.connect(lambda: self.set_difficulty("medium"))
        button_layout.addWidget(medium_btn)

        # Сложный уровень
        hard_btn = QPushButton("СЛОЖНЫЙ")
        hard_btn.setStyleSheet(create_button_style((244, 67, 54), (211, 47, 47)))
        hard_btn.clicked.connect(lambda: self.set_difficulty("hard"))
        button_layout.addWidget(hard_btn)

        main_layout.addWidget(button_container, 1)

        # Нижний колонтитул
        footer_label = QLabel("Наслаждайтесь игрой!")
        footer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer_label.setStyleSheet("""
            QLabel {
                color: rgba(255,255,255,0.8);
                background: transparent;
                font-size: 18px;
                font-style: italic;
                margin-top: 30px;
                text-shadow: 1px 1px 2px rgba(0,0,0,0.3);
            }
        """)
        footer_label.setMinimumHeight(40)
        footer_label.setMaximumHeight(80)
        main_layout.addWidget(footer_label)

        # Создаем QScrollArea
        scroll_area = QScrollArea()
        scroll_area.setWidget(main_widget)
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollArea > QWidget > QWidget {
                background: transparent;
            }
            QScrollBar:vertical {
                background: rgba(255, 255, 255, 0.1);
                width: 10px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: rgba(255, 255, 255, 0.3);
                border-radius: 5px;
            }
            QScrollBar::handle:vertical:hover {
                background: rgba(255, 255, 255, 0.5);
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)

        dialog_layout = QVBoxLayout(self)
        dialog_layout.setContentsMargins(0, 0, 0, 0)
        dialog_layout.addWidget(scroll_area)

    def set_difficulty(self, level):
        self.difficulty = level
        self.accept()


class SudokuCell(QLineEdit):
    def __init__(self, row, col):
        super().__init__()
        self.row = row
        self.col = col
        self.is_generated = False
        self.is_correct = False

        self.setMaxLength(1)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setFixedSize(70, 70)
        self.setFont(QFont('Arial', 28))

        regex = QRegularExpression("[1-9]")
        self.setValidator(QRegularExpressionValidator(regex))


class Sudoku(QMainWindow):
    def __init__(self, difficulty="medium"):
        super().__init__()
        self.difficulty = difficulty
        self.grid = [[0 for _ in range(9)] for _ in range(9)]
        self.cells = [[None for _ in range(9)] for _ in range(9)]
        self.current_cell = None
        self.number_counters = {str(i): 9 for i in range(1, 10)}
        self.solution_grid = [[0 for _ in range(9)] for _ in range(9)]

        self.initUI()
        self.generate_sudoku()
        self.remove_numbers()
        self.init_counters()

    def init_counters(self):
        """Инициализирует счетчики на основе сгенерированных ячеек"""
        for i in range(9):
            for j in range(9):
                if self.cells[i][j].is_generated:
                    value = self.cells[i][j].text()
                    if value:
                        self.number_counters[value] -= 1
        self.update_counter_display()

    def get_filled_cells_percentage(self):
        if self.difficulty == "easy":
            return random.randint(60, 80)
        elif self.difficulty == "medium":
            return random.randint(40, 60)
        else:
            return random.randint(30, 40)

    def initUI(self):
        difficulty_names = {"easy": "Легкая", "medium": "Средняя", "hard": "Сложная"}
        difficulty_icons = {"easy": "🏆", "medium": "⚡", "hard": "🔥"}
        self.setWindowTitle(f"{difficulty_icons[self.difficulty]} SUDOKU - {difficulty_names[self.difficulty]}")

        # Полноэкранный режим
        screen = QApplication.primaryScreen().availableGeometry()
        self.setGeometry(screen)

        # Меню
        menubar = self.menuBar()
        game_menu = menubar.addMenu("Игра")

        new_game = QAction("Новая игра", self)
        new_game.triggered.connect(self.new_game)
        game_menu.addAction(new_game)

        game_menu.addSeparator()

        exit_action = QAction("Выход", self)
        exit_action.triggered.connect(self.close)
        game_menu.addAction(exit_action)

        # Центральный виджет
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(50, 30, 50, 30)

        # Статистика заполнения
        self.stats_label = QLabel("Заполнено: 0/81 | Пусто: 81")
        self.stats_label.setFont(QFont('Arial', 16, QFont.Weight.Bold))
        self.stats_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.stats_label.setStyleSheet("color: black;")
        main_layout.addWidget(self.stats_label)

        # Счетчик цифр
        counter_panel = QWidget()
        counter_panel.setStyleSheet("""
            QWidget {
                background: rgba(33, 150, 243, 0.1);
                border-radius: 10px;
                padding: 10px;
            }
        """)
        counter_layout = QHBoxLayout(counter_panel)

        self.counter_label = QLabel()
        self.counter_label.setFont(QFont('Arial', 16, QFont.Weight.Bold))
        self.counter_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        counter_layout.addWidget(self.counter_label)

        main_layout.addWidget(counter_panel)

        # Контейнер для сетки судоку
        grid_container = QWidget()
        grid_container.setFixedSize(660, 660)
        grid_container.setStyleSheet("""
            QWidget {
                background: white;
                border-radius: 15px;
                padding: 10px;
            }
        """)

        grid_layout = QGridLayout(grid_container)
        grid_layout.setSpacing(0)
        grid_layout.setContentsMargins(0, 0, 0, 0)

        # Создание блоков 3x3
        for block_row in range(3):
            for block_col in range(3):
                frame = QFrame()
                frame.setFrameStyle(QFrame.Shape.Box)
                frame.setLineWidth(2)
                frame.setStyleSheet("""
                    QFrame { 
                        border: 3px solid #333;
                        border-radius: 5px;
                    }
                """)

                block = QGridLayout(frame)
                block.setSpacing(0)

                for i in range(3):
                    for j in range(3):
                        row = block_row * 3 + i
                        col = block_col * 3 + j

                        cell = SudokuCell(row, col)
                        cell.setStyleSheet("""
                            QLineEdit {
                                border: 1px solid #ddd;
                                border-radius: 0px;
                                background: white;
                            }
                            QLineEdit:focus {
                                border: 3px solid #2196F3;
                            }
                        """)
                        cell.textChanged.connect(lambda text, r=row, c=col: self.on_text_changed(r, c, text))
                        cell.installEventFilter(self)

                        block.addWidget(cell, i, j)
                        self.cells[row][col] = cell

                grid_layout.addWidget(frame, block_row, block_col)

        # Центрируем сетку
        center = QHBoxLayout()
        center.addStretch()
        center.addWidget(grid_container)
        center.addStretch()
        main_layout.addLayout(center)

        # Добавляем растяжку внизу
        main_layout.addStretch()

        # Подсказка
        hint_label = QLabel("💡 Серые ячейки - сгенерированные, белые - для заполнения")
        hint_label.setFont(QFont('Arial', 12))
        hint_label.setStyleSheet("""
            QLabel {
                color: #999;
                padding: 10px;
                background: rgba(0,0,0,0.05);
                border-radius: 5px;
            }
        """)
        hint_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(hint_label)

        self.update_stats()
        self.update_counter_display()

    def update_counter_display(self):
        """Обновляет отображение счетчика цифр"""
        counter_text = "Осталось цифр: "
        for num in range(1, 10):
            counter_text += f"{num}:{self.number_counters[str(num)]}  "
        self.counter_label.setText(counter_text)

        # Меняем цвет если все цифры использованы
        if all(count == 0 for count in self.number_counters.values()):
            self.counter_label.setStyleSheet("color: black; font-weight: bold;")
        else:
            self.counter_label.setStyleSheet("color: black; font-weight: bold;")

    def eventFilter(self, obj, event):
        """Отслеживаем фокус для подсветки текущей ячейки"""
        if isinstance(obj, SudokuCell):
            if event.type() == event.Type.FocusIn:
                self.highlight_current_cell(obj)
            elif event.type() == event.Type.FocusOut:
                self.remove_highlight(obj)
        return super().eventFilter(obj, event)

    def highlight_current_cell(self, cell):
        """Подсвечивает текущую выбранную ячейку синим"""
        if self.current_cell and self.current_cell != cell:
            self.remove_highlight(self.current_cell)

        if not cell.is_generated:
            self.highlight_related_cells(cell.row, cell.col)

            current_style = cell.styleSheet()
            cell.setStyleSheet(current_style + """
                QLineEdit {
                    border: 3px solid #2196F3;
                }
            """)
            self.current_cell = cell

    def highlight_related_cells(self, row, col):
        """Подсвечивает связанные ячейки (строка, столбец, квадрат) бледно-голубым"""
        # Сначала убираем предыдущую подсветку связанных ячеек
        self.clear_related_highlight()

        # Подсвечиваем строку
        for j in range(9):
            if j != col and not self.cells[row][j].is_generated:
                cell = self.cells[row][j]
                if cell.text():
                    if self.has_conflict(row, j):
                        cell.setStyleSheet("""
                            QLineEdit {
                                border: 1px solid #ddd;
                                background: #FFCDD2;
                            }
                        """)
                    else:
                        cell.setStyleSheet("""
                            QLineEdit {
                                border: 1px solid #ddd;
                                background: #C8E6C9;
                            }
                        """)
                else:
                    cell.setStyleSheet("""
                        QLineEdit {
                            border: 1px solid #ddd;
                            background: #E1F5FE;
                        }
                    """)

        # Подсвечиваем столбец
        for i in range(9):
            if i != row and not self.cells[i][col].is_generated:
                cell = self.cells[i][col]
                if cell.text():
                    if self.has_conflict(i, col):
                        cell.setStyleSheet("""
                            QLineEdit {
                                border: 1px solid #ddd;
                                background: #FFCDD2;
                            }
                        """)
                    else:
                        cell.setStyleSheet("""
                            QLineEdit {
                                border: 1px solid #ddd;
                                background: #C8E6C9;
                            }
                        """)
                else:
                    cell.setStyleSheet("""
                        QLineEdit {
                            border: 1px solid #ddd;
                            background: #E1F5FE;
                        }
                    """)

        # Подсвечиваем квадрат
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                if (i != row or j != col) and not self.cells[i][j].is_generated:
                    cell = self.cells[i][j]
                    if cell.text():
                        if self.has_conflict(i, j):
                            cell.setStyleSheet("""
                                QLineEdit {
                                    border: 1px solid #ddd;
                                    background: #FFCDD2;
                                }
                            """)
                        else:
                            cell.setStyleSheet("""
                                QLineEdit {
                                    border: 1px solid #ddd;
                                    background: #C8E6C9;
                                }
                            """)
                    else:
                        cell.setStyleSheet("""
                            QLineEdit {
                                border: 1px solid #ddd;
                                background: #E1F5FE;
                        }
                        """)

    def clear_related_highlight(self):
        """Убирает подсветку со всех связанных ячеек"""
        for i in range(9):
            for j in range(9):
                cell = self.cells[i][j]
                if not cell.is_generated and (
                        i != self.current_cell.row or j != self.current_cell.col) if self.current_cell else True:
                    if cell.text():
                        if self.has_conflict(i, j):
                            cell.setStyleSheet("""
                                QLineEdit {
                                    border: 1px solid #ddd;
                                    background: #FFCDD2;
                                }
                            """)
                        else:
                            cell.setStyleSheet("""
                                QLineEdit {
                                    border: 1px solid #ddd;
                                    background: #C8E6C9;
                                }
                            """)
                    else:
                        cell.setStyleSheet("""
                            QLineEdit {
                                border: 1px solid #ddd;
                                background: white;
                            }
                        """)

    def remove_highlight(self, cell):
        """Убирает подсветку с ячейки"""
        if cell and not cell.is_generated:
            self.clear_related_highlight()

            if cell.text():
                if self.has_conflict(cell.row, cell.col):
                    cell.setStyleSheet("""
                        QLineEdit {
                            border: 1px solid #ddd;
                            background: #FFCDD2;
                        }
                    """)
                else:
                    cell.setStyleSheet("""
                        QLineEdit {
                            border: 1px solid #ddd;
                            background: #C8E6C9;
                        }
                    """)
            else:
                cell.setStyleSheet("""
                    QLineEdit {
                        border: 1px solid #ddd;
                        background: white;
                    }
                """)

    def on_text_changed(self, row, col, text):
        cell = self.cells[row][col]
        if cell.is_generated:
            return

        old_value = str(self.grid[row][col]) if self.grid[row][col] != 0 else None

        if text:
            try:
                new_value = int(text)
                self.grid[row][col] = new_value
            except:
                self.grid[row][col] = 0
        else:
            self.grid[row][col] = 0

        self.update_stats()
        self.check_conflicts()
        self.update_counters_from_correct_cells()

        # Проверяем победу
        self.check_victory()

        if cell == self.current_cell:
            self.highlight_current_cell(cell)

    def check_victory(self):
        """Проверяет, заполнены ли все ячейки правильно"""
        # Проверяем, все ли ячейки заполнены
        for i in range(9):
            for j in range(9):
                if not self.cells[i][j].text():
                    return False

        # Проверяем, нет ли конфликтов
        for i in range(9):
            for j in range(9):
                if self.has_conflict(i, j):
                    return False

        # Все ячейки заполнены и нет конфликтов - ура эндгейм
        self.show_victory_message()
        return True

    def show_victory_message(self):
        """Показывает сообщение о победе и возвращает в главное меню"""
        msg = QMessageBox()
        msg.setWindowTitle("ПОБЕДА!")
        msg.setText("Поздравляем! Вы успешно решили судоку!")
        msg.setInformativeText("Хотите сыграть еще раз?")
        msg.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        msg.setDefaultButton(QMessageBox.StandardButton.Yes)

        result = msg.exec()

        if result == QMessageBox.StandardButton.Yes:
            self.return_to_menu()
        else:
            self.close()

    def return_to_menu(self):
        """Возвращает в главное меню"""
        self.close()
        welcome = WelcomeWindow()
        if welcome.exec() == QDialog.DialogCode.Accepted:
            game = Sudoku(welcome.difficulty)
            game.show()

    def update_counters_from_correct_cells(self):
        """Обновляет счетчики на основе правильно заполненных ячеек"""
        for num in range(1, 10):
            self.number_counters[str(num)] = 9

        for i in range(9):
            for j in range(9):
                if self.cells[i][j].is_generated:
                    value = self.cells[i][j].text()
                    if value:
                        self.number_counters[value] -= 1

        for i in range(9):
            for j in range(9):
                cell = self.cells[i][j]
                if not cell.is_generated and cell.text() and not self.has_conflict(i, j):
                    value = cell.text()
                    if self.number_counters[value] > 0:
                        self.number_counters[value] -= 1

        self.update_counter_display()

    def has_conflict(self, row, col):
        """Проверяет наличие конфликта для конкретной ячейки"""
        cell = self.cells[row][col]
        if not cell or not cell.text():
            return False

        value = cell.text()

        # Проверка строки
        for k in range(9):
            if k != col and self.cells[row][k] and self.cells[row][k].text() == value:
                return True

        # Проверка столбца
        for k in range(9):
            if k != row and self.cells[k][col] and self.cells[k][col].text() == value:
                return True

        # Проверка квадрата
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for r in range(start_row, start_row + 3):
            for c in range(start_col, start_col + 3):
                if (r != row or c != col) and self.cells[r][c] and self.cells[r][c].text() == value:
                    return True

        return False

    def check_conflicts(self):
        # Проходим по всем ячейкам
        for i in range(9):
            for j in range(9):
                cell = self.cells[i][j]
                if cell.is_generated:
                    continue

                if not cell.text():
                    cell.setStyleSheet("""
                        QLineEdit {
                            border: 1px solid #ddd;
                            background: white;
                        }
                    """)
                    continue

                if self.has_conflict(i, j):
                    cell.setStyleSheet("""
                        QLineEdit {
                            border: 1px solid #ddd;
                            background: #FFCDD2;
                        }
                    """)
                else:
                    cell.setStyleSheet("""
                        QLineEdit {
                            border: 1px solid #ddd;
                            background: #C8E6C9;
                        }
                    """)

    def update_stats(self):
        filled = 0
        for i in range(9):
            for j in range(9):
                if self.cells[i][j].text():
                    filled += 1
        self.stats_label.setText(f"Заполнено: {filled}/81 | Пусто: {81 - filled}")

    def new_game(self):
        welcome = WelcomeWindow()
        if welcome.exec() == QDialog.DialogCode.Accepted:
            self.difficulty = welcome.difficulty
            self.grid = [[0 for _ in range(9)] for _ in range(9)]
            self.number_counters = {str(i): 9 for i in range(1, 10)}

            for i in range(9):
                for j in range(9):
                    self.cells[i][j].clear()
                    self.cells[i][j].is_generated = False
                    self.cells[i][j].setReadOnly(False)
                    self.cells[i][j].setStyleSheet("""
                        QLineEdit {
                            border: 1px solid #ddd;
                            background: white;
                        }
                    """)

            self.generate_sudoku()
            self.remove_numbers()
            self.init_counters()

            difficulty_names = {"easy": "Легкая", "medium": "Средняя", "hard": "Сложная"}
            difficulty_icons = {"easy": "", "medium": "", "hard": ""}
            self.setWindowTitle(f"{difficulty_icons[self.difficulty]} SUDOKU - {difficulty_names[self.difficulty]}")
            self.update_stats()

    def generate_sudoku(self):
        self.fill_grid()

    def fill_grid(self):
        empty = self.find_empty()
        if not empty:
            return True

        row, col = empty
        numbers = list(range(1, 10))
        random.shuffle(numbers)

        for num in numbers:
            if self.is_safe(row, col, num):
                self.grid[row][col] = num
                if self.fill_grid():
                    return True
                self.grid[row][col] = 0

        return False

    def find_empty(self):
        for i in range(9):
            for j in range(9):
                if self.grid[i][j] == 0:
                    return (i, j)
        return None

    def is_safe(self, row, col, num):
        for x in range(9):
            if self.grid[row][x] == num or self.grid[x][col] == num:
                return False

        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                if self.grid[i][j] == num:
                    return False
        return True

    def remove_numbers(self):
        filled = self.get_filled_cells_percentage()
        to_keep = int(81 * filled / 100)
        to_remove = 81 - to_keep

        cells = []
        for i in range(9):
            for j in range(9):
                if self.grid[i][j] != 0:
                    cells.append((i, j))

        random.shuffle(cells)
        for idx in range(min(to_remove, len(cells))):
            i, j = cells[idx]
            self.grid[i][j] = 0

        for i in range(9):
            for j in range(9):
                if self.grid[i][j] != 0:
                    self.cells[i][j].setText(str(self.grid[i][j]))
                    self.cells[i][j].is_generated = True
                    self.cells[i][j].setReadOnly(True)
                    self.cells[i][j].setStyleSheet("""
                        QLineEdit {
                            background: #F0F0F0;
                            border: 1px solid #ccc;
                            font-weight: bold;
                        }
                    """)

        self.update_stats()


def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')

    welcome = WelcomeWindow()
    if welcome.exec() == QDialog.DialogCode.Accepted:
        game = Sudoku(welcome.difficulty)
        game.show()
        sys.exit(app.exec())
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()