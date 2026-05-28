# Dark Portfolio Site

A minimal Streamlit portfolio for art, music, code, economics projects, photos,
and uploaded studio files. The visual direction is dark, warm, and personal:
black sesame, black cherry, and black cat energy.

## Run locally

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Customize the site

Most personal content lives in `portfolio_content.py`.

Update:

- `PROFILE["name"]`
- identity tags and the about copy
- selected projects
- gallery notes
- contact links

The main layout and styling live in `app.py`. The helper functions for uploads
live in `portfolio_utils.py`.

## Upload files

Run the app and use the sidebar uploader to add:

- images: `png`, `jpg`, `jpeg`, `webp`, `gif`
- audio: `mp3`, `wav`, `m4a`
- video: `mp4`, `mov`
- documents or project files: `pdf`, `txt`, `md`, `zip`

Files are saved under `portfolio_uploads/<category>/` and displayed in the
"Recent files" archive. Uploaded files are ignored by git by default, so commit
only the pieces you intentionally want in source control.

## Test

```bash
pytest
```
