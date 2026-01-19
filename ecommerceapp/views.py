from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, render

from .models import Product, Cart

# Create your views here.
def homepage(request):
    if request.method == 'POST':
        product = Product.objects.get(id=request.POST.get("prod_id"))
        quantity = int(request.POST.get('quantity'))
        productslist = Product.objects.all()
        try:
            cart_item = get_object_or_404(Cart, product=product)
            currstock = 0
        except:
            currstock = product.stock
        
        if currstock == 0:
             currstock = product.stock - cart_item.quantity

        if(currstock >= quantity):
            cart, created = Cart.objects.get_or_create(product = product, defaults={'quantity':quantity})
            if not created:
                cart.quantity +=quantity            
            cart.save()
            cartcnt = getTotalQuantity()
            return render(request, 'productlist.html',{
                           'productslist': productslist, 
                           'cartcnt': cartcnt
                            }
                        )
        else:
            return render(request, 'productlist.html',{
                           'productslist': productslist, 
                           'errors': {
                                'prod_id': product.pk,
                                'message': f" Quantity is more than available stock {currstock}"
                            }
            })
    elif request.method == 'GET':
        cartcnt = getTotalQuantity()
        productslist = Product.objects.all()
        return render(request, "productlist.html", {"productslist":productslist,  'cartcnt': cartcnt})



def getTotalQuantity():
    cartitems =  Cart.objects.all()
    return sum(item.quantity for item in cartitems)

# Delete button and show list
def cartpage(request): 
   if request.method == 'POST':
        cartitem = Cart.objects.get(id=request.POST.get("cart_id"))
        cartitem.delete()
   
   cartitems = Cart.objects.all()
   totalamount = getTotalAmount(cartitems)
   return render(request, "cartlist.html", {"cartitems":cartitems, "totalamount":totalamount})

# Change in quantity
def updateqtychange(request, cartid):
   if request.method == 'POST':
        cart_item = get_object_or_404(Cart, id=cartid)
        new_qty = int(request.POST.get("quantity"))        
        if cart_item.product.stock > (cart_item.quantity + new_qty):
            cart_item.quantity = new_qty
            cart_item.save()     
            totalamount = getTotalAmount(Cart.objects.all())       
            response = render(request, "partialcartrow.html", {"cartitem":cart_item, "totalamount":totalamount})
            # 🔥 send trigger event for total refresh
            response["HX-Trigger"] = "update-total"
            return response
        else:
            stock = cart_item.product.stock - cart_item.quantity
            response = render(request, "partialcartrow.html",  {"cartitem":cart_item, "error": f"Stock insufficent, only {stock} left"})
            response["HX-Trigger"] = "cart-error"
            return response


def getTotalAmount(cartitems):
    return sum(item.prod_total_price for item in cartitems)

def updatetotal_onchangeqty(request):
    totalamount = getTotalAmount(Cart.objects.all())
    return render(request, 'partialcarttotal.html', {"totalamount":totalamount})

def checkoutpage(request):
    if request.method == "POST":
        if request.POST.get('fullname') != '' and request.POST.get('address') != '' and request.POST.get('city') != '':
            Cart.objects.all().delete()       
            return HttpResponse("Order Succesfully Placed. Thank you for shopping!!!!")
    return render(request, "checkoutpage.html")
