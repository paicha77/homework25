from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Person, Product
from .serializers import PersonSerializer, ProductSerializer


@api_view(['GET'])
def get_data(request):

    people = Person.objects.all()
    products = Product.objects.all()

    person_serializer = PersonSerializer(people, many=True)
    product_serializer = ProductSerializer(products, many=True)

    data = {
        'people': person_serializer.data,
        'products': product_serializer.data,
    }

    return Response(data)