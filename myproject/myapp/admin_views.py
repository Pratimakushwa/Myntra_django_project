# admin_views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Order, Registration, Query
from .models import Product, Collection
from .models import Product
from myapp.models import Order,OrderItem

def admin_orders(request):
    # Fetch all orders
    orders = Order.objects.all().prefetch_related('items')  # items is related_name in OrderItem
    for order in orders:
        total = sum(item.product.price * item.quantity for item in order.items.all())
        order.total_price = total  # temporary attribute for template

    return render(request, 'admin/orders.html', {'orders': orders})

# Cancel order view
def admin_cancel_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    # Status update karo
    order.status = 'Cancelled'
    order.save()

    return redirect('admin_orders')

def admin_view_order(request, order_id):
    # Order aur items fetch karo
    order = Order.objects.get(id=order_id)
    items = order.items.all()  # agar related_name='items'

    # Har item ka total aur grand total calculate karo
    grand_total = 0
    for item in items:
        item.total = item.product.price * item.quantity
        grand_total += item.total

    order.total_price = grand_total

    return render(request, 'admin/view_order.html', {
        'order': order,
        'items': items,
    })



def admin_logout(request):
    # Remove admin session
    request.session.pop('user_id', None)
    request.session.pop('is_admin', None)
    return redirect('admin_login')  # Redirect to admin login page

from myapp.models import Product, Collection

def admin_add_product(request):
    collections = Collection.objects.all()  # fetch collections for dropdown

    if request.method == 'POST':
        title = request.POST.get('title')
        price = request.POST.get('price')
        image_url = request.POST.get('image_url')
        collection_id = request.POST.get('collection')

        if title and price and collection_id:
            collection = Collection.objects.get(id=collection_id)
            Product.objects.create(
                title=title,
                price=price,
                image_url=image_url,
                collection=collection
            )
            return redirect('admin_products')

    return render(request, 'admin/add_product.html', {'collections': collections})



def admin_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # Simple check: sirf ye email admin ke liye
        if email == "admin@example.com" and password == "77":
            request.session['user_id'] = 1  # dummy id
            request.session['is_admin'] = True
            return redirect('admin_dashboard')
        else:
            error = "Invalid credentials or not an admin"
            return render(request, 'admin/admin_login.html', {'error': error})

    return render(request, 'admin/admin_login.html')


# Dashboard
def admin_dashboard(request):
    total_users = Registration.objects.count()
    total_products = Product.objects.count()
    total_orders = Order.objects.count()
    total_queries = Query.objects.count()
    return render(request, 'admin/dashboard.html', {
        'total_users': total_users,
        'total_products': total_products,
        'total_orders': total_orders,
        'total_queries': total_queries,
    })

# Products listdef admin_products(request):


def admin_products(request):
    products = Product.objects.all()  # fetch all products
    return render(request, 'admin/products.html', {'products': products})



#

# Users
def admin_users(request):
    users = Registration.objects.all()
    return render(request, 'admin/users.html', {'users': users})



def admin_edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    collections = Collection.objects.all()
    
    if request.method == 'POST':
        product.title = request.POST.get('title')
        product.price = request.POST.get('price')
        product.image_url = request.POST.get('image_url')
        collection_id = request.POST.get('collection')
        product.collection = Collection.objects.get(id=collection_id)
        product.save()
        return redirect('admin_products')
    
    return render(request, 'admin/edit_product.html', {'product': product, 'collections': collections})

# Delete Product
def admin_delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    return redirect('admin_products')

def user_view_order(request, order_id):
    order = Order.objects.get(id=order_id, user=request.user)
    items = order.items.all()

    return render(request, 'user/view_order.html', {
        'order': order,
        'items': items
    })
def user_cancel_order(request, order_id):
    order = Order.objects.get(id=order_id, user=request.user)

    if order.status != 'Cancelled':
        order.status = 'Cancelled'
        order.save()

    return redirect('user_orders')

# Queries list
def admin_queries(request):
    queries = Query.objects.all()
    return render(request, 'admin/queries.html', {'queries': queries})

# View single query
def admin_view_query(request, query_id):
    query = get_object_or_404(Query, id=query_id)
    return render(request, 'admin/view_query.html', {'query': query})

# Delete query
def admin_delete_query(request, query_id):
    query = get_object_or_404(Query, id=query_id)
    query.delete()
    return redirect('admin_queries')
