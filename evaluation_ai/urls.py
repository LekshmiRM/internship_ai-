from django.urls import path
from .views import submit_answer, test_api
from .views import student_page
from .views import check_role 


urlpatterns = [
    path('student/', student_page),
    path('submit/', submit_answer),
    path('test/', test_api),
    path('check-role/', check_role),   
    
]