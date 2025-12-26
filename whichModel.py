import google.generativeai as genai

# 請填入您的 API Key
genai.configure(api_key="這裡填入你的api key")

print("正在查詢可用模型...")
try:
    for m in genai.list_models():
        # 只列出支援 'generateContent' (文字生成) 的模型
        if 'generateContent' in m.supported_generation_methods:
            print(f"- {m.name}")
except Exception as e:
    print(f"查詢失敗: {e}")