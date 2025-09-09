from django.urls import path

from . import views

urlpatterns = [
    # path(''views.home,name='homepage',),
    path('',views.store,name='homepage'),
    path('signup/',views.signup,name='signup'),
    path('login/',views.login,name='login'),
    path('cart/',views.login,name='cart'),
    path('updatecart', views.updateCart)

    # path(''views.signup,name='signup',),
    # path(''views.login,name='login',),
]
