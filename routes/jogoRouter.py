from flask import Flask
from controllers import jogoContoller

def adicionarRotas(app:Flask):
    app.add_url_rule(rule='/formQuestao', endpoint='form_questao', view_func=jogoContoller.formQuestao , methods = ['GET'])
    app.add_url_rule(rule='/cadastrarQuestao', endpoint='cadastrar_questao', view_func=jogoContoller.cadastrarNovaQuestao , methods = ['POST'])
    app.add_url_rule(rule='/exibirQuestoes', endpoint='exibir_questoes', view_func=jogoContoller.exibirQuestoes , methods = ['GET'])
    app.add_url_rule(rule='/alterarLista', endpoint='alterar_lista', view_func=jogoContoller.alterarLista , methods = ['POST'])
    app.add_url_rule(rule='/jogo', endpoint='jogo', view_func=jogoContoller.jogar , methods = ['GET'])
    app.add_url_rule(rule='/continuarJogo', endpoint='continuar_jogo', view_func=jogoContoller.continuarJogo , methods = ['GET', 'POST'])
 