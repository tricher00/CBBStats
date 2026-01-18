from django.urls import re_path
from django.contrib import admin
from Site import views

urlpatterns = [
    re_path(r'^$', views.home, name='home'),
    re_path(r'^schools/(?P<school>[-\w]+)$', views.school_page, name='school_page'),
    re_path(r'^players/(?P<player_id>[-\w]+)$', views.player_page, name='player_page'),
    re_path(r'^conferences/(?P<conference>[-\w]+)$', views.conference_page, name='conference_page'),
    re_path(r'^admin/', admin.site.urls),
]
