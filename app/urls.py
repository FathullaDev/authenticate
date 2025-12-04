from django.urls import path
from app.views import *
urlpatterns=[
    path('login/', login_view, name='login'),
    path('', home, name='home'),
    path('logout/', logout_view, name='logout'),
]