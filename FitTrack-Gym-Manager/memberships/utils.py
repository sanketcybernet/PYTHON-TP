
from django.utils import timezone
from .models import Membership


def update_membership_status():

    today = timezone.localdate()

    expired_memberships = Membership.objects.filter(
        status="ACTIVE",
        end_date__lt=today
    )

    updated_count = expired_memberships.update(
        status="EXPIRED"
    )

    return updated_count
