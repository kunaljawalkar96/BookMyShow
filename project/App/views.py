from django.shortcuts import render,redirect,get_object_or_404
from .models import Data,Movies,Movie_cart
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth import decorators 
from django.contrib.auth.decorators import login_required

# Create your views here.


def home(request):
    data=Data.objects.all()
    return render(request,'home.html',{'data':data})

def login_user (request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        if not User.objects.filter(email=email).exists():
            messages.error(request,'User does not exists ')
            return redirect('login')
        
        user=authenticate(username=email,password=password)

        if user is None:
            messages.error(request,'Invalid password')
            return redirect('login')
        
        login(request,user)
        return redirect('home')
        
    return render(request,'login.html')



def logout_user(request):
    logout(request)
    return redirect('login')

def register(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        password=request.POST.get('password')

        if User.objects.filter(email=email).exists():
            return render(request,'register.html',{'error':'email already exists'})

        user=User.objects.create_user(
            username=email,
            email=email,
            password=password,
            
        )
        Data.objects.create(
            user=user,
            name=name,
            email=email,
            phone=phone

        )
        return redirect('login')
        
    return render(request,'register.html')

# only home page function

def movies(request):
    movies = Movies.objects.all()

    if request.GET.get('search'):
        movies = movies.filter(Name__icontains=request.GET.get('search'))

    return render(request, 'home.html', {'movies': movies})

@login_required(login_url='login')
def movies_detail(request,id):
        movies=get_object_or_404(Movies,id=id)
        return render(request,'movie_detail.html',{'movies':movies})

@login_required(login_url='login')
def book_movies(request, id):
    user = request.user
    movie = Movies.objects.get(id=id)


    # Check if already in cart
    movie_cart = Movie_cart.objects.filter(user=user, movies=movie).first()

    if movie_cart:
        movie_cart.person_quantity += 1
        movie_cart.save()
    else:
        Movie_cart.objects.create(
            user=user,
            movies=movie,
            person_quantity=1
        )

    return redirect('cart')

def book_movies_view(request):
    

    user= request.user
    movies_cart=Movie_cart.objects.filter(user=user)

    total=0

    for item in movies_cart:
        total +=item.movies.Price * item.person_quantity

    return render(request,'cart.html',{'movies_cart':movies_cart,'total':total})


@login_required(login_url='login')
def remove_booking(request, booking_id):
    user = request.user
    remove_movie_cart = Movie_cart.objects.get(id=booking_id, user=user)
    remove_movie_cart.delete()
    return redirect('cart')


