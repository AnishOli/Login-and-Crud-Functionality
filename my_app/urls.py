from django.urls import path
from . import views

urlpatterns= [
    path('',views.home,name= 'home'),
    path('register/',views.register_view,name= 'register'),
    path('login/',views.login_view,name= 'loginpage'),
    path('logout/',views.logout_view,name= 'logoutpage'),
    path('dashboard/',views.dashboard,name= 'dashboard'),
    path('addcustomer/',views.addcustomer,name= 'addcustomer'),
    path('deletecustomer/<int:roll>/',views.deletecustomer,name= 'deletecustomer'),
    path('updatecustomer/<int:roll>/',views.updatecustomer,name= 'updatecustomer'),
    path('do_updatecustomer/',views.do_updatecustomer,name= 'do_updatecustomer'),
    
]