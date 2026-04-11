from hobbyist.models.enums.salary_type_model import SalaryType


class Salary:
    id: str
    amount: int
    type: SalaryType
