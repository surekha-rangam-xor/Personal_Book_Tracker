from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, BookForm
from .models import Book,BookActivity
from django.db.models import Q
from django.contrib import messages
from django.core.cache import cache
from django.http import JsonResponse
 
 

 
@login_required
def home(request):
    cache_key = f'book_summary_user_{request.user.id}'
 
    summary = cache.get(cache_key)
 
    if summary is None:
        books = Book.objects.filter(user=request.user)
 
        summary = {
            'total_books': books.count(),
            'reading_books': books.filter(status='reading').count(),
            'completed_books': books.filter(status='completed').count(),
            'want_to_read_books': books.filter(status='want_to_read').count(),
        }
 
        cache.set(cache_key, summary, timeout=300)

        activities = BookActivity.objects.filter(
    user=request.user
).order_by('-timestamp')[:10]
 
    return render(request, 'books/home.html', {
    'summary': summary,
    'activities': activities
})

def register(request):
 
    if request.method == 'POST':
 
        form = RegisterForm(request.POST)
 
        if form.is_valid():
            form.save()
            return redirect('login')
 
    else:
        form = RegisterForm()
 
    return render(request, 'books/register.html', {
        'form': form
    })

@login_required
def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
 
        if form.is_valid():
            book = form.save(commit=False)
            book.user = request.user
            book.save()
 
            messages.success(request, 'Book added successfully!')
            return redirect('home')
 
        else:
            messages.error(request, 'Please correct the errors below.')
 
    else:
        form = BookForm()
 
    return render(request, 'books/add_book.html', {'form': form})


@login_required
def my_books(request):
 
    search_query = request.GET.get('q', '').strip()
    selected_status = request.GET.get('status', '')
 
    books = Book.objects.filter(user=request.user)
 
    # Search by title or author
    if search_query:
        books = books.filter(
            Q(title__icontains=search_query) |
            Q(author__icontains=search_query)
        )
 
    # Filter by reading status
    if selected_status in ['want_to_read', 'reading', 'completed']:
        books = books.filter(status=selected_status)
 
    books = books.order_by('-created_at')
 
    context = {
        'books': books,
        'search_query': search_query,
        'selected_status': selected_status,
    }
 
    return render(request, 'books/my_books.html', context)

@login_required
def edit_book(request, book_id):
 
    book = get_object_or_404(
        Book,
        id=book_id,
        user=request.user
    )
 
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
 
        if form.is_valid():
            form.save()
 
            messages.success(request, 'Book updated successfully!')
            return redirect('my_books')
 
        else:
            messages.error(request, 'Please correct the errors below.')
 
    else:
        form = BookForm(instance=book)
 
    return render(
        request,
        'books/edit_book.html',
        {'form': form, 'book': book}
    )


@login_required
def delete_book(request, book_id):
 
    book = get_object_or_404(
        Book,
        id=book_id,
        user=request.user
    )
 
    if request.method == 'POST':
        book.delete()
 
        messages.success(request, 'Book deleted successfully!')
        return redirect('my_books')
 
    return render(
        request,
        'books/delete_book.html',
        {'book': book}
    )

@login_required
def book_summary_api(request):
    books = Book.objects.filter(user=request.user)
 
    data = {
        'total_books': books.count(),
        'reading_books': books.filter(status='reading').count(),
        'completed_books': books.filter(status='completed').count(),
        'want_to_read_books': books.filter(status='want_to_read').count(),
    }
 
    return JsonResponse(data)