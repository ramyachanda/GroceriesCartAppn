from django.shortcuts import render
from myapp.models import Item
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
# Create your views here.
class ItemListView(ListView):
    model = Item


class ItemDetailView(DetailView):
    model = Item


class ItemCreateView(CreateView):
    model = Item
    fields=('name','quantity','price')

class ItemUpdateView(UpdateView):
    model = Item
    fields = ('name', 'quantity', 'price')


class ItemDeleteView(DeleteView):
    model = Item

    success_url = reverse_lazy('items')
