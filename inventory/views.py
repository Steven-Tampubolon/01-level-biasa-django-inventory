from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .models import Product
from inventory.serializers import serialize_product
@require_GET
def products(request):
    return JsonResponse({'items':[serialize_product(p) for p in Product.objects.order_by('name')]})
