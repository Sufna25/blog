from django.shortcuts import render,redirect,get_object_or_404
from .forms import SignupForm
from .models import Blog,User
from django.views.decorators.cache import never_cache
from .forms import BlogForm
from .decerator import verifyadmin

@never_cache
def signup(request):
    if request.method == "POST":
        print(request.POST)
        form = SignupForm(request.POST)
        if form.is_valid():
            user=form.save()
            request.session['user_id'] = user.id
            request.session['is_admin'] = True if user.is_admin else False

            return redirect('home') 
        else:
            print(form.errors)
    else:
        form = SignupForm()
        print(form)
    return render(request, 'signup.html', {'form': form})

@never_cache
def loginpage(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(username)
        print(password)
        user = User.objects.filter(username=username, password=password).first()
        print(user)
        if user:
            print("User ind")
            if user.is_blocked:
                return render(request, 'login.html', {"error": "Your account is blocked"})

            else :

                if user.is_admin :
                    request.session['user_id'] = user.id
                    print("admin aaaaaaaaaa")
                    return redirect('user_list')
                else :
                    print("admin alla")

                    request.session['user_id'] = user.id
                
                # request.session['is_admin'] = True if user.is_admin else False

                    return redirect('home')
    return render(request, 'login.html')


@never_cache
def home(request):
    user = request.session.get('user_id')
    if not user:
        return redirect('loginpage')
    blogs = Blog.objects.all()
    return render(request, 'home.html', {'blogs': blogs,})

def blog_detail(request, id):
    blog = get_object_or_404(Blog, id=id)
    return render(request, "single_blog.html", {"blog": blog})

def view_blog(request):
    return render (request,'single_blog.html')


def add_blog(request):
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES) 
        user_id=request.session.get('user_id')
        user=User.objects.filter(id=user_id).first()
        print(user)
        if form.is_valid():
            before = form.save(commit=False)
            before.user=user
            before.save()
            return redirect('home')  # redirect after saving
        print(form.errors)
    else:
        form = BlogForm()

    return render(request, 'add_blog.html', {'form': form})


def edit_blog(request, id):
    blog = get_object_or_404(Blog, id=id)
    form = BlogForm(request.POST or None, request.FILES or None, instance=blog)

    if form.is_valid():
        form.save()
        return redirect('home')

    return render(request, 'add_blog.html', {'form': form})



def delete_blog(request, id):
    blog = get_object_or_404(Blog, id=id)
    blog.delete()
    return redirect('home')

@never_cache
def logout(request):
    request.session.flush()   # removes all session data
    return redirect('loginpage')

@verifyadmin
def block_user(request, id):
    user = get_object_or_404(User, id=id)
    user.is_blocked = True
    user.save()
    return redirect('user_list')   # admin user list page


@verifyadmin
def unblock_user(request, id):
    user = get_object_or_404(User, id=id)
    user.is_blocked = False
    user.save()
    return redirect('user_list')


def post_list(request):
    user_id=request.session.get('user_id')
    if not user_id:
        return redirect('loginpage')
        
    posts=Blog.objects.filter(user_id=user_id)
    return render(request,'post_list.html',{'posts':posts})

@verifyadmin
def user_list(request):
    users=User.objects.filter(is_admin=False)
    return render(request,'user_list.html',{'users':users})

    