from flask import Flask, jsonify, request
from flask_cors import CORS


app = Flask(__name__)


@app.route('/users', methods=['GET'])
def get_all_users():

    return jsonify({'payload': 'success'})


@app.route('/user', methods=['POST'])
def create_new_user():

    if request.is_json:
        data = request.get_json()
        print(f"Datos recibidos en POST: {data}")

    return jsonify({'payload': 'success'})


@app.route('/user', methods=['PUT'])
def update_existing_user():

    if request.is_json:
        data = request.get_json()
        print(f"Datos recibidos en PUT: {data}")

    return jsonify({'payload': 'success', 'error': False})


@app.route('/user', methods=['DELETE'])
def delete_existing_user():
    print("Solicitud DELETE recibida para /user")

    return jsonify({'payload': 'success'})


@app.route('/api/v1/users', methods=['GET'])
def get_api_v1_users():
    
    return jsonify({'payload': []})


@app.route('/api/v1/user', methods=['POST'])
def create_api_v1_user():
  
    email = request.args.get('email', '')
    name = request.args.get('name', '')
    
    return jsonify({
        'payload': {
            'email': email,
            'name': name
        }
    })

@app.route('/api/v1/user/add', methods=['POST'])
def create_api_v1_user_add():
  
    email = request.form.get('email', '')
    name = request.form.get('name', '')
    user_id = request.form.get('id', '')
    
    return jsonify({
        'payload': {
            'email': email,
            'name': name,
            'id': user_id
        }
    })

@app.route('/api/v1/user/create', methods=['POST'])
def create_api_v1_user_create():
   
    data = request.get_json(silent=True) or {}    
    
    email = data.get('email', '')
    name = data.get('name', '')
    user_id = data.get('id', '')
    
    
    return jsonify({
        'payload': {
            'email': email,
            'name': name,
            'id': user_id
        }
    })
if __name__ == '__main__':
    app.run(debug=True, port=5000)