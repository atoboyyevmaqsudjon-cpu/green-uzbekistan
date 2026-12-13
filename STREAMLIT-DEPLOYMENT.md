# Deploy the Environmental Data Explorer

The application can be hosted on Streamlit Community Cloud. Hosting requires the repository owner to sign in and authorize deployment; this repository change cannot grant that account permission on your behalf.

## Before deployment

1. Review and merge the pull request that adds the application.
2. Confirm the default branch contains `app.py`, `data.py`, and `requirements.txt`.
3. Confirm the repository is public.

## Deploy

1. Open [Streamlit Community Cloud](https://share.streamlit.io/).
2. Sign in with GitHub and authorize access to this repository.
3. Choose **Create app**.
4. Select repository `atoboyyevmaqsudjon-cpu/green-uzbekistan`.
5. Select branch `main`.
6. Set the main file path to `app.py`.
7. Deploy the app.

No API key or Streamlit secrets are required for the current World Bank data source.

## After deployment

- Open the public app URL and test all three indicators.
- Check that charts show their actual reporting years.
- Test the CSV download.
- Share the app URL with a small group of people and ask for specific feedback.
- Record only real visits, feedback, issues, and contributions. Do not report deployment as evidence of adoption until actual use is observed.

## Troubleshooting

- If dependencies fail to install, check that Streamlit is using a supported Python version and that `requirements.txt` is present at the repository root.
- If data cannot load, check the World Bank API availability and try again later.
- If an indicator has no observations, do not fill the gap with estimates; consult its original source and metadata.
