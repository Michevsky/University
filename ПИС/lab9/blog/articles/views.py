from django.shortcuts import render, get_object_or_404, redirect
from django.http import Http404
from .models import Article
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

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
def register(request):
    if request.method == "POST":
        # получаем данные из формы
        username = request.POST.get('username', '')
        email = request.POST.get('email', '')
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        # проверка заполненности
        if not username or not password or not password2:
            return render(request, 'register.html', {'error': 'Не все поля заполнены'})

        if password != password2:
            return render(request, 'register.html', {'error': 'Пароли не совпадают'})

        # проверка уникальности username
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Пользователь с таким именем уже существует'})

        # создаём пользователя
        user = User.objects.create_user(username=username, email=email, password=password)
        # авторизуем пользователя сразу после регистрации (чтобы не просить входить)
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('archive')  # на главную
        else:
            # на всякий случай, если authenticate не сработал
            return redirect('archive')
    else:
        return render(request, 'register.html', {})
def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        if not username or not password:
            return render(request, 'login.html', {'error': 'Заполните все поля'})
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('archive')
        else:
            return render(request, 'login.html', {'error': 'Неправильное имя пользователя или пароль'})
    else:
        return render(request, 'login.html', {})