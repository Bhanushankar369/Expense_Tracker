from django.shortcuts import render, get_object_or_404

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from django.contrib.auth.models import User

from .models import Expense

from .serializers import ExpenseSerializer



# Create your views here.
class ExpenseView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        expenses = Expense.objects.filter(user=request.user)
        
        serializer = ExpenseSerializer(expenses, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = ExpenseSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save(user=request.user)
            
            return Response({"message": "Expense Added"}, status=200)

        return Response({"message": "Error Occured"}, status=400)
    
    def patch(self, request, expense_id):
        expense = get_object_or_404(
            Expense,
            id=expense_id,
            user = request.user
        )
        
        
        serializer = ExpenseSerializer(expense, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            
            return Response({"message": "Task Updated Successfully."})
        
    def delete(self, request, expense_id):
        expense = get_object_or_404(
            Expense,
            id=expense_id,
            user=request.user
        )
        
        expense.delete()
        
        return Response({"message": "Task deleted successfully."})