from django.urls import path
#importing views from current directory
from .views import * #importing all the views from views.py file
urlpatterns = [
    path('home/', home,),
    # path('contact/', contact, name='contact'),
    # path('about/', about, name='about'),
    path('base/', base, name='base'),
]