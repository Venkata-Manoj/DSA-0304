import pandas as pd
import streamlit as st

from CO1.product_search import SAMPLE_PRODUCTS, ProductSearchSystem
from CO1.resume_extractor import SAMPLE_RESUMES, ResumeExtractor
from CO1.university_registration import SAMPLE_REGISTRATIONS, UniversityRegistrationSystem

st.set_page_config(page_title="Regex Lab Experiments Dashboard", page_icon="🔍", layout="wide")

st.title("🔍 Regular Expressions – NLP Lab Experiments")
st.markdown("Interactive tool for testing regular expression patterns across three different application scenarios.")

tabs = st.tabs(
    [
        "Section 1: Resume Info Extraction",
        "Section 2: Product Search System",
        "Section 3: University Registration Validation",
    ]
)

# -------------------------------------------------------------
# Section 1: Resume Info Extraction
# -------------------------------------------------------------
with tabs[0]:
    st.header("Resume Information Extraction")
    st.markdown(
        "Extracts candidate name, email addresses, mobile numbers, technical skills, and years of experience using regular expressions."  # noqa: E501
    )

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Input Resume Text")
        use_sample = st.checkbox("Use a sample resume text", value=True)

        if use_sample:
            selected_sample_idx = st.selectbox(
                "Choose a sample resume:",
                range(len(SAMPLE_RESUMES)),
                format_func=lambda x: (
                    f"Sample Resume #{x + 1} ({SAMPLE_RESUMES[x].splitlines()[1].strip() if len(SAMPLE_RESUMES[x].splitlines()) > 1 else 'Resume'})"  # noqa: E501
                ),
            )
            resume_text = st.text_area("Resume Content", value=SAMPLE_RESUMES[selected_sample_idx], height=300)
        else:
            resume_text = st.text_area("Paste Resume Content here:", value="", height=300)

        extract_btn = st.button("Extract Profile Info", type="primary")

    with col2:
        st.subheader("Extracted Profile Details")
        if resume_text:
            extractor = ResumeExtractor()
            profile = extractor.extract_candidate_info(resume_text)

            # Display metrics
            m_col1, m_col2 = st.columns(2)
            with m_col1:
                st.metric(label="Candidate Name", value=profile.name)
            with m_col2:
                st.metric(
                    label="Years of Experience",
                    value=f"{profile.years_of_experience} yrs"
                    if profile.years_of_experience is not None
                    else "Not Specified",
                )

            # Eligibility alert
            if profile.is_eligible:
                st.success("✓ Candidate is ELIGIBLE (Min 2 years exp & Python skill present)")
            else:
                st.warning("✗ Candidate is NOT ELIGIBLE (Requires min 2 years exp & Python skill)")

            # Details lists
            st.markdown("**Email Addresses:**")
            if profile.emails:
                for email in profile.emails:
                    st.markdown(f"- `{email}`")
            else:
                st.info("No emails found.")

            st.markdown("**Mobile Numbers:**")
            if profile.mobile_numbers:
                for num in profile.mobile_numbers:
                    st.markdown(f"- `{num}`")
            else:
                st.info("No mobile numbers found.")

            st.markdown("**Technical Skills Detected:**")
            if profile.technical_skills:
                st.write(", ".join(profile.technical_skills))
            else:
                st.info("No technical skills detected.")

            with st.expander("Show Raw Structured Summary"):
                st.code(extractor.generate_summary(profile))

# -------------------------------------------------------------
# Section 2: Product Search System
# -------------------------------------------------------------
# We use st.session_state to persist the search system so that history works
if "search_system" not in st.session_state:
    st.session_state.search_system = ProductSearchSystem(SAMPLE_PRODUCTS)

with tabs[1]:
    st.header("Product Search System")
    st.markdown("Perform flexible keyword matching on the product catalog using Regular Expressions.")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Search Parameters")
        search_query = st.text_input("Enter search keyword:", value="Laptop")
        search_type = st.selectbox(
            "Select Search Type:",
            [
                "Exact Match",
                "Prefix-based",
                "Suffix-based",
                "Partial Match",
                "Case-Insensitive Match",
            ],
        )

        # Display Catalog
        st.subheader("📋 Product Catalog")
        df_catalog = pd.DataFrame(
            [
                {"ID": p.id, "Product Name": p.name, "Category": p.category, "Price ($)": p.price}
                for p in st.session_state.search_system.products
            ]
        )
        st.dataframe(df_catalog, use_container_width=True, hide_index=True)

    with col2:
        st.subheader("Search Results")

        if search_query:
            system = st.session_state.search_system
            if search_type == "Exact Match":
                result = system.search_exact(search_query)
            elif search_type == "Prefix-based":
                result = system.search_prefix(search_query)
            elif search_type == "Suffix-based":
                result = system.search_suffix(search_query)
            elif search_type == "Partial Match":
                result = system.search_partial(search_query)
            else:
                result = system.search_case_insensitive(search_query)

            st.success(f"Matches Found: {result.match_count}")

            if result.matched_products:
                df_results = pd.DataFrame(
                    [
                        {
                            "ID": p.id,
                            "Product Name": p.name,
                            "Category": p.category,
                            "Price ($)": p.price,
                        }
                        for p in result.matched_products
                    ]
                )
                st.dataframe(df_results, use_container_width=True, hide_index=True)
            else:
                st.info("No matching products found.")

            st.markdown("---")
            st.subheader("📊 Search History Report")
            with st.expander("Show History Details", expanded=True):
                st.code(system.generate_report())

# -------------------------------------------------------------
# Section 3: University Registration Validation
# -------------------------------------------------------------
with tabs[2]:
    st.header("University Registration System")
    st.markdown("Validate student details before course registration using Regular Expressions.")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Student Validation Form")

        use_sample_reg = st.checkbox("Pre-fill with sample student data", value=True)

        if use_sample_reg:
            selected_reg_idx = st.selectbox(
                "Choose a sample student:",
                range(len(SAMPLE_REGISTRATIONS)),
                format_func=lambda x: (
                    f"Student #{x + 1} - {SAMPLE_REGISTRATIONS[x]['register_number']} ({'Valid' if x < 2 else 'Invalid'})"  # noqa: E501
                ),
            )
            reg_data = SAMPLE_REGISTRATIONS[selected_reg_idx]
            reg_num = st.text_input("Register Number:", value=reg_data["register_number"])
            reg_email = st.text_input("Institutional Email Address:", value=reg_data["email"])
            reg_course = st.text_input("Course Code:", value=reg_data["course_code"])
            reg_sem = st.text_input("Semester:", value=reg_data["semester"])
            reg_mobile = st.text_input("Mobile Number:", value=reg_data["mobile_number"])
        else:
            reg_num = st.text_input("Register Number:", value="REG2024101")
            reg_email = st.text_input("Institutional Email Address:", value="student@university.edu")
            reg_course = st.text_input("Course Code:", value="CS101")
            reg_sem = st.text_input("Semester:", value="1st Semester")
            reg_mobile = st.text_input("Mobile Number:", value="+1-555-123-4567")

    with col2:
        st.subheader("Validation Report")

        reg_system = UniversityRegistrationSystem()
        registration = reg_system.validate_student(
            register_number=reg_num,
            email=reg_email,
            course_code=reg_course,
            semester=reg_sem,
            mobile_number=reg_mobile,
        )

        # Display validation result status
        if registration.is_registration_successful:
            st.success("✓ REGISTRATION SUCCESSFUL - All fields validated successfully!")
        else:
            st.error("✗ REGISTRATION FAILED - One or more fields failed validation.")

        # Display individual field status
        for res in registration.validation_results:
            if res.is_valid:
                st.markdown(f"✅ **{res.field_name}**: `{res.value}`")
            else:
                st.markdown(f"❌ **{res.field_name}**: `{res.value}`")
                st.caption(f"_{res.message}_")

        with st.expander("Show Raw Registration Report"):
            st.code(reg_system.generate_registration_report(registration))
