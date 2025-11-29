# app.py - Flask interface for Calm Connect demo
from flask import Flask, request, jsonify, render_template_string
from src.chatbot import get_response

app = Flask(__name__)
HOME = """<h2>Calm Connect — Demo</h2>
<form action='/chat' method='post'>
Message: <input name='message' value='I am feeling stressed'><br>
<input type='submit' value='Send'>
</form>
"""

@app.route('/')
def home():
    return HOME

@app.route('/chat', methods=['POST'])
def chat():
    msg = request.form.get('message','')
    out = get_response(msg)
    return jsonify(out)

if __name__ == '__main__':
    app.run(port=5001, debug=True)
