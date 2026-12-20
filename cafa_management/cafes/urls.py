
from django.urls import path

from .views import (
    cafe_create,
    category_create,
    CafeListView,
    CafeDetailView
)


urlpatterns = [

    path('', CafeListView.as_view(), name='cafe_list'),

    path('add/', cafe_create, name='cafe_add'),

    path(
        'category/add/',
        category_create,
        name='category_add'
    ),

    path(
        '<int:pk>/',
        CafeDetailView.as_view(),
        name='cafe_detail'
    ),

]
