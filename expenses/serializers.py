from rest_framework import serializers
from .models import Expense

from expense_tracker.models import userAcc

class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = '__all__'
        read_only_fields = ['user']
        
    def create(self, validated_data):
        newExpense = Expense.objects.create(
            user=validated_data['user'],
            title = validated_data['title'],
            expense = validated_data['expense']
        )
        
        # Updating total
        account = userAcc.objects.get(user=userAcc)
        account.total_expense += newExpense.expense
        account.total -= newExpense.expense
        account.save()
        
        return newExpense