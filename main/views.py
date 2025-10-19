from django.contrib.auth import logout
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import PersonalInfo, UserProfile
from portfolio.models import Project
from blog.models import Post
from .forms import CustomUserCreationForm, ProfileForm  # اضافه شد


def register_view(request):
    if request.user.is_authenticated:
        return redirect('profile')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()

            # لاگین کاربر بعد از ثبت‌نام
            login(request, user)
            messages.success(request, 'ثبت‌نام با موفقیت انجام شد! به پروفایل خود خوش آمدید.')
            return redirect('profile')
        else:
            messages.error(request, 'لطفاً اطلاعات را صحیح وارد کنید.')
    else:
        form = CustomUserCreationForm()

    context = {
        'form': form,
        'personal_info': PersonalInfo.objects.first()
    }
    return render(request, 'account/signup.html', context)


def login_view(request):
    if request.user.is_authenticated:
        return redirect('profile')

    if request.method == 'POST':
        from django.contrib.auth.forms import AuthenticationForm
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'خوش آمدید {username}!')
                return redirect('profile')
        else:
            messages.error(request, 'نام کاربری یا رمز عبور اشتباه است.')
    else:
        from django.contrib.auth.forms import AuthenticationForm
        form = AuthenticationForm()

    # اضافه کردن استایل به فرم لاگین
    form.fields['username'].widget.attrs.update({
        'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition',
        'placeholder': 'نام کاربری یا ایمیل'
    })
    form.fields['password'].widget.attrs.update({
        'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition',
        'placeholder': 'رمز عبور'
    })

    context = {
        'form': form,
        'personal_info': PersonalInfo.objects.first()
    }
    return render(request, 'account/login.html', context)


@login_required
def edit_profile(request):
    try:
        user_profile = UserProfile.objects.get(user=request.user)
    except UserProfile.DoesNotExist:
        user_profile = UserProfile.objects.create(user=request.user)

    if request.method == 'POST':
        # آپدیت اطلاعات کاربر
        request.user.first_name = request.POST.get('first_name', '')
        request.user.last_name = request.POST.get('last_name', '')
        request.user.email = request.POST.get('email', '')
        request.user.save()

        # آپدیت پروفایل
        user_profile.bio = request.POST.get('bio', '')
        user_profile.phone = request.POST.get('phone', '')
        user_profile.github = request.POST.get('github', '')
        user_profile.linkedin = request.POST.get('linkedin', '')

        if 'avatar' in request.FILES:
            user_profile.avatar = request.FILES['avatar']

        user_profile.save()

        messages.success(request, 'پروفایل شما با موفقیت به‌روزرسانی شد.')
        return redirect('profile')

    context = {
        'user_profile': user_profile,
        'personal_info': PersonalInfo.objects.first(),
    }
    return render(request, ' main/edit_profile.html', context)

def logout_view(request):
    logout(request)
    messages.success(request, 'با موفقیت خارج شدید.')
    return redirect('home')


@login_required
def profile(request):
    try:
        user_profile = UserProfile.objects.get(user=request.user)
    except UserProfile.DoesNotExist:
        # اگر پروفایل وجود نداشت، ایجادش کن
        user_profile = UserProfile.objects.create(user=request.user)

    context = {
        'user_profile': user_profile,
    }
    return render(request, ' main/profile.html', context)



# ویوهای قبلی رو نگه دار
def home(request):
    personal_info = PersonalInfo.objects.first()
    featured_projects = Project.objects.filter(featured=True)[:3]
    recent_posts = Post.objects.filter(is_published=True)[:3]

    context = {
        'personal_info': personal_info,
        'featured_projects': featured_projects,
        'recent_posts': recent_posts,
    }
    return render(request, ' main/home.html', context)

def about(request):
    personal_info = PersonalInfo.objects.first()
    return render(request, ' main/about.html', {'personal_info': personal_info})


def contact(request):
    personal_info = PersonalInfo.objects.first()
    return render(request, ' main/contact.html', {'personal_info': personal_info})