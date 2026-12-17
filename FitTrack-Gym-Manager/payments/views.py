
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.db.models import Sum

from .models import Payment
from .forms import PaymentForm


# =====================================
# PAYMENT LIST
# =====================================

@login_required
def payment_list(request):

    payments = Payment.objects.select_related(
        "membership",
        "membership__member",
        "membership__plan"
    ).all()

    total_payments = payments.count()

    paid_amount = payments.filter(
        payment_status="PAID"
    ).aggregate(
        total=Sum("amount")
    )["total"] or 0

    pending_amount = payments.filter(
        payment_status="PENDING"
    ).aggregate(
        total=Sum("amount")
    )["total"] or 0

    context = {
        "payments": payments,
        "total_payments": total_payments,
        "paid_amount": paid_amount,
        "pending_amount": pending_amount,
    }

    return render(
        request,
        "payments/payment_list.html",
        context
    )


# =====================================
# ADD PAYMENT
# =====================================

@login_required
def payment_create(request):

    if request.method == "POST":

        form = PaymentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("payments:payment_list")

    else:
        form = PaymentForm()

    return render(
        request,
        "payments/payment_form.html",
        {
            "form": form,
            "page_title": "Add New Payment",
        }
    )


# =====================================
# EDIT PAYMENT
# =====================================

@login_required
def payment_edit(request, pk):

    payment = get_object_or_404(
        Payment,
        pk=pk
    )

    if request.method == "POST":

        form = PaymentForm(
            request.POST,
            instance=payment
        )

        if form.is_valid():
            form.save()
            return redirect("payments:payment_list")

    else:
        form = PaymentForm(instance=payment)

    return render(
        request,
        "payments/payment_form.html",
        {
            "form": form,
            "payment": payment,
            "page_title": "Edit Payment",
        }
    )


# =====================================
# DELETE PAYMENT
# =====================================

@login_required
@require_POST
def payment_delete(request, pk):

    payment = get_object_or_404(
        Payment,
        pk=pk
    )

    payment.delete()

    return redirect("payments:payment_list")


# =====================================
# PAYMENT RECEIPT
# =====================================

@login_required
def payment_receipt(request, pk):

    payment = get_object_or_404(
        Payment.objects.select_related(
            "membership",
            "membership__member",
            "membership__plan"
        ),
        pk=pk
    )

    receipt_number = f"NEX-REC-{payment.pk:06d}"

    context = {
        "payment": payment,
        "receipt_number": receipt_number,
    }

    return render(
        request,
        "payments/payment_receipt.html",
        context
    )
