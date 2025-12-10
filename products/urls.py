from django.urls import path
from .views import ProductListView,ProductDetailView, delete, ProductCreateView,ProductUpdateView

urlpatterns=[
    path('',ProductListView.as_view(),name='List'),
    path('detail/<int:pk>', ProductDetailView.as_view(), name='detail'),
    path('create/', ProductCreateView.as_view(), name='create'),
    path('update/<int:pk>', ProductUpdateView.as_view(), name='update'),
    path('product/<int:pk>/delete/', delete, name='delete')

]

