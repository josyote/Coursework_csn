from django.contrib import admin


from .models import Layer, Protocol, RelatedProtocol


class ProtocolInline(admin.TabularInline):
    model = Protocol
    extra = 1
    fields = ['name', 'port']


@admin.register(Layer)
class LayerAdmin(admin.ModelAdmin):
    list_display = ['name', 'number']
    list_display_links = ['name']
    search_fields = ['name', 'description']
    inlines = [ProtocolInline]


class RelatedProtocolInline(admin.TabularInline):
    model = RelatedProtocol
    fk_name = 'protocol_source'
    extra = 1
    fields = ['protocol_target', 'relation_type']


@admin.register(Protocol)
class ProtocolAdmin(admin.ModelAdmin):
    list_display = ['name', 'full_name', 'layer', 'port']
    list_display_links = ['name']
    list_filter = ['layer']
    search_fields = ['name', 'full_name', 'description']
    inlines = [RelatedProtocolInline]


@admin.register(RelatedProtocol)
class RelatedProtocolAdmin(admin.ModelAdmin):
    list_display = ['protocol_source', 'protocol_target', 'relation_type']
    list_filter = ['relation_type']
    search_fields = ['protocol_source__name', 'protocol_target__name']
