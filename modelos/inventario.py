from modelos.producto import Producto

class Inventario:
    def __init__(self):
        self.productos = []

    # Añadir nuevo producto
    def añadir_producto(self, id, nombre, cantidad, precio):
        # Verificar si el producto ya existe
        if any(p.get_id() == id for p in self.productos):
            print(f"Error: El producto con ID {id} ya existe.")
        else:
            producto = Producto(id, nombre, cantidad, precio)
            self.productos.append(producto)
            print(f"Producto {nombre} añadido al inventario.")

    # Eliminar producto por ID
    def eliminar_producto(self, id):
        for producto in self.productos:
            if producto.get_id() == id:
                self.productos.remove(producto)
                print(f"Producto con ID {id} eliminado.")
                return
        print(f"Error: Producto con ID {id} no encontrado.")

    # Actualizar cantidad o precio
    def actualizar_producto(self, id, cantidad=None, precio=None):
        for producto in self.productos:
            if producto.get_id() == id:
                if cantidad is not None:
                    producto.set_cantidad(cantidad)
                if precio is not None:
                    producto.set_precio(precio)
                print(f"Producto con ID {id} actualizado.")
                return
        print(f"Error: Producto con ID {id} no encontrado.")

    # Buscar producto por nombre (coincidencias parciales)
    def buscar_producto(self, nombre):
        encontrados = [p for p in self.productos if nombre.lower() in p.get_nombre().lower()]
        if encontrados:
            for p in encontrados:
                print(f"ID: {p.get_id()} | Nombre: {p.get_nombre()} | Cantidad: {p.get_cantidad()} | Precio: {p.get_precio()}")
        else:
            print(f"No se encontraron productos con el nombre '{nombre}'.")

    # Mostrar todos los productos
    def listar_inventario(self):
        if not self.productos:
            print("El inventario está vacío.")
        else:
            for p in self.productos:
                print(f"ID: {p.get_id()} | Nombre: {p.get_nombre()} | Cantidad: {p.get_cantidad()} | Precio: {p.get_precio()}")
