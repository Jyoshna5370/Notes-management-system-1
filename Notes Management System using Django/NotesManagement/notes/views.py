
from django.shortcuts import render, redirect, get_object_or_404
from .models import DjangoNote, SQLNote, PythonNote
from .forms import DjangoNoteForm, SQLNoteForm, PythonNoteForm


def home(request):
    return render(request, 'notes/home.html')


# Common function to display notes
def show_notes(request, model, form_class, category):
    notes = model.objects.all().order_by('-created_at')

    return render(request, 'notes/notes_list.html', {
        'notes': notes,
        'category': category,
        'form_class': form_class,
    })


# Common function to add notes
def add_note(request, form_class, category, url_name):
    if request.method == 'POST':
        form = form_class(request.POST)

        if form.is_valid():
            form.save()
            return redirect(url_name)
    else:
        form = form_class()

    return render(request, 'notes/note_form.html', {
        'form': form,
        'category': category,
        'action': 'Add',
    })


# Common function to edit notes
def edit_note(request, model, form_class, category, id, url_name):
    note = get_object_or_404(model, id=id)

    if request.method == 'POST':
        form = form_class(request.POST, instance=note)

        if form.is_valid():
            form.save()
            return redirect(url_name)
    else:
        form = form_class(instance=note)

    return render(request, 'notes/note_form.html', {
        'form': form,
        'category': category,
        'action': 'Update',
    })


# Common function to delete notes
def delete_note(request, model, id, url_name):
    note = get_object_or_404(model, id=id)

    if request.method == 'POST':
        note.delete()
        return redirect(url_name)

    return render(request, 'notes/delete_note.html', {
        'note': note,
        'category': url_name,
    })


# DJANGO CRUD
def django_notes(request):
    return show_notes(
        request, DjangoNote, DjangoNoteForm, 'Django'
    )


def add_django(request):
    return add_note(
        request, DjangoNoteForm, 'Django', 'django_notes'
    )


def edit_django(request, id):
    return edit_note(
        request, DjangoNote, DjangoNoteForm,
        'Django', id, 'django_notes'
    )


def delete_django(request, id):
    return delete_note(
        request, DjangoNote, id, 'django_notes'
    )


# SQL CRUD
def sql_notes(request):
    return show_notes(request, SQLNote, SQLNoteForm, 'SQL')


def add_sql(request):
    return add_note(request, SQLNoteForm, 'SQL', 'sql_notes')


def edit_sql(request, id):
    return edit_note(
        request, SQLNote, SQLNoteForm, 'SQL', id, 'sql_notes'
    )


def delete_sql(request, id):
    return delete_note(request, SQLNote, id, 'sql_notes')


# PYTHON CRUD
def python_notes(request):
    return show_notes(
        request, PythonNote, PythonNoteForm, 'Python'
    )


def add_python(request):
    return add_note(
        request, PythonNoteForm, 'Python', 'python_notes'
    )


def edit_python(request, id):
    return edit_note(
        request, PythonNote, PythonNoteForm,
        'Python', id, 'python_notes'
    )


def delete_python(request, id):
    return delete_note(
        request, PythonNote, id, 'python_notes'
    )
