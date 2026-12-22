import os
import json
import numpy as np
import tensorflow as tf
from PIL import Image
from flask import Flask, request, jsonify, render_template

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model = tf.keras.models.load_model(os.path.join(BASE, 'model', 'model.keras'))
with open(os.path.join(BASE, 'model', 'class_names.json')) as f:
    class_names = json.load(f)

app = Flask(__name__)


def preprocess(file):
    img = Image.open(file).convert('L')
    img = img.resize((64, 64), Image.Resampling.BILINEAR)
    arr = np.array(img, dtype='float32')
    return arr.reshape(1, 64, 64, 1)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    file = request.files.get('image')
    if file is None or file.filename == '':
        return jsonify(error='Pilih atau gambar aksara terlebih dahulu.'), 400
    try:
        x = preprocess(file)
    except Exception:
        return jsonify(error='File bukan gambar yang valid.'), 400
    probs = model.predict(x, verbose=0)[0]
    i = int(np.argmax(probs))
    return jsonify(label=class_names[i],
                   confidence=round(float(probs[i]) * 100, 1))


if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)