# LinguaShine

[![Last commit](https://img.shields.io/github/last-commit/chenhuiyu/LinguaShine)](https://github.com/chenhuiyu/LinguaShine/commits) [![Stars](https://img.shields.io/github/stars/chenhuiyu/LinguaShine?style=flat)](https://github.com/chenhuiyu/LinguaShine/stargazers)
[中文版 README](./README_CN.md)


LinguaShine is a tool designed to help users improve their English language skills. Whether you're a non-native speaker looking to improve your fluency or a native speaker looking to refine your grammar and vocabulary, LinguaShine has got you covered.

## Installation
No installation is required. Simply visit the [LinguaShine website](https://chenhuiyu-linguashine.streamlit.app/) to access the tool.

## Usage
To use LinguaShine, follow these steps:

1. Select the language and writing style you want to use for your input text.
2. Enter your text in the text area provided.
3. Click the "Convert" button to convert your text.
4. The converted text will be displayed in the text area below.

## 本地运行

```bash
pip install -r requirements.txt
streamlit run main.py
```

在线版（免安装）：https://chenhuiyu-linguashine.streamlit.app/

## 技术栈

Python · Streamlit · LLM API。配置见 `config.ini`（API key 请用环境变量或 Streamlit secrets，不要提交进仓库）。
