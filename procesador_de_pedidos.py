pedidos = [
    {'id_pedido': 'A001', 'cliente': 'Ana', 'total': 150.00, 'estado': 'pendiente'},
    {'id_pedido': 'A002', 'cliente': 'Luis', 'total': 45.50, 'estado': 'enviado'},
    {'id_pedido': 'A003', 'cliente': 'Carlos',
        'total': 89.90, 'estado': 'entregado'},
    {'id_pedido': 'A004', 'cliente': 'Maria',
        'total': 210.20, 'estado': 'pendiente'},
    {'id_pedido': 'A005', 'cliente': 'Pedro', 'total': 32.00, 'estado': 'enviado'},
    {'id_pedido': 'A006', 'cliente': 'Sofia',
        'total': 115.00, 'estado': 'pendiente'},
    {'id_pedido': 'A007', 'cliente': 'Juan',
        'total': 60.75, 'estado': 'entregado'},
    {'id_pedido': 'A008', 'cliente': 'Laura',
        'total': 75.00, 'estado': 'pendiente'},
    {'id_pedido': 'A009', 'cliente': 'Miguel',
        'total': 130.00, 'estado': 'enviado'},
    {'id_pedido': 'A010', 'cliente': 'Valeria',
        'total': 55.00, 'estado': 'entregado'}
]
pedidos_pendientes = 0
# for pedido in range(0, len(pedidos)):
#     if pedidos[pedido]["estado"] == "pendiente":
#         print(f"El pedido {pedidos[pedido]["id_pedido"]} debe ser preparado")
#         pedidos_pendientes += 1
#     elif pedidos[pedido]["estado"] == "enviado":
#         print(f"El pedido {pedidos[pedido]["id_pedido"]} está en camino")
for pedido in pedidos:
    if pedido["estado"] == "pendiente":
        print(f"El pedido {pedido["id_pedido"]} debe ser preparado")
        pedidos_pendientes += 1
    elif pedido["estado"] == "enviado":
        print(f"El pedido {pedido["id_pedido"]} está en camino")
print(f"La cantidad de pedidos pendientes es: {pedidos_pendientes}")
