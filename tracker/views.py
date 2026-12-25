import csv
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Expense, Income, Budget

@login_required(login_url='login')
def index(request):
    budget_obj, created = Budget.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form_type = request.POST.get('form_type')

        if form_type == 'expense':
            Expense.objects.create(
                user=request.user,
                title=request.POST.get('title'),
                amount=request.POST.get('amount'),
                category=request.POST.get('category'),
                payment_method=request.POST.get('payment_method'),
                notes=request.POST.get('notes'),
                date=request.POST.get('date')
            )
        elif form_type == 'income':
            Income.objects.create(
                user=request.user,
                source=request.POST.get('source'),
                amount=request.POST.get('amount'),
                date=request.POST.get('date')
            )
        elif form_type == 'budget':
            budget_obj.monthly_limit = request.POST.get('monthly_limit')
            budget_obj.save()

        return redirect('index')

    all_expenses = Expense.objects.filter(user=request.user).order_by('-date')
    expenses = all_expenses
    incomes = Income.objects.filter(user=request.user).order_by('-date')

    selected_category = request.GET.get('category', '')
    if selected_category:
        expenses = expenses.filter(category=selected_category)

    category_summary = all_expenses.values('category').annotate(total=Sum('amount')).order_by('-total')

    total_expense = all_expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    total_income = incomes.aggregate(Sum('amount'))['amount__sum'] or 0
    balance = total_income - total_expense

    budget_percent = 0
    if budget_obj.monthly_limit > 0:
        budget_percent = min(int((total_expense / budget_obj.monthly_limit) * 100), 100)

    context = {
        'expenses': expenses,
        'category_summary': category_summary,
        'total_expense': total_expense,
        'total_income': total_income,
        'balance': balance,
        'budget': budget_obj,
        'budget_percent': budget_percent,
        'selected_category': selected_category,
    }
    return render(request, 'tracker/index.html', context)

@login_required(login_url='login')
def edit_expense(request, pk):
    expense = get_object_or_404(Expense, id=pk, user=request.user)
    if request.method == 'POST':
        expense.title = request.POST.get('title')
        expense.amount = request.POST.get('amount')
        expense.category = request.POST.get('category')
        expense.payment_method = request.POST.get('payment_method')
        expense.date = request.POST.get('date')
        expense.notes = request.POST.get('notes')
        expense.save()
        return redirect('index')
    return render(request, 'tracker/edit_expense.html', {'expense': expense})

@login_required(login_url='login')
def delete_expense(request, pk):
    if request.method == 'POST':
        expense = get_object_or_404(Expense, id=pk, user=request.user)
        expense.delete()
    return redirect('index')

@login_required(login_url='login')
def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="expenses.csv"'

    writer = csv.writer(response)
    writer.writerow(['Date', 'Title', 'Category', 'Payment Method', 'Amount', 'Notes'])

    expenses = Expense.objects.filter(user=request.user).order_by('-date')
    for exp in expenses:
        writer.writerow([exp.date, exp.title, exp.category, exp.payment_method, exp.amount, exp.notes or ''])

    return response

def register_user(request):
    if request.user.is_authenticated:
        return redirect('index')
    form = UserCreationForm()
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    return render(request, 'tracker/register.html', {'form': form})

def login_user(request):
    if request.user.is_authenticated:
        return redirect('index')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'tracker/login.html')

def logout_user(request):
    logout(request)
    return redirect('login')
