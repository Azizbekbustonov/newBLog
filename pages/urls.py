from django.urls import path
from .views import (HomePageView,
                    BoglanishPageView,
                    YonalishlarPageView,
                    HaqidaPageView,)

urlpatterns = [

    path('boglanish/', BoglanishPageView.as_view(), name='boglanish'),
    path('yonalishlar/', YonalishlarPageView.as_view(), name='yonalishlar'),
    path('haqida/', HaqidaPageView.as_view(), name='haqida'),
]