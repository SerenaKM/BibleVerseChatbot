from flask import Flask, jsonify, render_template, request
from project import BibleChatbot
from waitress import serve

app = Flask(__name__)
bot = BibleChatbot()

@app.route('/')
@app.route('/index')
def index():
    return render_template("index.html")

@app.route('/api/chat')
def get_bible_verse():
    bible_verse = request.args.get("q", "").strip() # get bible verse from form data
    response = bot.get_response(bible_verse)
    return jsonify(response)

if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=8000)