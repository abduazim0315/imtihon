from django.urls import path
from . import views

urlpatterns = [
    path("" , views.HomeList.as_view(), name='home'),
    path("uy/<int:pk>/", views.UyDetail.as_view(), name='uy_detail'),
    path("uy/qoshish/", views.UyCreate.as_view(), name='uy_qoshish'),
    path("uy/<int:pk>/taxrirlash/", views.UyUpdate.as_view(), name="taxrirlash"),
    path("uy/<int:pk>/ochirish/", views.UyDelete.as_view(), name="ochirish")
]