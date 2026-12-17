"""Reel 9:16 — Trò chơi an toàn và định nghĩa không phân biệt được.

Audio-first Manim scene reading durations from timelines/ch00_tro_choi_an_toan.json.
Tuân thủ quy ước:
- 1080x1920, 24 fps, Unicode Text (không dùng LaTeX).
- Không ghi số chương / số bài.
- Vùng đáy y in [-8.0, -5.0] giữ trống cho phụ đề trình phát.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from manim import *
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import BLUE, CELL, DIM, FONT, GOLD, GREEN, RED, cap, fitw, para, swap_cap, wipe

# Mathematical sanity checks
assert abs(2 * 0.5 - 1.0) == 0.0
assert abs(2 * 0.1 - 1.0) == 0.8
assert abs(2 * 0.9 - 1.0) == 0.8
assert abs((1.0 * 1.0 + 0.0 * 0.5) - 0.5) * 2 == 1.0  # Caesar
p_leak = 0.2
assert abs(2 * (p_leak * 1.0 + (1 - p_leak) * 0.5) - 1.0 - p_leak) < 1e-9

REEL_NAME = "ch00_tro_choi_an_toan"
TIMELINE_PATH = Path(__file__).resolve().parent / "timelines" / f"{REEL_NAME}.json"
CUES_OUT = Path("/tmp/crypto_cues") / f"{REEL_NAME}.json"


def box_label(text: str, w: float = 3.2, h: float = 1.0, stroke=BLUE, fill=CELL, size: int = 24, text_color=WHITE):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.18, stroke_color=stroke, stroke_width=2.6,
                         fill_color=fill, fill_opacity=0.92)
    t = Text(text, font=FONT, font_size=size, color=text_color, line_spacing=1.12)
    if t.width > w - 0.35:
        t.scale_to_fit_width(w - 0.35)
    t.move_to(r.get_center())
    return VGroup(r, t)


def pill(text: str, color=GOLD, size: int = 21):
    t = Text(text, font=FONT, font_size=size, color=color)
    r = RoundedRectangle(width=max(1.8, t.width + 0.55), height=t.height + 0.3,
                         corner_radius=0.22, stroke_color=color, stroke_width=2.0,
                         fill_color=CELL, fill_opacity=0.92)
    t.move_to(r.get_center())
    return VGroup(r, t)


class TroChoiAnToanReel(Scene):
    def _load_durs(self):
        data = json.loads(TIMELINE_PATH.read_text(encoding="utf-8"))
        return data["durations"]

    def _start_seg(self, seg_id: str, durs: dict, pad_after: float = 2.8):
        t0 = float(self.renderer.time)
        self.cues.append([seg_id, round(t0, 3)])
        return t0 + float(durs[seg_id]) + pad_after

    def _finish_seg(self, target_t: float):
        rem = target_t - float(self.renderer.time)
        if rem > 0.04:
            self.wait(rem, frozen_frame=True)

    def _make_grid_bg(self):
        lines = VGroup()
        for x in np.linspace(-4.5, 4.5, 19):
            lines.add(Line([x, -4.8, 0], [x, 5.8, 0], stroke_color="#1d2230", stroke_width=1.0, stroke_opacity=0.5))
        for y in np.linspace(-4.8, 5.8, 22):
            lines.add(Line([-4.5, y, 0], [4.5, y, 0], stroke_color="#1d2230", stroke_width=1.0, stroke_opacity=0.5))
        return lines

    def construct(self):
        config.frame_rate = 24
        self.camera.background_color = "#0b0e14"
        self.cues = []
        durs = self._load_durs()

        bg = self._make_grid_bg()
        self.add(bg)

        # ---- S01: HOOK ----
        t_end = self._start_seg("s01_hook", durs, pad_after=2.8)
        head = cap("Trò chơi an toàn", size=40, color=GOLD)
        sub = para("Định nghĩa không phân biệt được", size=26, color=BLUE, y=5.45)

        c1 = box_label("“Không tìm được khoá”  ✗\nEncₖ(m) = m vẫn giấu khoá giả", w=7.6, h=1.35, stroke=RED, size=23, text_color=RED).move_to([0, 2.7, 0])
        c2 = box_label("“Không khôi phục hết m”  ✗\nVẫn lộ chữ cái đầu / số tiền", w=7.6, h=1.35, stroke=RED, size=23, text_color=GOLD).move_to([0, 0.8, 0])
        c3 = box_label("Đòi hỏi hiện đại  ✓\nKhông lộ bất kỳ thông tin nào về m", w=7.6, h=1.35, stroke=GREEN, size=24, text_color=GREEN).move_to([0, -1.2, 0])

        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(sub), run_time=1.0)
        self.play(FadeIn(c1, shift=RIGHT * 0.2), run_time=1.0)
        self.play(FadeIn(c2, shift=RIGHT * 0.2), run_time=1.0)
        self.play(FadeIn(c3, shift=UP * 0.2), run_time=1.1)
        self._finish_seg(t_end)

        # ---- S02: GAME SETUP ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s02_game_setup", durs, pad_after=2.9)
        head = swap_cap(self, head, cap("Thí nghiệm nghe lén", size=38, color=GOLD))

        adv = box_label("Kẻ tấn công 𝒜", w=2.7, h=1.45, stroke=RED, size=24, text_color=RED).move_to([-2.75, 2.0, 0])
        chl = box_label("Người thách đấu 𝒞", w=2.7, h=1.45, stroke=BLUE, size=22, text_color=BLUE).move_to([2.75, 2.0, 0])
        send_m = Arrow(adv.get_right() + UP * 0.25, chl.get_left() + UP * 0.25, buff=0.12, color=GOLD, stroke_width=3.6)
        lbl_m = Text("m₀, m₁  (|m₀|=|m₁|)", font=FONT, font_size=19, color=GOLD).next_to(send_m, UP, buff=0.2)
        note_s2 = box_label("Bước 1: 𝒜 tự chọn 2 bản rõ\ncùng độ dài rồi gửi sang 𝒞", w=7.4, h=1.3, stroke=GOLD, size=24).move_to([0, -1.3, 0])

        self.play(FadeIn(adv, shift=LEFT * 0.2), FadeIn(chl, shift=RIGHT * 0.2), run_time=1.0)
        self.play(Create(send_m), FadeIn(lbl_m), run_time=1.0)
        self.play(FadeIn(note_s2, shift=UP * 0.2), run_time=1.0)
        self._finish_seg(t_end)

        # ---- S03: COIN FLIP ----
        t_end = self._start_seg("s03_coin_flip", durs, pad_after=2.9)
        head = swap_cap(self, head, cap("Tung đồng xu bí mật", size=38, color=BLUE))

        coin_ring = Circle(radius=0.88, stroke_color=GOLD, stroke_width=4.0, fill_color="#2a2410", fill_opacity=0.95).move_to([2.75, -0.25, 0])
        coin_txt = Text("b ∈ {0, 1}", font=FONT, font_size=20, color=GOLD).move_to(coin_ring.get_center())
        coin = VGroup(coin_ring, coin_txt)
        recv_c = Arrow(chl.get_left() + DOWN * 0.35, adv.get_right() + DOWN * 0.35, buff=0.12, color=GREEN, stroke_width=3.6)
        lbl_c = Text("c = Encₖ(m_b)", font=FONT, font_size=19, color=GREEN).next_to(recv_c, DOWN, buff=0.2)
        guess_b = pill("𝒜 xuất bit đoán  b'", color=RED, size=22).move_to([-2.6, -0.25, 0])
        win_rule = box_label("Thắng nếu  b' = b", w=5.6, h=0.95, stroke=GREEN, size=26, text_color=GREEN).move_to([0, -2.9, 0])

        self.play(FadeOut(note_s2), FadeIn(coin, scale=0.6), run_time=0.9)
        self.play(coin.animate.scale(1.12), run_time=0.5)
        self.play(coin.animate.scale(1/1.12), run_time=0.5)
        self.play(Create(recv_c), FadeIn(lbl_c), run_time=1.0)
        self.play(FadeIn(guess_b, shift=UP * 0.15), FadeIn(win_rule, shift=UP * 0.15), run_time=1.0)
        self._finish_seg(t_end)

        # ---- S04: BASELINE 1/2 ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s04_baseline", durs, pad_after=2.9)
        head = swap_cap(self, head, cap("Mốc đoán mò: 1/2", size=38, color=GOLD))

        bar_bg = RoundedRectangle(width=7.4, height=0.85, corner_radius=0.15, stroke_color=DIM, stroke_width=2.0,
                                  fill_color="#171b24", fill_opacity=0.9).move_to([0, 2.0, 0])
        bar_half = RoundedRectangle(width=3.7, height=0.85, corner_radius=0.15, stroke_width=0,
                                    fill_color=BLUE, fill_opacity=0.85).align_to(bar_bg, LEFT).shift(UP * 2.0)
        mid_line = DashedLine([0, 2.75, 0], [0, 1.25, 0], color=GOLD, stroke_width=3.0)
        lbl_0 = Text("0%", font=FONT, font_size=22, color=DIM).next_to(bar_bg, LEFT, buff=0.15)
        lbl_50 = Text("50% (1/2)", font=FONT, font_size=24, color=GOLD).next_to(mid_line, UP, buff=0.15)
        lbl_100 = Text("100%", font=FONT, font_size=22, color=DIM).next_to(bar_bg, RIGHT, buff=0.15)

        adv_arrow = Arrow([0, 0.7, 0], [2.6, 0.7, 0], buff=0, color=RED, stroke_width=5.0)
        adv_lbl = Text("Lợi thế = phần trội hơn 1/2", font=FONT, font_size=25, color=RED).next_to(adv_arrow, DOWN, buff=0.25)
        bar_win = RoundedRectangle(width=2.6, height=0.85, corner_radius=0.1, stroke_width=0,
                                   fill_color=RED, fill_opacity=0.75).align_to([0, 2.0, 0], LEFT).shift(UP * 2.0)

        self.play(FadeIn(bar_bg), FadeIn(bar_half), Create(mid_line), FadeIn(lbl_0), FadeIn(lbl_50), FadeIn(lbl_100), run_time=1.3)
        self.play(FadeIn(bar_win), Create(adv_arrow), FadeIn(adv_lbl), run_time=1.2)
        self._finish_seg(t_end)

        # ---- S05: FORMULA ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s05_formula", durs, pad_after=2.9)
        head = swap_cap(self, head, cap("Công thức tính lợi thế", size=38, color=GOLD))

        f1 = box_label("Adv = | Pr[b'=1 | b=1] − Pr[b'=1 | b=0] |", w=7.8, h=1.15, stroke=BLUE, size=23, text_color=WHITE).move_to([0, 3.0, 0])
        f2 = box_label("Adv = | 2 · Pr[b' = b] − 1 |", w=6.8, h=1.15, stroke=GOLD, size=28, text_color=GOLD).move_to([0, 1.3, 0])
        ex_inv = box_label("Đoán đúng 10%  ⇒  đảo bit thành 90%\nAdv = | 2(0,1) − 1 | = 0,8", w=7.4, h=1.45, stroke=RED, size=24, text_color=RED).move_to([0, -0.8, 0])
        eq_note = para("Trị tuyệt đối bắt cả kẻ tấn công luôn đoán ngược!", size=23, color=DIM, y=-2.5)

        self.play(FadeIn(f1, shift=DOWN * 0.15), run_time=1.1)
        self.play(FadeIn(f2, shift=UP * 0.15), run_time=1.1)
        self.play(FadeIn(ex_inv, shift=UP * 0.2), run_time=1.1)
        self.play(FadeIn(eq_note), run_time=0.9)
        self._finish_seg(t_end)

        # ---- S06: CAESAR FAIL ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s06_caesar_fail", durs, pad_after=2.8)
        head = swap_cap(self, head, cap("Mã dịch chuyển: Adv = 1", size=38, color=RED))

        m0_b = box_label("m₀ = \"AA\"   →   c₁ = c₂", w=6.8, h=1.1, stroke=BLUE, size=28).move_to([0, 2.8, 0])
        m1_b = box_label("m₁ = \"AB\"   →   c₁ ≠ c₂", w=6.8, h=1.1, stroke=GOLD, size=28, text_color=GOLD).move_to([0, 1.3, 0])
        rule_b = box_label("Nếu c₁ = c₂ đoán b'=0, ngược lại b'=1", w=7.4, h=1.05, stroke=DIM, size=23).move_to([0, -0.4, 0])
        res_c = box_label("Pr[b' = b] = 1   ⇒   Adv = 1  (Sụp đổ!)", w=7.4, h=1.1, stroke=RED, size=26, text_color=RED).move_to([0, -2.1, 0])

        self.play(FadeIn(m0_b, shift=RIGHT * 0.15), run_time=1.0)
        self.play(FadeIn(m1_b, shift=RIGHT * 0.15), run_time=1.0)
        self.play(FadeIn(rule_b), run_time=0.9)
        self.play(FadeIn(res_c, shift=UP * 0.2), run_time=1.0)
        self._finish_seg(t_end)

        # ---- S07: OTP WIN ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s07_otp_win", durs, pad_after=2.8)
        head = swap_cap(self, head, cap("One-time pad: Adv = 0", size=38, color=GREEN))

        k_b = box_label("Hai khoá riêng:  k₁, k₂ ngẫu nhiên đều", w=7.4, h=1.05, stroke=GREEN, size=24).move_to([0, 2.9, 0])
        p0 = box_label("Khi b = 0:  Pr[c₁ ≠ c₂] = 25/26", w=6.8, h=1.05, stroke=BLUE, size=25).move_to([0, 1.2, 0])
        p1 = box_label("Khi b = 1:  Pr[c₁ ≠ c₂] = 25/26", w=6.8, h=1.05, stroke=GOLD, size=25, text_color=GOLD).move_to([0, -0.2, 0])
        res_o = box_label("Adv = | 25/26 − 25/26 | = 0  (Hoàn hảo!)", w=7.6, h=1.15, stroke=GREEN, size=25, text_color=GREEN).move_to([0, -2.0, 0])

        self.play(FadeIn(k_b, shift=DOWN * 0.15), run_time=1.0)
        self.play(FadeIn(p0, shift=RIGHT * 0.15), run_time=1.0)
        self.play(FadeIn(p1, shift=RIGHT * 0.15), run_time=1.0)
        self.play(FadeIn(res_o, shift=UP * 0.2), run_time=1.1)
        self._finish_seg(t_end)

        # ---- S08: PARTIAL LEAK ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s08_partial_leak", durs, pad_after=2.9)
        head = swap_cap(self, head, cap("Rò rỉ nhỏ cũng bị bắt lỗi", size=38, color=GOLD))

        br1 = box_label("Xác suất p:\nLộ nguyên bản rõ m  →  đoán đúng 1", w=7.6, h=1.35, stroke=RED, size=23, text_color=RED).move_to([0, 2.5, 0])
        br2 = box_label("Xác suất 1 − p:\nBản mã OTP  →  đoán đúng 1/2", w=7.6, h=1.35, stroke=GREEN, size=23, text_color=GREEN).move_to([0, 0.7, 0])
        calc = box_label("Pr[b' = b] = p·1 + (1−p)·(1/2) = 1/2 + p/2", w=7.8, h=1.05, stroke=BLUE, size=22).move_to([0, -1.0, 0])
        adv_p = box_label("Adv = p > 0  ⇒  Không hoàn hảo!", w=7.2, h=1.05, stroke=GOLD, size=26, text_color=GOLD).move_to([0, -2.5, 0])

        self.play(FadeIn(br1, shift=RIGHT * 0.15), run_time=1.0)
        self.play(FadeIn(br2, shift=RIGHT * 0.15), run_time=1.0)
        self.play(FadeIn(calc, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(adv_p, shift=UP * 0.15), run_time=1.0)
        self._finish_seg(t_end)

        # ---- S09: ANY PROPERTY ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s09_any_property", durs, pad_after=2.9)
        head = swap_cap(self, head, cap("Lộ 1 tính chất ⇒ Adv = 1", size=38, color=RED))

        p_txt = box_label("Có bất kỳ hàm f(m) đọc được từ c\n(vd: bit chẵn lẻ, chữ cái đầu...)", w=7.6, h=1.4, stroke=GOLD, size=24).move_to([0, 2.7, 0])
        p_ch = box_label("Chọn m₀, m₁ sao cho  f(m₀) ≠ f(m₁)", w=7.4, h=1.1, stroke=BLUE, size=25, text_color=BLUE).move_to([0, 0.8, 0])
        p_res = box_label("Đọc f(m_b) từ c  ⇒  thắng 100%  (Adv = 1)", w=7.6, h=1.15, stroke=RED, size=24, text_color=RED).move_to([0, -1.0, 0])
        p_sub = para("Định nghĩa trò chơi tóm gọn mọi kiểu rò rỉ.", size=24, color=DIM, y=-2.6)

        self.play(FadeIn(p_txt, shift=DOWN * 0.15), run_time=1.0)
        self.play(FadeIn(p_ch, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(p_res, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(p_sub), run_time=0.9)
        self._finish_seg(t_end)

        # ---- S10: TWO WORLDS ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s10_two_worlds", durs, pad_after=2.8)
        head = swap_cap(self, head, cap("Hai cấp độ an toàn", size=38, color=GOLD))

        w1 = box_label("Hoàn hảo (Shannon)\nAdv = 0 với kẻ mạnh vô hạn\nGiá: |k| ≥ |m|", w=7.4, h=1.8, stroke=GREEN, size=24, text_color=GREEN).move_to([0, 2.2, 0])
        w2 = box_label("Tính toán (Thực tế)\nAdv không đáng kể trước kẻ đa thức\nLợi thế: khoá ngắn dùng mãi", w=7.4, h=1.8, stroke=BLUE, size=24, text_color=BLUE).move_to([0, -0.5, 0])

        self.play(FadeIn(w1, shift=LEFT * 0.2), run_time=1.2)
        self.play(FadeIn(w2, shift=RIGHT * 0.2), run_time=1.2)
        self._finish_seg(t_end)

        # ---- S11: OUTRO ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s11_outro", durs, pad_after=2.6)
        head = swap_cap(self, head, cap("Công thức định nghĩa an toàn", size=38, color=GOLD))

        m1 = box_label("1. Mô hình tấn công:  COA / KPA / CPA / CCA", w=7.6, h=1.1, stroke=BLUE, size=23).move_to([0, 2.0, 0])
        m2 = box_label("2. Mục tiêu phá:  Phân biệt m₀ và m₁", w=7.6, h=1.1, stroke=GOLD, size=24, text_color=GOLD).move_to([0, 0.4, 0])
        m3 = box_label("3. Yêu cầu:  Lợi thế = 0  hoặc  không đáng kể", w=7.6, h=1.1, stroke=GREEN, size=23, text_color=GREEN).move_to([0, -1.2, 0])

        self.play(FadeIn(m1, shift=UP * 0.15), run_time=0.9)
        self.play(FadeIn(m2, shift=UP * 0.15), run_time=0.9)
        self.play(FadeIn(m3, shift=UP * 0.15), run_time=0.9)
        self._finish_seg(t_end)

        total_t = float(self.renderer.time)
        CUES_OUT.parent.mkdir(parents=True, exist_ok=True)
        CUES_OUT.write_text(json.dumps({"total_sec": round(total_t, 3), "cues": self.cues}, indent=2), encoding="utf-8")
        print(f"RENDERED {REEL_NAME}: {total_t:.2f}s, {len(self.cues)} cues")
