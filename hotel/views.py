from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Branch, UserProfile
from django.core.paginator import Paginator

# PROGRAM 4 - Display hotel branches
def hotel_view(request):
    branches = Branch.objects.all()
    return render(request, 'hotel.html', {
        'branches': branches
    })


# PROGRAM 5 - READ
def branch_list(request):
    branches = Branch.objects.all()
    return render(request, 'hotel/branch_list.html',
                  {'branches': branches})


# PROGRAM 5 - CREATE
def add_branch(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        location = request.POST.get('location')
        rooms = request.POST.get('rooms')

        Branch.objects.create(
            name=name,
            location=location,
            rooms=rooms
        )

        return redirect('branch_list')

    return render(request, 'hotel/branch_form.html')


# PROGRAM 5 - UPDATE
def edit_branch(request, id):
    branch = get_object_or_404(Branch, id=id)

    if request.method == 'POST':
        branch.name = request.POST.get('name')
        branch.location = request.POST.get('location')
        branch.rooms = request.POST.get('rooms')
        branch.save()

        return redirect('branch_list')

    return render(request, 'hotel/branch_form.html',
                  {'branch': branch})


# PROGRAM 5 - DELETE
def delete_branch(request, id):
    branch = get_object_or_404(Branch, id=id)

    if request.method == 'POST':
        branch.delete()
        return redirect('branch_list')

    return render(request, 'hotel/branch_confirm_delete.html',
                  {'branch': branch})

# Signup
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'hotel/signup.html', {'form': form})


# Login
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'hotel/login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'hotel/login.html')


# Dashboard (only logged-in users can access)
@login_required(login_url='login')
def dashboard_view(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    return render(request, 'hotel/dashboard.html', {
        'profile': profile
    })


# Logout
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('dashboard')
def home_view(request):

    profile = None

    if request.user.is_authenticated:
        profile, created = UserProfile.objects.get_or_create(
            user=request.user
        )

    return render(request, 'hotel/home.html', {
        'profile': profile
    })


# PROGRAM 7 - Upload and Manage Profile Image

@login_required(login_url='login')
def profile_view(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        # Remove existing profile image
        if 'remove_image' in request.POST:

            if profile.profile_image:
                profile.profile_image.delete(save=False)
                profile.profile_image = None
                profile.save()

        # Upload or change profile image
        elif 'profile_image' in request.FILES:

            if profile.profile_image:
                profile.profile_image.delete(save=False)

            profile.profile_image = request.FILES['profile_image']
            profile.save()

        return redirect('home')

    return render(request, 'hotel/profile.html', {
        'profile': profile
    })
def branch_list(request):
    branches = Branch.objects.all().order_by('id')

    paginator = Paginator(branches, 5)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(request, 'hotel/paginated_branches.html', {
        'page_obj': page_obj
    })