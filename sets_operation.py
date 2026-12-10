
import sys
from itertools import chain, combinations

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QLineEdit,
    QPushButton, QTextEdit, QVBoxLayout, QHBoxLayout,
    QGridLayout, QTabWidget, QMessageBox
)


class SetScope(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SetScope - Set Calculator")
        self.resize(700, 600)

        tabs = QTabWidget()
        self.setCentralWidget(tabs)

        page = QWidget()
        layout = QVBoxLayout(page)

        title = QLabel("SETS CALCULATOR")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #55d6c2;")
        layout.addWidget(title)

        self.a = QLineEdit()
        self.b = QLineEdit()
        self.u = QLineEdit()

        for name, field in [
            ("Set A", self.a),
            ("Set B", self.b),
            ("Universal Set U", self.u)
        ]:
            field.setPlaceholderText("Enter elements separated by commas")
            layout.addWidget(QLabel(name))
            layout.addWidget(field)

        buttons = QGridLayout()
        operations = [
            "Union", "Intersection",
            "A - B", "B - A",
            "A Complement", "B Complement",
            "Subset", "Proper Subset",
            "Power Set"
        ]

        for i, name in enumerate(operations):
            button = QPushButton(name)
            button.clicked.connect(
                lambda checked=False, op=name: self.calculate(op)
            )
            buttons.addWidget(button, i // 3, i % 3)

        layout.addLayout(buttons)

        self.result = QTextEdit()
        self.result.setReadOnly(True)
        layout.addWidget(self.result)

        clear = QPushButton("Clear")
        clear.clicked.connect(self.result.clear)
        layout.addWidget(clear)

        layout.setSpacing(10)
        tabs.addTab(page, "Calculator")

        concepts = QTextEdit()
        concepts.setReadOnly(True)
        concepts.setText(
            "SET THEORY CONCEPTS\n\n"
            "Union: All elements from A and B.\n"
            "Intersection: Common elements.\n"
            "A - B: Elements in A only.\n"
            "B - A: Elements in B only.\n"
            "A Complement: Elements outside A in U.\n"
            "B Complement: Elements outside B in U.\n"
            "Subset: Every element of A is in B.\n"
            "Proper Subset: A is inside B but not equal.\n"
            "Power Set: All possible subsets of A."
        )
        tabs.addTab(concepts, "Concepts")

        self.setStyleSheet("""
            QMainWindow, QWidget { background: #101827; color: white; }
            QLineEdit, QTextEdit {
                background: #1c293b;
                border: 1px solid #40516a;
                border-radius: 6px;
                padding: 8px;
                color: white;
            }
            QPushButton {
                background: #167e83;
                color: white;
                padding: 10px;
                border-radius: 6px;
            }
            QPushButton:hover { background: #20a49d; }
            QTabBar::tab {
                background: #1c293b;
                padding: 10px;
                color: white;
            }
            QTabBar::tab:selected { background: #167e83; }
        """)

    def get_set(self, field):
        return set(x.strip() for x in field.text().split(",") if x.strip())

    def calculate(self, operation):
        try:
            a = self.get_set(self.a)
            b = self.get_set(self.b)
            u = self.get_set(self.u)

            if operation == "Union":
                result = a | b
            elif operation == "Intersection":
                result = a & b
            elif operation == "A - B":
                result = a - b
            elif operation == "B - A":
                result = b - a
            elif operation == "A Complement":
                if not a <= u:
                    raise ValueError("A must be inside U.")
                result = u - a
            elif operation == "B Complement":
                if not b <= u:
                    raise ValueError("B must be inside U.")
                result = u - b
            elif operation == "Subset":
                result = a <= b
            elif operation == "Proper Subset":
                result = a < b
            elif operation == "Power Set":
                if len(a) > 15:
                    raise ValueError("Use at most 15 elements.")
                result = list(chain.from_iterable(
                    combinations(sorted(a), r) for r in range(len(a) + 1)
                ))

            self.result.setText(f"{operation}:\n{result}")

        except ValueError as error:
            QMessageBox.warning(self, "Input Error", str(error))


app = QApplication(sys.argv)
window = SetScope()
window.show()
sys.exit(app.exec())
