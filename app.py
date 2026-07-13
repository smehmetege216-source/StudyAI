from flask import Flask, render_template, request
from groq import Groq

client = Groq(api_key="API ")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    cevap = ""

    if request.method == "POST":
        soru = request.form["soru"]

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": soru}
            ]
        )

        cevap = response.choices[0].message.content

    return render_template("index.html", cevap=cevap)
if __name__ == "__main__":
    app.run(debug=True)