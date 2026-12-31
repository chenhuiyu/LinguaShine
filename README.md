# LinguaShine

[![Last commit](https://img.shields.io/github/last-commit/chenhuiyu/LinguaShine)](https://github.com/chenhuiyu/LinguaShine/commits) [![Stars](https://img.shields.io/github/stars/chenhuiyu/LinguaShine?style=flat)](https://github.com/chenhuiyu/LinguaShine/stargazers)

Polish English research prose and see the edits explained in Chinese. Select one of eight section types, paste a paragraph and choose **Convert!**.

[中文版](README_CN.md) · [Streamlit entry](https://chenhuiyu-linguashine.streamlit.app/) · [Section prompts](main.py)

## Example edit

| Draft | Possible revision | Check |
| --- | --- | --- |
| The sample was tested by us at a pressure of 3 MPa. | We tested the sample at 3 MPa. | The pressure and agent stay explicit. |

## A revision you should reject

**Draft** — “The treatment may reduce error by 12% in this sample.”

**Fluent but misleading** — “The treatment reduces error to 12%.”

The second sentence drops uncertainty, generalizes beyond the sample and changes a relative reduction into a final error rate. Keep *may*, *in this sample* and *by 12%* unless the underlying evidence changes. This is a manual review exercise.

## Run locally

Run the following from the repository root. The tests use a simulated response and need no API key.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-app.txt
python -m unittest test_app
streamlit run main.py
```

Set `OPENAI_API_KEY` in the shell or in Streamlit secrets for live editing. Use `OPENAI_MODEL` to select a compatible chat model that accepts temperature. The default is `gpt-4o-mini`. Keep credentials local.

Submitting a passage sends it to OpenAI and can incur charges. Check numeric values, citations and technical claims before accepting edits.

---

[Project map · 项目地图](https://github.com/chenhuiyu/chenhuiyu.github.io#项目地图--project-map) · [Translate Chinese drafts](https://github.com/chenhuiyu/InsightLean)
