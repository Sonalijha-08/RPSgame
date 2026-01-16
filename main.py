import tkinter as tk
import random
import winsound
import os
from PIL import Image, ImageTk

# ---------------- WINDOW ----------------
window = tk.Tk()
window.title("Rock Paper Scissors")
window.geometry("450x550")

# --- Background image setup ---
BASE_DIR = os.path.dirname(__file__)
IMG_DIR = os.path.join(BASE_DIR, "images")
BG_IMG_PATH = os.path.join(IMG_DIR, "background.png")  # your custom background

if os.path.exists(BG_IMG_PATH):
    bg_img = Image.open(BG_IMG_PATH)
    bg_img = bg_img.resize((450, 550))
    bg_photo = ImageTk.PhotoImage(bg_img)
    bg_label = tk.Label(window, image=bg_photo)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
else:
    window.config(bg="#f8c8dc")  # fallback solid pink

# ---------------- PATHS ----------------
SND_DIR = os.path.join(BASE_DIR, "sounds")

# ---------------- GAME DATA ----------------
choices = ["Rock", "Paper", "Scissors"]
user_score = 0
computer_score = 0

# ---------------- LOAD IMAGES ----------------
def load_image(filename, size=(100, 100)):
    path = os.path.join(IMG_DIR, filename)
    img = Image.open(path)
    img = img.resize(size)
    return ImageTk.PhotoImage(img)

rock_img = load_image("rock.png")
paper_img = load_image("paper.png")
scissors_img = load_image("scissors.png")

image_map = {"Rock": rock_img, "Paper": paper_img, "Scissors": scissors_img}

# ---------------- SOUND FUNCTION ----------------
def play_sound(name):
    path = os.path.join(SND_DIR, name)
    if os.path.exists(path):
        winsound.PlaySound(path, winsound.SND_ASYNC)

# ---------------- RESET ----------------
def reset_game():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    score_label.config(text="Score → You: 0 | Computer: 0")
    result_label.config(text="Make your move!")
    user_image_label.config(image="")
    computer_image_label.config(image="")

# ---------------- HAND SHAKE ----------------
def shake_animation(user_choice, computer_choice):
    positions = [0, 5, -5, 5, -5, 0]
    for i, offset in enumerate(positions):
        window.after(i*100, lambda x=offset: user_image_label.grid_configure(padx=20+x))
        window.after(i*100, lambda x=offset: computer_image_label.grid_configure(padx=20-x))
    window.after(len(positions)*100, lambda: user_image_label.config(image=image_map[user_choice]))
    window.after(len(positions)*100, lambda: computer_image_label.config(image=image_map[computer_choice]))

# ---------------- WINNER GLOW ----------------
def glow_winner(label):
    def toggle(count=0):
        if count >= 6:
            label.config(font=("Arial", 100))  # restore size
            return
        new_size = 110 if count % 2 == 0 else 100
        label.config(font=("Arial", new_size))
        window.after(100, lambda: toggle(count+1))
    toggle()

# ---------------- GAME LOGIC ----------------
def choose(user_choice):
    global user_score, computer_score

    play_sound("click.wav")
    computer_choice = random.choice(choices)
    shake_animation(user_choice, computer_choice)

    if user_choice == computer_choice:
        result = "It's a Tie 🤝"
        play_sound("tie.wav")
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You Win 🎉"
        user_score += 1
        play_sound("win.wav")
        # glow user hand
        window.after(700, lambda: user_image_label.config(borderwidth=5, relief="solid", highlightbackground="yellow"))
        window.after(1400, lambda: user_image_label.config(borderwidth=0, relief="flat"))
    else:
        result = "Computer Wins 😢"
        computer_score += 1
        play_sound("lose.wav")
        # glow computer hand
        window.after(700, lambda: computer_image_label.config(borderwidth=5, relief="solid", highlightbackground="yellow"))
        window.after(1400, lambda: computer_image_label.config(borderwidth=0, relief="flat"))

    window.after(700, lambda: result_label.config(text=result))
    window.after(700, lambda: score_label.config(text=f"Score → You: {user_score} | Computer: {computer_score}"))

# ---------------- UI ----------------
title_label = tk.Label(window, text="Rock Paper Scissors",
                       font=("Arial", 20, "bold"), bg="#f8c8dc")
title_label.pack(pady=10)

score_label = tk.Label(window, text="Score → You: 0 | Computer: 0",
                       font=("Arial", 12, "bold"), bg="#f8c8dc")
score_label.pack(pady=5)

image_frame = tk.Frame(window, bg="#f8c8dc")
image_frame.pack(pady=20)

user_image_label = tk.Label(image_frame, bg="#f8c8dc")
user_image_label.grid(row=0, column=0, padx=20)

computer_image_label = tk.Label(image_frame, bg="#f8c8dc")
computer_image_label.grid(row=0, column=1, padx=20)

result_label = tk.Label(window, text="Make your move!",
                        font=("Arial", 14, "bold"), bg="#f8c8dc")
result_label.pack(pady=10)

button_frame = tk.Frame(window, bg="#f8c8dc")
button_frame.pack(pady=15)

tk.Button(button_frame, image=rock_img, command=lambda: choose("Rock")).grid(row=0, column=0, padx=5)
tk.Button(button_frame, image=paper_img, command=lambda: choose("Paper")).grid(row=0, column=1, padx=5)
tk.Button(button_frame, image=scissors_img, command=lambda: choose("Scissors")).grid(row=0, column=2, padx=5)

reset_btn = tk.Button(window, text="🔄 Reset Game", font=("Arial", 12), command=reset_game)
reset_btn.pack(pady=15)

window.mainloop()
