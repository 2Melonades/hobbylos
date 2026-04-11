from enums.employment_type import EmploymentType
from enums.experience_level import ExperienceLevel
from enums.workplace_type import WorkplaceType
from category import Category
from salary import Salary
from company import Company
from location import Location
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
