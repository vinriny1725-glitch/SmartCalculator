
from datetime import date
from pathlib import Path

from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.switch import Switch
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window

from engine import CalculatorEngine
from core.unit_converter import CATEGORIES, UNITS
from core import statistics_calculator as stats


BG = (0.035, 0.055, 0.09, 1)
PANEL = (0.075, 0.10, 0.15, 1)
ACCENT = (0.22, 0.55, 0.95, 1)
TEXT = (0.92, 0.95, 1, 1)
MUTED = (0.62, 0.69, 0.79, 1)


class SmartCalculatorApp(App):
    title = "Smart Calculator"

    def build(self):
        Window.clearcolor = BG
        self.engine = CalculatorEngine(data_dir=self.user_data_dir)
        self.inputs = {}
        self.current_content = None

        self.root_box = BoxLayout(
            orientation="vertical",
            padding=dp(14),
            spacing=dp(9)
        )

        self.header = BoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(52),
            spacing=dp(8)
        )
        self.header_label = Label(
            text="[b]SMART CALCULATOR[/b]",
            markup=True,
            color=TEXT,
            font_size="19sp",
            halign="left"
        )
        self.header.add_widget(self.header_label)
        self.root_box.add_widget(self.header)

        self.content = BoxLayout(
            orientation="vertical",
            spacing=dp(9),
            size_hint_y=None
        )
        self.content.bind(minimum_height=self.content.setter("height"))

        self.scroll = ScrollView(do_scroll_x=False)
        self.scroll.add_widget(self.content)
        self.root_box.add_widget(self.scroll)

        self.footer = BoxLayout(
            size_hint_y=None,
            height=dp(54),
            spacing=dp(8)
        )
        self.add_button(self.footer, "HOME", self.home, ACCENT)
        self.add_button(self.footer, "HISTORY", self.show_history)
        self.add_button(self.footer, "SETTINGS", self.show_settings)
        self.root_box.add_widget(self.footer)

        self.home()
        return self.root_box

    def add_label(self, parent, text, size=16, color=TEXT, height=None):
        widget = Label(
            text=str(text),
            color=color,
            font_size=f"{size}sp",
            halign="left",
            valign="middle",
            size_hint_y=None,
            height=dp(height or 38)
        )
        widget.bind(size=lambda obj, val: setattr(obj, "text_size", (val[0], None)))
        parent.add_widget(widget)
        return widget

    def add_button(self, parent, text, callback, color=PANEL):
        button = Button(
            text=str(text),
            size_hint_y=None,
            height=dp(48),
            background_normal="",
            background_color=color,
            color=TEXT,
            font_size="14sp"
        )
        button.bind(on_release=lambda *_: callback())
        parent.add_widget(button)
        return button

    def clear(self, title):
        self.content.clear_widgets()
        self.inputs = {}
        self.header_label.text = f"[b]{title}[/b]"
        self.scroll.scroll_y = 1

    def section(self, text):
        self.add_label(self.content, text, 17, ACCENT, 42)

    def home(self):
        self.clear("SMART CALCULATOR")
        self.add_label(
            self.content,
            "Your all-in-one calculator",
            15, MUTED, 32
        )

        last = self.engine.last_answer
        self.add_label(
            self.content,
            "LAST ANSWER: " + (
                self.engine.format_result(last) if last is not None else "—"
            ),
            15, TEXT, 42
        )

        self.section("CALCULATOR")
        self.add_button(
            self.content, "Basic & Scientific Calculator",
            self.basic_menu, ACCENT
        )
        self.add_button(
            self.content, "Smart Expression Calculator",
            self.expression_form
        )

        self.section("TOOLS")
        entries = [
            ("Unit Converter", self.unit_menu),
            ("Financial Calculator", self.finance_menu),
            ("Equation Solver", self.equation_menu),
            ("Date & Time Calculator", self.date_menu),
            ("Statistics Calculator", self.statistics_menu),
            ("Graph Plotter", self.graph_form),
            ("Smart Percentage Tools", self.percentage_menu),
        ]
        for label, callback in entries:
            self.add_button(self.content, label, callback)

        self.section("MEMORY")
        row = BoxLayout(
            size_hint_y=None, height=dp(48), spacing=dp(6)
        )
        for label, action in [
            ("STORE", "store"), ("RECALL", "recall"),
            ("M+", "add"), ("M-", "subtract"), ("CLEAR", "clear")
        ]:
            self.add_button(
                row, label,
                lambda a=action: self.memory_action(a)
            )
        self.content.add_widget(row)

    def show_result(self, title, result):
        self.clear(title)
        self.section("RESULT")
        if isinstance(result, (tuple, list)):
            for index, value in enumerate(result, 1):
                display = (
                    self.engine.format_result(value)
                    if isinstance(value, (int, float)) and not isinstance(value, bool)
                    else str(value)
                )
                self.add_label(self.content, f"{index}. {display}", 16)
        else:
            display = (
                self.engine.format_result(result)
                if isinstance(result, (int, float)) and not isinstance(result, bool)
                else str(result)
            )
            self.add_label(self.content, display, 23, ACCENT, 65)
        self.add_button(self.content, "COPY RESULT", lambda: self.copy_result(result))
        self.add_button(self.content, "BACK TO HOME", self.home, ACCENT)

    def copy_result(self, result):
        try:
            from kivy.core.clipboard import Clipboard
            Clipboard.copy(str(result))
            self.notice("Result copied.")
        except Exception as error:
            self.notice(str(error))

    def notice(self, message):
        self.add_label(self.content, message, 14, ACCENT, 48)

    def form(self, title, fields, callback):
        self.clear(title)
        self.section("ENTER VALUES")
        for key, label, default in fields:
            self.add_label(self.content, label, 14, MUTED, 27)
            field = TextInput(
                text=str(default),
                multiline=False,
                size_hint_y=None,
                height=dp(48),
                font_size="17sp",
                padding=(dp(10), dp(10)),
                background_normal="",
                background_active="",
                background_color=PANEL,
                foreground_color=TEXT,
                cursor_color=ACCENT
            )
            self.inputs[key] = field
            self.content.add_widget(field)

        self.add_button(
            self.content, "CALCULATE",
            lambda: self.run_form(callback), ACCENT
        )
        self.add_button(self.content, "CANCEL", self.home)

    def values(self):
        return {key: field.text.strip() for key, field in self.inputs.items()}

    def run_form(self, callback):
        try:
            callback(self.values())
        except Exception as error:
            self.notice(f"Error: {error}")

    def basic_menu(self):
        self.clear("BASIC & SCIENTIFIC")
        groups = [
            ("BASIC", [
                (1, "Addition", 2), (2, "Subtraction", 2),
                (3, "Multiplication", 2), (4, "Division", 2),
                (5, "Power", 2), (7, "Percentage of", 2)
            ]),
            ("SCIENTIFIC", [
                (6, "Square Root", 1), (8, "Sine (degrees)", 1),
                (9, "Cosine (degrees)", 1), (10, "Tangent (degrees)", 1),
                (11, "Log base 10", 1), (12, "Factorial", 1),
                (15, "Inverse Sine", 1), (16, "Inverse Cosine", 1),
                (17, "Inverse Tangent", 1), (18, "Natural Log", 1),
                (19, "Exponential", 1), (20, "Absolute Value", 1),
                (21, "Reciprocal", 1)
            ]),
            ("ADVANCED", [
                (22, "Simplify Fraction", 2), (23, "GCD", 2),
                (24, "LCM", 2), (25, "Permutation", 2),
                (26, "Combination", 2), (27, "Modulo", 2),
                (28, "Round", 2), (29, "Floor", 1),
                (30, "Ceiling", 1)
            ])
        ]
        for heading, operations in groups:
            self.section(heading)
            for choice, label, count in operations:
                self.add_button(
                    self.content, label,
                    lambda c=choice, n=count, name=label:
                        self.basic_form(c, n, name)
                )

    def basic_form(self, choice, count, label):
        fields = [("a", "First number", "0")]
        if count == 2:
            fields.append(("b", "Second number", "0"))
        if choice == 28:
            fields[1] = ("b", "Decimal places (-12 to 12)", "2")

        def execute(v):
            args = [float(v["a"])]
            if count == 2:
                args.append(float(v["b"]))
            result = self.engine.calculate_basic(choice, *args)
            self.show_result(label, result)

        self.form(label, fields, execute)

    def expression_form(self):
        def execute(v):
            self.show_result(
                "EXPRESSION RESULT",
                self.engine.evaluate(v["expression"])
            )
        self.form(
            "SMART EXPRESSION",
            [("expression", "Expression (e.g. sqrt(25) + 3)", "sqrt(25) + 3")],
            execute
        )

    def unit_menu(self):
        self.clear("UNIT CONVERTER")
        self.section("SELECT CATEGORY")
        for category in CATEGORIES:
            self.add_button(
                self.content, category.title(),
                lambda c=category: self.unit_form(c)
            )

    def unit_form(self, category):
        available = (
            ["C", "F", "K"] if category == "temperature"
            else list(UNITS[category].keys())
        )
        self.clear(category.upper() + " CONVERTER")
        self.add_label(self.content, "Value", 14, MUTED, 27)
        value = TextInput(
            text="1", multiline=False, size_hint_y=None,
            height=dp(48), font_size="17sp"
        )
        self.content.add_widget(value)
        self.add_label(self.content, "From unit", 14, MUTED, 27)
        from_unit = Spinner(
            text=available[0], values=available,
            size_hint_y=None, height=dp(48)
        )
        self.content.add_widget(from_unit)
        self.add_label(self.content, "To unit", 14, MUTED, 27)
        to_unit = Spinner(
            text=available[1] if len(available) > 1 else available[0],
            values=available, size_hint_y=None, height=dp(48)
        )
        self.content.add_widget(to_unit)

        def execute():
            try:
                result = self.engine.convert(
                    float(value.text.strip()), category,
                    from_unit.text, to_unit.text
                )
                self.show_result(
                    "CONVERSION RESULT",
                    f"{self.engine.format_result(result)} {to_unit.text}"
                )
            except (ValueError, OverflowError) as error:
                self.notice(f"Error: {error}")

        self.add_button(self.content, "CONVERT", execute, ACCENT)
        self.add_button(self.content, "BACK", self.unit_menu)

    def finance_menu(self):
        items = [
            ("simple_interest", "Simple Interest",
             ["Principal", "Annual rate (%)", "Years"]),
            ("compound_interest", "Compound Interest",
             ["Principal", "Annual rate (%)", "Years", "Compounds per year"]),
            ("loan_emi", "Loan EMI",
             ["Loan amount", "Annual rate (%)", "Months"]),
            ("loan_repayment", "Loan Repayment",
             ["Loan amount", "Annual rate (%)", "Months"]),
            ("discount", "Discount", ["Original price", "Discount (%)"]),
            ("profit_loss", "Profit and Loss", ["Cost price", "Selling price"]),
            ("tax_calculator", "Tax Calculator", ["Amount", "Tax rate (%)"]),
            ("percentage_change", "Percentage Change", ["Old value", "New value"]),
        ]
        self.clear("FINANCIAL CALCULATOR")
        for operation, label, names in items:
            self.add_button(
                self.content, label,
                lambda op=operation, title=label, fields=names:
                    self.finance_form(op, title, fields)
            )

    def finance_form(self, operation, title, names):
        fields = [(f"v{i}", name, "0") for i, name in enumerate(names)]
        def execute(v):
            result = self.engine.finance(
                operation, *[float(v[f"v{i}"]) for i in range(len(names))]
            )
            self.show_result(title, result)
        self.form(title, fields, execute)

    def equation_menu(self):
        items = [
            ("solve_linear", "Linear Equation", ["a", "b"]),
            ("solve_quadratic", "Quadratic Equation", ["a", "b", "c"]),
            ("solve_simultaneous", "Simultaneous Equations",
             ["a1", "b1", "c1", "a2", "b2", "c2"])
        ]
        self.clear("EQUATION SOLVER")
        for op, title, names in items:
            self.add_button(
                self.content, title,
                lambda o=op, t=title, n=names: self.equation_form(o, t, n)
            )

    def equation_form(self, operation, title, names):
        fields = [(name, name, "1") for name in names]
        def execute(v):
            result = self.engine.solve_equation(
                operation, *[float(v[name]) for name in names]
            )
            self.show_result(title, result)
        self.form(title, fields, execute)

    def date_menu(self):
        items = [
            ("date_difference", "Date Difference",
             [("first", "First date (YYYY-MM-DD)", date.today().isoformat()),
              ("second", "Second date (YYYY-MM-DD)", date.today().isoformat())]),
            ("add_days", "Add Days",
             [("value", "Date (YYYY-MM-DD)", date.today().isoformat()),
              ("days", "Days", "30")]),
            ("subtract_days", "Subtract Days",
             [("value", "Date (YYYY-MM-DD)", date.today().isoformat()),
              ("days", "Days", "30")]),
            ("calculate_age", "Calculate Age",
             [("birth", "Birth date (YYYY-MM-DD)", "2000-01-01"),
              ("on_date", "Calculate on (YYYY-MM-DD)", date.today().isoformat())]),
            ("days_in_month", "Days in Month",
             [("year", "Year", str(date.today().year)),
              ("month", "Month (1-12)", str(date.today().month))]),
            ("days_in_year", "Days in Year",
             [("year", "Year", str(date.today().year))]),
            ("is_leap_year", "Leap Year",
             [("year", "Year", str(date.today().year))]),
            ("weekday", "Weekday",
             [("value", "Date (YYYY-MM-DD)", date.today().isoformat())]),
        ]
        self.clear("DATE & TIME")
        for op, title, fields in items:
            self.add_button(
                self.content, title,
                lambda o=op, t=title, f=fields: self.date_form(o, t, f)
            )

    def date_form(self, operation, title, fields):
        def execute(v):
            args = []
            for key, _, _ in fields:
                value = v[key]
                if key in ("days", "year", "month"):
                    value = int(value)
                args.append(value)
            result = self.engine.date_calculation(operation, *args)
            self.show_result(title, result)
        self.form(title, fields, execute)

    def statistics_menu(self):
        items = [
            ("count", "Count"), ("total", "Total"),
            ("mean", "Mean"), ("median", "Median"),
            ("mode", "Mode"), ("data_range", "Range"),
            ("variance", "Variance"),
            ("standard_deviation", "Standard Deviation")
        ]
        self.clear("STATISTICS")
        for op, title in items:
            self.add_button(
                self.content, title,
                lambda o=op, t=title: self.statistics_form(o, t)
            )

    def statistics_form(self, operation, title):
        def execute(v):
            values = stats.parse_values(v["values"])
            result = self.engine.statistics(operation, values)
            self.show_result(title, result)
        self.form(
            title,
            [("values", "Numbers separated by commas", "10, 20, 30, 40")],
            execute
        )

    def graph_form(self):
        fields = [
            ("expression", "Function of x (e.g. x**2)", "x**2"),
            ("xmin", "X minimum", "-10"),
            ("xmax", "X maximum", "10"),
            ("ymin", "Y minimum", "-10"),
            ("ymax", "Y maximum", "10"),
        ]
        def execute(v):
            result = self.engine.graph(
                [v["expression"]],
                xmin=float(v["xmin"]), xmax=float(v["xmax"]),
                ymin=float(v["ymin"]), ymax=float(v["ymax"])
            )
            self.show_result("GRAPH", result)
        self.form("GRAPH PLOTTER", fields, execute)

    def percentage_menu(self):
        items = [
            ("percentage_of", "Percentage Of",
             [("percent", "Percentage", "10"), ("number", "Number", "200")]),
            ("percentage_change", "Percentage Change",
             [("old", "Old value", "100"), ("new", "New value", "120")]),
            ("adjust_by_percentage", "Increase / Decrease",
             [("number", "Original number", "100"),
              ("percent", "Percentage", "10")])
        ]
        self.clear("SMART PERCENTAGE")
        for op, title, fields in items:
            self.add_button(
                self.content, title,
                lambda o=op, t=title, f=fields:
                    self.percentage_form(o, t, f)
            )

    def percentage_form(self, operation, title, fields):
        if operation == "adjust_by_percentage":
            fields = fields + [("increase", "Increase? (yes/no)", "yes")]
        def execute(v):
            args = []
            for key, _, _ in fields:
                if key == "increase":
                    continue
                args.append(float(v[key]))
            kwargs = {}
            if operation == "adjust_by_percentage":
                answer = v["increase"].casefold()
                if answer not in ("yes", "no", "true", "false"):
                    raise ValueError("Enter yes or no.")
                kwargs["increase"] = answer in ("yes", "true")
            result = self.engine.smart_percentage(operation, *args, **kwargs)
            self.show_result(title, result)
        self.form(title, fields, execute)

    def memory_action(self, action):
        try:
            result = self.engine.memory_action(action)
            if action == "recall":
                self.show_result("MEMORY", result)
            else:
                self.notice(f"Memory: {result}")
        except Exception as error:
            self.notice(f"Memory: {error}")

    def show_history(self):
        self.clear("CALCULATION HISTORY")
        history = self.engine.get_history()
        if not history:
            self.add_label(self.content, "No calculations recorded yet.", 15, MUTED)
        else:
            for item in history:
                self.add_label(
                    self.content,
                    f"{item.get('expression', '')}\n= {item.get('result', '')}",
                    14, TEXT, 62
                )
        self.add_button(
            self.content, "CLEAR HISTORY",
            self.clear_history, ACCENT
        )

    def clear_history(self):
        self.engine.clear_history()
        self.show_history()
        self.notice("History cleared.")

    def show_settings(self):
        self.clear("SETTINGS")
        self.section("DISPLAY")
        self.add_label(self.content, "Decimal places (0–15)", 14, MUTED, 28)
        places = Spinner(
            text=str(self.engine.settings["decimal_places"]),
            values=[str(i) for i in range(16)],
            size_hint_y=None, height=dp(48)
        )
        self.content.add_widget(places)
        self.add_label(self.content, "Scientific notation", 14, MUTED, 28)
        scientific = Switch(
            active=self.engine.settings["scientific_notation"],
            size_hint_y=None, height=dp(48)
        )
        self.content.add_widget(scientific)

        def save():
            self.engine.set_settings(
                decimal_places=int(places.text),
                scientific_notation=scientific.active
            )
            self.notice("Settings saved.")
        self.add_button(self.content, "SAVE SETTINGS", save, ACCENT)


if __name__ == "__main__":
    SmartCalculatorApp().run()
