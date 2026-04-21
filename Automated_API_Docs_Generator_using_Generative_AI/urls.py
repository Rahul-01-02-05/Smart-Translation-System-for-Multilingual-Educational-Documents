"""
URL configuration for Microscopic_image_of_Cancer_cell_Counting_using_Unet project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views as mainView
from users import views as usr
from admins import views as admins

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    # ---------------- DJANGO ADMIN ----------------
    path('django-admin/', admin.site.urls),

    # ---------------- MAIN PAGES ----------------
    path('', mainView.index, name='index'),
    path('base/', usr.base, name='base'),

    # ---------------- USER AUTH ----------------
    path('UserLogin/', mainView.UserLogin, name='UserLogin'),
    path('UserLoginCheck/', usr.UserLoginCheck, name='UserLoginCheck'),

    path('UserRegister/', mainView.UserRegister, name='UserRegister'),
    path('register/', usr.UserRegisterActions, name='register'),

    # ---------------- USER DASHBOARD ----------------
    path('UserHome/', usr.UserHome, name='UserHome'),

    # ---------------- TRANSLATION ----------------
    path('translate/', usr.TranslateQuestionPaper, name='TranslateQuestionPaper'),

    # ---------------- ADMIN AUTH ----------------
    path('admin-login-check/', usr.simple_admin_login, name='simple_admin_login'),
    path('admin-dashboard/', usr.AdminDashboard, name='AdminDashboard'),
    path('admin-logout/', usr.AdminLogout, name='AdminLogout'),

    # ---------------- ADMIN DASHBOARD ----------------
    path('raise-request/', usr.raise_request, name='raise_request'),
    path('approve-request/<int:req_id>/', usr.approve_request, name='approve_request'),
    

    # 🔥 NEW: TRANSLATION DATA VIEW
    path('admin-all-translations/', usr.AdminAllTranslations, name='AdminAllTranslations'),

    # 🔥 NEW: EXCEL DOWNLOAD
    path('export-excel/', usr.ExportExcel, name='ExportExcel'),

    # ---------------- ADMIN USER MANAGEMENT ----------------
    path('RegisterUsersView/', usr.RegisterUsersView, name='RegisterUsersView'),
    path('ActivaUsers/<int:user_id>/', usr.ActivateUser, name='ActivaUsers'),
    path('deactivate_user/', admins.DeactivateUsers, name='deactivate_user'),
    path('delete_user/', admins.deleteUser, name='delete_user'),

]


# ---------------- MEDIA FILES ----------------
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)