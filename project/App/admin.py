from django.contrib import admin
from .models import Movies
from import_export.admin import ImportExportActionModelAdmin

# Register your models here.
admin.site.register(Movies,ImportExportActionModelAdmin)