
from dataclasses import field
import math
import flet as ft


@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.ORANGE
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ExtraActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
    color: ft.Colors = ft.Colors.BLACK


@ft.control
class CalculatorApp(ft.Container):

    def init(self):
        self.reset()

        self.width = 350
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 20

        self.result = ft.Text(
            value="0",
            color=ft.Colors.WHITE,
            size=20
        )

        # 科学計算モードのボタン
        self.scientific_panel = ft.Column(
            visible=False,
            controls=[
                ft.Row(
                    controls=[
                        ActionButton(content="sin", on_click=self.button_clicked),
                        ActionButton(content="cos", on_click=self.button_clicked),
                        ActionButton(content="tan", on_click=self.button_clicked),
                        ActionButton(content="√", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        ActionButton(content="x²", on_click=self.button_clicked),
                        ActionButton(content="log", on_click=self.button_clicked),
                        ActionButton(content="ln", on_click=self.button_clicked),
                        ActionButton(content="1/x", on_click=self.button_clicked),
                    ]
                ),
            ]
        )

        self.content = ft.Column(
            controls=[
                # 結果表示とSCIボタン
                ft.Row(
                    controls=[
                        ExtraActionButton(
                            content="SCI",
                            on_click=self.toggle_scientific
                        ),
                        self.result,
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),

                self.scientific_panel,

                ft.Row(
                    controls=[
                        ExtraActionButton(content="AC", on_click=self.button_clicked),
                        ExtraActionButton(content="+/-", on_click=self.button_clicked),
                        ExtraActionButton(content="%", on_click=self.button_clicked),
                        ActionButton(content="/", on_click=self.button_clicked),
                    ]
                ),

                ft.Row(
                    controls=[
                        DigitButton(content="7", on_click=self.button_clicked),
                        DigitButton(content="8", on_click=self.button_clicked),
                        DigitButton(content="9", on_click=self.button_clicked),
                        ActionButton(content="*", on_click=self.button_clicked),
                    ]
                ),

                ft.Row(
                    controls=[
                        DigitButton(content="4", on_click=self.button_clicked),
                        DigitButton(content="5", on_click=self.button_clicked),
                        DigitButton(content="6", on_click=self.button_clicked),
                        ActionButton(content="-", on_click=self.button_clicked),
                    ]
                ),

                ft.Row(
                    controls=[
                        DigitButton(content="1", on_click=self.button_clicked),
                        DigitButton(content="2", on_click=self.button_clicked),
                        DigitButton(content="3", on_click=self.button_clicked),
                        ActionButton(content="+", on_click=self.button_clicked),
                    ]
                ),

                ft.Row(
                    controls=[
                        DigitButton(
                            content="0",
                            expand=2,
                            on_click=self.button_clicked
                        ),
                        DigitButton(content=".", on_click=self.button_clicked),
                        ActionButton(content="=", on_click=self.button_clicked),
                    ]
                ),
            ]
        )

    # 科学計算モードの切り替え
    def toggle_scientific(self, e):
        self.scientific_panel.visible = not self.scientific_panel.visible
        self.update()

    # 数値の表示形式を整える
    def format_number(self, num):
        if not math.isfinite(num):
            return "Error"

        if num % 1 == 0:
            return str(int(num))

        return format(num, ".12g")

    # ボタンが押されたときの処理
    def button_clicked(self, e):

        data = e.control.content
        print(f"Button clicked: {data}")

        if self.result.value == "Error" or data == "AC":
            self.result.value = "0"
            self.reset()

        elif data in ("1", "2", "3", "4", "5",
                      "6", "7", "8", "9", "0", "."):

            if self.result.value == "0" or self.new_operand:
                self.result.value = data
                self.new_operand = False

            elif data == ".":
                if "." not in self.result.value:
                    self.result.value += "."

            else:
                self.result.value += data

        # 四則演算
        elif data in ("+", "-", "*", "/"):

            self.result.value = self.calculate(
                self.operand1,
                float(self.result.value),
                self.operator
            )

            self.operator = data

            if self.result.value == "Error":
                self.operand1 = 0
            else:
                self.operand1 = float(self.result.value)

            self.new_operand = True

        # イコール
        elif data == "=":

            self.result.value = self.calculate(
                self.operand1,
                float(self.result.value),
                self.operator
            )

            self.reset()

        # パーセント
        elif data == "%":
            self.result.value = self.format_number(
                float(self.result.value) / 100
            )
            self.reset()

        # 符号反転
        elif data == "+/-":
            self.result.value = self.format_number(
                -float(self.result.value)
            )

        # 科学計算機能
        else:
            self.scientific_calculate(data)

        self.update()

    # 科学計算の処理
    def scientific_calculate(self, operation):

        num = float(self.result.value)

        try:

            if operation == "sin":
                answer = math.sin(math.radians(num))

            elif operation == "cos":
                answer = math.cos(math.radians(num))

            elif operation == "tan":
                # 90度、270度などは計算できない
                if abs(math.cos(math.radians(num))) < 1e-12:
                    raise ValueError

                answer = math.tan(math.radians(num))

            elif operation == "√":
                answer = math.sqrt(num)

            elif operation == "x²":
                answer = num ** 2

            elif operation == "log":
                answer = math.log10(num)

            elif operation == "ln":
                answer = math.log(num)

            elif operation == "1/x":
                answer = 1 / num

            else:
                return

            self.result.value = self.format_number(answer)
            self.new_operand = True

        except (ValueError, ZeroDivisionError, OverflowError):
            self.result.value = "Error"
            self.reset()

    # 四則演算の計算処理
    def calculate(self, operand1, operand2, operator):

        try:
            if operator == "+":
                answer = operand1 + operand2

            elif operator == "-":
                answer = operand1 - operand2

            elif operator == "*":
                answer = operand1 * operand2

            elif operator == "/":
                if operand2 == 0:
                    return "Error"

                answer = operand1 / operand2

            else:
                return "Error"

            return self.format_number(answer)

        except (ValueError, OverflowError):
            return "Error"

    # 初期化
    def reset(self):
        self.operator = "+"
        self.operand1 = 0
        self.new_operand = True


def main(page: ft.Page):

    page.title = "科学計算機能付き電卓"

    calc = CalculatorApp()

    page.add(calc)


if __name__ == "__main__":
    ft.run(main)
