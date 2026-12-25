from flask import Flask,  flash, redirect, request, render_template, make_response, url_for
import json
import sys 
#import pandas as pd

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


@app.route('/receive_post',methods=['POST']) 
def web_service_API_POST():

    payload = request.data.decode("utf-8")
    inmessage = json.loads(payload) # ทำ json

    print(inmessage)
    
    
    json_data = json.dumps({'y': 'received!'}) # ส่งกลับไปว่าได้รับเเล้ววว
    return json_data

    
@app.route("/IwarinCV")         # หน้า CV สไตล์ LinkedIn
def iwarin_cv():
    return render_template("cv.html", cv=CV)


if __name__ == "__main__":      # run code
    app.run(host="0.0.0.0", debug=True, port=5002)  # host="localhost" = เครื่องตัวเองเท่านั้น
