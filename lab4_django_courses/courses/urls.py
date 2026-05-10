from django.urls import path

from . import views


app_name = "courses"

urlpatterns = [
    path("", views.index, name="index"),
    path("courses/", views.course_list, name="course_list"),
    path("courses/<int:course_id>/", views.course_detail, name="course_detail"),
    path("users/", views.user_list, name="user_list"),
    path("enrollments/", views.enrollment_list, name="enrollment_list"),
    path("about/", views.about, name="about"),
    path("search/", views.search, name="search"),
]
