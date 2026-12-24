def pershendetje(emri):
    print('Pershendetje ', emri)

pershendetje('orges')
pershendetje('jon')
pershendetje('enes')

def shuma(num1,num2,num3):
    totali = num1 + num2 + num3
    print(totali)

shuma(30,40,50)


def average(gjuhesh,mat,fizike,kimi,gjeo):
    totali = gjuhesh+ mat + fizike + kimi + gjeo
    nota_mesatare = totali / 5
    message = f"Jon kjo eshte mesatarja juaj: {nota_mesatare}"
    print(message)


average(3,4,5,4,6)