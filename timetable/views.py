from django.shortcuts import redirect


def slot_timetable(request):
    """Redirect to the static slot timetable HTML page."""
    return redirect('/static/slot_timetable.html')
