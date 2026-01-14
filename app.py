from flask import Flask, render_template, request, redirect, url_for
import random
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORDS_PATH = os.path.join(BASE_DIR, "words.txt")

with open(WORDS_PATH, "r", encoding="utf-8") as f:
    WORDS = [w.strip().lower() for w in f if w.strip()]

used_words = set()
history = []
message = ""
game_over = False
current_letter = None


def init_game():
    global used_words, history, message, game_over, current_letter
    used_words = set()
    history = []
    message = ""
    game_over = False
    current_letter = random.choice("abcdefghijklmnopqrstuvwxyz")


@app.route("/", methods=["GET", "POST"])
def index():
    global current_letter, message, game_over, history

    if current_letter is None:
        init_game()

    if request.method == "POST" and not game_over:
        player_word = request.form.get("word", "").lower().strip()

        if not player_word:
            message = "Masukin kata dulu 😑"
        elif player_word[0] != current_letter:
            message = f"Harus mulai dari huruf '{current_letter.upper()}'"
        elif player_word in used_words:
            message = "Kata sudah dipakai!"
        else:
            used_words.add(player_word)
            last_letter = player_word[-1]

            bot_word = None
            for w in WORDS:
                if w.startswith(last_letter) and w not in used_words:
                    bot_word = w
                    break

            if bot_word is None:
                history.append((player_word, "🤖 Aku kalah 😭"))
                message = "KAMU MENANG 🎉"
                game_over = True
            else:
                used_words.add(bot_word)
                history.append((player_word, bot_word))
                current_letter = bot_word[-1]
                message = ""

    return render_template(
        "index.html",
        current_letter=current_letter,
        history=history,
        message=message,
        game_over=game_over
    )


@app.route("/reset")
def reset():
    init_game()
    return redirect(url_for("index"))


if __name__ == "__main__":
    init_game()
    app.run(host="0.0.0.0", port=5000, debug=True)
