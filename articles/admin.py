from django.contrib import admin
from .models import Article, Comment


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0

    # foydalanuvchiga izoh bolmasa ham 3 qator ko'rinib turadi odatda
    # lekkin buni oldini oolish uchun extra = 0  qilinidi

class ArticleAdmin(admin.ModelAdmin):
    inlines = [CommentInline]

# bu admin panelda izohlar qismi ko'rinib turishi uchun
# shu usuldan foydalanildi



admin.site.register(Article,ArticleAdmin)
admin.site.register(Comment)



