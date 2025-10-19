from django.contrib import admin
from .models import Processo

@admin.register(Processo)
class ProcessoAdmin(admin.ModelAdmin):
    list_display = (
        'numero_processo',
        'cliente',
        'tipo_acao',
        'status',
        'data_abertura',
        'data_encerramento'
    )
    list_filter = ('status', 'comarca', 'vara')
    search_fields = ('numero_processo', 'cliente__nome', 'tipo_acao', 'comarca', 'vara')
    date_hierarchy = 'data_abertura'
    ordering = ('-data_abertura',)
