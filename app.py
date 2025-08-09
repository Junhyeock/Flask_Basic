from flask import Flask, request, Response

app = Flask(__name__)


@app.route('/')
def home():
    return "Hello, this is malin Page!"

@app.route('/about')
def about():
    return "This is the about page."

@app.route('/number/<int:number>')
def number(number):
    return f"Number: {number}"

@app.route('/main')
def main():
    return "오류 없는 곳에서 살고싶다, 진심 어렵네..."

@app.route('/user/<username>')
def user_profile(username):
    return f'Username : {username}'


# 동적으로 URL 파라미터 값을 받아서 처리해준다.
#http://127.0.0.1:8000/user/ + 동적 이름 추가


#post 요청 날리는법
#(1) postman
#(2) requests
import requests #pip install requests
@app.route('/test')
def test():
    url = 'https://127.0.0.1:8000/submit'
    data = 'test data'
    requests.post(url=url, data=data)

@app.route('/submit', methods=['GET', 'POST','PUT','DELETE'])
def submit():
    print(request.method)

    if request.method == 'GET':
        print("Get method")
    
    if request.method == 'POST':
        print("***Post method***", request.data)

    return Response("Successfully submitted", status=200)

#Alt + Shift + 화살표 위/ 아래 코드 복사


if __name__ == "__main__":
    app.run(debug=True, port=8000, host='127.0.0.1')