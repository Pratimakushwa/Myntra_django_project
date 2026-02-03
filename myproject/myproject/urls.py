"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp import views
from myapp import admin_views 
urlpatterns = [
    # ---------------- Admin ----------------
    # path('admin/', admin.site.urls),
    path('admin-login/', admin_views.admin_login, name='admin_login'),

    # ---------------- Landing / Base ----------------
    path('', views.landing, name='landing'),
    path('base/', views.base, name='base'),

    # ---------------- Authentication ----------------
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('logout/', views.logout_view, name='logout'),
    # Custom admin dashboard (custom UI inside the app)

    # ---------------- Category Sections ----------------
   path("men/", views.men_section, name="men"),
    path("men/<slug:slug>/", views.men_collection_products, name="men_collection_products"),
    path('men/product/<int:pk>/', views.men_product_detail, name='men_product_detail'),

    path('women/', views.women_section, name='women'),
    path( 'women/collection/<slug:slug>/', views.women_collection_products, name='women_collection_products'),

    path('kid/', views.kid_section, name='kid'),
    path('home/', views.home_section, name='home'),

    # ---------------- Product / Cart ----------------
    # path("kid/products/", views.kids_products, name="kids_products"),  # collection click
    # Homepage collection page
    path('home/collection/<slug:slug>/', views.collection_products, name='home_collection_products'),

    # path('collection/<slug:slug>/', views.collection_products, name='collection_products'),
    # path('kids/<slug:slug>/', views.collection_products, name='collection_products'),
     path('kids/<slug:slug>/', views.collection_products, name='collection_products'),
    path("product/<int:product_id>/", views.product_detail, name="product_detail"),
    path('category/<str:category_name>/', views.category_page, name='category_page'),

    path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_page, name='cart_page'),
    path('remove_cart_item/<int:item_id>/', views.remove_cart_item, name='remove_cart_item'),
    path('update_cart_quantity/<int:item_id>/', views.update_cart_quantity, name='update_cart_quantity'),
    path('checkout/', views.checkout, name='checkout'),
    
    ## Payment & Search
path('checkout/', views.checkout, name='checkout'),
path('payment-success/', views.payment_success, name='payment_success'),

path('set-language/<str:lang>/', views.set_language, name='set_language'),
# path('search-products/', views.search_products, name='search_products'),

# Filter
path('filter/<slug:collection_slug>/', views.filter_products, name='filter_products'),

    # Wishlist
    path('wishlist/', views.wishlist_page, name='wishlist_page'),
    path('add_to_wishlist/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('remove_from_wishlist/<int:product_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),

    # Reviews
    path('add_review/<int:product_id>/', views.add_review, name='add_review'),
    path('reviews/<int:product_id>/', views.get_product_reviews, name='get_product_reviews'),

    path('submit-query/', views.submit_query, name='submit_query'),
    path('my-queries/', views.my_queries, name='my_queries'),
    path('edit-query/<int:id>/', views.edit_query, name='edit_query'),
    path('delete-query/<int:id>/', views.delete_query, name='delete_query'),



  
# Custom admin login & dashboard
path('admin-login/', admin_views.admin_login, name='admin_login'),
path('admin/dashboard/', admin_views.admin_dashboard, name='admin_dashboard'),
path('admin/products/', admin_views.admin_products, name='admin_products'),
path('admin/add-product/', admin_views.admin_add_product, name='admin_add_product'),
path('admin/orders/', admin_views.admin_orders, name='admin_orders'),
path('admin/users/', admin_views.admin_users, name='admin_users'),
path('admin/queries/', admin_views.admin_queries, name='admin_queries'),
path('admin/logout/', admin_views.admin_logout, name='admin_logout'),


path('admin/orders/cancel/<int:order_id>/', admin_views.admin_cancel_order, name='admin_cancel_order'),
path('admin/orders/view/<int:order_id>/', admin_views.admin_view_order, name='admin_view_order'),

 path('admin/edit-product/<int:product_id>/', admin_views.admin_edit_product, name='admin_edit_product'),
 path('admin/delete-product/<int:product_id>/', admin_views.admin_delete_product, name='admin_delete_product'),
path('admin/queries/view/<int:query_id>/', admin_views.admin_view_query, name='admin_view_query'),
path('admin/queries/delete/<int:query_id>/', admin_views.admin_delete_query, name='admin_delete_query'),
]

