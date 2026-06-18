from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

modelo = joblib.load('modelo_insectos.pkl')


@app.route('/', methods=['GET', 'POST'])
def home():

    resultado = None

    if request.method == 'POST':

        abdomen = float(request.form['abdomen'])
        antena = float(request.form['antena'])

        prediccion = modelo.predict([[abdomen, antena]])

        resultado = prediccion[0]

    return render_template(
        'formulario.html',
        resultado=resultado
    )


if __name__ == '__main__':
  app.run(host='127.0.0.1', port=8080, debug=True)