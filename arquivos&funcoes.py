#Módulo | Python: Arquivos & Funções

# Google Colab

carros_csv_content = """id,valor_venda,valor_manutencao,portas,pessoas,porta_malas
1,vhigh,med,2,2,small
2,med,vhigh,2,2,small
3,low,vhigh,2,2,small
4,low,high,2,2,small
5,low,high,2,2,small
6,low,high,4,4,big
7,low,high,4,4,big
8,low,med,2,2,small
9,low,med,2,2,small
10,low,med,2,2,small
11,low,med,4,4,big
12,low,low,2,2,small
13,low,low,4,4,small
14,low,low,4,4,med
"""

with open('carros.csv', 'w') as f:
    f.write(carros_csv_content)




musica_txt_content = """Roda Viva
Chico Buarque
Tem dias que a gente se sente
Como quem partiu ou morreu
A gente estancou de repente
Ou foi o mundo então que cresceu
A gente quer ter voz ativa
No nosso destino mandar
Mas eis que chega a roda viva
E carrega o destino pra lá
Roda mundo, roda-gigante
Roda moinho, roda pião
O tempo rodou num instante
Nas voltas do meu coração
A gente vai contra a corrente
Até não poder resistir
Na volta do barco é que sente
O quanto deixou de cumprir
Faz tempo que a gente cultiva
A mais linda roseira que há
Mas eis que chega a roda viva
E carrega a roseira pra lá
Roda mundo, roda-gigante
Roda moinho, roda pião
"""

with open("musica.txt", "w") as f:
    f.write(musica_txt_content)




def extrai_coluna_csv(nome_arquivo: str, indice_coluna: int, tipo_dado: str):
    coluna = []
    with open(nome_arquivo, 'r') as arquivo:
        for linha in arquivo:
            
            if linha.startswith('id,'):
                continue
            elementos = linha.strip().split(',')
            if len(elementos) > indice_coluna:
                valor = elementos[indice_coluna]
                if tipo_dado == 'int':
                    coluna.append(int(valor))
                elif tipo_dado == 'str':
                    coluna.append(str(valor))
                elif tipo_dado == 'float':
                    coluna.append(float(valor))
    return coluna




# Testes para extrai_coluna_csv

valor_venda = extrai_coluna_csv(
    nome_arquivo='./carros.csv',
    indice_coluna=1,
    tipo_dado='str'
)
print(f"Valor Venda: {valor_venda}")

pessoas = extrai_coluna_csv(
    nome_arquivo='./carros.csv',
    indice_coluna=4,
    tipo_dado='int'
)
print(f"Pessoas: {pessoas}")




def extrai_linha_txt(nome_arquivo: str, numero_linha: int):
    palavras_linha = []
    with open(nome_arquivo, 'r') as arquivo:
        linhas = arquivo.readlines()
        if 0 <= numero_linha < len(linhas):
            palavras_linha = linhas[numero_linha].strip().split(' ')
    return palavras_linha

    # Testes para extrai_linha_txt
linha10 = extrai_linha_txt(nome_arquivo='./musica.txt', numero_linha=10)
print(f"Linha 10: {linha10}")

