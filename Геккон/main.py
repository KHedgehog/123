from kivy.properties import StringProperty
from kivymd.app import MDApp
from kivy.lang import Builder
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.button import MDRectangleFlatButton, MDFillRoundFlatButton
from kivymd.uix.screen import MDScreen
from kivymd.uix.screenmanager import MDScreenManager
from kivy.uix.image import Image
from kivy.uix.behaviors import ButtonBehavior
from kivy.core.window import Window
import pygame
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.label import MDLabel
from kivy.properties import StringProperty
import os
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.core.audio import SoundLoader
import random
from kivy.clock import Clock
from kivy.uix.label import Label
from kivy.uix.behaviors import DragBehavior
from kivy.uix.label import Label
from kivy.animation import Animation
from kivy.properties import ListProperty, NumericProperty
from kivy.lang import Builder
from kivy.core.audio import SoundLoader
from kivy.uix.behaviors import DragBehavior
from kivy.properties import StringProperty, ListProperty, NumericProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivymd.app import MDApp
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.screen import MDScreen
from kivymd.uix.dialog import MDDialog
from kivymd.uix.list import OneLineListItem
from random import shuffle
from kivy.uix.videoplayer import VideoPlayer
from kivy.graphics import Color, RoundedRectangle
from kivymd.uix.card import MDCard
from kivymd.uix.textfield import MDTextField

Window.size = (480, 650)

pygame.mixer.init()

Letters_with_sticks = ["п", "н", "т", "г", "ш", "ц"]
buttons_array1 = []
Letters_with_hooks = ["б", "д", "з", "ф", "в", "ч", "щ"]
buttons_array2 = []
Letters_with_crossbars = ["ж", "к", "т", "н", "п", "м", "л"]
buttons_array3 = []
Letters_with_loops = ["с", "э", "р", "ъ", "ь"]
buttons_array4 = []
Letters_with_double_elements = ["ж", "х", "м", "ш", "щ"]
buttons_array5 = []
Special_consonants = ["й", "ц", "ч", "щ", "ъ", "ь"]



consonants = ['б', 'в', 'г', 'д', 'ж', 'з', 'й', 'к', 'л', 'м',
              'н', 'п', 'р', 'с', 'т', 'ф', 'х', 'ц', 'ч', 'ш', 'щ']
vowels = ['а', 'е', 'ё', 'и', 'о', 'у', 'ы', 'э', 'ю', 'я']


class SyllableScreen1(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = MDGridLayout(cols=5, spacing=10, padding=20, size_hint_y=None)
        self.layout.bind(minimum_height=self.layout.setter('height'))

        scroll = ScrollView()
        scroll.add_widget(self.layout)

        main_layout = MDFloatLayout()
        main_layout.add_widget(scroll)

        # Добавляем кнопку "назад"
        back_btn = ImageButton(
            source='back.png',
            size_hint=(.15, .15),
            pos_hint={'x': 0.8, "y": 0.85}
        )
        back_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'first'))

        main_layout.add_widget(back_btn)
        self.add_widget(main_layout)

        self.create_syllables()

    def create_syllables(self):
        for consonant in Letters_with_sticks:
            for vowel in vowels:
                syllable = consonant + vowel
                btn = MDRectangleFlatButton(
                    text=syllable,
                    size_hint=(None, None),
                    text_color=(0, 0, 0, 1),
                    size=("80dp", "60dp"),
                    on_release=self.play_syllable_sound,
                )
                buttons_array1.append(btn)
                self.layout.add_widget(btn)

    def play_syllable_sound(self, instance):
        print(f"Playing sound for: {instance.text}")

# Определение плеера
class CustomVideoPlayer(VideoPlayer):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.controls = False

# Определение экрана
class GreetingScreen(MDScreen):
    def foopass(self):
        if hasattr(self.manager, 'sound') and self.manager.sound:  # Проверяем, есть ли звук
            self.manager.sound.stop()
        self.manager.current = 'first'


class SoundGameScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.syllables = ["ба", "бо", "бу", "ва", "во", "ву", "га", "го", "гу"]
        self.current_syllable = None
        self.score = 0
        self.attempts = 0
        self.max_questions = 5

        self.layout = MDBoxLayout(orientation="vertical", padding=20, spacing=20)
        self.layout.bind(minimum_height=self.layout.setter('height'))

        # Верхняя панель
        self.top_panel = MDBoxLayout(size_hint=(1, 0.1), spacing=10)
        self.score_label = MDLabel(text=f"Счет: {self.score}")
        self.question_label = MDLabel(text=f"Вопрос 1/{self.max_questions}")
        self.top_panel.add_widget(self.score_label)
        self.top_panel.add_widget(self.question_label)

        # Кнопка воспроизведения
        self.play_btn = ImageButton(
            size_hint=(1, 0.2),
            on_release=self.play_sound,
            source='sound.png'
        )

        # Grid с вариантами
        self.answers_grid = MDGridLayout(cols=3, spacing=50, size_hint=(1, 0.6),padding=[20, 50])

        # Кнопка назад
        self.back_btn = ImageButton(
            source= 'back.png',
            size_hint= (.15, .15),
            on_release=self.go_back,
        )
        self.back_btn1 = Image(
            source='finger.png',
            size_hint=(.3, .3),
            pos_hint= {'x': .35, 'y': .2}
        )

        self.layout.add_widget(self.top_panel)
        self.layout.add_widget(self.play_btn)
        self.layout.add_widget(self.answers_grid)
        self.layout.add_widget(self.back_btn1)  # Изображение
        self.layout.add_widget(self.back_btn)

        scroll = ScrollView()
        scroll.add_widget(self.layout)
        self.add_widget(scroll)

        self.generate_question()

    def go_back(self, instance):
        self.manager.current = 'with_hooks'

    def load_sounds(self):
        self.sounds = {}
        for syllable in self.syllables:
            self.sounds[syllable] = SoundLoader.load(f'{syllable}.wav')

    def generate_question(self):
        self.attempts += 1
        if self.attempts > self.max_questions:
            self.show_results()
            return

        self.question_label.text = f"Вопрос {self.attempts}/{self.max_questions}"
        self.answers_grid.clear_widgets()

        self.current_syllable = random.choice(self.syllables)
        options = random.sample(self.syllables, 3)
        if self.current_syllable not in options:
            options[0] = self.current_syllable
        random.shuffle(options)

        for option in options:
            btn = Button(
                background_normal="",
                background_color=(0.529, 0.808, 0.922, 1),  # Белый фон (RGBA)
                text=option,
                font_size='60sp',
                size_hint=(None, None),
                size=(100, 100),  # Кнопка будет 100x100 пикселей
                color=(0, 0, 0, 1),  # Черный текст
                on_release=self.check_answer
            )
            btn.canvas.before.clear()
            self.answers_grid.add_widget(btn)

    def play_sound(self, instance):
        if self.current_syllable and hasattr(self, 'sounds'):
            sound = self.sounds.get(self.current_syllable)
            if sound:
                sound.play()

    def check_answer(self, instance):
        selected = instance.text
        if selected == self.current_syllable:
            self.score += 1
            self.score_label.text = f"Счет: {self.score}"
            instance.md_bg_color = (0, 1, 0, 1)
        else:
            instance.md_bg_color = (1, 0, 0, 1)

        from kivy.clock import Clock
        Clock.schedule_once(lambda dt: self.generate_question(), 1)

    def show_results(self):
        self.answers_grid.clear_widgets()
        result_label = MDLabel(
            text=f"Игра окончена!\nПравильных ответов: {self.score}/{self.max_questions}",
            halign="center"
        )
        self.answers_grid.add_widget(result_label)

        restart_btn = MDFillRoundFlatButton(
            text="Играть снова",
            on_release=self.restart_game
        )
        self.answers_grid.add_widget(restart_btn)

    def restart_game(self, instance):
        self.score = 0
        self.attempts = 0
        self.score_label.text = f"Счет: {self.score}"
        self.generate_question()

class LoadingScreen(MDScreen):
    def foopass(self):
        if hasattr(self.manager, 'sound') and self.manager.sound:  # Проверяем, есть ли звук
            self.manager.sound.stop()
        self.manager.current = 'second'
class SyllableScreen2(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.main_layout = MDBoxLayout(
            orientation="vertical",
            spacing=20,
            padding=20,
            size_hint_y=None
        )
        self.main_layout.bind(minimum_height=self.main_layout.setter('height'))

        scroll = ScrollView()
        scroll.add_widget(self.main_layout)

        back_btn = ImageButton(
            source='back.png',
            size_hint=(.15, .15),
            pos_hint={'x': 0.8, "y": 0.85},
            on_press=lambda x: setattr(self.manager, 'current', 'first')
        )

        self.add_widget(scroll)
        self.add_widget(back_btn)
        self.create_syllables()

    def create_syllables(self):
        current_group_layout = None

        for consonant in Letters_with_hooks:
            if current_group_layout is None:
                current_group_layout = MDGridLayout(
                    cols=5,
                    spacing=10,
                    size_hint_y=None,
                    adaptive_height=True
                )
                self.main_layout.add_widget(current_group_layout)

            for vowel in vowels:
                syllable = consonant + vowel
                btn = MDRectangleFlatButton(
                    text=syllable,
                    size_hint=(None, None),
                    text_color=(0, 0, 0, 1),
                    size=("80dp", "60dp"),
                    on_release=lambda x, syll=syllable: self.go_to_new_screen(syll),
                )
                buttons_array2.append(btn)
                current_group_layout.add_widget(btn)

            btn_exercise = MDRectangleFlatButton(
                text="Упражнения",
                size_hint=(1, None),
                height="100dp",
                md_bg_color=(1, 1, 1, 1),
                text_color=(0, 0, 0, 1),
                line_color=(0, 0, 0, 1),
                on_release=self.start_game
            )
            self.main_layout.add_widget(btn_exercise)
            current_group_layout = None

    def start_game(self, instance):
        """Запуск игры при нажатии на кнопку Упражнения"""
        if hasattr(self, 'manager'):
            if not self.manager.has_screen('sound_game'):
                game_screen = SoundGameScreen(name='sound_game')
                self.manager.add_widget(game_screen)

            # Загружаем звуки при первом переходе
            if not hasattr(self.manager.get_screen('sound_game'), 'sounds_loaded'):
                self.manager.get_screen('sound_game').load_sounds()
                self.manager.get_screen('sound_game').sounds_loaded = True

            self.manager.current = 'sound_game'

    def go_to_new_screen(self, syllable):
        if hasattr(self, 'manager'):
            trial_screen = self.manager.get_screen('trial_version')
            trial_screen.syllable = syllable
            self.manager.current = 'trial_version'
class ImageButton(ButtonBehavior, Image):
    pass


class FirstScreen(MDScreen):
    def show_loading_screen(self):
        self.manager.current = 'loading'
        Clock.schedule_once(self.go_to_target, 16.0)  # Через 2 секунды
        self.sound = SoundLoader.load("Давай начнем с изуче.mp3")
        if self.sound:
            self.sound.play()
        self.manager.sound = self.sound
    def go_to_target(self, dt):
        self.manager.current = 'second'


class SecondScreen(MDScreen):
    pass


class PlayScreen(MDScreen):
    pass

class To_begin_screen(MDScreen):
    def show_loading_screen(self):
        self.manager.current = 'greeting'
        Clock.schedule_once(self.go_to_target, 16.0)
        self.sound = SoundLoader.load("Привет меня зовут Са.mp3")
        if self.sound:
            self.sound.play()
        # Сохраняем звук в менеджере, чтобы GreetingScreen мог его остановить
        self.manager.sound = self.sound

    def go_to_target(self, dt):
        self.manager.current = 'first'

class Trial_versionScreen(MDScreen):
    syllable = StringProperty('')

class SentensScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Основной layout
        self.layout = MDBoxLayout(orientation='vertical', padding=20, spacing=10)

        # Метка для текста
        self.text_label = MDLabel(text="Составьте предложение", halign='center', size_hint_y=None, height="48dp")

        # Поле для ввода текста
        self.text_input = MDTextField(
            hint_text="Введите текст",
            size_hint=(1, None),
            height="48dp"
        )

        # Кнопка проверки
        self.check_btn = MDRaisedButton(
            text="Проверить предложение",
            size_hint=(None, None),
            size=("200dp", "48dp"),
            on_release=self.check_sentence
        )

        # Кнопка сброса
        self.reset_btn = MDRaisedButton(
            text="Сбросить",
            size_hint=(None, None),
            size=("200dp", "48dp"),
            on_release=self.reset_input
        )

        # Добавляем элементы в layout
        self.layout.add_widget(self.text_label)
        self.layout.add_widget(self.text_input)
        self.layout.add_widget(self.check_btn)
        self.layout.add_widget(self.reset_btn)

        self.add_widget(self.layout)

    def check_sentence(self, instance):
        """Функция для проверки введенного предложения"""
        user_input = self.text_input.text
        # Простая проверка: просто проверим, есть ли в предложении глаголы или существительные
        if any(word in user_input for word in ["пошел", "сказал", "видел", "сделал"]):
            self.text_label.text = "Предложение правильное!"
        else:
            self.text_label.text = "Предложение неправильное, попробуйте снова!"

    def reset_input(self, instance):
        """Функция для сброса поля ввода"""
        self.text_input.text = ""
        self.text_label.text = "Составьте предложение"




class ClickableSyllable(Label):
    target_pos = ListProperty([0, 0])
    is_correct = NumericProperty(0)
    original_pos = ListProperty([0, 0])
    sound_file = StringProperty('')  # Для хранения пути к звуковому файлу

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.original_pos = self.pos
        self.sound = None
        self.bind(on_touch_down=self.on_click)

        # Загружаем звук для слога
        if self.sound_file:
            self.sound = SoundLoader.load(self.sound_file)

    def on_click(self, instance, touch):
        if self.collide_point(*touch.pos):
            # Воспроизводим звук слога
            if self.sound:
                self.sound.play()

            anim = Animation(pos=self.target_pos, duration=0.5, t='out_back')
            anim.start(self)

            # Проверяем правильность
            if self.text in ['ко', 'за']:  # Правильные слоги для слова "коза"
                self.is_correct = 1
                self.color = (1, 0.5, 0.32, 1)  # Зеленый
                # Проверяем все ли правильные слоги на месте
                self.check_completion()
            else:
                self.is_correct = -1
                self.color = (1, 0, 0, 1)  # Красный
                Clock.schedule_once(lambda dt: self.return_to_original(), 1)

    def return_to_original(self):
        anim = Animation(pos=self.original_pos, duration=0.5, t='out_back')
        anim.start(self)
        self.color = (0, 0, 0, 1)
        self.is_correct = 0

    def check_completion(self):
        # Проверяем все ли правильные слоги на своих местах
        for child in self.parent.children:
            if child.text in ['ко', 'за'] and child.is_correct != 1:
                return

        # Если все правильно - переход через 2 секунды
        Clock.schedule_once(lambda dt: self.parent.parent.parent.go_to_next_screen(), 2)


class SyllableGameScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.sound = SoundLoader.load('goat_sound.mp3')
        Clock.schedule_once(self.setup_ui, 0.1)

    def setup_ui(self, dt):
        # Картинка козы
        image = Image(
            source='goat.png',
            size_hint=(None, None),
            size=('200dp', '200dp'),
            pos_hint={'center_x': 0.5}
        )
        image.bind(on_touch_down=self.play_sound)
        self.ids.image_box.add_widget(image)

        # Слоги с привязкой звуков
        syllables = [
            {'text': 'ко', 'sound': 'ko_sound.mp3'},
            {'text': 'за', 'sound': 'za_sound.mp3'},
            {'text': 'но', 'sound': 'no_sound.mp3'},
            {'text': 'са', 'sound': 'sa_sound.mp3'},
            {'text': 'ок', 'sound': 'ok_sound.mp3'},
            {'text': 'аз', 'sound': 'az_sound.mp3'}
        ]

        for i, syllable in enumerate(syllables):
            syllable_label = ClickableSyllable(
                text=syllable['text'],
                size_hint=(None, None),
                size=('100dp', '50dp'),
                font_size='24sp',
                color=(0, 0, 0, 1),
                halign='center',
                valign='middle',
                sound_file=syllable['sound']
            )

            # Позиционируем слоги в ряд
            syllable_label.pos = (100 + i * 120, 100)
            syllable_label.original_pos = syllable_label.pos

            # Целевые позиции для правильных слогов
            if syllable['text'] == 'ко':
                syllable_label.target_pos = [100, 300]  # Позиция для "ко"
            elif syllable['text'] == 'за':
                syllable_label.target_pos = [200, 300]  # Позиция для "за"

            self.ids.syllables_box.add_widget(syllable_label)

    def play_sound(self, instance, touch):
        if instance.collide_point(*touch.pos) and self.sound:
            self.sound.play()

    def go_to_next_screen(self):
        self.manager.current = 'cow_screen'
        # Переход на экран с корово


class CowGameScreen(MDScreen):
    current_word = StringProperty('')  # Текущее слово (например, "коро___")
    full_word = StringProperty('')  # Полное слово (например, "корова")
    word_sound = StringProperty('')  # Путь к звуку полного слова

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.available_syllables = []
        self.selected_syllables = []
        self.word_sound_obj = None
        self.syllable_sounds = {}
        Clock.schedule_once(self.setup_ui, 0.1)

    def setup_ui(self, dt):
        # Загружаем слово и слоги
        self.load_word("корова", "ко", ["ро", "ва", "ма", "ло", "за", "ка"])

        # Загружаем звуки
        self.word_sound_obj = SoundLoader.load('cow_sound.mp3')
        self.syllable_sounds = {
            'ро': SoundLoader.load('ro_sound.mp3'),
            'ва': SoundLoader.load('va_sound.mp3'),
            # ... другие слоги
        }

    def load_word(self, full_word, starting_part, syllables):
        """Загружаем новое слово для составления"""
        self.full_word = full_word
        self.current_word = starting_part + "___"
        self.available_syllables = syllables
        self.selected_syllables = []

        # Очищаем предыдущие виджеты
        self.ids.word_label.text = self.current_word
        self.ids.syllables_container.clear_widgets()
        self.ids.selected_container.clear_widgets()

        # Добавляем слоги для выбора
        for syllable in self.available_syllables:
            btn = MDRectangleFlatButton(
                text=syllable,
                size_hint=(None, None),
                size=("100dp", "100dp"),
                on_release=self.on_syllable_click,
                text_color=(0, 0, 0, 1),
                font_size = "40sp"
            )
            self.ids.syllables_container.add_widget(btn)

    def on_syllable_click(self, instance):
        """Обработка выбора слога"""
        syllable = instance.text

        # Воспроизводим звук слога
        if syllable in self.syllable_sounds and self.syllable_sounds[syllable]:
            self.syllable_sounds[syllable].play()

        # Добавляем слог к выбранным
        self.selected_syllables.append(syllable)
        self.update_word_display()

        # Проверяем завершение слова
        if self.check_word_completion():
            self.on_word_completed()

    def update_word_display(self):
        """Обновляем отображение слова"""
        # Собираем текущую версию слова
        displayed_word = self.current_word.split("___")[0]
        for syllable in self.selected_syllables:
            displayed_word += syllable


            # Если слово не завершено, добавляем подчеркивания
        if len(displayed_word) < len(self.full_word):
            displayed_word += "___"

        self.ids.word_label.text = displayed_word

        # Отображаем выбранные слоги
        self.ids.selected_container.clear_widgets()
        for syllable in self.selected_syllables:
            lbl = Label(
                text=syllable,
                size_hint=(None, None),
                size=("100dp", "100dp"),
                font_size="34sp",
                color = (0, 0, 0, 1)
            )
            self.ids.selected_container.add_widget(lbl)

    def check_word_completion(self):
        """Проверяем, правильно ли составлено слово"""
        current_attempt = self.current_word.split("___")[0] + "".join(self.selected_syllables)
        return current_attempt == self.full_word

    def on_word_completed(self):
        """Действия при правильном составлении слова"""
        # Воспроизводим звук слова
        if self.word_sound_obj:
            self.word_sound_obj.play()

        # Показываем сообщение об успехе
        self.ids.message_label.text = "Правильно! Молодец!"
        self.ids.message_label.color = (0, 0, 0, 1)  # Зеленый

        # Через 2 секунды переходим к следующему слову
        Clock.schedule_once(lambda dt: self.load_next_word(), 2)

    def load_next_word(self):
        """Загружаем следующее слово"""
        # Здесь можно реализовать переход к следующему слову
        # Например:
        self.load_word("машина", "ма", ["ши", "на", "ра", "то", "ли"])

    def play_full_word(self):
        """Воспроизведение полного слова"""
        if self.word_sound_obj:
            self.word_sound_obj.play()

    def reset_word(self):
        """Сброс текущего слова"""
        self.selected_syllables = []
        self.update_word_display()
        self.ids.message_label.text = ""
    def go_to_next_screen(self):
        self.manager.current = 'syllable_builder'
        # Переход на экран с корово

class DragLabel(DragBehavior, Label):
    syllable = StringProperty()

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.text = kwargs.get('syllable', '')


class SyllableBuilderScreen(MDScreen):
    current_word = StringProperty("")
    syllables = ListProperty([])
    correct_syllables = ListProperty([])
    sound = None

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.words = {
            "собака": ["со", "ба", "ка"],
            "машина": ["ма", "ши", "на"],
            "яблоко": ["я", "бло", "ко"],
            "молоко": ["мо", "ло", "ко"],
            "телефон": ["те", "ле", "фон"]
        }
        Clock.schedule_once(self.load_new_word, 0.1)

    def load_new_word(self, dt=None):
        # Выбираем случайное слово из словаря
        self.current_word = list(self.words.keys())[0]
        self.correct_syllables = self.words[self.current_word]

        # Создаем список всех возможных слогов
        all_syllables = []
        for word in self.words.values():
            all_syllables.extend(word)

        # Удаляем дубликаты и перемешиваем
        all_syllables = list(set(all_syllables))
        shuffle(all_syllables)

        # Берем 8 случайных слогов (включая правильные)
        self.syllables = self.correct_syllables.copy()
        while len(self.syllables) < 8 and len(self.syllables) < len(all_syllables):
            syll = all_syllables.pop()
            if syll not in self.syllables:
                self.syllables.append(syll)

        shuffle(self.syllables)
        self.update_syllables_ui()
        self.ids.drop_area.clear_widgets()
        self.ids.message_label.text = ""

    def update_syllables_ui(self):
        syllables_box = self.ids.syllables_box
        syllables_box.clear_widgets()

        for syllable in self.syllables:
            lbl = DragLabel(syllable=syllable, text=syllable)
            syllables_box.add_widget(lbl)

    def play_word(self):
        if self.sound:
            self.sound.stop()

        # В реальном приложении здесь должны быть звуковые файлы
        print(f"Произносится слово: {self.current_word}")

        # Имитация звука (в реальном приложении используйте SoundLoader)
        # self.sound = SoundLoader.load(f"audio/{self.current_word}.mp3")
        # if self.sound:
        #     self.sound.play()

    def check_word(self):
        drop_area = self.ids.drop_area
        user_word = ""

        for child in drop_area.children:
            if hasattr(child, 'syllable'):
                user_word += child.syllable

        if user_word == self.current_word:
            self.ids.message_label.text = "Правильно! Молодец!"
            self.ids.message_label.text_color = (0, 1, 0, 1)  # Зеленый
            Clock.schedule_once(lambda dt: self.load_new_word(), 2)
        else:
            self.ids.message_label.text = "Попробуй еще раз!"
            self.ids.message_label.text_color = (1, 0, 0, 1)  # Красный

class TextBuildingScreen(MDScreen):
    images = ListProperty([
        "2.png", "3.png", "4.png", "5.png", "6.png",
        "7.png", "8.png", "9.png", "10.png",
        "13.png", "14.png", "15.png"
    ])

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.main_layout = MDBoxLayout(
            orientation='vertical',
            padding=20,
            spacing=20
        )

        # Заголовок
        self.header_label = MDLabel(
            text="Задание 1. Разложить серию сюжетных картинок в соответствии с прочитанным текстом.",
            font_style='H6',
            halign='center',
            size_hint_y=0.1
        )

        # Текст задания в ScrollView
        self.task_text = (
            "Три котёнка — чёрный, серый и белый — увидели мышь и бросились за ней! "
            "Мышь прыгнула в банку с мукой. Котята — за ней! Мышь убежала. "
            "А из банки вылезли три белых котёнка. Три белых котёнка увидели на дворе лягушку "
            "и бросились за ней! Лягушка прыгнула в старую самоварную трубу. Котята — за ней! "
            "Лягушка ускакала, а из трубы вылезли три чёрных котёнка. "
            "Три чёрных котёнка увидели в пруду рыбу… и бросились за ней! "
            "Рыба уплыла, а из воды вынырнули три мокрых котёнка. "
            "Три мокрых котёнка пошли домой. По дороге они обсохли и стали как были: "
            "чёрный, серый и белый."
        )
        self.task_label = MDLabel(
            text=self.task_text,
            font_style='Body1',
            size_hint_y=None,
            height=300,
            text_size=(self.width - 40, None),
            halign='left'
        )
        self.scroll_view = ScrollView(size_hint_y=0.4)
        self.scroll_view.add_widget(self.task_label)

        # Прокручиваемая сетка для изображений
        self.grid_layout = MDGridLayout(
            cols=4,
            spacing=10,
            padding=10,
            size_hint_y=None,
            adaptive_height=True
        )
        self.grid_layout.bind(minimum_height=self.grid_layout.setter('height'))
        self.grid_scroll = ScrollView(size_hint_y=0.5)
        self.grid_scroll.add_widget(self.grid_layout)

        # Динамически добавляем MDCard с изображениями
        for image in self.images:
            card = MDCard(
                size_hint=(None, None),
                size=("100dp", "65dp"),
                elevation=1,
                orientation='vertical',
                padding="5dp"
            )
            img = Image(
                source=image,
                allow_stretch=True,
                keep_ratio=True
            )
            card.add_widget(img)
            self.grid_layout.add_widget(card)

        self.back_button = ImageButton(
            source='back.png',
            size_hint=(None, None),
            size=("50dp", "50dp"),
            pos_hint={"x": 0.02, "y": 0.02}
        )
        self.back_button.bind(on_press=lambda x: setattr(self.manager, 'current', 'first'))

        # Добавляем виджеты в основной контейнер
        self.main_layout.add_widget(self.header_label)
        self.main_layout.add_widget(self.scroll_view)
        self.main_layout.add_widget(self.grid_scroll)
        self.main_layout.add_widget(self.back_button)

        # Добавляем основной контейнер на экран
        self.add_widget(self.main_layout)

class MyApp(MDApp):
    def build(self):
        # Сначала загружаем KV-файл
        Builder.load_file('my.kv')

        # Создаем менеджер экранов
        sm = MDScreenManager()

        # Добавляем все экраны в правильном порядке
        sm.add_widget(To_begin_screen(name='begin'))
        sm.add_widget(FirstScreen(name='first'))
        sm.add_widget(SecondScreen(name='second'))
        sm.add_widget(PlayScreen(name='play'))
        sm.add_widget(SentensScreen(name='sentens'))
        sm.add_widget(SyllableScreen1(name='with_sticks'))
        sm.add_widget(SyllableScreen2(name='with_hooks'))
        sm.add_widget(Trial_versionScreen(name='trial_version'))
        sm.add_widget(SoundGameScreen(name='sound_game'))
        sm.add_widget(LoadingScreen(name='loading'))
        sm.add_widget(GreetingScreen(name='greeting'))
        sm.add_widget(SyllableGameScreen(name='syllable_game'))
        sm.add_widget(CowGameScreen(name='cow_screen'))
        sm.add_widget(SyllableBuilderScreen(name='syllable_builder'))
        sm.add_widget(TextBuildingScreen(name='text_building'))
        return sm

if __name__ == '__main__':
    MyApp().run()