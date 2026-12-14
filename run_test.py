import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

def test_serialize_product():
    class DummyProduct:
        def __init__(self, id, sku, name, quantity):
            self.id = id
            self.sku = sku
            self.name = name
            self.quantity = quantity

    product = DummyProduct(id=1, sku='TEST001', name='Test Product', quantity=10)
    from inventory.serializers import serialize_product
    result = serialize_product(product)
    expected = {
        'id': 1,
        'sku': 'TEST001',
        'name': 'Test Product',
        'quantity': 10
    }
    assert result == expected
    print("Test passed")

if __name__ == '__main__':
    test_serialize_product()