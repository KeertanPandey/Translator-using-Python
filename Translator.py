import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator


# Language list
languages = {
    "English": "en",
    "Hindi": "hi",
    "Punjabi": "pa",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Bengali": "bn",
    "Gujarati": "gu",
    "Marathi": "mr",
    "Tamil": "ta",
    "Telugu": "te",
    "Urdu": "ur"
}


# Translate Function
def translate_text():
    text = input_text.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter some text.")
        return

    source = source_language.get()
    target = target_language.get()

    if source == target:
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, text)
        return

    try:
        translated = GoogleTranslator(
            source=languages[source],
            target=languages[target]
        ).translate(text)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror(
            "Translation Error",
            f"Unable to translate text.\n\n{e}")

#Clear Function
def clear_text():
    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)


#Swap Function
def swap_languages():
    source = source_language.get()
    target = target_language.get()

    source_language.set(target)
    target_language.set(source)

    input_content = input_text.get("1.0", tk.END).strip()
    output_content = output_text.get("1.0", tk.END).strip()

    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)

    input_text.insert(tk.END, output_content)
    output_text.insert(tk.END, input_content)


# Copy Function
def copy_translation():
    translated = output_text.get("1.0", tk.END).strip()

    if not translated:
        messagebox.showwarning(
            "Warning",
            "There is no translated text to copy."
        )
        return

    root.clipboard_clear()
    root.clipboard_append(translated)
    root.update()

    messagebox.showinfo(
        "Copied",
        "Translation copied to clipboard."
    )


root = tk.Tk()
root.title("Language Translator")
root.geometry("850x600")
root.minsize(700, 500)
root.configure(bg="#f2f2f2")


#Title of code
title_label= tk.Label(
    root,
    text="🌐 Keertan's Translator",
    font=("Arial", 26, "bold"),
    bg="#f2f2f2",
    fg="#e4ac31"
)

title_label.pack(pady=20)


# Language Frame
language_frame = tk.Frame(
    root,
    bg="#f2f2f2"
)

language_frame.pack(pady=10)


# Source language
tk.Label(
    language_frame,
    text="From:",
    font=("Arial", 12, "bold"),
    bg="#e4ac31"
).grid(row=0, column=0, padx=10)


source_language = ttk.Combobox(
    language_frame,
    values=list(languages.keys()),
    state="readonly",
    width=18,
    font=("Arial", 11)
)

source_language.set("English")
source_language.grid(row=0, column=1, padx=10)


# Swap button
swap_button = tk.Button(
    language_frame,
    text="⇄",
    font=("Arial", 16, "bold"),
    command=swap_languages,
    width=4,
    bg="#f2f2f2"
)

swap_button.grid(row=0, column=2, padx=15)


# Target language
tk.Label(
    language_frame,
    text="To:",
    font=("Arial", 12, "bold"),
    bg="#e4ac31"
).grid(row=0, column=3, padx=10)


target_language = ttk.Combobox(
    language_frame,
    values=list(languages.keys()),
    state="readonly",
    width=18,
    font=("Arial", 11)
)

target_language.set("Hindi")
target_language.grid(row=0, column=4, padx=10)


# Text area
text_frame = tk.Frame(
    root,
    bg="#0B0B0B"
)

text_frame.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=20
)


# Input
input_frame = tk.Frame(
    text_frame,
    bg="white",
    bd=2,
    relief="groove"
)

input_frame.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 10)
)


tk.Label(
    input_frame,
    text="Enter Text",
    font=("Arial", 13, "bold"),
    bg="white",
    fg="#333333"
).pack(pady=10)


input_text = tk.Text(
    input_frame,
    font=("Arial", 13),
    wrap="word",
    height=12,
    bd=0,
    padx=10,
    pady=10
)

input_text.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=(0, 10)
)


# Output
output_frame = tk.Frame(
    text_frame,
    bg="white",
    bd=2,
    relief="groove"
)

output_frame.pack(
    side="right",
    fill="both",
    expand=True,
    padx=(10, 0)
)


tk.Label(
    output_frame,
    text="Translated Text",
    font=("Arial", 13, "bold"),
    bg="white",
    fg="#333333"
).pack(pady=10)


output_text = tk.Text(
    output_frame,
    font=("Arial", 13),
    wrap="word",
    height=12,
    bd=0,
    padx=10,
    pady=10
)

output_text.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=(0, 10)
)


#Button 
button_frame = tk.Frame(
    root,
    bg="#f2f2f2"
)

button_frame.pack(pady=15)


# Translate 
translate_button = tk.Button(
    button_frame,
    text="Translate",
    font=("Arial", 12, "bold"),
    bg="#1f6feb",
    fg="white",
    activebackground="#1557b0",
    activeforeground="white",
    width=14,
    command=translate_text
)

translate_button.grid(
    row=0,
    column=0,
    padx=8
)


#Clear Text
clear_button = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 12, "bold"),
    bg="#dc3545",
    fg="white",
    activebackground="#a71d2a",
    activeforeground="white",
    width=14,
    command=clear_text
)

clear_button.grid(
    row=0,
    column=1,
    padx=8
)


#Copy Text
copy_button = tk.Button(
    button_frame,
    text="Copy Translation",
    font=("Arial", 12, "bold"),
    bg="#198754",
    fg="white",
    activebackground="#146c43",
    activeforeground="white",
    width=18,
    command=copy_translation
)

copy_button.grid(
    row=0,
    column=2,
    padx=8
)


# Footer
footer = tk.Label(
    root,
    text="Language Translator || PYTHON , TKINTER",
    font=("Arial", 20),
    bg="#f2f2f2",
    fg="#777777"
)

footer.pack(pady=5)

#Run Code
root.mainloop()