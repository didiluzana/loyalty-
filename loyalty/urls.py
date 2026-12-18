from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("login/", views.sign_in, name="login"),
    path("register/", views.register, name="register"),
    path("logout/", views.sign_out, name="logout"),
    path("scan/<str:token>/", views.scan, name="scan"),
    path("staff/", views.staff_dashboard, name="staff_dashboard"),
    path("staff/qr/", views.staff_qr, name="staff_qr"),
    path("staff/qr/image/", views.qr_image, name="qr_image"),
    path("staff/redeem/", views.staff_redeem, name="staff_redeem"),
    path("staff/redeem/<str:code>/", views.staff_redeem, name="staff_confirm"),
]
