import random
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Ellipse, Line, Rectangle, Triangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget

Window.clearcolor = (0.11, 0.11, 0.11, 1)


class SceneCanvas(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.scene_type = None
        self.bind(pos=self.redraw, size=self.redraw)

    def set_scene(self, scene_type):
        self.scene_type = scene_type
        self.redraw()

    def redraw(self, *args):
        self.canvas.clear()
        if not self.scene_type:
            return

        w, h = self.width, self.height
        x0, y0 = self.x, self.y

        with self.canvas:
            Color(0.16, 0.16, 0.16, 1)
            Rectangle(pos=(x0, y0), size=(w, h))

            if self.scene_type == "lathe":
                Color(0.45, 0.45, 0.45, 1)
                Line(points=[x0 + w * 0.05, y0 + h * 0.12, x0 + w * 0.95, y0 + h * 0.12], width=2)
                Color(0.18, 0.35, 0.22, 1)
                Rectangle(pos=(x0 + w * 0.18, y0 + h * 0.12), size=(w * 0.14, h * 0.3))
                Rectangle(pos=(x0 + w * 0.68, y0 + h * 0.12), size=(w * 0.12, h * 0.3))
                Color(0.29, 0.48, 0.35, 1)
                Rectangle(pos=(x0 + w * 0.15, y0 + h * 0.42), size=(w * 0.70, h * 0.1))
                Rectangle(pos=(x0 + w * 0.18, y0 + h * 0.52), size=(w * 0.15, h * 0.22))
                Color(0.6, 0.6, 0.6, 1)
                Rectangle(pos=(x0 + w * 0.33, y0 + h * 0.56), size=(w * 0.07, h * 0.14))
                Color(0.23, 0.43, 0.30, 1)
                Rectangle(pos=(x0 + w * 0.72, y0 + h * 0.52), size=(w * 0.08, h * 0.16))
                Color(0.8, 0.8, 0.8, 1)
                Line(points=[x0 + w * 0.40, y0 + h * 0.63, x0 + w * 0.72, y0 + h * 0.63], width=3)

                Color(0.12, 0.56, 1.0, 1)
                Line(points=[x0 + w * 0.46, y0 + h * 0.72, x0 + w * 0.58, y0 + h * 0.54], width=4)
                Line(points=[x0 + w * 0.58, y0 + h * 0.72, x0 + w * 0.46, y0 + h * 0.54], width=4)
                Line(points=[x0 + w * 0.56, y0 + h * 0.54, x0 + w * 0.63, y0 + h * 0.35], width=3)
                Line(points=[x0 + w * 0.53, y0 + h * 0.52, x0 + w * 0.58, y0 + h * 0.30], width=3)
                Color(1.0, 0.8, 0.6, 1)
                Ellipse(pos=(x0 + w * 0.50, y0 + h * 0.74), size=(h * 0.16, h * 0.16))
                Color(0.8, 0.0, 0.0, 1)
                Ellipse(pos=(x0 + w * 0.42, y0 + h * 0.12), size=(w * 0.15, h * 0.07))

            elif self.scene_type == "finger":
                Color(0.36, 0.25, 0.20, 1)
                Rectangle(pos=(x0 + w * 0.05, y0 + h * 0.10), size=(w * 0.90, h * 0.15))
                Color(0.27, 0.51, 0.71, 1)
                Rectangle(pos=(x0 + w * 0.14, y0 + h * 0.25), size=(w * 0.14, h * 0.28))
                Color(0.44, 0.50, 0.56, 1)
                Rectangle(pos=(x0 + w * 0.17, y0 + h * 0.53), size=(w * 0.08, h * 0.14))
                Color(1.0, 0.3, 0.3, 1)
                Triangle(points=[
                    x0 + w * 0.23, y0 + h * 0.68,
                    x0 + w * 0.28, y0 + h * 0.71,
                    x0 + w * 0.23, y0 + h * 0.74
                ])
                Color(1.0, 0.8, 0.6, 1)
                Rectangle(pos=(x0 + w * 0.55, y0 + h * 0.35), size=(w * 0.16, h * 0.22))
                for i in range(3):
                    Rectangle(pos=(x0 + w * 0.48, y0 + h * (0.49 - i * 0.06)), size=(w * 0.07, h * 0.04))
                Color(0.0, 0.3, 1.0, 1)
                Rectangle(pos=(x0 + w * 0.53, y0 + h * 0.34), size=(w * 0.05, h * 0.06))
                Color(0.8, 0.0, 0.0, 1)
                Ellipse(pos=(x0 + w * 0.32, y0 + h * 0.25), size=(w * 0.10, h * 0.05))
                Color(1.0, 0.8, 0.6, 1)
                Rectangle(pos=(x0 + w * 0.34, y0 + h * 0.26), size=(w * 0.07, h * 0.04))

            elif self.scene_type == "hookah":
                Color(0.45, 0.45, 0.45, 1)
                Line(points=[x0 + w * 0.05, y0 + h * 0.12, x0 + w * 0.95, y0 + h * 0.12], width=2)
                Color(0.0, 0.74, 0.83, 1)
                Triangle(points=[
                    x0 + w * 0.22, y0 + h * 0.12,
                    x0 + w * 0.36, y0 + h * 0.12,
                    x0 + w * 0.29, y0 + h * 0.45
                ])
                Color(0.8, 0.8, 0.8, 1)
                Line(points=[x0 + w * 0.29, y0 + h * 0.42, x0 + w * 0.29, y0 + h * 0.75], width=3)
                Color(1.0, 0.2, 0.0, 1)
                Rectangle(pos=(x0 + w * 0.26, y0 + h * 0.75), size=(w * 0.06, h * 0.07))
                Color(0.55, 0.55, 0.55, 1)
                Line(points=[x0 + w * 0.31, y0 + h * 0.48, x0 + w * 0.48, y0 + h * 0.25, x0 + w * 0.58, y0 + h * 0.22], width=2)
                Color(1.0, 0.8, 0.6, 1)
                Ellipse(pos=(x0 + w * 0.56, y0 + h * 0.14), size=(h * 0.15, h * 0.15))
                Color(0.12, 0.56, 1.0, 1)
                Line(points=[x0 + w * 0.63, y0 + h * 0.20, x0 + w * 0.86, y0 + h * 0.16], width=5)
                Color(0.7, 0.7, 0.7, 0.65)
                for cx, cy, r in [(0.42, 0.72, 0.16), (0.52, 0.76, 0.20), (0.64, 0.70, 0.18)]:
                    Ellipse(pos=(x0 + w * cx, y0 + h * cy), size=(h * r, h * r))

            elif self.scene_type == "explosion":
                Color(1.0, 0.35, 0.0, 1)
                Ellipse(pos=(x0 + w * 0.30, y0 + h * 0.15), size=(w * 0.40, h * 0.70))
                Color(1.0, 0.85, 0.0, 1)
                Ellipse(pos=(x0 + w * 0.38, y0 + h * 0.28), size=(w * 0.24, h * 0.44))


class UPPKApp(App):
    def build(self):
        self.title = "Симулятор выживания в УППК"
        self.root_layout = BoxLayout(orientation="vertical", padding=12, spacing=8)

        self.stats_label = Label(
            text="",
            font_size="15sp",
            bold=True,
            color=(0, 1, 0.4, 1),
            size_hint_y=0.08,
            halign="center",
        )
        self.root_layout.add_widget(self.stats_label)

        self.gear_label = Label(
            text="",
            font_size="12sp",
            color=(0.7, 0.85, 1, 1),
            size_hint_y=0.06,
            halign="center",
        )
        self.root_layout.add_widget(self.gear_label)

        self.scene_canvas = SceneCanvas(size_hint_y=0.25)
        self.root_layout.add_widget(self.scene_canvas)

        self.story_label = Label(
            text="",
            font_size="15sp",
            color=(1, 1, 1, 1),
            size_hint_y=0.23,
            halign="center",
            valign="middle",
        )
        self.story_label.bind(size=self.story_label.setter("text_size"))
        self.root_layout.add_widget(self.story_label)

        self.buttons_box = BoxLayout(orientation="vertical", spacing=6, size_hint_y=0.38)
        self.root_layout.add_widget(self.buttons_box)

        self.active_event = None
        self.start_game()
        return self.root_layout

    def cancel_timers(self):
        if self.active_event:
            self.active_event.cancel()
            self.active_event = None

    def start_game(self, *args):
        self.cancel_timers()
        self.health = 100
        self.money = 150
        self.reputation = 50
        self.days = 1

        self.has_robe = False
        self.has_gloves = False
        self.has_mask = False

        self.story_label.color = (1, 1, 1, 1)
        self.scene_canvas.set_scene(None)
        self.show_hub(
            "День 1. Мастерские УППК (Ульяновск).\n"
            "Рауф Закальянович смотрит поверх очков:\n"
            "«Ну чё, салага, выбирай цех или дуй в магазин за СИЗами!»"
        )

    def update_header(self):
        self.stats_label.text = (
            f"День: {self.days} | HP: {self.health}% | {self.money} руб. | Уважение: {self.reputation}"
        )
        gear = []
        if self.has_robe:
            gear.append("Роба+Очки")
        if self.has_gloves:
            gear.append("Краги")
        if self.has_mask:
            gear.append("Маска")
        self.gear_label.text = "СИЗы: " + (", ".join(gear) if gear else "Нет (высокий риск!)")

    def clear_buttons(self):
        self.buttons_box.clear_widgets()

    def add_btn(self, text, callback, bg_color=(0.22, 0.22, 0.22, 1)):
        btn = Button(
            text=text,
            font_size="14sp",
            bold=True,
            background_normal="",
            background_color=bg_color,
            color=(1, 1, 1, 1),
        )
        btn.bind(on_press=callback)
        self.buttons_box.add_widget(btn)
        return btn

    def show_hub(self, message, scene=None):
        self.cancel_timers()
        self.update_header()
        self.clear_buttons()

        if self.health <= 0:
            self.game_over("От полученных травм ты вырубился прямо в цеху.", scene or "default")
            return

        self.scene_canvas.set_scene(scene)
        self.story_label.text = message

        self.add_btn("1. Токарный станок (Мини-игра: Поймай баланс)", self.start_lathe_game, (0.55, 0.08, 0.08, 1))
        self.add_btn("2. Напильник (Мини-игра: Успей напилить)", self.start_filing_game, (0.17, 0.36, 0.52, 1))
        self.add_btn("3. Сварка (Мини-игра: Удержи дугу)", self.start_welding_game, (0.70, 0.35, 0.0, 1))
        self.add_btn("4. Курилка за гаражами (Мини-игра: Стелс)", self.start_stealth_game, (0.33, 0.33, 0.33, 1))
        self.add_btn("5. Магазин СИЗов и шаурмы", self.open_shop, (0.18, 0.49, 0.20, 1))

    # --- МИНИ-ИГРА 1: ТОКАРНЫЙ СТАНОК ---
    def start_lathe_game(self, *args):
        self.clear_buttons()
        self.scene_canvas.set_scene(None)
        self.lathe_pos = 0
        self.lathe_dir = 1
        self.lathe_zone = 4 if self.has_robe else 2

        def tick(dt):
            self.lathe_pos += self.lathe_dir
            if self.lathe_pos >= 18:
                self.lathe_dir = -1
            elif self.lathe_pos <= 0:
                self.lathe_dir = 1

            bar = list("------------------")
            start_z = 9 - self.lathe_zone // 2
            for i in range(start_z, start_z + self.lathe_zone):
                bar[i] = "="
            bar[self.lathe_pos] = "█"

            self.story_label.text = (
                "ТОКАРНЫЙ СТАНОК!\n"
                "Останови резец, когда ползунок [█] внутри зелёной зоны [=]:\n\n"
                f"[{''.join(bar)}]"
            )

        self.active_event = Clock.schedule_interval(tick, 0.06)
        self.add_btn("ОСТАНОВИТЬ РЕЗЕЦ!", self.finish_lathe_game, (0.8, 0.1, 0.1, 1))

    def finish_lathe_game(self, *args):
        self.cancel_timers()
        start_z = 9 - self.lathe_zone // 2
        if start_z <= self.lathe_pos < start_z + self.lathe_zone:
            self.days += 1
            self.reputation += 20
            self.money += 120
            self.show_hub(
                "ИДЕАЛЬНО! Ты вовремя отвел резец и выточил деталь как бог!\n"
                "Рауф Закальянович дал премию +120 руб. и +20 уважения."
            )
        else:
            self.health = 0
            self.game_over(
                "ТЫ ПРОМАХНУЛСЯ! Резец закусило, рукав затянуло в патрон, и тебя намотало на шпиндель станка!",
                "lathe"
            )

    # --- МИНИ-ИГРА 2: НАПИЛЬНИК ---
    def start_filing_game(self, *args):
        self.clear_buttons()
        self.scene_canvas.set_scene(None)
        self.file_progress = 0
        self.file_target = 14 if self.has_gloves else 18
        self.file_time = 5.0

        def tick(dt):
            self.file_time -= dt
            if self.file_time <= 0:
                self.cancel_timers()
                self.health -= 45
                self.reputation -= 5
                self.show_hub(
                    "НЕ УСПЕЛ! В спешке рука соскочила на острый заусенец, и ты отодрал себе палец!\n"
                    "Рауф Закальянович замотал его синей изолентой (-45% HP).",
                    scene="finger"
                )
            else:
                self.story_label.text = (
                    f"ОБРАБОТКА МЕТАЛЛА!\n"
                    f"Жми кнопку как бешеный! Осталось: {self.file_time:.1f} сек.\n"
                    f"Готовность детали: {self.file_progress} / {self.file_target}"
                )

        self.active_event = Clock.schedule_interval(tick, 0.1)
        self.add_btn("ПИЛИТЬ НАПИЛЬНИКОМ! (ЖМИ БЫСТРО)", self.tap_filing, (0.17, 0.45, 0.70, 1))

    def tap_filing(self, *args):
        self.file_progress += 1
        if self.file_progress >= self.file_target:
            self.cancel_timers()
            self.days += 1
            self.reputation += 15
            self.money += 60
            self.show_hub(
                "ЗАЧЁТ! Ты сточил деталь ровно по чертежу!\n"
                "Получено +60 руб. и +15 уважения."
            )

    # --- МИНИ-ИГРА 3: СВАРКА ---
    def start_welding_game(self, *args):
        self.clear_buttons()
        self.scene_canvas.set_scene(None)
        self.weld_temp = 0
        self.is_welding = False

        def tick(dt):
            if self.is_welding:
                self.weld_temp += 4
            else:
                self.weld_temp = max(0, self.weld_temp - 2)

            if self.weld_temp >= 100:
                self.cancel_timers()
                self.health = 0
                self.game_over(
                    "ПЕРЕГРЕВ! Искра попала на баллон с ацетиленом, и сварочный цех взлетел на воздух!",
                    "explosion"
                )
                return

            self.story_label.text = (
                "СВАРОЧНЫЙ ЦЕХ!\n"
                "Зажми кнопку, нагрей шов до 60%–85% и отпусти!\n"
                f"Температура дуги: {self.weld_temp}% (100% = ВЗРЫВ!)"
            )

        self.active_event = Clock.schedule_interval(tick, 0.08)
        btn = Button(
            text="ЗАЖАТЬ ДЕРЖАК (ДЕРЖИ И ОТПУСТИ НА 60-85%)",
            font_size="14sp",
            bold=True,
            background_normal="",
            background_color=(0.8, 0.4, 0.0, 1),
        )
        btn.bind(on_press=self.weld_down)
        btn.bind(on_release=self.weld_up)
        self.buttons_box.add_widget(btn)

    def weld_down(self, *args):
        self.is_welding = True

    def weld_up(self, *args):
        self.is_welding = False
        self.cancel_timers()
        if 60 <= self.weld_temp <= 85:
            self.days += 1
            self.reputation += 20
            self.money += 90
            self.show_hub(
                f"КРАСОТА! Температура {self.weld_temp}% — идеальный провар!\n"
                "Рауф Закальянович доволен (+90 руб. и +20 уважения)."
            )
        else:
            dmg = 15 if self.has_mask else 40
            self.health -= dmg
            self.show_hub(
                f"НЕДОГРЕЛ ({self.weld_temp}%)! Шов развалился, а ты наловился «зайчиков» (-{dmg}% HP)."
            )

    # --- МИНИ-ИГРА 4: СТЕЛС В КУРИЛКЕ ---
    def start_stealth_game(self, *args):
        self.clear_buttons()
        self.scene_canvas.set_scene(None)
        self.rauf_coming = False
        self.story_label.text = (
            "КУРИЛКА ЗА ГАРАЖАМИ...\n"
            "Сидишь тихо, слушаешь шаги. Как только появится тревога — жми СПРЯТАТЬСЯ!"
        )

        wait_time = random.uniform(1.5, 4.0)
        self.active_event = Clock.schedule_once(self.trigger_rauf_alert, wait_time)
        self.add_btn("ЖДАТЬ...", self.stealth_early_tap, (0.3, 0.3, 0.3, 1))

    def stealth_early_tap(self, *args):
        if not self.rauf_coming:
            self.cancel_timers()
            self.reputation -= 10
            self.show_hub("Ты запаниковал раньше времени, выбежал из-за гаражей и спалился (-10 уважения).")

    def trigger_rauf_alert(self, dt):
        self.rauf_coming = True
        self.clear_buttons()
        self.story_label.text = "⚠️ ТРЕВОГА! ИДЁТ РАУФ ЗАКАЛЬЯНОВИЧ! ЖМИ БЫСТРЕЕ! ⚠️"
        self.add_btn("СПРЯТАТЬСЯ В КУСТЫ!", self.stealth_success, (0.9, 0.1, 0.1, 1))
        self.active_event = Clock.schedule_once(self.stealth_fail, 0.95)

    def stealth_success(self, *args):
        if self.rauf_coming:
            self.cancel_timers()
            self.days += 1
            self.show_hub("ФУХ! Ты вовремя нырнул за гараж, Рауф Закальянович прошёл мимо и не заметил!")

    def stealth_fail(self, dt):
        self.cancel_timers()
        self.health = 0
        self.game_over(
            "НЕ УСПЕЛ! Рауф Закальянович поймал тебя за гаражами, притащил огромный кальян на 5 углей "
            "и заставил скурить всю чашу без перерыва. Лёгкие не выдержали...",
            "hookah"
        )

    # --- МАГАЗИН ---
    def open_shop(self, *args):
        self.clear_buttons()
        self.scene_canvas.set_scene(None)
        self.story_label.text = (
            f"МАГАЗИН СИЗОВ И СТОЛОВКА (Баланс: {self.money} руб.)\n"
            "Экипировка упрощает мини-игры и снижает урон от ошибок!"
        )

        self.add_btn(
            "Роба и очки (150 руб.) — шире зона на станке" + (" [КУПЛЕНО]" if self.has_robe else ""),
            self.buy_robe,
            (0.25, 0.45, 0.25, 1),
        )
        self.add_btn(
            "Краги (120 руб.) — меньше кликов на напильнике" + (" [КУПЛЕНО]" if self.has_gloves else ""),
            self.buy_gloves,
            (0.25, 0.45, 0.25, 1),
        )
        self.add_btn(
            "Маска «Хамелеон» (150 руб.) — защита от сварки" + (" [КУПЛЕНО]" if self.has_mask else ""),
            self.buy_mask,
            (0.25, 0.45, 0.25, 1),
        )
        self.add_btn("Буржуйская шаурма (90 руб.) — +50% HP", self.buy_food, (0.60, 0.40, 0.15, 1))
        self.add_btn("Назад в мастерскую", lambda x: self.show_hub("Ты вернулся в цех к Рауфу Закальяновичу."))

    def buy_robe(self, *args):
        if not self.has_robe and self.money >= 150:
            self.money -= 150
            self.has_robe = True
            self.update_header()
            self.open_shop()

    def buy_gloves(self, *args):
        if not self.has_gloves and self.money >= 120:
            self.money -= 120
            self.has_gloves = True
            self.update_header()
            self.open_shop()

    def buy_mask(self, *args):
        if not self.has_mask and self.money >= 150:
            self.money -= 150
            self.has_mask = True
            self.update_header()
            self.open_shop()

    def buy_food(self, *args):
        if self.money >= 90 and self.health < 100:
            self.money -= 90
            self.health = min(100, self.health + 50)
            self.update_header()
            self.open_shop()

    def game_over(self, reason, scene_type="default"):
        self.cancel_timers()
        self.health = 0
        self.update_header()
        self.clear_buttons()
        self.scene_canvas.set_scene(scene_type)
        self.story_label.color = (1, 0.3, 0.3, 1)
        self.story_label.text = (
            f"💀 УППК лохи ты умер 💀\n\n"
            f"{reason}\n\n"
            f"Прожито дней: {self.days} | Уважение Рауфа З.: {self.reputation}"
        )
        self.add_btn("Начать заново (Новый семестр)", self.start_game, (0.55, 0.08, 0.08, 1))


if __name__ == "__main__":
    UPPKApp().run()
