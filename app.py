from flask import Flask, render_template, request, jsonify
import qrcode
import base64
from io import BytesIO

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_qr():
    data = request.json['text']

    # Generate QR
    qr = qrcode.make(data)

    # Save to memory instead of file
    buffer = BytesIO()
    qr.save(buffer, format="PNG")
    buffer.seek(0)

    # Convert to base64
    img_str = base64.b64encode(buffer.getvalue()).decode()

    return jsonify({'qr_code': img_str})

if __name__ == '__main__':
    app.run(debug=True)