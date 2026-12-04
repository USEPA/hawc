from django.contrib import admin

from . import models


class ExperimentAdmin(admin.ModelAdmin):
    search_fields = ("name", "study__short_citation")
    list_display = (
        "id",
        "name",
        "study",
        "experiment_type",
        "created",
        "last_updated",
    )
    list_filter = ("created",)
    raw_id_fields = ("study",)
    inlines = []

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related("study")


admin.site.register(models.Experiment, ExperimentAdmin)
admin.site.register(models.TestSubstance)
admin.site.register(models.Guideline)
admin.site.register(models.AnimalGroup)
admin.site.register(models.Husbandry)
admin.site.register(models.Treatment)
admin.site.register(models.DoseGroup)
admin.site.register(models.DosePreparation)
admin.site.register(models.AnimalV2Endpoint)
admin.site.register(models.StatisticalAnalysis)
admin.site.register(models.DoseResponseData)
admin.site.register(models.Interpretation)
