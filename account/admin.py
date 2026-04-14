from django.contrib import admin
from account.models import User

# Register your models here.
class UserAdmin(admin.ModelAdmin):
    list_display = ('username','first_name','last_name','fullName')
    search_fields = ('username','first_name','last_name','fullName')
    ordering = ('id',)


admin.site.register(User,UserAdmin)