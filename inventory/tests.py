import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

def test_serialize_product():
    # Import inside function to avoid AppRegistryNotReady
    from inventory.models import Product
    from inventory.serializers import serialize_product

    product = Product.objects.create(
        sku='TEST001',
        name='Test Product',
        quantity=10,
        reorder_level=5
    )
    result = serialize_product(product)
    expected = {
        'id': product.id,
        'sku': 'TEST001',
        'name': 'Test Product',
        'quantity': 10
    }
    assert result == expected