from django.contrib import admin
from .models import Socio, Banco, Lancamento


@admin.register(Socio)
class SocioAdmin(admin.ModelAdmin):
    list_display = ("nome", "email", "telefone")
    search_fields = ("nome", "email")
    ordering = ("nome",)


@admin.register(Banco)
class BancoAdmin(admin.ModelAdmin):
    list_display = ("nome", "socio_responsavel", "resultado_final", "status")
    search_fields = ("nome",)
    list_filter = ("socio_responsavel",)
    ordering = ("nome",)


@admin.register(Lancamento)
class LancamentoAdmin(admin.ModelAdmin):
    list_display = ("tipo", "categoria_despesa", "valor", "cliente", "banco", "data")
    list_filter = ("tipo", "banco", "categoria_despesa")  # permite filtrar por tipo e categoria
    search_fields = (
        "categoria_despesa",  # permite buscar pelo nome da despesa (ex: Água, Luz)
        "descricao",
        "cliente__nome",
        "processo__numero",
    )
    ordering = ("-data",)
    list_per_page = 25
