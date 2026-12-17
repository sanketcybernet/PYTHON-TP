
import json
from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Sum, Count, Q
from django.db.models.functions import TruncMonth
from django.utils import timezone

from members.models import Member
from memberships.models import Membership
from memberships.utils import update_membership_status
from attendance.models import Attendance
from payments.models import Payment
from trainers.models import Trainer, TrainerAssignment


@login_required
def dashboard_home(request):

    # Automatically update expired memberships
    update_membership_status()

    today = timezone.localdate()
    next_7_days = today + timedelta(days=7)

    # =====================================
    # MEMBER STATISTICS
    # =====================================

    total_members = Member.objects.count()

    active_members = Member.objects.filter(
        is_active=True
    ).count()

    # =====================================
    # ATTENDANCE STATISTICS
    # =====================================

    today_attendance = Attendance.objects.filter(
        attendance_date=today
    ).count()

    # =====================================
    # REVENUE STATISTICS
    # =====================================

    total_revenue = Payment.objects.filter(
        payment_status="PAID"
    ).aggregate(
        total=Sum("amount")
    )["total"] or 0

    # =====================================
    # MEMBERSHIP STATISTICS
    # =====================================

    active_memberships = Membership.objects.filter(
        status="ACTIVE",
        end_date__gte=today
    ).count()

    expiring_memberships = Membership.objects.filter(
        status="ACTIVE",
        end_date__range=(today, next_7_days)
    ).select_related(
        "member",
        "plan"
    )

    # =====================================
    # RECENT PAYMENTS
    # =====================================

    recent_payments = Payment.objects.select_related(
        "membership",
        "membership__member",
        "membership__plan"
    ).order_by("-payment_date")[:5]

    # =====================================
    # MONTHLY REVENUE CHART
    # =====================================

    current_month = today.replace(day=1)
    start_month = current_month

    # Get the starting month (11 months before current month)
    for i in range(11):
        if start_month.month == 1:
            start_month = start_month.replace(
                year=start_month.year - 1,
                month=12
            )
        else:
            start_month = start_month.replace(
                month=start_month.month - 1
            )

    revenue_data = Payment.objects.filter(
        payment_status="PAID",
        payment_date__date__gte=start_month
    ).annotate(
        month=TruncMonth("payment_date")
    ).values(
        "month"
    ).annotate(
        total=Sum("amount")
    ).order_by("month")

    revenue_dict = {
        item["month"].strftime("%b %Y"): float(item["total"])
        for item in revenue_data
    }

    # =====================================
    # MONTHLY ATTENDANCE CHART
    # =====================================

    attendance_data = Attendance.objects.filter(
        attendance_date__gte=start_month
    ).annotate(
        month=TruncMonth("attendance_date")
    ).values(
        "month"
    ).annotate(
        total=Count("id")
    ).order_by("month")

    attendance_dict = {
        item["month"].strftime("%b %Y"): item["total"]
        for item in attendance_data
    }

    # =====================================
    # CREATE LAST 12 MONTHS CHART DATA
    # =====================================

    chart_labels = []
    revenue_values = []
    attendance_values = []

    month_cursor = start_month

    for i in range(12):

        label = month_cursor.strftime("%b %Y")

        chart_labels.append(label)

        revenue_values.append(
            revenue_dict.get(label, 0)
        )

        attendance_values.append(
            attendance_dict.get(label, 0)
        )

        if month_cursor.month == 12:
            month_cursor = month_cursor.replace(
                year=month_cursor.year + 1,
                month=1
            )
        else:
            month_cursor = month_cursor.replace(
                month=month_cursor.month + 1
            )

    # =====================================
    # MEMBERSHIP PLAN DISTRIBUTION
    # =====================================

    plan_data = Membership.objects.filter(
        status="ACTIVE",
        end_date__gte=today
    ).values(
        "plan__name"
    ).annotate(
        total=Count("id")
    ).order_by("plan__name")

    plan_labels = [
        item["plan__name"]
        for item in plan_data
    ]

    plan_values = [
        item["total"]
        for item in plan_data
    ]

    # =====================================
    # TRAINER PERFORMANCE
    # =====================================

    trainer_performance = Trainer.objects.annotate(
        assigned_members=Count(
            "assignments",
            filter=Q(assignments__is_active=True),
            distinct=True
        )
    ).order_by("-assigned_members", "full_name")

    total_trainers = Trainer.objects.count()

    active_trainers = Trainer.objects.filter(
        is_active=True
    ).count()

    total_assignments = TrainerAssignment.objects.filter(
        is_active=True
    ).count()

    # =====================================
    # DASHBOARD CONTEXT
    # =====================================

    context = {
        "page_title": "Dashboard",

        # Main statistics
        "total_members": total_members,
        "active_members": active_members,
        "today_attendance": today_attendance,
        "total_revenue": total_revenue,
        "active_memberships": active_memberships,
        "expiring_memberships": expiring_memberships,
        "recent_payments": recent_payments,

        # Revenue chart
        "revenue_labels": json.dumps(chart_labels),
        "revenue_values": json.dumps(revenue_values),

        # Attendance chart
        "attendance_labels": json.dumps(chart_labels),
        "attendance_values": json.dumps(attendance_values),

        # Membership plan chart
        "plan_labels": json.dumps(plan_labels),
        "plan_values": json.dumps(plan_values),

        # Trainer statistics
        "total_trainers": total_trainers,
        "active_trainers": active_trainers,
        "total_assignments": total_assignments,
        "trainer_performance": trainer_performance,
    }

    return render(
        request,
        "dashboard/index.html",
        context
    )
