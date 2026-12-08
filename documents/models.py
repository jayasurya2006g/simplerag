
import uuid

from django.db import models
from django.conf import settings
from pgvector.django import VectorField


class Document(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="documents",
        null=True,
        blank=True
    )

    title = models.CharField(max_length=255)
    file = models.FileField(upload_to="documents/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class DocumentChunk(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    document = models.ForeignKey(
        Document,
        on_delete=models.CASCADE,
        related_name="chunks"
    )

    content = models.TextField()
    chunk_number = models.PositiveIntegerField()

    embedding = VectorField(dimensions=384)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["chunk_number"]
        unique_together = ("document", "chunk_number")

    def __str__(self):
        return f"{self.document.title} - Chunk {self.chunk_number}"
