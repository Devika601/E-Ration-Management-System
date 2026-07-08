from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, OrderForm
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import User
from .models import Profile, Stock, Order
from django.contrib.auth import logout

def home(request):
    return render(request, 'home.html')

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})

@login_required
def dashboard(request):
    stocks = Stock.objects.all()
    orders = Order.objects.filter(user=request.user)
    profile = Profile.objects.filter(user=request.user).first()

    return render(request, 'dashboard.html', {
        'stocks': stocks,
        'orders': orders,
        'profile': profile,
    })

@login_required
def place_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.save()
            return redirect('dashboard')
    else:
        form = OrderForm()

    return render(request, 'order.html', {'form': form})
def is_admin(user):
    return user.is_superuser

@user_passes_test(is_admin)
def admin_dashboard(request):
    context = {
        'users': User.objects.count(),
        'stocks': Stock.objects.count(),
        'orders': Order.objects.count(),
        'pending': Order.objects.filter(status='Pending').count(),
    }
    return render(request, 'admin_dashboard.html', context)


@user_passes_test(is_admin)
def add_stock(request):
    if request.method == 'POST':
        item = request.POST['item_name']
        qty = request.POST['quantity']
        price = request.POST['price']

        Stock.objects.create(
            item_name=item,
            quantity=qty,
            price=price
        )
        return redirect('admin_dashboard')

    return render(request, 'add_stock.html')


@user_passes_test(is_admin)
def edit_stock(request, id):
    stock = get_object_or_404(Stock, id=id)

    if request.method == 'POST':
        stock.item_name = request.POST['item_name']
        stock.quantity = request.POST['quantity']
        stock.price = request.POST['price']
        stock.save()

        return redirect('admin_dashboard')

    return render(request, 'edit_stock.html', {'stock': stock})


@user_passes_test(is_admin)
def delete_stock(request, id):
    stock = get_object_or_404(Stock, id=id)
    stock.delete()

    return redirect('admin_dashboard')
@user_passes_test(is_admin)
def stock_list(request):
    search = request.GET.get('search')

    if search:
        stocks = Stock.objects.filter(item_name__icontains=search)
    else:
        stocks = Stock.objects.all()

    return render(request, 'stock_list.html', {
        'stocks': stocks
    })
@user_passes_test(is_admin)
def order_list(request):
    status = request.GET.get('status')

    if status:
        orders = Order.objects.filter(status=status)
    else:
        orders = Order.objects.all()

    return render(request, 'order_list.html', {
        'orders': orders
    })

@user_passes_test(is_admin)
def approve_order(request, id):
    order = get_object_or_404(Order, id=id)
    order.status = "Approved"
    order.save()
    return redirect('order_list')


@user_passes_test(is_admin)
def reject_order(request, id):
    order = get_object_or_404(Order, id=id)
    order.status = "Rejected"
    order.save()
    return redirect('order_list')

@login_required
def receipt(request, id):
    order = get_object_or_404(Order, id=id, user=request.user)

    total = order.quantity * order.stock.price

    return render(request, 'receipt.html', {
        'order': order,
        'total': total
    })
@login_required
def profile(request):
    profile = Profile.objects.filter(user=request.user).first()

    return render(request, 'profile.html', {
        'profile': profile
    })

@login_required
def reports(request):
    total_stock = Stock.objects.count()
    total_orders = Order.objects.count()
    pending_orders = Order.objects.filter(status="Pending").count()
    approved_orders = Order.objects.filter(status="Approved").count()
    rejected_orders = Order.objects.filter(status="Rejected").count()

    return render(request, 'reports.html', {
        'total_stock': total_stock,
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'approved_orders': approved_orders,
        'rejected_orders': rejected_orders,
    })
    
def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')

def logout_user(request):
    logout(request)
    return redirect('home')