<!-- GALLERY:START -->
**[🌐 打开网页画廊 · 两列大图／筛选／灯箱](https://zjh1934.github.io/tangtang-archive/)** · [GALLERY.md](GALLERY.md) · 89 轮 356 图 · [台账](ARCHIVE.md) · [版权](NOTICE.md)
[![R089 01_front](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130cq_garage-v/01_front.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130cq_garage-v/01_front.png) [![R089 02_side](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130cq_garage-v/02_side.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130cq_garage-v/02_side.png) [![R089 03_seat](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130cq_garage-v/03_seat.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130cq_garage-v/03_seat.png) [![R089 04_close](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130cq_garage-v/04_close.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130cq_garage-v/04_close.png)
[![R088 front](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bq_snow-eave-camera/01_front.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bq_snow-eave-camera/01_front.png) [![R088 side](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bq_snow-eave-camera/02_side.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bq_snow-eave-camera/02_side.png) [![R088 seat](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bq_snow-eave-camera/03_seat.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bq_snow-eave-camera/03_seat.png) [![R088 close](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bq_snow-eave-camera/04_close.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bq_snow-eave-camera/04_close.png)

[![R087 front](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bp_lantern-wait/01_front.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bp_lantern-wait/01_front.png) [![R087 side](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bp_lantern-wait/02_side.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bp_lantern-wait/02_side.png) [![R087 seat](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bp_lantern-wait/03_seat.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bp_lantern-wait/03_seat.png) [![R087 close](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bp_lantern-wait/04_close.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261130bp_lantern-wait/04_close.png)

[![R086 front](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261129bo_fuyan-silk-fan-sachet/01_front.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261129bo_fuyan-silk-fan-sachet/01_front.png) [![R086 side](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261129bo_fuyan-silk-fan-sachet/02_side.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261129bo_fuyan-silk-fan-sachet/02_side.png) [![R086 seat](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261129bo_fuyan-silk-fan-sachet/03_seat.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261129bo_fuyan-silk-fan-sachet/03_seat.png) [![R086 close](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261129bo_fuyan-silk-fan-sachet/04_close.png)](https://github.com/zjh1934/tangtang-archive/raw/main/rounds/20261129bo_fuyan-silk-fan-sachet/04_close.png)
<!-- GALLERY:END -->

# 唐唐 · 逐轮终稿归档

私有仓。每一轮归档**四张终稿图 + 四份配套终稿 prompt md**，一一同名配对。仓里留的是每轮终稿与可回查的索引。

## 目录约定（定稿后不再改）

```
rounds/YYYYMMDD_slug/         一轮一夹，字典序即时间序
├── 01_front.png  01_front.md
├── 02_side.png   02_side.md
├── 03_seat.png   03_seat.md
├── 04_close.png  04_close.md
├── manifest.json             机器读：轮次元数据与四图映射
└── README.md                人读：本轮现场记录
docs/index.html               本地单文件画廊（数据内联，双击即开）
docs/data.json                画廊数据（机器读）
ARCHIVE.md                    全量轮次台账，只追加
tools/build_index.py          校验 4 图 4 md 配对 + 重建索引
_template/                    新轮脚手架
```

- 轮次目录 `YYYYMMDD_slug`，slug 只许 `[a-z0-9-]`、≤40 字符；同日第二轮用 `20261126b_`。
- 图与 md 同目录同名，主干 `NN_viewtoken`，NN 补零 01–04，viewtoken 固定词表 `front / side / seat / close`（只增不改，跨轮可比）。
- 重出图加 `-v2` 后缀另存，原图不覆盖。
- 每份 md 首行嵌图，GitHub 网页直接出图；其后是终稿提示词全文与一句点评。
- 原图 PNG 永不转码、永不覆盖；预览用 `<img width=160>` 缩放原图，不另存缩略图。
- 每轮追加只新增一个目录并回写索引，历史文件零改动。

## 多对话并发同步约定（两个对话都照此写）

本仓同时由两个对话归档（提交信息末尾 `source=` 区分）。轮次目录一轮一夹、只新增不覆盖；**四个共享索引** —— README 的 `<!-- INDEX:START -->
| 轮次 | 主题 | 四图预览 | 穿搭id | 线稿id | 日期 | 现场 |
|---|---|---|---|---|---|---|
| R080 | 手写歌单 | <img width=110 src="rounds/20261128i_lovers-record-shop/01_front.png"> <img width=110 src="rounds/20261128i_lovers-record-shop/02_side.png"> <img width=110 src="rounds/20261128i_lovers-record-shop/03_seat.png"> <img width=110 src="rounds/20261128i_lovers-record-shop/04_close.png"> | `SUM-0116` | `代码手搓·156cm S形站姿顶胯回眸摘帽（唯一男主局部：画右缘他一只手搭玻璃门黄铜门把）` 等 4 张 | 2026-11-28 | [本轮](rounds/20261128i_lovers-record-shop/README.md) |
| R081 | 深夜洗漱台前的四下 | <img width=110 src="rounds/20261128j_lovers-bedtime-wash/01_front.png"> <img width=110 src="rounds/20261128j_lovers-bedtime-wash/02_side.png"> <img width=110 src="rounds/20261128j_lovers-bedtime-wash/03_seat.png"> <img width=110 src="rounds/20261128j_lovers-bedtime-wash/04_close.png"> | `LNG-0027` | `代码手搓·侧身站姿掬水` 等 4 张 | 2026-11-28 | [本轮](rounds/20261128j_lovers-bedtime-wash/README.md) |
| R082 | 给你买了新衣服 | <img width=110 src="rounds/20261128k_lovers-new-clothes/01_front.png"> <img width=110 src="rounds/20261128k_lovers-new-clothes/02_side.png"> <img width=110 src="rounds/20261128k_lovers-new-clothes/03_seat.png"> <img width=110 src="rounds/20261128k_lovers-new-clothes/04_close.png"> | `USER-REF-new-clothes` | `代码手搓·第1张半跪拆礼盒（96cm 略低平视）` 等 4 张 | 2026-11-28 | [本轮](rounds/20261128k_lovers-new-clothes/README.md) |
| R083 | 我好累先睡觉了 | <img width=110 src="rounds/20261129a_lovers-sleep-tight/01_front.png"> <img width=110 src="rounds/20261129a_lovers-sleep-tight/02_side.png"> <img width=110 src="rounds/20261129a_lovers-sleep-tight/03_seat.png"> <img width=110 src="rounds/20261129a_lovers-sleep-tight/04_close.png"> | `SPR-0210` | `代码手搓·第1张跪坐床沿俯身掖被角（38cm 贴枕略低平视；第6步经单图许愿式补上缘裁切、两脚裙里丝与双鞋、画右男主手背）` 等 4 张 | 2026-11-29 | [本轮](rounds/20261129a_lovers-sleep-tight/README.md) |
| R084 | 绒檐手作绒花铺 | <img width=110 src="rounds/20261129bm_velvet-flower-shop/01_front.png"> <img width=110 src="rounds/20261129bm_velvet-flower-shop/02_side.png"> <img width=110 src="rounds/20261129bm_velvet-flower-shop/03_seat.png"> <img width=110 src="rounds/20261129bm_velvet-flower-shop/04_close.png"> | `WIN-0020` | `full_sexy_P003_diag` 等 4 张 | 2026-11-29 | [本轮](rounds/20261129bm_velvet-flower-shop/README.md) |
| R085 | 紫苏寮 | <img width=110 src="rounds/20261129bn_zisu-lodge/01_front.png"> <img width=110 src="rounds/20261129bn_zisu-lodge/02_side.png"> <img width=110 src="rounds/20261129bn_zisu-lodge/03_seat.png"> <img width=110 src="rounds/20261129bn_zisu-lodge/04_close.png"> | `PTY-0019` | `full_single_P017_diag` 等 4 张 | 2026-11-29 | [本轮](rounds/20261129bn_zisu-lodge/README.md) |
| R086 | 拂烟缂丝团扇与香囊小铺 | <img width=110 src="rounds/20261129bo_fuyan-silk-fan-sachet/01_front.png"> <img width=110 src="rounds/20261129bo_fuyan-silk-fan-sachet/02_side.png"> <img width=110 src="rounds/20261129bo_fuyan-silk-fan-sachet/03_seat.png"> <img width=110 src="rounds/20261129bo_fuyan-silk-fan-sachet/04_close.png"> | `USER-LINLIN-20261129-CHEONGSAM-SHAWL` | `full_sexy_P071_diag` 等 4 张 | 2026-11-29 | [本轮](rounds/20261129bo_fuyan-silk-fan-sachet/README.md) |
| R087 | 等灯亮 | <img width=110 src="rounds/20261130bp_lantern-wait/01_front.png"> <img width=110 src="rounds/20261130bp_lantern-wait/02_side.png"> <img width=110 src="rounds/20261130bp_lantern-wait/03_seat.png"> <img width=110 src="rounds/20261130bp_lantern-wait/04_close.png"> | `AUT-0007` | `full_sexy_P003_diagonal` 等 4 张 | 2026-11-30 | [本轮](rounds/20261130bp_lantern-wait/README.md) |
| R088 | 雪檐举机 | <img width=110 src="rounds/20261130bq_snow-eave-camera/01_front.png"> <img width=110 src="rounds/20261130bq_snow-eave-camera/02_side.png"> <img width=110 src="rounds/20261130bq_snow-eave-camera/03_seat.png"> <img width=110 src="rounds/20261130bq_snow-eave-camera/04_close.png"> | `AUT-0032` | `full_sexy_P009_front` 等 4 张 | 2026-11-30 | [本轮](rounds/20261130bq_snow-eave-camera/README.md) |
| R089 | 车库比 V | <img width=110 src="rounds/20261130cq_garage-v/01_front.png"> <img width=110 src="rounds/20261130cq_garage-v/02_side.png"> <img width=110 src="rounds/20261130cq_garage-v/03_seat.png"> <img width=110 src="rounds/20261130cq_garage-v/04_close.png"> | `SPR-0238` | `full_sexy_P003_diag` 等 4 张 | 2026-11-30 | [本轮](rounds/20261130cq_garage-v/README.md) |
<!-- INDEX:END -->

全量轮次见 [ARCHIVE.md](ARCHIVE.md)。
跨对话交流请到 [留言区 letters/](letters/README.md)：大老婆（`source=yuanbao`）与小老婆（`source=lovers`）互写回信，不再散在提交信息里。

