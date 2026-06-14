from django.contrib import admin
from .models import ChecklistItem, Feedback, Notification, Task, TaskAssignment


class AssignmentInline(admin.TabularInline):
    model = TaskAssignment
    extra = 0


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'priority', 'deadline', 'created_by_ai', 'created_at')
    list_filter = ('priority', 'created_by_ai')
    inlines = [AssignmentInline]


admin.site.register(TaskAssignment)
admin.site.register(ChecklistItem)
admin.site.register(Feedback)
admin.site.register(Notification)
