from rest_framework.views import APIView
from rest_framework.response import Response

from api.models import Quote
from api.serializers import QuoteSerializer

class QuotesView(APIView): #validates
    def post(self, request):
        serializer = QuoteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

    def get(self, request, id=None):
        if id is not None:
            quote = self.get_object(id)
            if quote is None:
                return Response({"error": "Quote not found."}, status=404)
            serializer = QuoteSerializer(quote)
            return Response(serializer.data)  
        
        quotes = Quote.objects.all()
        serializer = QuoteSerializer(quotes, many=True)
        return Response(serializer.data)
    
    
    def get_object(self, id=None): #helper
        try:
            return Quote.objects.get(id=id)
        except Quote.DoesNotExist:
            return None
    
    