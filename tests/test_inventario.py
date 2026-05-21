from src.inventario import Inventario


def test_registrar_producto():

    inventario = Inventario()

    inventario.registrar_producto(
        "Laptop",
        10
    )

    assert inventario.productos["Laptop"] == 10


def test_actualizar_cantidad_producto():

    inventario = Inventario()

    inventario.registrar_producto(
        "Laptop",
        10
    )

    inventario.actualizar_cantidad(
        "Laptop",
        20
    )

    assert inventario.productos["Laptop"] == 20


def test_consultar_producto():

    inventario = Inventario()

    inventario.registrar_producto(
        "Laptop",
        10
    )

    producto = inventario.consultar_producto(
        "Laptop"
    )

    assert producto == 10


def test_listar_productos():

    inventario = Inventario()

    inventario.registrar_producto(
        "Laptop",
        10
    )

    inventario.registrar_producto(
        "Mouse",
        5
    )

    productos = inventario.listar_productos()

    assert len(productos) == 2