from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
import re
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
#import check_password
from django.contrib.auth.hashers import check_password
from . models import Employee


def home(request):
    context = {}
    return render(request, 'my_app/home.html', context)

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        firstName = request.POST.get('firstName')
        lastName = request.POST.get('lastName')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        pass1 = request.POST.get('pass1')
        pass2 = request.POST.get('pass2')
        terms = request.POST.get('terms')

        print(f"DEBUG: username={username}, email={email}, phone={phone}, terms={terms}")
        print(f"DEBUG: pass1={pass1}, pass2={pass2}")

        # 1. All fields required
        if not all([username, email, phone, terms, firstName, lastName]):
            print("DEBUG: Missing required field(s)")
            messages.error(request, 'All fields are required')
            return render(request, "my_app/register.html")

        # 2. Terms checkbox
        if not terms:
            print("DEBUG: Terms not accepted")
            messages.error(request, "You must agree to the terms")
            return render(request, "my_app/register.html")

        # 3. Username & Email uniqueness
        if User.objects.filter(username=username).exists():
            print("DEBUG: Username already exists")
            messages.error(request, "Username already exists. Try again.")
            return render(request, "my_app/register.html")

        if User.objects.filter(email=email).exists():
            print("DEBUG: Email already exists")
            messages.error(request, "Email already exists. Try again.")
            return render(request, "my_app/register.html")

        # 4. Password match
        if pass1 != pass2:
            print("DEBUG: Passwords do not match")
            messages.error(request, "Passwords do not match")
            return render(request, "my_app/register.html")

        # 5. Password strength checks
        if len(pass1) < 8:
            print("DEBUG: Password too short")
            messages.error(request, "Password should be more than 8 characters")
            return render(request, "my_app/register.html")

        if username.lower() in pass1.lower():
            print("DEBUG: Password contains username")
            messages.error(request, "Password should not contain the username")
            return render(request, "my_app/register.html")

        if not re.search(r'[A-Z]', pass1):
            print("DEBUG: No uppercase character in password")
            messages.error(request, "Password must contain at least one uppercase letter")
            return render(request, "my_app/register.html")

        if not re.search(r'[a-z]', pass1):
            print("DEBUG: No lowercase character in password")
            messages.error(request, "Password must contain at least one lowercase letter")
            return render(request, "my_app/register.html")

        if not re.search(r'[^\w]', pass1):
            print("DEBUG: No special character in password")
            messages.error(request, "Password must contain at least one special character")
            return render(request, "my_app/register.html")

        # 6. Everything OK - Create user
        #print("DEBUG: All validations passed. Creating user...")
        user = User.objects.create_user(username=username, email=email, password=pass1)
        user.first_name = firstName
        user.last_name = lastName
        user.save()

        messages.success(request, "User registered successfully")
        return redirect('loginpage')  # make sure 'login' URL name exists

    # GET request fallback
    return render(request, 'my_app/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password= request.POST.get('password')

        try:
            user = User.objects.get(username= username)
        except User.DoesNotExist:
            messages.error(request,"User doesnot exist")
            return render(request, 'my_app/login.html')
        
        #to check password

        if check_password(password,user.password):
            login(request,user)
            return redirect('home')
        else:
            messages.error(request," Sorry! Incorrect passsword")
    return render(request, 'my_app/login.html')


def logout_view(request):
    logout(request)
    return redirect('loginpage')


def dashboard(request):
    employee = Employee.objects.all()
    context = {'employee':employee}
    return render(request, 'my_app/dashboard.html',context)

def addcustomer(request):
    if request.method == 'POST':
       
        # retrieve the user data
        emply_roll = request.POST.get("roll")
        emply_name = request.POST.get("name")
        emply_email = request.POST.get("email")
        emply_address = request.POST.get("address")
        emply_phone = request.POST.get("phone")
        
        e= Employee()
        e.roll= emply_roll
        e.name = emply_name
        e.email = emply_email
        e.address = emply_address
        e.phone = emply_phone

        e.save()
        return redirect('dashboard')

  
    return render(request, 'my_app/addcustomer.html')

def deletecustomer(request,roll):
   
    e= Employee.objects.get(pk=roll)
    e.delete()
    return redirect('dashboard')

def updatecustomer(request,roll):
    customer = Employee.objects.get(pk=roll)
    context = {'customer':customer}
    return render(request,'my_app/updatecustomer.html',context)

def do_updatecustomer(request):
    # emply_roll = request.POST.get("roll")
    # emply_name = request.POST.get("name")
    # emply_email = request.POST.get("email")
    # emply_address = request.POST.get("address")
    # emply_phone = request.POST.get("phone")

    # customer = Employee.objects.get(pk=roll)
    # customer.emply_roll = emply_roll
    # customer.emply_name = emply_name
    # customer.emply_email = emply_email
    # customer.emply_address = emply_address
    # customer.emply_phone = emply_phone

    # customer.save()
    # return redirect("dashboard/")
    if request.method == "POST":
        roll = request.POST.get('roll')
        customer = Employee.objects.get(pk=roll)

        customer.name = request.POST.get("name")
        customer.email = request.POST.get("email")
        customer.address = request.POST.get("address")
        customer.phone = request.POST.get("phone")

        customer.save()
        return redirect("dashboard")
    else:
        return HttpResponse("Invalid request", status=400)
    

