
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Trainer, TrainerAssignment
from .forms import TrainerForm
from .assignment_forms import TrainerAssignmentForm


# =====================================
# TRAINER LIST
# =====================================

@login_required
def trainer_list(request):

    trainers = Trainer.objects.all()

    context = {
        "trainers": trainers,
        "total_trainers": trainers.count(),
    }

    return render(
        request,
        "trainers/trainer_list.html",
        context
    )


# =====================================
# ADD TRAINER
# =====================================

@login_required
def trainer_create(request):

    if request.method == "POST":
        form = TrainerForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect("trainers:trainer_list")

    else:
        form = TrainerForm()

    return render(request, "trainers/trainer_form.html", {
        "form": form,
        "page_title": "Add New Trainer",
    })


# =====================================
# EDIT TRAINER
# =====================================

@login_required
def trainer_edit(request, pk):

    trainer = get_object_or_404(Trainer, pk=pk)

    if request.method == "POST":
        form = TrainerForm(
            request.POST,
            request.FILES,
            instance=trainer
        )

        if form.is_valid():
            form.save()
            return redirect("trainers:trainer_list")

    else:
        form = TrainerForm(instance=trainer)

    return render(request, "trainers/trainer_form.html", {
        "form": form,
        "trainer": trainer,
        "page_title": "Edit Trainer",
    })


# =====================================
# DELETE TRAINER
# =====================================

@login_required
@require_POST
def trainer_delete(request, pk):

    trainer = get_object_or_404(Trainer, pk=pk)

    trainer.delete()

    return redirect("trainers:trainer_list")


# =====================================
# TRAINER ASSIGNMENT LIST
# =====================================

@login_required
def assignment_list(request):

    assignments = TrainerAssignment.objects.select_related(
        "trainer",
        "member"
    ).all()

    context = {
        "assignments": assignments,
        "total_assignments": assignments.filter(
            is_active=True
        ).count(),
    }

    return render(
        request,
        "trainers/assignment_list.html",
        context
    )


# =====================================
# ADD TRAINER ASSIGNMENT
# =====================================

@login_required
def assignment_create(request):

    if request.method == "POST":

        form = TrainerAssignmentForm(request.POST)

        if form.is_valid():
            form.save()

            return redirect("trainers:assignment_list")

    else:
        form = TrainerAssignmentForm()

    return render(
        request,
        "trainers/assignment_form.html",
        {
            "form": form,
            "page_title": "Assign Trainer to Member",
        }
    )


# =====================================
# EDIT TRAINER ASSIGNMENT
# =====================================

@login_required
def assignment_edit(request, pk):

    assignment = get_object_or_404(
        TrainerAssignment,
        pk=pk
    )

    if request.method == "POST":

        form = TrainerAssignmentForm(
            request.POST,
            instance=assignment
        )

        if form.is_valid():
            form.save()

            return redirect("trainers:assignment_list")

    else:
        form = TrainerAssignmentForm(
            instance=assignment
        )

    return render(
        request,
        "trainers/assignment_form.html",
        {
            "form": form,
            "assignment": assignment,
            "page_title": "Edit Trainer Assignment",
        }
    )


# =====================================
# DELETE TRAINER ASSIGNMENT
# =====================================

@login_required
@require_POST
def assignment_delete(request, pk):

    assignment = get_object_or_404(
        TrainerAssignment,
        pk=pk
    )

    assignment.delete()

    return redirect("trainers:assignment_list")


# =====================================
# TRAINER DETAIL WITH ASSIGNED MEMBERS
# =====================================

@login_required
def trainer_detail(request, pk):

    trainer = get_object_or_404(
        Trainer,
        pk=pk
    )

    assignments = TrainerAssignment.objects.select_related(
        "member"
    ).filter(
        trainer=trainer
    )

    context = {
        "trainer": trainer,
        "assignments": assignments,
        "total_members": assignments.count(),
        "active_members": assignments.filter(
            is_active=True
        ).count(),
    }

    return render(
        request,
        "trainers/trainer_detail.html",
        context
    )
