from django.http import HttpResponse
from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt




arr=[1,2,3,4,5]

def home(request):
    # return HttpResponse("<h1>Welcome to the Home Page</h1>")
   
    return JsonResponse({"message": "Welcome to the Home Page", "numbers": arr})

@csrf_exempt

def data_post(request):
    if request.method == "POST":
        body = json.loads(request.body)
        print(body)
        val = int(body.get("number"))
        arr.append(val)

        return JsonResponse({"message": "Data posted successfully", "numbers": arr})

@csrf_exempt


def data_update(request):
    if request.method == "PUT":
        body=json.loads(request.body)
        update_val=body.get("number")
        index=body.get("index")
        
        arr[index]=update_val
        return JsonResponse({"message": "Data updated successfully", "numbers": arr})


@csrf_exempt


def data_delete(request):
    if request.method == "DELETE":
        arr.pop()
    return JsonResponse({"message": "Data deleted successfully", "numbers": arr})