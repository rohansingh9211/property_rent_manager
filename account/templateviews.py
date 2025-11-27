import random
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from account.forms import  DocumentForm, FamilyMemberForm, TenantCreateForm, TenantForm
from account.models import FamilyMember, User, UserVerificationDoc
from django.contrib.auth.hashers import make_password

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user_type = request.POST.get('user_type', 'tenant')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            if hasattr(user, 'role') and user.role != user_type:
                messages.warning(request, f'This account is registered as {user.role}, not {user_type}.')
                return render(request, 'accounts/login.html')
        login(request, user)
        messages.success(request, f'Welcome back, {username}!')
        
        if user.role == 'owner':
            return redirect('dashboard')
        elif user.role == 'tenant':
            return redirect('tenant_dashboard')
            
            
    return render(request, 'accounts/login.html')

def register_view(request):
    """Render login template and handle login"""
    return render(request, 'accounts/register.html')


@login_required
def create_tenant(request):
    if request.method == "POST":
        form = TenantCreateForm(request.POST, request.FILES)
        doc_form = DocumentForm(request.POST, request.FILES)
        print(request.FILES.getlist("asset"), '-------------', request.FILES, '-----------hello how are you', doc_form.errors)
        if form.is_valid() and doc_form.is_valid():
            raw_password = str(random.randint(100000, 999999))
            tenant = form.save(commit=False)
            tenant.role = "tenant"
            tenant.username = form.cleaned_data["phone_number"]
            tenant.password = make_password(raw_password)
            tenant.save()
            
            # multiple files
            files = request.FILES.getlist("asset")
            for f in files:
                UserVerificationDoc.objects.create(
                    User=tenant,
                    doc_title=doc_form.cleaned_data.get("doc_title") or "Document",
                    asset=f
                )

            messages.success(request, f"Tenant created! Password is {raw_password}")
            return redirect("tenant_list")
    
    else:
        form = TenantCreateForm()
        doc_form = DocumentForm()

    return render(
        request,
        "accounts_tenant/create_tenant.html",
        {"form": form, "doc_form": doc_form}
    )


@login_required
def edit_tenant(request, pk):
    tenant = get_object_or_404(User, pk=pk)

    if request.method == "POST":
        form = TenantForm(request.POST, request.FILES, instance=tenant)
        doc_form = DocumentForm(request.POST, request.FILES)

        if form.is_valid() and doc_form.is_valid():

            form.save()

            files = request.FILES.getlist("asset")
            doc_title = doc_form.cleaned_data.get("doc_title")
            for f in files:
                UserVerificationDoc.objects.get_or_create(
                    User=tenant,
                    doc_title=doc_title,
                    asset=f
                )

            messages.success(request, "Tenant updated successfully")
            return redirect("tenant_list")

        else:
            messages.error(request, "Please fix form errors.")

    else:
        form = TenantForm(instance=tenant)
        doc_form = DocumentForm()

    documents = UserVerificationDoc.objects.filter(User=tenant)

    return render(request, "accounts_tenant/edit_tenant.html", {
        "form": form,
        "doc_form": doc_form,
        "documents": documents,
        "tenant": tenant,
    })

@login_required
def delete_tenant(request, pk):
    user = User.objects.get(id=pk)
    user.delete()
    messages.success(request, "Tenant deleted successfully.")
    return redirect("tenant_list")
    


@login_required
def delete_tenant_document(request, doc_id):
    doc = get_object_or_404(UserVerificationDoc, id=doc_id)
    tenant_id = doc.User.id
    doc.delete()
    messages.success(request, "Document removed successfully.")
    return redirect("edit_tenant", pk=tenant_id)


@login_required
def tenant_list(request):
    tenants = User.objects.filter(role="tenant")
    return render(request, "accounts_tenant/list_tenant.html", {"tenants": tenants})


@login_required
def add_family_member(request, tenant_id):
    tenant = get_object_or_404(User, pk=tenant_id, role="tenant")

    if request.method == "POST":
        form = FamilyMemberForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = tenant
            obj.save()

            messages.success(request, "Family member added.")
            return redirect("account_tenant_family/list_tenant_family.html", tenant_id=tenant.id)

    else:
        form = FamilyMemberForm()

    return render(request, "account_tenant_family/create_tenant_family.html", {
        "tenant": tenant,
        "form": form,
    })

@login_required
def list_family_member(request, tenant_id=None):
    tenant = get_object_or_404(User, pk=tenant_id, role="tenant")
    members = tenant.family_members.all()

    return render(request, "account_tenant_family/list_tenant_family.html", {
        "tenant": tenant,
        "members": members
    })

@login_required
def edit_family_member(request, pk):
    family = get_object_or_404(FamilyMember, id=pk)
    tenant = family.user

    if request.method == "POST":
        form = FamilyMemberForm(request.POST, request.FILES, instance=family)
        if form.is_valid():
            form.save()
            messages.success(request, "Family member updated successfully!")
            return redirect("family_list", tenant.id)
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = FamilyMemberForm(instance=family)

    context = {
        "tenant": tenant,
        "form": form,
        "title": "Edit Family Member",
    }
    return render(request, "account_tenant_family/edit_tenant_family.html", context)

