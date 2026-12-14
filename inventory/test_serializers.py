def test_serialize_product():
    # Define a simple object with required attributes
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