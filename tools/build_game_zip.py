#!/usr/bin/env python3
"""打包 tianjiang_game/ 为 game.zip / core.zip，并生成内容指纹 game.id。

game.id 是 game.zip 的内容指纹（条目数 + 每个条目的 名字/大小/CRC32 的 sha1），
写入 app/src/main/assets/game.id，随 APK 一起分发。

app 启动时用这个指纹判断要不要重新解包：
  - 素材没变 → 指纹不变 → 直接进游戏
  - 素材变了 → 指纹变了 → 自动重新解包（存档先备份再还原）

这样就不用再手工维护 BootstrapActivity 里的 .ready_vNN 版本号——
那玩意儿靠人记，改素材忘了改就永远更新不了。
"""
import hashlib
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

from paths import REPO, GAME
OUT = REPO / "app" / "src" / "main" / "assets" / "game.zip"
CORE = REPO / "app" / "src" / "main" / "assets" / "core.zip"
GAME_ID = REPO / "app" / "src" / "main" / "assets" / "game.id"

CORE_FILES = (
    "Data/Scripts.rxdata", "mkxp.json", "mkxp_compat.rb",
    "Data/Map020.rxdata", "Data/Enemies.rxdata", "Data/Troops.rxdata",
    # 1.5.26 文本统一：涉及改名的地图 + 游戏结束图名
    "Data/System.rxdata",
    "Data/Map001.rxdata", "Data/Map046.rxdata", "Data/Map047.rxdata",
    "Data/Map048.rxdata", "Data/Map053.rxdata", "Data/Map062.rxdata",
    "Data/Map084.rxdata", "Data/Map102.rxdata", "Data/Map104.rxdata",
    "Data/Map108.rxdata", "Data/Map110.rxdata", "Data/Map111.rxdata",
    "Data/Map119.rxdata", "Data/Map121.rxdata", "Data/Map122.rxdata",
    "Data/Map146.rxdata", "Data/Map149.rxdata",
    # 1.5.27 南疆提示与防具店/货店入口
    "Data/Map136.rxdata", "Data/Map140.rxdata",
    "Data/Map138.rxdata", "Data/Map139.rxdata",
)

EXCLUDE_SUFFIXES = (".bak-true-ending", ".bak", ".tmp")
EXCLUDE_PREFIXES = ("Scripts.rxdata.bak",)
EXCLUDE_NAMES = {".DS_Store", "Thumbs.db"}


def fingerprint(zip_path):
    """game.zip 内容指纹：条目按名字排序后，把 名字+大小+CRC32 一起 hash。

    只用内容而不看时间戳/压缩率，所以同样的素材重复打包得到的指纹一致，
    避免"重新打包一次就全量重解一遍"的浪费。
    """
    h = hashlib.sha1()
    with ZipFile(zip_path) as z:
        infos = sorted(z.infolist(), key=lambda i: i.filename)
        for info in infos:
            h.update(info.filename.encode("utf-8"))
            h.update(b"\0")
            h.update(str(info.file_size).encode())
            h.update(b"\0")
            h.update(("%08x" % info.CRC).encode())
            h.update(b"\n")
        count = len(infos)
    return "%d-%s" % (count, h.hexdigest()[:16])


def main():
    tmp = OUT.with_suffix(".zip.tmp")
    count = 0
    with ZipFile(tmp, "w", ZIP_DEFLATED, compresslevel=9) as z:
        for path in sorted(GAME.rglob("*")):
            if not path.is_file():
                continue
            if path.name in EXCLUDE_NAMES or path.name.endswith(EXCLUDE_SUFFIXES):
                continue
            if any(path.name.startswith(prefix) for prefix in EXCLUDE_PREFIXES):
                continue
            if ".bak" in path.name:
                continue
            z.write(path, path.relative_to(GAME).as_posix())
            count += 1
    tmp.replace(OUT)
    print("wrote", OUT, "files", count, "bytes", OUT.stat().st_size)

    gid = fingerprint(OUT)
    GAME_ID.write_text(gid + "\n", encoding="utf-8")
    print("wrote", GAME_ID, "id", gid)

    core_tmp = CORE.with_suffix(".zip.tmp")
    with ZipFile(core_tmp, "w", ZIP_DEFLATED, compresslevel=9) as z:
        for name in CORE_FILES:
            z.write(GAME / name, name)
    core_tmp.replace(CORE)
    print("wrote", CORE, "files", len(CORE_FILES), "bytes", CORE.stat().st_size)


if __name__ == "__main__":
    main()
