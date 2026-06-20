from django.urls import *
from . import views
urlpatterns = [
    path('insert',views.InsertEdit,name="insert"),
    path('allemployee',views.AllEmployee,name="allemployee"),
    path('editemployee/<int:pk>/',views.InsertEdit,name="edit"),
    path('deleteemployee/<int:pk>/',views.DeleteEmployee,name="delete")
]
