total_pedidos = 0

def mesa_activa():
    subtotal_mesa = 0

    def registrar_pedido(producto):
        global total_pedidos
        nonlocal subtotal_mesa

        mensaje = f"Pedido registrado: {producto}"
        total_pedidos += 1
        subtotal_mesa += 1

        print(mensaje)
        print("Subtotal de la mesa:", subtotal_mesa)
        print("Total general de pedidos:", total_pedidos)
        print("-" * 30)

    registrar_pedido("Café americano")
    registrar_pedido("Sandwich")
    registrar_pedido("Jugo de naranja")

    print("Cierre de pedidos de la mesa:", subtotal_mesa)

mesa_activa()
print("Total final del negocio:", total_pedidos)