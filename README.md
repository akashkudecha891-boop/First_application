# Textile Calculator

A Streamlit app that displays the supplied textile calculator UI, including its garment selection, fabric measurements, wastage control, consumption estimate, and calculation history.

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

The UI loads Tailwind CSS from its CDN, so an internet connection is needed for its styling. Calculation history is kept in the current browser page and resets when the page is reloaded.
