from django.db import models
from django.contrib.auth.hashers import make_password, check_password
from django.utils import timezone

# ---------------- User Registration ----------------
class Registration(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    email = models.EmailField(unique=True)
    contact = models.CharField(max_length=15, null=True, blank=True)
    details = models.TextField(null=True, blank=True)
    gender = models.CharField(max_length=10, null=True, blank=True)
    qualification = models.CharField(max_length=100, null=True, blank=True)
    education = models.CharField(max_length=100, null=True, blank=True)

    # video = models.FileField(upload_to='videos/', null=True, blank=True)
    # audio = models.FileField(upload_to='audio/', null=True, blank=True)
    # profile_pic = models.ImageField(upload_to='profiles/', null=True, blank=True)
    # document = models.FileField(upload_to='documents/', null=True, blank=True)

    password = models.CharField(max_length=128)  # store hashed password

    def set_password(self, raw_password):
        """Hash and set the password"""
        self.password = make_password(raw_password)
        self.save()

    def check_password(self, raw_password):
        """Check if password matches"""
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.email




class Collection(models.Model):
    name = models.CharField(max_length=100)
    image_url = models.URLField()
    slug = models.SlugField(unique=True)

class Product(models.Model):
    collection = models.ForeignKey(
        Collection,
        on_delete=models.CASCADE,
        related_name="product"
    )
    title = models.CharField(max_length=200)
    price = models.FloatField()
    image_url = models.URLField()
    sizes = models.CharField(max_length=100)
    brand = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.title

    
class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images")
    image_url = models.URLField(max_length=500)

    def __str__(self):
        return f"{self.product.title} - Image"



# ---------------- Cart Model ----------------
class Cart(models.Model):
    user = models.ForeignKey(Registration, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(default=timezone.now)

    def total_price(self):
        """Return total price for this cart item"""
        return self.product.price * self.quantity

    def __str__(self):
        return f"{self.user.email} - {self.product.title} x {self.quantity}"


# ==================== REVIEW & RATING ====================
class Review(models.Model):
    RATING_CHOICES = [
        (1, '1 Star'),
        (2, '2 Stars'),
        (3, '3 Stars'),
        (4, '4 Stars'),
        (5, '5 Stars'),
    ]
    
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="reviews")
    user = models.ForeignKey(Registration, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=RATING_CHOICES)
    title = models.CharField(max_length=200)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('product', 'user')
    
    def __str__(self):
        return f"{self.product.title} - {self.rating} stars by {self.user.email}"


# ==================== WISHLIST ====================
class Wishlist(models.Model):
    user = models.OneToOneField(Registration, on_delete=models.CASCADE, related_name="wishlist")
    products = models.ManyToManyField(Product, related_name="wishlisted_by")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.email}'s Wishlist"
class Query(models.Model):
    user = models.ForeignKey(Registration, on_delete=models.CASCADE)
    query_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.query_text[:20]}"


# ==================== PAYMENT/ORDER ====================
class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
    ]
    
    user = models.ForeignKey(Registration, on_delete=models.CASCADE, related_name="orders")
    order_id = models.CharField(max_length=100, unique=True)  # Razorpay order ID
    payment_id = models.CharField(max_length=100, blank=True, null=True)  # Razorpay payment ID
    amount = models.FloatField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Order {self.order_id} - {self.status}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.FloatField()
    
    def __str__(self):
        return f"{self.product.title} x {self.quantity}"




