from flask import Flask, render_template
from routes import stt_bp, tts_bp, voice_list_bp
from utils.kk_speech_model import init_kazakh_model
from utils.text_translator import init_translator

app = Flask(__name__)

app.register_blueprint(stt_bp)
app.register_blueprint(tts_bp)
app.register_blueprint(voice_list_bp)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)