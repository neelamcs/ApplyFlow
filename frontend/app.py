import streamlit as st
import pandas as pd

from html import escape
from datetime import datetime

from api import (
    get_applications,
    create_application,
    update_application,
    delete_application
)

st.set_page_config(
    page_title="ApplyFlow",
    page_icon="📂",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- THEME --------------------

st.markdown("""
<style>

:root {
    --green: #183D32;
    --green-dark: #102B23;
    --ivory: #F8F8F3;
    --white: #FFFFFF;
    --text: #252923;
    --muted: #777C72;
    --border: #E8E7DF;
    --rose: #9B7377;
}

.stApp {
    background: var(--ivory);
    color: var(--text);
    font-family: 'Helvetica Neue', Arial, sans-serif;
}

.block-container {
    max-width: 1250px;
    padding: 2.5rem 3rem 4rem;
}

[data-testid="stSidebar"] {
    background: var(--green);
}

[data-testid="stSidebar"] * {
    color: #F8F8F3;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 9px 12px;
    border-radius: 8px;
}

h1, h2, h3 {
    color: var(--green);
    font-family: Georgia, serif;
}

h1 {
    font-size: 2.5rem;
    letter-spacing: -1px;
}

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background: white;
    border-radius: 9px;
    border-color: var(--border);
}

.stButton button,
.stFormSubmitButton button {
    background: var(--green);
    color: white;
    border: 1px solid var(--green);
    border-radius: 9px;
    font-weight: 600;
    padding: 8px 18px;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: var(--green-dark);
    color: white;
    border-color: var(--green-dark);
}

.stButton button[kind="secondary"] {
    background: #F0E1E2;
    color: #895B60;
    border-color: #E8D4D6;
}

[data-testid="stForm"] {
    background: white;
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 24px;
}

[data-testid="stAlert"] {
    border-radius: 10px;
}

hr {
    border-color: var(--border);
}

.metric-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 22px;
    min-height: 125px;
    box-shadow: 0 4px 15px rgba(24, 61, 50, 0.04);
}

.metric-label {
    color: #777C72;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 12px;
}

.metric-value {
    color: #183D32;
    font-family: Georgia, serif;
    font-size: 34px;
    font-weight: 600;
}

.metric-note {
    color: #92968C;
    font-size: 12px;
    margin-top: 5px;
}

.application-card {
    background: white;
    border: 1px solid #E8E7DF;
    border-radius: 15px;
    padding: 22px;
    margin-bottom: 8px;
}

.eyebrow {
    color: #9B7377;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 15px;
    border-color: #E8E7DF;
    background: #FFFFFF;
}

</style>
""", unsafe_allow_html=True)


# -------------------- HELPERS --------------------

STATUS_COLORS = {
    "Applied": ("#DCE8F2", "#385B78"),
    "Interview": ("#E3EBDD", "#466344"),
    "Offer": ("#183D32", "#FFFFFF"),
    "Rejected": ("#F0E1E2", "#895B60")
}


def safe(value):
    return escape(str(value or ""))


def status_badge(status):
    background, foreground = STATUS_COLORS.get(
        status, ("#EEEEEE", "#333333")
    )

    return f"""
    <span style="
        display:inline-block;
        background:{background};
        color:{foreground};
        padding:7px 14px;
        border-radius:30px;
        font-size:12px;
        font-weight:700;">
        {safe(status)}
    </span>
    """


def metric_card(label, value, note):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{safe(label)}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{safe(note)}</div>
    </div>
    """, unsafe_allow_html=True)


def page_heading(eyebrow, title, subtitle):
    st.markdown(f"""
    <div style="margin-bottom:30px;">
        <div class="eyebrow">{safe(eyebrow)}</div>
        <h1 style="margin:8px 0;">{safe(title)}</h1>
        <p style="color:#777C72; font-size:15px; margin-top:0;">
            {safe(subtitle)}
        </p>
    </div>
    """, unsafe_allow_html=True)


# -------------------- DATA --------------------

applications = get_applications() or []

total = len(applications)

applied = sum(a.get("status") == "Applied" for a in applications)
interviews = sum(a.get("status") == "Interview" for a in applications)
offers = sum(a.get("status") == "Offer" for a in applications)
rejected = sum(a.get("status") == "Rejected" for a in applications)


# -------------------- ANALYTICS DATA --------------------

status_data = pd.DataFrame({
    "Applications": [
        applied,
        interviews,
        offers,
        rejected
    ]
}, index=["Applied", "Interview", "Offer", "Rejected"])


monthly_activity = {}

for app in applications:
    applied_date = app.get("applied_date")

    if applied_date:
        try:
            date = datetime.strptime(
                str(applied_date)[:10],
                "%Y-%m-%d"
            )

            month = date.strftime("%b %Y")

            monthly_activity[month] = (
                monthly_activity.get(month, 0) + 1
            )

        except (ValueError, TypeError):
            continue


activity_data = pd.DataFrame(
    {
        "Applications": list(monthly_activity.values())
    },
    index=list(monthly_activity.keys())
)

if not activity_data.empty:
    activity_data.index = pd.to_datetime(
        activity_data.index,
        format="%b %Y"
    )

    activity_data = activity_data.sort_index()


interview_rate = round((interviews / total) * 100) if total else 0
offer_rate = round((offers / total) * 100) if total else 0
rejection_rate = round((rejected / total) * 100) if total else 0


# -------------------- SIDEBAR --------------------

with st.sidebar:

    st.markdown("""
    <div style="padding:12px 0 30px;">
        <div style="
            font-family:Georgia,serif;
            font-size:30px;
            font-weight:700;
            color:#F8F8F3;">
            ApplyFlow<span style="color:#C5A0A2;">.</span>
        </div>
        <div style="
            color:#C6D2C8;
            font-size:11px;
            letter-spacing:2px;
            margin-top:5px;">
            CAREER MANAGEMENT
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        "<p style='color:#AFC0B5;font-size:11px;"
        "letter-spacing:1.5px;'>WORKSPACE</p>",
        unsafe_allow_html=True
    )

    page = st.radio(
        "Navigation",
        ["Dashboard", "Applications", "Add Application"],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("""
    <div style="
        color:#C6D2C8;
        font-size:12px;
        line-height:1.8;
        padding-top:12px;">
        Keep showing up.<br>
        Your next opportunity is out there.
    </div>
    """, unsafe_allow_html=True)


# ====================================================
# DASHBOARD
# ====================================================

if page == "Dashboard":

    page_heading(
        "YOUR CAREER DASHBOARD",
        "Your next opportunity starts here.",
        "One place to organise applications, follow progress and stay on track."
    )

    # OVERVIEW

    st.markdown("### Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("TOTAL APPLICATIONS", total, "All tracked opportunities")

    with c2:
        metric_card("APPLIED", applied, "Waiting for a response")

    with c3:
        metric_card("INTERVIEWS", interviews, "Opportunities in progress")

    with c4:
        metric_card("OFFERS", offers, "Offers received")


    # RECENT APPLICATIONS

    st.markdown("")
    st.markdown("### Recent applications")

    if applications:

        for app in applications[:5]:

            company = safe(app.get("company"))
            role = safe(app.get("role"))
            location = safe(
                app.get("location") or "Location not provided"
            )
            status = app.get("status", "Applied")

            st.markdown(f"""
            <div class="application-card">
                <div style="
                    display:flex;
                    justify-content:space-between;
                    align-items:center;
                    gap:15px;
                    flex-wrap:wrap;">
                    <div>
                        <div style="
                            font-family:Georgia,serif;
                            font-size:19px;
                            font-weight:600;
                            color:#183D32;">
                            {company}
                        </div>
                        <div style="
                            color:#777C72;
                            font-size:14px;
                            margin-top:5px;">
                            {role} · {location}
                        </div>
                    </div>
                    <div>{status_badge(status)}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        if total > 5:
            st.caption(
                f"Showing 5 of {total} applications. Open Applications to see all."
            )

    else:
        st.info("No applications yet. Add your first opportunity to get started.")


    # APPLICATION INSIGHTS

    st.markdown("")
    st.markdown("### Application insights")

    chart1, chart2 = st.columns(2, gap="large")

    with chart1:
        with st.container(border=True):

            st.markdown("#### Status distribution")
            st.caption("A breakdown of your current application pipeline.")

            if total > 0:
                st.bar_chart(
                    status_data,
                    horizontal=True,
                    color="#183D32"
                )
            else:
                st.info("Add applications to see your status distribution.")

    with chart2:
        with st.container(border=True):

            st.markdown("#### Application activity")
            st.caption("Applications submitted each month.")

            if not activity_data.empty:
                st.line_chart(
                    activity_data,
                    color="#9B7377"
                )
            else:
                st.info(
                    "Your application activity will appear here "
                    "once application dates are available."
                )


    # PERFORMANCE OVERVIEW

    st.markdown("")
    st.markdown("### Performance overview")

    r1, r2, r3 = st.columns(3)

    with r1:
        metric_card(
            "INTERVIEW RATE",
            f"{interview_rate}%",
            f"{interviews} applications in interview"
        )

    with r2:
        metric_card(
            "OFFER RATE",
            f"{offer_rate}%",
            f"{offers} offers received"
        )

    with r3:
        metric_card(
            "REJECTION RATE",
            f"{rejection_rate}%",
            f"{rejected} applications rejected"
        )

    st.caption(
        "Rates represent the percentage of all tracked applications "
        "currently in each status."
    )


# ====================================================
# APPLICATIONS
# ====================================================

elif page == "Applications":

    page_heading(
        "YOUR WORKSPACE",
        "Your applications",
        "Keep every opportunity organised and stay on top of your progress."
    )

    st.markdown(f"**{total} applications tracked**")

    search_col, filter_col = st.columns([2, 1])

    with search_col:
        search = st.text_input(
            "Search",
            placeholder="Search company or job role..."
        )

    with filter_col:
        selected_status = st.selectbox(
            "Filter by status",
            ["All", "Applied", "Interview", "Offer", "Rejected"]
        )

    sort_order = st.selectbox(
        "Sort applications",
        [
            "Newest first",
            "Oldest first",
            "Company (A–Z)",
            "Company (Z–A)"
        ]
    )

    filtered = applications.copy()

    if search.strip():

        query = search.strip().lower()

        filtered = [
            a for a in filtered
            if query in str(a.get("company") or "").lower()
            or query in str(a.get("role") or "").lower()
            or query in str(a.get("location") or "").lower()
        ]

    if selected_status != "All":

        filtered = [
            a for a in filtered
            if a.get("status") == selected_status
        ]

    if sort_order == "Company (A–Z)":

        filtered = sorted(
            filtered,
            key=lambda a: str(a.get("company") or "").lower()
        )

    elif sort_order == "Company (Z–A)":

        filtered = sorted(
            filtered,
            key=lambda a: str(a.get("company") or "").lower(),
            reverse=True
        )

    elif sort_order == "Newest first":

        filtered = sorted(
            filtered,
            key=lambda a: str(a.get("applied_date") or ""),
            reverse=True
        )

    elif sort_order == "Oldest first":

        filtered = sorted(
            filtered,
            key=lambda a: str(a.get("applied_date") or "")
        )

    st.markdown("")
    st.caption(f"Showing {len(filtered)} of {total} applications")
    st.markdown("")

    if filtered:

        for app in filtered:

            company = safe(app.get("company"))
            role = safe(app.get("role"))
            location = safe(
                app.get("location") or "Location not provided"
            )
            notes = safe(app.get("notes"))
            job_url = app.get("job_url")
            status = app.get("status", "Applied")
            app_id = app["id"]

            with st.container(border=True):

                left, right = st.columns([3, 1])

                with left:

                    st.markdown(f"""
                    <div style="padding: 8px 0;">
                        <div style="
                            font-family: Georgia, serif;
                            font-size: 23px;
                            font-weight: 600;
                            color: #183D32;">
                            {company}
                        </div>
                        <div style="
                            color: #555D54;
                            font-size: 15px;
                            margin-top: 7px;">
                            {role}
                        </div>
                        <div style="
                            color: #92968C;
                            font-size: 13px;
                            margin-top: 9px;">
                            📍 {location}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                with right:

                    st.markdown("<div style='padding-top:12px;'>",
                                unsafe_allow_html=True)

                    st.markdown(status_badge(status),
                                unsafe_allow_html=True)

                    st.markdown("</div>", unsafe_allow_html=True)

                if job_url:
                    st.markdown(f"[↗️ View Job Posting]({safe(job_url)})")

                if app.get("applied_date"):
                    st.caption(
                        f"Applied on: {safe(str(app['applied_date'])[:10])}"
                    )

                if notes:
                    st.markdown(f"""
                    <div style="
                        background: #F8F8F3;
                        border-radius: 9px;
                        padding: 12px;
                        margin-top: 10px;
                        color: #555D54;
                        font-size: 13px;">
                        <strong>Notes:</strong> {notes}
                    </div>
                    """, unsafe_allow_html=True)

                st.divider()

                # EDIT APPLICATION

                with st.expander("✎ Edit application details"):

                    with st.form(f"edit_form_{app_id}"):

                        st.markdown("### Edit opportunity")

                        edit_company = st.text_input(
                            "Company name",
                            value=app.get("company") or "",
                            key=f"edit_company_{app_id}"
                        )

                        edit_role = st.text_input(
                            "Job role",
                            value=app.get("role") or "",
                            key=f"edit_role_{app_id}"
                        )

                        edit_location = st.text_input(
                            "Location",
                            value=app.get("location") or "",
                            key=f"edit_location_{app_id}"
                        )

                        edit_status = st.selectbox(
                            "Application status",
                            ["Applied", "Interview", "Offer", "Rejected"],
                            index=["Applied", "Interview", "Offer", "Rejected"].index(status),
                            key=f"edit_status_{app_id}"
                        )

                        edit_job_url = st.text_input(
                            "Job posting URL",
                            value=app.get("job_url") or "",
                            key=f"edit_url_{app_id}"
                        )

                        edit_notes = st.text_area(
                            "Additional notes",
                            value=app.get("notes") or "",
                            key=f"edit_notes_{app_id}"
                        )

                        save_edit = st.form_submit_button(
                            "Save updated details",
                            use_container_width=True
                        )

                        if save_edit:

                            if edit_company.strip() and edit_role.strip():

                                updated_data = {
                                    "company": edit_company.strip(),
                                    "role": edit_role.strip(),
                                    "location": edit_location.strip() or None,
                                    "status": edit_status,
                                    "job_url": edit_job_url.strip() or None,
                                    "notes": edit_notes.strip() or None
                                }

                                update_application(app_id, updated_data)

                                st.success("Application details updated!")
                                st.rerun()

                            else:
                                st.error(
                                    "Company name and job role are required."
                                )

                # DELETE APPLICATION

                edit_col, delete_col = st.columns([3, 1])

                with delete_col:

                    st.write("")

                    if st.button(
                        "Delete",
                        key=f"delete_{app_id}",
                        type="secondary"
                    ):
                        st.session_state[f"confirm_delete_{app_id}"] = True

                    if st.session_state.get(
                        f"confirm_delete_{app_id}", False
                    ):

                        st.warning(
                            "Are you sure you want to delete this application?"
                        )

                        confirm_col, cancel_col = st.columns(2)

                        with confirm_col:

                            if st.button(
                                "Yes, delete",
                                key=f"confirm_{app_id}"
                            ):

                                delete_application(app_id)

                                del st.session_state[
                                    f"confirm_delete_{app_id}"
                                ]

                                st.rerun()

                        with cancel_col:

                            if st.button(
                                "Cancel",
                                key=f"cancel_{app_id}"
                            ):

                                st.session_state[
                                    f"confirm_delete_{app_id}"
                                ] = False

                                st.rerun()

    else:

        st.info("No applications match your search or selected filter.")


# ====================================================
# ADD APPLICATION
# ====================================================

elif page == "Add Application":

    page_heading(
        "NEW OPPORTUNITY",
        "Add an application.",
        "Record the details now. You can update its progress as you go."
    )

    with st.form("application_form"):

        st.markdown("### Role details")

        company = st.text_input(
            "Company name",
            placeholder="e.g. Google"
        )

        role = st.text_input(
            "Job role",
            placeholder="e.g. Software Engineer Intern"
        )

        col1, col2 = st.columns(2)

        with col1:
            location = st.text_input(
                "Location",
                placeholder="e.g. Bengaluru / Remote"
            )

        with col2:
            status = st.selectbox(
                "Application status",
                ["Applied", "Interview", "Offer", "Rejected"]
            )

        job_url = st.text_input(
            "Job posting URL",
            placeholder="https://..."
        )

        notes = st.text_area(
            "Additional notes",
            placeholder="Add deadlines, contact details, interview notes..."
        )

        submitted = st.form_submit_button(
            "Add application",
            use_container_width=True
        )

        if submitted:

            if company.strip() and role.strip():

                application_data = {
                    "company": company.strip(),
                    "role": role.strip(),
                    "location": location.strip() or None,
                    "job_url": job_url.strip() or None,
                    "status": status,
                    "notes": notes.strip() or None
                }

                create_application(application_data)

                st.success("Application added successfully!")
                st.rerun()

            else:
                st.error("Please enter both company name and job role.")