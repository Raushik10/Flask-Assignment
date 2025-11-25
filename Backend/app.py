from flask import Flask, request, jsonify, render_template


app = Flask(__name__)

@app.route('/api', methods=['GET'])
def get_data():

    with open('Data.txt') as f:

        names = f.read()

        names = names.split()

        return names

def api():

    data = get_data()

    data = {
        'data': data
    }

    return jsonify(data)

if __name__ == '__main__':

    app.run(port=8000,host='0.0.0.0', debug=True)