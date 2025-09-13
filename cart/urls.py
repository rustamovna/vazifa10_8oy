from django.urls import path
from .views import CartView, AddToCartView, RemoveFromCartView, UpdateCartItemView

urlpatterns = [
    path('', CartView.as_view(), name='cart-detail'),
    path('add/', AddToCartView.as_view(), name='cart-add'),
    path('remove/<int:pk>/', RemoveFromCartView.as_view(), name='cart-remove'),
    path('update/<int:pk>/', UpdateCartItemView.as_view(), name='cart-update'),
]
