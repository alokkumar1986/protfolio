from django.contrib import admin

from contacts.models import Contact, User

# Register your models here.

class ContactInline(admin.TabularInline): # Or admin.StackedInline
    model = Contact
    #extra = 1 # Number of empty forms to display
    fields = ('name', 'email', 'message')
    #can_delete = True # Allow deleting inline objects

class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'message')
    list_filter = ('name', 'email')
    search_fields = ('name', 'email')
    ordering = ('name', 'email')
    #inlines = [ContactInline]

admin.site.register(Contact, ContactAdmin)

class UserAdmin(admin.ModelAdmin):
    list_display = ('name',)
    list_filter = ('name',)
    search_fields = ('name',)
    ordering = ('name',)

admin.site.register(User, UserAdmin)
