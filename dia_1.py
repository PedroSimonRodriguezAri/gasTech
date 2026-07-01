# ==============
# gastech dia 1
# =============

#concepto 1 VARIABLES

x= 'jhonny'
y= 5

print(x)

x=4
x= 'sally'
print (x)

#diccionario

d1= {
    "nombre":"pedro",
    "apellido paterno": "rodriguez",
    "apellido materno": "Ari",
    "numero documento": 124557741111

}
print (d1)
d2 = dict([
    ('nombre', 'Pedro'),
    ('apellido paterno', 'Rodriguez'),
    ('apellido materno', 'Ari'),
    ('documento', str(12455774)),
    ('edad', str(32))
])

print(d2)
# {'nombre': 'Pedro', 'apellido paterno': 'Rodriguez', 
#  'apellido materno': 'Ari', 'documento': '12455774', 
#  'edad': '32'}

print(d1["nombre"])





d3 ={
    "nombre": "sara",
    "apellido paterno":"jimenez",
    "apellido materno ":"laurel",
    "documento": 1234556
}

print (d3)

d4 ={
    "nombre": "marcelo",
    "apellido paterno":"sanjinez",
    "apellido materno":"diaz",
    "documento": 123344
}
# los diccionarios son una estructura de datos donde se conforman por keys y values 


d5 = dict (
    [
        ('Nombre','rufiño'),
        ('apellido paterno','cruz'),
        ('apellido materno','mosqueira'),
        ('documento', 23455677)

    ]
)

d6 = dict (
    [
        ("nombre","alice"),
        ("apellido paterno","condori"),
        ("apellido materno","smith"),
        ("documento",123455566)
    ]
)
#usar el dic que es un constructor para crear diccionarios #

d7 = {
    "nombre":"Pedro Simon",
    "apellido paterno":"Rodriguez",
    "apellido materno":"Ari",
    "documento": 12455774
}

#acceder a los keys mediante el get 
print (d1.get('nombre'))
print(d2.get('apellido materno'))

print(d4.get('apellido paterno'))
print(d3.get('documento'))
#modificar 
print (d4.get('nombre'))
d4["nombre"]="alexander"
print(d4)

print(d5.get('apellido paterno'))
d5["apellido paterno"]="Müller"
print(d5)

print(d6.get('apellido materno'))
d6["apellido materno"]="chuquihuta"
print(d6)

for x in d1:
    print(x)

for x in d2:
    print(x)    
for x in d3:
    print(x)
for x in d4:
    print(x)    
# solo los valores(values)
for x in d1 :
    print(d1[x])    

for x in d2:
    print(d2[x]) 

for x in d3:
    print (d3[x])       
for x in d4:
    print(d4[x])