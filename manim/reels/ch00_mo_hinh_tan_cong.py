"""Reel 9:16 — Mô hình kẻ tấn công: COA, KPA, CPA, CCA.

Audio-first Manim scene reading durations from timelines/ch00_mo_hinh_tan_cong.json.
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
from common import BLUE, CAP_Y, CELL, DIM, FONT, GOLD, GREEN, RED, cap, fitw, para, swap_cap, wipe

# Mathematical sanity checks
assert (5 * 8 + 8) % 26 == 22   # 'I'(8) -> 'W'(22)
assert (5 * 5 + 8) % 26 == 7    # 'F'(5) -> 'H'(7)
assert (3 * 9) % 26 == 1        # inv(3) mod 26 = 9
assert (0b01001000 ^ 0b10110110) == 0b11111110  # 'H' XOR k = c*
assert (0b11111110 ^ 0b00000001) == 0b11111111  # c' = c* XOR 1
assert ((0b11111111 ^ 0b10110110) ^ 0b00000001) == 0b01001000  # recovered 'H'

REEL_NAME = "ch00_mo_hinh_tan_cong"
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


class MoHinhTanCongReel(Scene):
    def _load_durs(self):
        data = json.loads(TIMELINE_PATH.read_text(encoding="utf-8"))
        return data["durations"]

    def _start_seg(self, seg_id: str, durs: dict, pad_after: float = 2.6):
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
        t_end = self._start_seg("s01_hook", durs, pad_after=2.6)
        head = cap("Mô hình kẻ tấn công", size=40, color=GOLD)
        sub = para("An toàn trước kiểu tấn công nào?", size=26, color=BLUE, y=5.45)

        lock_body = RoundedRectangle(width=2.1, height=1.8, corner_radius=0.22,
                                     stroke_color=GREEN, stroke_width=4.0, fill_color="#10201a", fill_opacity=0.92).move_to([0, 1.4, 0])
        shackle = Arc(radius=0.68, start_angle=0, angle=PI, stroke_color=GREEN, stroke_width=4.5).next_to(lock_body, UP, buff=-0.05)
        keyhole = VGroup(Dot([0, 1.55, 0], radius=0.18, color=GOLD),
                         Polygon([-0.1, 1.55, 0], [0.1, 1.55, 0], [0.16, 1.0, 0], [-0.16, 1.0, 0], fill_color=GOLD, fill_opacity=1, stroke_width=0))
        lock = VGroup(shackle, lock_body, keyhole)

        q1 = pill("Nghe lén thụ động", color=BLUE, size=22).move_to([0, -0.7, 0])
        q2 = pill("Chọn bản rõ", color=GOLD, size=22).move_to([0, -1.7, 0])
        q3 = pill("Sửa bản mã gửi lại", color=RED, size=22).move_to([0, -2.7, 0])

        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(sub), DrawBorderThenFill(lock), run_time=1.3)
        self.play(FadeIn(q1, shift=UP * 0.15), run_time=0.8)
        self.play(FadeIn(q2, shift=UP * 0.15), run_time=0.8)
        self.play(FadeIn(q3, shift=UP * 0.15), run_time=0.8)
        # Crack effect on lock when active attack appears
        crack = Line([-0.25, 2.25, 0], [0.22, 0.55, 0], color=RED, stroke_width=3.5)
        self.play(Create(crack), lock_body.animate.set_stroke(RED), shackle.animate.set_stroke(RED), run_time=1.0)
        self.play(lock.animate.scale(1.04), run_time=0.6)
        self.play(lock.animate.scale(1 / 1.04), run_time=0.6)
        self._finish_seg(t_end)

        # ---- S02: LADDER ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s02_ladder", durs, pad_after=2.7)
        head = swap_cap(self, head, cap("Bốn nấc thang năng lực", size=38, color=GOLD))

        levels = [
            ("COA", "Chỉ biết bản mã", BLUE, -2.8, 3.8),
            ("KPA", "Biết vài cặp (m, c)", GREEN, -0.9, 5.0),
            ("CPA", "Chọn bản rõ → oracle Enc", GOLD, 1.0, 6.2),
            ("CCA", "Chọn bản mã → oracle Dec", RED, 2.9, 7.4),
        ]
        bars = VGroup()
        for code, desc, col, y_pos, bw in levels:
            r = RoundedRectangle(width=bw, height=1.25, corner_radius=0.2, stroke_color=col, stroke_width=3.0,
                                 fill_color=CELL, fill_opacity=0.95).move_to([0, y_pos, 0])
            tc = Text(code, font=FONT, font_size=34, color=col, weight=BOLD).move_to([r.get_left()[0] + 0.95, y_pos, 0])
            td = Text(desc, font=FONT, font_size=23, color=WHITE).move_to([r.get_left()[0] + 2.0, y_pos, 0])
            td.align_to([r.get_left()[0] + 1.85, y_pos, 0], LEFT)
            if td.get_right()[0] > r.get_right()[0] - 0.25:
                td.scale_to_fit_width(r.width - 2.15)
                td.align_to([r.get_left()[0] + 1.85, y_pos, 0], LEFT)
            bars.add(VGroup(r, tc, td))

        arrow_up = Arrow([3.95, -3.3, 0], [3.95, 3.6, 0], buff=0, color=GOLD, stroke_width=3.5)
        lbl_up = Text("Mạnh hơn", font=FONT, font_size=20, color=GOLD).rotate(PI / 2).next_to(arrow_up, RIGHT, buff=0.12)
        for b in bars:
            self.play(FadeIn(b, shift=UP * 0.25), run_time=0.9)
        self.play(Create(arrow_up), FadeIn(lbl_up), run_time=1.0)
        self._finish_seg(t_end)

        # ---- S03: COA ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s03_coa", durs, pad_after=2.6)
        head = swap_cap(self, head, cap("COA — Chỉ biết bản mã", size=38, color=BLUE))

        cipher_box = box_label("WKLV  LV  D  VHFUHW", w=7.2, h=1.15, stroke=BLUE, size=30, text_color=GOLD).move_to([0, 3.5, 0])
        self.play(FadeIn(cipher_box, shift=DOWN * 0.2), run_time=0.9)

        rows_data = [
            ("k = 0", "WKLV LV D VHFUHW", DIM),
            ("k = 1", "VJKU KU C UGETGV", DIM),
            ("k = 2", "UIJT JT B TFDSFU", DIM),
            ("k = 3", "THIS IS A SECRET", GREEN),
        ]
        row_mobs = VGroup()
        for idx, (ktxt, ptxt, col) in enumerate(rows_data):
            y_pos = 1.6 - idx * 1.15
            kb = pill(ktxt, color=col if idx == 3 else BLUE, size=22).move_to([-2.55, y_pos, 0])
            pb = box_label(ptxt, w=4.8, h=0.88, stroke=col, size=24, text_color=col).move_to([1.15, y_pos, 0])
            row_mobs.add(VGroup(kb, pb))
            self.play(FadeIn(kb), FadeIn(pb, shift=RIGHT * 0.15), run_time=0.85)

        note_coa = para("26 khoá → thử hết, nhận ra câu có nghĩa", size=24, color=WHITE, y=-3.2)
        self.play(FadeIn(note_coa, shift=UP * 0.15), row_mobs[3].animate.scale(1.05), run_time=0.9)
        self._finish_seg(t_end)

        # ---- S04: KPA ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s04_kpa", durs, pad_after=2.6)
        head = swap_cap(self, head, cap("KPA — Biết vài cặp (m, c)", size=38, color=GREEN))

        eq_title = para("Mã affine:  c ≡ a·m + b  (mod 26)", size=28, color=GOLD, y=3.9)
        pair1 = box_label("Biết  I (8)  →  W (22)   ⇒   8a + b ≡ 22", w=7.6, h=1.05, stroke=GREEN, size=24).move_to([0, 2.3, 0])
        pair2 = box_label("Biết  F (5)  →  H (7)    ⇒   5a + b ≡ 7", w=7.6, h=1.05, stroke=GREEN, size=24).move_to([0, 1.0, 0])
        sub_eq = box_label("Trừ nhau:   3a ≡ 15  (mod 26)", w=6.8, h=1.0, stroke=BLUE, size=26, text_color=BLUE).move_to([0, -0.5, 0])
        inv_eq = box_label("3·9 ≡ 1  ⇒  a = 5,   b = 8", w=6.8, h=1.05, stroke=GOLD, size=28, text_color=GOLD).move_to([0, -1.9, 0])
        kpa_note = para("Ví dụ thực tế: tiêu đề email, header %PDF", size=23, color=DIM, y=-3.3)

        self.play(FadeIn(eq_title), run_time=0.8)
        self.play(FadeIn(pair1, shift=RIGHT * 0.2), run_time=0.9)
        self.play(FadeIn(pair2, shift=RIGHT * 0.2), run_time=0.9)
        self.play(FadeIn(sub_eq, shift=UP * 0.2), run_time=0.9)
        self.play(FadeIn(inv_eq, shift=UP * 0.2), run_time=0.9)
        self.play(FadeIn(kpa_note), run_time=0.8)
        self._finish_seg(t_end)

        # ---- S05: CPA INTRO ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s05_cpa_intro", durs, pad_after=2.6)
        head = swap_cap(self, head, cap("CPA — Oracle mã hoá", size=38, color=GOLD))

        adv = box_label("Kẻ tấn công\n(chọn m bất kỳ)", w=2.8, h=1.6, stroke=RED, size=23, text_color=RED).move_to([-2.4, 1.1, 0])
        orc = box_label("Oracle Encₖ\n(giữ khoá k bí mật)", w=3.0, h=1.6, stroke=GOLD, size=23, text_color=GOLD).move_to([2.3, 1.1, 0])
        a_send = Arrow(adv.get_right() + UP * 0.35, orc.get_left() + UP * 0.35, buff=0.12, color=BLUE, stroke_width=3.5)
        a_recv = Arrow(orc.get_left() + DOWN * 0.35, adv.get_right() + DOWN * 0.35, buff=0.12, color=GREEN, stroke_width=3.5)
        l_send = Text("gửi m", font=FONT, font_size=22, color=BLUE).next_to(a_send, UP, buff=0.12)
        l_recv = Text("nhận c", font=FONT, font_size=22, color=GREEN).next_to(a_recv, DOWN, buff=0.12)

        ex_cpa = box_label("Thực tế: JS độc hại ép trình duyệt\ngửi yêu cầu tuỳ chọn qua TLS", w=7.2, h=1.4, stroke=BLUE, size=23).move_to([0, -2.0, 0])
        self.play(FadeIn(adv), FadeIn(orc), run_time=1.0)
        self.play(Create(a_send), FadeIn(l_send), run_time=0.8)
        self.play(Create(a_recv), FadeIn(l_recv), run_time=0.8)
        # Pulse queries back and forth
        for _ in range(2):
            pkt = Dot(a_send.get_start(), radius=0.14, color=BLUE)
            self.play(pkt.animate.move_to(a_send.get_end()), run_time=0.6)
            self.play(pkt.animate.set_color(GREEN).move_to(a_recv.get_start()), run_time=0.6)
            self.remove(pkt)
        self.play(FadeIn(ex_cpa, shift=UP * 0.2), run_time=0.9)
        self._finish_seg(t_end)

        # ---- S06: CPA ATTACK ON DETERMINISTIC ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s06_cpa_attack", durs, pad_after=2.7)
        head = swap_cap(self, head, cap("Hệ tất định thua ngay CPA", size=38, color=RED))

        step1 = box_label("1. Chọn m₀ ≠ m₁, nhận  c = Encₖ(m_b)", w=7.6, h=1.1, stroke=BLUE, size=24).move_to([0, 3.2, 0])
        step2 = box_label("2. Hỏi oracle:   c₀ = Encₖ(m₀)", w=7.6, h=1.1, stroke=GOLD, size=24, text_color=GOLD).move_to([0, 1.5, 0])
        branch_l = box_label("c == c₀\n⇒  Đoán b = 0", w=3.5, h=1.45, stroke=GREEN, size=24, text_color=GREEN).move_to([-2.0, -0.7, 0])
        branch_r = box_label("c ≠ c₀\n⇒  Đoán b = 1", w=3.5, h=1.45, stroke=BLUE, size=24, text_color=BLUE).move_to([2.0, -0.7, 0])
        arr_l = Arrow([0, 0.92, 0], [-2.0, 0.08, 0], buff=0.05, color=GREEN, stroke_width=3.0)
        arr_r = Arrow([0, 0.92, 0], [2.0, 0.08, 0], buff=0.05, color=BLUE, stroke_width=3.0)
        win = box_label("Xác suất đoán đúng = 1  (lợi thế 100%)", w=7.4, h=1.05, stroke=RED, size=25, text_color=RED).move_to([0, -2.9, 0])

        self.play(FadeIn(step1, shift=DOWN * 0.15), run_time=1.0)
        self.play(FadeIn(step2, shift=DOWN * 0.15), run_time=1.0)
        self.play(Create(arr_l), Create(arr_r), FadeIn(branch_l), FadeIn(branch_r), run_time=1.2)
        self.play(FadeIn(win, shift=UP * 0.2), run_time=1.0)
        self._finish_seg(t_end)

        # ---- S07: CPA FIX (NONCE / RANDOMNESS) ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s07_cpa_fix", durs, pad_after=2.6)
        head = swap_cap(self, head, cap("Ngẫu nhiên hoá chặn đứng CPA", size=38, color=GREEN))

        same1 = box_label("m₀ + nonce r₁", w=3.3, h=1.0, stroke=BLUE, size=24).move_to([-2.1, 2.3, 0])
        out1 = box_label("c₁ = 9A 3F ...", w=3.3, h=1.0, stroke=GREEN, size=24, text_color=GREEN).move_to([2.1, 2.3, 0])
        same2 = box_label("m₀ + nonce r₂", w=3.3, h=1.0, stroke=BLUE, size=24).move_to([-2.1, 0.5, 0])
        out2 = box_label("c₂ = 4C E1 ...", w=3.3, h=1.0, stroke=GOLD, size=24, text_color=GOLD).move_to([2.1, 0.5, 0])
        ar1 = Arrow(same1.get_right(), out1.get_left(), buff=0.12, color=GREEN, stroke_width=3.2)
        ar2 = Arrow(same2.get_right(), out2.get_left(), buff=0.12, color=GOLD, stroke_width=3.2)
        neq = Text("c₁ ≠ c₂  dù cùng bản rõ m₀!", font=FONT, font_size=28, color=GREEN).move_to([0, -1.2, 0])
        fix_note = para("Mọi chế độ hiện đại (CBC, CTR, AEAD)\nđều dùng IV hoặc nonce không lặp lại.", size=24, color=WHITE, y=-2.6)

        self.play(FadeIn(same1), Create(ar1), FadeIn(out1), run_time=1.2)
        self.play(FadeIn(same2), Create(ar2), FadeIn(out2), run_time=1.2)
        self.play(FadeIn(neq, shift=UP * 0.15), run_time=0.9)
        self.play(FadeIn(fix_note), run_time=0.9)
        self._finish_seg(t_end)

        # ---- S08: CCA INTRO ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s08_cca_intro", durs, pad_after=2.6)
        head = swap_cap(self, head, cap("CCA — Oracle giải mã", size=38, color=RED))

        adv2 = box_label("Kẻ tấn công", w=2.6, h=1.6, stroke=RED, size=24, text_color=RED).move_to([-2.5, 1.5, 0])
        dec_orc = box_label("Oracle Decₖ\n(cấm hỏi c*)", w=3.1, h=1.6, stroke=RED, size=23, text_color=GOLD).move_to([2.3, 1.5, 0])
        ds1 = Arrow(adv2.get_right() + UP * 0.35, dec_orc.get_left() + UP * 0.35, buff=0.12, color=GOLD, stroke_width=3.4)
        ds2 = Arrow(dec_orc.get_left() + DOWN * 0.35, adv2.get_right() + DOWN * 0.35, buff=0.12, color=RED, stroke_width=3.4)
        dl1 = Text("gửi c' ≠ c*", font=FONT, font_size=22, color=GOLD).next_to(ds1, UP, buff=0.12)
        dl2 = Text("nhận Decₖ(c')", font=FONT, font_size=21, color=RED).next_to(ds2, DOWN, buff=0.12)

        real_cca = box_label("Lỗi phần đệm (Padding Oracle)\ncũng là một oracle giải mã!", w=7.2, h=1.35, stroke=GOLD, size=24, text_color=WHITE).move_to([0, -1.7, 0])
        self.play(FadeIn(adv2), FadeIn(dec_orc), run_time=0.9)
        self.play(Create(ds1), FadeIn(dl1), Create(ds2), FadeIn(dl2), run_time=1.1)
        self.play(FadeIn(real_cca, shift=UP * 0.2), run_time=1.0)
        self._finish_seg(t_end)

        # ---- S09: CCA BREAKS OTP ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s09_cca_otp", durs, pad_after=2.7)
        head = swap_cap(self, head, cap("One-time pad thua ngay CCA", size=38, color=RED))

        s_a = box_label("Bản mã gốc:  c* = m ⊕ k = 11111110", w=7.6, h=1.0, stroke=BLUE, size=23).move_to([0, 3.1, 0])
        s_b = box_label("Đảo bit cuối: c' = c* ⊕ 00000001 = 11111111", w=7.6, h=1.0, stroke=GOLD, size=22, text_color=GOLD).move_to([0, 1.7, 0])
        s_c = box_label("Oracle trả:   c' ⊕ k = m ⊕ 00000001 = 01001001", w=7.6, h=1.0, stroke=RED, size=21, text_color=RED).move_to([0, 0.3, 0])
        s_d = box_label("XOR lại với 1  ⇒  m = 01001000  (\"H\")", w=7.6, h=1.05, stroke=GREEN, size=24, text_color=GREEN).move_to([0, -1.2, 0])
        mall = para("Tính dễ uốn: sửa bản mã → bản rõ đổi theo ý muốn", size=24, color=GOLD, y=-2.8)

        self.play(FadeIn(s_a, shift=RIGHT * 0.15), run_time=1.0)
        self.play(FadeIn(s_b, shift=RIGHT * 0.15), run_time=1.0)
        self.play(FadeIn(s_c, shift=RIGHT * 0.15), run_time=1.0)
        self.play(FadeIn(s_d, shift=UP * 0.2), run_time=1.0)
        self.play(FadeIn(mall), run_time=0.9)
        self._finish_seg(t_end)

        # ---- S10: HIERARCHY ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s10_hierarchy", durs, pad_after=2.6)
        head = swap_cap(self, head, cap("Thứ bậc an toàn", size=38, color=GOLD))

        chain = VGroup(
            pill("COA", BLUE, 26),
            Text("⊆", font=FONT, font_size=34, color=WHITE),
            pill("KPA", GREEN, 26),
            Text("⊆", font=FONT, font_size=34, color=WHITE),
            pill("CPA", GOLD, 26),
            Text("⊆", font=FONT, font_size=34, color=WHITE),
            pill("CCA", RED, 26),
        ).arrange(RIGHT, buff=0.14).move_to([0, 2.5, 0])
        fitw(chain, 8.2)

        rule1 = box_label("An toàn trước CCA\n⇒ tự động an toàn trước CPA, KPA, COA", w=7.6, h=1.4, stroke=GREEN, size=24, text_color=GREEN).move_to([0, 0.3, 0])
        rule2 = box_label("Muốn chống CCA: xác thực toàn vẹn\ntrước khi giải mã (AEAD)", w=7.6, h=1.4, stroke=GOLD, size=24, text_color=WHITE).move_to([0, -1.7, 0])

        self.play(FadeIn(chain, shift=DOWN * 0.15), run_time=1.1)
        self.play(FadeIn(rule1, shift=UP * 0.2), run_time=1.0)
        self.play(FadeIn(rule2, shift=UP * 0.2), run_time=1.0)
        self._finish_seg(t_end)

        # ---- S11: OUTRO ----
        wipe(self, keep=(bg, head), rt=0.5)
        t_end = self._start_seg("s11_outro", durs, pad_after=2.4)
        head = swap_cap(self, head, cap("Tóm tắt cốt lõi", size=38, color=GOLD))

        cards = VGroup(
            box_label("COA / KPA: nghe lén & cặp (m, c) có sẵn", w=7.4, h=1.0, stroke=BLUE, size=23),
            box_label("CPA: bắt buộc mã hoá có ngẫu nhiên / nonce", w=7.4, h=1.0, stroke=GOLD, size=23, text_color=GOLD),
            box_label("CCA: bắt buộc xác thực toàn vẹn (AEAD)", w=7.4, h=1.0, stroke=RED, size=23, text_color=RED),
        ).arrange(DOWN, buff=0.45).move_to([0, 0.8, 0])
        tag = para("Luôn nêu rõ: an toàn trong mô hình nào?", size=26, color=GREEN, y=-2.0)

        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.18), run_time=0.85)
        self.play(FadeIn(tag, shift=UP * 0.15), run_time=0.8)
        self._finish_seg(t_end)

        total_t = float(self.renderer.time)
        CUES_OUT.parent.mkdir(parents=True, exist_ok=True)
        CUES_OUT.write_text(json.dumps({"total_sec": round(total_t, 3), "cues": self.cues}, indent=2), encoding="utf-8")
        print(f"RENDERED {REEL_NAME}: {total_t:.2f}s, {len(self.cues)} cues")
