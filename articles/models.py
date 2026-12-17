from django.contrib.auth import get_user_model
from django.db import models
from django.urls import reverse
from ckeditor.fields import RichTextField
from django.conf import settings

class Article(models.Model):
    title = models.CharField(max_length=150)
    summary = RichTextField(max_length=250, blank=True)
    body = RichTextField()
    photo = models.ImageField(upload_to='imgs/',blank=True)
    date = models.DateField(auto_now_add=True)
    author = models.ForeignKey(get_user_model(),on_delete=models.CASCADE)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('article_detail',args=[str(self.id)])






    def free_seats(self):
        return 40-self.seats.filter(is_sold=True).count()




class Seat(models.Model):
    CATEGORIES = [
        ('premium', 'Premium'),
        ('orta', "O'rta"),
        ('oddiy', 'Oddiy'),
    ]
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='seats')
    number = models.PositiveIntegerField()
    category = models.CharField(max_length=10, choices=CATEGORIES)
    is_sold = models.BooleanField(default=False)
    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ['number']










# ----------------------------------------------------



class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE,
                                related_name='comments')
    comment = models.CharField(max_length=150)
    author = models.ForeignKey(get_user_model(),on_delete=models.CASCADE,)

    def __str__(self):
        return self.comment

    def get_absolute_url(self):
        return reverse('article_list')












# ----         from qismi
# from.django.contrib.auth import get_user_model
# bu foydalanuvchilar uchun User modelini chaqiradi

# from django.db import models
# char field , textfield modellarini yuklab oladi

# from django.urls import reverse
# haqiqiy manzilni yasab beradi



# def str (self qism)

# bu qismda admin panelida maqola faqat uning nomi bilan turadi

# def get_absolute_url

# ikkinchi def
# bu har bir maqola uchun alohida id beriladi va borish uchuun yo'l beriladi



# on_delete=models.CASECADE- bu foydalanuvchi o'chirilsa uningh vn o'zi ham
# o'chib ketadi degani
# blank bu  qatorda yozuv bolishi yoki bolmasligi ixtiyoriy
# upload_to bu qrasmlarni qayerda saqalmioshini aytadi.
# auto_now_add - bu avtomatik  hozirgi vaqtno qo'shib qo'yadi




#---------------------------------------------------------------------------------------------








