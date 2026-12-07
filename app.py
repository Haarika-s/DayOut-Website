from pathlib import Path
from flask import Flask, request, jsonify, send_from_directory

ROOT = Path(__file__).resolve().parent
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 2 * 1024 * 1024

@app.get('/')
def home():
    return send_from_directory(ROOT, 'index.html')

@app.post('/api/recommend')
def recommend():
    data = request.get_json()
    try:
        venues = data['pool']
        budget = float(data['budget'])
        sequence = int(data['sequence'])
        affordable = [v for v in venues if float(v['price']) <= budget]
        chosen, total = [], 0
        if affordable:
            for i in range(len(affordable)):
                venue = affordable[(sequence + i) % len(affordable)]
                price = float(venue['price'])
                if total + price <= budget:
                    chosen.append(venue['id'])
                    total += price
                if len(chosen) >= min(3, len(affordable)):
                    break
        return jsonify(stops=chosen)
    except (KeyError, TypeError, ValueError, OverflowError):
        return jsonify(error='Invalid recommendation inputs'), 400

@app.post('/api/common-slots')
def common_slots():
    data = request.get_json()
    try:
        attendees = data['attendees']
        availability = data['availability']
        slots = [slot for slot in data['slots'] if attendees and all(slot['id'] in availability.get(str(p['id']), []) for p in attendees)]
        return jsonify(slots=slots)
    except (KeyError, TypeError, ValueError):
        return jsonify(error='Invalid scheduling inputs'), 400

if __name__ == '__main__':
    app.run(port=5000)
