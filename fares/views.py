from django.shortcuts import render

ROUTES = {
    "atmakur": {"name": "Nellore to Atmakur", "fare": 60},
    "kavali": {"name": "Nellore to Kavali", "fare": 80},
    "gudur": {"name": "Nellore to Gudur", "fare": 50},
}


def home(request):
    route_id = request.POST.get("route", "")
    tickets = request.POST.get("tickets", "1")
    total = None
    bill = None
    error = ""

    if request.method == "POST":
        route = ROUTES.get(route_id)

        try:
            count = int(tickets)
        except ValueError:
            count = 0

        if route and 1 <= count <= 10:
            total = route["fare"] * count
            bill = {
                "route": route["name"],
                "tickets": count,
                "fare": route["fare"],
                "total": total,
            }
        else:
            error = "Select a route and enter a whole number from 1 to 10."

    return render(request, "fares/home.html", {
        "routes": ROUTES,
        "selected_route": route_id,
        "tickets": tickets,
        "total": total,
        "bill": bill,
        "error": error,
    })