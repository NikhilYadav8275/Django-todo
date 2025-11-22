from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home,name='home'),
    path('addTask/',views.addTask,name='addTask'),
    path('mark_as_done/<int:pk>',views.mark_as_done,name='mark'),
    path('mark_as_undone/<int:pk>',views.mark_as_undone,name='undone'),
    path('updateTask/<int:pk>',views.updateTask,name='update'),
    path('deleteTask/<int:pk>',views.deleteTask,name='delete')
]