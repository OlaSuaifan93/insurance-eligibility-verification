
import requests
import streamlit as st


API_URL = "http://127.0.0.1:8000/verify"

st.set_page_config(
    page_title="Insurance Verification",
    page_icon="🏥",
    layout="wide",
)

st.title("Insurance Eligibility Verification")
st.caption("Upload an insurance card to extract information and check simulated eligibility.")

st.info(
    "Development prototype: eligibility results are simulated "
    "and are not verified with an actual insurance payer."
)

uploaded_file = st.file_uploader(
    "Upload Insurance Card",
    type=["png", "jpg", "jpeg"],
)

if uploaded_file is not None:
    st.image(
        uploaded_file,
        caption="Uploaded insurance card",
        width=450,
    )

    if st.button("Verify Insurance", type="primary"):
        with st.spinner("Processing insurance card..."):
            try:
                response = requests.post(
                    API_URL,
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type,
                        )
                    },
                    timeout=60,
                )

                response.raise_for_status()
                result = response.json()

                insurance = result["insurance_information"]
                eligibility = result["eligibility"]

                st.success("Insurance card processed successfully!")

                st.header("Extracted Insurance Information")

                col1, col2 = st.columns(2)

                with col1:
                    st.write("**Subscriber Name**")
                    st.write(insurance["subscriber_name"])

                    st.write("**Member ID**")
                    st.write(insurance["member_id"])

                    st.write("**Group Number**")
                    st.write(insurance["group_number"])

                with col2:
                    st.write("**Payer**")
                    st.write(insurance["payer"])

                    st.write("**Plan**")
                    st.write(insurance["plan"])

                    st.write("**Effective Date**")
                    st.write(insurance["effective_date"])

                st.divider()

                st.header("Eligibility Results")

                st.metric(
                    "Simulated Eligibility Status",
                    eligibility["status"].upper(),
                )

                st.subheader("Coverage")

                coverage = eligibility["coverage"]

                coverage_columns = st.columns(len(coverage))

                for column, (name, covered) in zip(
                    coverage_columns, coverage.items()
                ):
                    with column:
                        st.metric(
                            name.replace("_", " ").title(),
                            "Covered" if covered else "Not Covered",
                        )

                st.subheader("Copay Information")

                copays = eligibility["copay"]

                for service, amount in copays.items():
                    st.write(
                        f"**{service.replace('_', ' ').title()}:** "
                        f"${amount:.2f}"
                    )

                st.subheader("Deductible")

                deductible = eligibility["deductible"]

                col1, col2 = st.columns(2)

                col1.metric(
                    "Individual Deductible",
                    f"${deductible['individual']:,.2f}",
                )

                col2.metric(
                    "Remaining Deductible",
                    f"${deductible['remaining']:,.2f}",
                )

                st.divider()

                st.header("Coverage Summary")

                st.info(result["coverage_summary"])

                st.caption(eligibility["message"])

            except requests.exceptions.ConnectionError:
                st.error(
                    "Cannot connect to the API. "
                    "Make sure FastAPI is running on port 8000."
                )

            except requests.exceptions.RequestException as exc:
                st.error(f"API request failed: {exc}")

            except (KeyError, ValueError) as exc:
                st.error(f"Unexpected API response: {exc}")
