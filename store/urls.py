from django.urls import path
from . import views

urlpatterns=[
    
    path('',views.register,name="register"),
    path('login/',views.login,name="login"),
    path('home/',views.home,name="home"),
    path('add/',views.create,name="create"),
    path('show/',views.show,name="show"),
    path('delete/<int:id>',views.delete,name="delete"),
    path('detail/<int:id>',views.detail,name="detail"),
    path('update/<int:id>',views.update,name="update"),
    path('category/add/', views.category_add, name='category_add'),
    path('category/show/', views.category_show, name='category_show'),
    path('category/update/<int:id>/', views.category_update, name='category_update'),
    path('category/delete/<int:id>/', views.category_delete, name='category_delete'),
    path('category/detail/<int:id>/', views.category_det, name='category_det'),
    path('logout/', views.log_out, name='logout'),
    path('cart/', views.cart_view, name='cart_view'),
    path('cart/add/<int:prod_id>/', views.add_cart, name='add_cart'),
    path('cart/decrease/<int:prod_id>/', views.decrease_cart, name='decrease_cart'),
    path('cart/remove/<int:prod_id>/', views.remove_cart, name='remove_cart'),
    
    ]