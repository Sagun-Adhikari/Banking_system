from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from .models import Account, Transaction


# 🔐 LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)   # ✅ FIXED (no conflict)
            return redirect("index")
        else:
            return render(request, "login.html", {
                "error": "Invalid username or password"
            })

    return render(request, "login.html")


# 🏠 DASHBOARD
@login_required
def index(request):
    account, _ = Account.objects.get_or_create(user=request.user)

    return render(request, "index.html", {
        "balance": account.balance
    })


# 💸 TRANSFER
@login_required
def transfer(request):
    sender_account, _ = Account.objects.get_or_create(user=request.user)

    if request.method == "POST":
        receiver_username = request.POST.get("receiver")
        amount = request.POST.get("amount")

        # basic validation
        try:
            amount = int(amount)
        except:
            return render(request, "transfer.html", {
                "error": "Invalid amount",
                "balance": sender_account.balance
            })

        try:
            receiver_user = User.objects.get(username=receiver_username)
            receiver_account, _ = Account.objects.get_or_create(user=receiver_user)

            if sender_account.balance < amount:
                return render(request, "transfer.html", {
                    "error": "Insufficient balance",
                    "balance": sender_account.balance
                })

            # 💰 transfer logic
            sender_account.balance -= amount
            receiver_account.balance += amount

            sender_account.save()
            receiver_account.save()

            Transaction.objects.create(
                sender=request.user,
                receiver=receiver_user,
                amount=amount
            )

            return render(request, "transfer.html", {
                "success": "Transfer successful",
                "balance": sender_account.balance
            })

        except User.DoesNotExist:
            return render(request, "transfer.html", {
                "error": "Receiver not found",
                "balance": sender_account.balance
            })

    return render(request, "transfer.html", {
        "balance": sender_account.balance
    })


# 📜 TRANSACTION HISTORY
@login_required
def transactions(request):
    data = Transaction.objects.filter(
        sender=request.user
    ).order_by("-timestamp")

    return render(request, "transactions.html", {
        "transactions": data
    })


# 📝 SIGNUP
def signin(request):
    if request.method == "POST":
        username = request.POST.get("susername")
        email = request.POST.get("semail")
        password1 = request.POST.get("spassword1")
        password2 = request.POST.get("spassword2")

        if password1 != password2:
            return render(request, "signin.html", {
                "error": "Passwords do not match"
            })

        if User.objects.filter(username=username).exists():
            return render(request, "signin.html", {
                "error": "Username already exists"
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        Account.objects.create(user=user)

        return redirect("login")

    return render(request, "signin.html")