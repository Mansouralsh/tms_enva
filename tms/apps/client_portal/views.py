from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import check_password, make_password
from rest_framework_simplejwt.tokens import RefreshToken
from django.urls import reverse
from .models import Transaction, Client, DynamicField, ClientTransaction, FieldValue
from .forms import ClientForm, DynamicForm, LoginForm



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Transaction, Client, ClientTransaction, DynamicField, FieldValue
from .forms import DynamicForm



def request_transaction(request, transaction_id):
    if "client_id" not in request.session:  # إذا لم تكن الجلسة موجودة
        return redirect(f"{reverse('client_portal:login')}?transaction_id={transaction_id}")

    transaction = get_object_or_404(Transaction, pk=transaction_id)
    client_id = request.session.get("client_id")
    client = get_object_or_404(Client, pk=client_id)

    if request.method == 'POST':
        dynamic_fields = DynamicField.objects.filter(transaction_id=transaction)
        dynamic_form = DynamicForm(request.POST, dynamic_fields=dynamic_fields)

        if dynamic_form.is_valid():
            try:
                # إنشاء المعاملة الخاصة بالعميل
                client_transaction = ClientTransaction.objects.create(
                    transaction_id=transaction.pk,
                    client_id=client.client_id,
                    transaction_status_id = 1
                  )

                # حفظ القيم في جدول FieldValue
                for field_name, value in dynamic_form.cleaned_data.items():
                    if value is None or value == '':  # التحقق من الحقول الفارغة
                        messages.error(request, f"الرجاء ملء الحقل {field_name}.")
                        return render(request, "request_transaction.html", {
                            "transaction": transaction,
                            "dynamic_form": dynamic_form
                        })

                    try:
                        # الحصول على الحقل الديناميكي
                        dynamic_field = get_object_or_404(DynamicField, field_name=field_name)
                        
                        # حفظ القيمة في جدول FieldValue
                        FieldValue.objects.create(
                            dynamic_field=dynamic_field,
                            client_transaction=client_transaction,
                            value=value
                        )
                    except Exception as e:
                        # في حال حدوث خطأ أثناء حفظ القيمة
                        print(f"Error saving field value: {str(e)}")
                        messages.error(request, f"حدث خطأ أثناء حفظ الحقل {field_name}.")
                        return render(request, "request_transaction.html", {
                            "transaction": transaction,
                            "dynamic_form": dynamic_form
                        })

                # في حالة نجاح المعاملة
                messages.success(request, "تم تقديم المعاملة بنجاح.")
                return redirect('client_portal:ssuccee')

            except Exception as e:
                # في حال حدوث خطأ أثناء إنشاء المعاملة
                print(f"Error creating client transaction: {str(e)}")
                messages.error(request, "حدث خطأ أثناء إنشاء المعاملة.")
                return render(request, "request_transaction.html", {
                    "transaction": transaction,
                    "dynamic_form": dynamic_form
                })
        else:
            # إذا كان النموذج غير صالح
            messages.error(request, "الرجاء التأكد من صحة المدخلات.")
            return render(request, "request_transaction.html", {
                "transaction": transaction,
                "dynamic_form": dynamic_form
            })

    else:
        # عرض النموذج في حالة GET
        dynamic_fields = DynamicField.objects.filter(transaction_id=transaction)
        dynamic_form = DynamicForm(dynamic_fields=dynamic_fields)

    return render(request, "request_transaction.html", {
        "transaction": transaction,
        "dynamic_form": dynamic_form
    })







def login_view(request):
    if "client_id" in request.session:  # إذا كانت الجلسة نشطة
        transaction_id = request.GET.get("transaction_id")

        if transaction_id:
            return redirect("client_portal:request_transaction", transaction_id=transaction_id)
        return redirect("client_portal:available_transactions")  # إذا لم يكن هناك مع

    form = LoginForm(request.POST or None)
    transaction_id = request.GET.get("transaction_id", "").strip()
    
    if request.method == "POST" and form.is_valid():
        email = form.cleaned_data["email"]
        password = form.cleaned_data["password"]
        # transaction_id = request.GET.get("transaction_id", "").strip()
        
        try:
            client = Client.objects.get(client_email=email)
            
            if password == client.client_password:
                request.session["client_id"] = client.client_id
                request.session["client_name"] = client.client_name

                messages.success(request, "تم تسجيل الدخول بنجاح!")
                
                if transaction_id:
                    return redirect("client_portal:request_transaction", transaction_id=transaction_id)
                
                latest_transaction = Transaction.objects.last()
                if latest_transaction:
                    return redirect("client_portal:request_transaction", transaction_id=latest_transaction.pk)
                
                return redirect("client_portal:available_transactions")
            else:
                messages.error(request, "كلمة المرور غير صحيحة.")
        except Client.DoesNotExist:
            messages.error(request, "البريد الإلكتروني غير مسجل.")
    
    return render(request, "registration/login.html", {"form": form, "transaction_id": transaction_id})


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.password = make_password(form.cleaned_data['password1'])
            user.save()
            return redirect('client_portal:login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

def available_transactions(request):
    if "client_id" in request.session:
        transaction_id = request.GET.get("transaction_id") 
        if transaction_id:
            return redirect("client_portal:request_transaction", transaction_id=transaction_id)

    transactions = Transaction.objects.all()
    return render(request, 'available_transactions.html', {'transactions': transactions})


def submit_client(request):
    if request.method == 'POST':
        client = Client.objects.create(
            client_name=request.POST['client_name'],
            client_email=request.POST['client_email'],
            client_phone=request.POST['client_phone'],
            client_address=request.POST['client_address'],
            client_password=make_password(request.POST['client_password'])
        )
        print("تم إنشاء العميل بنجاح:", client)
        return redirect('available_transactions')
    return render(request, 'register.html')

def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'access': str(refresh.access_token),
        'refresh': str(refresh),
    }



from django.shortcuts import redirect

def check_session(request):
    if "client_id" not in request.session:
        return redirect("client_portal:login")  # توجيه المستخدم إلى صفحة تسجيل الدخول إذا لم يكن لديه جلسة
    return None  # إذا كانت الجلسة موجودة، لا تفعل شيئًا


def ssuccee(request):
        return render(request, 'succee.html')


def logout_view(request):
    if "client_id" in request.session:
        del request.session["client_id"]  # حذف client_id من الجلسة
    if "client_name" in request.session:
        del request.session["client_name"]  # حذف client_name من الجلسة
    return redirect("client_portal:available_transactions")

@login_required
def dashboard_view(request):
    return render(request, "dashboard.html")
