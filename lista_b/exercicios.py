"""Lista B - ordenacao, dois indices e janela, contagem por chave.

NAO mude o nome deste arquivo nem a assinatura das funcoes.
Escreva sua solucao no lugar do 'pass'.

Nos exercicios de ordenacao, NAO use sorted() nem list.sort().
Onde o enunciado pede lista nova, preserve a lista recebida.
bubble_sort e selection_sort devolvem (lista_ordenada, comparacoes, trocas),
o mesmo contrato da aula05.
"""

# ---------- Bloco 1: ordenacao ----------

def passagem_bubble(lista):
    copia = lista[:]

    for i in range(len(copia) - 1):
        if copia[i] > copia[i + 1]:
            auxiliar = copia[i]
            copia[i] = copia[i + 1]
            copia[i + 1] = auxiliar

    return copia


def bubble_sort(lista):
    copia = lista[:]
    comparacoes = 0
    trocas = 0

    fim = len(copia) - 1

    while fim > 0:
        trocou = False

        for i in range(fim):
            comparacoes += 1

            if copia[i] > copia[i + 1]:
                auxiliar = copia[i]
                copia[i] = copia[i + 1]
                copia[i + 1] = auxiliar

                trocas += 1
                trocou = True

        if trocou == False:
            break

        fim -= 1

    return copia, comparacoes, trocas


def selection_sort(lista):
    copia = lista[:]
    comparacoes = 0
    trocas = 0

    for inicio in range(len(copia)):
        posicao_menor = inicio

        for i in range(inicio + 1, len(copia)):
            comparacoes += 1

            if copia[i] < copia[posicao_menor]:
                posicao_menor = i

        if posicao_menor != inicio:
            auxiliar = copia[inicio]
            copia[inicio] = copia[posicao_menor]
            copia[posicao_menor] = auxiliar

            trocas += 1

    return copia, comparacoes, trocas


def insertion_sort(lista):
    copia = lista[:]

    for i in range(1, len(copia)):
        atual = copia[i]
        j = i - 1

        while j >= 0 and copia[j] > atual:
            copia[j + 1] = copia[j]
            j -= 1

        copia[j + 1] = atual

    return copia


def quicksort(lista):
    if len(lista) <= 1:
        return lista[:]

    pivo = lista[len(lista) // 2]

    menores = []
    iguais = []
    maiores = []

    for numero in lista:
        if numero < pivo:
            menores.append(numero)
        elif numero == pivo:
            iguais.append(numero)
        else:
            maiores.append(numero)

    parte_menor = quicksort(menores)
    parte_maior = quicksort(maiores)

    return parte_menor + iguais + parte_maior


# ---------- Bloco 2: dois indices e janela ----------

def eh_palindromo(texto):
    esquerda = 0
    direita = len(texto) - 1

    while esquerda < direita:
        if texto[esquerda] != texto[direita]:
            return False

        esquerda += 1
        direita -= 1

    return True


def par_que_soma(lista, alvo):
    esquerda = 0
    direita = len(lista) - 1

    while esquerda < direita:
        resultado = lista[esquerda] + lista[direita]

        if resultado == alvo:
            return (esquerda, direita)

        elif resultado < alvo:
            esquerda += 1

        else:
            direita -= 1

    return (-1, -1)


def remove_repetidos_ordenada(lista):
    copia = []

    if len(lista) == 0:
        return copia

    copia.append(lista[0])

    for i in range(1, len(lista)):
        ultimo = copia[len(copia) - 1]

        if lista[i] != ultimo:
            copia.append(lista[i])

    return copia


def soma_maxima_janela(lista, k):
    soma = 0

    for i in range(k):
        soma += lista[i]

    maior_soma = soma

    for i in range(k, len(lista)):
        soma -= lista[i - k]
        soma += lista[i]

        if soma > maior_soma:
            maior_soma = soma

    return maior_soma


def conta_janelas_acima(lista, k, limite):
    soma = 0
    quantidade = 0

    for i in range(k):
        soma += lista[i]

    if soma > limite:
        quantidade += 1

    for i in range(k, len(lista)):
        soma -= lista[i - k]
        soma += lista[i]

        if soma > limite:
            quantidade += 1

    return quantidade


# ---------- Bloco 3: contagem por chave ----------

def conta_frequencias(lista):
    frequencias = {}

    for numero in lista:
        if numero not in frequencias:
            frequencias[numero] = 1
        else:
            frequencias[numero] += 1

    return frequencias


def mais_frequente(lista):
    frequencias = conta_frequencias(lista)

    maior = lista[0]

    for numero in lista:
        if frequencias[numero] > frequencias[maior]:
            maior = numero

    return maior


def primeiro_unico(lista):
    frequencias = conta_frequencias(lista)

    for numero in lista:
        if frequencias[numero] == 1:
            return numero

    return None
