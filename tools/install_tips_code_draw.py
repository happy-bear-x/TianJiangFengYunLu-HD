#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""提示框改为纯代码绘制（不再依赖图片背景）。

1. [提示] Graphics.tips：保持半透明黑底 + 红字，但
   - 水平居中按画布宽度（Graphics.width）算，宽屏 853 下不再偏左
   - 宽度按文字实测宽度自适应（最小 224），长提示不会被裁
   - 加 1px 浅色细边
2. [转盘式抽奖游戏] Prize_Message / Prize_Gold：原来的
   Pictures/提示信息背景 (1000x128) / 金钱窗口背景 (300x64) 是 2x 图片，
   而 draw_text 坐标还是 1x 的，文字位置已经错位；改为用 TJBarGradient
   按 500x64 / 150x32 逻辑尺寸代码绘制圆角渐变条。

可重复执行（idempotent）。
"""
import shutil
import zlib

from rubymarshal.reader import loads
from rubymarshal.writer import writes

from paths import GAME

SCRIPTS = GAME / "Data" / "Scripts.rxdata"

TIPS_RB = r'''#==============================================================================
# ■ Graphics（提示条：纯代码绘制，宽屏自适应）
#------------------------------------------------------------------------------
# 原版图片提示框（Pictures/提示.png、提示1~3.png）已弃用；
# 半透明提示条完全由 Bitmap#fill_rect + draw_text 绘制，不依赖图片素材。
#------------------------------------------------------------------------------
class << Graphics
  Tips_width      = 224
  Tips_height     =  32
  Tips_ShowTime   =  60
  Tips_Color      = Color.new(0, 0, 0, 100)
  Tips_Border     = Color.new(255, 255, 255, 60)

  # 提示文本（x/y 传 0 时按当前画布自动居中）
  def tips(text, x = 0, y = 0, color = Color.new(327, 100, 89))
    text = text.to_s
    w = tips_width_for(text)
    y = (480 - Tips_height) / 2 if y == 0
    x = (Graphics.width - w) / 2 if x == 0
    tips_create_bitmap(x, y, w)
    tips_draw_text(text, color)
    @tips_sprite.opacity = 255
    @tips_time = Tips_ShowTime
  end

  # 按文字实际宽度算条宽（最小 224）
  def tips_width_for(text)
    if @tips_measure.nil? or @tips_measure.disposed?
      @tips_measure = Bitmap.new(8, 8)
    end
    @tips_measure.font.size = 25
    cw = @tips_measure.text_size(text).width
    w = cw + 48
    w < Tips_width ? Tips_width : w
  end

  # 画底条 + 细边 + 文本
  def tips_draw_text(text, color)
    bw = @tips_bitmap.width
    @tips_bitmap.fill_rect(0, 0, bw, Tips_height, Tips_Color)
    @tips_bitmap.fill_rect(0, 0, bw, 1, Tips_Border)
    @tips_bitmap.fill_rect(0, Tips_height - 1, bw, 1, Tips_Border)
    @tips_bitmap.fill_rect(0, 0, 1, Tips_height, Tips_Border)
    @tips_bitmap.fill_rect(bw - 1, 0, 1, Tips_height, Tips_Border)
    @tips_bitmap.font.size = 25
    @tips_bitmap.font.color = color
    @tips_bitmap.draw_text(0, 0, bw, Tips_height, text, 1)
  end

  # 创建/更新精灵位图（宽度变化时重建）
  def tips_create_bitmap(x, y, w = Tips_width)
    if @tips_sprite.nil? or @tips_sprite.disposed?
      @tips_sprite = Sprite.new
      @tips_sprite.z = 9999
    end
    if @tips_bitmap.nil? or @tips_bitmap.disposed? or @tips_bitmap.width != w
      @tips_bitmap.dispose if @tips_bitmap and not @tips_bitmap.disposed?
      @tips_bitmap = Bitmap.new(w, Tips_height)
      @tips_sprite.bitmap = @tips_bitmap
    end
    @tips_sprite.x, @tips_sprite.y = x, y
  end

  alias tips_update update
  def update
    tips_update
    unless @tips_sprite.nil? or @tips_sprite.disposed?
      if @tips_time and @tips_time > 0
        @tips_sprite.opacity -= 8 if @tips_time <= 35
        @tips_time -= 1
      end
    end
  end
end

#==============================================================================
# ■ TJBarGradient：圆角横向渐变条（替代 提示信息背景/金钱窗口背景 图片）
#------------------------------------------------------------------------------
module TJBarGradient
  def self.make(w, h, c0, c1, radius, alpha)
    bmp = Bitmap.new(w, h)
    mid = h / 2.0
    seg = 32
    h.times do |y|
      ady = (y + 0.5 - mid).abs
      next if ady > mid - 0.5
      inset = 0.0
      if ady > mid - radius
        d = ady - (mid - radius)
        inset = radius - Math.sqrt([radius * radius - d * d, 0.0].max)
      end
      x0 = inset.ceil
      x1 = w - inset.ceil
      next if x1 <= x0
      seg.times do |i|
        xa = x0 + (x1 - x0) * i / seg
        xb = x0 + (x1 - x0) * (i + 1) / seg
        next if xb <= xa
        f = (i + 0.5) / seg
        col = Color.new((c0[0] + (c1[0] - c0[0]) * f).round,
                        (c0[1] + (c1[1] - c0[1]) * f).round,
                        (c0[2] + (c1[2] - c0[2]) * f).round,
                        alpha)
        bmp.fill_rect(xa, y, xb - xa, 1, col)
      end
    end
    bmp
  end
end
'''

REPL = [
    (
        '    self.bitmap = Bitmap.new("Graphics/Pictures/金钱窗口背景")',
        '    self.bitmap = TJBarGradient.make(150, 32, [0, 112, 190], [0, 204, 220], 10, 170)',
    ),
    (
        '    self.bitmap = Bitmap.new("Graphics/Pictures/提示信息背景")',
        '    self.bitmap = TJBarGradient.make(500, 64, [40, 150, 130], [90, 205, 165], 16, 180)',
    ),
]


def _name(e):
    n = e[1]
    return n.decode("utf-8", "replace") if isinstance(n, bytes) else str(getattr(n, "text", n))


def _code(e):
    return zlib.decompress(e[2]).decode("utf-8", "replace")


def main():
    raw = SCRIPTS.read_bytes()
    data = loads(raw)

    # ---- 1) Graphics.tips 脚本（名字叫「提示」、含 class << Graphics 的那条） ----
    tips_idx = [i for i, e in enumerate(data)
                if _name(e) == "提示" and "class << Graphics" in _code(e)]
    assert len(tips_idx) == 1, f"tips script: expected 1, got {tips_idx}"
    e = data[tips_idx[0]]
    e[2] = zlib.compress(TIPS_RB.encode("utf-8"), 9)
    print(f"  [提示] index {tips_idx[0]} replaced ({len(TIPS_RB)} chars)")

    # ---- 2) 转盘脚本：两个图片背景 -> TJBarGradient ----
    spin_idx = [i for i, e in enumerate(data) if "转盘式抽奖游戏" in _name(e)]
    assert len(spin_idx) == 1, f"spin script: expected 1, got {spin_idx}"
    e = data[spin_idx[0]]
    code = _code(e)
    for old, new in REPL:
        assert old in code, f"missing target: {old}"
        code = code.replace(old, new, 1)
    e[2] = zlib.compress(code.encode("utf-8"), 9)
    print(f"  [转盘式抽奖游戏] index {spin_idx[0]}: 2 bitmap backgrounds replaced")

    out = writes(data)

    # ---- verify ----
    chk = loads(out)
    t = _code(chk[tips_idx[0]])
    for anchor in ("def tips(", "tips_width_for", "Graphics.width - w", "Tips_Border",
                   "module TJBarGradient"):
        assert anchor in t, "missing anchor: " + anchor
    s = _code(chk[spin_idx[0]])
    assert 'Graphics/Pictures/金钱窗口背景' not in s
    assert 'Graphics/Pictures/提示信息背景' not in s
    assert s.count("TJBarGradient.make(") == 2
    print("  verify ok")

    backup = SCRIPTS.with_suffix(".rxdata.bak-tips")
    if not backup.exists():
        shutil.copy2(SCRIPTS, backup)
    SCRIPTS.write_bytes(out)
    print("written:", SCRIPTS)


if __name__ == "__main__":
    main()
