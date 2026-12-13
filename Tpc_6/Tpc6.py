correr=True

import matplotlib.pyplot as plt

tabMeteo1=[]

n=int(input("Quantos dias tem a sua lista:"))

for i in range(1, n + 1):
    dia = int(input(f"Qual foi o dia do {i} registo:"))
    mes = int(input(f"Qual foi o mês do {i} registo:"))
    ano = int(input(f"Qual foi o ano do {i} registo:"))
    TempMin = float(input("Qual foi a temperatura mínima registada nesse dia?"))
    TempMax = float(input("Qual foi a temperatura máxima registada nesse dia?"))
    p = float(input("Qual foi a precepitação resgistada nesse dia?"))
    
    Data = dia, mes, ano
    
    Dados = Data,TempMin,TempMax,p
    
    tabMeteo1.append(Dados)

def medias(tabMeteo): 
            res=[]
            for tabMeteo in tabMeteo1:
                Data,TempMin,TempMax, *_ = tabMeteo
                media = (TempMax + TempMin)/2
                res.append((Data, media))
            return res

def guardaTabMeteo(t, fnome):
        file = open(fnome,"w") 
        for dias in t:
            Data,TempMin,TempMax,Precipitacao = dias
            ano, mes, dia = Data
            file.write(f"{ano}-{mes}-{dia}|{TempMin}|{TempMax}|{Precipitacao}\n")
        file.close()

def carregaTabMeteo(fnome):
    res = []
    file = open(fnome,"r")
    for linha in file:
        data, tmin, tmax, p =linha.split("|") 
        ano,mes,dia = data.split("-")
        data=(int(ano),int(mes),int(dia))
        res.append(((int(ano),int(mes),int(dia)),float(tmin),float(tmax),float(p)))
    file.close()
    return res    


def minMin(tabMeteo):
    menor = tabMeteo[1]
    for e in tabMeteo:
        if e < menor:
            menor = e
    return menor

def amplTerm(tabMeteo):
    res = []
    for tabMeteo in tabMeteo1:
        Data,TempMin,TempMax, *_ = tabMeteo
        ampl = TempMax - TempMin
        res.append((Data, ampl))     
    return res 

def maxChuva(tabMeteo):
    max = tabMeteo[3]
    max_data = tabMeteo[0]
    for e in tabMeteo:
        if e > max:
            max = e

    return (max_data, max)

def diasChuvosos(tabMeteo, p):
    return [(data, prec) for data, tmin, tmax, prec in tabMeteo if prec > p]

def maxPeriodoCalor(tabMeteo, p):
    maior = 0
    atual = 0
    for registo in tabMeteo:
        data, tmin, tmax, prec = registo
        if prec < p:
            atual += 1
            if atual > maior:
                maior = atual
            else:
                atual = 0
    return maior

def grafTabMeteo(t):
    y_min = [TempMin for Data,TempMin,*_ in t]
    y_max = [TempMax for Data,TempMin,TempMax, *_ in t]
    y_prec = [p for Data, TempMin, TempMax, p in t]
    x = [f"{Data[0]}-{Data[1]}-{Data[2]}"for Data in t]


    plt.plot(x, y_min, color="blue", marker="o", label="Temperatura mínima ºC")
    plt.plot(x, y_max, color="red", marker="o", label="Temperatura máxima ºC")
    plt.title("Tabela metereológica")
    plt.legend()
    plt.grid()
    plt.show()


    plt.bar(x,y_prec, color="c", label = "Precepitação(mm)")
    plt.xticks(rotation=45)
    plt.grid()
    plt.legend()
    plt.show()

    return

while correr:
    print("1: Calcula a média da temperatura.")
    print("2: Guardar dados num ficheiro.")
    print("3: Carregar os dados do ficheiro.")
    print("4: Calcular Temperatura Mínima.")
    print("5: Calcular Amplitude.")
    print("6: Calcular Precipitação Máxima.")
    print("7: Dias com precipitação superior a um limite.")
    print("8: Maior sequência de dias com precipitação abaixo de um limite.")
    print("9: Fazer um gráfico de temperatura máxima, mínima e de precipitação.")
    print("0: Sair da aplicação")
    op = int(input("Opção:"))

    if op == 1:
        print(medias(tabMeteo1))

    elif op == 2:
        guardaTabMeteo(tabMeteo1, "meteorologia.txt")
        print("Dados guardados.")

    elif op == 3:
        tabMeteo = carregaTabMeteo ("meteorologia.txt")
        print(tabMeteo)

    elif op == 4:
         print(minMin(tabMeteo1))

    elif op == 5:
         print(amplTerm(tabMeteo1))

    elif op == 6:
         print(maxChuva(tabMeteo1))

    elif op == 7:
        limite = float(input("Limite de precipitação: "))
        print(diasChuvosos(tabMeteo1, limite))
    
    elif op == 8:
        limite = float(input("Limite de precipitação: "))
        print(maxPeriodoCalor(tabMeteo1, limite))

    elif op == 9:
         print(grafTabMeteo(tabMeteo1))
         
    elif op == 0:
        print("Fim da aplicação.")
        correr = False

    else: 
        print("Opção inválida")