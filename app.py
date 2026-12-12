import streamlit as st
from urllib.parse import quote_plus

from modules.news import fetch_news
from modules.database import initialize_db, save_news, get_all_news
from modules.opportunities import get_internship_categories
from modules.ai_tools import get_ai_tools


# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="NEXORA INTEL AI",
    page_icon="🚀",
    layout="wide"
)


# ----------------------------------
# LOAD CSS
# ----------------------------------

with open("style.css", "r", encoding="utf-8") as css_file:
    st.markdown(
        f"<style>{css_file.read()}</style>",
        unsafe_allow_html=True
    )


# ----------------------------------
# DATABASE
# ----------------------------------

initialize_db()


# ----------------------------------
# SIDEBAR NAVIGATION
# ----------------------------------

st.sidebar.markdown("""
<div style="text-align:center; padding:15px;">
    <h2 style="color:#F5C8DF;">🚀 NEXORA</h2>
    <p style="color:#EAD9EC;">INTELLIGENCE HUB</p>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "MAIN NAVIGATION",
    [
        "🏠 Dashboard",
        "🌐 AI & Technology News",
        "🏢 Company Intelligence",
        "💼 Internship Search",
        "🎯 Internship Domains",
        "🤖 AI Tools Discovery"
    ]
)

st.sidebar.divider()
st.sidebar.caption("NEXORA INTEL AI | Version 1.0")


# ----------------------------------
# DASHBOARD
# ----------------------------------

if page == "🏠 Dashboard":

    st.markdown("""
    <div style="
        background:linear-gradient(120deg,#F2BFD7,#CDB8EE,#E8C7DF);
        padding:35px;
        border-radius:22px;
        margin-bottom:25px;
        border:1px solid rgba(255,255,255,0.65);
        box-shadow:0 8px 30px rgba(220,120,190,0.20);
    ">
        <h1 style="
            color:#30152F !important;
            font-size:42px;
            font-weight:850;
        ">
            🚀 NEXORA INTEL AI
        </h1>
        <p style="
            color:#38213D !important;
            font-size:19px;
            font-weight:600;
        ">
            Your Personal AI & Career Intelligence Command Centre
        </p>
        <p style="color:#593451 !important;font-weight:600;">
            Discover • Explore • Innovate • Grow
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.header("✨ Your Intelligence Dashboard")

    archived_news = get_all_news()
    ai_tools = get_ai_tools()
    categories = get_internship_categories()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Archived News", len(archived_news))

    with col2:
        st.metric("Internship Domains", len(categories))

    with col3:
        st.metric("AI Tools", len(ai_tools))

    st.divider()

    st.subheader("🌟 Explore NEXORA")

    st.write(
        "Your central platform for AI news, company intelligence, "
        "internship discovery and AI tools."
    )

    st.info(
        "Use the left sidebar to explore all NEXORA features."
    )


# ----------------------------------
# AI & TECHNOLOGY NEWS
# ----------------------------------

elif page == "🌐 AI & Technology News":

    st.header("🌐 AI & Technology Intelligence")

    if st.button("🔄 Fetch Latest News"):

        with st.spinner("Collecting news from available RSS feeds..."):

            try:
                news, errors = fetch_news()
                save_news(news)

                st.session_state["news"] = news
                st.session_state["errors"] = errors

            except Exception as e:
                st.error(f"News collection failed: {e}")

    if "news" in st.session_state:

        news = st.session_state["news"]

        news_categories = [
            "All News",
            "Artificial Intelligence",
            "Machine Learning",
            "Technology",
            "Business"
        ]

        selected_news_category = st.selectbox(
            "🔎 Filter News Category",
            news_categories
        )

        if selected_news_category != "All News":

            news = [
                article for article in news
                if selected_news_category.lower() in (
                    article.get("title", "") + " " +
                    article.get("summary", "")
                ).lower()
            ]

        st.metric("Articles Collected", len(news))

        errors = st.session_state.get("errors", [])

        if errors:
            st.warning(
                "Some news sources could not be reached: "
                + ", ".join(errors)
            )

        if not news:
            st.info("No articles available. Try again later.")

        for article in news:

            with st.container(border=True):

                st.subheader(article.get("title", "Untitled"))

                st.caption(
                    f'{article.get("source", "Unknown")} | '
                    f'{article.get("published", "Date unavailable")}'
                )

                summary = article.get("summary", "")

                if summary:
                    st.write(summary[:350])

                link = article.get("link", "")

                if link.startswith(("https://", "http://")):
                    st.link_button(
                        "Read Original Article",
                        link
                    )

    else:
        st.info("Click Fetch Latest News to get started.")


# ----------------------------------
# COMPANY INTELLIGENCE
# ----------------------------------

elif page == "🏢 Company Intelligence":

    st.header("🏢 Company Intelligence")

    companies = [
        "All Companies",
        "Google",
        "Microsoft",
        "Amazon",
        "NVIDIA",
        "OpenAI",
        "Meta",
        "Infosys",
        "TCS",
        "Accenture",
        "Zoho",
        "Apple",
        "Adobe"
    ]

    selected_company = st.selectbox(
        "Choose a company",
        companies
    )

    archived_news = get_all_news()

    if selected_company != "All Companies":

        archived_news = [
            article for article in archived_news
            if selected_company.lower() in (
                article.get("title", "") + " " +
                article.get("source", "") + " " +
                article.get("summary", "")
            ).lower()
        ]

    st.metric(
        "Matching Company Articles",
        len(archived_news)
    )

    if not archived_news:
        st.info(
            "No matching archived articles found. "
            "Fetch news from the AI & Technology News section first."
        )

    for article in archived_news:

        with st.container(border=True):

            st.subheader(article.get("title", "Untitled"))

            st.caption(
                f'{article.get("source", "Unknown")} | '
                f'{article.get("published", "Date unavailable")}'
            )

            if article.get("summary"):
                st.write(article["summary"][:250])

            link = article.get("link", "")

            if link.startswith(("https://", "http://")):
                st.link_button("Read Article", link)


# ----------------------------------
# INTERNSHIP SEARCH
# ----------------------------------

elif page == "💼 Internship Search":

    st.header("💼 Internship & Hiring Intelligence")

    st.subheader("Find Your Next Opportunity 💗")

    st.write(
        "Discover internship opportunities matching your career interests."
    )

    col1, col2 = st.columns(2)

    with col1:

        internship_role = st.text_input(
            "💼 Internship Role",
            placeholder="Python Developer, AI/ML Intern..."
        )

    with col2:

        internship_location = st.text_input(
            "📍 Preferred Location",
            placeholder="Chennai, Bangalore, Remote..."
        )

    if st.button(
        "🚀 Find Internships",
        use_container_width=True
    ):

        if internship_role.strip():

            query = quote_plus(
                internship_role.strip()
                + " internship "
                + internship_location.strip()
            )

            st.success(
                "Your internship search links are ready!"
            )

            st.link_button(
                "LinkedIn Jobs ↗",
                f"https://www.linkedin.com/jobs/search/?keywords={query}"
            )

            st.link_button(
                "Internshala ↗",
                f"https://www.google.com/search?q=site%3Ainternshala.com%2Finternships+{query}"
            )

            st.link_button(
                "AICTE Opportunities ↗",
                f"https://www.google.com/search?q=AICTE+internship+{query}"
            )

        else:
            st.warning("Please enter an internship role first.")


# ----------------------------------
# INTERNSHIP DOMAINS
# ----------------------------------

elif page == "🎯 Internship Domains":

    st.header("🎯 Internship Role Explorer")

    st.write(
        "Explore different career domains and discover relevant internship searches."
    )

    categories = get_internship_categories()

    if categories:

        selected_category = st.selectbox(
            "Choose Internship Domain",
            list(categories.keys())
        )

        st.subheader("✨ " + selected_category)

        for role in categories[selected_category]:

            st.markdown(f"🚀 **{role}**")

            role_query = quote_plus(
                role + " internship"
            )

            st.link_button(
                f"Explore {role} Opportunities ↗",
                f"https://www.google.com/search?q={role_query}"
            )

    else:
        st.warning("No internship domains are currently available.")


# ----------------------------------
# AI TOOLS DISCOVERY
# ----------------------------------

elif page == "🤖 AI Tools Discovery":

    st.header("🤖 AI Tools Discovery")

    st.write(
        "Explore useful AI tools and their categories."
    )

    ai_tools = get_ai_tools()

    if ai_tools:

        for tool, details in ai_tools.items():

            with st.container(border=True):

                st.subheader(tool)

                st.caption(details["category"])

                st.link_button(
                    f"Explore {tool}",
                    details["url"]
                )

    else:
        st.info("No AI tools are currently available.")


# ----------------------------------
# FOOTER
# ----------------------------------

st.divider()

st.markdown("""
<div style="text-align:center;padding:15px;">
    <p style="color:#E9C5DD;">
        🚀 NEXORA INTEL AI
    </p>
    <p style="color:#D7C5DB;font-size:13px;">
        Discover • Explore • Innovate • Grow
    </p>
</div>
""", unsafe_allow_html=True)