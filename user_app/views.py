from django.contrib.auth import get_user_model
from django.shortcuts import render,redirect
from django.contrib.auth import login, logout
from .forms import LoginForm, RegisterForm


def login_user(request):

    if request.user.is_authenticated:
        return redirect('blog:home')

    form = LoginForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            login(request, form.user)
            return redirect('blog:home')


    return render(request , 'user_app/login.html' , {'form':form})



def logout_view(request):
    logout(request)
    return redirect('blog:home')



def register_user(request):
    if request.user.is_authenticated:
        return redirect('blog:home')

    form = RegisterForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            phone_number = form.cleaned_data.get('phone_number')
            username = form.cleaned_data.get('username')
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            user = get_user_model().objects.create_user(
                phone_number=phone_number,
                username=username,
                email=email,
                password=password,
            )

            login(request, user)

            return redirect('blog:home')

        else:
            form.add_error(None , "something went wrong")

    return render(request , 'user_app/register.html' , {'form':form})


def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect('user:login')

    context = {
        'comment_count': request.user.comments.count(),
        'liked_count': request.user.likes.count(),
        'recent_comments': request.user.comments.select_related(
            'article'
        ).order_by('-created')[:4],
        'saved_articles': request.user.likes.select_related(
            'article'
        ).order_by('-pk')[:4],
    }
    return render(request, 'user_app/dashboard.html', context)
