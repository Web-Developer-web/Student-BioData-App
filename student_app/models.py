from django.db import models


class StudentBiodata(models.Model):
    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
        ("Other", "Other"),
    ]

    student_name = models.CharField(max_length=150)
    father_name = models.CharField(max_length=150)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    form_b_or_cnic_no = models.CharField(
        max_length=25,
        verbose_name="Form-B / CNIC No",
        help_text="Enter Form-B (e.g. 12345-1234567-1) or CNIC number",
    )
    contact_no = models.CharField(max_length=20)
    email_address = models.EmailField(blank=True, null=True)
    student_class = models.CharField(max_length=50, verbose_name="Class")
    course = models.CharField(max_length=100, blank=True, null=True)
    school_name = models.CharField(
        max_length=200,
        default="Hi Tech School of the Future",
    )
    photo = models.ImageField(
        upload_to="student_photos/",
        blank=True,
        null=True,
    )
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Student Biodata"
        verbose_name_plural = "Student Biodata"
        ordering = ["student_name"]

    def __str__(self):
        return f"{self.student_name} ({self.student_class})"