import requests
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger


def home(request):
    return render(request, "booklist.html")

def viewbooks(request):
    url = 'http://127.0.0.1:8000/books/' 
    
    try:
        response = requests.get(url)
        books_list = response.json() # This is your full list from the API
    except requests.exceptions.RequestException:
        books_list = []

    # --- Pagination Logic ---
    # Show 4 books per page
    paginator = Paginator(books_list, 3) 
    
    # Get the page number from the URL (e.g., ?page=2)
    page_number = request.GET.get('page')
    
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        # If page is not an integer, deliver first page.
        page_obj = paginator.page(1)
    except EmptyPage:
        # If page is out of range, deliver last page of results.
        page_obj = paginator.page(paginator.num_pages)

    return render(request, 'booklist.html', {'page_obj': page_obj})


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
            response = requests.post(url, data=payload, auth=('username', 'pass'))
            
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

def editbook(request, id):
    url = f'http://127.0.0.1:8000/books/{id}/'
    auth_credentials = ('username', 'pass')

    # --- PART 1: Handle the Update (POST) ---
    if request.method == "POST":
        payload = {
            "name": request.POST.get("bname"),
            "author": request.POST.get("author"),
            "price": request.POST.get("price"),
            "description": request.POST.get("description"),
        }
        response = requests.put(url, json=payload, auth=auth_credentials)
        if response.status_code == 200:
            messages.success(request, "Book updated Successfully!")
            return redirect('viewbooks')
        else:
            messages.error(request, "Update failed.")

    # --- PART 2: Display the current data (GET) ---
    try:
        response = requests.get(url, auth=auth_credentials)
        if response.status_code == 200:
            book_data = response.json()  # This turns the API response into a dictionary
        else:
            messages.error(request, "Could not find that book.")
            return redirect('viewbooks')
    except requests.exceptions.RequestException:
        return render(request, 'error.html', {"message": "API Offline"})

    return render(request, 'editbook.html', {'book': book_data})
      


def deletebook(request, id):
    print("id", id)
    url = f'http://127.0.0.1:8000/books/{id}/' 
        
        # 2. Send the DELETE request
        # Remember to include auth if your API is protected
        # ayo162, 1234
    response = requests.delete(url, auth=('username', 'pass'))
        
        # 3. Check the result
    if response.status_code == 204: # 204 is the standard 'No Content' success code
            messages.success(request, "Book deleted successfully!")
    else:
            messages.error(request, f"Failed to delete: {response.status_code}")
            
    return redirect('viewbooks') # Always redirect back to the list
