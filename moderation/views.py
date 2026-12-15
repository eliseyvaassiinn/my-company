
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.forms import modelform_factory

from store.models import Category, Manufacturer, Product, Customer, Order


ENTITIES = {
    'categories': {
        'model': Category,
        'title': 'Категорії',
        'singular': 'Категорія',
    },
    'manufacturers': {
        'model': Manufacturer,
        'title': 'Виробники',
        'singular': 'Виробник',
    },
    'products': {
        'model': Product,
        'title': 'Товари',
        'singular': 'Товар',
    },
    'customers': {
        'model': Customer,
        'title': 'Клієнти',
        'singular': 'Клієнт',
    },
    'orders': {
        'model': Order,
        'title': 'Замовлення',
        'singular': 'Замовлення',
    },
}


staff_required = user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='/admin/login/'
)


@staff_required
def dashboard(request):
    entities = []

    for key, config in ENTITIES.items():
        entities.append({
            'key': key,
            'title': config['title'],
            'count': config['model'].objects.count(),
        })

    return render(request, 'moderation/dashboard.html', {
        'entities': entities,
        'total_count': sum(item['count'] for item in entities),
    })


@staff_required
def entity_list(request, model_name):
    config = ENTITIES.get(model_name)

    if not config:
        return redirect('moderation:dashboard')

    objects = config['model'].objects.all()

    return render(request, 'moderation/entity_list.html', {
        'objects': objects,
        'entity': config,
        'model_name': model_name,
    })


@staff_required
def entity_create(request, model_name):
    config = ENTITIES.get(model_name)

    if not config:
        return redirect('moderation:dashboard')

    Form = modelform_factory(config['model'], fields='__all__')

    if request.method == 'POST':
        form = Form(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, 'Об’єкт успішно створено.')
            return redirect('moderation:entity_list', model_name=model_name)
    else:
        form = Form()

    return render(request, 'moderation/entity_form.html', {
        'form': form,
        'entity': config,
        'model_name': model_name,
        'action': 'Створення',
    })


@staff_required
def entity_update(request, model_name, pk):
    config = ENTITIES.get(model_name)

    if not config:
        return redirect('moderation:dashboard')

    obj = get_object_or_404(config['model'], pk=pk)
    Form = modelform_factory(config['model'], fields='__all__')

    if request.method == 'POST':
        form = Form(request.POST, request.FILES, instance=obj)

        if form.is_valid():
            form.save()
            messages.success(request, 'Зміни успішно збережено.')
            return redirect('moderation:entity_list', model_name=model_name)
    else:
        form = Form(instance=obj)

    return render(request, 'moderation/entity_form.html', {
        'form': form,
        'entity': config,
        'model_name': model_name,
        'action': 'Редагування',
        'is_edit': True,
    })


@staff_required
def entity_delete(request, model_name, pk):
    config = ENTITIES.get(model_name)

    if not config:
        return redirect('moderation:dashboard')

    obj = get_object_or_404(config['model'], pk=pk)

    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Об’єкт успішно видалено.')
        return redirect('moderation:entity_list', model_name=model_name)

    return render(request, 'moderation/entity_confirm_delete.html', {
        'object': obj,
        'entity': config,
        'model_name': model_name,
    })
