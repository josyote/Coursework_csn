from django.db import models

# Create your models here.
class Layer(models.Model):
    name = models.CharField(max_length=100, verbose_name="Name")
    number = models.IntegerField(verbose_name="Layer number")
    description = models.TextField(verbose_name="Description")

    class Meta:
        ordering = ['number']

    def __str__(self):
        return f"Layer {self.number} - {self.name}"


class Protocol(models.Model):
    name = models.CharField(max_length=100, verbose_name="Protocol name")
    full_name = models.CharField(max_length=200, verbose_name="Full name")
    layer = models.ForeignKey(Layer, on_delete=models.CASCADE, related_name='protocols', verbose_name="Layer")
    port = models.IntegerField(null=True, blank=True, verbose_name="Default port")
    description = models.TextField(verbose_name="Description")
    how_it_works = models.TextField(verbose_name="How it works")
    example = models.TextField(blank=True, verbose_name="Example")

    class Meta:
        ordering = ['layer__number', 'name']

    def __str__(self):
        return self.name


class RelatedProtocol(models.Model):
    protocol_source = models.ForeignKey(Protocol, on_delete=models.CASCADE, related_name='related_as_source', verbose_name="Source protocol")
    protocol_target = models.ForeignKey(Protocol, on_delete=models.CASCADE, related_name='related_as_target', verbose_name="Target protocol")
    relation_type = models.CharField(max_length=100, verbose_name="Relation type")

    def __str__(self):
        return f"{self.protocol_source.name} -> {self.protocol_target.name} ({self.relation_type})"
