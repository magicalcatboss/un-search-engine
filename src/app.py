from flask import Flask, render_template, request, jsonify, send_file
import random
import time
import io
import os
from core import UnSearchEngine

app = Flask(__name__)

# Initialize the engine
print("Initializing Un-Search Engine...")
engine = UnSearchEngine(data_path="data/irrelevant_facts.txt")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search')
def search():
    query = request.args.get('q', '')
    if not query:
        return jsonify({"error": "No query provided. You must want to know something to not know it."})
    
    # Artificial Backend Latency (reduced, JS handles visual delay)
    time.sleep(random.uniform(0.5, 1.0))
    
    result = engine.search(query)
    return jsonify({"result": result})

@app.route('/lucky')
def lucky():
    # "I'm Feeling Unlucky" -> Downloads a binary file of random noise
    size = 1024 * 1024 * 10 # 10 MB
    dummy_data = io.BytesIO(os.urandom(size))
    dummy_data.seek(0)
    return send_file(
        dummy_data,
        mimetype='application/octet-stream',
        as_attachment=True,
        download_name='unknown_file.bin'
    )

if __name__ == '__main__':
    app.run(debug=True, port=5001)
import os
