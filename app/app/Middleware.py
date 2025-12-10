import json
from django.http import JsonResponse


def simple_middleware(get_response):
    def middleware(request):
        try:
            if request.method=='POST' or  request.path == "/data_post/":
               body=json.loads(request.body)
               number=body.get("number")
               
        except ValueError:
                return JsonResponse({"error": "number must be an integer"}, status=400)     

        
        response = get_response(request)

        return response

    return middleware