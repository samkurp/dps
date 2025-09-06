from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from datetime import datetime
import json

app = Flask(__name__)
CORS(app)

# Эмуляция данных (в реальном проекте подключите базу данных)
def get_dps_data():
    # Здесь можно подключиться к вашему боту или базе данных
    # Для демо возвращаем тестовые данные
    return {
        "locations": [
            {
                "id": "1",
                "lat": 55.7558,
                "lon": 37.6173,
                "comment": "Экипаж на патрулировании",
                "username": "Иван Иванов",
                "time": datetime.now().strftime("%H:%M")
            },
            {
                "id": "2", 
                "lat": 55.7517,
                "lon": 37.6178,
                "comment": "Пост ДПС",
                "username": "Петр Петров",
                "time": datetime.now().strftime("%H:%M")
            }
        ],
        "center": {"lat": 55.7537, "lon": 37.6176},
        "zoom": 13
    }

@app.route('/')
def serve_index():
    return send_from_directory('public', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('public', path)

@app.route('/api/dps-data')
def dps_data():
    return jsonify(get_dps_data())

@app.route('/api/health')
def health():
    return jsonify({"status": "ok", "timestamp": datetime.now().isoformat()})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)