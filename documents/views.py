import os
from rest_framework.views import APIView
from rest_framework import status
from .serializers import DocumentSerializer
from documents import services
from rest_framework.response import Response

class DocumentUploadView(APIView):
    def post(self, request):
        
        try:
            serializer = DocumentSerializer(data=request.data)
            if serializer.is_valid():
                document = serializer.save()
                file_path = document.file.path

                text = services.extract_text(file_path=file_path)

                if not text.strip():
                    return Response({"error" : "Could not extract text from file"} , status=status.HTTP_400_BAD_REQUEST)
                
                return Response({
                   "message": "File uploaded and processed successfully",
                   "id": document.id,
                   "filename": os.path.basename(file_path),
                   "extracted_text_preview": text[:500]  
                }, status=status.HTTP_201_CREATED)
            
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
                               
        except Exception as e:
            return Response({"error" : str(e)} , status=status.HTTP_500_INTERNAL_SERVER_ERROR)
