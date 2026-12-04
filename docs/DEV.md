# 运行步骤

## 启动基础设施

基础设置为项目自带的 Docker，其中有一些问题已经进行了修复，可以通过如下命令运行：

```bash
cd _materials/01-Prepare/hm-insurance/deploy
docker compose up -d
```

## 运行后端

```bash
cd agent-service
uv sync                 # 首次或依赖变更后
uv run python -m app.main
```

等价写法：

```bash
cd agent-service
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

- 必须在 `agent-service/` 目录下执行，`app` 才会被当成包导入。
- **不要**用 `python app/main.py` 或 `uv run python app/main.py`：Python 会把 `app/` 加进 `sys.path`，找不到 `app` 包，报 `ModuleNotFoundError: No module named 'app'`。
- 健康检查：`curl http://127.0.0.1:8001/healthy`，返回 `{"status":"ok"}`。
- 端口默认 8001（来自 `.env` 的 `APP_PORT`）。

## 运行前端

前端代码也差不多，建议通过 npm 安装启动（pnpm 会创建额外的文件）：

```bash
cd _materials/01-Prepare/hm-insurance/frontend
npm run dev
```
