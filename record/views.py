from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.http import require_http_methods
from .forms import BookForm
from .models import Book

def home(request):
    """Display home page landing page only"""
    return render(request, 'home.html')


@login_required(login_url='login')
def book_detail(request, pk):
    """Display detailed view of a single book"""
    book = get_object_or_404(Book, pk=pk)
    
    # Get related books by genre
    related_books = Book.objects.filter(genre=book.genre).exclude(pk=pk)[:3]
    
    context = {
        'book': book,
        'related_books': related_books,
    }
    return render(request, 'book_detail.html', context)


@login_required(login_url='login')
def addbook(request):
    """Handle adding new book to library"""
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book added successfully!')
            return redirect('book_list')
    else:
        form = BookForm()
    
    return render(request, 'addbook.html', {'form': form, 'title': 'Add New Book'})


@login_required(login_url='login')
def viewbooks(request):
    """Display all books in library with search functionality"""
    books = Book.objects.all()
    
    # Search functionality
    search = request.GET.get('search', '')
    if search:
        books = books.filter(
            title__icontains=search
        ) | books.filter(
            author__icontains=search
        ) | books.filter(
            genre__icontains=search
        )
    
    # Sorting functionality
    sort = request.GET.get('sort', '-created_at')
    books = books.order_by(sort)
    
    context = {
        'books': books,
        'search': search,
        'total_books': Book.objects.count(),
    }
    return render(request, 'viewsbook.html', context)

@login_required(login_url='login')

def edit_book(request, pk):
    """Handle editing existing book"""
    book = get_object_or_404(Book, pk=pk)
    
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book updated successfully!')
            return redirect('book_list')
    else:
        form = BookForm(instance=book)
    
    return render(request, 'addbook.html', {'form': form, 'title': 'Edit Book', 'book': book})

@login_required(login_url='login')

def delete_book(request, pk):
    """Handle deleting book"""
    book = get_object_or_404(Book, pk=pk)
    
    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Book deleted successfully!')
        return redirect('book_list')
    
    return render(request, 'confirm_delete.html', {'book': book})


@require_http_methods(["GET", "POST"])
def user_login(request):
    """Handle user login"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'login.html')


@require_http_methods(["GET", "POST"])
def user_logout(request):
    """Handle user logout"""
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'You have been logged out successfully!')
        return redirect('home')
    
    return render(request, 'logout.html')


def user_register(request):
    """Handle user registration"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        
        # Validation
        if not username or not email or not password:
            messages.error(request, 'All fields are required.')
            return redirect('register')
        
        if password != password_confirm:
            messages.error(request, 'Passwords do not match.')
            return redirect('register')
        
        if len(password) < 6:
            messages.error(request, 'Password must be at least 6 characters.')
            return redirect('register')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
            return redirect('register')
        
        # Create user
        user = User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, 'Account created successfully! Please log in.')
        return redirect('login')
    
    return render(request, 'register.html')
