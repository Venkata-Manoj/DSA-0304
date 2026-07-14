"""Tests for resume_extractor.py — Resume Information Extraction."""

import pytest

from resume_extractor import SAMPLE_RESUMES, CandidateProfile, ResumeExtractor


@pytest.fixture
def extractor():
    return ResumeExtractor()


class TestExtractName:
    """Name extraction from resume text."""

    def test_extract_from_standard_resume(self, extractor):
        """Standard name at the top of resume."""
        name = extractor.extract_name("John Smith\nEmail: john@email.com")
        assert name == "John Smith"

    def test_extract_with_label(self, extractor):
        """Name preceded by 'Name:' label."""
        name = extractor.extract_name("Name: Jane Doe\nContact: ...")
        assert name == "Jane Doe"

    def test_extract_with_title(self, extractor):
        """Name preceded by Dr./Mr./Ms. prefix."""
        text = "Dr. Emily Chen\nContact: emily@university.edu"
        name = extractor.extract_name(text)
        assert name == "Emily Chen"

    def test_empty_text_returns_not_found(self, extractor):
        """Empty text should return 'Not Found'."""
        assert extractor.extract_name("") == "Not Found"

    def test_single_word_not_valid_name(self, extractor):
        """Single word should not be considered a full name."""
        assert extractor.extract_name("Untitled") == "Not Found"

    def test_multi_line_name(self, extractor):
        """Name with more than 2 parts."""
        name = extractor.extract_name("John Michael Smith\nEmail: jm@email.com")
        assert name == "John Michael Smith"

    def test_no_identifiable_name(self, extractor):
        """Text with no recognizable name pattern."""
        text = "This is just some random text without any name pattern."
        assert extractor.extract_name(text) == "Not Found"


class TestExtractEmails:
    """Email extraction from resume text."""

    def test_single_email(self, extractor):
        """Extract a single email address."""
        emails = extractor.extract_emails("Email: test@example.com")
        assert emails == ["test@example.com"]

    def test_multiple_emails(self, extractor):
        """Extract multiple distinct email addresses."""
        text = "Email: a@b.com, also cc@d.com"
        emails = extractor.extract_emails(text)
        assert len(emails) == 2
        assert "a@b.com" in emails
        assert "cc@d.com" in emails

    def test_no_email_returns_empty(self, extractor):
        """Text with no email addresses returns empty list."""
        assert extractor.extract_emails("No email here") == []

    def test_complex_email_formats(self, extractor):
        """Handle emails with dots, plus signs, and hyphens."""
        text = "Contact: first.last+tag@company.co.uk"
        emails = extractor.extract_emails(text)
        assert "first.last+tag@company.co.uk" in emails


class TestExtractMobileNumbers:
    """Mobile number extraction."""

    def test_us_number(self, extractor):
        """US format: +1-555-123-4567."""
        numbers = extractor.extract_mobile_numbers("Phone: +1-555-123-4567")
        assert any("+1-555-123-4567" in n for n in numbers)

    def test_indian_number(self, extractor):
        """Indian format: 9876543210 (10 digits)."""
        numbers = extractor.extract_mobile_numbers("Mobile: 9876543210")
        assert any("9876543210" in n for n in numbers)

    def test_no_number_returns_empty(self, extractor):
        """Text with no mobile numbers."""
        assert extractor.extract_mobile_numbers("No phone here") == []

    def test_uk_number(self, extractor):
        """UK format: 44-20-1234-5678."""
        numbers = extractor.extract_mobile_numbers("Phone: 44-20-1234-5678")
        # Should capture a valid number
        assert len(numbers) >= 1


class TestExtractSkills:
    """Technical skills extraction."""

    def test_python_detected(self, extractor):
        """Python should be detected."""
        skills = extractor.extract_skills("I know Python.")
        assert "Python" in skills

    def test_java_detected(self, extractor):
        """Java should be detected."""
        skills = extractor.extract_skills("I know Java.")
        assert "Java" in skills

    def test_multiple_skills(self, extractor):
        """Multiple skills detected."""
        skills = extractor.extract_skills("Skills: Python, Java, SQL, Machine Learning")
        assert "Python" in skills
        assert "Java" in skills
        assert "SQL" in skills
        assert "Machine Learning" in skills

    def test_nlp_detected(self, extractor):
        """NLP keyword (uppercase) detected."""
        skills = extractor.extract_skills("Expertise in NLP")
        assert "NLP" in skills

    def test_no_skills_returns_empty(self, extractor):
        """No recognized skills returns empty list."""
        assert extractor.extract_skills("I cook and bake.") == []

    def test_case_insensitive_skill_detection(self, extractor):
        """Skills should be detected case-insensitively."""
        skills = extractor.extract_skills("I use python and JAVA.")
        assert "Python" in skills
        assert "Java" in skills

    def test_no_duplicates(self, extractor):
        """Same skill mentioned twice should only appear once."""
        skills = extractor.extract_skills("I use Python. I love Python.")
        assert skills.count("Python") == 1


class TestExtractExperience:
    """Years of experience extraction."""

    def test_years_explicit(self, extractor):
        """'5 years of experience' pattern."""
        yrs = extractor.extract_experience("5 years of experience")
        assert yrs == 5

    def test_years_abbreviated(self, extractor):
        """'3 yrs exp' pattern."""
        yrs = extractor.extract_experience("3 yrs exp")
        assert yrs == 3

    def test_no_experience_returns_none(self, extractor):
        """No experience mentioned returns None."""
        assert extractor.extract_experience("No info") is None

    def test_experience_colon(self, extractor):
        """'Experience: 7 years' pattern."""
        yrs = extractor.extract_experience("Experience: 7 years")
        assert yrs == 7


class TestCheckEligibility:
    """Eligibility checking logic."""

    def test_eligible_candidate(self):
        """Candidate with 2+ years and Python."""
        profile = CandidateProfile(
            name="Test User",
            technical_skills=["Python", "Java"],
            years_of_experience=5,
        )
        extractor = ResumeExtractor()
        assert extractor.check_eligibility(profile)

    def test_not_eligible_low_experience(self):
        """Candidate with <2 years."""
        profile = CandidateProfile(
            name="Junior Dev",
            technical_skills=["Python"],
            years_of_experience=1,
        )
        extractor = ResumeExtractor()
        assert not extractor.check_eligibility(profile)

    def test_not_eligible_missing_skill(self):
        """Candidate lacking Python."""
        profile = CandidateProfile(
            name="Java Dev",
            technical_skills=["Java", "SQL"],
            years_of_experience=5,
        )
        extractor = ResumeExtractor()
        assert not extractor.check_eligibility(profile)

    def test_eligible_custom_threshold(self):
        """Custom minimum experience threshold."""
        profile = CandidateProfile(
            name="Senior Dev",
            technical_skills=["Python"],
            years_of_experience=7,
        )
        extractor = ResumeExtractor()
        assert extractor.check_eligibility(profile, min_experience=5, required_skill="Python")
        assert not extractor.check_eligibility(profile, min_experience=10, required_skill="Python")


class TestExtractCandidateInfo:
    """End-to-end candidate info extraction from raw text."""

    def test_sample_1_john_smith(self, extractor):
        """Process the first sample resume (John Smith)."""
        profile = extractor.extract_candidate_info(SAMPLE_RESUMES[0])
        assert profile.name == "John Smith"
        assert "john.smith@email.com" in profile.emails
        assert "Python" in profile.technical_skills
        assert "Java" in profile.technical_skills
        assert profile.years_of_experience == 5
        assert profile.is_eligible is True

    def test_sample_2_jane_doe(self, extractor):
        """Process the second sample resume (Jane Doe)."""
        profile = extractor.extract_candidate_info(SAMPLE_RESUMES[1])
        assert profile.name == "Jane Doe"
        assert "jane.doe@company.org" in profile.emails
        assert "Python" in profile.technical_skills
        assert profile.years_of_experience == 3
        assert profile.is_eligible is True

    def test_sample_3_robert_johnson(self, extractor):
        """Process the third sample resume (Robert Johnson — junior)."""
        profile = extractor.extract_candidate_info(SAMPLE_RESUMES[2])
        assert profile.name == "Robert Johnson"
        assert profile.years_of_experience == 1
        assert "Python" not in profile.technical_skills
        assert profile.is_eligible is False

    def test_sample_4_emily_chen(self, extractor):
        """Process the fourth sample resume (Dr. Emily Chen)."""
        profile = extractor.extract_candidate_info(SAMPLE_RESUMES[3])
        assert profile.name == "Emily Chen"
        assert profile.years_of_experience == 7
        assert "Machine Learning" in profile.technical_skills
        assert profile.is_eligible is True


class TestGenerateSummary:
    """Summary generation for candidate profiles."""

    def test_summary_contains_expected_fields(self, extractor):
        """Generated summary should contain key profile info."""
        profile = extractor.extract_candidate_info(SAMPLE_RESUMES[0])
        summary = extractor.generate_summary(profile)
        assert profile.name in summary
        assert "john.smith@email.com" in summary
        assert "5 years" in summary
        assert "ELIGIBLE" in summary

    def test_empty_profile_summary(self, extractor):
        """Empty profile should still generate a valid summary."""
        profile = CandidateProfile()
        summary = extractor.generate_summary(profile)
        assert "Not Found" in summary or "Not" in summary


class TestDisplayEligible:
    """Eligibility filtering display."""

    def test_multiple_candidates_filtering(self, extractor):
        """Filter and display eligible candidates from multiple."""
        candidates = [extractor.extract_candidate_info(r) for r in SAMPLE_RESUMES]
        output = extractor.display_eligible_candidates(candidates)
        assert "Eligible Candidates:" in output or "✓" in output
        assert any("John Smith" in output for c in candidates if c.is_eligible)
