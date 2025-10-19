from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from api.serializers import TripPlanSerializer
from .utils.route_planner import compute_trip_plan

@api_view(['POST'])
def plan_trip(request):
    serializer = TripPlanSerializer(data=request.data)
    if serializer.is_valid():
        plan = compute_trip_plan(serializer.validated_data)
        return Response(plan)
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def ping(request):
    return Response({"message": "pong"}, status=status.HTTP_200_OK)

@api_view(['POST'])
def generate_log(request):
    trip_data = request.data  # e.g. from previous API

    # Dummy log structure for now
    logs = [
        {"day": 1, "status": "Driving", "hours": 8},
        {"day": 1, "status": "Off Duty", "hours": 10},
        {"day": 2, "status": "Driving", "hours": 7},
    ]

    return Response({
        "status": "success",
        "logs": logs
    })
