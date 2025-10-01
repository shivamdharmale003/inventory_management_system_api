from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),

    path('create_product', views.create_product, name="create_product"),

    path('get_all_Products', views.get_all_products, name="get_all_products"),

    path('get_product_by_id/<int:id>', views.get_product_by_id, name="get_product_by_id"),

    path('full_update/<int:id>', views.full_update, name="full_update"),

    path('partial_update/<int:id>', views.partial_update, name="partial_update"),

    path('delete_product/<int:id>', views.delete_product, name="delete_product"),

    path('increase_stocks/<int:id>', views.increase_stocks, name="increase_stocks"),

    path('decrease_stock/<int:id>', views.decrease_stock, name="decrease_stock"),

    path('low_stocks', views.low_stocks, name="low_stocks"),
]