import re


RISK_RULES = [

    {
        "name": "Upfront Payment Request",
        "pattern": (
            r"registration.{0,100}(fee|deposit|charge|payment)|"
            r"application.{0,100}(fee|deposit|charge|payment)|"
            r"portal.{0,50}(activation|registration).{0,50}(fee|deposit|charge)|"
            r"refundable.{0,100}(fee|deposit|payment)|"
            r"security deposit|processing fee|"
            r"pay to apply|training fee|"
            r"software licensing fee|"
            r"advance payment"
        ),
        "description": (
            "The advertisement requests an upfront payment, "
            "registration fee or deposit before employment."
        ),
        "severity": "High"
    },

    {
        "name": "Unrealistic Salary Promise",
        "pattern": (
            r"guaranteed.{0,80}(salary|income|earnings|pay)|"
            r"(salary|income|earnings|pay).{0,80}guaranteed|"
            r"earn.{0,100}(per week|weekly).{0,50}guaranteed"
        ),
        "description": (
            "The advertisement promises guaranteed earnings "
            "without enough information to verify the claim."
        ),
        "severity": "High"
    },

    {
        "name": "Unusually High Earnings",
        "pattern": (
            r"₹\s?\d[\d,]*(?:\s*[-–to]+\s*₹?\s?\d[\d,]*)?"
            r"\s*(?:per week|weekly)"
        ),
        "description": (
            "The advertisement claims high weekly earnings. "
            "The salary should be independently verified."
        ),
        "severity": "Medium"
    },

    {
        "name": "Guaranteed Employment",
        "pattern": (
            r"guaranteed job|100%\s*job guarantee|"
            r"assured placement|guaranteed employment"
        ),
        "description": (
            "The advertisement makes a guaranteed employment "
            "or placement claim."
        ),
        "severity": "Medium"
    },

    {
        "name": "Unusually Easy Hiring",
        "pattern": (
            r"no interview required|"
            r"direct joining without interview|"
            r"job without interview|"
            r"no experience required.{0,100}immediate"
        ),
        "description": (
            "The advertisement suggests an unusually easy "
            "or immediate hiring process."
        ),
        "severity": "Medium"
    },

    {
        "name": "Urgent Hiring Pressure",
        "pattern": (
            r"apply immediately|limited vacancies|"
            r"urgent payment|limited time offer|"
            r"join immediately"
        ),
        "description": (
            "The advertisement uses urgency or pressure-based language."
        ),
        "severity": "Low"
    },

    {
        "name": "Unverifiable Company Information",
        "pattern": (
            r"no verifiable physical address|"
            r"no official web domain|"
            r"unverified company address|"
            r"no verifiable company information"
        ),
        "description": (
            "The advertisement indicates that company identity "
            "or contact information cannot be verified."
        ),
        "severity": "High"
    }

]


def analyze_risk_indicators(text):

    text = str(text).lower()

    detected_indicators = []

    for rule in RISK_RULES:

        if re.search(
            rule["pattern"],
            text,
            re.IGNORECASE
        ):

            detected_indicators.append({

                "name": rule["name"],

                "description": rule["description"],

                "severity": rule["severity"]

            })

    return detected_indicators