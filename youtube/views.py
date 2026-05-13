from django.shortcuts import render, redirect, get_object_or_404
from .forms import VideoForm, RegistrationForm, LoginForm
from  .util import extract_video_id, analyze_video
from .key import get_video_data
from .models import LinkAnalyzer
from django.contrib.auth import authenticate, login, logout
# Create your views here.

def home(request):
    form = VideoForm()
    result = 0

    if request.method == 'POST':
        form = VideoForm(request.POST)
        if form.is_valid():
            url = form.cleaned_data['youtube_url']

            video_id = extract_video_id(url)
            video_data = get_video_data(video_id)

            if video_data:
                analysis = analyze_video(video_data['title'], video_data['description'], video_data['views'])

                result, created = LinkAnalyzer.objects.update_or_create(
                    user = request.user,
                    video_id=video_id,
                    youtube_url = url,
                    defaults={
                        "title":video_data['title'],
                        "description": video_data["description"],

                        "views": video_data["views"],
                        "likes": video_data["likes"],
                        "comments": video_data["comments"],

                        "channel": video_data["channel"],
                        "created_at": video_data["created_at"],

                        "hook_score": analysis["hook_score"],
                        "engagement_score": analysis["engagement_score"],
                        "viral_score": analysis["viral_score"],

                    }

                )
    return render(request, "youtube\home.html", {
        "form": form,
        "result": result
    })

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    
    form = RegistrationForm()
    return render(request,"youtube/register.html",{"form":form})

def log_in(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                form.add_error(None, "Invalid username or password")
    
    form = LoginForm()
    return render(request, "youtube/login.html", {"form":form})

def log_out(request):
    logout(request)
    return redirect('login')

            

        



