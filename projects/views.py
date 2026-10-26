from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from . import models
from . import forms
from django.urls import reverse_lazy , reverse

# Create your views here.
class ProjectListView(ListView):
    model = models.Project
    template_name = 'project/list.html'


class ProjectCreateView(CreateView):
    model = models.Project
    template_name = 'project/create.html'
    form_class = forms.ProjectCreateForm
    success_url = reverse_lazy('project_list')

class ProjectUpdateView(UpdateView):
    model = models.Project
    template_name = 'project/update.html'
    form_class = forms.ProjectUpdateForm
    success_url = reverse_lazy('project_list')

    def get_success_url(self):
        return reverse_lazy('project_update', kwargs={'pk': self.kwargs['pk']})
class ProjectDeleteView(DeleteView):
    model = models.Project
    template_name = 'project/delete.html'
    success_url = reverse_lazy('project_list')

    
class TaskCreateView(CreateView):
    model = models.Task
    fields = ['project', 'description']

    def get_success_url(self):
        return reverse('project_update', args=[self.object.project.id])

class TaskUpdateView(UpdateView):
    model = models.Task
    fields = ['is_completed']
    http_method_names = ['post']

    def get_success_url(self):
        return reverse('project_update', args=[self.object.project.id])

class TaskDeleteView(DeleteView):
    model = models.Task

    def get_success_url(self):
        return reverse('project_update', args=[self.object.project.id])