from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, UpdateView, CreateView, DeleteView
from .forms import UyForm
from .models import Uy


class HomeList(ListView):
    model = Uy
    template_name = 'index.html'
    context_object_name = 'uylar'

class UyCreate(CreateView):
    model = Uy
    form_class = UyForm
    template_name = 'uy_form.html'
    success_url = reverse_lazy('home')

class UyDetail(DetailView):
    model = Uy
    template_name = 'detail.html'
    context_object_name = 'uy'

class UyUpdate(UpdateView):
    model = Uy
    form_class = UyForm
    template_name = 'uy_form.html'
    success_url = reverse_lazy('home')

class UyDelete(DeleteView):
    model = Uy
    template_name = 'uy_delete.html'
    success_url = reverse_lazy('home')
    context_object_name = 'uy'
# Create your views here.
