from .models import userAcc
from rest_framework import serializers

# from .models import Expense, Savings

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = userAcc
        fields = ['username', 'email', 'password']
        
    def create(self, validated_data):
        user = userAcc.objects.create_user(
            username= validated_data['username'],
            email= validated_data['email'],
            password= validated_data['password']
        )
        
        return user
    
        
# class SavingsSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Savings
#         fields = '__all__'
        
#     def create(self, validated_data):
#         newSaving = Savings.objects.create(
#             title = validated_data['title'],
#             saving = validated_data['saving']
#         )