from django.urls import path
from . import views  # (tạm thời, nếu chưa có view thì cũng không sao)

urlpatterns = [
    path('', views.home, name='home'),  # thêm 1 path mẫu
]
