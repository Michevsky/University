from django.shortcuts import render, get_object_or_404, redirect
from django.http import Http404
from .models import Article

def archive(request):
    return render(request, 'archive.html', {"posts": Article.objects.all()})

def get_article(request, article_id):
    post = get_object_or_404(Article, id=article_id)
    return render(request, 'article.html', {"post": post})
def create_post(request):
    if not request.user.is_authenticated:
        raise Http404

    if request.method == "POST":
        # обработка отправленной формы
        form = {
            'title': request.POST.get('title', ''),
            'text': request.POST.get('text', ''),
        }

        # проверяем, заполнены ли поля
        if form['title'] and form['text']:
            # проверка уникальности заголовка
            if Article.objects.filter(title=form['title']).exists():
                form['errors'] = "Статья с таким названием уже существует"
                return render(request, 'create_post.html', {'form': form})
            # создаём статью
            article = Article.objects.create(
                title=form['title'],
                text=form['text'],
                author=request.user
            )
            return redirect('get_article', article_id=article.id)
        else:
            # одно из полей не заполнено
            form['errors'] = "Не все поля заполнены"
            return render(request, 'create_post.html', {'form': form})
    else:
        # GET-запрос — просто показываем пустую форму
        return render(request, 'create_post.html', {})