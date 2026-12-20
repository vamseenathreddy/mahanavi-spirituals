"""Slide renderer for viewer-request Shorts (content/request_shorts.py).

One 1080x1920 still per slide on a twilight indigo-violet background with an ember glow, a colour no
scheduled Short uses, so a request Short is recognisable at a glance. All text stays inside the same
no-overlap safe zone as every other card (x 150-930, y 230-1385): clear of Shorts' search/menu icons at
the top, the Like/Comment buttons on the right and the title/channel row at the bottom. The channel
handle is baked into the background behind the text, like every other card.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

from mahanavi.config import Settings
from mahanavi.content.request_shorts import RequestShort, Slide
from mahanavi.images.fonts import FontManager
from mahanavi.video.watermark import bake_watermark

W, H = 1080, 1920
SAFE_L, SAFE_R, SAFE_TOP, SAFE_BOTTOM = 150, 930, 230, 1385
TEXT_W = SAFE_R - SAFE_L


def _is_subscribe(text: str) -> bool:
    return any(w in text for w in ("సబ్‌స్క్రైబ్", "सब्सक्राइब"))
# 2026-10-17: only pure white and gold; the old cream and grey-lilac were hard to read on phones.
GOLD, CREAM, SOFT = (240, 196, 92), (255, 255, 255), (255, 255, 255)
BENEFITS_HEADING = {"te": "మంత్ర జపం వల్ల లాభాలు", "hi": "मंत्र जाप के लाभ"}
STACK_TOP, STACK_H = 560, 700   # mantra / transliteration / meaning band (ends well above the footer tag at 1318)
ENGINE_FONTS = Path(__file__).resolve().parents[3] / "channels" / "engine" / "assets" / "fonts"


PHOTO_DROP = 330  # px the deity photo is moved down so the face clears the mantra text
Box = tuple[int, int, int, int]


@dataclass
class RenderedSlide:
    path: Path
    boxes: list[Box] = field(default_factory=list)  # every drawn text line, for tests


class RequestCardRenderer:
    def __init__(self, settings: Settings) -> None:
        self._fonts = FontManager(settings.telugu_font_path)
        self._probe = ImageDraw.Draw(Image.new("RGB", (4, 4)))
        self._assets_dir = settings.assets_dir

    # ---- helpers -----------------------------------------------------------------------------
    lang = "te"

    def _font(self, size: int) -> ImageFont.FreeTypeFont:
        if self.lang == "hi":  # Devanagari: Hind (Telugu font has no Devanagari glyphs)
            return ImageFont.truetype(str(ENGINE_FONTS / "Hind-Bold.ttf"), size, layout_engine=ImageFont.Layout.RAQM)
        return self._fonts.get_font(size=size, weight="Regular")

    def _greedy(self, para: str, font: ImageFont.FreeTypeFont, max_w: float) -> list[str]:
        lines: list[str] = []
        cur = ""
        for word in para.split():
            test = f"{cur} {word}".strip()
            if cur and self._probe.textlength(test, font=font) > max_w:
                lines.append(cur)
                cur = word
            else:
                cur = test
        if cur:
            lines.append(cur)
        return lines

    def _wrap(self, text: str, font: ImageFont.FreeTypeFont) -> list[str]:
        """Wrap to TEXT_W, then narrow the width as far as the line count allows so the lines come out
        balanced (no one-word last line). "\n" always starts a new line (verse lines stay apart)."""
        lines: list[str] = []
        for para in text.split("\n"):
            first = self._greedy(para, font, TEXT_W)
            width = TEXT_W
            while width > 200:
                trial = self._greedy(para, font, width - 12)
                if len(trial) != len(first):
                    break
                width -= 12
            lines += self._greedy(para, font, width)
        return lines

    def _fit(self, text: str, start: int, floor: int, max_h: int,
             spacing: float = 1.4) -> tuple[list[str], ImageFont.FreeTypeFont, int]:
        """Largest font size in [floor, start] at which the wrapped text fits TEXT_W x max_h."""
        size = start
        while True:
            font = self._font(size)
            lines = self._wrap(text, font)
            height = len(lines) * int(size * spacing)
            if (height <= max_h and all(self._probe.textlength(ln, font=font) <= TEXT_W for ln in lines)) or size <= floor:
                return lines, font, int(size * spacing)
            size -= 2

    def _sectioned(self, layer, boxes, points: list[str]) -> None:
        """Do / don't card: the first lines (before any "##") are the name and why; each "## heading" starts a side
        (e.g. చేయవలసినవి / చేయకూడనివి) and the lines under it are its items. Everything sized to stay above the Shorts UI."""
        head_i = next(i for i, pt in enumerate(points) if pt.startswith("##"))
        intro, rest = points[:head_i], points[head_i:]
        top, bottom = 470, 1500                  # the whole band between the heading and the Shorts UI (was 520-1290: text came out small)
        budget = bottom - top
        cap = 96                                  # start big and shrink only until it fits, so the free space is used
        sp = 1.25
        while True:
            fits = [("intro", self._fit(t, cap + 6, 34, 230, sp)) for t in intro]
            fits += [(("head", self._fit(t[2:].strip(), cap + 6, 38, 120, sp)) if t.startswith("##")
                      else ("item", self._fit(t, cap - 6, 34, 170, sp))) for t in rest]
            gap_item, gap_head = 14, 40
            total = sum(len(f[0]) * f[2] for _, f in fits)
            total += sum(gap_head if kind == "head" else gap_item for kind, _ in fits[:-1])
            if total <= budget or cap <= 40:
                break
            cap -= 2
        y = top + max(0, (budget - total) // 2)
        for i, (kind, (lines, font, lh)) in enumerate(fits):
            colour = GOLD if kind == "head" else CREAM
            y = self._block(layer, boxes, lines, font, lh, y, colour)
            if i < len(fits) - 1:
                nxt = fits[i + 1][0]
                if nxt == "head" or (kind == "intro" and nxt == "intro"):
                    self._ornament(layer, y + gap_head // 2)
                    y += gap_head
                else:
                    y += gap_item

    def _photo_background(self, spec: RequestShort) -> Image.Image | None:
        """Deity photo, cover-fit and dimmed (darker behind the text band) so the text stays readable.
        None if the file is missing/unreadable, so the plain gradient is used instead."""
        path = self._assets_dir / "images" / spec.bg_image
        try:
            with Image.open(path) as raw:
                src = raw.convert("RGB")
        except OSError:
            return None
        # Soft blurred copy fills the frame; the sharp photo sits LOWER than centre so the deity's face falls
        # below the mantra text instead of behind it (the stack above ends around y 1100).
        base = ImageOps.fit(src, (W, H), method=Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(28))
        sharp = ImageOps.fit(src, (W, H), method=Image.Resampling.LANCZOS).filter(
            ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
        drop = PHOTO_DROP
        mask = Image.new("L", (W, H), 0)
        md = ImageDraw.Draw(mask)
        for y in range(H - drop):  # fade the photo's top edge into the blurred fill
            md.line((0, y + drop, W, y + drop), fill=min(255, int(255 * y / 160)))
        base.paste(sharp.crop((0, 0, W, H - drop)).transform((W, H), Image.Transform.AFFINE, (1, 0, 0, 0, 1, -drop)), (0, 0), mask)
        im = base
        shade = Image.new("L", (W, H), 0)
        sd = ImageDraw.Draw(shade)
        for y in range(H):  # darker behind the whole text stack (y 150-1520, it now runs down to the footer), lighter below
            t = min(1.0, y / 220, max(0.0, (1760 - y) / 240))
            sd.line((0, y, W, y), fill=int((50 + 85 * max(0.0, t)) if spec.uniform_text else (70 + 125 * max(0.0, t))))
        im = Image.composite(Image.new("RGB", (W, H), (10, 4, 4)), im, shade)
        d = ImageDraw.Draw(im)
        if getattr(self, "_frame", True):
            d.rectangle((30, 30, W - 30, H - 30), outline=GOLD, width=4)
            d.rectangle((42, 42, W - 42, H - 42), outline=GOLD, width=2)
        return bake_watermark(im.convert("RGBA"), handle=spec.watermark).convert("RGB")

    def _background(self, spec: RequestShort) -> Image.Image:
        if spec.bg_image:
            photo = self._photo_background(spec)
            if photo is not None:
                return photo
        top, mid, bot = spec.bg_top, spec.bg_mid, spec.bg_bottom
        im = Image.new("RGB", (W, H))
        px = ImageDraw.Draw(im)
        for y in range(H):
            t = y / (H - 1)
            a, b, u = (top, mid, t / 0.55) if t < 0.55 else (mid, bot, (t - 0.55) / 0.45)
            px.line((0, y, W, y), fill=tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3)))
        glow = Image.new("L", (W, H), 0)
        ImageDraw.Draw(glow).ellipse((W // 2 - 460, 620, W // 2 + 460, 1340), fill=64)
        glow = glow.filter(ImageFilter.GaussianBlur(170))
        im = Image.composite(Image.new("RGB", (W, H), spec.glow), im, glow)
        d = ImageDraw.Draw(im)
        if getattr(self, "_frame", True):
            d.rectangle((30, 30, W - 30, H - 30), outline=GOLD, width=4)
            d.rectangle((42, 42, W - 42, H - 42), outline=GOLD, width=2)
        return bake_watermark(im.convert("RGBA"), handle=spec.watermark).convert("RGB")

    # ---- drawing -----------------------------------------------------------------------------
    def _line(self, layer: Image.Image, boxes: list[Box], text: str, font: ImageFont.FreeTypeFont, y: int,
              color: tuple[int, ...]) -> None:
        d = ImageDraw.Draw(layer)
        x = (W - d.textlength(text, font=font)) / 2
        d.text((x + 3, y + 3), text, font=font, fill=(0, 0, 0, 150))
        d.text((x, y), text, font=font, fill=color)
        b = d.textbbox((x, y), text, font=font)
        boxes.append((int(b[0]), int(b[1]), int(b[2]), int(b[3])))

    def _block(self, layer: Image.Image, boxes: list[Box], lines: list[str], font: ImageFont.FreeTypeFont,
               lh: int, y: int, color: tuple[int, ...]) -> int:
        for ln in lines:
            self._line(layer, boxes, ln, font, y, color)
            y += lh
        return y

    def _dots(self, layer: Image.Image, active: int, total: int, y: int) -> None:
        d = ImageDraw.Draw(layer)
        gap, r = 44, 9
        x0 = (W - (total - 1) * gap) // 2
        for i in range(total):
            cx = x0 + i * gap
            box = (cx - r, y - r, cx + r, y + r)
            d.ellipse(box, fill=GOLD) if i == active else d.ellipse(box, outline=GOLD, width=3)

    def _ornament(self, layer: Image.Image, y: int) -> None:
        d = ImageDraw.Draw(layer)
        d.line((W // 2 - 190, y, W // 2 - 26, y), fill=GOLD, width=3)
        d.line((W // 2 + 26, y, W // 2 + 190, y), fill=GOLD, width=3)
        d.polygon([(W // 2, y - 13), (W // 2 + 13, y), (W // 2, y + 13), (W // 2 - 13, y)], fill=GOLD)

    def _benefit_lines(self, layer: Image.Image, boxes: list[Box], items: list[str], top: int, bottom: int) -> None:
        """All lines at ONE size, as big as fits between top and bottom (wrapping, never overlapping)."""
        gap = 16
        size = 54
        while True:
            font = self._font(size)
            lh = int(size * 1.3)
            wrapped = [self._wrap(it, font) for it in items]
            total = sum(len(w) * lh for w in wrapped) + gap * (len(items) - 1)
            if total <= bottom - top or size <= 30:
                break
            size -= 2
        y = top
        for i, lines in enumerate(wrapped):
            y = self._block(layer, boxes, lines, font, lh, y, CREAM if i % 2 == 0 else SOFT) + gap

    def render(self, spec: RequestShort, index: int, out: Path) -> RenderedSlide:
        self.lang = spec.lang
        slide: Slide = spec.slides[index]
        boxes: list[Box] = []
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))

        if slide.kind == "intro":
            self._line(layer, boxes, slide.label, self._font(52), 470, GOLD)
            lines, font, lh = self._fit(slide.text, 120, 70, 420, 1.3)
            y = self._block(layer, boxes, lines, font, lh, 600, CREAM)
            self._ornament(layer, y + 40)
            lines, font, lh = self._fit(slide.translit, 52, 34, 170)
            y = self._block(layer, boxes, lines, font, lh, y + 90, SOFT)
            lines, font, lh = self._fit(slide.meaning, 60, 30, 130)
            self._block(layer, boxes, lines, font, lh, y + 40, GOLD)
        elif slide.kind == "mantra":
            mantra_idx = sum(1 for x in spec.slides[:index] if x.kind == "mantra")
            total = sum(1 for x in spec.slides if x.kind == "mantra")
            compact = bool(slide.benefits)  # benefits card: tighter top so six big lines fit above the footer
            dy = -90 if (compact and _is_subscribe(spec.tag_footer)) else 0  # use the empty top band so the footer clears the Shorts channel row
            if spec.header and not compact:  # the benefits card drops the date line (date stays in title + description)
                if self._probe.textlength(spec.header, font=self._font(40)) <= TEXT_W:
                    self._line(layer, boxes, spec.header, self._font(40), 262, SOFT)
                else:  # long header (festival name): wrap onto two lines instead of overflowing the safe zone
                    lines, font, lh = self._fit(spec.header, 38, 26, 90)
                    self._block(layer, boxes, lines, font, lh, 250, SOFT)
            if total > 1:
                self._dots(layer, mantra_idx, total, 345)
            lines, font, lh = self._fit(slide.label, 70 if compact else 76, 50 if compact else 52, 110)
            self._block(layer, boxes, lines, font, lh, (240 + dy) if compact else 420, GOLD)
            # Fit the three blocks into the band between the heading and the footer tag: shrink the mantra a
            # little at a time until the whole stack fits, so a long verse never crowds the footer.
            stack_top, stack_h = (330 + dy, 320) if compact else (STACK_TOP, STACK_H)
            budget = 240 if compact else 430
            while True:
                m_lines, m_font, m_lh = self._fit(slide.text, 80 if compact else 92, 44, budget)
                t_lines, t_font, t_lh = self._fit(slide.translit, 42, 28, 190, 1.35)
                n_lines, n_font, n_lh = self._fit(slide.meaning, 44, 30, 150)
                heights = (len(m_lines) * m_lh, 60, len(t_lines) * t_lh, 40, len(n_lines) * n_lh)
                if sum(heights) <= stack_h or budget <= 200:
                    break
                budget -= 30
            y = stack_top + max(0, (stack_h - sum(heights)) // 2)
            y = self._block(layer, boxes, m_lines, m_font, m_lh, y, CREAM)
            self._ornament(layer, y + 30)
            y = self._block(layer, boxes, t_lines, t_font, t_lh, y + 60, SOFT)
            y = self._block(layer, boxes, n_lines, n_font, n_lh, y + 40, GOLD)
            if compact:
                self._ornament(layer, y + 30)
                head = BENEFITS_HEADING["hi" if spec.lang == "hi" else "te"]
                h_lines, h_font, h_lh = self._fit(head, 54, 40, 90)
                y = self._block(layer, boxes, h_lines, h_font, h_lh, y + 50, GOLD)
                self._benefit_lines(layer, boxes, list(slide.benefits), y + 18, (1215 + dy) if _is_subscribe(spec.tag_footer) else 1290)
            if spec.tag_footer and _is_subscribe(spec.tag_footer):
                # the subscribe reminder: big, bold gold, two lines, in the free band above the Shorts caption
                sub_y = max(1232 + dy, max((bx[3] for bx in boxes), default=0) + 14) if spec.playlist_line else 1232 + dy
                if spec.playlist_line:  # "all such mantras are in the description playlists", before the subscribe ask
                    pl_y = sub_y
                    for ln in spec.playlist_line.split("\n"):
                        pl_lines, pl_font, pl_lh = self._fit(ln, 46, 30, 70)
                        pl_y = self._block(layer, boxes, pl_lines, pl_font, pl_lh, pl_y, GOLD)
                    sub_y = pl_y + 24
                lines, font, lh = self._fit(spec.tag_footer, 60, 34, 150, 1.3)
                self._block(layer, boxes, lines, font, lh, sub_y, GOLD if not spec.playlist_line else CREAM)
            elif spec.tag_footer:
                lines, font, lh = self._fit(spec.tag_footer, 38, 24, 60)
                self._block(layer, boxes, lines, font, lh, 1318, SOFT)
        elif slide.kind == "points":
            uniform = spec.uniform_text
            points = slide.text.split("\n")
            big = len(points) > 10            # a full-month list: tighter gaps and a taller block (still above the Shorts UI)
            roomy = spec.bigger_list and not uniform and not big      # few lines: spend the free height on bigger text
            if spec.header and not uniform and not big and not roomy:      # a full-month list already has the month in its heading
                self._line(layer, boxes, spec.header, self._font(40), 262, SOFT)
            if not uniform:
                if roomy:       # owner 2026-12-20: one big headline only (the month is in it), no second small month line
                    self._line(layer, boxes, slide.label, self._font(80), 310, GOLD)
                else:
                    self._line(layer, boxes, slide.label, self._font(72), 300 if big else 360, GOLD)
            if any(pt.startswith("##") for pt in points):   # a do / don't card: two headed sides, items under each heading
                self._sectioned(layer, boxes, points)
                points = []
            gap = 18 if big else (46 if uniform else (50 if roomy else 70))
            top = 290 if uniform else (410 if big else (440 if roomy else 520))
            budget = (1500 if big else 1390 if roomy else (1590 if uniform else 1290)) - top
            per = budget // max(len(points), 1) - gap
            blocks = []
            size_cap = 110 if uniform else (80 if big else (84 if roomy else 62))
            while points:
                blocks = [self._fit(pt, size_cap, 30, max(per, 80)) for pt in points]
                if uniform:   # one size for every line (the smallest any line needed); the last line (the moral) 30% bigger
                    size_cap = min(b[1].size for b in blocks[:-1] or blocks)
                    blocks = [self._fit(pt, size_cap, 30, 10_000) for pt in points[:-1]]
                    blocks.append(self._fit(points[-1], int(size_cap * 1.3), 30, 10_000))
                total = sum(len(b[0]) * b[2] for b in blocks) + gap * (len(points) - 1)
                if total <= budget or size_cap <= 34:
                    break
                size_cap -= 4
            y = top + (max(0, (budget - total) // 2) if points else 0)
            for i, (lines, font, lh) in enumerate(blocks):
                y = self._block(layer, boxes, lines, font, lh, y,
                                (GOLD if i in (0, len(blocks) - 1) else CREAM) if uniform else (CREAM if i % 2 == 0 else SOFT))
                if i < len(blocks) - 1:
                    self._ornament(layer, y + gap // 2)
                    y += gap
        else:  # outro
            self._line(layer, boxes, slide.label, self._font(72), 460, GOLD)
            y = 610
            for k, text in enumerate(slide.text.split("\n")):
                lines, font, lh = self._fit(text, 62 if k == 0 else 50, 34, 190)
                y = self._block(layer, boxes, lines, font, lh, y, CREAM if k < 2 else SOFT) + 36
            self._ornament(layer, y + 10)
            y += 60
            for k, text in enumerate(spec.cta_lines):
                lines, font, lh = self._fit(text, 46, 30, 150)
                y = self._block(layer, boxes, lines, font, lh, y, GOLD if k == 0 else CREAM) + 14

        bg = self._background(spec).convert("RGBA")
        self._last_layer = layer
        out.parent.mkdir(parents=True, exist_ok=True)
        Image.alpha_composite(bg, layer).convert("RGB").save(out)
        return RenderedSlide(out, boxes)

    def render_parts(self, spec: RequestShort, index: int, out_dir: Path) -> tuple[Path, Path]:
        """For an animated background: (background without frame, text + frame layer with transparency), both PNG.
        The text layer is the same one render() draws, so the words sit exactly where the still card puts them."""
        out_dir.mkdir(parents=True, exist_ok=True)
        still = self.render(spec, index, out_dir / "still.png")  # draws the text layer; boxes unused here
        del still
        layer = self._last_layer
        d = ImageDraw.Draw(layer)
        d.rectangle((30, 30, W - 30, H - 30), outline=GOLD, width=4)
        d.rectangle((42, 42, W - 42, H - 42), outline=GOLD, width=2)
        self._frame = False
        try:
            bg = self._background(spec)
        finally:
            self._frame = True
        bg_path, layer_path = out_dir / "bg.png", out_dir / "text.png"
        bg.save(bg_path)
        layer.save(layer_path)
        return bg_path, layer_path

    def render_all(self, spec: RequestShort, out_dir: Path) -> list[RenderedSlide]:
        return [self.render(spec, i, out_dir / f"{spec.slug}_{i + 1}.png") for i in range(len(spec.slides))]
