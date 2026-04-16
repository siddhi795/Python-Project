from django.urls import path
from . import views

urlpatterns = [
    path("", views.upload_resume, name="upload_resume"),
    path("candidates/", views.candidate_list, name="candidate_list"),
    path("candidates/<int:candidate_id>/", views.candidate_detail, name="candidate_detail"),
]