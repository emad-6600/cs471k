from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Book, Student, Address
from django.db.models import Count, Sum, Avg, Max, Min, F, Value
from django.db.models import Q
from .models import Publisher
from .forms import BookForm
from django.shortcuts import get_object_or_404






def lab9_task1(request):
    total = Book.objects.aggregate(total=Sum('quantity'))['total']

    if total:
        books = Book.objects.annotate(
            percentage=F('quantity') * 100.0 / total
        )
    else:
        books = Book.objects.annotate(
            percentage=Value(0.0)
        )

    return render(request, 'bookmodule/lab9_task1.html',
                  {'books': books})


def lab9_task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum('book__quantity')
    )

    return render(request, 'bookmodule/lab9_task2.html',
                  {'publishers': publishers})

def lab9_task3(request):
    publishers = Publisher.objects.annotate(
        oldest_book=Min('book__pubdate')
    )

    return render(request, 'bookmodule/lab9_task3.html',
                  {'publishers': publishers})

def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price')
    )

    return render(request, 'bookmodule/lab9_task4.html',
                  {'publishers': publishers})


def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        book_count=Count('book', filter=Q(book__rating__gte=4)),
        total_quantity=Sum('book__quantity', filter=Q(book__rating__gte=4), default=0)
    )

    return render(request, 'bookmodule/lab9_task5.html',
                  {'publishers': publishers})

def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        book_count=Count('book', filter=Q(
            book__price__gt=50,
            book__quantity__lt=5,
            book__quantity__gte=1
        ))
    )

    return render(request, 'bookmodule/lab9_task6.html',
                  {'publishers': publishers})



#//
def listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/listbooks.html',
                  {'books': books})

def addbook(request):
    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('listbooks')
    else:
        form = BookForm()

    return render(request, 'bookmodule/addbook.html',
                  {'form': form})

def editbook(request, book_id):
    selected_book = Book.objects.get(pk=book_id)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=selected_book)

        if form.is_valid():
            form.save()
            return redirect('listbooks')
    else:
        form = BookForm(instance=selected_book)

    return render(request, 'bookmodule/editbook.html',
                  {'form': form})


def deletebook(request, book_id):
    selected_book = get_object_or_404(Book, pk=book_id)

    if request.method == 'POST':
        selected_book.delete()

    return redirect('listbooks')























def index(request):
    return render(request, "bookmodule/index.html")


def index2(request, val1=0):
    return HttpResponse("value1 = " + str(val1))


def viewbook(request, bookId):
    return render(request, "bookmodule/one_book.html")


def list_books(request):
    return render(request, "bookmodule/list_books.html")


def aboutus(request):
    return render(request, "bookmodule/aboutus.html")


def links(request):
    return render(request, 'bookmodule/links.html')


def text_formatting(request):
    return render(request, 'bookmodule/text_formatting.html')

def listing(request):
    return render(request, 'bookmodule/listing.html')
def tables(request):
    return render(request, 'bookmodule/tables.html')



def search(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        # now filter
        books = __getBooksList()
        newBooks = []
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower(): contained = True
            if not contained and isAuthor and string in item['author'].lower():contained = True
            
            if contained: newBooks.append(item)
            return render(request, 'bookmodule/bookList.html', {'books':newBooks})

    return render(request, "bookmodule/search.html")

def __getBooksList():
 book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'}
 book2 = {'id':56788765,'title':'Reversing: Secrets of Reverse Engineering', 'author':'E. Eilam'}
 book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'Andriy Burkov'}
 return [book1, book2, book3]



def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='python')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})


def complex_query(request):
    mybooks = Book.objects.filter(
    author__isnull=False).filter(
    title__icontains='django').filter(edition__gte=2
    ).exclude(
        
    price__lte=90
    )[:10]

    if len(mybooks) >= 1:
        return render(request, 'bookmodule/bookList.html', {'books': mybooks})
    else:
        return render(request, 'bookmodule/index.html')



def task1(request):
          books = Book.objects.filter(Q(price__lte=80))
          return render(request, 'bookmodule/lab8.html', {'books': books})

def task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) &
        (
            Q(title__icontains='qu') |
          Q(author__icontains='qu')
          )
    )
    return render(request, 'bookmodule/lab8.html', {'books': books})

def task3(request):
    books = Book.objects.filter(
        Q(edition__lte=3) &
        (~Q(title__icontains='qu') |
          ~Q(author__icontains='qu'))
    )

    return render(request, 'bookmodule/lab8.html', {'books': books})

def task4(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'bookmodule/lab8.html', {'books': books})

def task5(request):
    result = Book.objects.aggregate(
        total_books=Count('id'),
        total_price=Sum('price'),
        average_price=Avg('price'),
        maximum_price=Max('price'),
        minimum_price=Min('price')
    )

    return render(request, 'bookmodule/lab8t5.html', {'result': result})

def task7(request):

    students = Student.objects.values( 'address__city' ).annotate(
        total=Count('id')
    )

    return render(request, 'bookmodule/lab8t7.html', {'students': students})
    
    


