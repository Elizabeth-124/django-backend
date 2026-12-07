from django.shortcuts import render
from datetime import date
from django.http import Http404

MODULES_DATA = [ { "id": 1, "title": "Frontend Foundations", "tech": "HTML5, CSS3 & Bootstrap 5", "lessons": 17, "is_completed": True, "summary": "Build responsive user interfaces, portfolios, and admin dashboards from scratch.", }, { "id": 2, "title": "Interactive JavaScript", "tech": "ES6+, DOM & Fetch API", "lessons": 11, "is_completed": True, "summary": "Control browser elements live, handle events, and consume asynchronous REST APIs.", }, { "id": 3, "title": "Python & Django Backend", "tech": "Django, ORM & SQLite", "lessons": 21, "is_completed": False, "summary": "Architect server-side apps, design relational databases, and deploy full-stack capstones.", }, ]



# Create your views here.
def home_view(requests):
    context = {
        "page_title": "Dashboard Home",
        "student_name": "Speedway",
        "current_date": date.today().strftime("%B %d, %Y"),
        "module_name": "Django MVT $ Templates",
        "lesson": 30,
        "framework": "Django (Python)"
    }
    return render(requests, "pages/home.html", context)


def about_view(request):
    context = {
        "page_title": "About",
        "developer_name": "Speedway",
    }
    return render(request, "pages/about.html", context)

def project_view(request):
    context = {
        "page_title": "Projects",
        "developer_name": "Speedway",
    }
    return render(request, "pages/project.html", context)

def contact_view(request):
    context = {
        "page_title": "Contact",
        "developer_name": "Speedway",
    }
    return render(request, "pages/contact.html", context)

def modules_list_view(request):
    context = {
        "modules": MODULES_DATA,
    }
    return render(request, "pages/modules_list.html", context)

def module_detail_view(request, module_id):
    selected_module = next((item for item in MODULES_DATA if item["id"] == module_id), None)

    if selected_module is None:
        raise Http404("Module not found")   

    context = {
        "module": selected_module
    }
    return render(request, "pages/module_detail.html", context)