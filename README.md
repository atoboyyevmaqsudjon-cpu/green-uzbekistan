# 🌱 Green Uzbekistan

**Environmental awareness, education, and responsible technology for young people and communities in Uzbekistan.**

Green Uzbekistan is an independent initiative focused on making environmental knowledge more accessible and encouraging informed participation in environmental protection. This repository is the public home for the initiative's educational materials, research notes, and development plans.

> **Project status:** Early-stage initiative. The activities and tools described as future or proposed work are plans, not claims of completed implementation.

## Our three pillars

1. **Environmental education** — explain environmental topics in clear, accessible language and connect learning to Uzbekistan's context.
2. **AI for sustainability** — explore responsible uses of AI for learning, translation, research assistance, and public communication, with human fact-checking.
3. **Youth engagement** — encourage young people to learn, discuss environmental challenges, and participate in future activities.

## Explore the repository

- [Project goals](PROJECT-GOALS.md) — objectives and intended direction.
- [Environmental education in Uzbekistan](ENVIRONMENTAL-EDUCATION.md) — introductory learning material and suggested resources.
- [AI for sustainability](AI-FOR-SUSTAINABILITY.md) — potential AI applications and responsible-use principles.
- [Environmental research sources](UZBEKISTAN-ENVIRONMENTAL-RESEARCH.md) — selected official and international data and research sources.
- [Development and maintenance plan](DEVELOPMENT-AND-MAINTENANCE.md) — practical next steps and how progress will be documented.

## Environmental Data Explorer

A working prototype is being developed on the `feature/environmental-data-explorer` branch. It uses the World Bank Indicators API to display selected Uzbekistan environmental indicators, chart historical observations, and export data as CSV.

- [Application source](app.py)
- [Data client and indicator definitions](data.py)
- [Setup instructions](HOW-TO-RUN.md)
- [Streamlit deployment guide](STREAMLIT-DEPLOYMENT.md)
- [Automated tests](tests/test_data.py)

To run locally, install `requirements.txt` and execute `streamlit run app.py`. The app requires an internet connection to retrieve data. It is an educational prototype, not a real-time monitoring system.

## How AI is used

AI may support drafting, translation, summarization, and the preparation of learning activities. It is not treated as an authoritative source. Before publication, factual claims should be checked against primary sources, dates and geographic scope should be stated, and AI assistance should be disclosed where relevant. Personal or sensitive information should not be entered into public AI tools.

## How to contribute

At this early stage, useful contributions include:

- suggesting corrections with a source;
- proposing accessible educational topics;
- improving translations (Uzbek, English, or Russian);
- identifying authoritative environmental datasets;
- proposing youth-learning activities.

Please open an issue before making substantial changes so the scope can be discussed. Contributions should be respectful, evidence-based, and clearly distinguish facts from proposals.

## Contributing and project policies

- [Contribution guidelines](CONTRIBUTING.md)
- [Code of conduct](CODE_OF_CONDUCT.md)
- [Security policy](SECURITY.md)
- [Changelog](CHANGELOG.md)

Bug reports and feature requests can be opened using the repository's issue templates.

## Licence

This project is licensed under the [MIT License](LICENSE).

## Project information

- **Type:** Independent environmental education initiative
- **Location:** Uzbekistan
- **Founder / maintainer:** Maqsudjon Atoboyev
- **Current focus:** Environmental awareness, education, AI literacy, and youth engagement

## Contact and feedback

Use [GitHub Issues](../../issues) to suggest a topic, report an error, or propose a contribution.

---

*Building environmental awareness today for a greener tomorrow.* 🌱
