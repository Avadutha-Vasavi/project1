from flask import Flask, jsonify

app = Flask(__name__)

users = [
    {"id": 1, "name": "Vasavi", "email": "vasavi@example.com"},
    {"id": 2, "name": "Arjun", "email": "arjun@example.com"}
]

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)

if __name__ == '__main__':
    print("Starting Flask app...")
    print(app.url_map)  # This shows all registered routes
    app.run(debug=True)
