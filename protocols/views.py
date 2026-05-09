
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Layer, Protocol


def home(request):
    """Home page - displays presentation of TCP/IP and layers overview."""
    layers = Layer.objects.all()
    protocol_count = Protocol.objects.count()
    popular_protocols = Protocol.objects.all()[:6]
    context = {
        'layers': layers,
        'protocol_count': protocol_count,
        'popular_protocols': popular_protocols,
    }
    return render(request, 'protocols/home.html', context)


def protocol_list(request):
    """List all protocols with optional filtering by layer."""
    layer_filter = request.GET.get('layer')
    protocols = Protocol.objects.select_related('layer').all()

    if layer_filter:
        protocols = protocols.filter(layer_id=layer_filter)

    layers = Layer.objects.all()
    context = {
        'protocols': protocols,
        'layers': layers,
        'selected_layer': int(layer_filter) if layer_filter else None,
    }
    return render(request, 'protocols/protocol_list.html', context)


def protocol_detail(request, pk):
    """Display detailed information about a specific protocol."""
    protocol = get_object_or_404(
        Protocol.objects.select_related('layer'),
        pk=pk
    )
    related_protocols = protocol.related_as_source.select_related('protocol_target')
    context = {
        'protocol': protocol,
        'related_protocols': related_protocols,
    }
    return render(request, 'protocols/protocol_detail.html', context)


def search(request):
    """Search protocols by name, full name, or description."""
    query = request.GET.get('q', '')
    results = []

    if query:
        results = Protocol.objects.select_related('layer').filter(
            Q(name__icontains=query) |
            Q(full_name__icontains=query) |
            Q(description__icontains=query)
        )

    context = {
        'query': query,
        'results': results,
    }
    return render(request, 'protocols/search_results.html', context)


def about(request):
    """About page."""
    return render(request, 'protocols/about.html')

