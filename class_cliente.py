# Uso de Clase Cliente

# Función para validar los valores ingresados que cumplan con un largo minimo
def validar_ingreso(value):
    if len(value) <= 5:
        return False
    else:
        return True

# Super Clase Persona
class Persona:
    def __init__(self, nombre, edad, telefono, email):
        self.nombre = nombre.strip()
        self.edad = int(edad)
        self.telefono = telefono.strip()
        self.email = email.strip()
        self.validar_campos() # llamada al metodo desde el constructor

    def validar_campos(self):
        if not self.nombre:
            raise ValueError("El nombre no puede estar vacío.")
        if self.edad <= 18:
            raise ValueError("Edad debe ser mayor a 18 años.")
        if not validar_ingreso(self.telefono):
            raise ValueError("Teléfono inválido.")
        if not validar_ingreso(self.email):
            raise ValueError("Email inválido.")

    def mostrar(self):
        return f"{self.nombre} - {self.edad}- {self.telefono} - {self.email} "

# Clase Cliente que incorpora Herencia    
class Cliente(Persona):
    # Cliente con ID 

    def __init__(self,cliente_id, nombre,edad, telefono, email, tipo):
        self.cliente_id = cliente_id
        self.tipo = tipo
        self._desc_tipo='' # Atributo protegido /  encapsulación
        super().__init__(nombre, edad, telefono, email)

    # metodo nativo para utilizar en salida print / idem a mostrar_resumen
    def __str__(self):
        return f"Cliente {self.cliente_id} - {self.nombre} - {self.edad} - {self.telefono} - {self.email} - {self._desc_tipo} "

    def mostrar_resumen(self):
        return f"Cliente #{self.cliente_id} - {self.nombre} - {self.edad} - {self.telefono} - {self.email} - {self._desc_tipo}"
    
    def tipo_cliente(self, tipo):
        if tipo == 1:
            self._desc_tipo = "Juridico"
        elif tipo==2:
            self._desc_tipo = "Natural"
        else:
            self._desc_tipo = "No Aplica"
    
    def actualizar(self,cliente_id, nombre,edad, telefono, email, tipo):
        self.nombre = nombre.strip()
        self.edad = int(edad)
        self.telefono = telefono.strip()
        self.email = email.strip()
        self.tipo = int(tipo)


class Proveedor(Persona):
    def __init__(self, cliente_id, nombre, edad, telefono, email, tipo, razon_social, rut_empresa):
        super().__init__(nombre, edad, telefono, email)
        self.cliente_id = cliente_id
        self.tipo = tipo
        self._razon_social = razon_social
        self._rut_empresa = rut_empresa
        self._desc_tipo=''

    def mostrar_resumen(self):
        return f"Proveedor #{self.cliente_id} - {self.nombre} - {self.edad} - {self.telefono} - {self.email} - {self._desc_tipo} - {self._razon_social} - {self._rut_empresa}"
    
    def tipo_cliente(self, tipo):
        if tipo == 1:
            self._desc_tipo = "Juridico"
        else:
            self._desc_tipo = "No Aplica"   


class GestorClientesLista:
    # Clse Gestor simple que usa una lista para almacenar clientes (CRUD)
    def __init__(self):
        lista_Clientes = []
        self._clientes = lista_Clientes
        self._cliente_id = 1

    
    def crear_cliente(self, nombre, edad, telefono, email, tipo):
        cliente = Cliente(self._cliente_id, nombre, edad, telefono, email, tipo)
        self._clientes.append(cliente)
        self._cliente_id  +=  1
        return cliente

    def obtener_cliente(self, cliente_id):
        for c in self._clientes:
            if c.cliente_id == cliente_id:
                return c
        return None

    def listar_clientes(self):
        return list(self._clientes)

    def actualizar_cliente(self, cliente_id, nombre, edad, telefono, email, tipo):
        cliente = self.obtener_cliente(cliente_id)
        if not cliente:
            return False
        cliente.actualizar(cliente_id, nombre, edad, telefono, email, tipo)
        return True

    def eliminar_cliente(self, cliente_id) :
        for i, c in enumerate(self._clientes):
            if c.cliente_id == cliente_id:
                del self._clientes[i]
                return True
        return False
# ------------------------------------------------------------------------------
def funcion_crea_objetos():
        listaClientes = []
        c1 = Cliente(1, 'ppp', 20, '1234567', 'aa@c.com', 1)
        c1.tipo_cliente(1)
        print(f"Aca esta el metodo str {c1}")

        c2 = Cliente(2, 'aaa', 21, '1234567', 'ab@c.com', 2)
        c2.tipo_cliente(2)

        c3 = Cliente(3, 'bbb', 19, '123456', 'ab@c.com', 3)
        c3.tipo_cliente(3)

        c4 = Proveedor(4, 'ccc', 50, '1234567', 'ab@c.com', 1,'Prueba','9999999-9')
        c4.tipo_cliente(1)

        print(c1.mostrar_resumen())
        print(c2.mostrar_resumen())
        print(c3.mostrar_resumen())
        print(c4.mostrar_resumen())

        listaClientes.append(c1)
        listaClientes.append(c2)
        listaClientes.append(c3)
        listaClientes.append(c4) # Este objeto hereda de Cliente y lo sobrescribe como proveedor

        for i, cliente in enumerate(listaClientes):
            print(cliente.nombre)

        # Eliminar objeto de la lista
        print("Eliminando objeto 3 de la lista")
        listaClientes.remove(c3)
        # eliminando con comprensiones ciclo for / reasigna lista sin ese objeto con criterios
        listaClientes = [objCli for objCli in listaClientes if objCli.nombre != "ccc"]

        for i, cliente in enumerate(listaClientes):
            print(cliente.nombre)

# iniciando programa principal
if __name__ == "__main__":

    try:
        # metodo 1 de llenado y gestion de lista
        funcion_crea_objetos()

        # metodo 2 con Clase que posee logica mediante metodos de gestión de lista
        gestion = GestorClientesLista()
        c = gestion.crear_cliente('aaaaa',23,'1223333444','abc@abc.com',1)
        c = gestion.crear_cliente('bbbbb',24,'3333333333','abc@abc.com',2)
        c = gestion.crear_cliente('ccccc',25,'6655443322','abc@abc.com',4)

        # Este objeto genera un try/exception porque el largo telefono y edad no cumplen validación
        ####  c = gestion.crear_cliente('ccccc',15,'6','abc@abc.com',4)

        #metodo para eliminar el objeto 2 creado con comprensión for
        gestion.eliminar_cliente(2)
        print("eliminar:", [c.mostrar_resumen() for c in gestion.listar_clientes()])

        # Actualiza el cliente 2 de la lista
        gestion.actualizar_cliente(3,"GGGGGG",30,'1111111111','ggg@ggg.cl',1)
        print("Actualizar" + gestion.obtener_cliente(1).mostrar_resumen())

        # Ciclo para desplegar información utilizando metodo nativo str o mostrar_resumen
        for c in gestion.listar_clientes():
            # print(c.mostrar_resumen())
            print(c)

    except Exception as e:
        print(f"Error ocurrido: {e}")

    finally:
        print("Ejecución de Carga de objeto Cliente")