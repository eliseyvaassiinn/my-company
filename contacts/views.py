from django.shortcuts import render


def contacts_home(request):
    return render(request, 'contacts.html', {
        'title': 'Контакти',
    })


def france(request):
    return render(request, 'country.html', {
        'title': 'Франція',
        'country': 'Франція',
        'city': 'Париж',
        'email': 'france@mycompany.com',
        'phone': '+33 1 23 45 67 89',
    })


def ukraine(request):
    return render(request, 'country.html', {
        'title': 'Україна',
        'country': 'Україна',
        'city': 'Київ',
        'email': 'ukraine@mycompany.com',
        'phone': '+380 44 123 45 67',
    })


def austria(request):
    return render(request, 'country.html', {
        'title': 'Австрія',
        'country': 'Австрія',
        'city': 'Відень',
        'email': 'austria@mycompany.com',
        'phone': '+43 1 234 56 78',
    })