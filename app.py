import os
import base64
import io
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
from PIL import Image
from dotenv import load_dotenv # Add this line

load_dotenv() # Add this line

app = Flask(__name__)

# 設定 API Key
# 從環境變數中讀取 API Key
API_KEY = os.environ.get("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("API Key not found. Please set the GEMINI_API_KEY environment variable.")

genai.configure(api_key=API_KEY)

# 設定模型
# 使用者指定的模型版本
MODEL_NAME = 'gemini-2.5-flash'  #這是現在最新的版本2025.12

# 如果 2.0 還未正式上線導致報錯，可以改回 'gemini-flash-latest'
try:
    model = genai.GenerativeModel(MODEL_NAME)
except Exception as e:
    print(f"Warning: Could not find {MODEL_NAME}, falling back to gemini-flash-latest. Error: {e}")
    model = genai.GenerativeModel('gemini-flash-latest')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/guess', methods=['POST'])
def guess():
    try:
        data = request.json
        image_data = data.get('image')

        if not image_data:
            return jsonify({'error': 'No image provided'}), 400

        # 處理 Base64圖片字串 (移除 "data:image/png;base64," 前綴)
        if 'base64,' in image_data:
            image_data = image_data.split('base64,')[1]

        # 將 Base64 解碼為圖片物件
        image_bytes = base64.b64decode(image_data)
        img = Image.open(io.BytesIO(image_bytes))

        # 呼叫 Gemini 進行猜測
        prompt = "這是一張使用者的手繪圖。請用繁體中文，簡短猜測這畫的是什麼？請直接回答物品名稱，不要有多餘的廢話 (例如：這看起來像是一個...)，只要回答物品名稱即可。"
        
        response = model.generate_content([prompt, img])
        
        return jsonify({'guess': response.text.strip()})

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # 啟動 Web Server
    print(f"Starting server on http://localhost:5001")
    app.run(debug=True, port=5001)
