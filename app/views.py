from django.shortcuts import render,redirect
from django.http import HttpResponse,HttpResponseRedirect
from app.models import*
from app.forms import*
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import authenticate,login,logout
from django.urls import reverse
from django.contrib.auth.decorators import login_required
import random
import requests #--->pip install requests
# Create your views here.
def home(request):
    if request.session.get('username'):
        username=request.session['username']
        d={'username':username}
        return render(request,'home.html',d)
    return render(request,'home.html')

def registration(request):
    uf=UserMF()
    pf=ProfileMF()
    d={'uf':uf,'pf':pf}

    if request.method=='POST' and request.FILES:
        UFD=UserMF(request.POST)
        PFD=ProfileMF(request.POST,request.FILES)
        if UFD.is_valid() and PFD.is_valid():
            UFO=UFD.save(commit=False)
            password=UFD.cleaned_data['password']
            UFO.set_password(password)
            UFO.save()

            PFO=PFD.save(commit=False)
            PFO.profile_user=UFO
            PFO.save()

            return HttpResponse('registration is succeffull')
        else:
            return HttpResponse('Invalid data')

    return render(request,'registration.html',d)

def user_login(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']

        AUO=authenticate(username=username,password=password)
        print(AUO)
        if AUO:
           if AUO.is_active:
               login(request,AUO)
               request.session['username']=username
               print(request.session['username'])
               return  HttpResponseRedirect(reverse('home'))
           else:
             return HttpResponse('Your account is not active')
        else:
           return HttpResponse('Invalid username and  password (or) Inavlid credentials')       
    return render(request,'user_login.html')

@login_required
def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('home'))

@login_required
def profile_display(request):
    username=request.session.get('username')
    UO=User.objects.get(username=username)
    PO=Profile.objects.get(profile_user=UO)
    d={'UO':UO,'PO':PO}
    return render(request,'profile_display.html',d)

@login_required
def change_password(request):
    if request.method=='POST':
        new_password=request.POST['new_password']
        username=request.session.get('username')

        UO=User.objects.get(username=username)
        UO.set_password(new_password)
        UO.save()
        return HttpResponse("Password will be changed successfully")
    return render(request,'change_password.html')

def forget_password_otp(request):

    if request.method=='POST':
        username=request.POST['username']
        LUO=User.objects.filter(username=username)
        if LUO:
           UO=LUO[0]
           otp=random.randint(1000,9999)
           request.session['otp']=str(otp)
           request.session['reset_user'] = UO.username

           send_mail(
                    '🌦️ SkyCast Weather — Password Reset OTP',
                            f"""Hello {UO.username}, 👋

                        We received a request to reset the password 🔑 for your SkyCast Weather account.

                        🔹 Your One-Time Password (OTP) is: {otp}

                        ✅ Please enter this code in the app to complete your password reset.  
                        ⏳ This OTP is valid for a short time only.  
                        🔒 For your safety, do not share it with anyone.

                        ⚠️ If you did not request this change, you can safely ignore this email — your account remains secure.

                        Stay safe,  
                        💼 SkyCast Weather Support Team
                        """,
                        settings.EMAIL_HOST_USER,
                        [UO.email],
                        fail_silently=False
                    )

           return redirect('verify_otp')
        else:
            return HttpResponse('Given User Not Available') 
        
    return render(request,'forget_password_otp.html')

def verify_otp(request):
    if request.method=='POST':
        user_otp = request.POST['otp']
        new_password = request.POST['set_password']
        session_otp = request.session.get('otp')
        username = request.session.get('reset_user')
        if session_otp==user_otp and username:
            VUO=User.objects.get(username=username)
            VUO.set_password(new_password)
            VUO.save()
            # Clear session data
            del request.session['otp']
            del request.session['reset_user']
            return HttpResponse('Your password has been set successfully.')
        else:
            return HttpResponse('Invalid OTP.')
    return render(request,'verify_otp.html')

@login_required
def search(request):
    context = {}   # ✅ always initialize context dictionary

    if request.method == 'POST':
        city_name = request.POST.get('city')
        api_key = 'ea6c266eb456c79df05a8443800e022d'
        url = f'http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric'
        response = requests.get(url)
        weather_data = response.json()
        print(weather_data)  # for debugging

        if weather_data.get('cod') == 200:  # ✅ valid response
            temperature = weather_data['main']['temp']
            humidity = weather_data['main']['humidity']
            feels_like = weather_data['main']['feels_like']
            speed = weather_data['wind']['speed']

            username = request.session.get('username')
            user = User.objects.get(username=username)

            obj, created = WeatherData.objects.get_or_create(
                username=user,
                city=city_name,
                defaults={
                    'temperature': temperature,
                    'humidity': humidity,
                    'weather': feels_like,
                    'speed': speed
                }
            )

            if not created:  # if record exists, update it
                obj.temperature = temperature
                obj.humidity = humidity
                obj.weather = feels_like
                obj.speed = speed
                obj.save()

            context['obj'] = obj
        else:
            context['error'] = f"City '{city_name}' not found!"

    return render(request, 'search.html', context)


@login_required
def user_history(request):
    username=request.session['username']
    UO=User.objects.get(username=username)
    LWO=WeatherData.objects.filter(username=UO)

    d={'LWO':LWO}
    return render(request,'user_history.html',d)

def all_history(request):
    LWO=WeatherData.objects.all()
    d={'LWO':LWO}
    return render(request,'user_history.html',d)
