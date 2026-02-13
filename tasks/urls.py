from django.urls import path
from . import views

urlpatterns = [
    path('lists/', views.lists),
    path('lists/<int:list_id>/', views.delete_list),
]
