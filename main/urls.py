from django.urls import path
from .views import *
urlpatterns = [
    path('', list_doctor, name='list_doctor'),
    path('list-depart', list_depart, name='list_depart'),
    path('create-depart', create_depart, name='create_depart'),
    path('delete-depart/<int:pk>', delete_depart, name='delete_depart'),
    path('depart/<int:pk>',detail_depart,name='detail_depart'),
    path('create-doctor',create_doctor,name='create_doctor'),
    path('update-doctor/<int:pk>',update_doctor,name='update_doctor'),
    path('delete-doctor/<int:pk>',delete_doctor,name='delete_doctor'),
    path('list-apoint',list_apoint,name='list_apoint'),
    path('create-apoint/<int:pk>',create_apoint,name='create_apoint'),
    path('cancel-apoint/<int:pk>',cancel_apoint,name='cancel_apoint'),
]
