from django.shortcuts import render, get_object_or_404
from .models import Contact
from .serializers import ContactSerializer
from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, RetrieveAPIView, DestroyAPIView, RetrieveUpdateDestroyAPIView
# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response

class ContactList(APIView):
    def get(self, request):
        try:
            contacts = Contact.objects.all()
            serializer = ContactSerializer(contacts, many=True)
            return Response(serializer.data)
        except:
            return Response({"status":"Something went wrong!"})
        
class ContactCreate(APIView):
    def post(self, request):
        malumotlar = request.data
        serializer = ContactSerializer(data=malumotlar)
        if serializer.is_valid():
            serializer.save()
            info = {
                "status":"User added succesfully",
                "":serializer.data
            }
            return Response(info)
        else:
            return Response({"status":"Something went wrong!"})
class ContactUpdate(APIView):
    def put(self, request, pk):
        try:
            contact = Contact.objects.get(pk=pk)
            serializer = ContactSerializer(contact, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response({"status":"serializer is not available"})
        except:
            return Response({"status":"Bunday ID-li kontakt mavjud emas"})
    def patch(self, request, pk):
        try:
            contact = Contact.objects.get(pk=pk)
            serializer = ContactSerializer(contact, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response({"status":"serializer is not available"})
        except:
            return Response({"status":"Bunday ID-li kontakt mavjud emas"})
        
class ContactDelete(APIView):
    def delete(self, request, pk):
        contact = get_object_or_404(Contact, pk=pk)
        contact.delete()
        return Response({"status": "Contact deleted successfully"})

class ContactRetrieve(APIView):
    def get(self, request, pk):
        contact_detail = get_object_or_404(Contact, pk=pk)
        serializer = ContactSerializer(contact_detail)
        return Response(serializer.data)

class ContactMixed(APIView):
    def get(self, request, pk):
        contact_detail = get_object_or_404(Contact, pk=pk)
        serializer = ContactSerializer(contact_detail)
        return Response(serializer.data)
    def delete(self, request, pk):
        contact = get_object_or_404(Contact, pk=pk)
        contact.delete()
        return Response({"status": "Contact deleted successfully"})
    
    def put(self, request, pk):
        try:
            contact = Contact.objects.get(pk=pk)
            serializer = ContactSerializer(contact, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response({"status":"serializer is not available"})
        except:
            return Response({"status":"Bunday ID-li kontakt mavjud emas"})
        
    def patch(self, request, pk):
        try:
            contact = Contact.objects.get(pk=pk)
            serializer = ContactSerializer(contact, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response({"status":"serializer is not available"})
        except:
            return Response({"status":"Bunday ID-li kontakt mavjud emas"})
# class ContactListApiView(ListAPIView):
#     """READ of CRUD"""
#     queryset = Contact.objects.all()
#     serializer_class = ContactSerializer

# class ContactCreateApiView(CreateAPIView):
#     """CREATE of CRUD"""
#     queryset = Contact.objects.all()
#     serializer_class = ContactSerializer

# class ContactUpdateApiView(UpdateAPIView):
#     """UPDATE of CRUD"""
#     queryset = Contact.objects.all()
#     serializer_class = ContactSerializer

# class ContactDeleteApiView(DestroyAPIView):
#     """DELETE of CRUD"""
#     queryset = Contact.objects.all()
#     serializer_class = ContactSerializer

# class ContactRetrieveApiView(RetrieveAPIView):
#     """DETAIL of CRUD"""
#     queryset = Contact.objects.all()
#     serializer_class = ContactSerializer

# class ContactMixedApiView(RetrieveUpdateDestroyAPIView):
#     queryset = Contact.objects.all()
#     serializer_class = ContactSerializer