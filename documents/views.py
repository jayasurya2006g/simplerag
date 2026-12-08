from rest_framework import generics, status
from rest_framework.response import Response

from .models import Document
from .serializers import DocumentSerializer
from .services.extract import extract_text
from .services.storage import store_document_chunks


class DocumentUploadView(generics.CreateAPIView):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # document = serializer.save()
        document = serializer.save(user=request.user)

        try:
            extracted_text = extract_text(document.file.path)

            if not extracted_text:
                raise ValueError("No text could be extracted from PDF")

            total_chunks = store_document_chunks(
                document,
                extracted_text
            )

            return Response({
                "message": "PDF processed successfully",
                "document_id": str(document.id),
                "title": document.title,
                "total_characters": len(extracted_text),
                "total_chunks": total_chunks,
                "embeddings_stored": True
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            document.delete()

            return Response({
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)