from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("fuels/", views.fuels, name="fuels"),
    path("fuels/<int:fuel_id>/", views.fuel_detail, name="fuel_detail"),
    path("fuels/<int:fuel_id>/issue/", views.issue_fuel, name="issue_fuel"),
    path("fuel-types/", views.fuel_types, name="fuel_types"),
    path("issues/", views.issues, name="issues"),
]
