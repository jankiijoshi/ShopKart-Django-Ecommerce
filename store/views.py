from django.shortcuts import redirect, render
from . import models
from django.db.models import Q
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login as auth_login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url='login')
def home(request):
    return render(request,'home.html')

@login_required(login_url='login')
def create(request):
    
    categ=models.Category.objects.all()

    if request.method == "POST":

        c_name = request.POST.get("p_name")
        c_price = request.POST.get("p_price")
        c_desc = request.POST.get("p_desc")
        c_qty = request.POST.get("p_qty")

        c_img1 = request.FILES.get("p_img1")
        c_img2 = request.FILES.get("p_img2")
        c_img3 = request.FILES.get("p_img3")

        c_cat = request.POST.get("cat")
       
        
        ca=models.Category.objects.get(id=c_cat)
        # print("========",ca)
        # print("========",c_name)
        # print("========",c_price)
        # print("========",c_desc)
        # print("========",c_qty)
        # print("========",c_img1)
        # print("========",c_img2)
        # print("========",c_img3)
        # print("========",c_cat)
        
        models.Product.objects.create(
            name=c_name,
            price=c_price,
            desc=c_desc,
            qty=c_qty,
            img1=c_img1,
            img2=c_img2,
            img3=c_img3,
            cat=ca,
            
        )
        
        return redirect(show)
    
    return render(request,'add.html',{"categories":categ})

# @login_required(login_url='login')
def show(request):
    show_data=models.Product.objects.all()
    cat=models.Category.objects.all()
    ban=models.Banner.objects.first()
    
    search_prod=request.GET.get('Search') #Search these is the name we have given in html form->name->Search
    
    
    #If the user has entered something in the search box
    if search_prod:
        show_data=show_data.filter(name__icontains=search_prod)
        print("****************",search_prod)
        print("****************",show_data)
        
        # Search the entered value in topic, author, email and views
            # show_data=show_data.filter(
                
            #     # Search inside the topic
            #     Q(name__icontains=search_prod)|
            #     Q(qty__icontains=search_prod)|
            #     Q(cat__icontains=search_prod)
                
                # )
        
    
    return render(request,'show.html',{"shows":show_data,"cats":cat,"bans":ban})

@login_required(login_url='login')
def detail(request, id):

    data = models.Product.objects.get(id=id)

    return render(request, 'detail.html', {"data": data})

@login_required(login_url='login')
def update(request, id):

    data = models.Product.objects.get(id=id)
    categories = models.Category.objects.all()

    if request.method == "POST":

        # HTML ma name="p_name" mathi new product name lese
        # ane Product model na name field ma update karse
        data.name = request.POST.get("p_name")


        # HTML ma name="p_price" mathi new price lese
        # ane Product model na price field ma update karse
        data.price = request.POST.get("p_price")


        # HTML ma name="p_desc" mathi new description lese
        # ane Product model na desc field ma update karse
        data.desc = request.POST.get("p_desc")


        # HTML ma name="p_qty" mathi new quantity lese
        # ane Product model na qty field ma update karse
        data.qty = request.POST.get("p_qty")


        # HTML ma name="cat" mathi selected Category ni ID lese
        # cat ForeignKey che, etle ID ne cat_id ma assign kariye
        data.cat_id = request.POST.get("cat")


        # Jo user new Image 1 select kare to old image replace thase
        if request.FILES.get("p_img1"):
            data.img1 = request.FILES.get("p_img1")


        # Jo user new Image 2 select kare to old image replace thase
        if request.FILES.get("p_img2"):
            data.img2 = request.FILES.get("p_img2")


        # Jo user new Image 3 select kare to old image replace thase
        if request.FILES.get("p_img3"):
            data.img3 = request.FILES.get("p_img3")


        # Badha changes database ma save karse
        data.save()


        # Save thai gaya pachi show page par lai jase
        return redirect("show")

    return render(request, 'update.html', {
        "data": data,
        "categories": categories
    })
    
    
@login_required(login_url='login')
def delete(request,id):
    del_data=models.Product.objects.get(id=id)
    
    if del_data.img1:
        del_data.img1.delete(save=False) 
        
    if del_data.img2:
        del_data.img2.delete(save=False)
        
    if del_data.img3:
        del_data.img3.delete(save=False)
    
    del_data.delete()
    
    return redirect(show)

 #category part
 
def category_add(request):

    if request.method == "POST":

        c_name = request.POST.get("c_name")
        c_img = request.FILES.get("c_img")

        models.Category.objects.create(
            c_name=c_name,
            c_img=c_img
        )

        return redirect("category_show")

    return render(request, "category_add.html")

def category_show(request):

    data = models.Category.objects.all()

    return render(request, "category_show.html", {"categories": data})

    
def category_update(request, id):

    data = models.Category.objects.get(id=id)

    if request.method == "POST":

        data.c_name = request.POST.get("c_name")

        if request.FILES.get("c_img"):
            data.c_img = request.FILES.get("c_img")

        data.save()

        return redirect("category_show")

    return render(request, "category_update.html", {"data": data})
    
def category_delete(request, id):

    data = models.Category.objects.get(id=id)

    if data.c_img:
        data.c_img.delete(save=False)

    data.delete()

    return redirect("category_show")

def category_det(request, id):

    category = models.Category.objects.get(id=id)

    products = models.Product.objects.filter(cat=category)

    return render(request, 'category_det.html', {
        'category': category,
        'products': products
    })
    

def banner_add(request):

    if request.method == "POST":

        img1 = request.FILES.get("b_img1")
        img2 = request.FILES.get("b_img2")
        img3 = request.FILES.get("b_img3")

        models.Banner.objects.create(
            b_img1=img1,
            b_img2=img2,
            b_img3=img3
        )

        return redirect("banner_show")

    return render(request, "banner_add.html")

def register(request):

    if request.method == "POST":

        Username = request.POST.get("username")
        Email = request.POST.get("email")
        Password = request.POST.get("password")
        Confirm_Password = request.POST.get("confirm_password")

        if User.objects.filter(username=Username).exists():
            return render(request, 'register.html', {
                "error": "Username already exists"
            })

        if Password != Confirm_Password:
            return render(request, 'register.html', {
                "error": "Passwords do not match"
            })

        User.objects.create_user(
            username=Username,
            email=Email,
            password=Password
        )

        return redirect("login")

    return render(request, 'register.html')

def login(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")
        
        user=authenticate(request,username=username,password=password)
        
        if user is not None:
            auth_login(request,user)
            return redirect("show")
        
        else:
            return render(request,'login.html',{"error":"Invalid username or password"})
        
    return render(request,'login.html')

def log_out(request):
    logout(request)

    return redirect("login")

def add_cart(request, prod_id):

    cart = request.session.get('cart', {})

    prod_id = str(prod_id)

    if prod_id in cart:
        cart[prod_id] += 1
    else:
        cart[prod_id] = 1

    request.session['cart'] = cart

    return redirect('cart_view')


def decrease_cart(request, prod_id):

    cart = request.session.get('cart', {})

    prod_id = str(prod_id)

    if prod_id in cart:

        cart[prod_id] -= 1

        if cart[prod_id] <= 0:
            del cart[prod_id]

    request.session['cart'] = cart

    return redirect('cart_view')


def remove_cart(request, prod_id):

    cart = request.session.get('cart', {})

    prod_id = str(prod_id)

    if prod_id in cart:
        del cart[prod_id]

    request.session['cart'] = cart

    return redirect('cart_view')


def cart_view(request):

    cart = request.session.get('cart', {})

    cart_items = []

    subtotal = 0

    for prod_id, quantity in cart.items():

        product = models.Product.objects.get(id=prod_id)

        total = product.price * quantity

        subtotal = subtotal + total

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'total': total
        })

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'subtotal': subtotal
    })
    
    
    


# def banner_show(request):

#     banners = models.Banner.objects.all()

#     return render(request, "banner_show.html", {
#         "banners": banners
#     })


# def banner_update(request, id):

#     banner = models.Banner.objects.get(id=id)

#     if request.method == "POST":

#         if request.FILES.get("b_img1"):
#             banner.b_img1 = request.FILES.get("b_img1")

#         if request.FILES.get("b_img2"):
#             banner.b_img2 = request.FILES.get("b_img2")

#         if request.FILES.get("b_img3"):
#             banner.b_img3 = request.FILES.get("b_img3")

#         banner.save()

#         return redirect("banner_show")

#     return render(request, "banner_update.html", {
#         "banner": banner
#     })



# def banner_delete(request, id):

#     banner = models.Banner.objects.get(id=id)

#     banner.delete()

#     return redirect("banner_show")