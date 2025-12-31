from flask import Flask, render_template, request
import time
from text import get_text

app = Flask(__name__)

@app.route("/")
def choose():
    return render_template("choose.html")

@app.route("/level/<int:level>", methods=["GET", "POST"])
def level(level):
    result = None
    if request.method == "POST":
        user_text = request.form["typed"]
        text_to_type = request.form["original_text"]  # use original text
        start = float(request.form["start"])
        end = time.time()
        
        time_taken = end - start
        words = len(user_text.split())
        wpm = round((words / time_taken) * 60)
        
        correct_chars = sum(1 for a, b in zip(text_to_type, user_text) if a == b)
        accuracy =round((correct_chars / len(text_to_type)) * 100)
        result = {
            "time": round(time_taken, 2),
            "wpm": wpm,
            "accuracy": accuracy
        }

        # Generate a new text for the next attempt
        text_to_type = get_text(level)
    else:
        text_to_type = get_text(level)

    return render_template(f"level{level}.html", text=text_to_type, result=result, level=level)

if __name__ == "__main__":
    app.run()
