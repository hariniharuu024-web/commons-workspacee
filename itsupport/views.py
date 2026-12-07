from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TicketForm
from .models import InternetPlan, PlanSubscription, SupportTicket


@login_required
def plan_list(request):
    plans = InternetPlan.objects.filter(is_active=True)
    current = (
        PlanSubscription.objects.filter(user=request.user, status="active")
        .select_related("plan")
        .first()
    )
    return render(request, "itsupport/plan_list.html", {"plans": plans, "current": current})


@login_required
@require_POST
def subscribe(request, pk):
    plan = get_object_or_404(InternetPlan, pk=pk, is_active=True)
    PlanSubscription.objects.filter(user=request.user, status="active").update(status="cancelled")
    PlanSubscription.objects.create(user=request.user, plan=plan)
    messages.success(request, f"You are now subscribed to the {plan.name} plan.")
    return redirect("itsupport:plans")


@login_required
@require_POST
def cancel_subscription(request):
    PlanSubscription.objects.filter(user=request.user, status="active").update(status="cancelled")
    messages.success(request, "Your internet plan has been cancelled.")
    return redirect("itsupport:plans")


@login_required
def ticket_list(request):
    tickets = SupportTicket.objects.filter(user=request.user)
    return render(request, "itsupport/ticket_list.html", {"tickets": tickets})


@login_required
def ticket_create(request):
    form = TicketForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        ticket = form.save(commit=False)
        ticket.user = request.user
        ticket.save()
        messages.success(request, f"Ticket #{ticket.pk} has been raised. Our IT team will respond soon.")
        return redirect("itsupport:ticket_detail", pk=ticket.pk)
    return render(request, "itsupport/ticket_form.html", {"form": form})


@login_required
def ticket_detail(request, pk):
    ticket = get_object_or_404(SupportTicket, pk=pk, user=request.user)
    return render(request, "itsupport/ticket_detail.html", {"ticket": ticket})
