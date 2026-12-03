import os
import threading
from flask import Flask
# 注意：这里的导入路径可能需要根据实际代码结构调整
from hasnainkk import main  # 原代码可能把启动逻辑放在 hasnainkk 文件夹里

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running"

@app.route('/health')
def health():
    return "OK", 200

def run_bot():
    main()

if __name__ == '__main__':
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
