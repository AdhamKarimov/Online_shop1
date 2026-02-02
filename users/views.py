from django.shortcuts import render,redirect
from django.views import View
from django.contrib.auth import authenticate,login,logout
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone

from .utils import generate_code
from .models import User, Emailcode
from . import models
# Create your views here.

class WishListView(View):
    def get(self, request):
        products = models.Product.objects.all()
        return render(request, 'blank.html', {'products': products})

class CheckoutView(View):
    def get(self, request):
        users = models.User.objects.all()
        return render(request, 'checkout.html', {'users': users})


class BoshSahifa(View):
    def get(self,request):
        return render(request,'register.html')

class RegisterView(View):
    def get(self,request):
        return render(request,'register.html')
    def post(self,request):
        username = request.POST['username']
        email = request.POST['email']
        phone = request.POST['phone']
        password = request.POST['password']
        confirmpassword = request.POST['confirmpassword']
        if User.objects.filter(username=username).exists():
            return render(request,'register.html',{
                "error":"Bu user band"
            })

        if password != confirmpassword:
            return render(request,'register.html',{
                "error":"Passwordlar mos emas"
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            phone=phone,
            password=password,
            is_active=False,
        )

        code = generate_code()

        send_mail(
            'Roʻyxatdan oʻtish kodi',
            f'Sizning kodingiz: {code}',
            settings.DEFAULT_FROM_EMAIL,
            [email],
            fail_silently=False,
        )

        otp = Emailcode.objects.create(user=user,code=code)
        otp.save()
        request.session['user_id'] = user.id
        return redirect('verify')



class VerifyView(View):
    def get(self,request):
        return render(request,'verify.html')


    def post(self,request):
        code = request.POST['reg_code']
        user_id = request.session.get('user_id')
        email_cod = Emailcode.objects.filter(code=code , user_id=user_id , is_activated=False).last()
        if not email_cod:
            return render(request, 'verify.html', {"error": "Tasdiqlash kodi noto'g'ri yoki allaqachon ishlatilgan"})
        if email_cod.code != code:
            return render(request,'verify.html',{"error":"Tasdiqlash kodi noto'g'ri"})

        time = timezone.now()
        if time > email_cod.expires_at:
            return render(request,'verify.html',{
                "error":"Tadiqlash kodi mudati tugadi"
            })
        email_cod.is_activated = True
        email_cod.save()

        user=User.objects.get(id=user_id)
        user.is_active = True
        user.save()
        request.session.pop('user_id', None)
        return redirect( 'login')


class LoginView(View):
    def get(self,request):
        return render(request,'login.html')
    def post(self,request):
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username,password=password)
        if user is  None:
            return render(request, 'login.html', {
                "error": "username yoki password xato "
            })

        login(request, user)
        return redirect('/index')

def logout_out(request):
    logout(request)
    return redirect('boshsahifa')