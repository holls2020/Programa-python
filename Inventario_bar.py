articulos=[
    ["A-108","Cerveza", 4,5],
    ["B-109","Aguardiente",6,6],
    ["C-110","Tequila",5,2],
    ["D-111","Ron",1,4],
    ["E-112","Vodka",4,9],
] 
for articulo in articulos:
    codigo=articulo[0]
    nombre=articulo[1]
    stock_actual=articulo[2]
    stock_minimo=articulo[3]
    if stock_actual<stock_minimo:
        cantidad_a_pedir=stock_minimo-stock_actual
       
    else:
       cantidad_a_pedir=0

    print(f"Producto: {nombre} | Codigo: {codigo} | Pedir: {cantidad_a_pedir}")