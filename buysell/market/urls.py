from django.urls import path
from .views import add_item, buy_items,home

urlpatterns = [
    path('', home, name='home'), 
    path('sell/', add_item, name='sell'),
    path('buy/', buy_items, name='buy'),
]
