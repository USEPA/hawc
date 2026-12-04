from django.db import models


class YesNoNr(models.TextChoices):
    YS = "YS", "Yes"
    NO = "NO", "No"
    NR = "NR", "Not reported"


class YesNoNs(models.TextChoices):
    YS = "YS", "yes"
    NO = "NO", "no"
    NS = "NS", "not specified"


class ExperimentType(models.TextChoices):
    ACU = "ACU", "acute"
    SHT = "SHT", "short-term"
    SCT = "SCT", "sub-chronic toxicity"
    CT = "CT", "chronic toxicity"
    CAN = "CAN", "cancer"
    DTR = "DTR", "developmental toxicity and repro"
    MUT = "MUT", "mutagenicity"
    NR = "NR", "not reported"
    OTH = "OTH", "other"


class DevelopmentalOrReproductiveToxicityType(models.TextChoices):
    RE = "RE", "Reproduction studies (one, two and multi-generational studies"
    DN = "DN", "Developmental neurotoxicity"
    DI = "DI", "Developmental immunotoxicity studies "
    PD = "PD", "Pubertal development "
    FR = "FR", "Female reproductive toxicity"
    EF = "EF", "Embryo-fetal development studies"
    PP = "PP", "Perinatal/postnatal development"


class TestSubstanceComposition(models.TextChoices):
    MET = "MET", "metabolite"
    MIX = "MIX", "mixture"
    MUL = "MUL", "multiple substances"
    FOR = "FOR", "formulation"
    PAR = "PAR", "parent"


class TestSubstancePurity(models.TextChoices):
    AN = "AN", "analytical grade"
    TE = "TE", "technical grade"
    NS = "NS", "purity not specified"
    NA = "NA", "not applicable (e.g. in silico study) "


class AnimalGroupGeneration(models.TextChoices):
    P0 = "P0", "P0"
    P1 = "P1", "P1"
    P2 = "P2", "P2"
    F0 = "F0", "F0"
    F1 = "F1", "F1"
    F2 = "F2", "F2"
    UN = "UN", "unknown/not reported"
    OT = "OT", "other"


class AnimalGroupCohortType(models.TextChoices):
    SAT = "SAT", "satellite"
    REC = "REC", "recovery"
    SEN = "SEN", "sentinel"
    INT = "INT", "interim"
    TER = "TER", "terminal"
    PM1 = "PM1", "post first mating"
    PM2 = "PM2", "post second mating"
    PM3 = "PM3", "post third mating"
    OTH = "OTH", "other"


"""
# plus short prefixes as used on strains (CAT/CT, etc.)
class AnimalGroupSpecies(models.TextChoices):
    CAT = "CAT", "Cat"  # CT
    DOG = "DOG", "Dog"  # DG
    GUPIG = "GUPIG", "Guinea Pig"  # GP
    HAMST = "HAMST", "Hamster"  # HM
    MOUSE = "MOUSE", "Mouse"  # MO
    MINK = "MINK", "Mink"  # MK
    PIG = "PIG", "Pig"  # PG
    PRIMT = "PRIMT", "Primate"  # PR
    RABBT = "RABBT", "Rabbit"  # RB
    RAT = "RAT", "Rat"  # RT
    NR = "NR", "Not reported"
    OTHER = "OTHER", "Other, specify with remark"


class AnimalGroupStrain(models.TextChoices):
	FOO = FOO, "Alderley Park"
	BAR = BAR, "Alderly Park albino SPF"
	XXXXXX = XXXXXX, "Alderly Park I, S.P.F. albino"
	XXXXXX = XXXXXX, "Alpk: AP"
	XXXXXX = XXXXXX, "Alpk: APfSD"
	XXXXXX = XXXXXX, "Alpk: APSD"
	XXXXXX = XXXXXX, "Alpk:AP (Wistar derived)"
	XXXXXX = XXXXXX, "Alpk:APfCD-1"
	XXXXXX = XXXXXX, "Alpk:APfSD"
	XXXXXX = XXXXXX, "American Dutch"
	XXXXXX = XXXXXX, "B6C3F1"
	XXXXXX = XXXXXX, "B6C3F1/Crl BR"
	XXXXXX = XXXXXX, "BALB/c"
	XXXXXX = XXXXXX, "BDF1"
	DBEAGL = DBEAGL, "beagle"
	XXXXXX = XXXXXX, "Bor NMRI (SPF HAN)"
	XXXXXX = XXXXXX, "Bor:WISW(SPF Cpb)"
	XXXXXX = XXXXXX, "Carworth Farms (CF-1)"
	XXXXXX = XXXXXX, "CD"
	XXXXXX = XXXXXX, "CD (Sprague Dawley)"
	XXXXXX = XXXXXX, "CD (Sprague-Dawley)"
	XXXXXX = XXXXXX, "CD BR"
	XXXXXX = XXXXXX, "CD BR VAF/Plus"
	XXXXXX = XXXXXX, "CD CRL:CD-BR"
	XXXXXX = XXXXXX, "CD Sprague-Dawley"
	XXXXXX = XXXXXX, "CD(SD)BR"
	XXXXXX = XXXXXX, "CD(SD)BR albino"
	XXXXXX = XXXXXX, "CD(SD)ICS BR"
	XXXXXX = XXXXXX, "CD(SD)IGS BR"
	XXXXXX = XXXXXX, "CD(SD)IGS Sprague Dawley"
	XXXXXX = XXXXXX, "CD, outbred albino"
	XXXXXX = XXXXXX, "CD-1"
	XXXXXX = XXXXXX, "CDÂ®BR VAF/PlusÂ® (Sprague Dawley)"
	XXXXXX = XXXXXX, "CDBR"
	XXXXXX = XXXXXX, "CFLP"
	XXXXXX = XXXXXX, "Charles River"
	XXXXXX = XXXXXX, "Charles River (CD)"
	XXXXXX = XXXXXX, "Charles River CD"
	XXXXXX = XXXXXX, "Chbb: THOM (SPF) Wistar"
	XXXXXX = XXXXXX, "Chinchilla"
	XXXXXX = XXXXXX, "Cjr:CD"
	XXXXXX = XXXXXX, "COBS CD"
	XXXXXX = XXXXXX, "COBS CD(SD)BR"
	XXXXXX = XXXXXX, "COBSÂ® CDÂ®"
	XXXXXX = XXXXXX, "Colworth Wistar"
	XXXXXX = XXXXXX, "Crj: CD-1 (ICR)"
	XXXXXX = XXXXXX, "Crj:CD (SD)"
	XXXXXX = XXXXXX, "Crl CD(SD) IGS BR"
	XXXXXX = XXXXXX, "Crl COBS CD(SD)BR"
	XXXXXX = XXXXXX, "Crl: CD"
	XXXXXX = XXXXXX, "Crl: CD (SD) IGS BR"
	XXXXXX = XXXXXX, "Crl: CD B"
	XXXXXX = XXXXXX, "Crl: CD BR"
	XXXXXX = XXXXXX, "Crl: CD BR rats"
	XXXXXX = XXXXXX, "Crl: CD BR VAF/Plus"
	XXXXXX = XXXXXX, "Crl: CD(SD) BRVAF/Plus"
	XXXXXX = XXXXXX, "Crl: CD(SD)BR"
	XXXXXX = XXXXXX, "Crl: CD-1"
	XXXXXX = XXXXXX, "Crl: COBS CD"
	XXXXXX = XXXXXX, "Crl: COBS CD(SD)BR"
	XXXXXX = XXXXXX, "Crl: COBS SD CD"
	XXXXXX = XXXXXX, "Crl: COBSÂ® CDÂ®"
	XXXXXX = XXXXXX, "Crl:CD"
	XXXXXX = XXXXXX, "Crl:CD (SD) BRVAF/Plus"
	XXXXXX = XXXXXX, "Crl:CD (SD) IGS BR"
	XXXXXX = XXXXXX, "Crl:CD BR"
	XXXXXX = XXXXXX, "Crl:CD BR VAF Plus"
	XXXXXX = XXXXXX, "Crl:CD BR VAF/Plus"
	XXXXXX = XXXXXX, "Crl:CD VAF/PlusÂ®"
	XXXXXX = XXXXXX, "Crl:CD VAP/Plus"
	XXXXXX = XXXXXX, "Crl:CD(BR)SD"
	XXXXXX = XXXXXX, "Crl:CD(R)BR Sprague Dawley (CD)"
	XXXXXX = XXXXXX, "Crl:CD(SD) BR VAF/PLUS"
	XXXXXX = XXXXXX, "Crl:CD(SD)BR"
	XXXXXX = XXXXXX, "Crl:CD(SD)IGS BR"
	XXXXXX = XXXXXX, "Crl:CD-1 (ICR) BR"
	XXXXXX = XXXXXX, "Crl:CD1(CR)BR"
	XXXXXX = XXXXXX, "Crl:CD-1(ICR)BR"
	XXXXXX = XXXXXX, "Crl:CD-1(ICR)BR (VAF plus)"
	XXXXXX = XXXXXX, "Crl:CDÂ® (SD)IGS BR"
	XXXXXX = XXXXXX, "Crl:CDÂ®(SD)BR"
	XXXXXX = XXXXXX, "Crl:CDÂ®BR VAF/Plus"
	XXXXXX = XXXXXX, "Crl:CDÂ®BR VAF/PlusÂ®"
	XXXXXX = XXXXXX, "Crl:CDBR"
	XXXXXX = XXXXXX, "Crl:CDBR/VAF/Plus"
	XXXXXX = XXXXXX, "Crl:COBS CD"
	XXXXXX = XXXXXX, "Crl:COBS CD (SD) BR"
	XXXXXX = XXXXXX, "Crl:COBS CD(SD)BR"
	XXXXXX = XXXXXX, "Crl:COBS VAF CDÂ® (SD)BR"
	XXXXXX = XXXXXX, "Crl:COBS/CD(SD)"
	XXXXXX = XXXXXX, "Crl:COBSÂ® CDÂ® (SD) BR"
	XXXXXX = XXXXXX, "Crl:COBSÂ®CDÂ® (SD)BR"
	XXXXXX = XXXXXX, "Crl:COBSÂ®CDÂ®(SD)BR"
	XXXXXX = XXXXXX, "Dla Hra: [NZW]SPF"
	XXXXXX = XXXXXX, "Dli:NZW"
	XXXXXX = XXXXXX, "Dutch"
	XXXXXX = XXXXXX, "Dutch Belted"
	XXXXXX = XXXXXX, "Dutch-Belted"
	XXXXXX = XXXXXX, "Fischer 344"
	XXXXXX = XXXXXX, "Fischer 344/N"
	XXXXXX = XXXXXX, "Fischer F344"
	XXXXXX = XXXXXX, "GlxBrlHan:WI"
	XXXXXX = XXXXXX, "golden syrian"
	XXXXXX = XXXXXX, "Hanlbm: WIST (SPF)"
	XXXXXX = XXXXXX, "Har:PF/CF (NZW)BR"
	XXXXXX = XXXXXX, "hartley"
	XXXXXX = XXXXXX, "Himalayan"
	XXXXXX = XXXXXX, "Himalayan (Chbb: HM)"
	XXXXXX = XXXXXX, "Himalayan (CHBB:HM)"
	XXXXXX = XXXXXX, "Himalayan, CHBB:HM"
	XXXXXX = XXXXXX, "Himalayan; Hoe HIMK(SPFWiga)"
	XXXXXX = XXXXXX, "Hoe: WISKf strain, SPF 71"
	XXXXXX = XXXXXX, "Hoe: WISKf(SPF71) Wistar"
	XXXXXX = XXXXXX, "Hoe:NMRIf(SPF71)"
	XXXXXX = XXXXXX, "Hoe:NMRKf(SPF71)"
	XXXXXX = XXXXXX, "Hra: (NZW)SPF"
	XXXXXX = XXXXXX, "Hra: (NZW)SPR"
	XXXXXX = XXXXXX, "Hra:(NZW)SPF"
	XXXXXX = XXXXXX, "Hsd Cpb:WU"
	XXXXXX = XXXXXX, "Hsd Cpd:WU (SPF Cpb)"
	XXXXXX = XXXXXX, "HSD(SD)"
	XXXXXX = XXXXXX, "HY/CR New Zealand White"
	XXXXXX = XXXXXX, "hybrids of RII/I x RII/2"
	XXXXXX = XXXXXX, "ICR mouse"
	XXXXXX = XXXXXX, "ICR-JCL"
	XXXXXX = XXXXXX, "Japanese White (KBL:JW)"
	XXXXXX = XXXXXX, "JW-NIBS"
	XXXXXX = XXXXXX, "Kbl: Japanese White"
	XXXXXX = XXXXXX, "Kbs:NZW"
	XXXXXX = XXXXXX, "Long Evans"
	XXXXXX = XXXXXX, "Macaca fascicularis"
	XXXXXX = XXXXXX, "Marmoset"
	XXXXXX = XXXXXX, "mongrel"
	XXXXXX = XXXXXX, "New Zealand"
	XXXXXX = XXXXXX, "New Zealand White"
	XXXXXX = XXXXXX, "New Zealand White [Hra: (NZW) SPF]"
	XXXXXX = XXXXXX, "New Zealand White [Hra: (NZW)SPF]"
	XXXXXX = XXXXXX, "New Zealand White [HY/CR]"
	XXXXXX = XXXXXX, "New Zealand White SPF"
	XXXXXX = XXXXXX, "New Zealand White, Hra: (NZW) SPF"
	XXXXXX = XXXXXX, "New Zealand White/Minikin"
	XXXXXX = XXXXXX, "OFA-SD"
	XXXXXX = XXXXXX, "Osborne-Mendel"
	XXXXXX = XXXXXX, "ranch wild brown"
	XXXXXX = XXXXXX, "Russian (Chbb:HM, SPF)"
	XXXXXX = XXXXXX, "Russian Chbb:HM"
	XXXXXX = XXXXXX, "SD-JCL"
	XXXXXX = XXXXXX, "SPF Wistar, KFM-HAN"
	XXXXXX = XXXXXX, "SPF71"
	XXXXXX = XXXXXX, "Sprague Dawley"
	XXXXXX = XXXXXX, "Sprague Dawley (CD BR VAF/Plus)"
	XXXXXX = XXXXXX, "Sprague Dawley (CD)"
	XXXXXX = XXXXXX, "Sprague Dawley (CD); Crl: CDBR VAF/Plus"
	XXXXXX = XXXXXX, "Sprague Dawley (SD)"
	XXXXXX = XXXXXX, "Sprague Dawley (SPF)"
	XXXXXX = XXXXXX, "Sprague Dawley (VAF CRL:CD BR)"
	XXXXXX = XXXXXX, "Sprague Dawley CD"
	XXXXXX = XXXXXX, "Sprague Dawley CD, SPF"
	XXXXXX = XXXXXX, "Sprague Dawley COBS (CD)"
	XXXXXX = XXXXXX, "Sprague Dawley Crl:CD BR VAF/Plus"
	XXXXXX = XXXXXX, "Sprague Dawley SD"
	XXXXXX = XXXXXX, "Sprague Dawley, Crl:CD BR VAF/Plus"
	XXXXXX = XXXXXX, "Sprague Dawley; CRL: COBS-CD-(SD)BR"
	XXXXXX = XXXXXX, "Sprague-Dawley"
	XXXXXX = XXXXXX, "Sprague-Dawley COBS CD (SD) BR"
	XXXXXX = XXXXXX, "Sprague-Dawley COBSÂ® CDÂ®"
	XXXXXX = XXXXXX, "Sprague-Dawley Crl:CD(SD)BR"
	XXXXXX = XXXXXX, "Sprague-Dawley derived, Tif: RAIF (SPF)"
	XXXXXX = XXXXXX, "Spraque-Dawley"
	XXXXXX = XXXXXX, "Swiss Albino"
	XXXXXX = XXXXXX, "Swiss Albino CD-1"
	XXXXXX = XXXXXX, "Swiss derived Alderley Park SPF"
	XXXXXX = XXXXXX, "Swiss -derived CD-1"
	XXXXXX = XXXXXX, "Swiss Webster"
	XXXXXX = XXXXXX, "Swiss-derived CD-1"
	XXXXXX = XXXXXX, "Syrian"
	XXXXXX = XXXXXX, "THOMAE RUSSIAN, Chbb:HM"
	XXXXXX = XXXXXX, "Tif: RAI f (SPF)"
	XXXXXX = XXXXXX, "Tif:RAIf"
	XXXXXX = XXXXXX, "VF/Plus"
	XXXXXX = XXXXXX, "WISKf (SPF71) Wistar"
	XXXXXX = XXXXXX, "Wistar"
	XXXXXX = XXXXXX, "Wistar (BR)"
	XXXXXX = XXXXXX, "Wistar (Chbb = THOM(SPF))"
	XXXXXX = XXXXXX, "Wistar (Chlb; THOM - SPF)"
	XXXXXX = XXXXXX, "Wistar (Std:Wistar-KY)"
	XXXXXX = XXXXXX, "Wistar [Chbb: THOM (SPF)]"
	XXXXXX = XXXXXX, "Wistar [Chbb:THOM (SPF)]"
	XXXXXX = XXXXXX, "Wistar, Hsd Cpb:WU"
	XXXXXX = XXXXXX, "Wistar, SPF"
	XXXXXX = XXXXXX, "Wistar/HAN"
	XXXXXX = XXXXXX, "Wistar/SLC"
	XXXXXX = XXXXXX, "Wistar-Imamichi"
	NA = NA, "Not Applicable"
	NS = NS, "Not Specified"
	OTHER = OTHER, "Other"
"""


class AnimalGroupSource(models.TextChoices):
    COM = "COM", "commercial supplier, specify"
    NON = "NON", "non-commercial supplier, specify"
    HOU = "HOU", "In-house developed, specify"
    OTH = "OTH", "other"


class AnimalGroupSex(models.TextChoices):
    M = "M", "Male"
    F = "F", "Female"
    MF = "MF", "Combined"
    NS = "NS", "not specified"


class HusbandryRandomization(models.TextChoices):
    YES = "YES", "yes, with remarks"
    NO = "NO", "no"
    OTH = "OTH", "other"
    UNK = "UNK", "unknown"


class HusbandryParameterType(models.TextChoices):
    NUMPER = "NUMPER", "Number per Cage"
    RANDOM = "RANDOM", "Randomization"
    MATCAG = "MATCAG", "Cage Material"
    MATBED = "MATBED", "Bedding Material"
    MATENR = "MATENR", "Enrichment Material"
    MATBOT = "MATBOT", "Water Bottle Material"
    IDENTI = "IDENTI", "Animal Identification"
    AMBTMP = (
        "AMBTMP",
        "Ambient Temperature (°C)",
    )
    HUMPER = "HUMPER", "Humidity Percentage"
    PHOTOP = "PHOTOP", "Photo Period"
    FEEDFR = "FEEDFR", "Feeding Frequency"
    DIET = "DIET", "Diet"
    WATER = "WATER", "Water"
    FWQUAL = "FWQUAL", "Food And Water Quality"


"""
class HusbandryMaterialTypePoc(models.TextChoices):
    CAG = "CAG", "cage"
    BED = "BED", "bedding"
    ENR = "ENR", "enrichment"
    BOT = "BOT", "water bottle"
    OTH = "OTH", "other"


class HusbandryMaterialCombinedPoc(models.TextChoices):
    GLA = "GLA", "glass"
    PCA = "PCA", "polycarbonate"
    PPR = "PPR", "polypropylene"
    PT = "PT", "Polyethylene terepthalate"
    SS = "SS", "stainless steel"
    ALU = "ALU", "aluminum"
    MSH = "MSH", "wire mesh"
    ACR = "ACR", "acrylic"

    WOO = "WOO", "wood shavings"
    PAP = "PAP", "paper"
    COB = "COB", "corn cob"
    HAY = "HAY", "hay or straw"
    COC = "COC", "coconut fibre (coir)"
    PEL = "PEL", "pelleted"
    FLC = "FLC", "fleece"

    SHE = "SHE", "structural (shelter/hiding place)"
    PLA = "PLA", "structural (platform or perch)"
    CLB = "CLB", "structural (branches or climbing structure)"
    TOY = "TOY", "manipulative (toys and objects)"
    FOR = "FOR", "manipulative (foraging devices)"
    CHW = "CHW", "manipulative (chewable items)"
    VIS = "VIS", "sensory (visual stimuli)"
    AUD = "AUD", "sensory (auditory stimuli)"
    OLF = "OLF", "sensory (olfactory stimuli)"
    ENV = "ENV", "environmental (natural materials)"
    PUZ = "PUZ", "cognitive (puzzle feeders)"
    TRA = "TRA", "cognitive (training and tasks)"

    OTH = "OTH", "other"
    NS = "NS", "not specified"
"""


class HusbandryCageMaterial(models.TextChoices):
    GLA = "GLA", "glass"
    PCA = "PCA", "polycarbonate"
    PPR = "PPR", "polypropylene"
    PT = "PT", "Polyethylene terepthalate"
    SS = "SS", "stainless steel"
    ALU = "ALU", "aluminum"
    MSH = "MSH", "wire mesh"
    ACR = "ACR", "acrylic"
    OTH = "OTH", "other"
    NS = "NS", "not specified"


class HusbandryBeddingMaterial(models.TextChoices):
    WOO = "WOO", "wood shavings"
    PAP = "PAP", "paper"
    COB = "COB", "corn cob"
    HAY = "HAY", "hay or straw"
    COC = "COC", "coconut fibre (coir)"
    PEL = "PEL", "pelleted"
    FLC = "FLC", "fleece"
    OTH = "OTH", "other"
    NS = "NS", "not specified"


class HusbandryEnrichmentMaterial(models.TextChoices):
    SHE = "SHE", "structural (shelter/hiding place)"
    PLA = "PLA", "structural (platform or perch)"
    CLB = "CLB", "structural (branches or climbing structure)"
    TOY = "TOY", "manipulative (toys and objects)"
    FOR = "FOR", "manipulative (foraging devices)"
    CHW = "CHW", "manipulative (chewable items)"
    VIS = "VIS", "sensory (visual stimuli)"
    AUD = "AUD", "sensory (auditory stimuli)"
    OLF = "OLF", "sensory (olfactory stimuli)"
    ENV = "ENV", "environmental (natural materials)"
    PUZ = "PUZ", "cognitive (puzzle feeders)"
    TRA = "TRA", "cognitive (training and tasks)"
    OTH = "OTH", "other"
    NS = "NS", "not specified"


class HusbandryWaterBottleMaterial(models.TextChoices):
    GLA = "GLA", "glass"
    PCA = "PCA", "polycarbonate"
    PPR = "PPR", "polypropylene"
    PT = "PT", "Polyethylene terepthalate"
    SS = "SS", "stainless steel"
    OTH = "OTH", "other"
    NS = "NS", "not specified"


class HusbandryIdentification(models.TextChoices):
    EAN = "EAN", "ear notch"
    EAT = "EAT", "ear tag"
    CHP = "CHP", "microchip"
    TAT = "TAT", "tattoo"
    TOE = "TOE", "toe clipping"
    FRC = "FRC", "fur clipping"
    FRD = "FRD", "fur dyeing"
    COL = "COL", "collar or band"
    PAI = "PAI", "paint or marker"
    NAT = "NAT", "natural markings"
    OTH = "OTH", "other"
    NS = "NS", "not specified"


class HusbandryFeedingFrequency(models.TextChoices):
    ADL = "ADL", "ad libitum"
    OTH = "OTH", "other, specify"
    NS = "NS", "not specified"


class HusbandryDiet(models.TextChoices):
    CON = "CON", "conventional"
    RES = "RES", "calorie restricted"
    FAS = "FAS", "fasted"
    NS = "NS", "not specified"


class HusbandryWater(models.TextChoices):
    TAP = "TAP", "tap water"
    FIL = "FIL", "filtered water"
    DEI = "DEI", "deionized water"
    DIS = "DIS", "distilled water"
    RVO = "RVO", "reverse osmosis water"
    STR = "STR", "sterile water"
    ACI = "ACI", "acidified water"
    SUP = "SUP", "supplemented water"
    OTH = "OTH", "other"
    NS = "NS", "not specified"


class TreatmentRouteOfExposure(models.TextChoices):
    ORA = "ORA", "oral"
    SCU = "SCU", "subcutaneous"
    DER = "DER", "dermal"
    INH = "INH", "inhalation"
    INJ = "INJ", "injection"
    OCU = "OCU", "ocular"
    OTH = "OTH", "other, specify"


class TreatmentExposureMethod(models.TextChoices):
    ORCAP = "ORCAP", "oral capsule"
    ORDIE = "ORDIE", "oral diet"
    ORGAV = "ORGAV", "oral gavage"
    ORWAT = "ORWAT", "oral drinking water"
    INGAS = "INGAS", "inhalation - gas"
    INPAR = "INPAR", "inhalation - particle"
    INVAP = "INVAP", "inhalation - vapor"
    DERM = "DERM", "dermal"
    IJSUB = "IJSUB", "subcutaneous injection"
    IJPER = "IJPER", "intraperitoneal injection"
    IJIV = "IJIV", "intravenous injection"
    INOVO = "INOVO", "in ovo"
    PAREN = "PAREN", "parental"
    BODY = "BODY", "whole body"
    MULTI = "MULTI", "multiple"
    UNKWN = "UNKWN", "unknown"
    OTHER = "OTHER", "other"


class TreatmentLifestage(models.TextChoices):
    EMB = "EMB", "embryonic"
    FET = "FET", "fetal"
    NEO = "NEO", "neonate"
    JUV = "JUV", "juvenile"
    ADO = "ADO", "adolescent"
    ADU = "ADU", "adult"
    SEN = "SEN", "senior"
    NA = "NA", "NA"


class TreatmentAgeUnit(models.TextChoices):
    D = "D", "Day"
    DPM = "DPM", "day (premating)"
    DGE = "DGE", "GD (gestational day)"
    DPN = "DPN", "PND (post-natal day)"
    W = "W", "week"
    WPM = "WPM", "week (premating)"
    MON = "MON", "month"
    YEA = "YEA", "year"
    GEN = "GEN", "generation"


class DoseGroupType(models.TextChoices):
    VEC = "VEC", "Vehicle Control"
    UNC = "UNC", "Untreated Control"
    PFC = "PFC", "Pair-fed Control"
    REF = "REF", "Reference / Comparator"
    TRT = "TRT", "Treatment"
    OTH = "OTH", "Other"


class DoseGroupUnit(models.TextChoices):
    PPM = "PPM", "ppm (in air, water, or food)"
    MGDAY = "MGDAY", "mg/kg-bw/day"
    MGKG = "MGKG", "mg/kg"
    MGM3 = "MGM3", "mg/m3"
    MGMLW = "MGMLW", "mg chemical/mL water"
    MGLAI = "MGLAI", "mg chemical/L air"
    MGEYE = "MGEYE", "mg/eye"
    OTHER = "OTHER", "other"
    NS = "NS", "not specified"


class DosePreparationVehicle(models.TextChoices):
    UNCHA = "UNCHA", "unchanged (no vehicle)"
    ACET = "ACET", "acetone"
    AROIL = "AROIL", "arachis oil"
    BEEWX = "BEEWX", "beeswax"
    CBOWX = "CBOWX", "carbowaxes"
    CAOIL = "CAOIL", "castor oil"
    CTSAL = "CTSAL", "cetosteryl alcohol"
    CETAL = "CETAL", "cetyl alcohol"
    CMC = "CMC", "CMC (carboxymethyl cellulose)"
    CCOIL = "CCOIL", "coconut oil"
    CROIL = "CROIL", "corn oil"
    CSOIL = "CSOIL", "cotton seed oil"
    DMSO = "DMSO", "DMSO"
    ETHAN = "ETHAN", "ethanol"
    GLYES = "GLYES", "glycerol ester"
    GLYCO = "GLYCO", "glycolester"
    HVOIL = "HVOIL", "hydrogenated vegetable oil"
    LECIT = "LECIT", "lecithin"
    MACES = "MACES", "macrogel ester"
    MZOIL = "MZOIL", "maize oil"
    MECEL = "MECEL", "methylcellulose"
    OLOIL = "OLOIL", "olive oil"
    PAOIL = "PAOIL", "paraffin oil"
    PEOIL = "PEOIL", "peanut oil"
    PETLA = "PETLA", "petrolatum"
    PHSAL = "PHSAL", "physiological saline"
    POLOX = "POLOX", "poloxamer"
    POGLY = "POGLY", "polyethylene glycol"
    PRGLY = "PRGLY", "propylene glycol"
    SIOIL = "SIOIL", "silicone oil"
    SRDER = "SRDER", "sorbitan derivative"
    SYOIL = "SYOIL", "soya oil"
    THOIL = "THOIL", "theobroma oil"
    VGOIL = "VGOIL", "vegetable oil"
    WATER = "WATER", "water"
    OTHER = "OTHER", "other"
    NS = "NS", "not specified"


class DosePreparationUnit(models.TextChoices):
    PPM = "PPM", "ppm (in air, water, or food)"
    MGDAY = "MGDAY", "mg/kg-bw/day"
    MGKG = "MGKG", "mg/kg"
    MGM3 = "MGM3", "mg/m3"
    MGMLW = "MGMLW", "mg chemical/mL water"
    MGLAI = "MGLAI", "mg chemical/L air"
    MGEYE = "MGEYE", "mg/eye"
    OTHER = "OTHER", "other"
    NS = "NS", "not specified"


class DosePreparationFormulation(models.TextChoices):
    SOL = "SOL", "solution"
    SUS = "SUS", "suspension"
    EMU = "EMU", "emulsion"
    DIS = "DIS", "dispersion"
    NEA = "NEA", "neat / undiluted"
    DIE = "DIE", "diet admixture"
    DWA = "DWA", "drinking water preparation"
    OTH = "OTH", "other"
    NS = "NS", "not specified"


class DosePreparationStability(models.TextChoices):
    STA = "STA", "The chemical is stable under storage and assay conditions, specify"
    UNK = "UNK", "Unknown"


class DosePreparationSolubility(models.TextChoices):
    SOL = "SOL", "The highest tested concentration was soluble"
    INS = "INS", "The highest tested concentration was insoluble, specify "
    UNK = "UNK", "Unknown"


class DosePreparationHomogeneity(models.TextChoices):
    DEM = "DEM", "Demonstrated"
    NDM = "NDM", "Not demonstrated"
    NEV = "NEV", "Not evaluated"
    NR = "NR", "Not Reported"


class DosePreparationAnalyticalVerification(models.TextChoices):
    VER = "VER", "Verified"
    NVR = "NVR", "Not Verified"
    NEV = "NEV", "Not evaluated"
    NR = "NR", "Not Reported"


class DosePreparationFrequency(models.TextChoices):
    DAY = "DAY", "Daily"
    EAC = "EAC", "Each Dosing"
    WKL = "WKL", "Weekly"
    PER = "PER", "Periodic"
    SIN = "SIN", "Single preparation"
    OTH = "OTH", "Other"
    NR = "NR", "Not Reported"


class DosePreparationMethod(models.TextChoices):
    DIS = "DIS", "Dissolved"
    SUS = "SUS", "Suspended"
    MIX = "MIX", "Mixed"
    DIL = "DIL", "Diluted"
    DIE = "DIE", "Incorporated Into Diet"
    DWA = "DWA", "Incorporated Into Drinking Water"
    NEA = "NEA", "Used Neat"
    OTH = "OTH", "Other"
    NR = "NR", "Not Reported"


class EndpointObservationTimeUnit(models.TextChoices):
    DAY = "DAY", "day(s)"
    WEK = "WEK", "week(s)"
    MON = "MON", "month(s)"
    GDY = "GDY", "gestation day(s)"


class EndpointBlinding(models.TextChoices):
    YES = "YES", "yes"
    NO = "NO", "no"
    NS = "NS", "not specified"
    INF = "INF", "inferred"


class EndpointDatasetType(models.TextChoices):
    CON = "CON", "continuous"
    DI = "DI", "dichotomous"
    PDF = "PDF", "percent difference"
    DCA = "DCA", "dichotomous cancer"
    NR = "NR", "not reported"


class EndpointVarianceType(models.TextChoices):
    SE = "SE", "standard error (SE)"
    SD = "SD", "standard deviation (SD)"
    NA = "NA", "not applicable (NA)"
    NR = "NR", "not reported (NR)"


class StatisticTrend(models.TextChoices):
    NR = "NR", "not reported"
    NS = "NS", "not significant"
    SI = "SI", "significant"
    NA = "NA", "not applicable"


class InterpretationInterpreter(models.TextChoices):
    SA = "SA", "Study Author"
    DE = "DE", "Data extractor"
    RV = "RV", "Reviewer"


class InterpretationNOEL(models.TextChoices):
    EQL = "EQL", "(EQUALS) any available dose "
    GTL = "GTL", "(GREATER THAN) lowest available dose "
    GTH = "GTH", "(GREATER THAN OR EQUAL) highest dose tested"


class InterpretationLOEL(models.TextChoices):
    EQL = "EQL", "(EQUALS) any available dose "
    GTH = "GTH", "(GREATER THAN OR EQUAL) highest dose tested"


"""
class InterpretationTreatmentRelated(models.TextChoices):
    IN = "IN", "increase from reference control"
    DE = "DE", "decrease from reference control"
    AN = "AN", "any change from reference control"
    UN = "UN", "unclear"
"""


class InterpretationMisc(models.TextChoices):
    YS = "YS", "yes"
    NO = "NO", "no"
    UN = "UN", "uncertain"
    NE = "NE", "not evaluated"
    OT = "OT", "other, specify"
