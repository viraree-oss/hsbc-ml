
# A very simple Flask Hello World app for you to get started with...

from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Do you want to use my AI?????'

@app.route('/vip')
def vip():
    return "what's up!!!"
