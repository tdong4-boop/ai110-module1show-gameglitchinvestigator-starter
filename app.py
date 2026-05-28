from html import escape
from pathlib import Path

import streamlit as st

from portfolio_content import (
    CONTACT_LINKS,
    FEATURED_PROJECTS,
    GALLERY_NOTES,
    PROFILE,
    SIGNATURES,
)
from portfolio_utils import (
    ALLOWED_CATEGORIES,
    display_name_from_path,
    list_uploaded_files,
    media_kind,
    save_uploaded_file,
)


st.set_page_config(
    page_title=f"{PROFILE['name']} | Portfolio",
    page_icon=".",
    layout="wide",
    initial_sidebar_state="expanded",
)


def inject_styles():
    st.markdown(
        """
        <style>
        :root {
            --sesame: #080708;
            --ink: #111015;
            --charcoal: #18151d;
            --cherry: #8f1d3b;
            --cherry-soft: #d04469;
            --cream: #f4ece3;
            --muted: #b9a9a6;
            --line: rgba(244, 236, 227, 0.14);
        }

        .stApp {
            color: var(--cream);
            background:
                radial-gradient(circle at 15% 5%, rgba(143, 29, 59, 0.28), transparent 34rem),
                radial-gradient(circle at 85% 15%, rgba(208, 68, 105, 0.14), transparent 28rem),
                linear-gradient(135deg, #050405 0%, #0d0a0d 44%, #151117 100%);
        }

        [data-testid="stSidebar"] {
            background: rgba(8, 7, 8, 0.82);
            border-right: 1px solid var(--line);
        }

        h1, h2, h3 {
            letter-spacing: -0.045em;
        }

        a {
            color: var(--cherry-soft) !important;
            text-decoration: none;
        }

        .hero {
            border: 1px solid var(--line);
            border-radius: 30px;
            padding: clamp(1.4rem, 3vw, 3rem);
            background:
                linear-gradient(135deg, rgba(244, 236, 227, 0.07), rgba(143, 29, 59, 0.09)),
                rgba(8, 7, 8, 0.6);
            box-shadow: 0 26px 80px rgba(0, 0, 0, 0.28);
        }

        .eyebrow {
            color: var(--muted);
            font-size: 0.82rem;
            letter-spacing: 0.18em;
            margin-bottom: 0.6rem;
            text-transform: uppercase;
        }

        .hero-title {
            font-size: clamp(3.4rem, 9vw, 7.2rem);
            line-height: 0.9;
            margin: 0 0 1rem;
        }

        .hero-copy {
            color: #ddcfca;
            font-size: 1.08rem;
            line-height: 1.8;
            max-width: 46rem;
        }

        .pill-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.55rem;
            margin-top: 1.1rem;
        }

        .pill {
            border: 1px solid rgba(244, 236, 227, 0.16);
            border-radius: 999px;
            color: var(--cream);
            background: rgba(255, 255, 255, 0.045);
            font-size: 0.82rem;
            padding: 0.42rem 0.72rem;
        }

        .stat {
            border: 1px solid var(--line);
            border-radius: 22px;
            min-height: 9.5rem;
            padding: 1.1rem;
            background: rgba(255, 255, 255, 0.045);
        }

        .stat strong {
            color: var(--cream);
            display: block;
            font-size: 1.18rem;
            margin-bottom: 0.35rem;
        }

        .stat span, .card p, .upload-note {
            color: var(--muted);
            line-height: 1.65;
        }

        .section-label {
            color: var(--cherry-soft);
            letter-spacing: 0.14em;
            margin-bottom: 0.45rem;
            text-transform: uppercase;
        }

        .card {
            border: 1px solid var(--line);
            border-radius: 24px;
            height: 100%;
            padding: 1.15rem;
            background: rgba(255, 255, 255, 0.045);
        }

        .card h3 {
            margin-top: 0;
        }

        .accent-line {
            background: linear-gradient(90deg, var(--cherry), transparent);
            border-radius: 999px;
            height: 3px;
            margin: 0.9rem 0;
            width: 100%;
        }

        .upload-frame {
            border: 1px dashed rgba(244, 236, 227, 0.24);
            border-radius: 24px;
            padding: 1rem;
            background: rgba(255, 255, 255, 0.035);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def pill_row(items):
    pills = "".join(f'<span class="pill">{escape(item)}</span>' for item in items)
    st.markdown(f'<div class="pill-row">{pills}</div>', unsafe_allow_html=True)


def render_stat(label, detail):
    st.markdown(
        f"""
        <div class="stat">
            <strong>{escape(label)}</strong>
            <span>{escape(detail)}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_project_card(project):
    tags = "".join(f'<span class="pill">{escape(tag)}</span>' for tag in project["tags"])
    st.markdown(
        f"""
        <div class="card">
            <div class="section-label">{escape(project["type"])}</div>
            <h3>{escape(project["title"])}</h3>
            <p>{escape(project["description"])}</p>
            <div class="accent-line"></div>
            <div class="pill-row">{tags}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_uploaded_asset(path: Path):
    kind = media_kind(path)
    label = display_name_from_path(path)

    if kind == "image":
        st.image(str(path), caption=label, use_container_width=True)
    elif kind == "audio":
        st.caption(label)
        st.audio(str(path))
    elif kind == "video":
        st.caption(label)
        st.video(str(path))
    else:
        st.download_button(
            label=f"Download {label}",
            data=path.read_bytes(),
            file_name=path.name,
            key=f"download-{path.as_posix()}",
        )


def render_sidebar_uploads():
    st.sidebar.header("Studio uploads")
    st.sidebar.caption("Drop in photos, tracks, PDFs, sketches, or project files.")

    category = st.sidebar.selectbox(
        "Where should these go?",
        options=list(ALLOWED_CATEGORIES),
        format_func=lambda value: value.title(),
    )
    uploads = st.sidebar.file_uploader(
        "Add files",
        accept_multiple_files=True,
        type=[
            "png",
            "jpg",
            "jpeg",
            "webp",
            "gif",
            "mp3",
            "wav",
            "m4a",
            "mp4",
            "mov",
            "pdf",
            "txt",
            "md",
            "zip",
        ],
    )

    if uploads and st.sidebar.button("Save uploads", type="primary"):
        saved_paths = [save_uploaded_file(upload, category) for upload in uploads]
        st.sidebar.success(f"Saved {len(saved_paths)} file(s) to {category}.")

    st.sidebar.divider()
    st.sidebar.caption("For permanent site content, edit portfolio_content.py.")


inject_styles()
render_sidebar_uploads()

st.markdown(
    f"""
    <section class="hero">
        <div class="eyebrow">{escape(PROFILE['kicker'])}</div>
        <h1 class="hero-title">{escape(PROFILE['name'])}</h1>
        <p class="hero-copy">{escape(PROFILE['intro'])}</p>
    </section>
    """,
    unsafe_allow_html=True,
)
pill_row(PROFILE["identity_tags"])

st.write("")
stat_columns = st.columns(3)
for column, signature in zip(stat_columns, SIGNATURES):
    with column:
        render_stat(signature["label"], signature["detail"])

st.write("")
left, right = st.columns([1.1, 0.9], gap="large")
with left:
    st.markdown('<div class="section-label">About</div>', unsafe_allow_html=True)
    st.subheader(PROFILE["about_title"])
    st.write(PROFILE["about"])

with right:
    st.markdown('<div class="section-label">Currently</div>', unsafe_allow_html=True)
    for item in PROFILE["currently"]:
        st.markdown(f"- {item}")

st.divider()
st.markdown('<div class="section-label">Selected work</div>', unsafe_allow_html=True)
st.header("Projects across art, music, code, and economics")
project_columns = st.columns(3)
for index, project in enumerate(FEATURED_PROJECTS):
    with project_columns[index % 3]:
        render_project_card(project)

st.divider()
st.markdown('<div class="section-label">Gallery notes</div>', unsafe_allow_html=True)
st.header("A place for photos, process, demos, and fragments")
gallery_columns = st.columns(2)
for index, note in enumerate(GALLERY_NOTES):
    with gallery_columns[index % 2]:
        render_project_card(note)

st.divider()
st.markdown('<div class="section-label">Uploaded archive</div>', unsafe_allow_html=True)
st.header("Recent files")
st.markdown(
    '<p class="upload-note">Use the sidebar uploader to add work-in-progress files. '
    "Images, audio, video, and documents are displayed from the local portfolio_uploads folder.</p>",
    unsafe_allow_html=True,
)

filter_category = st.selectbox(
    "Filter uploaded work",
    options=["all", *ALLOWED_CATEGORIES],
    format_func=lambda value: "All uploads" if value == "all" else value.title(),
)
uploaded_assets = list_uploaded_files(
    category=None if filter_category == "all" else filter_category
)

if uploaded_assets:
    upload_columns = st.columns(3)
    for index, asset_path in enumerate(uploaded_assets):
        with upload_columns[index % 3]:
            st.markdown('<div class="upload-frame">', unsafe_allow_html=True)
            render_uploaded_asset(asset_path)
            st.markdown("</div>", unsafe_allow_html=True)
else:
    st.info("No uploaded files yet. Add a few in the sidebar to start building the archive.")

st.divider()
st.markdown('<div class="section-label">Connect</div>', unsafe_allow_html=True)
contact_columns = st.columns(len(CONTACT_LINKS))
for column, (label, url) in zip(contact_columns, CONTACT_LINKS.items()):
    with column:
        st.link_button(label, url, use_container_width=True)
