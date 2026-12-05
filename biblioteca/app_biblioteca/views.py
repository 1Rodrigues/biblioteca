from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .forms import CriarAuthor, CriarBook
from .models import Author, Book


# Create your views here.
class LivroListView(LoginRequiredMixin, ListView):
    model = Book
    template_name = "lista_livros.html"
    context_object_name = "lista_de_livros"

    def get_queryset(self):
        return Book.objects.order_by("titulo")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["lista_de_autores"] = Author.objects.all()
        return context


class LivroDetailView(LoginRequiredMixin, DetailView):
    model = Book
    template_name = "livro_detail.html"
    context_object_name = "livro"


class LivroCreateView(LoginRequiredMixin, CreateView):
    model = Book
    form_class = CriarBook
    template_name = "livro_create.html"
    success_url = reverse_lazy("listar_livros")

    def form_valid(self, form):
        form.instance.registered_by = self.request.user
        return super().form_valid(form)


class LivroUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Book
    form_class = CriarBook
    template_name = "livro_create.html"
    context_object_name = "livro"
    success_url = reverse_lazy("listar_livros")

    def test_func(self):
        return self.get_object().registered_by == self.request.user


class LivroDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Book
    template_name = "livro_confirm_delete.html"
    context_object_name = "livro"
    success_url = reverse_lazy("listar_livros")

    def test_func(self):
        return self.get_object().registered_by == self.request.user


class AuthorDetailView(LoginRequiredMixin, DetailView):
    model = Author
    template_name = "author_detail.html"


class AuthorCreateView(LoginRequiredMixin, CreateView):
    model = Author
    form_class = CriarAuthor
    template_name = "author_create.html"

    def get_success_url(self):
        return reverse("author_detail", kwargs={"pk": self.object.pk})


class SobreView(LoginRequiredMixin, TemplateView):
    template_name = "sobre.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total"] = Book.objects.count()
        context["disponiveis"] = Book.objects.filter(disponivel=True).count()
        return context
