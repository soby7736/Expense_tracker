from django.shortcuts import render,redirect

from django.views.generic import View

from user_app.forms import UserReg

from user_app.models import *

from expense_app.models import *

from django.contrib.auth import authenticate,login,logout
# Create your views here.

class RegisterView(View):
    
    def get(self,request):
        
        form = UserReg()
        
        return render(request,'signup.html',{"form":form})
    
    def post(self,request):
        
        username = request.POST.get('username')
        
        first_name = request.POST.get('first_name')
        
        last_name = request.POST.get('last_name')
        
        password = request.POST.get('password')
        
        email = request.POST.get('email')
        
        User.objects.create_user( username = username,
                                 first_name = first_name,
                                 last_name = last_name,
                                 password = password,
                                 email = email)
        
        form = UserReg()
        
        # return render(request,'signup.html',{"form":form})
        return redirect("signin")
    
class Signin(View):
    
    def get(self,request):
        
        return render(request,'signin.html')
    
    def post(self,request):
        
        username = request.POST.get('username')
        
        password = request.POST.get('password')
        
        user = authenticate(request,username = username,password = password)
        
        if user:
            
            login(request,user)
            
            return redirect("home")
        
        # return render(request,"signin.html")
        return redirect("signin ")
        
        
class LogoutView(View):
    
    def get(self,request):
        
        logout(request)
        
        return redirect("home")
    
class BaseView(View):
    
    def get(self,request):
        
        # used to check user is signed in or not
        if request.user.is_authenticated:
        
            expenses = Expense.objects.filter(user = request.user)
        
            total_expense = sum(i.amount for i in expenses)
 
            return render(request,"home.html",{"expenses":expenses,"total_expense":total_expense})
        return render(request,"home.html")