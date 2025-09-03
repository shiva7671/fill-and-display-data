from django.contrib import admin
from testapp.models import MovieModel

class MovieModelAdmin(admin.ModelAdmin):

    list_display=["movie_name","date","rating"]
    search_fields=["movie_name","rating"]
admin.site.register(MovieModel,MovieModelAdmin)