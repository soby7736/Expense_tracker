from django import forms

from expense_app.models import *

class ExpenseForm(forms.ModelForm):
    
    class Meta:
        
        model = Expense
        
        fields =["catogery","title","amount","payment_date"]
        