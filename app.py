from flask import Flask, jsonify
import json
from datetime import datetime, timedelta

app = Flask(__name__)

@app.route('/metrics')
def metrics():
    return jsonify({
        'latency': {'p50': 1.2, 'p95': 2.5, 'p99': 4.1},
        'cost': {'daily': 12.50, 'per_request': 0.002},
        'quality': {'accuracy': 0.94, 'hallucination_rate': 0.03},
        'drift': {'embedding_drift': 0.02, 'token_distribution_change': 0.05}
    })

@app.route('/logs')
def logs():
    return jsonify([
        {'timestamp': datetime.now().isoformat(), 'level': 'INFO', 'message': 'Request processed'}
    ])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
