# ============================================================
# IMPORTAÇÕES (bibliotecas que vamos usar)
# ============================================================
import random                      # para sortear caracteres aleatórios
import string                      # traz prontas as letras, números e pontuação
import tkinter as tk               # biblioteca de janelas (Label, Entry, Button...)
from tkinter import messagebox     # caixinhas de aviso/erro para o usuário


# ============================================================
# CLASSE 1: GeradorSenha
# Responsabilidade: GERAR senhas aleatórias.
# ============================================================
class GeradorSenha:
    # CONSTRUTOR: roda automaticamente quando criamos um objeto
    # GeradorSenha(). Define os atributos iniciais do objeto.
    def __init__(self, tamanho=12, usar_numeros=True, usar_simbolos=True, usar_maiusculas=True): #, usar_minusculas=False
        # Atributos públicos: podem ser lidos/alterados de fora da classe
        self.usar_numeros = usar_numeros
        self.usar_simbolos = usar_simbolos
        self.usar_maiusculas = usar_maiusculas
        #self.usar_minusculas = usar_minusculas
        

        # ENCAPSULAMENTO: dois underlines (__) deixam o atributo PRIVADO.
        # Ninguém de fora deveria mexer direto; só pelos métodos abaixo.
        self.__tamanho = 12

        # Usa o método para validar o tamanho recebido no construtor
        self.definir_tamanho(tamanho)

    # MÉTODO 1: altera o tamanho com validação (o "setter")
    def definir_tamanho(self, tamanho):
        if tamanho < 4 or tamanho > 64:
            # raise = "levanta" um erro de propósito.
            # Quem chamou este método vai capturar com try/except.
            raise ValueError("O tamanho deve estar entre 4 e 64.")
        self.__tamanho = tamanho

    # MÉTODO 2: devolve o tamanho (o "getter"), já que o atributo é privado
    def obter_tamanho(self):
        return self.__tamanho

    # MÉTODO 3: monta e devolve a senha
    def gerar(self):
        # Começa só com letras (maiúsculas e minúsculas)
        #caracteres = string.ascii_letters
        caracteres = string.ascii_uppercase #Eu inclui isso
        # Se o usuário quiser números, adiciona 0-9 ao "baralho"
        if self.usar_numeros:
            caracteres += string.digits
        # Se quiser símbolos, adiciona estes símbolos
        if self.usar_simbolos:
            caracteres += "!@#$%&*?"
        # Sorteia um caractere por vez, tantas vezes quanto o tamanho,
        # e junta tudo numa única string.
        # O "_" é uma variável descartável: só importa repetir.
        return "".join(random.choice(caracteres) for _ in range(self.__tamanho))


# ============================================================
# CLASSE 2: AvaliadorSenha
# Responsabilidade: AVALIAR a força de uma senha.
# ============================================================
class AvaliadorSenha:
    def __init__(self, senha=""):
        # Um underline (_) = atributo PROTEGIDO. É uma convenção:
        # "não mexa aqui de fora, use os métodos".
        self._senha = senha

    # MÉTODO 1: define a senha a ser avaliada
    def definir_senha(self, senha):
        # "not senha" é verdadeiro quando a string está vazia
        if not senha:
            raise ValueError("Digite ou gere uma senha primeiro.")
        self._senha = senha

    # MÉTODO 2: calcula uma pontuação de 0 a 5
    def pontuar(self):
        pontos = 0

        # +1 ponto se tiver 8 ou mais caracteres
        if len(self._senha) >= 8:
            pontos += 1
        # +1 ponto extra se tiver 12 ou mais
        if len(self._senha) >= 12:
            pontos += 1
        # +1 se misturar minúsculas E maiúsculas.
        # any(...) é True se PELO MENOS UM caractere cumprir a condição.
        if any(c.islower() for c in self._senha) and any(c.isupper() for c in self._senha):
            pontos += 1
        # +1 se tiver pelo menos um número
        if any(c.isdigit() for c in self._senha):
            pontos += 1
        # +1 se tiver pelo menos um símbolo
        if any(c in string.punctuation for c in self._senha):
            pontos += 1

        return pontos

    # MÉTODO 3: transforma a pontuação em texto
    def classificar(self):
        pontos = self.pontuar()      # reaproveita o método anterior
        if pontos <= 2:
            return "Fraca"
        if pontos <= 3:
            return "Média"
        return "Forte"


# ============================================================
# CLASSE DA JANELA
# Usa COMPOSIÇÃO: a janela "tem um" gerador e "tem um" avaliador.
# ============================================================
class JanelaSenhas:
    def __init__(self, raiz):
        # "raiz" é a janela principal criada com tk.Tk() lá embaixo
        self.raiz = raiz
        self.raiz.title("Gerador e Avaliador de Senhas")   # título da janela
        self.raiz.geometry("380x260")                      # largura x altura

        # COMPOSIÇÃO: criamos objetos das outras classes DENTRO da janela
        self.gerador = GeradorSenha()
        self.avaliador = AvaliadorSenha()

        # --- Widgets (elementos visuais) ---
        # Label = texto fixo na tela. pack() coloca na janela, de cima p/ baixo.
        tk.Label(raiz, text="Tamanho da senha:").pack(pady=(15, 0))

        # Entry = campo onde o usuário digita
        self.entry_tamanho = tk.Entry(raiz, width=10)
        self.entry_tamanho.insert(0, "12")      # valor inicial na posição 0
        self.entry_tamanho.pack()

        # Button = botão. command=self.gerar_senha liga o clique ao MÉTODO.
        # Atenção: sem parênteses! Passamos o método, não chamamos ele.
        tk.Button(raiz, text="Gerar senha", command=self.gerar_senha).pack(pady=8)

        tk.Label(raiz, text="Senha:").pack()
        self.entry_senha = tk.Entry(raiz, width=35)
        self.entry_senha.pack()

        tk.Button(raiz, text="Avaliar força", command=self.avaliar_senha).pack(pady=8)

        # Label que será ATUALIZADO depois com o resultado
        self.label_resultado = tk.Label(raiz, text="Força: -")
        self.label_resultado.pack()

    # Chamado quando o usuário clica em "Gerar senha"
    def gerar_senha(self):
        # EXCEÇÕES: tenta executar; se der erro, cai no except
        try:
            # get() lê o texto do Entry; int() converte para número.
            # Se o usuário digitar "abc", int() levanta ValueError.
            tamanho = int(self.entry_tamanho.get())
            # Se o tamanho estiver fora de 4-64, o gerador levanta ValueError
            self.gerador.definir_tamanho(tamanho)
        except ValueError as erro:
            # Mostra uma caixa de erro para o usuário e sai do método
            messagebox.showerror("Erro", f"Valor inválido: {erro}")
            return

        # Se chegou aqui, deu tudo certo:
        self.entry_senha.delete(0, tk.END)               # apaga o conteúdo antigo
        self.entry_senha.insert(0, self.gerador.gerar()) # escreve a senha nova

    # Chamado quando o usuário clica em "Avaliar força"
    def avaliar_senha(self):
        try:
            # Passa para o avaliador o texto que está no campo de senha
            self.avaliador.definir_senha(self.entry_senha.get())
        except ValueError as erro:
            # Campo vazio: avisa com um alerta
            messagebox.showwarning("Atenção", str(erro))
            return
        # Atualiza o texto do Label com a classificação
        self.label_resultado.config(text=f"Força: {self.avaliador.classificar()}")


# ============================================================
# PONTO DE ENTRADA DO PROGRAMA
# ============================================================
# Só executa se rodarmos ESTE arquivo diretamente
# (e não se ele for importado por outro).
if __name__ == "__main__":
    raiz = tk.Tk()          # cria a janela principal
    JanelaSenhas(raiz)      # monta nossa interface dentro dela
    raiz.mainloop()         # mantém a janela aberta, esperando cliques