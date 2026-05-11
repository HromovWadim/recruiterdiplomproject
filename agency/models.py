from django.db import models



# Create your models here.
class Vacancy(models.Model):
    CATEGORIES = [
        ('it', 'IT'),
        ('production', 'Виробництво'),
        ('service', 'Сфера послуг'),
    ]
    title = models.CharField(max_length=200, verbose_name="Назва вакансії")
    location = models.CharField(max_length=100, verbose_name="Країна/Локація")
    description = models.TextField(verbose_name="Опис вакансії")
    salary = models.CharField(max_length=50, verbose_name="Зарплата")
    company_info = models.TextField(verbose_name="Про роботодавця", blank=True)
    is_active = models.BooleanField(default=True, verbose_name="Активна")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")

    class Meta:
        verbose_name = "Вакансія"
        verbose_name_plural = "Вакансії"

    def __str__(self):
        return self.title

class Invoice(models.Model):
    client = models.ForeignKey('Candidate', on_delete=models.CASCADE, verbose_name="Клієнт")
    service_name = models.CharField(max_length=200, verbose_name="Послуга")
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Сума")
    is_paid = models.BooleanField(default=False, verbose_name="Статус оплати")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата рахунку")

    class Meta:
        verbose_name = "Рахунок"
        verbose_name_plural = "Рахунки"

class Candidate(models.Model):
    full_name = models.CharField(max_length=200, verbose_name="ПІБ")
    age = models.PositiveIntegerField(verbose_name="Вік", null=True, blank=True)
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    city = models.CharField(max_length=100, verbose_name="Місто")
    telegram = models.CharField(max_length=100, verbose_name="Telegram (username)")
    resume = models.FileField(upload_to='resumes/', verbose_name="Резюме (PDF)", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата реєстрації")

    class Meta:
        verbose_name = "Здобувач"
        verbose_name_plural = "Здобувачі"

    def __str__(self):
        return self.full_name

class Application(models.Model):
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, related_name='applications')
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, related_name='applications')
    applied_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='new', choices=[
        ('new', 'Новий'),
        ('interview', 'Співбесіда'),
        ('hired', 'Прийнято'),
        ('rejected', 'Відмова'),
    ])

    class Meta:
        verbose_name = "Відгук"
        verbose_name_plural = "Відгуки"


class EmployerRequest(models.Model):
    company_name = models.CharField(max_length=255, verbose_name="Компанія")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=20, null=True, blank=True, verbose_name="Телефон")
    message = models.TextField(verbose_name="Повідомлення")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Заявка від роботодавця"
        verbose_name_plural = "Заявки від роботодавців"

    def __str__(self):
        return self.company_name