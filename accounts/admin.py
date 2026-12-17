from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import CustomUser




# admin panelda user haqida ma'lumotlarni ko'rsatadi
class CustomUserAdmin(UserAdmin):
    add_form=CustomUserCreationForm
    form=CustomUserChangeForm
    model=CustomUser
    list_display=('username','first_name','last_name','email','age','gender','is_staff')
    fieldsets=UserAdmin.fieldsets + (
    (None,{'fields':('age',)}),
    )
    add_fieldsets=UserAdmin.add_fieldsets + (
    (None,{'fields':('age',)}),
    )



admin.site.register(CustomUser,CustomUserAdmin)






# Keyingi darsda
# Avval, Bitta takrorlab chiqaman va o'rganaman.
# Foydalanuvchidan koproq narsa sorimiz
# ma'lum bir narsalarni o'zgartirishni cheklaymiz
# O'zimizga ko'rinishi kk bo'lgan ma'lumotlarni ham tahrirlaymiz




# Register your models here.
