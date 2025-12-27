from rest_framework import viewsets, filters # 👈 filters import kiya
from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer

    # 👇 SEARCH FILTER ENABLE KAREIN
    filter_backends = [filters.SearchFilter]
    
    # Kin cheezon mein dhoondna hai? (Product ka naam aur description)
    search_fields = ['name', 'description']