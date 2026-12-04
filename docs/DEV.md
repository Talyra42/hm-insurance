# 运行步骤

## 启动基础设施

基础设置为项目自带的 Docker，其中有一些问题已经进行了修复，可以通过如下命令运行：

```bash
cd _materials/01-Prepare/hm-insurance/deploy
docker compose up -d
```

## 运行前端

前端代码也差不多，建议通过 npm 安装启动（pnpm 会创建额外的文件）：

```bash
cd _materials/01-Prepare/hm-insurance/frontend
npm run dev
```
