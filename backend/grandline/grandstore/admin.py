from django.contrib import admin
from .models import Figure, CollectionItem, User


@admin.register(Figure)
class FigureAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'series',
        'created_at'
    )

    search_fields = ('series','name')

    list_filter = ('series',)


@admin.register(CollectionItem)
class CollectionAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'user',
        'figure',
        'quantity'
    )

    search_fields = ('user','figure')

    list_filter = ('user',)

@admin.register(User)
class UserAdmin(admin.ModelAdmin):

    list_display = ('username', 'telegram_id')

    search_fields = ('username',)

    list_filter = ('username',)
