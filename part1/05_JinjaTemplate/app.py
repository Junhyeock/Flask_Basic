from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
  data = {
    'title' : 'Flask Jinja Template', 
    'user' : 'inseop',
    'is_admin' : True,
    'items_list' : ['item1', 'item2', 'item3']
  }

  title = 'Flask Jinja Template'  #렌더링할 html 파일명 입력


  return render_template('index.html', data=data, title=title)

if __name__ == '__main__':
  app.run(debug=True, port=4000, host='127.0.0.1')