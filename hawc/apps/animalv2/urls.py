from django.urls import include, path
from rest_framework.routers import SimpleRouter

from . import api, views

router = SimpleRouter()
router.register("experiment", api.ExperimentViewSet, basename="experiment")

app_name = "animalv2"
urlpatterns = [
    path("api/", include((router.urls, "api"))),
    # Experiment
    path(
        "study/<int:pk>/experiment/create/",
        views.ExperimentCreate.as_view(),
        name="experiment_create",
    ),
    path(
        "experiment/<int:pk>/update/",
        views.ExperimentUpdate.as_view(),
        name="experiment_update",
    ),
    path(
        "experiment/<int:pk>/",
        views.ExperimentDetail.as_view(),
        name="experiment_detail",
    ),
    path(
        "experiment/<int:pk>/delete/",
        views.ExperimentDelete.as_view(),
        name="experiment_delete",
    ),
    # HTMX ViewSet
    path(
        "experimentv2/<int:pk>/<slug:action>/",
        views.ExperimentViewSet.as_view(),
        name="experiment-htmx",
    ),
    path(
        "testsubstance/<int:pk>/<slug:action>/",
        views.TestSubstanceViewSet.as_view(),
        name="testsubstance-htmx",
    ),
    path(
        "guideline/<int:pk>/<slug:action>/",
        views.GuidelineViewSet.as_view(),
        name="guideline-htmx",
    ),
    path(
        "animalgroup/<int:pk>/<slug:action>/",
        views.AnimalGroupViewSet.as_view(),
        name="animalgroup-htmx",
    ),
    path(
        "husbandry/<int:pk>/<slug:action>/",
        views.HusbandryViewSet.as_view(),
        name="husbandry-htmx",
    ),
    path(
        "treatment/<int:pk>/<slug:action>/",
        views.TreatmentViewSet.as_view(),
        name="treatment-htmx",
    ),
    path(
        "dosegroup/<int:pk>/<slug:action>/",
        views.DoseGroupViewSet.as_view(),
        name="dosegroup-htmx",
    ),
    path(
        "dosepreparation/<int:pk>/<slug:action>/",
        views.DosePreparationViewSet.as_view(),
        name="dosepreparation-htmx",
    ),
    path(
        "animalv2endpoint/<int:pk>/<slug:action>/",
        views.EndpointViewSet.as_view(),
        name="animalv2endpoint-htmx",
    ),
    path(
        "statisticalanalysis/<int:pk>/<slug:action>/",
        views.StatisticalAnalysisViewSet.as_view(),
        name="statisticalanalysis-htmx",
    ),
    path(
        "doseresponsedata/<int:pk>/<slug:action>/",
        views.DoseResponseDataViewSet.as_view(),
        name="doseresponsedata-htmx",
    ),
    path(
        "interpretation/<int:pk>/<slug:action>/",
        views.InterpretationViewSet.as_view(),
        name="interpretation-htmx",
    ),
]
