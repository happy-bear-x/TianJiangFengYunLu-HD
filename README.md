# 天降风云录16-10 高清重制版（Android）

> 基于 [mkxp-z](https://github.com/mkxp-z/mkxp-z) 的 RPG Maker XP Android 运行壳。
> 本仓库是**高清重制版**的独立仓库，使用独立包名 `com.tianjiang.fengyun.hd`，可与原版并存安装、公共存档目录互通。
> 原版移植仓库：[happy-bear-x/TianJiangFengYunLu](https://github.com/happy-bear-x/TianJiangFengYunLu)

**仓库：** <https://github.com/happy-bear-x/TianJiangFengYunLu-HD>

---

## 简介

《天降风云录16-10》是 2006 年前后用 RPG Maker XP 制作的武侠 RPG：平安镇出身的陆孤梵，
一路行侠仗义、结识同伴，走完一段带着市井烟火气的江湖故事。

这个仓库把它搬到了 Android 上：原版只能坐在 Windows 前玩，现在手机装个 APK 就能重温，
并且**按现代手游的习惯重做了操作与画面**——不是简单套个模拟器，而是从引擎渲染层和输入层动手。

当前构建：**1.6.5（versionCode 55）**，支持 Android 6.0（API 23）及以上，ARM64（`arm64-v8a`）。

### 这一版做了什么

**高清重制（本仓库核心）**

- **2× 高清素材**：`hdScale=2` 渲染 + `hdSharpen` 轻锐化（默认 0.3），消除 1.5× 非整数缩放的锯齿；
- **AI 重绘**：52 张角色行走图（30 张主要角色：道玄长须、水月大师、方丈、盗贼、老板等；
  22 张高频 NPC：苍松、店小二、老人、道士、渡善、回魂大祭司等）、27 张敌方 Boss 战斗立绘
  （道伊、兽神、神龙、赵梦雪、余师兄等，战斗场景睁眼临战）、场景建筑图块（7 类商铺、6 座大殿、
  牌坊门楼等）、Pictures 15 张、Windowskins 2 张；
- **开场动画重制**：182 帧 2× 超分重做（龙群段去除多余主角，只留一只龙抓捕主角）；
- **主线任务指引**：左上角常驻当前目标，点提示条展开详情；右上角可收起为左上角半透明小图标（抽屉式），
  菜单「游戏帮助 → 主线任务」可开关主界面提示；覆盖主线全程、五行阵机关与两条番外线；
- **自动存档**：独立于 5 个手动档的 5 份轮换自动档，进新地图或有实际进展才落盘，不覆盖手动存档；
- **速度优化**：菜单与子界面复用地图共享的 HD 图块缓存，打开菜单 2.3s → 0.6s、进出房间 1.76s → 0.11s；
- **体验增强**：物理手柄、触屏跟手摇杆、斜向走位、战斗站位/技能窗遮挡修复等。

**画面**

- 画布由 4:3（640×480）扩展为 **16:9（853×480）**，1280×720 / 1920×1080 屏幕等比放大
  1.5× / 2.25×，**不留黑边、不横向拉伸变形、不重复图块**；
- 地图横向可视范围从 20 格提升到 **26.7 格**，瓦片渲染同步扩展；
- 镜头在地图边界前停止移动，初始位置也会钳制，不会露出地图外的空白；
- 标题菜单居中，开场 / 结局动画原有的 161px 黑边修正；
- 属性、物品、技能、商店、穿戴等「整屏背景 + 固定槽位」的界面，文字重新对齐回原设计的色块。

**操作**

- 左下角**浮动摇杆**：落指即生成，摇杆帽跟手，支持 8 方向，包含**真正的斜向行走**；
  贴墙斜走时自动沿墙滑行（上有房子拖歪成右上 → 向右走），不会因为一点偏移就原地卡死；
- **界面上可以直接点**：点菜单项即选中并确认，对话框点击推进；
- **点窗口外面 = 返回**，符合现在的手游习惯；
- 地图**左上角隐藏热区**可呼出菜单（等价于屏幕上的「返回」），不占画面；
- 右下角保留「选中 / 返回」两个按钮，物理手柄与键盘通路也一并保留。

---

## 截图

| 标题画面 | 平安镇（主线任务指引） |
| --- | --- |
| ![](docs/screenshots/01-title.png) | ![](docs/screenshots/02-world.png) |

| 主菜单 | 属性（状态） |
| --- | --- |
| ![](docs/screenshots/03-menu.png) | ![](docs/screenshots/04-status.png) |

| 主线任务详情 | 读取进度（含 5 份轮换自动档） |
| --- | --- |
| ![](docs/screenshots/05-quest.png) | ![](docs/screenshots/06-save.png) |

> 截图为 1280×720 实机画面，左下角淡圈是摇杆的待机提示，左上是隐藏菜单热区（不可见）。
> 左上角的「主线 · 第一章 平安镇」是主线任务提示条，点提示条展开详情（见第三行左图）。

---

## 触屏操作一览

| 操作 | 效果 |
| --- | --- |
| 左下半区按下并拖动 | 唤出浮动摇杆，8 方向移动，斜向为真正的斜走 |
| 点击菜单项 / 列表项 | 选中该项并确认，等价于「选中」按钮 |
| 点击对话框 | 推进对话 |
| 点击窗口外面 | 返回上一层（地图、战斗、标题画面除外） |
| 点击地图左上角 | 呼出主菜单 |
| 右下「选中」/「返回」 | 确认 / 取消，同时兼容物理手柄与键盘 |

已知限制：地图上「点哪走哪」需要寻路，本版未实现；转盘抽奖等自定义排版界面
尚未逐个适配点击命中，仍可用摇杆操作。

---

## 目录结构

```text
TianJiangFengYunLu-HD/
├── app/                    Android 应用模块
│   ├── src/main/java/      Android 壳、mkxp-z 接入与触屏输入层
│   ├── src/main/res/       资源与布局
│   ├── src/main/assets/    core.zip（热更新包）
│   └── build.gradle
├── tianjiang_game/         游戏本体数据（Data/Graphics/Audio/Fonts）
├── app/src/main/jniLibs/   ARM64 原生库
├── tools/                  构建、安装与数据脚本
├── docs/screenshots/       README 截图
├── gradle/                 Gradle Wrapper
├── gradlew / gradlew.bat
├── settings.gradle
└── README.md
```

游戏数据已在 `tianjiang_game/` 中，可直接修改：

```text
tianjiang_game/
├── Data/       地图、数据库、脚本
├── Graphics/   角色、战斗图、图块、图片
├── Audio/      BGM、BGS、ME、SE
├── Fonts/      游戏字体
├── Game.ini
├── mkxp.json
└── mkxp_compat.rb
```

ARM64 原生库已放在：

```text
app/src/main/jniLibs/arm64-v8a/
```

`app/src/main/assets/game.zip` 由 `tianjiang_game/` 通过脚本生成，不提交到 Git。

---

## 构建

### 环境

- JDK 17
- Android SDK（compileSdk 36、build-tools 36.0.0）
- 仓库自带 Gradle Wrapper

### 步骤

1. 生成游戏数据包（仓库已带 `tianjiang_game/`）：

   ```bash
   python3 tools/build_game_zip.py
   ```

   会在 `app/src/main/assets/` 下生成 `game.zip` 和 `core.zip`。

2. 原生库已在 `app/src/main/jniLibs/` 中，无需额外准备。

3. 写入 `local.properties`：

   ```properties
   sdk.dir=/path/to/android-sdk
   ```

4. 构建：

   ```bash
   ./gradlew clean assembleDebug
   ```

5. 产物：

   ```text
   app/build/outputs/apk/debug/app-debug.apk
   ```

> **构建请务必带 `clean`**：`app/src/main/assets/game.zip` 是脚本直接改写的
> （该文件在 `.gitignore` 里），AGP 的增量打包会在旧副本后面再追加一份，
> 结果是 APK 里多出一段不被索引的死数据。实测同一份素材，增量构建出来
> 174 MB，`clean` 之后是 100 MB，功能完全一样——纯属浪费。
> Release 工作流用的就是 `clean assembleDebug`，所以线上包一直是干净的。

> 仅支持 ARM64（`arm64-v8a`）。

### 生成 game.zip / core.zip

`tools/build_game_zip.py` 会同时生成三个文件：

- `app/src/main/assets/game.zip`
- `app/src/main/assets/core.zip`
- `app/src/main/assets/game.id` —— `game.zip` 的**内容指纹**（条目数 + 每个条目的名字/大小/CRC32 的 sha1）

仓库内已包含 `tianjiang_game/`；修改 Data、Graphics、Audio 或 Fonts 后运行：

```bash
python3 tools/build_game_zip.py
```

脚本会重新生成 `game.zip`，并把热更新文件重新打包为 `core.zip`。

> **`game.id` 不要手改，也不要漏跑脚本。** 应用启动时拿它跟
> `files/game/.ready` 里存的指纹比对：
>
> - 指纹一致 → 素材没变 → 直接进游戏（只刷 `core.zip` 的 28 个文件，约 20ms）
> - 指纹不一致 → 素材变了 → 自动重新解包 1553 个文件（存档先备份再还原）
>
> 以前这里是个手写常量 `.ready_v30`，改素材必须人工跟着改版本号。
> 以前靠手写常量，改了素材忘改版本号就会导致新素材打进 APK 了、玩家设备上还是旧的。
> 现在交给脚本算，改素材不可能忘。
>
> 指纹只看内容（名字+大小+CRC32），不看时间戳和压缩率，所以同样的素材
> 重复打包指纹不变，不会出现「重新构建一次就全量重解一遍」的浪费。

---

## core.zip 热更新

- 应用启动时检查 `core.zip`，只刷新小型脚本/数据文件；
- 已解包且素材未变时使用 `files/game/.ready` 指纹标记，不需要重新解包 120MB；
- 当前 `core.zip` 包含 28 个文件，包括脚本、配置、系统数据和相关地图。

> 老版本留下的空 `.ready_vNN` 标记会被新代码忽略（找不到 `.ready` → 走一次解包），
> 升级后第一次启动会自动重新解包并把新素材推下去。这是一次性的，之后恢复正常。

---

## 兼容性

- `applicationId`：`com.tianjiang.fengyun.hd`（高清重制版独立包名，可与原版 `com.tianjiang.fengyun` 并存）
- 仅支持 ARM64：`arm64-v8a`
- 使用原 debug 签名，可覆盖旧测试包；正式分发请自行配置签名
- 更新保留 `Save*.rxdata`，升级前建议手动备份存档
- 需要 Android 6.0（API 23）及以上

---

## 自动发布

推送 `v*` 标签会触发 GitHub Actions：

- 构建 `assembleDebug`；
- 自动创建/更新对应 Release；
- 上传 APK 作为 Release 附件。

工作流文件：`.github/workflows/release.yml`。

## 下载

APK 见本仓库的 **Releases** 页面：

<https://github.com/happy-bear-x/TianJiangFengYunLu-HD/releases/latest>

| 文件 | 说明 |
|---|---|
| `TianJiangFengYun-<版本>-optimized.apk` | **高清重制版**（包名 `com.tianjiang.fengyun.hd`）。2× 高清画质、AI 重绘素材、主线任务提示、5 份轮换自动存档与速度优化。 |

原版移植包（包名 `com.tianjiang.fengyun`）请到原版仓库下载：
<https://github.com/happy-bear-x/TianJiangFengYunLu/releases/latest>。
两版包名不同，**可以同时安装**，公共存档目录互通。

---

## 免责声明

本项目用于 Android 移植、兼容性研究和学习交流，仓库内包含游戏数据以便修改和二次开发。  
《天降风云录16-10》的原始游戏数据、图片、音频、字体及其他素材版权归原作者及相应权利方所有；如果你不是权利人，请仅用于学习研究，不要用于商业分发。若权利人提出异议，请删除对应素材。

---

**仓库：** <https://github.com/happy-bear-x/TianJiangFengYunLu-HD>
