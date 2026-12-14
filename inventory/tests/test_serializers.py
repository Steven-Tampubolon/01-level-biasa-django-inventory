import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

def test_serialize_product():
    # Import inside function to avoid AppRegistryNotReady
    from inventory.models import Product
    from inventory.serializers import serialize_product

    # Create a product instance (this will also trigger app loading)
    import uuid
    product = Product.objects.create(
        sku='TEST001_%s' % uuid.uuid4().hex[:8],
        name='Test Product',
        quantity=10,
        reorder_level=5
    )
    result = serialize_product(product)
    expected = {
        'id': product.id,
        'sku': product.sku,
        'name': 'Test Product',
        'quantity': 10
    }
    assert result == expected