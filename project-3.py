import tkinter as tk
from tkinter import messagebox
import speech_recognition as sr
from PIL import Image, ImageTk, ImageSequence


sign_dict = {
    "hello": "hello.gif",
    "ok": "ok.gif",
    "angry": "angry.gif",
    "thankyou": "thankyou.gif",
    "please": "please.gif",
    "no": "no.gif",
    "bye": "bye.gif",
    "help": "help.gif",
    "wow": "wow.gif",
    "clap": "clap.gif"
}

root = tk.Tk()
root.title("Voice to Sign Language (GIF)")
root.geometry("500x500")

label_text = tk.Label(root, text="Say a Word", font=("Arial", 20))
label_text.pack(pady=20)

sign_label = tk.Label(root)
sign_label.pack(pady=20)

frames = []  # store frames for animation
frame_index = 0
animation_running = False

def animate():
    global frame_index, animation_running
    if frames:
        frame = frames[frame_index]
        sign_label.config(image=frame)
        frame_index = (frame_index + 1) % len(frames)
        if animation_running:
            root.after(100, animate)

def show_sign(word):
    global frames, frame_index, animation_running
    if word in sign_dict:
        try:
            # Load GIF frames
            img = Image.open(sign_dict[word])
            frames = [ImageTk.PhotoImage(frame.copy().resize((250, 250)))
                      for frame in ImageSequence.Iterator(img)]
            
            frame_index = 0
            animation_running = True
            label_text.config(text=f"Word: {word.capitalize()}")
            animate()
        except:
            label_text.config(text=f"{word} (GIF Missing)")
    else:
        messagebox.showinfo("Not Found", f"No sign for '{word}'")

def recognize_voice():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        label_text.config(text="Listening...")
        root.update()
        audio = r.listen(source)
    try:
        word = r.recognize_google(audio).lower()
        show_sign(word)
    except:
        label_text.config(text="Could not understand")

btn = tk.Button(root, text="Speak", command=recognize_voice, font=("Arial", 15))
btn.pack(pady=20)

root.mainloop()
