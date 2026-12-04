from crispy_forms import layout as cfl
from django import forms
from django.forms import ModelForm

from ..common.forms import ArrayCheckboxSelectMultiple, BaseFormHelper, JSONListWidget
from . import constants, models


def set_textarea_height(fields: dict, n_rows: int = 3):
    for field in fields.values():
        if isinstance(field.widget, forms.Textarea):
            field.widget.attrs["rows"] = n_rows


class ExperimentForm(ModelForm):
    class Meta:
        model = models.Experiment
        exclude = ("study",)
        widgets = {
            "dev_or_repro_toxicity_types": ArrayCheckboxSelectMultiple(
                choices=constants.DevelopmentalOrReproductiveToxicityType.choices
            ),
        }

    def __init__(self, *args, **kwargs):
        parent = kwargs.pop("parent", None)
        super().__init__(*args, **kwargs)
        if parent:
            self.instance.study = parent

    @property
    def helper(self):
        # by default take-up the whole row
        for fld in list(self.fields.keys()):
            widget = self.fields[fld].widget
            if type(widget) is not forms.CheckboxInput:
                widget.attrs["class"] = "form-control"

        if self.instance.id:
            inputs = {
                "legend_text": f"Update {self.instance}",
            }
            helper = BaseFormHelper(self, **inputs)
            helper.form_tag = False
        else:
            inputs = {
                "legend_text": "Create new experiment",
                "help_text": """
                    Create a new experiment. Each experiment is associated with a
                    study, and may have one or more collections of animals. For
                    example, one experiment may be a 2-year cancer bioassay,
                    while another multi-generational study. It is possible to
                    create multiple separate experiments within a single study,
                    with different study-designs, durations, or test-species.""",
                "cancel_url": self.instance.study.get_absolute_url(),
            }
            helper = BaseFormHelper(self, **inputs)

        helper.form_id = "aniv2-experiment-form"
        helper.add_row("experiment_type", 2, "col-md-6")
        # helper.add_row("route_of_administration", 2, "col-md-6")
        # helper.add_row("guideline_name", 3, "col-md-4")
        # set_textarea_height(self.fields)

        return helper


class TestSubstanceForm(forms.ModelForm):
    class Meta:
        model = models.TestSubstance
        exclude = ("experiment",)
        widgets = {
            "expiration_date": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        experiment = kwargs.pop("parent", None)
        prefix = f"testsubstance-{kwargs.get('instance').pk if 'instance' in kwargs else 'new'}"
        super().__init__(*args, prefix=prefix, **kwargs)
        if experiment:
            self.instance.experiment = experiment

    @property
    def helper(self):
        helper = BaseFormHelper(self)
        helper.form_tag = False
        helper.add_row("composition", 2, "col-md-6")
        helper.add_row("purity", 2, "col-md-6")
        helper.add_row("expiration_date", 2, "col-md-6")

        return helper


class GuidelineForm(forms.ModelForm):
    class Meta:
        model = models.Guideline
        exclude = ("experiment",)

    def __init__(self, *args, **kwargs):
        experiment = kwargs.pop("parent", None)
        prefix = f"guideline-{kwargs.get('instance').pk if 'instance' in kwargs else 'new'}"
        super().__init__(*args, prefix=prefix, **kwargs)
        if experiment:
            self.instance.experiment = experiment

    @property
    def helper(self):
        helper = BaseFormHelper(self)
        helper.form_tag = False
        helper.add_row("number", 2, "col-md-6")

        return helper


class AnimalGroupForm(forms.ModelForm):
    class Meta:
        model = models.AnimalGroup
        exclude = ("experiment",)

        widgets = {
            "husbandry_data": JSONListWidget(
                prefix="husbandry_data",
                row_fields=models.AnimalGroup.husbandry_subfields,
                render_style="table",
            )
        }

    def __init__(self, *args, **kwargs):
        experiment = kwargs.pop("parent", None)
        prefix = f"animalgroup-{kwargs.get('instance').pk if 'instance' in kwargs else 'new'}"
        super().__init__(*args, prefix=prefix, **kwargs)
        if experiment:
            self.instance.experiment = experiment

    @property
    def helper(self):
        helper = BaseFormHelper(self)
        helper.form_tag = False
        helper.add_row("generation", 2, "col-md-6")
        helper.add_row("cohort_type", 2, "col-md-6")
        helper.add_row("source", 2, "col-md-6")
        helper.add_row("sex", 3, "col-md-4")

        return helper


class HusbandryForm(forms.ModelForm):
    class Meta:
        model = models.Husbandry
        exclude = ("experiment",)

    def __init__(self, *args, **kwargs):
        experiment = kwargs.pop("parent", None)
        prefix = f"husbandry-{kwargs.get('instance').pk if 'instance' in kwargs else 'new'}"
        super().__init__(*args, prefix=prefix, **kwargs)
        if experiment:
            self.instance.experiment = experiment

        self.fields["animal_group"].queryset = self.instance.experiment.aniv2_animalgroups.all()

    @property
    def helper(self):
        helper = BaseFormHelper(self)
        helper.form_tag = False
        helper.add_row("animal_group", 2, "col-md-6")
        helper.add_row("animal_randomization", 2, "col-md-6")
        helper.add_row("cage_material", 2, "col-md-6")
        helper.add_row("bedding_material", 2, "col-md-6")
        helper.add_row("enrichment_material", 2, "col-md-6")
        helper.add_row("water_bottle_material", 2, "col-md-6")
        helper.add_row("animal_identification", 2, "col-md-6")
        helper.add_row("water", 2, "col-md-6")

        return helper


class TreatmentForm(forms.ModelForm):
    class Meta:
        model = models.Treatment
        exclude = ("experiment",)

    def __init__(self, *args, **kwargs):
        experiment = kwargs.pop("parent", None)
        prefix = f"treatment-{kwargs.get('instance').pk if 'instance' in kwargs else 'new'}"
        super().__init__(*args, prefix=prefix, **kwargs)
        if experiment:
            self.instance.experiment = experiment

        self.fields["test_substance"].queryset = self.instance.experiment.testsubstances.all()

    @property
    def helper(self):
        helper = BaseFormHelper(self)
        helper.form_tag = False
        helper.add_row("route_of_exposure", 2, "col-md-6")
        helper.add_row("exposure_method", 2, "col-md-6")
        helper.add_row("age_start", 2, "col-md-6")
        helper.add_row("age_end", 2, "col-md-6")
        helper.add_row("verification", 3, "col-md-4")

        return helper


class DoseGroupForm(forms.ModelForm):
    class Meta:
        model = models.DoseGroup
        exclude = ("experiment",)

    def __init__(self, *args, **kwargs):
        experiment = kwargs.pop("parent", None)
        prefix = f"dosegroup-{kwargs.get('instance').pk if 'instance' in kwargs else 'new'}"
        super().__init__(*args, prefix=prefix, **kwargs)
        if experiment:
            self.instance.experiment = experiment

        self.fields["treatment"].queryset = self.instance.experiment.treatments.all()
        self.fields["animal_group"].queryset = self.instance.experiment.aniv2_animalgroups.all()

    @property
    def helper(self):
        helper = BaseFormHelper(self)
        helper.form_tag = False
        helper.add_row("treatment", 2, "col-md-6")
        helper.add_row("dose_group_type", 2, "col-md-6")
        helper.add_row("dose_value", 3, "col-md-4")

        return helper


class DosePreparationForm(forms.ModelForm):
    class Meta:
        model = models.DosePreparation
        exclude = ("experiment",)

    def __init__(self, *args, **kwargs):
        experiment = kwargs.pop("parent", None)
        prefix = f"dosepreparation-{kwargs.get('instance').pk if 'instance' in kwargs else 'new'}"
        super().__init__(*args, prefix=prefix, **kwargs)
        if experiment:
            self.instance.experiment = experiment

        self.fields["dose_group"].queryset = self.instance.experiment.aniv2_dosegroups.all()

    @property
    def helper(self):
        helper = BaseFormHelper(self)
        helper.form_tag = False
        helper.add_row("dose_group", 3, "col-md-4")
        helper.add_row("unit", 4, "col-md-3")
        helper.add_row("stability", 4, "col-md-3")
        helper.add_row("analytical_verification", 2, "col-md-6")
        helper.add_row("preparation_frequency", 4, "col-md-3")

        return helper


class EndpointForm(forms.ModelForm):
    class Meta:
        model = models.AnimalV2Endpoint
        exclude = (
            "assessment",
            "experiment",
            "effects",
        )

        widgets = {
            "system_term": forms.HiddenInput,
            "name_term": forms.HiddenInput,
            "organ_term": forms.HiddenInput,
            "effect_term": forms.HiddenInput,
            "effect_subtype_term": forms.HiddenInput,
        }

    def __init__(self, *args, **kwargs):
        experiment = kwargs.pop("parent", None)
        prefix = f"endpoint-{kwargs.get('instance').pk if 'instance' in kwargs else 'new'}"
        super().__init__(*args, prefix=prefix, **kwargs)
        if experiment:
            self.instance.experiment = experiment
            self.instance.assessment = experiment.get_assessment()

        self.fields["animal_group"].queryset = self.instance.experiment.aniv2_animalgroups.all()

    @property
    def helper(self):
        helper = BaseFormHelper(self)
        helper.form_tag = False
        helper.add_row("observation_time", 3, "col-md-4")
        helper.add_row("blinding", 2, "col-md-6")
        helper.add_row("data_reported", 3, "col-md-4")
        helper.add_row("dataset_type", 2, "col-md-6")

        helper.layout.insert(
            helper.find_layout_idx_for_field_name("name"),
            cfl.Div(id="vocabWidgets"),
        )

        return helper

    NAME_REQ = "Endpoint is required"

    def clean(self):
        cleaned_data = super().clean()

        # the name input is hidden and overridden, so any "name" field error
        # must be displayed instead as a non_field_error
        name_error = self.errors.get("name", None)
        if name_error is not None:
            self.add_error(None, self.NAME_REQ)

        return cleaned_data


class StatisticalAnalysisForm(forms.ModelForm):
    class Meta:
        model = models.StatisticalAnalysis
        exclude = ("experiment",)

    def __init__(self, *args, **kwargs):
        experiment = kwargs.pop("parent", None)
        prefix = (
            f"statisticalanalysis-{kwargs.get('instance').pk if 'instance' in kwargs else 'new'}"
        )
        super().__init__(*args, prefix=prefix, **kwargs)
        if experiment:
            self.instance.experiment = experiment

        self.fields["endpoint"].queryset = self.instance.experiment.aniv2_endpoints.all()

    @property
    def helper(self):
        helper = BaseFormHelper(self)
        helper.form_tag = False

        return helper


class DoseResponseDataForm(forms.ModelForm):
    class Meta:
        model = models.DoseResponseData
        exclude = ("experiment",)

    def __init__(self, *args, **kwargs):
        experiment = kwargs.pop("parent", None)
        prefix = f"doseresponsedata-{kwargs.get('instance').pk if 'instance' in kwargs else 'new'}"
        super().__init__(*args, prefix=prefix, **kwargs)
        if experiment:
            self.instance.experiment = experiment

        self.fields["endpoint"].queryset = self.instance.experiment.aniv2_endpoints.all()
        self.fields["dose_group"].queryset = self.instance.experiment.aniv2_dosegroups.all()
        self.fields["comparator_dose_group"].queryset = models.DoseGroup.objects.filter(
            experiment=self.instance.experiment, dose_group_type=constants.DoseGroupType.REF
        )

    def clean(self):
        data = super().clean()

        dose_group = data["dose_group"]
        comparator_dose_group = data["comparator_dose_group"]
        if (
            dose_group.id == comparator_dose_group.id
        ):  # etc. etc. -- spec says "eligible values = dose groups associated  with the same experiment and eligible for use as a comparator AND NOT =Dose Group ID AND NOT = Vehicle"...some of this maybe we can prefill the UI with legal values and/or do some client-side validation and/or catch it here...
            msg = "Dose Group and Comparator Dose Group cannot be identical"
            self.add_error("comparator_dose_group", msg)
        elif comparator_dose_group.dose_group_type != constants.DoseGroupType.REF:
            msg = "Comparator Dose Group must be of type 'Reference / Comparator'"  # should never happen given queryset definition, but just in case...
            self.add_error("comparator_dose_group", msg)

        return data

    @property
    def helper(self):
        helper = BaseFormHelper(self)
        helper.form_tag = False

        return helper


class InterpretationForm(forms.ModelForm):
    class Meta:
        model = models.Interpretation
        exclude = ("experiment",)

    def __init__(self, *args, **kwargs):
        experiment = kwargs.pop("parent", None)
        prefix = f"interpretation-{kwargs.get('instance').pk if 'instance' in kwargs else 'new'}"
        super().__init__(*args, prefix=prefix, **kwargs)
        if experiment:
            self.instance.experiment = experiment

        self.fields["endpoint"].queryset = self.instance.experiment.aniv2_endpoints.all()

    @property
    def helper(self):
        helper = BaseFormHelper(self)
        helper.form_tag = False

        return helper
