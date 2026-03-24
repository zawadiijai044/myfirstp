from django.urls import path
from . import views

urlpatterns=[
    path('',views.home,name='my_home'),
    path('aboutus/',views.aboutus,name='about_us'),
    path('services/',views.services,name='my_services'),
    path('contact/',views.contact,name='my_contact'),
    path('gallery/',views.gallery,name='my_gallery'),
]


