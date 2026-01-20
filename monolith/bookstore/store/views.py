from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from .models import Customer

# Đăng ký khách hàng
def register_view(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        password = make_password(request.POST['password'])

        Customer.objects.create(
            name=name,
            email=email,
            password=password
        )
        return redirect('store:login')  # 👈 sửa

    return render(request, 'store/register.html')  # 👈 sửa


# Đăng nhập khách hàng
def login_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        try:
            customer = Customer.objects.get(email=email)
            if check_password(password, customer.password):
                return redirect('store:login')  # tạm thời
            else:
                return render(
                    request,
                    'store/login.html',
                    {'error': 'Sai mật khẩu'}
                )
        except Customer.DoesNotExist:
            return render(
                request,
                'store/login.html',
                {'error': 'Email không tồn tại'}
            )

    return render(request, 'store/login.html')  # 👈 sửa
