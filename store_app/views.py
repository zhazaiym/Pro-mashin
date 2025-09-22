from django.views.generic import ListView, DetailView
from .models import Category, Product

class CategoryListView(ListView):
    queryset = Category.objects.all()
    template_name = 'category_list.html'
    context_object_name = 'categories'


class ProductListView(ListView):
    queryset =Product.objects.all()
    template_name = 'product_list.html'
    context_object_name = 'products'


class ProductDetailView(DetailView):
    queryset = Product.objects.all()
    template_name = 'product_detail.html'
    context_object_name = 'product'
