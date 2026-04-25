from django.shortcuts import render, redirect
from .models import *
from .forms import *
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
# Create your views here.
def Dashboard(request):
    fields = Field.objects.all()
    total_fields = fields.count()

    harvested = fields.filter(stage='harvested').count()
    risk = fields.filter(status='risk').count()
    ready = fields.filter(stage='ready').count()
    


    context = {'fields' : fields,
               'total_fields':total_fields,
               'harvested': harvested,
               'ready': ready,
               'risk': risk}
    return render(request, 'shamba/dash.html', context)


def Login(request):
    form = CreateuserForm()
    if request.method == 'POST':
        username = request.POST.get('name')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Username or Password is incorrect')

    return render(request, 'shamba/login.html', {'form': form})


def LogoutPage(request):
    logout(request)
    return redirect('login')


def Signup(request):
    form = CreateuserForm()

    if request.method == 'POST':
        form = CreateuserForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created for ' + user.username)
            return redirect('login')

    return render(request, 'shamba/signup.html', {'form': form})



def Fields(request):


    context = {}
    return render(request, 'shamba/field.html', context)


# def (request):

#     form = FieldForm()
#     if request.method == 'POST':
#         form = FieldForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('inventory')

#     context = {'form': form}
#     return render(request, 'shamba/fieldadj.html', context)

def FieldAdjustment(request, pk):
    field = Field.objects.get(id=pk)
    form = FieldForm(instance=field)
    if request.method == 'POST':
        form = FieldForm(request.POST, instance=field)
        if form.is_valid():
            form.save()
            return redirect('/')

    context = {'form': form}
    return render(request, 'shamba/fieldadj.html', context)

def updateField(request, pk):
    field = Field.objects.get(id=pk)
    form = FieldForm(instance=field)
    if request.method == 'POST':
        form = FieldForm(request.POST, instance=field)
        if form.is_valid():
            form.save()
            return redirect('/')

    context = {'form': form}
    return render(request, 'shamba/fieldform.html', context)


def createfield(request):
    
    form = FieldForm()

    if request.method == 'POST':
        form = FieldForm(request.POST)
        if form.is_valid():  # Check if the form is valid
            form.save()
            return redirect('/')

    context = {'form': form}
    return render(request, 'shamba/fieldform.html', context)











