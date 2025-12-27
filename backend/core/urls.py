from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from tasks.views import ProductViewSet # ViewSet ka naam update kiya

# Images Imports
from django.conf import settings
from django.conf.urls.static import static

router = DefaultRouter()
router.register(r'products', ProductViewSet) # URL: /api/products/

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]

# 👇 Image Serving Logic
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)