class Cliente:
    def __init__(self,nombre,apellido,mail,edad,direccion,telefono,usuario,contrasenia):
        self.nombre = nombre
        self.apellido = apellido
        self.mail = mail
        self.usuario = usuario
        self.contrasenia = contrasenia
        self.edad = edad
        self.direccion = direccion
        self.telefono = telefono

        self.saldo = 0.0
        self.historial_compras = []
    
    def __str__(self):
        return f"Cliente: {self.apellido}, {self.nombre} | Telefono: {self.telefono} | Mail: {self.mail} | Saldo Actual: {self.saldo}" 
    
    def inicio_sesion(self, usuario, contrasenia):
        if usuario == self.usuario and contrasenia == self.contrasenia:
            print(f"Sesion iniciada, bienvenido {self.nombre}")
            return True
        else: 
            print("Usuario o contraseña incorrectos.")
            return False

    def cargar_saldo(self, monto):

        if monto > 0:
            self.saldo += monto
            print(f"Se añadieron ${monto} exitosamente a su cuenta.")
            print(f"Saldo acutal: {self.saldo}")
        else:
            print("Intente nuevamente.")
    
    def comprar(self, articulo, precio):

        if self.saldo >= precio:
            self.saldo -= precio
            self.historial_compras.append(articulo)
            print("Compra exitosa.")
        else:
            print(f"Fondos insuficientes, a usted le quedan ${self.saldo} disponibles.")
    
    def ver_historial(self):
        print(f"Su historial de compras es: {self.historial_compras}.")

    def actualizar_datos(self, nuevo_mail = None, nuevo_usuario = None, nueva_contrasenia = None, nueva_direccion = None, nuevo_telefono = None):
        
        if nuevo_mail:
            self.mail = nuevo_mail
            print("Mail Actualizado.")

        if nuevo_usuario:
            self.usuario = nuevo_usuario
            print("Usuario actualizado.")

        if nueva_contrasenia:
            self.contrasenia = nueva_contrasenia
            print("Contraseña actualizada.")

        if nueva_direccion:
            self.direccion = nueva_direccion
            print("Direccion actualizada.")

        if nuevo_telefono:
            self.telefono = nuevo_telefono
            print("Telefono actualizado.")