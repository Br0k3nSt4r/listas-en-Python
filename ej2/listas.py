#  Misson 2: EL analista del salon

#datos
ages= [16,15,15,14,15]
music= ['Trap','Cumbia','Random','Phonk','Random']

#promedio
promedio= sum(ages) / len(ages)
print("Promedio de edad", promedio)

#>15
mayores= [age for age in ages if age>15]
print("Edades >15", mayores)

#fans_rock
fans_rock= [gen for gen in music if gen=='Rock']
print("Total fans de Rock", len(fans_rock))