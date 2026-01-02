from django.urls import path
from .views import watch_list, watch_detail, login_view, register_view
from .views import get_cart, add_to_cart


urlpatterns = [
    path("watches/", watch_list, name="watch-list"),          
    path("<int:id>/", watch_detail, name="watch-detail"),  
    path("login/", login_view),
     path("register/", register_view),
    path("cart/", get_cart),
    path("cart/add/", add_to_cart),
]

