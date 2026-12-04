from django.db import transaction
from django.db.models import Model, Q
from django.forms import BaseForm, modelformset_factory
from django.http import HttpRequest
from django.shortcuts import render

from ..common.htmx import HtmxViewSet, Item, action, can_edit, can_view
from ..common.views import (
    BaseCreate,
    BaseDelete,
    BaseDetail,
    BaseUpdate,
    create_object_log,
)
from ..mgmt.views import EnsureExtractionStartedMixin
from ..study.models import Study
from . import forms, models

# TODO - make sure HTML views efficiently query database, HTMX views lower priority


class ExperimentCreate(EnsureExtractionStartedMixin, BaseCreate):
    success_message = "Experiment created."
    parent_model = Study
    parent_template_name = "study"
    model = models.Experiment
    form_class = forms.ExperimentForm


class ExperimentUpdate(BaseUpdate):
    success_message = "Experiment updated."
    parent_model = Study
    parent_template_name = "study"
    model = models.Experiment
    form_class = forms.ExperimentForm
    template_name = "animalv2/experiment_update.html"


class ExperimentDetail(BaseDetail):
    model = models.Experiment


class ExperimentDelete(BaseDelete):
    success_message = "Experiment deleted."
    model = models.Experiment

    def get_success_url(self):
        return self.object.study.get_absolute_url()


class ExperimentViewSet(HtmxViewSet):
    actions = {"read", "update"}
    parent_model = Study
    model = models.Experiment
    form_fragment = "animalv2/fragments/_experiment_edit.html"
    detail_fragment = "animalv2/fragments/_experiment_table.html"

    @action(permission=can_view)
    def read(self, request: HttpRequest, *args, **kwargs):
        return render(request, self.detail_fragment, self.get_context_data())

    @action(methods=("get", "post"), permission=can_edit)
    def update(self, request: HttpRequest, *args, **kwargs):
        template = self.form_fragment
        data = request.POST if request.method == "POST" else None
        form = forms.ExperimentForm(data=data, instance=request.item.object)
        if request.method == "POST" and form.is_valid():
            self.perform_update(request.item, form)
            template = self.detail_fragment
        context = self.get_context_data(form=form)
        return render(request, template, context)


class ExperimentChildViewSet(HtmxViewSet):
    actions = {"create", "read", "update", "delete", "clone"}
    parent_model = models.Experiment
    model: type[Model]
    form_class: type[BaseForm]
    form_fragment = "common/fragments/_object_edit_row.html"
    detail_fragment: str
    formset_configurations = []

    @action(permission=can_view)
    def read(self, request: HttpRequest, *args, **kwargs):
        return render(request, self.detail_fragment, self.get_context_data())

    @action(methods=("get", "post"), permission=can_edit)
    def create(self, request: HttpRequest, *args, **kwargs):
        template = self.form_fragment
        formsets = []
        formsets_valid_if_present = True
        # TODO - refactor shared code between `create` and `update`?
        # TODO - errors in formset forms not rendering - show?
        if request.method == "POST":
            # make a copy; if we do any is_valid modifying of the data we need this...
            request.POST = request.POST.copy()

            form = self.form_class(request.POST, parent=request.item.parent)

            for formset_config in self.formset_configurations:
                formset = modelformset_factory(
                    formset_config.model_class,
                    form=formset_config.form_class,
                    can_delete=True,
                )(request.POST, prefix=formset_config.form_prefix)
                formsets.append(formset)

                if not formset.is_valid():
                    formsets_valid_if_present = False

            if form.is_valid() and formsets_valid_if_present:
                self.perform_create(request.item, form, formsets)
                template = self.detail_fragment
        else:
            form = self.form_class(parent=request.item.parent)
        context = self.get_context_data(form=form, formsets=formsets)
        return render(request, template, context)

    @action(methods=("get", "post"), permission=can_edit)
    def update(self, request: HttpRequest, *args, **kwargs):
        template = self.form_fragment
        if request.method == "POST":
            # make a copy; if we do any is_valid modifying of the data we need this...
            request.POST = request.POST.copy()

        data = request.POST if request.method == "POST" else None
        form = self.form_class(data=data, instance=request.item.object)

        formsets = []
        formsets_valid_if_present = True

        if request.method == "POST" and form.is_valid():
            for formset_config in self.formset_configurations:
                formset = modelformset_factory(
                    formset_config.model_class,
                    form=formset_config.form_class,
                    can_delete=True,
                )(request.POST, prefix=formset_config.form_prefix)
                formsets.append(formset)

                if not formset.is_valid():
                    formsets_valid_if_present = False

            if formsets_valid_if_present:
                self.perform_update(request.item, form, formsets)
                template = self.detail_fragment
        context = self.get_context_data(form=form, formsets=formsets)
        return render(request, template, context)

    @transaction.atomic
    def perform_update(self, item: Item, form, formsets=None):
        if formsets is None:
            formsets = []

        instance = form.save()
        create_object_log("Updated", instance, item.assessment.id, self.request.user.id)

        formset_idx = 0
        for formset in formsets:
            formset_config = self.formset_configurations[formset_idx]
            self.perform_formset_cud_operations(formset, formset_config, item.object)
            formset_idx += 1

    @transaction.atomic
    def perform_create(self, item: Item, form, formsets=None):
        if formsets is None:
            formsets = []

        item.object = form.save()
        create_object_log("Created", item.object, item.assessment.id, self.request.user.id)

        formset_idx = 0
        for formset in formsets:
            formset_config = self.formset_configurations[formset_idx]
            self.perform_formset_cud_operations(formset, formset_config, item.object)
            formset_idx += 1

    def perform_formset_cud_operations(self, formset, formset_config, parent_obj_instance):
        # creates/updates/deletes instances represented in the sub formset; logs them; etc.
        temp_instances = formset.save(commit=False)

        for obj in formset.deleted_objects:
            create_object_log("Deleted", obj, obj.get_assessment().id, self.request.user.id)
            obj.delete()

        parent_key = formset_config.form_class.formset_parent_key
        for temp_instance in temp_instances:
            setattr(temp_instance, parent_key, parent_obj_instance.id)
            is_create = temp_instance.id is None
            temp_instance.save()

            create_object_log(
                "Created" if is_create else "Updated",
                temp_instance,
                temp_instance.get_assessment().id,
                self.request.user.id,
            )

    @action(methods=("get", "post"), permission=can_edit)
    def delete(self, request: HttpRequest, *args, **kwargs):
        if request.method == "POST":
            context = {
                "attribute": self.model.__name__.lower(),
                "id": request.item.object.id,
            }
            self.perform_delete(request.item)
            return render(request, "common/fragments/_delete_rows.html", context)
        return render(request, self.detail_fragment, self.get_context_data())

    @action(methods=("post",), permission=can_edit)
    def clone(self, request: HttpRequest, *args, **kwargs):
        self.perform_clone(request.item)
        return render(request, self.detail_fragment, self.get_context_data())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["model"] = self.model.__name__.lower()
        context["app"] = "animalv2"

        try:
            context["customTemplateScriptContext"] = self.model.get_custom_context(
                self.request.item.assessment, context["form"]
            )
        except Exception:
            context["customTemplateScriptContext"] = {}

        formsets = kwargs.get("formsets", [])
        formsets = []
        for formset_idx, formset_config in enumerate(self.formset_configurations):
            formset = formsets[formset_idx] if formset_idx < len(formsets) else None

            if formset is None:
                formset = modelformset_factory(
                    formset_config.model_class,
                    form=formset_config.form_class,
                    can_delete=True,
                )(
                    # only show the subobjects related to this parent.
                    queryset=formset_config.model_class.objects.filter(
                        Q(
                            (
                                formset_config.form_class.formset_parent_key,
                                self.request.item.object.id,
                            )
                        )
                    ).order_by(formset_config.sort_field)
                    if self.request.item.object is not None
                    else formset_config.model_class.objects.none(),
                    prefix=formset_config.form_prefix,
                )

            formsets.append(
                {
                    "fragment": formset_config.template,
                    "instance": formset,
                    "helper": formset_config.helper_class(),
                }
            )

        context["formsets"] = formsets

        return context


# ExperimentChild subclasses...
class TestSubstanceViewSet(ExperimentChildViewSet):
    model = models.TestSubstance
    form_class = forms.TestSubstanceForm
    detail_fragment = "animalv2/fragments/testsubstance_row.html"


class GuidelineViewSet(ExperimentChildViewSet):
    model = models.Guideline
    form_class = forms.GuidelineForm
    detail_fragment = "animalv2/fragments/guideline_row.html"


class AnimalGroupViewSet(ExperimentChildViewSet):
    model = models.AnimalGroup
    form_class = forms.AnimalGroupForm
    detail_fragment = "animalv2/fragments/animalgroup_row.html"


class HusbandryViewSet(ExperimentChildViewSet):
    model = models.Husbandry
    form_class = forms.HusbandryForm
    detail_fragment = "animalv2/fragments/husbandry_row.html"


class TreatmentViewSet(ExperimentChildViewSet):
    model = models.Treatment
    form_class = forms.TreatmentForm
    detail_fragment = "animalv2/fragments/treatment_row.html"


class DoseGroupViewSet(ExperimentChildViewSet):
    model = models.DoseGroup
    form_class = forms.DoseGroupForm
    detail_fragment = "animalv2/fragments/dosegroup_row.html"


class DosePreparationViewSet(ExperimentChildViewSet):
    model = models.DosePreparation
    form_class = forms.DosePreparationForm
    detail_fragment = "animalv2/fragments/dosepreparation_row.html"


class EndpointViewSet(ExperimentChildViewSet):
    model = models.AnimalV2Endpoint
    form_class = forms.EndpointForm
    detail_fragment = "animalv2/fragments/endpoint_row.html"


class StatisticalAnalysisViewSet(ExperimentChildViewSet):
    model = models.StatisticalAnalysis
    form_class = forms.StatisticalAnalysisForm
    detail_fragment = "animalv2/fragments/statisticalanalysis_row.html"


class DoseResponseDataViewSet(ExperimentChildViewSet):
    model = models.DoseResponseData
    form_class = forms.DoseResponseDataForm
    detail_fragment = "animalv2/fragments/doseresponsedata_row.html"


class InterpretationViewSet(ExperimentChildViewSet):
    model = models.Interpretation
    form_class = forms.InterpretationForm
    detail_fragment = "animalv2/fragments/interpretation_row.html"
