# AI Multi-Agent Content System

## 启动项目

```bash
pip install -r requirements.txt
```

复制环境变量：

```bash
cp .env.example .env
```

启动：

```bash
uvicorn app.main:app --reload
```

接口：

POST /generate

Body:

```json
{
  "topic": "AI绘画"
}
```
