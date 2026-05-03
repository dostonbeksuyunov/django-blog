from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Comment
from django.contrib.auth.decorators import login_required

def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'posts/list.html', {'posts': posts})


def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'posts/detail.html', {'post': post})


@login_required
def post_create(request):
    if request.method == 'POST':
        title = request.POST['title']
        content = request.POST['content']
        Post.objects.create(
            title=title,
            content=content,
            author=request.user
        )
        return redirect('post_list')

    return render(request, 'posts/create.html')


@login_required
def post_delete(request, id):
    post = get_object_or_404(Post, id=id)

    if request.user == post.author:
        post.delete()

    return redirect('post_list')


@login_required
def add_comment(request, id):
    post = get_object_or_404(Post, id=id)

    if request.method == 'POST':
        text = request.POST['text']
        Comment.objects.create(
            post=post,
            user=request.user,
            text=text
        )

    return redirect('post_detail', id=post.id)