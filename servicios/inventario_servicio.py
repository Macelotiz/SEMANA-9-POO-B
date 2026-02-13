from modelos.inventario import Inventario

class InventarioServicio:
    def __init__(self):
        self.inventario = Inventario()

    def ejecutar(self):
        while True:
            print("\nSistema de Gestión de Inventarios")
            print("1. Añadir Producto")
            print("2. Eliminar Producto")
            print("3. Actualizar Producto")
            print("4. Buscar Producto")
            print("5. Listar Inventario")
            print("6. Salir")

            opcion = input("Seleccione una opción: ")

            if opcion == '1':
                id = int(input("Ingrese el ID del producto: "))
                nombre = input("Ingrese el nombre del producto: ")
                cantidad = int(input("Ingrese la cantidad: "))
                precio = float(input("Ingrese el precio: "))
                self.inventario.añadir_producto(id, nombre, cantidad, precio)

            elif opcion == '2':
                id = int(input("Ingrese el ID del producto a eliminar: "))
                self.inventario.eliminar_producto(id)

            elif opcion == '3':
                id = int(input("Ingrese el ID del producto a actualizar: "))
                cantidad = input("Ingrese la nueva cantidad (deje vacío para no actualizar): ")
                precio = input("Ingrese el nuevo precio (deje vacío para no actualizar): ")
                cantidad = int(cantidad) if cantidad else None
                precio = float(precio) if precio else None
                self.inventario.actualizar_producto(id, cantidad, precio)

            elif opcion == '4':
                nombre = input("Ingrese el nombre del producto a buscar: ")
                self.inventario.buscar_producto(nombre)

            elif opcion == '5':
                self.inventario.listar_inventario()

            elif opcion == '6':
                print("¡Gracias por usar el sistema!")
                break
            else:
                print("Opción inválida. Intente nuevamente.")
