from django.shortcuts import render, get_object_or_404, redirect
from .models import Vacancy, Application
from .forms import CandidateForm
from django.contrib import messages


def index(request):
    """Головна сторінка з банером та перевагами"""

    latest_vacancies = Vacancy.objects.filter(is_active=True).order_by('-created_at')[:3]
    context = {
        'vacancies': latest_vacancies,
        'page_title': 'Головна - Міжнародне Рекрутингове Агентство'
    }
    return render(request, 'agency/index.html', context)


def list_vac(request):
    """Сторінка з повним списком усіх активних вакансій"""
    vacancies = Vacancy.objects.filter(is_active=True).order_by('-created_at')

    context = {
        'vacancies': vacancies,
        'page_title': 'Всі вакансії - Recruit Agency'
    }

    return render(request, 'agency/list_vac.html', context)


def vacancy_detail(request, pk):
    vacancy = get_object_or_404(Vacancy, pk=pk)

    if request.method == 'POST':
        form = CandidateForm(request.POST)
        if form.is_valid():
            # Сохраняем кандидата и создаем отклик
            candidate = form.save()
            Application.objects.create(
                candidate=candidate,
                vacancy=vacancy
            )
            messages.success(request, f'Ваш відгук на вакансію "{vacancy.title}" успішно надіслано!')
            return redirect('vacancy_detail', pk=pk)
    else:

        form = CandidateForm()


    return render(request, 'agency/vacancy_detail.html', {
        'vacancy': vacancy,
        'form': form
    })
from .forms import CandidateForm

def register_candidate(request):
    if request.method == 'POST':
        form = CandidateForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Дякуємо! Ваша заявка успішно надіслана.')
            form = CandidateForm()
    else:
        form = CandidateForm()
    return render(request, 'agency/register.html', {'form': form})


from .models import EmployerRequest


def employer_request_view(request):
    if request.method == 'POST':
        company_name = request.POST.get('company_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')


        EmployerRequest.objects.create(
            company_name=company_name,
            email=email,
            phone=phone,
            message=message
        )

        messages.success(request, "Дякуємо! Ваша заявка отримана, ми зв'яжемося з вами найближчим часом.")
        return redirect('index')
    return redirect('index')