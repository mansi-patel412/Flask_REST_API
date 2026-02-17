from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage
users = []

# GET - View all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)

# POST - Add new user
@app.route('/users', methods=['POST'])
def add_user():
    data = request.json
    users.append(data)
    return jsonify({"message": "User added"}), 201

# PUT - Update user
@app.route('/users/<int:index>', methods=['PUT'])
def update_user(index):
    if index < len(users):
        users[index] = request.json
        return jsonify({"message": "User updated"})
    return jsonify({"error": "User not found"}), 404

# DELETE - Remove user
@app.route('/users/<int:index>', methods=['DELETE'])
def delete_user(index):
    if index < len(users):
        users.pop(index)
        return jsonify({"message": "User deleted"})
    return jsonify({"error": "User not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)
