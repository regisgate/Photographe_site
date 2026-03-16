from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("portfolio/", views.portfolio, name="portfolio"),
    path("portfolio/<slug:slug>/", views.portfolio_category, name="portfolio_category"),
    path("prestation/", views.prestation, name="prestation"),
    path("a-propos/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
]
