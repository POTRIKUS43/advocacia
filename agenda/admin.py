from django.contrib import admin
from .models import Compromisso

@admin.register(Compromisso)
class CompromissoAdmin(admin.ModelAdmin):
    list_display = ('descricao', 'cliente', 'processo', 'data_hora', 'concluido')
    list_filter = ('concluido', 'data_hora')
    search_fields = ('descricao', 'cliente__nome', 'processo__numero_processo')
    date_hierarchy = 'data_hora'
    ordering = ('-data_hora',)
