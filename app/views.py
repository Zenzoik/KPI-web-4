from urllib.parse import urlencode

from django.http import Http404
from django.shortcuts import redirect, render

from .data import (
    add_type_to_fuel,
    get_all_fuels,
    get_all_issues,
    get_all_types,
    get_fuel_by_id,
)


def home(request):
    fuels = get_all_fuels()
    context = {
        "fuels": fuels[:3],
        "fuel_count": len(fuels),
        "type_count": len(get_all_types()),
        "issue_count": len(get_all_issues()),
    }
    return render(request, "app/index.html", context)


def fuels(request):
    selected_type = request.GET.get("type")
    fuels_list = get_all_fuels()

    if selected_type:
        filtered = []
        for fuel in fuels_list:
            if str(fuel["fuel_type_id"]) == selected_type:
                filtered.append(fuel)
        fuels_list = filtered

    context = {
        "fuels": fuels_list,
        "fuel_types": get_all_types(),
        "selected_type": selected_type,
    }
    return render(request, "app/fuels.html", context)


def fuel_detail(request, fuel_id):
    fuel = get_fuel_by_id(fuel_id)
    if fuel is None:
        raise Http404("Позицію ПММ не знайдено")

    context = {
        "fuel": add_type_to_fuel(fuel),
    }
    return render(request, "app/fuel_detail.html", context)


def issue_fuel(request, fuel_id):
    fuel = get_fuel_by_id(fuel_id)
    if fuel is None:
        raise Http404("Позицію ПММ не знайдено")

    if request.method == "POST":
        params = {
            "fuel_id": fuel_id,
            "amount": request.POST.get("amount_liters", ""),
            "destination": request.POST.get("destination", ""),
        }
        return redirect("/issues/?" + urlencode(params))

    return redirect("fuel_detail", fuel_id=fuel_id)


def fuel_types(request):
    context = {
        "fuel_types": get_all_types(),
    }
    return render(request, "app/fuel_types.html", context)


def issues(request):
    context = {
        "issues": get_all_issues(),
        "new_fuel_id": request.GET.get("fuel_id"),
        "new_amount": request.GET.get("amount"),
        "new_destination": request.GET.get("destination"),
    }
    return render(request, "app/issues.html", context)
