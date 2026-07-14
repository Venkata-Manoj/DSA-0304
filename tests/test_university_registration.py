"""Tests for university_registration.py — University Registration Validation."""

import pytest

from university_registration import (
    SAMPLE_REGISTRATIONS,
    StudentRegistration,
    UniversityRegistrationSystem,
    ValidationResult,
)


@pytest.fixture
def system():
    return UniversityRegistrationSystem()


class TestValidateRegisterNumber:
    """Register number validation."""

    def test_valid_reg_format(self, system):
        """Format: REG2024001."""
        result = system.validate_register_number("REG2024001")
        assert result.is_valid is True

    def test_valid_stu_format(self, system):
        """Format: STU2024-001."""
        result = system.validate_register_number("STU2024-001")
        assert result.is_valid is True

    def test_valid_year_code_format(self, system):
        """Format: 2024CS001."""
        result = system.validate_register_number("2024CS001")
        assert result.is_valid is True

    def test_invalid_format(self, system):
        """Format that doesn't match any pattern."""
        result = system.validate_register_number("INVALID123")
        assert result.is_valid is False

    def test_empty_string(self, system):
        """Empty string is not valid."""
        result = system.validate_register_number("")
        assert result.is_valid is False


class TestValidateEmail:
    """Institutional email validation."""

    def test_valid_edu(self, system):
        """Email ending with .edu."""
        result = system.validate_email("student@university.edu")
        assert result.is_valid is True

    def test_valid_ac_in(self, system):
        """Email ending with .ac.in."""
        result = system.validate_email("student@college.ac.in")
        assert result.is_valid is True

    def test_valid_edu_in(self, system):
        """Email ending with .edu.in."""
        result = system.validate_email("student@school.edu.in")
        assert result.is_valid is True

    def test_valid_ac_uk(self, system):
        """Email ending with .ac.uk."""
        result = system.validate_email("student@oxford.ac.uk")
        assert result.is_valid is True

    def test_valid_edu_au(self, system):
        """Email ending with .edu.au."""
        result = system.validate_email("student@sydney.edu.au")
        assert result.is_valid is True

    def test_invalid_gmail(self, system):
        """Gmail addresses should not be valid institutional emails."""
        result = system.validate_email("user@gmail.com")
        assert result.is_valid is False

    def test_invalid_no_domain(self, system):
        """Address without proper domain."""
        result = system.validate_email("user@localhost")
        assert result.is_valid is False


class TestValidateCourseCode:
    """Course code validation."""

    def test_valid_cs101(self, system):
        """CS101."""
        result = system.validate_course_code("CS101")
        assert result.is_valid is True

    def test_valid_math_dash(self, system):
        """MATH-201 with hyphen."""
        result = system.validate_course_code("MATH-201")
        assert result.is_valid is True

    def test_valid_phy_space(self, system):
        """PHY 301 with space."""
        result = system.validate_course_code("PHY 301")
        assert result.is_valid is True

    def test_invalid_too_short(self, system):
        """Too short without department prefix."""
        result = system.validate_course_code("101")
        assert result.is_valid is False

    def test_invalid_special_chars(self, system):
        """Course code with invalid characters."""
        result = system.validate_course_code("CS@101")
        assert result.is_valid is False


class TestValidateSemester:
    """Semester validation."""

    def test_valid_numeric_ordinal(self, system):
        """1st Semester format."""
        assert system.validate_semester("1st Semester").is_valid
        assert system.validate_semester("2nd Semester").is_valid
        assert system.validate_semester("3rd Semester").is_valid

    def test_valid_sem_abbreviation(self, system):
        """Sem 1 format."""
        assert system.validate_semester("Sem 1").is_valid
        assert system.validate_semester("Semester 4").is_valid

    def test_valid_season_year(self, system):
        """Fall/Spring/Summer/Winter + year."""
        assert system.validate_semester("Fall 2024").is_valid
        assert system.validate_semester("Spring 2024").is_valid

    def test_valid_roman_numeral(self, system):
        """Roman numeral semester (I, II, III, IV)."""
        assert system.validate_semester("I").is_valid
        assert system.validate_semester("IV").is_valid
        assert system.validate_semester("VIII").is_valid

    def test_invalid_semester(self, system):
        """Garbage string."""
        assert system.validate_semester("Invalid Semester").is_valid is False

    def test_invalid_number(self, system):
        """Semester 9 or higher is invalid (only 1-8 valid)."""
        assert system.validate_semester("Sem 9").is_valid is False


class TestValidateMobile:
    """Mobile number validation."""

    def test_valid_us_format(self, system):
        """US format: +1-555-123-4567."""
        assert system.validate_mobile_number("+1-555-123-4567").is_valid

    def test_valid_indian_format(self, system):
        """10-digit Indian number."""
        assert system.validate_mobile_number("9876543210").is_valid

    def test_valid_indian_with_country_code(self, system):
        """Indian number with country code: +91-98765-43210."""
        assert system.validate_mobile_number("+91-98765-43210").is_valid

    def test_invalid_too_short(self, system):
        """Too few digits."""
        assert system.validate_mobile_number("555-12").is_valid is False

    def test_invalid_empty(self, system):
        """Empty string."""
        assert system.validate_mobile_number("").is_valid is False


class TestValidateStudent:
    """End-to-end student registration validation."""

    def test_sample_1_valid(self, system):
        """First sample — all fields valid."""
        data = SAMPLE_REGISTRATIONS[0]
        reg = system.validate_student(**data)
        assert reg.is_registration_successful is True
        assert all(r.is_valid for r in reg.validation_results)

    def test_sample_2_valid_alt_format(self, system):
        """Second sample — alternative valid formats."""
        data = SAMPLE_REGISTRATIONS[1]
        reg = system.validate_student(**data)
        assert reg.is_registration_successful is True

    def test_sample_3_invalid_email(self, system):
        """Third sample — invalid email (gmail)."""
        data = SAMPLE_REGISTRATIONS[2]
        reg = system.validate_student(**data)
        assert reg.is_registration_successful is False
        email_result = reg.validation_results[1]  # email is index 1
        assert email_result.is_valid is False

    def test_sample_4_invalid_register_number(self, system):
        """Fourth sample — invalid register number."""
        data = SAMPLE_REGISTRATIONS[3]
        reg = system.validate_student(**data)
        assert reg.is_registration_successful is False
        reg_result = reg.validation_results[0]
        assert reg_result.is_valid is False

    def test_sample_5_multiple_failures(self, system):
        """Fifth sample — course code AND semester AND mobile failures."""
        data = SAMPLE_REGISTRATIONS[4]
        reg = system.validate_student(**data)
        assert reg.is_registration_successful is False
        failed = [r for r in reg.validation_results if not r.is_valid]
        assert len(failed) >= 2  # course code, semester, possibly mobile


class TestValidationResult:
    """ValidationResult data class."""

    def test_creation(self):
        """Create a ValidationResult."""
        r = ValidationResult(
            field_name="Test",
            value="val",
            is_valid=True,
            message="✓ Valid",
        )
        assert r.field_name == "Test"
        assert r.is_valid is True
        assert "✓" in r.message


class TestStudentRegistration:
    """StudentRegistration data class."""

    def test_defaults(self):
        """Default student registration has empty fields and unsuccessful status."""
        reg = StudentRegistration()
        assert reg.register_number == ""
        assert reg.is_registration_successful is False
        assert reg.validation_results == []


class TestDisplayAndReports:
    """Display methods formatting."""

    def test_display_validation_results(self, system):
        """Display validation results for a student."""
        reg = system.validate_student(**SAMPLE_REGISTRATIONS[0])
        output = system.display_validation_results(reg)
        assert "VALIDATION RESULTS" in output
        assert "Register Number" in output
        assert "✓" in output

    def test_registration_report_success(self, system):
        """Registration report for successful registration."""
        reg = system.validate_student(**SAMPLE_REGISTRATIONS[0])
        report = system.generate_registration_report(reg)
        assert "REGISTRATION SUCCESSFUL" in report
        assert "INFORMATION" in report

    def test_registration_report_failure(self, system):
        """Registration report for failed registration."""
        reg = system.validate_student(**SAMPLE_REGISTRATIONS[4])
        report = system.generate_registration_report(reg)
        assert "REGISTRATION FAILED" in report
        assert "FAILED VALIDATIONS" in report

    def test_batch_report(self, system):
        """Generate batch summary report for all sample registrations."""
        for data in SAMPLE_REGISTRATIONS:
            system.validate_student(**data)
        report = system.generate_all_students_report()
        assert "BATCH REGISTRATION SUMMARY" in report
        assert "Total Students Processed: 5" in report
        assert "Total Approved" in report
        assert "Total Rejected" in report

    def test_empty_batch_report(self, system):
        """Batch report when no students processed."""
        report = system.generate_all_students_report()
        assert "No students have been validated yet" in report

    def test_main_function_runs(self):
        """The main() demo function should run without error."""
        from university_registration import main

        result = main()
        assert len(result.validated_students) == 5
