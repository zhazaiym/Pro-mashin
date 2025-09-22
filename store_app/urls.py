from .models import Product
from .views import CategoryListView, ProductListView, ProductDetailView
from django.urls import path

urlpatterns =[
    path('country/', CategoryListView.as_view(), name='category_list'),
    path('', ProductListView.as_view() , name='product_list'),
    path('<int:pk>/', ProductDetailView.as_view(), name='product_detail')
]
