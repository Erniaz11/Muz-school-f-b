from django.urls import path

from .views import (
    google_verification,
    robots_txt,
    home,
    teachers,
    departments,
    events,
    rewards,
    contacts,
    reviews,
    gallery,
)


urlpatterns = [
    path("", home, name="home"),
    path("teachers/", teachers, name="teachers"),
    path("departments/", departments, name="departments"),
    path("events/", events, name="events"),
    path("rewards/", rewards, name="rewards"),
    path("contacts/", contacts, name="contacts"),
    path("reviews/", reviews, name="reviews"),
    path("gallery/", gallery, name="gallery"),
    path("robots.txt", robots_txt, name="robots_txt"),
    path(
        "googleb7b17b3ac980d512.html",
        google_verification,
        name="google_verification",
    ),
]
