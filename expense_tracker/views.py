from django.shortcuts import get_object_or_404, render
from django.contrib.auth.models import User

from .serializers import RegisterSerializer
from rest_framework.views import APIView
from rest_framework.response import Response


from rest_framework.permissions import IsAuthenticated

# Create your views here.

total_value = 0

class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data = request.data)
        
        if serializer.is_valid():
            serializer.save()
            
            return Response({"message": "User created successfully"}, status=201)
        
        return Response(serializer.errors, status=400)
    
    
class ProfileView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        return Response({
            "Username": request.user.username,
            "email": request.user.email
        })
        
