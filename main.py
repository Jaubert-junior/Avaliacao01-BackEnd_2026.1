from flask import Flask
from routes import homeRouter, jogoRouter

app = Flask(__name__)

homeRouter.adicionarRotas(app=app)
jogoRouter.adicionarRotas(app=app)

app.run(debug=True)