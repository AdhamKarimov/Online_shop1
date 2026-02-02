from django.shortcuts import render
from django.views import View
from django.db.models import Count

from product.models import Category, Product


# Create your views here.

class HomeView(View):
    def get(self, request):
        categories = Category.objects.all()
        products = Product.objects.all()
        return render(request, 'index.html',{
            'categories': categories,
            'products': products,
        })


class ProductView(View):
    def get(self, request,id):
        product = Product.objects.get(id=id)
        images = product.images.all()
        related_products = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]
        return render(request, 'product.html', {
            'product': product,
            'images': images,
            'related_products': related_products,
        })

class StoreView(View):
    def get(self, request):
        categories = Category.objects.annotate(product_count=Count('products'))
        brands = Product.objects.values("brand").annotate(brand_count=Count('id'))
        products = Product.objects.all()
        return render(request, 'store.html', {
            'categories': categories,
            'brands': brands,
            'products': products,
        })
