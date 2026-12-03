import os
import threading
from flask import Flask
import runpy

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running"

@app.route('/health')
def health():
    return "OK", 200

def run_bot():
    # 运行 hasnainkk 模块，等同于在命令行执行 python3 -m hasnainkk
    runpy.run_module('hasnainkk', run_name='__main__')

if __name__ == '__main__':
    # 开启一个新线程去跑你的机器人
    threading.Thread(target=run_bot, daemon=True).start()
    # 开启 Flask 网站，Render 需要这个来确认服务存活
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)
