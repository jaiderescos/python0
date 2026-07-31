nombreCliente= input("ingrese el nombre del cliente: ")
procesador= input("ingrese el procesador del computador: ")
ram= input("ingrese la cantidad de memoria RAM: ")
disco = input ("ingrese la capacidad del disco duro: ")
procesadorPrecio = float (input("ingrese el precio del procesador: "))
ramprecio = float (input("ingrese el precio de la memoria RAM: "))
discoPrecio = float (input("ingrese el precio del almacenamiento: "))

valorTotal = procesadorPrecio + ramprecio + discoPrecio
iva = valorTotal * 0.19 
valortotalconiva = valorTotal + iva 

print("------------------------------------")
print ("resumen de la compra")
print("------------------------------------")
print("el cliente " , nombreCliente, "ha comprado un computador con procesador" , procesador, "memoria ram",ram,"y disco duro",disco)
print("el valor total con de la compra es :",valorTotal)
print("el iva es: ",iva)
print("el valor total con iva es: ", valortotalconiva)
print("-------------------------------------")
print("gracias por su compra,vuelva pronto")
