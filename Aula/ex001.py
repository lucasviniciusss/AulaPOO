#Declaração de classe
class gafanhoto:
    def __init__(self): #método construtor
        #Atributos de instancia
        self.nome = ''
        self.idade = 8

        #metodos de instancia
    def aniversario(self):
        self.idade = self.idade + 1 # ou  self.idade +=1

    def mensagem(self):
        return f'{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade. '
    

    #Decalração de objeto
g1 = gafanhoto()
g1.nome = "lucas"
g1.idade = 27
print(g1.mensagem())


g2 = gafanhoto()
g2.nome = 'Marcos'
g2.idade = 24
g2.aniversario()
print(g2.mensagem())
