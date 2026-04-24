from flask import render_template, request
from models import questao
from models.questao import Questao
from random import *
from database import listaQuestoes


def formQuestao():
    return render_template('cadastrarQuestao.html')

def cadastrarNovaQuestao():
    data = request.values
    questao = Questao(data=data)
    questao.validate()

    if len(questao.errors) == 0:
        questao.salvarQuestao()
        return render_template('sucesso.html', context=questao.data, mensagem='Questão cadastrada')
    else:
        return render_template('erros.html', context=questao.errors)

def exibirQuestoes():
    return render_template('exibirQuestoes.html', context=listaQuestoes)

def alterarLista():
    indice = int(request.form.get('id_questao'))
    acao = request.form.get('acao')
    
    if acao == 'deletar':
        listaQuestoes.pop(indice)
        return render_template('sucesso.html', mensagem='Questão deletada')
        
    elif acao == 'editar':
        questao_para_editar = listaQuestoes[indice]
        return render_template('formEditarQuestao.html', context=questao_para_editar, id_questao=indice)

def editarQuestao():
    listaQuestoes[int(request.form.get('id_questao'))] = request.form.to_dict()
    return render_template('sucesso.html', mensagem='Questão editada')



def jogar():
    questao_sorteada = choice(listaQuestoes)

    contexto = {
        "perguntaAtual": questao_sorteada,
        "acertos": 0, # Por enquanto, começará em 0
        "erros": 0    # Por enquanto, começará em 0
    }
    # 4. Envia os dados para a tela
    return render_template('jogo.html', context=contexto)


def continuarJogo():
    pass