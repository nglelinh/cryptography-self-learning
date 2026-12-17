"""Vertical 9:16 Manim reel: Nguyên lý Kerckhoffs và không gian khoá (>= 185s, voiced)."""
from __future__ import annotations

import json
import math
from pathlib import Path
from manim import *
import numpy as np

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.frame_rate = 24
config.background_color = "#080d1a"

# Verified numerical checks
ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SHIFT_K = 3
PLAIN = "XINCHAO"
CIPHER = "".join(ALPHA[(ALPHA.index(ch) + SHIFT_K) % 26] for ch in PLAIN)
assert CIPHER == "ALQFKDR"
assert math.log2(math.factorial(26)) > 88.3

SERIF = "DejaVu Serif"
SANS = "DejaVu Sans"
MONO = "DejaVu Sans Mono"

NAVY_CARD = "#111a2e"
BORDER = "#2a3c61"
GOLD = "#f5c542"
CYAN = "#38bdf8"
VIOLET = "#a78bfa"
GREEN = "#34d399"
RED = "#f87171"
DIM = "#94a3b8"


def title_text(s: str, size: int = 36, color=GOLD, y: float = 6.35) -> Text:
    t = Text(s, font=SERIF, font_size=size, color=color, weight=BOLD)
    if t.width > 8.0:
        t.scale_to_fit_width(8.0)
    return t.move_to([0, y, 0])


def subtitle_text(s: str, size: int = 23, color=CYAN, y: float = 5.55) -> Text:
    t = Text(s, font=SANS, font_size=size, color=color)
    if t.width > 8.0:
        t.scale_to_fit_width(8.0)
    return t.move_to([0, y, 0])


def make_bg_stars() -> VGroup:
    rng = np.random.default_rng(29)
    stars = VGroup()
    for _ in range(55):
        x = rng.uniform(-4.3, 4.3)
        y = rng.uniform(-7.5, 7.5)
        r = rng.uniform(0.015, 0.04)
        op = rng.uniform(0.12, 0.42)
        stars.add(Dot([x, y, 0], radius=r, color=VIOLET, fill_opacity=op))
    return stars


class KerckhoffsVaVetCanReel(Scene):
    def construct(self) -> None:
        tl_path = Path(__file__).parent / "timelines" / "ch00_kerckhoffs_va_vet_can.json"
        durations = json.loads(tl_path.read_text(encoding="utf-8"))["durations"]

        self.cues = []
        self.t_now = 0.0

        def play_tracked(*anims, run_time: float = 1.0, **kw):
            self.play(*anims, run_time=run_time, **kw)
            self.t_now += run_time

        def wait_tracked(dt: float):
            if dt > 0.02:
                self.wait(dt)
                self.t_now += dt

        def begin_seg(seg_id: str) -> float:
            self.cues.append((seg_id, round(self.t_now, 3)))
            return self.t_now

        def finish_seg(seg_id: str, t_start: float, min_pad: float = 1.55):
            target_end = t_start + durations[seg_id] + min_pad
            rem = target_end - self.t_now
            if rem > 0.05:
                wait_tracked(rem)

        self.add(make_bg_stars())

        # --- INTRO CARD (no chapter/lesson numbers) ---
        card = RoundedRectangle(
            width=7.8, height=5.0, corner_radius=0.35,
            color=GOLD, fill_color=NAVY_CARD, fill_opacity=0.95, stroke_width=3.5,
        ).move_to([0, 0.9, 0])
        intro_t = Text("Nguyên lý Kerckhoffs\nvà không gian khoá", font=SERIF, font_size=40, color=WHITE, weight=BOLD, line_spacing=1.2).move_to([0, 1.8, 0])
        intro_line = Line([-2.5, 0.55, 0], [2.5, 0.55, 0], color=CYAN, stroke_width=2.5)
        intro_sub = Text("Gen • Enc • Dec   |   Bùng nổ 2ⁿ   |   Lối tắt thống kê", font=SANS, font_size=20, color=CYAN).move_to([0, -0.25, 0])
        intro_q = Text("Giấu kín thuật toán có giúp hệ mã an toàn?", font=SANS, font_size=23, color=GOLD).move_to([0, -1.05, 0])
        intro_grp = VGroup(card, intro_t, intro_line, intro_sub, intro_q)
        play_tracked(FadeIn(card, scale=0.94), FadeIn(intro_t, shift=UP * 0.2), Create(intro_line), run_time=0.9)
        play_tracked(FadeIn(intro_sub), FadeIn(intro_q), run_time=0.7)
        wait_tracked(1.4)
        play_tracked(FadeOut(intro_grp), run_time=0.6)

        header = title_text("Nguyên lý Kerckhoffs & Khoá")
        sub = subtitle_text("Giấu thuật toán vs. Giấu khoá")
        play_tracked(FadeIn(header), FadeIn(sub), run_time=0.6)

        # =========================================================
        # ACT 1: HOOK — Two Vaults
        # =========================================================
        t0 = begin_seg("s01_hook")
        v1 = RoundedRectangle(width=3.5, height=3.4, corner_radius=0.22, color=RED, fill_color="#2a1118", fill_opacity=0.95, stroke_width=3).move_to([-2.0, 1.4, 0])
        v1_t = Text("Két A\nThuật toán bí mật", font=SANS, font_size=22, color=RED, weight=BOLD, line_spacing=1.2).move_to([-2.0, 2.25, 0])
        v1_s = Text("Giấu mã nguồn\n(Security by\nobscurity)", font=SANS, font_size=19, color=DIM, line_spacing=1.2).move_to([-2.0, 0.75, 0])

        v2 = RoundedRectangle(width=3.5, height=3.4, corner_radius=0.22, color=GREEN, fill_color="#0e2920", fill_opacity=0.95, stroke_width=3).move_to([2.0, 1.4, 0])
        v2_t = Text("Két B\nKhoá bí mật", font=SANS, font_size=22, color=GREEN, weight=BOLD, line_spacing=1.2).move_to([2.0, 2.25, 0])
        v2_s = Text("Thuật toán mở\n(Kerckhoffs\n1883)", font=SANS, font_size=19, color=WHITE, line_spacing=1.2).move_to([2.0, 0.75, 0])

        play_tracked(FadeIn(v1), FadeIn(v1_t), FadeIn(v1_s), FadeIn(v2), FadeIn(v2_t), FadeIn(v2_s), run_time=1.3)

        # Reverse-engineering laser sweeps Vault A
        laser = Line([-3.9, 3.1, 0], [-0.1, 3.1, 0], color=RED, stroke_width=5)
        play_tracked(FadeIn(laser), laser.animate.move_to([-2.0, -0.3, 0]), run_time=2.0)
        crack = Text("✖ BỊ DỊCH NGƯỢC → SỤP ĐỔ!", font=SANS, font_size=22, color=RED, weight=BOLD).move_to([0, -1.65, 0])
        play_tracked(FadeOut(laser), Flash(v1, color=RED), FadeIn(crack), run_time=1.2)
        finish_seg("s01_hook", t0)

        # =========================================================
        # ACT 2: Gen / Enc / Dec + Circular Caesar Wheel
        # =========================================================
        play_tracked(FadeOut(v1), FadeOut(v1_t), FadeOut(v1_s), FadeOut(v2), FadeOut(v2_t), FadeOut(v2_s), FadeOut(crack), run_time=0.6)
        new_sub = subtitle_text("Mô hình hệ mã đối xứng: Π = (Gen, Enc, Dec)", color=CYAN)
        play_tracked(ReplacementTransform(sub, new_sub), run_time=0.5)
        sub = new_sub

        t0 = begin_seg("s02_model")
        # Three boxes at top
        b_gen = RoundedRectangle(width=2.1, height=0.85, corner_radius=0.15, color=GOLD, fill_color=NAVY_CARD, fill_opacity=0.96, stroke_width=2.5).move_to([-2.7, 3.85, 0])
        b_enc = RoundedRectangle(width=2.1, height=0.85, corner_radius=0.15, color=CYAN, fill_color=NAVY_CARD, fill_opacity=0.96, stroke_width=2.5).move_to([0.0, 3.85, 0])
        b_dec = RoundedRectangle(width=2.1, height=0.85, corner_radius=0.15, color=GREEN, fill_color=NAVY_CARD, fill_opacity=0.96, stroke_width=2.5).move_to([2.7, 3.85, 0])
        t_gen = Text("Gen → k=3", font=MONO, font_size=19, color=GOLD, weight=BOLD).move_to(b_gen)
        t_enc = Text("Enc(k, m)", font=MONO, font_size=19, color=CYAN, weight=BOLD).move_to(b_enc)
        t_dec = Text("Dec(k, c)", font=MONO, font_size=19, color=GREEN, weight=BOLD).move_to(b_dec)
        a1 = Arrow(b_gen.get_right(), b_enc.get_left(), buff=0.08, color=GOLD, stroke_width=3)
        a2 = Arrow(b_enc.get_right(), b_dec.get_left(), buff=0.08, color=CYAN, stroke_width=3)

        play_tracked(FadeIn(b_gen), FadeIn(t_gen), Create(a1), FadeIn(b_enc), FadeIn(t_enc), Create(a2), FadeIn(b_dec), FadeIn(t_dec), run_time=1.4)

        # Glowing Caesar alphabet wheel
        center = np.array([0.0, 0.35, 0.0])
        outer_ring = Circle(radius=2.35, color=CYAN, stroke_width=2.5).move_to(center)
        inner_ring = Circle(radius=1.65, color=GOLD, stroke_width=2.5).move_to(center)
        outer_letters = VGroup()
        inner_letters = VGroup()
        for i, ch in enumerate(ALPHA):
            ang = math.pi / 2 - i * (2 * math.pi / 26)
            p_out = center + np.array([2.05 * math.cos(ang), 2.05 * math.sin(ang), 0])
            p_in = center + np.array([1.35 * math.cos(ang), 1.35 * math.sin(ang), 0])
            outer_letters.add(Text(ch, font=MONO, font_size=17, color=WHITE).move_to(p_out))
            inner_letters.add(Text(ch, font=MONO, font_size=15, color=GOLD).move_to(p_in))

        wheel_inner = VGroup(inner_ring, inner_letters)
        play_tracked(Create(outer_ring), FadeIn(outer_letters), Create(inner_ring), FadeIn(inner_letters), run_time=1.4)

        # Rotate inner wheel by 3 steps (Caesar shift k = 3)
        shift_angle = 3 * (2 * math.pi / 26)
        p_disp = Text("Bản rõ:  X I N C H A O", font=MONO, font_size=24, color=WHITE).move_to([0, -2.75, 0])
        c_disp = Text("Bản mã:  A L Q F K D R   (+3)", font=MONO, font_size=24, color=GOLD, weight=BOLD).move_to([0, -3.45, 0])
        play_tracked(FadeIn(p_disp), run_time=0.8)
        play_tracked(Rotate(wheel_inner, angle=shift_angle, about_point=center), run_time=2.5)
        play_tracked(FadeIn(c_disp, shift=UP * 0.15), Indicate(b_enc, color=CYAN), run_time=1.2)
        finish_seg("s02_model", t0)

        # ACT 2b: Correctness — rotate back -3 steps!
        t0 = begin_seg("s02b_correctness")
        d_disp = Text("Dec(k, Enc(k, m)) = m   (−3 quay về gốc)", font=MONO, font_size=21, color=GREEN, weight=BOLD).move_to([0, -4.2, 0])
        play_tracked(Rotate(wheel_inner, angle=-shift_angle, about_point=center), run_time=2.5)
        play_tracked(FadeIn(d_disp), Indicate(b_dec, color=GREEN), run_time=1.2)
        finish_seg("s02b_correctness", t0)

        # =========================================================
        # ACT 3: KERCKHOFFS PRINCIPLE + HISTORICAL BREAKS
        # =========================================================
        play_tracked(
            FadeOut(b_gen), FadeOut(b_enc), FadeOut(b_dec), FadeOut(t_gen), FadeOut(t_enc), FadeOut(t_dec),
            FadeOut(a1), FadeOut(a2), FadeOut(outer_ring), FadeOut(outer_letters), FadeOut(wheel_inner),
            FadeOut(p_disp), FadeOut(c_disp), FadeOut(d_disp),
            run_time=0.7,
        )
        new_sub = subtitle_text("Nguyên lý Kerckhoffs (1883): Mọi bí mật nằm ở khoá", color=GOLD)
        play_tracked(ReplacementTransform(sub, new_sub), run_time=0.5)
        sub = new_sub

        t0 = begin_seg("s03_kerckhoffs")
        k_card = RoundedRectangle(width=7.7, height=2.1, corner_radius=0.22, color=GOLD, fill_color=NAVY_CARD, fill_opacity=0.96, stroke_width=2.8).move_to([0, 3.1, 0])
        k_txt = Text("Thuật toán: CÔNG KHAI (triệu thiết bị)\nKhoá bí mật: 16–32 byte → đổi trong 1 ms!", font=SANS, font_size=23, color=WHITE, line_spacing=1.35).move_to(k_card)
        play_tracked(FadeIn(k_card), FadeIn(k_txt), run_time=1.3)

        # Animated key rotation visual
        key_strip = RoundedRectangle(width=6.6, height=0.95, corner_radius=0.16, color=CYAN, fill_color="#0d2236", fill_opacity=0.96, stroke_width=2.4).move_to([0, 1.0, 0])
        k_val1 = Text("k₁ = 7A 3F 90 E1 4C 2B 88 1D", font=MONO, font_size=22, color=CYAN, weight=BOLD).move_to(key_strip)
        k_val2 = Text("k₂ = D4 09 B2 55 1F 8E C7 63  (đổi mới!)", font=MONO, font_size=20, color=GREEN, weight=BOLD).move_to(key_strip)
        play_tracked(FadeIn(key_strip), FadeIn(k_val1), run_time=1.0)
        wait_tracked(2.0)
        play_tracked(ReplacementTransform(k_val1, k_val2), key_strip.animate.set_stroke(GREEN), Flash(key_strip, color=GREEN), run_time=1.2)
        finish_seg("s03_kerckhoffs", t0)

        # ACT 4: 3 Historical failures
        t0 = begin_seg("s04_history")
        cases = [
            ("1999 • DVD CSS", "Dịch ngược → phá trong vài giây", RED),
            ("1999 • GSM A5/1", "Thuật toán di động bí mật bị bẻ gãy", RED),
            ("2008 • MIFARE Classic", "Crypto-1 lộ → hàng tỷ thẻ từ mất an toàn", RED),
        ]
        case_cards = VGroup()
        for idx, (yr, desc, col) in enumerate(cases):
            y = -0.75 - idx * 1.3
            bx = RoundedRectangle(width=7.7, height=1.02, corner_radius=0.18, color=col, fill_color="#261017", fill_opacity=0.95, stroke_width=2.2).move_to([0, y, 0])
            t1 = Text(yr, font=MONO, font_size=21, color=GOLD, weight=BOLD).move_to([0, y + 0.22, 0])
            t2 = Text(desc, font=SANS, font_size=19, color=WHITE).move_to([0, y - 0.22, 0])
            case_cards.add(VGroup(bx, t1, t2))
        for cc in case_cards:
            play_tracked(FadeIn(cc, shift=LEFT * 0.25), run_time=1.1)
        finish_seg("s04_history", t0)

        # ACT 4b: AES open peer review contrast
        t0 = begin_seg("s04b_open_review")
        aes_box = RoundedRectangle(width=7.7, height=1.45, corner_radius=0.22, color=GREEN, fill_color="#0c261f", fill_opacity=0.97, stroke_width=3).move_to([0, -2.05, 0])
        aes_t = Text("✔  AES (Cuộc thi công khai 1997–2000)\n25+ năm soi xét toàn cầu — vẫn đứng vững!", font=SANS, font_size=22, color=GREEN, weight=BOLD, line_spacing=1.25).move_to(aes_box)
        play_tracked(FadeOut(case_cards), FadeIn(aes_box, scale=0.92), FadeIn(aes_t), Flash(aes_box, color=GREEN), run_time=1.4)
        finish_seg("s04b_open_review", t0)

        # =========================================================
        # ACT 5: EXPONENTIAL KEYSPACE RACE (Logarithmic Bar Chart)
        # =========================================================
        play_tracked(FadeOut(k_card), FadeOut(k_txt), FadeOut(key_strip), FadeOut(k_val2), FadeOut(aes_box), FadeOut(aes_t), run_time=0.6)
        new_sub = subtitle_text("Vét cạn khoá ở tốc độ 10¹² khoá/giây (thang log)", color=CYAN)
        play_tracked(ReplacementTransform(sub, new_sub), run_time=0.5)
        sub = new_sub

        t0 = begin_seg("s05_keyspace")
        items = [
            ("Caesar (26)", 0.45, "< 1 micro-giây", RED),
            ("DES (2⁵⁶)", 2.9, "~ 20 giờ", GOLD),
            ("Tuổi vũ trụ", 4.3, "1,38 × 10¹⁰ năm", VIOLET),
            ("AES-128 (2¹²⁸)", 6.8, "10¹⁹ năm (bất khả thi!)", GREEN),
        ]
        chart_grp = VGroup()
        for idx, (lbl, width_u, time_s, col) in enumerate(items):
            y = 3.1 - idx * 1.75
            name_t = Text(lbl, font=SANS, font_size=22, color=WHITE, weight=BOLD).move_to([-3.75, y + 0.42, 0], aligned_edge=LEFT)
            bg = RoundedRectangle(width=7.5, height=0.56, corner_radius=0.1, color=BORDER, fill_color=NAVY_CARD, fill_opacity=0.9, stroke_width=1.5).move_to([0, y - 0.12, 0])
            fill = RoundedRectangle(width=width_u, height=0.52, corner_radius=0.09, color=col, fill_color=col, fill_opacity=0.88, stroke_width=0)
            fill.move_to(bg.get_center()).align_to(bg, LEFT).shift(RIGHT * 0.04)
            t_note = Text(time_s, font=MONO, font_size=19, color=col, weight=BOLD).move_to([3.75, y + 0.42, 0], aligned_edge=RIGHT)
            play_tracked(FadeIn(name_t), FadeIn(bg), GrowFromEdge(fill, LEFT), FadeIn(t_note), run_time=1.35)
            chart_grp.add(VGroup(name_t, bg, fill, t_note))
        finish_seg("s05_keyspace", t0)

        # =========================================================
        # ACT 6: COUNTER-EXAMPLE — 26! ≈ 2^88.4 YET BROKEN BY FREQUENCY!
        # =========================================================
        play_tracked(FadeOut(chart_grp), run_time=0.6)
        new_sub = subtitle_text("Phản ví dụ: 26! ≈ 2⁸⁸ khoá nhưng vỡ trong vài giây!", color=RED)
        play_tracked(ReplacementTransform(sub, new_sub), run_time=0.5)
        sub = new_sub

        t0 = begin_seg("s06_counterexample")
        big_k = RoundedRectangle(width=7.6, height=1.3, corner_radius=0.2, color=RED, fill_color="#2a1118", fill_opacity=0.95, stroke_width=2.6).move_to([0, 3.65, 0])
        big_kt = Text("Mã thay thế đơn bảng: 26! ≈ 4 × 10²⁶ ≈ 2⁸⁸ khoá!", font=MONO, font_size=20, color=GOLD, weight=BOLD)
        if big_kt.width > 7.1: big_kt.scale_to_fit_width(7.1)
        big_kt.move_to(big_k)
        play_tracked(FadeIn(big_k), FadeIn(big_kt), run_time=1.2)

        # Two frequency histograms: English standard vs Ciphertext letters
        letters_en = ["E", "T", "A", "O", "I", "N", "S", "R"]
        letters_ct = ["X", "Q", "M", "Z", "P", "K", "W", "B"]
        freqs = [1.95, 1.45, 1.30, 1.20, 1.12, 1.08, 1.00, 0.95]

        base_top = 0.35
        base_bot = -3.35
        en_lbl = Text("Tần suất chuẩn tiếng Anh (E, T, A, O...)", font=SANS, font_size=20, color=CYAN).move_to([0, 2.55, 0])
        ct_lbl = Text("Tần suất bản mã quan sát được (X, Q, M, Z...)", font=SANS, font_size=19, color=RED).move_to([0, -3.95, 0])
        play_tracked(FadeIn(en_lbl), FadeIn(ct_lbl), run_time=0.8)

        bars_en = VGroup()
        bars_ct = VGroup()
        for i, h in enumerate(freqs):
            x = -3.15 + i * 0.9
            b1 = Rectangle(width=0.55, height=h, color=CYAN, fill_color=CYAN, fill_opacity=0.8, stroke_width=1.5).move_to([x, base_top + h / 2, 0])
            l1 = Text(letters_en[i], font=MONO, font_size=20, color=WHITE, weight=BOLD).move_to([x, base_top - 0.28, 0])
            bars_en.add(VGroup(b1, l1))

            b2 = Rectangle(width=0.55, height=h * 0.96, color=RED, fill_color=RED, fill_opacity=0.8, stroke_width=1.5).move_to([x, base_bot + h * 0.48, 0])
            l2 = Text(letters_ct[i], font=MONO, font_size=20, color=GOLD, weight=BOLD).move_to([x, base_bot - 0.28, 0])
            bars_ct.add(VGroup(b2, l2))

        play_tracked(LaggedStart(*[FadeIn(b, shift=UP * 0.15) for b in bars_en], lag_ratio=0.08), run_time=1.8)
        play_tracked(LaggedStart(*[FadeIn(b, shift=UP * 0.15) for b in bars_ct], lag_ratio=0.08), run_time=1.8)
        finish_seg("s06_counterexample", t0)

        # ACT 6b: Matching arrows X->E, Q->T, M->A, Z->O!
        t0 = begin_seg("s06b_freq_visual")
        match_arrows = VGroup()
        for i in range(4):
            x = -3.15 + i * 0.9
            arr = Arrow([x, base_bot + freqs[i] * 0.96 + 0.1, 0], [x, base_top - 0.48, 0], color=GOLD, stroke_width=3, buff=0.05)
            match_arrows.add(arr)
        play_tracked(LaggedStart(*[Create(a) for a in match_arrows], lag_ratio=0.2), run_time=2.0)
        crack_msg = Text("X→E, Q→T, M→A, Z→O  ⇒  Mở khoá bằng lối tắt thống kê!", font=SANS, font_size=19, color=GOLD, weight=BOLD)
        if crack_msg.width > 7.6: crack_msg.scale_to_fit_width(7.6)
        crack_msg.move_to([0, -4.55, 0])
        play_tracked(FadeIn(crack_msg), Indicate(crack_msg, color=GOLD), run_time=1.5)
        finish_seg("s06b_freq_visual", t0)

        # =========================================================
        # ACT 7: SUMMARY + CLOSING PUZZLE
        # =========================================================
        play_tracked(
            FadeOut(big_k), FadeOut(big_kt), FadeOut(en_lbl), FadeOut(ct_lbl),
            FadeOut(bars_en), FadeOut(bars_ct), FadeOut(match_arrows), FadeOut(crack_msg),
            run_time=0.7,
        )
        new_sub = subtitle_text("Công thức an toàn cốt lõi", color=GREEN)
        play_tracked(ReplacementTransform(sub, new_sub), run_time=0.5)
        sub = new_sub

        t0 = begin_seg("s07_summary")
        sum_card = RoundedRectangle(width=7.7, height=3.15, corner_radius=0.22, color=GREEN, fill_color="#0c261f", fill_opacity=0.96, stroke_width=3).move_to([0, 2.25, 0])
        sum_t = Text(
            "1. Thuật toán CÔNG KHAI, kiểm định mở\n"
            "2. Khoá ngẫu nhiên đủ lớn (≥ 128 bit)\n"
            "3. Không có lối tắt thống kê / đại số",
            font=SANS, font_size=24, color=WHITE, line_spacing=1.45,
        ).move_to(sum_card)

        puz_card = RoundedRectangle(width=7.7, height=2.25, corner_radius=0.22, color=GOLD, fill_color="#1d180c", fill_opacity=0.97, stroke_width=3).move_to([0, -1.65, 0])
        puz_t1 = Text("Câu đố cho bạn:", font=SERIF, font_size=27, color=GOLD, weight=BOLD).move_to([0, -0.95, 0])
        puz_t2 = Text("Tăng khoá từ 128 bit lên 256 bit:\nthời gian vét cạn tăng gấp 2 hay gấp bao nhiêu lần?", font=SANS, font_size=21, color=WHITE, line_spacing=1.28).move_to([0, -1.95, 0])

        play_tracked(FadeIn(sum_card, scale=0.94), FadeIn(sum_t), run_time=1.4)
        play_tracked(FadeIn(puz_card, scale=0.94), FadeIn(puz_t1), FadeIn(puz_t2), run_time=1.4)
        finish_seg("s07_summary", t0, min_pad=2.2)

        if self.t_now < 184.0:
            wait_tracked(184.0 - self.t_now)

        cues_path = Path(__file__).parent / "timelines" / "ch00_kerckhoffs_va_vet_can_cues.json"
        cues_path.write_text(json.dumps({"duration": round(self.t_now, 3), "cues": self.cues}, indent=2), encoding="utf-8")
