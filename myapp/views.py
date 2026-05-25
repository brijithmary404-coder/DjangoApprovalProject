from django.shortcuts import render, redirect
from .models import Register
from django.core.mail import send_mail
import random


# HOME PAGE
def home(request):
    return render(request, 'home.html')


# REGISTER PAGE
def registerpage(request):

    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        Register.objects.create(
            username=username,
            email=email,
            password=password,
            approved=False
        )

        return render(request, 'register.html', {
    'message': 'Registered Successfully, Get Admin Approval'

        })

    return render(request, 'register.html')


# LOGIN PAGE
def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')
        otp = request.POST.get('otp')

        print(username)
        print(password)
        print(otp)

        user = Register.objects.filter(
            username=username,
            password=password,
            otp=otp,
            approved=True
        ).first()

        print(user)

        if user:

            request.session['user_id'] = user.id
            request.session['user_name'] = user.username

            return render(request, 'success.html')

        else:

            return render(request, 'login.html', {
                'error': 'Invalid Login, User not Register'
            })

    return render(request, 'login.html')


# ADMIN PAGE
def adminpage(request):

    users = Register.objects.all()

    return render(request, 'adminpage.html', {
        'users': users
    })


# APPROVE USER
def approve_user(request, id):

    user = Register.objects.get(id=id)

    otp = random.randint(1000, 9999)

    user.otp = str(otp)
    user.approved = True

    user.save()

    send_mail(
        'Your Login OTP',
        f'Your OTP is {otp}',
        'yourgmail@gmail.com',
        [user.email],
        fail_silently=False,
    )

    return redirect('adminpage')


# REJECT USER
def reject_user(request, id):

    user = Register.objects.get(id=id)

    user.delete()

    return redirect('adminpage')