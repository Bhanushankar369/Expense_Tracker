from django.urls import path

from .views import ExpenseView

urlpatterns = [
    path('addExpense/', ExpenseView.as_view()),
    path('getExpenses/', ExpenseView.as_view()),
    path('updateExpense/<int:expense_id>/', ExpenseView.as_view()),
    path('deleteExpense/<int:expense_id>/', ExpenseView.as_view())
]
