from flask import Flask
from controllers import homeController

def adicionarRotas(app:Flask):
    app.add_url_rule(rule='/', endpoint='home', view_func=homeController.home , methods = ['GET'])
