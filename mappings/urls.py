from django.urls import path
from .views import MappingListCreateView, MappingDetailView, PatientDoctorsView

urlpatterns = [
    path("", MappingListCreateView.as_view(), name="mapping_list_create"),
    path("<int:pk>/", MappingDetailView.as_view(), name="mapping_detail"),
    path("patient/<int:patient_id>/", PatientDoctorsView.as_view(), name="patient_doctors"),
]
