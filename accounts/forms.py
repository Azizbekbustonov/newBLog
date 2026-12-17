from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import CustomUser
from django.contrib.auth.forms import AuthenticationForm

#royxatdan otish uchun
class CustomUserCreationForm(UserCreationForm):
    # UserCreationForm class shu modeldan meros olyapti
    # CustomUserCreationForm esa men yaratgan class nomi
    class Meta(UserCreationForm.Meta):
        model=CustomUser
        fields=('username','first_name','last_name','email','age','gender')
        labels = {
            'username': 'Foydalanuvchi nomi',
            'first_name': 'Ism',
            'last_name': 'Familiya',
            'email': 'Elektron pochta',
            'age': 'Yosh',
            'gender': 'Jins',
        }
        help_texts = {
            'username': '150 ta belgigacha. Faqat harf, raqam va @/./+/-/_ belgilari.',
        }

#     ----  LABELS ----
    # bu inglizcha matnlarni o'zbekcha qilish uchun qo'llandi








    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].label = 'Parol'
        self.fields['password1'].help_text = (
            "<ul>"
            "<li>Parol boshqa shaxsiy ma'lumotlaringizga juda o'xshash bo'lmasligi kerak.</li>"
            "<li>Parol kamida 8 ta belgidan iborat bo'lishi kerak.</li>"
            "<li>Parol keng tarqalgan oddiy parol bo'lmasligi kerak.</li>"
            "<li>Parol faqat raqamlardan iborat bo'lmasligi kerak.</li>"
            "</ul>"
        )
        self.fields['password2'].label = 'Parolni tasdiqlang'
        self.fields['password2'].help_text = 'Tekshirish uchun parolni qayta kiriting.'

# def ochilishiga sabab label parollar parolni tasdiqlash qismlari
# bilan ishlay olmaydi . init bo'lsa birinchi bo'lib shu qolib ishga
# tushushini taminlaydi

#  --self.fields
# bu lug'atlarni saqlaydigan forma





# malumotlarini o'zgartirish
class CustomUserChangeForm(UserChangeForm):
    class Meta:
      model=CustomUser
      fields=('username','first_name','last_name','email','age','gender')





class CustomLoginForm(AuthenticationForm):
    error_messages = {
        'invalid_login': "Foydalanuvchi nomi yoki parol noto'g'ri. Qaytadan urinib ko'ring.",
        'inactive': "Bu hisob faol emas.",
    }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Foydalanuvchi nomi'
        self.fields['password'].label = 'Parol'