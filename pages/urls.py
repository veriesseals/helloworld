from django.urls import path
from .views import homePageView


# URL's
# -------------------------------------

urlpatterns = [
    path('', homePageView, name = 'home'),
]