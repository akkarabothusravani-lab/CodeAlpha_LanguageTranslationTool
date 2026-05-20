from tkinter import *
from tkinter import ttk
from deep_translator import GoogleTranslator

def translate_text():
    text = input_text.get("1.0", END)
    source = source_lang.get()
    target = target_lang.get()

    translated = GoogleTranslator(source=source, target=target).translate(text)

    output_text.delete("1.0", END)
    output_text.insert(END, translated)

root = Tk()
root.title("Language Translation Tool")
root.geometry("600x500")

Label(root, text="Enter Text").pack()

input_text = Text(root, height=8, width=60)
input_text.pack()

languages = [
    "english",
    "telugu",
    "hindi",
    "french",
    "german",
    "spanish"
]

source_lang = ttk.Combobox(root, values=languages)
source_lang.set("english")
source_lang.pack()

target_lang = ttk.Combobox(root, values=languages)
target_lang.set("telugu")
target_lang.pack()

Button(root, text="Translate", command=translate_text).pack(pady=10)

Label(root, text="Translated Text").pack()

output_text = Text(root, height=8, width=60)
output_text.pack()

root.mainloop()