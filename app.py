import flask
from flask import request, jsonify

app = flask.Flask(__name__)
@app.route("/")
def root():
    return "Hello World!"

@app.route("/user/<user_id>")
def get_user(user_id):
    user = {"id": user_id, "name": "test", "telefono": "123456789"}
    query = request.args.get('query')
    if query:
        user['query'] = query
    return jsonify(user), 200

if __name__ == '__main__':
    app.run(debug=True)
    