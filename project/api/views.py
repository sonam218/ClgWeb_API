from django.shortcuts import render
from django.http import JsonResponse
from .models import Contact
from .models import Admission
from .serializers import ContactSerializer
from .serializers import AdmissionSerializer
from rest_framework import generics


def Admission_list(request):
    admission = Admission.objects.all().values()
    return JsonResponse(list(admission), safe=False)

def Contact_list(request):
    contact = Contact.objects.all().values()
    return JsonResponse(list(contact), safe=False)

class AdmissionListCreateView(generics.ListCreateAPIView):
    queryset = Admission.objects.all()
    serializer_class = AdmissionSerializer

class Admission_detail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Admission.objects.all()
    serializer_class = AdmissionSerializer

class ContactListCreateView(generics.ListCreateAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

class Contact_detail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer