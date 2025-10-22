from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import label

class meuApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical')

        self.label = Label(text="Olá Mundo", font_size=30)
        botao = Button(text="Clique em Min", font_size=24)

        layout.add_widget(self.label)
        layout.add_widget(botao)

        return layout

    def clique(self, instance):
        self.label.text = "Você clicou no botão"

if __name__ = "__main__"
    meuApp().run()