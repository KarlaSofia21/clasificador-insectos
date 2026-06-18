from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

modelo = joblib.load('modelo_insectos.pkl')

@app.route('/')
def home():
    return "Clasificador de Insectos funcionando"

@app.route('/predict', methods=['POST'])
def predict():

    datos = request.json

    abdomen = float(datos['abdomen'])
    antena = float(datos['antena'])

    prediccion = modelo.predict([[abdomen, antena]])

    return jsonify({
        "insecto": prediccion[0]
    })

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8080, debug=True)