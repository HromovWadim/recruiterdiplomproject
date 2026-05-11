from django.contrib import admin
from .models import Vacancy, Invoice, Candidate, Application

@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'salary', 'is_active', 'created_at')
    list_filter = ('location', 'is_active')
    search_fields = ('title', 'description')
    list_editable = ('is_active',)

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):

    list_display = ('client', 'service_name', 'amount', 'is_paid', 'created_at')
    list_filter = ('is_paid', 'created_at')
    search_fields = ('client__full_name', 'service_name')

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'city', 'created_at')
    list_filter = ('city', 'created_at')
    search_fields = ('full_name', 'email', 'phone')
    readonly_fields = ('created_at',)

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):

    list_display = ('candidate', 'vacancy', 'status', 'applied_at')
    list_filter = ('status', 'applied_at', 'vacancy')
    list_editable = ('status',)
    search_fields = ('candidate__full_name', 'vacancy__title')

from .models import EmployerRequest

@admin.register(EmployerRequest)
class EmployerRequestAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'email', 'created_at')