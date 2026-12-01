# MDR Tool v1.0

PAH source screening tool, packaged for Streamlit Community Cloud.

## Deploy

1. Push `streamlit_app.py`, `requirements.txt`, and `index.html` to the repository's `main` branch.
2. Sign in at [Streamlit Community Cloud](https://share.streamlit.io/) with GitHub.
3. Choose **Create app**, then select repository `kriging-carlo/PyMDR`, branch `main`, and entrypoint `streamlit_app.py`.
4. Select **Deploy**.

The Streamlit entrypoint loads `index.html` from the same repository folder and displays the MDR tool in the app.
