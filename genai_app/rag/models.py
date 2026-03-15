from django.db import models
from pgvector.django import VectorField
from pgvector.django import VectorExtension


class DocumentChunk(models.Model):

    content = models.TextField()

    embedding = VectorField(
        dimensions=384
    )

    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.content[:50]
