from django.contrib import admin
from django.utils.html import format_html
from .models import StudentBiodata


@admin.register(StudentBiodata)
class StudentBiodataAdmin(admin.ModelAdmin):
    list_display = (
        "photo_preview",
        "student_name",
        "father_name",
        "gender",
        "form_b_or_cnic_no",
        "student_class",
        "course",
        "contact_no",
        "school_name",
    )
    list_filter = ("gender", "student_class", "course", "school_name")
    search_fields = (
        "student_name",
        "father_name",
        "form_b_or_cnic_no",
        "contact_no",
        "email_address",
    )
    ordering = ("student_name",)
    readonly_fields = ("photo_preview", "created_at", "updated_at")

    fieldsets = (
        (
            "Personal Information",
            {
                "fields": (
                    "student_name",
                    "father_name",
                    "gender",
                    "form_b_or_cnic_no",
                    "photo",
                    "photo_preview",
                )
            },
        ),
        (
            "Academic Details",
            {
                "fields": (
                    "school_name",
                    "student_class",
                    "course",
                )
            },
        ),
        (
            "Contact & Address",
            {
                "fields": (
                    "contact_no",
                    "email_address",
                    "address",
                )
            },
        ),
        (
            "Timestamps",
            {
                "fields": ("created_at", "updated_at"),
                "classes": ("collapse",),
            },
        ),
    )

    def photo_preview(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" style="width: 45px; height: 45px; object-fit: cover; border-radius: 4px;" />',
                obj.photo.url,
            )
        return "No Photo"

    photo_preview.short_description = "Photo"