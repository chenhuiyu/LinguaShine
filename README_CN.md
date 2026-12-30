# LinguaShine

[English](README.md) · [在线入口](https://chenhuiyu-linguashine.streamlit.app/)

润色英文学术段落，并用中文解释所做的修改。选择 Title、Abstract、Methodology 或其他章节类型，粘贴一段英文，再点击 **Convert!**。

## 示例

| 内容 | 示例 |
| --- | --- |
| 原句 | The sample was tested by us at a pressure of 3 MPa. |
| 一种改写 | We tested the sample at 3 MPa. |
| 复核重点 | 保留试验主体和压力值，去掉冗余被动表达。 |

## 本地运行

从仓库根目录执行以下命令。Windows PowerShell 使用 `.venv\Scripts\Activate.ps1` 激活环境。

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-app.txt
python -m unittest test_app
streamlit run main.py
```

在运行前设置环境变量 `OPENAI_API_KEY`，也可以在本机 Streamlit secrets 中配置同名字段。模型默认使用 `gpt-4o-mini`，可通过 `OPENAI_MODEL` 更换为支持温度参数的聊天模型。不要提交密钥文件。

## 如何验证

单元测试检查空输入、缺少密钥和模拟响应，不访问外部 API。真实提交会将正文发送给 OpenAI，可能产生费用。请使用可共享的示例，核对数字、单位、符号以及不确定性措辞。
