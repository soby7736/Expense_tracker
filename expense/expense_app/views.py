from django.shortcuts import render,redirect

from django.views.generic import View,UpdateView

from django.shortcuts import get_object_or_404

from expense_app.forms import ExpenseForm

from expense_app.models import *

from django.urls import *

from django.db.models import Q

# Create your views here.

# shift data

class Add_Expense_View(View):
    
    def get(self,request):

        form = ExpenseForm()
        
        return render(request,"expense_add.html",{"form":form})
    
    def post(self,request):
        
        print(request.POST)
        
        form = ExpenseForm(request.POST)
        
        if form.is_valid():
            
            print(form.cleaned_data)
            
            expense = form.save(commit=False)
            
            expense.user = request.user
            
            expense.save()
            
        return render(request,"expense_add.html",{"form":form})
    
# view data

class ExpenseListView(View):
    
    def get(self,request):
        
        expenses = Expense.objects.filter(user = request.user)
        
        return render(request,"expense_list.html",{"expense":expenses})
    
# update data

# class ExpenseUpdateView(View):
    
#     def get(self,request,**kwargs):
        
#         id = kwargs.get("pk")
        
#         expenses = Expense.objects.get(user = request.user, id = id)
        
#         form = ExpenseForm(instance=expenses)
        
#         return render(request,"expense_update.html",{"form":form})
    
class ExpenseUpdateView(UpdateView):
    
    model = Expense
    
    form_class = ExpenseForm
    
    template_name = "expense_update.html"
    
    success_url = reverse_lazy("home")
    
    def get_queryset(self):
        
        return Expense.objects.filter(user = self.request.user)
        
    
# delete data



class ExpenseDelete(View):
    
    def get(self,request,**kwargs):
        
        id = kwargs.get("pk")
        
        expense = get_object_or_404(Expense , id = id,user = request.user)
        
        expense.delete()
        
        return redirect("home")
    
# filter data
    
class SearchView(View):
    
    template_name = "expense_search.html"
     
    def get(self,request):
        
        query = request.GET.get("q")
        #  filtering all expenses of the logined user
        expenses = Expense.objects.filter(user = request.user)
        
        # filtering using the given query from the filtered expenses above
        
        if query:
            
           expenses = expenses.filter(Q(title__icontains = query) | Q(catogery__icontains = query))
        
        return render(request,self.template_name,{"expenses":expenses})