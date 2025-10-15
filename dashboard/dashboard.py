#!/usr/bin/env python3
"""
Aura Dashboard - Real-time monitoring interface
"""

import os
import json
import time
from datetime import datetime, timedelta
from flask import Flask, render_template, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/metrics')
def get_metrics():
    # Simulate real-time metrics
    return jsonify({
        'timestamp': datetime.now().isoformat(),
        'total_profit': 1247.85,
        'success_rate': 89.2,
        'total_trades': 156,
        'hourly_profit': 87.45,
        'status': 'active'
    })

if __name__ == '__main__':
    port = int(os.getenv('DASHBOARD_PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
