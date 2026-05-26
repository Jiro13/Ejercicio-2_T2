def sumaLista(lst, pi, pf):

    pi = pi - 1
    pf = pf - 1

    return sumaRec(lst, pi, pf)


def sumaRec(lst, pi, pf):

    if pi > pf:
        return 0

    else:
        return lst[pi] + sumaRec(lst, pi + 1, pf)


tam = int(input("Ingrese tamaño de la lista: "))

lista = []

for i in range(tam):

    num = int(input("Ingrese número: "))

    lista.append(num)


pi = int(input("Ingrese posición inicial: "))
pf = int(input("Ingrese posición final: "))

print(lista)

print(f"Suma: {sumaLista(lista, pi, pf)}")