from kivy.app import App
from kivy.uix.label import Label

class MzAlertApp(App):
    def build(self):
        return Label(text="Olá, Moçambique!\nMeu primeiro app no Kivy")

if __name__ == "__main__":
    MzAlertApp().run()
