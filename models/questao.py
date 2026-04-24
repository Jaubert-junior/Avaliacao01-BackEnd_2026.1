from flask import request
from database import listaQuestoes

class Questao:
    def __init__(self, data):
        self.data = data
        self.errors = []

    def validate(self):
        pergunta = self.data.get('pergunta')
        alternativaA = self.data.get('alternativaA')
        alternativaB = self.data.get('alternativaB')
        alternativaC = self.data.get('alternativaC')
        resposta_certa = self.data.get('resposta_certa')

        # validação da pergunta 
        if not pergunta:
            self.errors.append('O campo pergunta é obrigatório.')
        else:
            if len(pergunta) == 0:
                self.errors.append('O campo pergunta não pode ser vazio.')
            if len(pergunta) > 200:
                self.errors.append('O campo pergunta deve conter no máximo 200 caracteres.')
        
        #validacao das alternativas
        #alternativa 1
        if not alternativaA:
            self.errors.append('O campo "alternativa A" é obrigatório.')
        elif len(alternativaA) == 0:
            self.errors.append('O campo "alternativa A" não pode ser vazio.')
        elif len(alternativaA) > 100:
            self.errors.append('O campo "alternativa A" deve conter no máximo 100 caracteres.')
        
        #alternativa 2
        if not alternativaB:
            self.errors.append('O campo "alternativa B" é obrigatório.')
        elif len(alternativaB) == 0:
            self.errors.append('O campo "alternativa B" não pode ser vazio.')
        elif len(alternativaB) > 100:
            self.errors.append('O campo "alternativa B" deve conter no máximo 100 caracteres.')

        #alternativa 3
        if not alternativaC:
            self.errors.append('O campo "alternativa C" é obrigatório.')
        elif len(alternativaC) == 0:
            self.errors.append('O campo "alternativa C" não pode ser vazio.')
        elif len(alternativaC) > 100:
            self.errors.append('O campo "alternativa C" deve conter no máximo 100 caracteres.')

        #validacao da resposta certa
        if not resposta_certa:
            self.errors.append('O campo "Alternativa Correta"  é obrigatório.')
        elif len(resposta_certa) == 0:
            self.errors.append('O campo "Alternativa Correta" não pode ser vazio.')
        elif len(resposta_certa) > 100:
            self.errors.append('O campo  deve conter no máximo 100 caracteres.')
        

        #se não houver erros, armazena os dados válidos
        if not self.errors:
            self.valid_data = {
                'pergunta': pergunta,
                'resposta_certa': resposta_certa,
                'alternativaA': alternativaA,
                'alternativaB': alternativaB,
                'alternativaC': alternativaC
            }

            self.data = self.valid_data
    
    def salvarQuestao(self):
        listaQuestoes.append(self.valid_data)


    