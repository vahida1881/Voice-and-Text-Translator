import tkinter as tk
from tkinter import ttk, messagebox
import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import os
import threading

# ----------------- Functions -----------------
recognizer = sr.Recognizer()
translator = Translator()

LANGUAGES = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "French": "fr",
    "German": "de"
}

def voice_to_text(lang_code):
    with sr.Microphone() as source:
        messagebox.showinfo("Info", "🎤 Speak now...")
        audio = recognizer.listen(source)
    try:
        return recognizer.recognize_google(audio, language=lang_code)
    except:
        messagebox.showerror("Error", "❌ Voice not recognized")
        return ""

def text_to_voice(text, lang_code):
    tts = gTTS(text=text, lang=lang_code)
    tts.save("output.mp3")
    os.system("start output.mp3")  # Windows

def translate_action():
    try:
        # Input type
        input_type = input_type_var.get()
        input_lang = LANGUAGES[input_lang_var.get()]
        output_lang = LANGUAGES[output_lang_var.get()]
        output_type = output_type_var.get()

        # Get input text
        if input_type == "Voice":
            input_text = voice_to_text(input_lang)
            if not input_text:
                return
            input_text_box.delete("1.0", tk.END)
            input_text_box.insert(tk.END, input_text)
        else:
            input_text = input_text_box.get("1.0", tk.END).strip()
            if not input_text:
                messagebox.showwarning("Warning", "Please enter text")
                return

        # Translation
        translated = translator.translate(input_text, src=input_lang, dest=output_lang)
        output_text_box.delete("1.0", tk.END)
        if output_type in ["Text", "Both"]:
            output_text_box.insert(tk.END, translated.text)
        if output_type in ["Voice", "Both"]:
            # Run voice in separate thread to avoid GUI freeze
            threading.Thread(target=text_to_voice, args=(translated.text, output_lang), daemon=True).start()

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ----------------- GUI -----------------
root = tk.Tk()
root.title("🌐 Voice & Text Translator")
root.geometry("600x500")

# Input Type
input_type_var = tk.StringVar(value="Text")
tk.Label(root, text="Input Type:").pack()
tk.Radiobutton(root, text="Text", variable=input_type_var, value="Text").pack()
tk.Radiobutton(root, text="Voice", variable=input_type_var, value="Voice").pack()

# Input Language
tk.Label(root, text="Input Language:").pack()
input_lang_var = tk.StringVar(value="English")
input_lang_menu = ttk.Combobox(root, textvariable=input_lang_var, values=list(LANGUAGES.keys()), state="readonly")
input_lang_menu.pack()

# Output Language
tk.Label(root, text="Output Language:").pack()
output_lang_var = tk.StringVar(value="Telugu")
output_lang_menu = ttk.Combobox(root, textvariable=output_lang_var, values=list(LANGUAGES.keys()), state="readonly")
output_lang_menu.pack()

# Input Text Box
tk.Label(root, text="Input Text:").pack()
input_text_box = tk.Text(root, height=5)
input_text_box.pack()

# Output Type
tk.Label(root, text="Output Type:").pack()
output_type_var = tk.StringVar(value="Text")
output_type_menu = ttk.Combobox(root, textvariable=output_type_var, values=["Text", "Voice", "Both"], state="readonly")
output_type_menu.pack()

# Output Text Box
tk.Label(root, text="Output Text:").pack()
output_text_box = tk.Text(root, height=5)
output_text_box.pack()

# Translate Button
translate_btn = tk.Button(root, text="Translate", command=translate_action, bg="lightblue", font=("Arial", 12, "bold"))
translate_btn.pack(pady=10)

root.mainloop()
