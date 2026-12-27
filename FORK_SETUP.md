# ZombieShooter-NX 中文汉化 fork 工作分支

- 上游（GitHub）：<https://github.com/Bonanno1234/ZombieShooter-NX>
- 本仓库作为上游 ZombieShooter-NX 的中文汉化 fork，计划分支：`cn-localization`
- 发布者账号的 fork 地址（约定）：`https://github.com/GreenieSparkles/ZombieShooter-NX.git`
- 已配置 `upstream` 为上游、`origin` 为约定 fork 地址
- 许可：Sustainable Use License 1.0（非 OSI 开源，保留 `LICENSE.md`）

## 发布到 fork

在拥有发布权限的 GitHub 账号下对上游仓库点 **Fork**，然后在本仓库执行：

```bash
git remote add origin <你的 fork URL>   # 若尚无 origin
git push -u origin cn-localization
```

本仓库只包含汉化补丁层和发布文件，不包含原版游戏数据。改动与素材来源见 `README_FOR_PUBLISHER.md`、`README.md`。
