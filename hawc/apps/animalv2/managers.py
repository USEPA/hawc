from ..common.models import BaseManager


class ExperimentManager(BaseManager):
    assessment_relation = "study__assessment"


class TestSubstanceManager(BaseManager):
    assessment_relation = "experiment__study__assessment"


class GuidelineManager(BaseManager):
    assessment_relation = "experiment__study__assessment"


class AnimalGroupManager(BaseManager):
    assessment_relation = "experiment__study__assessment"


class HusbandryManager(BaseManager):
    assessment_relation = "experiment__study__assessment"


class TreatmentManager(BaseManager):
    assessment_relation = "experiment__study__assessment"


class DoseGroupManager(BaseManager):
    assessment_relation = "experiment__study__assessment"


class DosePreparationManager(BaseManager):
    assessment_relation = "experiment__study__assessment"


class EndpointManager(BaseManager):
    assessment_relation = "experiment__study__assessment"


class StatisticalAnalysisManager(BaseManager):
    assessment_relation = "experiment__study__assessment"


class DoseResponseDataManager(BaseManager):
    assessment_relation = "experiment__study__assessment"


class InterpretationManager(BaseManager):
    assessment_relation = "experiment__study__assessment"
