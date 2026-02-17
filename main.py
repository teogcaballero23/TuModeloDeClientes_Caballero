from pre_entrega_teo.cliente import Cliente

print("---Prueba inicial---:\n")

cliente_prueba = Cliente("Teo","Caballero","teogcaballero23@gmail.com",22,"Buenos Aires",1155449988,"Teo23",123456789)
print("Cliente creado con exito!\n")

cliente_prueba.cargar_saldo(10000)
cliente_prueba.comprar("Mouse",1500)
cliente_prueba.comprar("Monitor",8000)

print("\nPrueba actualizar: \n")

cliente_prueba.actualizar_datos(nuevo_mail= "teocaballero@gmail.com")

print(" ---------- ")
print(cliente_prueba)
print(" ---------- ")