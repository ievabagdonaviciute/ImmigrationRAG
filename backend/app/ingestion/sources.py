"""The curated list of documents ImmigrationRAG ingests.

Every entry here was checked by hand: the URL was verified to resolve
with a normal browser user agent, and its robots.txt was checked to
confirm crawling is permitted. Scope is deliberately narrow (F-1
student status, CPT, OPT, STEM OPT) rather than all of U.S.
immigration law, so the first corpus stays coherent and reviewable.

Adding a new document later means adding one entry here - nothing
else in the ingestion pipeline needs to change.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class DocumentSource:
    source_id: str
    title: str
    url: str
    source_name: str
    visa_category: str


SOURCES: list[DocumentSource] = [
    DocumentSource(
        source_id="uscis-opt-for-f1-students",
        title="Optional Practical Training (OPT) for F-1 Students",
        url="https://www.uscis.gov/working-in-the-united-states/students-and-exchange-visitors/optional-practical-training-opt-for-f-1-students",
        source_name="USCIS",
        visa_category="F-1",
    ),
    DocumentSource(
        source_id="uscis-stem-opt-extension",
        title="Optional Practical Training Extension for STEM Students (STEM OPT)",
        url="https://www.uscis.gov/working-in-the-united-states/students-and-exchange-visitors/optional-practical-training-extension-for-stem-students-stem-opt",
        source_name="USCIS",
        visa_category="F-1",
    ),
    DocumentSource(
        source_id="uscis-students-and-employment",
        title="Students and Employment",
        url="https://www.uscis.gov/working-in-the-united-states/students-and-exchange-visitors/students-and-employment",
        source_name="USCIS",
        visa_category="F-1",
    ),
    DocumentSource(
        source_id="sits-cpt",
        title="F-1 Curricular Practical Training (CPT)",
        url="https://studyinthestates.dhs.gov/sevis-help-hub/student-records/fm-student-employment/f-1-curricular-practical-training-cpt",
        source_name="Study in the States",
        visa_category="F-1",
    ),
    DocumentSource(
        source_id="sits-opt",
        title="F-1 Optional Practical Training (OPT)",
        url="https://studyinthestates.dhs.gov/sevis-help-hub/student-records/fm-student-employment/f-1-optional-practical-training-opt",
        source_name="Study in the States",
        visa_category="F-1",
    ),
    DocumentSource(
        source_id="sits-maintaining-status",
        title="Maintaining Status",
        url="https://studyinthestates.dhs.gov/students/maintaining-status",
        source_name="Study in the States",
        visa_category="F-1",
    ),
    DocumentSource(
        source_id="sits-student-employment-overview",
        title="Student Employment Overview",
        url="https://studyinthestates.dhs.gov/sevis-help-hub/student-records/fm-student-employment/student-employment-overview",
        source_name="Study in the States",
        visa_category="F-1",
    ),
    DocumentSource(
        source_id="dos-student-visa",
        title="Student Visa",
        url="https://travel.state.gov/content/travel/en/us-visas/study/student-visa.html",
        source_name="U.S. Department of State",
        visa_category="F-1",
    ),
]
