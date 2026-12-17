
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.db.models import Count
from django.db.models.functions import TruncMonth
from datetime import timedelta

from .models import Attendance
from .forms import AttendanceForm
from members.models import Member


# =====================================
# ATTENDANCE DASHBOARD AND REPORTS
# =====================================

@login_required
def attendance_list(request):

    today = timezone.localdate()

    # All attendance records
    attendance_records = Attendance.objects.select_related(
        "member"
    ).all()

    # Today's attendance
    today_attendance = attendance_records.filter(
        attendance_date=today
    )

    # Monthly attendance
    month_start = today.replace(day=1)

    monthly_attendance = attendance_records.filter(
        attendance_date__year=today.year,
        attendance_date__month=today.month
    )

    # Monthly report grouped by member
    member_attendance = monthly_attendance.values(
        "member__full_name",
        "member__member_id"
    ).annotate(
        total_days=Count("attendance_date", distinct=True)
    ).order_by("-total_days")

    # Monthly attendance grouped by month
    monthly_report = attendance_records.annotate(
        month=TruncMonth("attendance_date")
    ).values(
        "month"
    ).annotate(
        total=Count("id")
    ).order_by("-month")[:12]

    # Attendance in the last 7 days
    seven_days_ago = today - timedelta(days=6)

    weekly_attendance = attendance_records.filter(
        attendance_date__range=(seven_days_ago, today)
    ).count()

    context = {
        "attendance_records": attendance_records,
        "today_attendance": today_attendance,
        "total_attendance": attendance_records.count(),
        "today_count": today_attendance.count(),
        "monthly_count": monthly_attendance.count(),
        "weekly_attendance": weekly_attendance,
        "member_attendance": member_attendance,
        "monthly_report": monthly_report,
    }

    return render(
        request,
        "attendance/attendance_list.html",
        context
    )


# =====================================
# MEMBER CHECK-IN
# =====================================

@login_required
def attendance_checkin(request):

    if request.method == "POST":

        form = AttendanceForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("attendance:attendance_list")

    else:
        form = AttendanceForm(initial={
            "check_in": timezone.localtime().strftime(
                "%Y-%m-%dT%H:%M"
            ),
            "attendance_date": timezone.localdate(),
        })

    context = {
        "form": form,
        "page_title": "Member Check-In",
    }

    return render(
        request,
        "attendance/attendance_form.html",
        context
    )


# =====================================
# MEMBER CHECK-OUT
# =====================================

@login_required
@require_POST
def attendance_checkout(request, pk):

    attendance = get_object_or_404(
        Attendance,
        pk=pk
    )

    if attendance.check_out is None:
        attendance.check_out = timezone.now()

        attendance.save(
            update_fields=["check_out"]
        )

    return redirect("attendance:attendance_list")
