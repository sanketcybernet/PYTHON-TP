
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.db.models import Q

from .models import Member
from .forms import MemberForm


# MEMBER LIST WITH SEARCH AND FILTER

@login_required
def member_list(request):

    members = Member.objects.all()

    search_query = request.GET.get("search", "").strip()
    status_filter = request.GET.get("status", "")

    if search_query:
        members = members.filter(
            Q(full_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query) |
            Q(member_id__icontains=search_query)
        )

    if status_filter == "active":
        members = members.filter(is_active=True)

    elif status_filter == "inactive":
        members = members.filter(is_active=False)

    context = {
        "members": members,
        "total_members": members.count(),
        "search_query": search_query,
        "status_filter": status_filter,
    }

    return render(
        request,
        "members/member_list.html",
        context
    )


# MEMBER DETAILS

@login_required
def member_detail(request, pk):

    member = get_object_or_404(
        Member,
        pk=pk
    )

    return render(
        request,
        "members/member_detail.html",
        {"member": member}
    )


# ADD MEMBER

@login_required
def member_create(request):

    if request.method == "POST":

        form = MemberForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()
            return redirect("members:member_list")

    else:
        form = MemberForm()

    return render(
        request,
        "members/member_form.html",
        {
            "form": form,
            "page_title": "Add New Member",
        }
    )


# EDIT MEMBER

@login_required
def member_edit(request, pk):

    member = get_object_or_404(
        Member,
        pk=pk
    )

    if request.method == "POST":

        form = MemberForm(
            request.POST,
            request.FILES,
            instance=member
        )

        if form.is_valid():
            form.save()
            return redirect(
                "members:member_detail",
                pk=member.pk
            )

    else:
        form = MemberForm(instance=member)

    return render(
        request,
        "members/member_form.html",
        {
            "form": form,
            "member": member,
            "page_title": "Edit Member",
        }
    )


# DELETE MEMBER

@login_required
@require_POST
def member_delete(request, pk):

    member = get_object_or_404(
        Member,
        pk=pk
    )

    member.delete()

    return redirect("members:member_list")
