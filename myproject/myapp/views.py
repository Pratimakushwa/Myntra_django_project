from django.shortcuts import render, redirect, get_object_or_404
from .models import Registration, Product, Cart, Query, Collection, Review, Wishlist, Order, OrderItem
from django.db import models
from django.db.models import Q
import json
from django.http import JsonResponse
from django.utils import timezone

# import razorpay
# try:
#     import razorpay
# except ImportError:
#     razorpay = None



# ---------------- LANDING & BASE ----------------

def landing(request):
    return render(request, 'landing.html')

def base(request):
    return render(request, 'base.html')


# ---------------- AUTHENTICATION ----------------

# def login_view(request):
#     if request.method == 'POST':
#         email = request.POST.get('email')
#         password = request.POST.get('password')

#         try:
#             user = Registration.objects.get(email=email, password=password)
#             request.session['user_id'] = user.id
#             print("DEBUG: Login successful, user_id =", user.id)  # ✅ check
#             return redirect('profile')  # profile page pe redirect karo
#         except Registration.DoesNotExist:
#             print("DEBUG: Login failed")
#             return render(request, 'login.html', {'y': 'Invalid email or password'})

#     return render(request, 'login.html')
def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        # filter() use karo instead of get()
        user = Registration.objects.filter(email=email, password=password).first()

        if user:
            # user found → login success
            request.session['user_id'] = user.id
            return redirect('profile')
        else:
            # user not found → show error
            return render(request, 'login.html', {'y': 'Invalid email or password'})

    # GET request → show login page
    return render(request, 'login.html')




def register_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')
        contact = request.POST.get('contact')
        details = request.POST.get('details')
        gender = request.POST.get('gender')
        qualification_list = request.POST.getlist('qualification')
        qualification = ", ".join(qualification_list)
        education = request.POST.get('education')
        # video = request.FILES.get('video')
        # audio = request.FILES.get('audio')
        # profile_pic = request.FILES.get('profile_pic')
        # document = request.FILES.get('document')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirmpassword')

        # Check if user exists
        if Registration.objects.filter(email=email).exists():
            return render(request, 'register.html', {'msg': 'User already exists'})

        if password != confirm_password:
            return render(request, 'register.html', {'msg': 'Passwords do not match'})

        # Create new user
        Registration.objects.create(
            name=name,
            age=int(age),
            email=email,
            contact=contact,
            details=details,
            gender=gender,
            qualification=qualification,
            education=education,
            # video=video,
            # audio=audio,
            # profile_pic=profile_pic,
            # document=document,
            password=password
        )

        return render(request, 'login.html', {'y': 'Registration successful'})

    return render(request, 'register.html')


def logout_view(request):
    request.session.flush()
    return redirect('login')


# ---------------- DASHBOARD / PROFILE ----------------

def dashboard(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = get_object_or_404(Registration, id=user_id)
    return render(request, 'dashboard.html', {'userdata': user})


def profile(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = get_object_or_404(Registration, id=user_id)
    return render(request, 'profile.html', {'userdata': user})


# ---------------- CATEGORY SECTIONS ----------------

def men_section(request):
    collections = Collection.objects.all()  # sab collections for men page
    return render(request, "men.html", {"collections": collections})


def men_collection_products(request, slug):
    collection = Collection.objects.get(slug=slug)
    products = Product.objects.filter(collection=collection)
    wishlist_product_ids = get_wishlist_ids(request)

    return render(request, "myapp/men_products.html", {
        "collection": collection,
        "products": products,
        "wishlist_product_ids": wishlist_product_ids
    })



 

def men_product_detail(request, pk):
    product = Product.objects.get(pk=pk)
    images = product.images.all()
    return render(request, "men_product_detail.html", {
        "product": product,
        "images": images
    })

def women_section(request):
    products = Product.objects.filter(collection__name='Women')
    return render(request, 'women.html', {'products': products})

def women_collection_products(request, slug):
    collection = get_object_or_404(Collection, slug=slug)
    products = Product.objects.filter(collection=collection)
    wishlist_product_ids = get_wishlist_ids(request)

    return render(request, 'myapp/collection_products.html', {
        'collection': collection,
        'products': products,
        'wishlist_product_ids': wishlist_product_ids
    })


    



def kid_section(request):
    collections = Collection.objects.all()
    return render(request, 'kid.html', {
        'collections': collections
    })


# def kids_products(request):
#     # Get filters from GET
#     size_filter = request.GET.get('size', None)       # Boys / Girls / All
#     sort_filter = request.GET.get('sort', None)       # Best Selling / New / Discount / Price L-H / Price H-L
#     search_query = request.GET.get('q', None)         # Search input

#     # Start with all products
#     products = Product.objects.all()

#     # Size filter
#     if size_filter:
#         products = products.filter(collection__slug=size_filter)

#     # Search filter
#     if search_query:
#         products = products.filter(title__icontains=search_query)

#     # Sorting logic
#     if sort_filter:
#         if sort_filter == "price_low_high":
#             products = products.order_by('price')
#         elif sort_filter == "price_high_low":
#             products = products.order_by('-price')
#         elif sort_filter == "new":
#             products = products.order_by('-id')  # latest added first
#         elif sort_filter == "best_selling":
#             products = products.order_by('-sold_count')  # assuming you have sold_count field
#         elif sort_filter == "discount":
#             products = products.order_by('-discount')    # assuming you have discount field

#     # Collections for size dropdown
#     collections = Collection.objects.all()
#     wishlist_product_ids = get_wishlist_ids(request)

#     context = {
#         "products": products,
#         "collections": collections,
#         "selected_size": size_filter,
#         "selected_sort": sort_filter,
#         "search_query": search_query,
#         "wishlist_product_ids": wishlist_product_ids,
#     }

#     return render(request, "myapp/kids_products.html", context)

def home_section(request):
    # "Home" collection ke products fetch karo
    products = Product.objects.filter(collection__name='Home')
    
    # Wishlist IDs fetch karo
    wishlist_product_ids = get_wishlist_ids(request)
    
    return render(request, 'home.html', {
        'products': products,
        'wishlist_product_ids': wishlist_product_ids
    })


# ---------------- PRODUCT DETAILS ----------------



def product_detail(request, product_id):
    # Clicked product fetch karo
    product = get_object_or_404(Product, id=product_id)
    
    # Related images fetch karo
    images = product.images.all()  # 👈 related_name use kiya

    return render(request, "product_detail.html", {
        "product": product,
        "images": images
    })


def collection_products(request, slug):
    collection = get_object_or_404(Collection, slug=slug)
    products = Product.objects.filter(collection=collection)
    wishlist_product_ids = get_wishlist_ids(request)

    return render(request, 'myapp/collection_products.html', {
        'collection': collection,
        'products': products,
        'wishlist_product_ids': wishlist_product_ids
    })


def category_page(request, category_name):
    # category ke products filter karo
    products = Product.objects.filter(category=category_name)
    context = {'products': products}
    return render(request, 'category_page.html', context)






# ---------------- CART ----------------

def add_to_cart(request, product_id):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = get_object_or_404(Registration, id=user_id)
    product = get_object_or_404(Product, id=product_id)
    # accept optional quantity from POST (preferred) or GET
    qty = 1
    if request.method == 'POST':
        try:
            qty = int(request.POST.get('quantity', 1))
        except (ValueError, TypeError):
            qty = 1
    else:
        try:
            qty = int(request.GET.get('quantity', 1))
        except (ValueError, TypeError):
            qty = 1

    cart, created = Cart.objects.get_or_create(user=user, product=product)
    if created:
        cart.quantity = max(1, qty)
    else:
        cart.quantity = max(1, cart.quantity + qty)
    cart.save()

    return redirect('cart_page')


def cart_page(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = get_object_or_404(Registration, id=user_id)
    cart_items = Cart.objects.filter(user=user)
    total = sum(item.product.price * item.quantity for item in cart_items)

    return render(request, 'cart.html', {'cart_items': cart_items, 'total': total})


def remove_cart_item(request, item_id):
    item = get_object_or_404(Cart, id=item_id)
    item.delete()
    return redirect('cart_page')



# ---------------- QUERY SECTION ---------------- user section submit query

def submit_query(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    if request.method == 'POST':
        query_text = request.POST.get('query')

        user = get_object_or_404(Registration, id=user_id)

        Query.objects.create(
            user=user,
            query_text=query_text
        )
        return redirect('my_queries')

    return render(request, 'submit_query.html')


def my_queries(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    print("DEBUG: Logged in user_id =", user_id)  # Ye temporary debug ke liye
    user = get_object_or_404(Registration, id=user_id)
    queries = Query.objects.filter(user=user)

    return render(request, 'my_queries.html', {'queries': queries})




def edit_query(request, id):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    query_obj = get_object_or_404(Query, id=id)

    if request.method == 'POST':
        query_obj.query_text = request.POST.get('query')
        query_obj.save()
        return redirect('my_queries')

    return render(request, 'edit_query.html', {'query': query_obj})


def delete_query(request, id):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    query_obj = get_object_or_404(Query, id=id)
    query_obj.delete()

    return redirect('my_queries')


# ============================================
# SEARCH & FILTER
# ============================================

# def search_products(request):
#     """Search products by title, brand, or collection"""
#     query = request.GET.get('q', '').strip()
#     products = Product.objects.all()
    
#     if query:
#         products = products.filter(
#             models.Q(title__icontains=query) | 
#             models.Q(brand__icontains=query) |
#             models.Q(collection__name__icontains=query)
#         )
    
#     return render(request, 'search_results.html', {'products': products, 'query': query})


def checkout(request):
    """Simple checkout page that shows cart and a fake payment form."""
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = get_object_or_404(Registration, id=user_id)
    cart_items = Cart.objects.filter(user=user)
    total = sum(item.product.price * item.quantity for item in cart_items)

    if request.method == 'POST':
        # In a real integration you'd call Stripe/Razorpay here.
        # For now simulate payment success and clear cart.
        cart_items.delete()
        return redirect('payment_success')

    return render(request, 'checkout.html', {'cart_items': cart_items, 'total': total})


def payment_success(request):
    return render(request, 'payment_success.html')


def filter_products(request, collection_slug):
    """Filter products by price, brand, rating"""
    collection = get_object_or_404(Collection, slug=collection_slug)
    products = collection.product.all()
    
    # Price filter
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        products = products.filter(price__gte=float(min_price))
    if max_price:
        products = products.filter(price__lte=float(max_price))
    
    # Brand filter
    brand = request.GET.get('brand')
    if brand:
        products = products.filter(brand=brand)
    
    # Sort
    sort_by = request.GET.get('sort', 'newest')
    if sort_by == 'price_low':
        products = products.order_by('price')
    elif sort_by == 'price_high':
        products = products.order_by('-price')
    elif sort_by == 'newest':
        products = products.order_by('-id')
    
    brands = collection.product.values_list('brand', flat=True).distinct()
    
    return render(request, 'filter_products.html', {
        'collection': collection,
        'products': products,
        'brands': brands
    })


# ============================================
# WISHLIST
# ============================================
def get_wishlist_ids(request):
    wishlist_product_ids = []
    user_id = request.session.get('user_id')
    if user_id:
        try:
            user = Registration.objects.get(id=user_id)
            wishlist = Wishlist.objects.filter(user=user).first()
            if wishlist:
                wishlist_product_ids = list(wishlist.products.values_list('id', flat=True))
        except:
            pass
    return wishlist_product_ids

def add_to_wishlist(request, product_id):
    """Add product to wishlist"""
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    user = get_object_or_404(Registration, id=user_id)
    product = get_object_or_404(Product, id=product_id)
    
    wishlist, created = Wishlist.objects.get_or_create(user=user)
    
    # Check if already in wishlist
    if product in wishlist.products.all():
        # If already there, remove it
        wishlist.products.remove(product)
    else:
        # Add to wishlist
        wishlist.products.add(product)
    
    # Redirect back to same page
    referrer = request.META.get('HTTP_REFERER', '/')
    return redirect(referrer)


def remove_from_wishlist(request, product_id):
    """Remove product from wishlist"""
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    try:
        user = Registration.objects.get(id=user_id)
        product = Product.objects.get(id=product_id)
        wishlist = Wishlist.objects.filter(user=user).first()
        
        if wishlist:
            wishlist.products.remove(product)
    except:
        pass
    
    return redirect('wishlist_page')


def wishlist_page(request):
    """View wishlist"""
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    user = get_object_or_404(Registration, id=user_id)
    wishlist, created = Wishlist.objects.get_or_create(user=user)
    products = wishlist.products.all()
    
    # Pass wishlist product IDs for frontend
    wishlist_product_ids = list(wishlist.products.values_list('id', flat=True))
    
    return render(request, 'wishlist.html', {
        'products': products, 
        'wishlist': wishlist,
        'wishlist_product_ids': wishlist_product_ids
    })


# ============================================
# REVIEWS & RATINGS
# ============================================

def add_review(request, product_id):
    """Add review to product"""
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    user = get_object_or_404(Registration, id=user_id)
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        rating = request.POST.get('rating')
        title = request.POST.get('title')
        comment = request.POST.get('comment')
        
        review, created = Review.objects.get_or_create(
            product=product,
            user=user,
            defaults={'rating': rating, 'title': title, 'comment': comment}
        )
        
        if not created:
            review.rating = rating
            review.title = title
            review.comment = comment
            review.save()
        
        return redirect('product_detail', product_id=product_id)
    
    return render(request, 'add_review.html', {'product': product})


def get_product_reviews(request, product_id):
    """Get all reviews for a product"""
    product = get_object_or_404(Product, id=product_id)
    reviews = product.reviews.all().order_by('-created_at')
    avg_rating = reviews.aggregate(models.Avg('rating'))['rating__avg'] or 0
    
    return render(request, 'product_reviews.html', {
        'product': product,
        'reviews': reviews,
        'avg_rating': round(avg_rating, 1)
    })


# ============================================
# UPDATE CART QUANTITY
# ============================================

def update_cart_quantity(request, item_id):
    """Update quantity of cart item"""
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    cart_item = get_object_or_404(Cart, id=item_id)
    
    if request.method == 'POST':
        new_quantity = int(request.POST.get('quantity', 1))
        if new_quantity > 0:
            cart_item.quantity = new_quantity
            cart_item.save()
        else:
            cart_item.delete()
    
    return redirect('cart_page')
# ==================== DUMMY PAYMENT ====================
def set_language(request, lang):
    next_url = request.GET.get('next', '/')
    if lang not in ('en', 'hi'):
        lang = 'en'
    request.session['lang'] = lang
    return redirect(next_url)

def checkout(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = Registration.objects.get(id=user_id)
    cart_items = Cart.objects.filter(user=user)

    if not cart_items.exists():
        return redirect('cart_page')

    # 🔹 total price calculate properly
    total = sum(item.product.price * item.quantity for item in cart_items)

    if request.method == 'POST':
        # dummy payment success
        cart_items.delete()
        return redirect('payment_success')

    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'total': total
    })
def payment_success(request):
    return render(request, 'payment_success.html')



def admin_dashboard(request):
    """Simple custom admin dashboard inside the app.
    Visible to logged-in users. You can later add an 'is_admin' check.
    """
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    # Example stats - counts for models shown on dashboard
    total_users = Registration.objects.count()
    total_products = Product.objects.count()
    total_orders = Order.objects.count()
    total_queries = Query.objects.count()

    context = {
        'total_users': total_users,
        'total_products': total_products,
        'total_orders': total_orders,
        'total_queries': total_queries,
    }

    return render(request, 'admin_dashboard.html', context)