from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Product

@csrf_exempt
def home(request):
    headers = request.headers
    params = request.GET.get('q')
    if request.method == 'POST':
        post_data = request.body
        data = json.loads(post_data)

        name = data.get('name', '')
        price = data.get('price', '')
        description = data.get('description', '')

        # Save to database
        product = Product.objects.create(name=name, price=price, description=description)

        return JsonResponse({
            'id': product.id,
            'name': product.name,
            'price': product.price,
            'description': product.description
        })
    products = Product.objects.all()
    data = [{'id': product.id, 'name': product.name} for product in products]
    return JsonResponse({'products': data})

    print(headers)
    print("=" * 12)
    print("POST Data:", post_data)
    print("=" * 12)
    print("GET params:", params)
    data = json.loads(post_data)
    print(data)

    return JsonResponse(data)
    
    return JsonResponse({
        'info': 'Django',
        'name': 'Mouhamed',
        'age': 25,
        'params': (params),
    })

