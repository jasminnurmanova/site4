from django.shortcuts import render
from django.views.generic import ListView,DetailView,CreateView,UpdateView
from .models import Product
from .forms import ProductForms
from django.urls import reverse_lazy
# Create your views here.

class ProductListView(ListView):
    model=Product
    template_name='List_product.html'
    context_object_name='product'

class ProductDetailView(DetailView):
    model=Product
    template_name='detail_product.html'
    context_object_name='product'


class ProductCreateView(CreateView):
    model=Product
    form_class = ProductForms
    template_name='Create_product.html'
    success_url=reverse_lazy('List')

class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForms
    template_name = 'Update_product.html'
    success_url = reverse_lazy('List')