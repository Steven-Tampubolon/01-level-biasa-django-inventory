from .models import Product
def product_payload(product):
    return {'id':product.id,'sku':product.sku,'name':product.name,'quantity':product.quantity}
