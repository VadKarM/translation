from flask import Flask, request, jsonify, render_template
from translate import Translate
from is_all_russian import Is_all_russian
import db

app = Flask(__name__)

translator = Translate()
validator = Is_all_russian()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api', methods=['POST'])
def api_translate():
    data = request.get_json()

    if not data or 'data' not in data:
        return jsonify({"status": "error", "message": "Нет поля 'data'"}), 400

    text_to_translate = data['data']

    if not validator.is_all_russian(text_to_translate):
        return jsonify({"status": "error", "message": "Текст должен быть на русском"}), 400

    result = translator.translate(text_to_translate)

    db.save_translation(result)

    return jsonify({"status": "success", "data": result})

@app.route('/history', methods=['GET'])
def get_history():
    n = request.args.get('n', default=5, type=int)
    last_n = db.get_history(n)
    return jsonify({"data": last_n})

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)