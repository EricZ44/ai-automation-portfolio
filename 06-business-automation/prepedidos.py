"""Flujo local de prepedidos con un catálogo ficticio de solo lectura."""

import json
from dataclasses import dataclass


CATALOG_FIXTURE = {
    "products": [{
        "id": "DEMO-01",
        "label": "Cuaderno de prueba",
        "price_cents": 150000,
    }]
}


def read_catalog(transport):
    products = {}
    for record in transport()["products"]:
        product_id = record["id"]
        price = record["price_cents"]
        if product_id in products or type(price) is not int or price <= 0:
            raise ValueError("Respuesta de catálogo inválida")
        products[product_id] = price
    return products


@dataclass
class Preorder:
    reference: str
    seller: str
    total_cents: int
    state: str = "pending"


class Workflow:
    def __init__(self, catalog):
        self.catalog = catalog
        self.preorders = {}
        self.audit = []

    def create(self, reference, seller, product, quantity):
        if reference in self.preorders:
            raise ValueError("Referencia repetida")
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Cantidad inválida")
        preorder = Preorder(reference, seller, self.catalog[product] * quantity)
        self.preorders[reference] = preorder
        self.audit.append((reference, seller, "created"))
        return preorder.total_cents

    def view(self, reference, actor, role):
        if role not in {"owner", "seller"}:
            raise PermissionError("Rol sin acceso")
        preorder = self.preorders[reference]
        if role == "seller" and preorder.seller != actor:
            raise PermissionError("Prepedido asignado a otro usuario")
        return {"reference": reference, "total_cents": preorder.total_cents, "state": preorder.state}

    def confirm(self, reference, actor, role):
        if role != "owner":
            raise PermissionError("Se requiere el rol propietario")
        preorder = self.preorders[reference]
        if preorder.state == "confirmed":
            return False
        preorder.state = "confirmed"
        self.audit.append((reference, actor, "confirmed"))
        return True


def main():
    workflow = Workflow(read_catalog(lambda: CATALOG_FIXTURE))
    workflow.create("PED-DEMO", "vendedor-demo", "DEMO-01", 2)
    denied = False
    try:
        workflow.confirm("PED-DEMO", "vendedor-demo", "seller")
    except PermissionError:
        denied = True
    workflow.confirm("PED-DEMO", "propietario-demo", "owner")
    repeated = workflow.confirm("PED-DEMO", "propietario-demo", "owner")
    print(json.dumps({
        "confirmacion_del_vendedor_denegada": denied,
        "prepedido": workflow.view("PED-DEMO", "propietario-demo", "owner"),
        "repeticion_genero_cambio": repeated,
        "entradas_de_auditoria": len(workflow.audit),
    }, indent=2))


if __name__ == "__main__":
    main()
