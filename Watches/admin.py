from django.contrib import admin
from .models import Watch, LoginHistory, Cart

# ===== Watch =====
admin.site.register(Watch)

# ===== LoginHistory =====
@admin.register(LoginHistory)
class LoginHistoryAdmin(admin.ModelAdmin):
    list_display = ("user", "login_time", "ip_address", "user_agent")
    list_filter = ("user", "login_time")
    search_fields = ("user__username", "ip_address")

# ===== Cart =====
from .models import Cart

class CartAdmin(admin.ModelAdmin):
    list_display = ['user', 'watch', 'quantity'] 

admin.site.register(Cart, CartAdmin)

