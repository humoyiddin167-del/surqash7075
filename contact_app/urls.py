from django.urls import path
# from .views import ContactCreateApiView, ContactListApiView, ContactRetrieveApiView, ContactDeleteApiView, ContactUpdateApiView, ContactMixedApiView
from .views import ContactList, ContactCreate, ContactUpdate, ContactDelete, ContactRetrieve, ContactMixed

urlpatterns = [
    path('contacts/', ContactList.as_view(), name='contact_list'),
    path('contacts/create/', ContactCreate.as_view(), name = 'contact_create'),
    path('contacts/update/<int:pk>/', ContactUpdate.as_view(), name = 'contact_update'),
    path('contacts/delete/<int:pk>/', ContactDelete.as_view(), name = 'contact_delete'),
    path('contacts/<int:pk>/', ContactRetrieve.as_view(), name = 'contact_detail'),
    path('contacts/mixed/<int:pk>/', ContactMixed.as_view())
]
