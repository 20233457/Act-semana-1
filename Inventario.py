
"""
Programa: Inventario
Descripcion:
1. Crear una lista de diccionarios para almacenar los productos.
2. Cada diccionario debe de contener las claves: "name", "Quantity", "price".
3. Agregar al menos 5 productos a la lista.
4. Implementar un filtro para encontrar products segun el nombre o precio (mayor o meno a un valor dado)
5. Imprimir los productos que cumplen con el criterio de busqueda.
"""

Inventario =[

    {
        "name": "Nissan Xtrail Platinum 2023",
        "quantity": 1,
        "price": 498000,
    }
    ,
    {
        "name": "Toyota Camry LE 2018",
        "quantity": 3,
        "price": 298000,
    }
    ,  
    {
        "name": "Kia Stinger GT Line 2018",
        "quantity": 2,
        "price": 398000,
    }
    ,
    {
        "name": "Chevrolet tracker Premier 2023",
        "quantity": 2,
        "price": 358000,
    }
    ,
    {
        "name": "Honda civic Style 2020",
        "quantity": 1,
        "price": 348000,
    }
]
print(
"""
Seleccione un filtro:

(1) Por nombre
(2) Precio Min
(3) Precio Max

"""
)

res = True

pregunta=input()

match pregunta:
    case '1':
        
       while res:

        Clave = input("Ingrese nombre del producto: ")

        for Inventario in Inventario:
           if Inventario['name'].lower() == Clave.lower():
              print(f'Producto encontrado: {Inventario['name']} | ${Inventario['price']}')
              res = False
            
        if not (Inventario['name'].lower() == Clave.lower()):
            print('Producto no encontrado o informacion incorrecta')
            

    case '2':
        PrecioMin= input("Ingrese el rango de precio minimo deseado: ")

        while res:
            for Inventario in Inventario:
                if Inventario['price'] >= int(PrecioMin):
                    print(f'Producto encontrado: {Inventario['name']} | ${Inventario['price']}')
                    res = False

            if not (Inventario['price'] >= int(PrecioMin)):
                print('Producto no encontrado o informacion incorrecta')

    case '3':     
        PrecioMax= input("Ingrese el rango de precio maximo: ")

        while res:
            for Inventario in Inventario:
                if Inventario['price'] <= int(PrecioMax):
                    print(f'Producto encontrado: {Inventario['name']} | ${Inventario['price']}')
                    res = False

            if not (Inventario['price'] <= int(PrecioMax)):
                print('Producto no encontrado o informacion incorrecta')








    


