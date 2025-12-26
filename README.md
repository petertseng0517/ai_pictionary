# AI 猜圖小遊戲 (AI Guessing Game)

這是一個基於 Flask 框架與 Google Gemini API 開發的互動式網頁應用程式。使用者可以在網頁上的畫布進行手繪，AI 模型 (Gemini) 會即時分析您的畫作並用繁體中文猜測您畫的是什麼物品。
![系統畫面](/ai_guess.png)

## 功能特色

*   **互動式畫布**：提供網頁介面讓使用者直接繪圖。
*   **AI 辨識**：整合 Google Gemini (預設使用 `gemini-2.0-flash`) 進行圖像分析。
*   **即時回饋**：AI 會簡短、準確地回答它認為您畫的物品名稱。

## 系統需求

*   Python 3.8 或更高版本
*   Google AI Studio 的 API Key

## 安裝與設定指南

### 1. 取得專案代碼

如果您尚未取得代碼，請下載或複製此專案到您的電腦。

### 2. 建立與啟動虛擬環境 (推薦)

建議使用虛擬環境來管理專案依賴，避免與系統環境衝突。

macOS / Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. 安裝依賴套件

在虛擬環境中執行以下指令來安裝所需的 Python 套件：

```bash
pip install -r requirements.txt
```

### 4. 設定環境變數 (.env)

本專案使用環境變數來管理 API Key，以確保安全性。

1.  在專案根目錄下建立一個名為 `.env` 的檔案。
2.  在檔案中加入您的 Google Gemini API Key，格式如下：

```env
GEMINI_API_KEY="您的_Google_AI_Studio_API_Key"
```

> **注意**：請勿將 `.env` 檔案提交到 GitHub 或其他版本控制系統，以免洩露您的金鑰。本專案已設定 `.gitignore` 來忽略此檔案。

## 如何執行

完成上述設定後，執行以下指令啟動應用程式：

```bash
python app.py
```

啟動成功後，終端機將顯示類似以下的訊息：
`Starting server on http://localhost:5001`

請打開瀏覽器，輸入網址 `http://localhost:5001` 即可開始使用。

## 常見問題與疑難排解

### 錯誤：429 Resource Exhausted (Quota Exceeded)
如果您收到此錯誤，表示您的 API Key 目前使用的模型配額已達上限。
**解決方法**：
您可以開啟 `app.py`，將模型名稱修改為較輕量的版本：
```python
# 修改前
MODEL_NAME = 'gemini-2.0-flash'

# 修改後
MODEL_NAME = 'gemini-1.5-flash'
```

### 錯誤：ModuleNotFoundError: No module named 'dotenv'
請確認您已經啟動了虛擬環境，並且執行了 `pip install -r requirements.txt`。

## 技術棧

*   **Backend**: Python, Flask
*   **AI Model**: Google Gemini (`google-generativeai`)
*   **Image Processing**: Pillow (PIL)
*   **Config**: python-dotenv
