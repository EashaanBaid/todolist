from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    # This determines which columns show up in the list view
    list_display = ('title', 'user', 'completed')
    
    # This adds a filter sidebar on the right (very efficient for your 11-hour workdays)
    list_filter = ('completed', 'user')
    
    # This adds a search bar at the top
    search_fields = ('title',)