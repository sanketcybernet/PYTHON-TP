
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.utils import timezone
from datetime import timedelta

from .models import MembershipPlan, Membership
from .forms import MembershipPlanForm, MembershipForm


# MEMBERSHIP PLAN VIEWS

@login_required
def plan_list(request):
    plans = MembershipPlan.objects.all()

    return render(request, "memberships/plan_list.html", {
        "plans": plans,
        "total_plans": plans.count(),
    })


@login_required
def plan_create(request):
    if request.method == "POST":
        form = MembershipPlanForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("memberships:plan_list")
    else:
        form = MembershipPlanForm()

    return render(request, "memberships/plan_form.html", {
        "form": form,
        "page_title": "Add Membership Plan",
    })


@login_required
def plan_edit(request, pk):
    plan = get_object_or_404(MembershipPlan, pk=pk)

    if request.method == "POST":
        form = MembershipPlanForm(request.POST, instance=plan)

        if form.is_valid():
            form.save()
            return redirect("memberships:plan_list")
    else:
        form = MembershipPlanForm(instance=plan)

    return render(request, "memberships/plan_form.html", {
        "form": form,
        "plan": plan,
        "page_title": "Edit Membership Plan",
    })


@login_required
@require_POST
def plan_delete(request, pk):
    plan = get_object_or_404(MembershipPlan, pk=pk)
    plan.delete()

    return redirect("memberships:plan_list")


# MEMBER MEMBERSHIP VIEWS

@login_required
def membership_list(request):
    memberships = Membership.objects.select_related(
        "member", "plan"
    ).all()

    return render(request, "memberships/membership_list.html", {
        "memberships": memberships,
        "total_memberships": memberships.count(),
    })


@login_required
def membership_create(request):
    if request.method == "POST":
        form = MembershipForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("memberships:membership_list")
    else:
        form = MembershipForm()

    return render(request, "memberships/membership_form.html", {
        "form": form,
        "page_title": "Assign Membership",
    })


@login_required
def membership_edit(request, pk):
    membership = get_object_or_404(Membership, pk=pk)

    if request.method == "POST":
        form = MembershipForm(request.POST, instance=membership)

        if form.is_valid():
            form.save()
            return redirect("memberships:membership_list")
    else:
        form = MembershipForm(instance=membership)

    return render(request, "memberships/membership_form.html", {
        "form": form,
        "membership": membership,
        "page_title": "Edit Membership",
    })


@login_required
@require_POST
def membership_delete(request, pk):
    membership = get_object_or_404(Membership, pk=pk)
    membership.delete()

    return redirect("memberships:membership_list")


# MEMBERSHIP RENEWAL

@login_required
def membership_renew(request, pk):

    old_membership = get_object_or_404(
        Membership.objects.select_related("member", "plan"),
        pk=pk
    )

    if request.method == "POST":

        plan_id = request.POST.get("plan")

        plan = get_object_or_404(
            MembershipPlan,
            pk=plan_id,
            is_active=True
        )

        today = timezone.localdate()

        # Continue from old expiry date if membership
        # is still active; otherwise start from today.
        if (
            old_membership.status == "ACTIVE"
            and old_membership.end_date >= today
        ):
            start_date = old_membership.end_date + timedelta(days=1)
        else:
            start_date = today

        end_date = start_date + timedelta(
            days=plan.duration_days - 1
        )

        Membership.objects.create(
            member=old_membership.member,
            plan=plan,
            start_date=start_date,
            end_date=end_date,
            status="ACTIVE"
        )

        return redirect("memberships:membership_list")

    plans = MembershipPlan.objects.filter(is_active=True)

    return render(request, "memberships/renew_membership.html", {
        "membership": old_membership,
        "plans": plans,
        "page_title": "Renew Membership",
    })
