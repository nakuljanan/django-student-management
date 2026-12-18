from django.shortcuts import render,redirect
from django.urls import path
from . import views
from .models import Student
from django.db.models import Avg,Min,Max,Count
from .forms import StudentForm
from django.core.paginator import Paginator
import csv
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404

@login_required
def home(request):
    
    query=request.GET.get('search')

    if query:
        students=Student.objects.filter(user=request.user,name__icontains=query)
    else:
        students=Student.objects.filter(user=request.user)

    sort=request.GET.get('sort')

    if sort=='name':
         students=students.order_by('name')

    elif sort=='name_desc':
         students=students.order_by('-name')

    elif sort=='age':
         students=students.order_by('age')

    elif sort=='age_desc':
         students=students.order_by('-age')
         

    paginator=Paginator(students,5)
    page_number=request.GET.get('page')
    page_obj=paginator.get_page(page_number)
    total_students = students.count()
    average_age = students.aggregate(Avg('age'))['age__avg']
    youngest_student = students.aggregate(Min('age'))['age__min']
    oldest_student = students.aggregate(Max('age'))['age__max']
    age_data=students.values('age').annotate(count=Count('id')).order_by('age')
    print("AGE DATA:",list(age_data))
    return render(request,'myapp/home.html',{
        'students':page_obj,
        'page_obj':page_obj,
        'total_students':total_students,
        'average_age':average_age,
        'youngest_student':youngest_student,
        'oldest_student':oldest_student,
        'age_data':list(age_data),
    })

@login_required

def student_detail(request,id):
     student=get_object_or_404(Student,id=id,user=request.user)

     return render(request,'myapp/student_detail.html',{'student':student})

@login_required
def export_students(request):
        students = Student.objects.filter(user=request.user)

        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="students.csv"'

        writer = csv.writer(response)

        writer.writerow(['ID', 'Name', 'Age', 'Email'])

        for student in students:
            writer.writerow([
                student.id,
                student.name,
                student.age,
                student.email
            ])

        return response
    # return render(request,'myapp/home.html',{'students':students})
    # students = Student.objects.all()
    # context = {
       
    #     'students': students,
    # }

    # return render(request,'myapp/home.html',{'students': students})


# urlpatterns=[
#     path('',views.home, name='home'),

# ]
@login_required
def add_student(request):
    if request.method == 'POST':
        form=StudentForm(request.POST, request.FILES)

        if form.is_valid():
            student=form.save(commit=False)
            student.user=request.user
            student.save()
            return redirect('home')
    else:
            form=StudentForm()

    return render(request,'myapp/add_student.html',{'form':form})
        # name = request.POST['name']
        # age = request.POST['age']
        # email = request.POST['email']

        # Student.objects.create(
        #     name=name,
        #     age=age,
        #     email=email
        # )
    #     return redirect('home')
    # return render(request, 'myapp/add_student.html')
@login_required
def edit_student(request, id):
    student=get_object_or_404(Student,id=id,user=request.user)

    if request.method == 'POST':
        student.name=request.POST['name']
        student.age=request.POST['age']
        student.email=request.POST['email']

        student.save()

        return redirect('home')
    return render(request,'myapp/edit_student.html',{
        'student':student
    })

@login_required
def delete_student(request,id):
    student=get_object_or_404(Student,id=id,user=request.user)

    if request.method=='POST':
        student.delete()
        return redirect('home')

    return render(request,'myapp/delete_student.html',{
        'student':student
    })

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'myapp/register.html', {
        'form': form
    })

@login_required
def profile(request):
    if request.method == 'POST':
        request.user.email = request.POST.get('email')
        request.user.save()
        return redirect('profile')

    return render(request, 'myapp/profile.html')

