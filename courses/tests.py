from django.test import TestCase
from django.urls import reverse


class CoursePageTests(TestCase):
    def test_catalog_page_renders(self):
        response = self.client.get(reverse("courses:catalog"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "courses/catalog.html")

    def test_course_detail_page_renders(self):
        response = self.client.get(
            reverse("courses:detail", args=["responsive-web-ui"])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "courses/detail.html")
        self.assertContains(response, "Responsive Web UI &amp; Bootstrap 5")
        self.assertContains(response, "Maria Kamau")

    def test_unknown_course_returns_404(self):
        response = self.client.get(
            reverse("courses:detail", args=["unknown-course"])
        )

        self.assertEqual(response.status_code, 404)
