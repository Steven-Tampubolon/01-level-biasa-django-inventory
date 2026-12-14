def product_payload(product):
    return {'id':product.id,'sku':product.sku,'name':product.name,'quantity':product.quantity}
def serialize_product(product):
    from .models import Product
    return product_payload(product)
