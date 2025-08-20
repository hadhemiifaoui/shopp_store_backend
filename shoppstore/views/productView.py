from rest_framework import  viewsets

from ..models.product import Product

from ..serialiazers.productSerializer import ProductSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
