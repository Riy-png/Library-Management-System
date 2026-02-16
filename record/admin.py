from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'genre', 'isbn', 'pages', 'rating', 'created_at')
    list_filter = ('genre', 'language', 'created_at', 'rating')
    search_fields = ('title', 'author', 'isbn', 'publisher')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'author', 'isbn')
        }),
        ('Publication Details', {
            'fields': ('publisher', 'published_date', 'pages')
        }),
        ('Book Details', {
            'fields': ('genre', 'language', 'description')
        }),
        ('Rating', {
            'fields': ('rating',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    ordering = ('-created_at',)
