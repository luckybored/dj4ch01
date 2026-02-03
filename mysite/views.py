from django.shortcuts import render,redirect
from django.http import HttpResponse
from mysite.models import Post
from datetime import datetime

def homepage(request):
    posts = Post.objects.all()
    now = datetime.now()
    return render(request,"index.html",locals())

def showpost(request, slug):
    try:
        # 使用filter().first()避免MultipleObjectsReturned异常
        post = Post.objects.filter(slug=slug).first()
        if post:
            return render(request, 'post.html', {'post': post})
        else:
            return redirect("/")
    except Exception as e:
        print("错误: " + str(e))
        return redirect("/")