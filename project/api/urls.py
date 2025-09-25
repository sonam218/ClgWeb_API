from django.urls import path
from . import views

urlpatterns = [
    path('admission/', views.Admission_list, name='Admission_list'),
    path('contact/', views.Contact_list, name='Contact_list'),
    path('admission/create/', views.AdmissionListCreateView.as_view(), name='Admission_create'),
    path('contact/create/', views.ContactListCreateView.as_view(), name='Contact_create'),
    path('admission/<int:pk>/', views.Admission_detail.as_view(), name='Admission_detail'),
    path('contact/<int:pk>/', views.Contact_detail.as_view(), name='Contact_detail'),
]
