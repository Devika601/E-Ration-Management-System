from django.contrib import admin
from .models import Stock, Order
from .models import Profile
from django.contrib.auth.models import User

admin.site.register(Stock)
admin.site.register(Order)
admin.site.register(Profile)
