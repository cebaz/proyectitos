# ...existing code...
import os,time,random

def terminar():
    retorno=False
    if inicio>=len(textoLoco):
        retorno=True
    return retorno

def fijarLetra(inicio,tiempo,textoLoco):
    if time.time()-tiempo>0.5 or textoLoco[inicio]==" ":
        textoLoco[inicio]=text[inicio]
        inicio+=1
        tiempo=time.time()
    return inicio,tiempo,textoLoco

def cambiarLetras(inicio,textoLoco):
    for ch in range(inicio,len(textoLoco)):
        if ord(textoLoco[ch]) != 32:
            textoLoco[ch]=chr(random.randint(65,90))
    return textoLoco

def mostrarTexto(textoLoco):
    print(''.join(textoLoco), end="\r")
    time.sleep(0.05)

inicio=0
print("\n")
text=input("texto:\n")
text=text.upper()
textoLoco=list(text)

os.system("cls")
print("")


tiempo=time.time()
while True:
    if terminar():
        break
    
    inicio,tiempo,textoLoco=fijarLetra(inicio,tiempo,textoLoco)
    
    textoLoco=cambiarLetras(inicio,textoLoco)

    mostrarTexto(textoLoco)

print(''.join(textoLoco))