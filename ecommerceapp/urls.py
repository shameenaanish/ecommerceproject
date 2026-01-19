from django.urls import path
from . import views


urlpatterns = [
      path('home', views.homepage, name='homepage'), # type: ignore
      path('cart', views.cartpage, name='cartpage'),
      path('cart<str:cartid>', views.updateqtychange, name='updateqtychange'), # type: ignore
      path('checkoutpage', views.checkoutpage, name='checkoutpage'),  
      path('cart/total/', views.updatetotal_onchangeqty, name='updatetotal_onchangeqty'),
          
]