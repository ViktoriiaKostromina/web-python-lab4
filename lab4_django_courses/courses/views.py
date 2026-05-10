from django.shortcuts import render

from .data import COURSES, ENROLLMENTS, USERS


def get_course_by_id(course_id: int) -> dict | None:
    return next((course for course in COURSES if course["id"] == course_id), None)


def get_user_by_id(user_id: int) -> dict | None:
    return next((user for user in USERS if user["id"] == user_id), None)


def get_enriched_enrollments() -> list[dict]:
    result = []
    for enrollment in ENROLLMENTS:
        item = dict(enrollment)
        item["user"] = get_user_by_id(enrollment["user_id"])
        item["course"] = get_course_by_id(enrollment["course_id"])
        result.append(item)
    return result


def index(request):
    context = {
        "courses_count": len(COURSES),
        "users_count": len(USERS),
        "enrollments_count": len(ENROLLMENTS),
    }
    return render(request, "courses/index.html", context)


def course_list(request):
    return render(request, "courses/courses.html", {"courses": COURSES})


def course_detail(request, course_id: int):
    course = get_course_by_id(course_id)
    if course is None:
        return render(request, "courses/not_found.html", {"course_id": course_id}, status=404)

    course_enrollments = [
        enrollment for enrollment in get_enriched_enrollments() if enrollment["course_id"] == course_id
    ]
    return render(
        request,
        "courses/course_detail.html",
        {
            "course": course,
            "course_enrollments": course_enrollments,
        },
    )


def user_list(request):
    return render(request, "courses/users.html", {"users": USERS})


def enrollment_list(request):
    return render(
        request,
        "courses/enrollments.html",
        {"enrollments": get_enriched_enrollments()},
    )


def about(request):
    return render(request, "courses/about.html")


def search(request):
    query = request.GET.get("q", "").strip()
    query_lower = query.lower()
    results = []
    if query:
        results = [
            course
            for course in COURSES
            if query_lower in course["title"].lower() or query_lower in course["description"].lower()
        ]

    return render(
        request,
        "courses/courses.html",
        {
            "courses": results,
            "search_query": query,
            "is_search": True,
        },
    )
