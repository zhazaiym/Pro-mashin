from .views import CategoryListView, ProductDetailView
from django. urls import path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('country', CategoryListView.as_view() , name='category-list'),
    path('<int:pk>', ProductDetailView.as_view() , name='product-detail'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
