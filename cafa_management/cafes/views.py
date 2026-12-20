from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect
from .models import CafeItem
from .forms import CafeItemForm
from .models import CafeItem, Category
from .forms import CafeItemForm, CategoryForm

from django.views.generic import ListView
from django.views.generic import DetailView


def cafe_create(request):

    if request.method == "POST":
        form = CafeItemForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('cafe_list')

    else:
        form = CafeItemForm()

    return render(
        request,
        'cafe_form.html',
        {'form': form}
    )


class CafeListView(ListView):
    model = CafeItem
    template_name = 'cafe_list.html'
    context_object_name = 'cafes'


class CafeDetailView(DetailView):
    model = CafeItem
    template_name = 'cafe_detail.html'


def category_create(request):

    if request.method == "POST":

        form = CategoryForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('cafe_list')

    else:

        form = CategoryForm()

    return render(
        request,
        'category_form.html',
        {'form': form}
    )
