from hobbyist.models.enums.employment_type_model import EmploymentType
from hobbyist.models.enums.experience_level_model import ExperienceLevel
from hobbyist.models.enums.workplace_type_model import WorkplaceType
from hobbyist.models.job.category_model import Category
from hobbyist.models.job.salary_model import Salary
from hobbyist.models.job.company_model import Company
from hobbyist.models.job.location_model import Location
from datetime import datetime


class Job:
    id: str
    title: str
    description: str
    category: Category
    salary: Salary
    company: Company
    location: Location
    experience_level: ExperienceLevel
    workplace_type: WorkplaceType
    employment_type: EmploymentType
    date_posted: datetime
    date_taken_down: datetime
