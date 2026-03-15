from django.http import JsonResponse
from .services import search_similar_chunks

def ask_question(request):

    query = request.GET.get("query")

    results = search_similar_chunks(query)

    return JsonResponse({"results": results})