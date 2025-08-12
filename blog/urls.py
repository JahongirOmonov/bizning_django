from .views import home, news, detail
from django.urls import path


urlpatterns = [
    path('home/', home, name='home'),
    path('news/', news, name='news'),
    path('detail/<int:id>/', detail, name='detail')
]