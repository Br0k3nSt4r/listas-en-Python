#  Misson 4

#libraries
import random

#funcion
def count_positives(list):
    if list:
        positives= 0
        for i in list:
            if i>0:
                positives= positives+1
        return positives
    else:
        return 'ERROR! Invalid Data. Empty List'

lenght= random.randint(1,10)
numbers= [random.randint(-100,100) for _ in range(lenght)]
result= count_positives(numbers)
print(numbers)
print(result)