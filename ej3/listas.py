#  Misson 3
# Desc:Escriba una función que reciba una lista y que devuelva como resultado una tupla almacenando el primero y el ultimo elemento de la lista. En caso de que la lista no tenga dos o mas elementos debe indicarlo y no procesar los datos.

#funcion
def get_first_last(list):
    if list:
        if(len(list)>=20):
            return (list[0], list[-1])
        else:
            return 'WARN! The list dont have enought items!'
    else:
        return 'ERROR! Invalid data. Empty list'

list1= []
results= get_first_last(list1)
print(results)