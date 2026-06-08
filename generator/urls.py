from django.urls import path
from .views import (
index,
download_xml,
login_view,
register_view,
logout_view
)

urlpatterns = [
path('', index, name='index'),
path('download/', download_xml, name='download_xml'),
path('login/', login_view, name='login'),
path('register/', register_view, name='register'),
path('logout/', logout_view, name='logout'),
]
