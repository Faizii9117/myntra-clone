from django.urls import path
from . import views

urlpatterns = [
    path('index',views.dress),
    path('kurtas',views.kurtas),
    path('leggines',views.leggines),
    path('skirts',views.skirts),
    path('dupatta',views.dupatta),
    path('sarees',views.sarees),
    path('ethnic',views.ethnic),
]
