from django.contrib import admin
from .models import Summary

@admin.register(Summary)
class SummaryAdmin(admin.ModelAdmin):
    list_display = ('pk','tone','created_at')
    readonly_fields = ('created_at',)
    search_fields = ('original_text','summary_text')
