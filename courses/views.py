from django.http import Http404
from django.shortcuts import render


COURSES_CATALOG = [
   {
       "slug": "responsive-web-ui",
       "title": "Responsive Web UI & Bootstrap 5",
       "level": "Beginner",
       "duration": "4 Weeks",
       "instructor": "Maria Kamau",
       "summary": "Master semantic HTML5, CSS Grid, Flexbox, and rapid prototyping with Bootstrap 5.",
       "topics": ["Semantic HTML5 & Accessibility", "CSS Box Model & Flexbox", "Bootstrap Grid & Components", "Responsive Dashboard Layout"],
   },
   {
       "slug": "modern-javascript-apis",
       "title": "Modern JavaScript & Async APIs",
       "level": "Intermediate",
       "duration": "3 Weeks",
       "instructor": "Maria Kamau",
       "summary": "Build interactive browser apps using ES6+, DOM manipulation, and asynchronous Fetch/JSON workflows.",
       "topics": ["ES6 Variables, Scope & Arrow Functions", "DOM Selection & Event Listeners", "JSON Parsing & Fetch Promises", "Async/Await & Geolocation APIs"],
   },
   {
       "slug": "python-django-fullstack",
       "title": "Full-Stack Python & Django",
       "level": "Advanced",
       "duration": "6 Weeks",
       "instructor": "Maria Kamau",
       "summary": "Architect server-side web applications with Django MVT, relational databases, and authentication.",
       "topics": ["MVT Architecture & Templates", "Relational Models & Django ORM", "ModelForms & CSRF Security", "User Auth & Cloud Deployment"],
   },
   {
       "slug": "sql-database-design",
       "title": "Relational Databases & SQL Mastery",
       "level": "Beginner",
       "duration": "3 Weeks",
       "instructor": "Maria Kamau",
       "summary": "Design normalized database schemas, write complex queries, and connect SQL to Python apps.",
       "topics": ["Primary & Foreign Keys", "SELECT, JOIN & Aggregate Queries", "Database Normalization", "SQLite & PostgreSQL Workflows"],
   },
]
def catalog_view(request):
    selected_level=request.GET.get("level")
    if selected_level:
        filtered_courses =[
            c for c in COURSES_CATALOG if c["level"].lower() == selected_level.lower()
        ]
    else:
        filtered_courses = COURSES_CATALOG
    context={
        "courses": filtered_courses,
        "selected_level": selected_level,
        "levels":["Beginner","Intermediate","Advanced"],
    }
    return render(request, "courses/catalog.html", context)

def course_detail_view(request, slug):
    course = next((c for c in COURSES_CATALOG if c["slug"] == slug), None)
    if course is None:
        raise Http404("Course not found")
    context = {
        "course": course,
    }
    return render(request, "courses/course_detail.html", context)