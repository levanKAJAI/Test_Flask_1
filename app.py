from flask import Flask, render_template, jsonify

app = Flask(__name__)


# მთავარი გვერდი (index.html)
@app.route('/')
def home():
    return render_template('index.html')


# 4 ციფრის გამრავლება
@app.route('/multiply/<int:a>/<int:b>/<int:c>/<int:d>')
def multiply(a, b, c, d):
    result = a * b * c * d
    return render_template('multiply.html', a=a, b=b, c=c, d=d, result=result)


# JSON ფორმატში ინფორმაციის ჩვენება
@app.route('/api/<id>/<user>/<age>')
def api(id=1, user="levan", age=26):
    data = {
        "id": id,
        "Name": user,
        "Age": age

    }
    return jsonify(data)


# მისალმება
@app.route('/hello/<name>')
def hello(name):
    return render_template('hello.html', name=name)


# 404 შეცდომების დამუშავება
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html')


if __name__ == '__main__':
    app.run(debug=True)
