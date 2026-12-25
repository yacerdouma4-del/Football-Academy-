
from kivy.app import App
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.metrics import dp
from kivy.uix.image import Image
from kivy.core.window import Window
from kivy.graphics import Color, Line


class FootballAcademyApp(App):

    def build(self):

        Window.clearcolor = (0, 0, 0, 1)

        self.sm = ScreenManager()

        # الصفحة الأولى

        home = Screen(name='home')

        root = AnchorLayout(
            anchor_x='center',
            anchor_y='center'
        )

        layout = BoxLayout(
            orientation='vertical',
            size_hint=(0.8, 0.5)
        )

        title = Label(
            text='Football Academy Training',
            size_hint=(1, 0.5),
            font_size='30',
            bold=True,
            color=(0, 1, 0, 1)
        )

        subtitle = Label(
            text='Train Like A pro',
            size_hint=(1, 0.5),
            font_size='18',
            bold=True,
            color=(0, 1, 0, 1)
        )

        button = Button(
            text='START TRAINING',
            size_hint=(0.4, 0.2),
            background_normal='',
            background_color=(0, 0.8, 0, 1),
            pos_hint={'center_x': 0.5}
        )

        button.bind(on_press=self.start_training)

        layout.add_widget(title)
        layout.add_widget(subtitle)
        layout.add_widget(button)

        root.add_widget(layout)
        home.add_widget(root)

        # الصفحة الثانية

        training = Screen(name='training')

        training_layout = BoxLayout(
            orientation='vertical',
            spacing=dp(25),
            padding=dp(20)
        )

        title = Label(
            text='Training Menu',
            font_size='28sp',
            color=(0, 1, 0, 1),
            size_hint_y=0.2
        )

        cell_size = Window.width * 0.43

        grid = GridLayout(
            cols=2,
            spacing=dp(10),
            size_hint=(None, None),
            col_force_default=True,
            col_default_width=cell_size,
            row_force_default=True,
            row_default_height=cell_size,
            width=(cell_size * 2) + dp(10),
            height=(cell_size * 2) + dp(10)
        )

        grid_holder = AnchorLayout(
            anchor_x='center',
            anchor_y='center'
        )

        grid_holder.add_widget(grid)

        training_layout.add_widget(title)
        training_layout.add_widget(grid_holder)

        training.add_widget(training_layout)

        # أسماء التمارين

        exercises = [
            'Passing',
            'Shooting',
            'Dribbling',
            'Ball Control'
        ]

        # إنشاء المربعات والصور

        for exercise in exercises:

            button = Button(
                text='',
                background_normal='',
                background_color=(0.18, 0.30, 0.29, 1),
                size_hint=(1, 1)
            )

            # الإطار الأخضر

            with button.canvas.after:

                Color(0, 1, 0, 1)

                border = Line(
                    rectangle=(
                        button.x,
                        button.y,
                        button.width,
                        button.height
                    ),
                    width=2
                )

            def update_border(instance, value, border=border):

                border.rectangle = (
                    instance.x,
                    instance.y,
                    instance.width,
                    instance.height
                )

            button.bind(
                pos=update_border,
                size=update_border
            )

            # تجهيز محتوى المربع

            content = BoxLayout(
                orientation='vertical'
            )

            content.size = button.size
            content.pos = button.pos

            button.bind(
                size=content.setter('size'),
                pos=content.setter('pos')
            )

            if exercise == 'Passing':

                picture = Image(
                    source='passing.jpg',
                    size_hint=(1, 0.75),
                    allow_stretch=True,
                    keep_ratio=True
                )

            elif exercise == 'Shooting':

                picture = Image(
                    source='shooting.jpg',
                    size_hint=(1, 0.75),
                    allow_stretch=True,
                    keep_ratio=True
                )

            elif exercise == 'Dribbling':

                picture = Image(
                    source='dribbling.jpg',
                    size_hint=(1, 0.75),
                    allow_stretch=True,
                    keep_ratio=True
                )

            elif exercise == 'Ball Control':

                picture = Image(
                    source='ball_control.jpg',
                    size_hint=(1, 0.75),
                    allow_stretch=True,
                    keep_ratio=True
                )

            label = Label(
                text=exercise,
                size_hint=(1, 0.25),
                color=(1, 1, 1, 1),
                bold=True
            )

            content.add_widget(picture)
            content.add_widget(label)

            button.add_widget(content)

            grid.add_widget(button)

        self.sm.add_widget(home)
        self.sm.add_widget(training)

        self.sm.current = 'home'

        return self.sm

    def start_training(self, instance):

        self.sm.current = 'training'


FootballAcademyApp().run()
 