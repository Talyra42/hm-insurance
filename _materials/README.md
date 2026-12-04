# About Materials

这里存放的是必要的课程资料，有一些东西自己配置太麻烦了。

## 2026-12-04 环境记录：MinIO 官方镜像下架

**现象**：在 `01-Prepare/hm-insurance/deploy` 执行 `docker compose up -d`：

```text
Error response from daemon: pull access denied for minio/minio, repository does not exist or may require 'docker login'
Error response from daemon: No such image: milvusdb/milvus:v3.0.0
Error response from daemon: No such image: zilliz/attu:v3.0.0-beta.6
Error response from daemon: No such image: postgres:16
```

后面几条 `No such image` 是 compose 在第一个错误后中断其他拉取的连带报错，不是这些镜像真的不存在。

**原因**：MinIO 官方 `minio/minio` 已从 Docker Hub 下架（仓库 404）；quay.io 的 `minio/minio` 现在需要登录（401）；新的 `quay.io/minio/aistor/minio` 需要 license，无 license 时 S3 操作全部拒绝。所以不是网络问题，也不是 Docker 配置问题。

**修复**：没有改课程原始 `docker-compose.yml`，新增 override 文件：

`01-Prepare/hm-insurance/deploy/docker-compose.override.yml`

```yaml
services:
  minio:
    image: bitnamilegacy/minio:latest
    user: root
```

用 Bitnami legacy 镜像顶替，S3 API 兼容，Milvus 能正常连接。原 compose 的 `command` / volume 不变（`/minio_data`，用 root 写）。

**验证**（2026-12-04）：

```text
hm-etcd       Up (healthy)
hm-minio      Up (healthy)
hm-milvus     Up (healthy)   # 9091/healthz = 200
hm-postgres   Up (healthy)   # init SQL 已执行
deploy-attu-1 Up             # 3000 端口；401 是 Attu 自己的登录页
```

端口：MinIO 9000/9001、Milvus 19530、Milvus 健康检查 9091、Postgres 5432、Attu 3000。Attu 的 401 不影响课程代码，代码直连 `localhost:19530` 即可；要用界面可浏览器打开 `http://localhost:3000` 试 `root / Milvus`（Milvus 默认账号），不行就先不用。

**启动方式**：

```bash
cd _materials/01-Prepare/hm-insurance/deploy
docker compose up -d
```

`docker-compose.override.yml` 会自动加载。不要用 `docker compose -f docker-compose.yml up`，那样 override 不生效。

**注意**：

- `bitnamilegacy/minio:latest` 是第三方 legacy 镜像（MinIO `DEVELOPMENT.2025-05-24`）；课程如果更新了镜像，优先按课程来，再决定是否删掉 override。
- 首次拉镜像较慢（Milvus 约 3.9GB）；拉完之后启动是秒级。
- `docker compose down` 只停容器；`docker compose down -v` 会删掉 Postgres / MinIO / Milvus 的数据卷，别随手加 `-v`。
- `_materials` 里的 `.env` 已被 `.gitignore` 排除，不入库。
- 参考：<https://issues.apache.org/jira/browse/FLINK-40652>
