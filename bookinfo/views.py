import requests
from django.shortcuts import render, redirect
from django.contrib import messages

def home(request):
    return render(request, "booklist.html")

def viewbooks(request):
    # The URL of the API you want to consume
    url = 'http://127.0.0.1:8000/books/' 
    
    # 1. Make the request
    response = requests.get(url)
    
    # 2. Convert the response to JSON (a Python list/dict)
    books = response.json()
    

    # 3. Pass it to your template
    return render(request, 'booklist.html', {'books': books})


def addbook(request):
    if request.method == "POST":
        # 1. Grab data from the HTML form (based on 'name' attributes)
        payload = {
            "name": request.POST.get("bname"),
            "author": request.POST.get("author"),
            "price": request.POST.get("price"),
            "description": request.POST.get("description"),
        }
        print("payload", payload)
        url = 'http://127.0.0.1:8000/books/' 

        # 2. Send the data to the API
        # Replace 'your_username' and 'your_password' with real credentials
        #ayo162, 1234
        try:
            response = requests.post(url, data=payload, auth=('username', 'psw'))
            
            # 3. Check if the API successfully created the book
            if response.status_code == 201:
                messages.success(request, "Book added successfully!")
                return redirect('viewbooks') # Redirect to your list view
            else:
                # If the API sent back validation errors, display them
                messages.error(request, f"Failed to add book: {response.text}")
        
        except requests.exceptions.ConnectionError:
            messages.error(request, "Could not connect to the API server.")

    return render(request, 'addbook.html')

def deletebook(request, id):
    print("id", id)
    url = f'http://127.0.0.1:8000/books/{id}/' 
        
        # 2. Send the DELETE request
        # Remember to include auth if your API is protected
    response = requests.delete(url, auth=('username', 'psw'))
        
        # 3. Check the result
    if response.status_code == 204: # 204 is the standard 'No Content' success code
            messages.success(request, "Book deleted successfully!")
    else:
            messages.error(request, f"Failed to delete: {response.status_code}")
            
    return redirect('viewbooks') # Always redirect back to the list
