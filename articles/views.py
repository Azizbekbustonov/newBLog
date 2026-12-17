
from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin
from django.views.generic import ListView,DetailView
from django.views.generic.edit import UpdateView, DeleteView,CreateView
from django.urls import reverse_lazy
from .models import Article
from django.urls import reverse
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Article, Seat



class ArticleListView(ListView):
    model = Article
    template_name = 'home.html'
    ordering = ['-id']

class ArticleDetailView(DetailView):
    model = Article
    template_name = 'article_detail.html'


class ArticleUpdateView(LoginRequiredMixin,UserPassesTestMixin,UpdateView):
    model = Article
    fields = ['title','summary', 'body','photo','author']
    template_name = 'article_edit.html'

    def test_func(self):
        return self.request.user.is_superuser



class ArticleDeleteView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model = Article
    template_name = 'article_delete.html'
    success_url = reverse_lazy('article_list')

    def test_func(self):
        return self.request.user.is_superuser

class ArticleCreateView(LoginRequiredMixin,CreateView,UserPassesTestMixin):
    model = Article
    template_name = 'article_create.html'
    fields = ['title','summary', 'body','photo',]

    def form_valid(self, form):
        print("YUKLANGAN FAYL:", self.request.FILES)
        print("PHOTO:", form.cleaned_data.get('photo'))

        form.instance.author = self.request.user
        return super().form_valid(form)

    # super user ekanligini tekshirish
    def test_func(self):
        return self.request.user.is_superuser

SEAT_PLAN = [('premium', 10), ('orta', 15), ('oddiy', 15)]

@login_required
def buy_ticket(request, pk):
        article = get_object_or_404(Article, pk=pk)

        # joylar birinchi marta ochilganda yaratiladi
        if not article.seats.exists():
            number = 1
            for category, count in SEAT_PLAN:
                for i in range(count):
                    Seat.objects.create(article=article, number=number,
                                        category=category)
                    number += 1

        if request.method == 'POST':
            # faqat bo'sh joyni sotadi
            sold = Seat.objects.filter(
                pk=request.POST.get('seat'), article=article, is_sold=False
            ).update(is_sold=True, buyer=request.user)

            if sold:
                messages.success(request, "Bilet sotib olindi!")
            else:
                messages.error(request, "Bu joy band.")
            return redirect(request.path)

        groups = [(name, article.seats.filter(category=key)) for key, name in
                  Seat.CATEGORIES]
        return render(request, 'buy_ticket.html',
                      {'article': article, 'groups': groups})

    # reverse_lazy bu yo'naltiruvchi sayt hisoblanadi
    # bu qo'yilishi shu manzilga yetib borishini osonlashtiradi
#  success_url reverse_lazy bu qism yuqoridagi amal bajarilgandan
# so'ng qaysi sahifaga olib borishini belgilaydi
