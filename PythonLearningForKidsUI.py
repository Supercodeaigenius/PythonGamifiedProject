import streamlit as st
import altair as alt

from PythonLearningForKids import (
    get_stats,
    get_course_catalog,
    get_pathways,
    get_projects,
    get_testimonials,
    get_weekly_progress,
    get_skill_mix,
    get_faq,
    filter_courses,
    build_blocks
)


st.set_page_config(page_title="Python Learning for Kids", layout="wide")

st.markdown(
    """
    <style>
    @import url("https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Montserrat:wght@600;700&display=swap");
    :root {
        --ink: #0b0f14;
        --muted: #586173;
        --border: #e1e5ea;
        --paper: #ffffff;
        --accent: #00a3ad;
        --accent-dark: #007c85;
        --warm: #f7b500;
        --soft: #f5f7fa;
        --card: #ffffff;
    }
    html, body, [class*="css"] {
        font-family: "Source Sans 3", "Segoe UI", sans-serif;
        color: var(--ink);
        background: var(--paper);
    }
    .block-container {
        padding-top: 1.6rem;
        padding-bottom: 3rem;
    }
    .nav {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        padding: 0.4rem 0.2rem 1rem 0.2rem;
        border-bottom: 1px solid var(--border);
        margin-bottom: 1.6rem;
    }
    .nav-logo {
        font-family: "Montserrat", "Source Sans 3", sans-serif;
        font-weight: 700;
        font-size: 1.3rem;
        letter-spacing: 0.4px;
    }
    .nav-links {
        color: var(--muted);
        font-weight: 600;
        letter-spacing: 0.2px;
    }
    .nav-cta {
        background: var(--warm);
        color: #1a1a1a;
        padding: 0.45rem 1rem;
        border-radius: 4px;
        font-weight: 600;
        font-size: 0.95rem;
        display: inline-block;
    }
    .notice {
        background: #0f3d4c;
        color: white;
        border-radius: 10px;
        padding: 0.6rem 1rem;
        font-size: 0.95rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1rem;
    }
    .notice a {
        color: #ffd86b;
        font-weight: 600;
        text-decoration: none;
    }
    .hero {
        background: linear-gradient(135deg, #e9f7f9 0%, #fff2d6 100%);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 2.4rem;
        margin-bottom: 2.2rem;
    }
    .hero-title {
        font-family: "Montserrat", "Source Sans 3", sans-serif;
        font-size: 3.1rem;
        line-height: 1.08;
        font-weight: 700;
        margin-bottom: 0.6rem;
    }
    .hero-sub {
        font-size: 1.15rem;
        color: var(--muted);
        margin-bottom: 1.4rem;
    }
    .hero-card {
        background: white;
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 1.2rem;
        box-shadow: 0 10px 20px rgba(15, 23, 42, 0.08);
    }
    .pill {
        display: inline-block;
        padding: 0.25rem 0.6rem;
        background: #e8f7f8;
        color: var(--accent-dark);
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
        margin-right: 0.35rem;
        margin-bottom: 0.35rem;
    }
    .card {
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 1.1rem;
        box-shadow: 0 6px 14px rgba(15, 23, 42, 0.06);
        height: 100%;
    }
    .card h4 {
        font-size: 1.05rem;
        margin: 0 0 0.5rem 0;
    }
    .card p {
        color: var(--muted);
        margin-bottom: 0.7rem;
    }
    .stat {
        background: var(--soft);
        border-radius: 12px;
        padding: 0.9rem 1rem;
        border: 1px solid var(--border);
    }
    .stat-label {
        font-size: 0.85rem;
        color: var(--muted);
    }
    .stat-value {
        font-size: 1.5rem;
        font-weight: 700;
    }
    .section {
        margin: 2.2rem 0 1.2rem 0;
    }
    .section-title {
        font-family: "Montserrat", "Source Sans 3", sans-serif;
        font-size: 1.8rem;
        font-weight: 700;
        margin-bottom: 0.4rem;
    }
    .section-sub {
        color: var(--muted);
        margin-bottom: 1rem;
    }
    .band {
        background: #0e2e3b;
        color: white;
        border-radius: 12px;
        padding: 1.4rem 1.6rem;
    }
    .band strong {
        color: var(--warm);
    }
    .footer {
        margin-top: 2.5rem;
        color: var(--muted);
        text-align: center;
        font-size: 0.9rem;
    }
    .stButton > button {
        background: var(--warm);
        color: #1a1a1a;
        border-radius: 4px;
        border: none;
        padding: 0.55rem 1.1rem;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True
)


def render_pills(tags):
    return "".join([f"<span class='pill'>{tag}</span>" for tag in tags])


def render_course_card(course):
    return f"""
    <div class='card'>
        <h4>{course['title']}</h4>
        <p>{course['description']}</p>
        <div>{render_pills(course['tags'])}</div>
        <p><strong>Level:</strong> {course['level']} | <strong>Blocks:</strong> {course['blocks']} | <strong>Minutes:</strong> {course['minutes']}</p>
    </div>
    """


def render_project_card(project):
    return f"""
    <div class='card'>
        <h4>{project['name']}</h4>
        <p><strong>Type:</strong> {project['type']}</p>
        <p><strong>Age:</strong> {project['age_range']}</p>
        <div>{render_pills(project['skills'])}</div>
    </div>
    """


stats = get_stats()
courses = get_course_catalog()
pathways = get_pathways()
projects = get_projects()
testimonials = get_testimonials()
weekly = get_weekly_progress()
skill_mix = get_skill_mix()
faq = get_faq()

st.markdown(
    """
    <div class='notice'>
        <span>Hour of Code events are live. Bring creative coding to your classroom.</span>
        <a>Get started</a>
    </div>
    <div class='nav'>
        <div class='nav-logo'>PYTHON KIDS</div>
        <div class='nav-links'>Learn&nbsp;&nbsp;Teach&nbsp;&nbsp;Districts&nbsp;&nbsp;Stats&nbsp;&nbsp;Donate&nbsp;&nbsp;About</div>
        <div class='nav-cta'>Start</div>
    </div>
    """,
    unsafe_allow_html=True
)

hero_cols = st.columns([2.1, 1])
with hero_cols[0]:
    st.markdown(
        """
        <div class='hero'>
            <div class='hero-title'>AI is reshaping the world.</div>
            <div class='hero-sub'>Education must lead what comes next. Give learners playful blocks, real Python, and the confidence to build.</div>
        """,
        unsafe_allow_html=True
    )
    cta_cols = st.columns([1, 1])
    with cta_cols[0]:
        st.button("Get started")
    with cta_cols[1]:
        st.button("Explore curriculum")
    st.markdown("</div>", unsafe_allow_html=True)

with hero_cols[1]:
    st.markdown(
        """
        <div class='hero-card'>
            <h4>Newest activity</h4>
            <p>Hour of AI: build an interactive story in 45 minutes.</p>
            <div class='pill'>Loops</div>
            <div class='pill'>Events</div>
            <div class='pill'>Stories</div>
            <p><strong>Suggested age:</strong> 7-11</p>
        </div>
        """,
        unsafe_allow_html=True
    )

stat_cols = st.columns(4)
stat_items = [
    ("Learners", stats["learners"]),
    ("Hours Coded", stats["hours"]),
    ("Courses", stats["courses"]),
    ("Teachers", stats["teachers"])
]
for col, item in zip(stat_cols, stat_items):
    with col:
        st.markdown(
            f"""
            <div class='stat'>
                <div class='stat-label'>{item[0]}</div>
                <div class='stat-value'>{item[1]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown(
    """
    <div class='section'>
        <div class='section-title'>We are the experts in preparing students for an AI-driven world.</div>
        <div class='section-sub'>AI is built on computer science. We teach both.</div>
    </div>
    """,
    unsafe_allow_html=True
)

pathway_cols = st.columns(3)
for col, path in zip(pathway_cols, pathways):
    with col:
        st.markdown(
            f"""
            <div class='card'>
                <h4>{path['name']}</h4>
                <p>{path['description']}</p>
                <p><strong>Steps:</strong> {", ".join(path['steps'])}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown("<div class='section-title'>Course Catalog</div>", unsafe_allow_html=True)
st.markdown("<div class='section-sub'>Filter by level or skills to match a perfect lesson.</div>", unsafe_allow_html=True)

filter_cols = st.columns([1, 1, 2])
with filter_cols[0]:
    level_filter = st.selectbox("Level", ["All", "Beginner", "Intermediate", "Advanced"])
with filter_cols[1]:
    all_tags = sorted({tag for course in courses for tag in course["tags"]})
    tag_filter = st.selectbox("Skill Tag", ["All"] + all_tags)
with filter_cols[2]:
    query = st.text_input("Search", placeholder="Try 'games', 'loops', or 'stories'")

filtered_courses = filter_courses(courses, level_filter, tag_filter, query)

if not filtered_courses:
    st.info("No courses match those filters yet. Try a different level or tag.")
else:
    card_cols = st.columns(3)
    for idx, course in enumerate(filtered_courses):
        with card_cols[idx % 3]:
            st.markdown(render_course_card(course), unsafe_allow_html=True)

st.markdown("<div class='section-title'>Block Builder</div>", unsafe_allow_html=True)
st.markdown("<div class='section-sub'>Describe what you want to make and see the building blocks.</div>", unsafe_allow_html=True)
prompt = st.text_input("What do you want to build?", placeholder="A catching game with a score")
blocks = build_blocks(prompt)
st.code("\n".join(blocks))

st.markdown(
    """
    <div class='section'>
        <div class='section-title'>Project Gallery</div>
        <div class='section-sub'>Remix starter projects or share your own.</div>
    </div>
    """,
    unsafe_allow_html=True
)

project_cols = st.columns(3)
for idx, project in enumerate(projects):
    with project_cols[idx % 3]:
        st.markdown(render_project_card(project), unsafe_allow_html=True)

st.markdown(
    """
    <div class='section'>
        <div class='section-title'>Share Your Project</div>
        <div class='section-sub'>Save your work and get feedback from friends.</div>
    </div>
    """,
    unsafe_allow_html=True
)
share_cols = st.columns([2, 1])
with share_cols[0]:
    project_name = st.text_input("Project name", placeholder="My Super Game")
    project_desc = st.text_area("Describe your project", placeholder="What makes it special?")
with share_cols[1]:
    st.selectbox("Project type", ["Game", "Story", "Animation", "Music"])
    st.selectbox("Skill focus", ["Loops", "Events", "Variables", "Conditionals"])
    st.button("Save Project")

if project_name and project_desc:
    st.success("Nice work. Your project is ready to share.")

st.markdown("<div class='section-title'>Learning Progress</div>", unsafe_allow_html=True)
st.markdown("<div class='section-sub'>Track weekly growth and skill balance.</div>", unsafe_allow_html=True)

chart_cols = st.columns(2)
with chart_cols[0]:
    line_chart = (
        alt.Chart(weekly)
        .mark_line(point=True, color="#00a3ad")
        .encode(
            x=alt.X("week", title="Week"),
            y=alt.Y("lessons_completed", title="Lessons Completed")
        )
    )
    st.altair_chart(line_chart, use_container_width=True)

with chart_cols[1]:
    bar_chart = (
        alt.Chart(skill_mix)
        .mark_bar(color="#f7b500")
        .encode(
            x=alt.X("share", title="Share"),
            y=alt.Y("skill", sort="-x", title="Skill")
        )
    )
    st.altair_chart(bar_chart, use_container_width=True)

st.markdown(
    """
    <div class='section'>
        <div class='band'>
            <h3>Join the movement</h3>
            <p>As a nonprofit, we provide this work to schools for free. Partners help scale AI education for every student.</p>
            <p><strong>New:</strong> Hour of AI activities and professional learning.</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("<div class='section-title'>Student Stories</div>", unsafe_allow_html=True)
story_cols = st.columns(3)
for col, story in zip(story_cols, testimonials):
    with col:
        st.markdown(
            f"""
            <div class='card'>
                <p>"{story['quote']}"</p>
                <p><strong>{story['name']}</strong></p>
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown("<div class='section-title'>Educator Corner</div>", unsafe_allow_html=True)
st.markdown("<div class='section-sub'>Tools for classrooms, clubs, and at-home learning.</div>", unsafe_allow_html=True)

educator_cols = st.columns([1, 2])
with educator_cols[0]:
    st.markdown(
        """
        <div class='card'>
            <h4>Class Setup</h4>
            <p>Create a section, invite students, and track progress.</p>
            <p><strong>Average setup time:</strong> 10 minutes</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        """
        <div class='card'>
            <h4>Printable Guides</h4>
            <p>Download offline activities and posters for the classroom.</p>
        </div>
        """,
        unsafe_allow_html=True
    )
with educator_cols[1]:
    st.markdown("<div class='section-title'>Frequently Asked Questions</div>", unsafe_allow_html=True)
    for item in faq:
        with st.expander(item["question"]):
            st.write(item["answer"])

st.markdown("<div class='footer'>Built for curious kids, supported by educators, powered by Python.</div>", unsafe_allow_html=True)
