from urllib import request

from flask import Flask, render_template, url_for
from cv_data import CV          # ข้อมูล CV อยู่ในไฟล์ cv_data.py

app = Flask(__name__)           # หา templates/ และ static/ ข้างไฟล์นี้อัตโนมัติ


@app.route("/")  # บอกว่าเรียกใช้ web ไหน
def helloworld():
    return "Hello, World! IwarinInwza007"


@app.route("/aiprototype")
def hellokku():
    return """<h1>AI Prototype</h1> <h2>Department of Statistics, Khon Kaen University</h2>"""

@app.route('/receive_get', methods=['GET'])
def web_service_API_GET():
    msg = request.args.get('msg')
    name = request.args.get('name')
    print(f'the input message from GET is {msg} from {name}.')
    return f'{msg} from {name} received !'

@app.route("/IwarinCV")         # หน้า CV สไตล์ LinkedIn
def iwarin_cv():
    return render_template("cv.html", cv=CV)


if __name__ == "__main__":      # run code
    app.run(host="0.0.0.0", debug=True, port=5002)  # host="localhost" = เครื่องตัวเองเท่านั้น
