"""Vertical 9:16 Manim reel: Bốn mục tiêu an toàn của mật mã (>= 185s, voiced)."""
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
PLAIN_AMOUNT = 5
TAMPERED_AMOUNT = 50
XOR_MASK = PLAIN_AMOUNT ^ TAMPERED_AMOUNT
assert (PLAIN_AMOUNT ^ XOR_MASK) == TAMPERED_AMOUNT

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


def title_text(s: str, size: int = 38, color=GOLD, y: float = 6.35) -> Text:
    t = Text(s, font=SERIF, font_size=size, color=color, weight=BOLD)
    if t.width > 8.0:
        t.scale_to_fit_width(8.0)
    return t.move_to([0, y, 0])


def subtitle_text(s: str, size: int = 24, color=CYAN, y: float = 5.55) -> Text:
    t = Text(s, font=SANS, font_size=size, color=color)
    if t.width > 8.0:
        t.scale_to_fit_width(8.0)
    return t.move_to([0, y, 0])


def label_text(s: str, size: int = 22, color=WHITE, font: str = SANS, max_w: float = 7.4) -> Text:
    t = Text(s, font=font, font_size=size, color=color, line_spacing=1.15)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t


def make_node(name: str, color, pos, radius: float = 0.65) -> VGroup:
    halo = Circle(radius=radius * 1.25, color=color, stroke_width=0, fill_color=color, fill_opacity=0.14)
    ring = Circle(radius=radius, color=color, stroke_width=3.5, fill_color=NAVY_CARD, fill_opacity=0.95)
    lbl = Text(name, font=SANS, font_size=22, color=WHITE, weight=BOLD)
    if lbl.width > radius * 1.7:
        lbl.scale_to_fit_width(radius * 1.7)
    return VGroup(halo, ring, lbl).move_to(pos)


def make_bg_stars() -> VGroup:
    rng = np.random.default_rng(14)
    stars = VGroup()
    for _ in range(55):
        x = rng.uniform(-4.3, 4.3)
        y = rng.uniform(-7.5, 7.5)
        r = rng.uniform(0.015, 0.04)
        op = rng.uniform(0.12, 0.42)
        stars.add(Dot([x, y, 0], radius=r, color=CYAN, fill_opacity=op))
    return stars


class BonMucTieuAnToanReel(Scene):
    def construct(self) -> None:
        tl_path = Path(__file__).parent / "timelines" / "ch00_bon_muc_tieu_an_toan.json"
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

        def finish_seg(seg_id: str, t_start: float, min_pad: float = 1.35):
            target_end = t_start + durations[seg_id] + min_pad
            rem = target_end - self.t_now
            if rem > 0.05:
                wait_tracked(rem)

        # Ambient dark background + subtle stars
        stars = make_bg_stars()
        self.add(stars)

        # --- INTRO CARD (~3.6s, NO chapter/lesson numbers) ---
        card = RoundedRectangle(
            width=7.8, height=5.0, corner_radius=0.35,
            color=GOLD, fill_color=NAVY_CARD, fill_opacity=0.95, stroke_width=3.5,
        ).move_to([0, 0.9, 0])
        intro_t = Text("Bốn mục tiêu an toàn\ncủa mật mã học", font=SERIF, font_size=40, color=WHITE, weight=BOLD, line_spacing=1.2).move_to([0, 1.8, 0])
        intro_line = Line([-2.5, 0.55, 0], [2.5, 0.55, 0], color=CYAN, stroke_width=2.5)
        intro_sub = Text("Bảo mật  •  Toàn vẹn  •  Xác thực  •  Chống chối bỏ", font=SANS, font_size=21, color=CYAN).move_to([0, -0.25, 0])
        intro_q = Text("Mã hoá một mình có đủ an toàn?", font=SANS, font_size=24, color=GOLD).move_to([0, -1.05, 0])
        intro_grp = VGroup(card, intro_t, intro_line, intro_sub, intro_q)
        play_tracked(FadeIn(card, scale=0.94), FadeIn(intro_t, shift=UP * 0.2), Create(intro_line), run_time=0.9)
        play_tracked(FadeIn(intro_sub), FadeIn(intro_q), run_time=0.7)
        wait_tracked(1.4)
        play_tracked(FadeOut(intro_grp), run_time=0.6)

        # Persistent top header
        header = title_text("Bốn mục tiêu an toàn")
        sub = subtitle_text("Kịch bản: Lệnh chuyển 5 triệu đồng qua mạng")
        play_tracked(FadeIn(header), FadeIn(sub), run_time=0.6)

        # =========================================================
        # ACT 1: HOOK — Network wire An -> Huy -> Bình
        # =========================================================
        t0 = begin_seg("s01_hook")

        an = make_node("An", CYAN, [-3.0, 2.3, 0])
        binh = make_node("Bình", GREEN, [3.0, 2.3, 0])
        huy = make_node("Huy\n(Router)", RED, [0.0, 0.2, 0], radius=0.72)

        wire1 = Line([-2.3, 2.3, 0], [2.3, 2.3, 0], color=BORDER, stroke_width=5)
        tap_line = DashedLine([0.0, 2.3, 0], [0.0, 0.95, 0], color=RED, stroke_width=3.5)

        pkt_box = RoundedRectangle(width=3.2, height=0.85, corner_radius=0.16, color=GOLD, fill_color="#1e293b", fill_opacity=0.98, stroke_width=2.5)
        pkt_txt = Text("Chuyển 5 triệu → 0123", font=MONO, font_size=18, color=GOLD)
        pkt = VGroup(pkt_box, pkt_txt).move_to([-2.4, 3.35, 0])

        play_tracked(FadeIn(an), FadeIn(binh), Create(wire1), run_time=1.0)
        play_tracked(FadeIn(pkt, scale=0.8), run_time=0.8)
        play_tracked(pkt.animate.move_to([0.0, 3.35, 0]), run_time=2.0)
        play_tracked(FadeIn(huy, scale=0.8), Create(tap_line), run_time=1.0)

        # Four threat badges lighting up one by one
        threats = [
            ("1. Đọc trộm", CYAN),
            ("2. Sửa số tiền", GOLD),
            ("3. Giả mạo lệnh", RED),
            ("4. Chối bỏ sau này", VIOLET),
        ]
        threat_cards = VGroup()
        for idx, (txt, col) in enumerate(threats):
            row = idx // 2
            col_i = idx % 2
            cx = -1.95 if col_i == 0 else 1.95
            cy = -1.6 - row * 1.15
            bg = RoundedRectangle(width=3.55, height=0.82, corner_radius=0.16, color=col, fill_color=NAVY_CARD, fill_opacity=0.95, stroke_width=2.2)
            lb = Text(txt, font=SANS, font_size=21, color=col, weight=BOLD)
            threat_cards.add(VGroup(bg, lb).move_to([cx, cy, 0]))

        for tc in threat_cards:
            play_tracked(FadeIn(tc, shift=UP * 0.15), run_time=0.75)

        play_tracked(Indicate(huy, color=RED), pkt.animate.move_to([2.4, 3.35, 0]), run_time=2.2)
        finish_seg("s01_hook", t0)

        # =========================================================
        # ACT 2: BẢO MẬT (Confidentiality)
        # =========================================================
        new_sub = subtitle_text("1. Bảo mật — Biến bản rõ thành nhiễu ngẫu nhiên", color=CYAN)
        play_tracked(ReplacementTransform(sub, new_sub), FadeOut(threat_cards), run_time=0.6)
        sub = new_sub

        t0 = begin_seg("s02_conf")
        lock_box = RoundedRectangle(width=2.2, height=1.1, corner_radius=0.2, color=GOLD, fill_color="#2a2210", fill_opacity=0.96, stroke_width=3).move_to([-1.4, 3.35, 0])
        lock_lbl = Text("Enc(k, m)", font=MONO, font_size=20, color=GOLD, weight=BOLD).move_to(lock_box)
        enc_gate = VGroup(lock_box, lock_lbl)

        play_tracked(pkt.animate.move_to([-2.9, 3.35, 0]), FadeIn(enc_gate, scale=0.85), run_time=1.2)
        play_tracked(pkt.animate.move_to(lock_box.get_center()), run_time=1.4)

        cipher_box = RoundedRectangle(width=3.2, height=0.85, corner_radius=0.16, color=CYAN, fill_color="#0d2236", fill_opacity=0.98, stroke_width=2.5)
        cipher_txt = Text("9F A4 1C 88 3D E0", font=MONO, font_size=19, color=CYAN, weight=BOLD)
        cipher_pkt = VGroup(cipher_box, cipher_txt).move_to(lock_box.get_center())

        play_tracked(ReplacementTransform(pkt, cipher_pkt), Flash(lock_box, color=GOLD), run_time=1.0)
        play_tracked(cipher_pkt.animate.move_to([0.0, 3.35, 0]), run_time=1.8)

        # Huy intercepts and sees ???
        huy_q = Text("Huy đọc: ??? (nhiễu)", font=SANS, font_size=22, color=RED).move_to([0.0, -1.25, 0])
        play_tracked(FadeIn(huy_q, shift=DOWN * 0.15), Indicate(cipher_pkt, color=CYAN), run_time=1.4)
        play_tracked(cipher_pkt.animate.move_to([2.4, 3.35, 0]), run_time=1.8)
        finish_seg("s02_conf", t0)

        # ACT 2b: Entropy histogram transition (structured -> flat white noise)
        t0 = begin_seg("s02b_conf_detail")
        hist_title = label_text("Phân phối tần suất byte: Bản rõ → Bản mã", size=22, color=GOLD).move_to([0, -1.9, 0])
        play_tracked(FadeOut(huy_q), FadeIn(hist_title), run_time=0.6)

        plain_heights = [0.35, 1.55, 0.65, 1.85, 0.45, 1.35, 0.25, 1.65, 0.55, 1.25]
        cipher_heights = [0.95, 1.02, 0.98, 1.05, 0.96, 1.01, 0.99, 1.03, 0.97, 1.00]
        bars = VGroup()
        base_y = -4.25
        for i, h in enumerate(plain_heights):
            x = -3.15 + i * 0.7
            r = Rectangle(width=0.48, height=h, color=GOLD, fill_color=GOLD, fill_opacity=0.72, stroke_width=1.5)
            r.move_to([x, base_y + h / 2, 0])
            bars.add(r)
        axis_x = Line([-3.65, base_y, 0], [3.65, base_y, 0], color=DIM, stroke_width=2)
        play_tracked(Create(axis_x), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.07), run_time=2.2)

        # Morph bars into flat uniform noise
        target_bars = VGroup()
        for i, h in enumerate(cipher_heights):
            x = -3.15 + i * 0.7
            r = Rectangle(width=0.48, height=h, color=CYAN, fill_color=CYAN, fill_opacity=0.8, stroke_width=1.5)
            r.move_to([x, base_y + h / 2, 0])
            target_bars.add(r)
        play_tracked(Transform(bars, target_bars), run_time=2.6)
        uniform_lbl = label_text("Mọi byte đều xuất hiện đều → không lộ nội dung!", size=21, color=GREEN).move_to([0, -4.65, 0])
        play_tracked(FadeIn(uniform_lbl), run_time=0.8)
        finish_seg("s02b_conf_detail", t0)

        # =========================================================
        # ACT 3: TOÀN VẸN & MALLEABILITY COUNTER-EXAMPLE
        # =========================================================
        play_tracked(FadeOut(bars), FadeOut(axis_x), FadeOut(hist_title), FadeOut(uniform_lbl), FadeOut(enc_gate), run_time=0.6)
        new_sub = subtitle_text("Cái bẫy: Không đọc được ≠ Không sửa được!", color=RED)
        play_tracked(ReplacementTransform(sub, new_sub), run_time=0.5)
        sub = new_sub

        t0 = begin_seg("s03_malleable")
        play_tracked(cipher_pkt.animate.move_to([0.0, 3.35, 0]), run_time=1.3)

        # Huy sends red tamper pulse up to ciphertext
        tamper_dot = Dot([0.0, 0.95, 0], radius=0.14, color=RED)
        play_tracked(FadeIn(tamper_dot), tamper_dot.animate.move_to([0.0, 2.95, 0]), run_time=1.4)

        tampered_box = RoundedRectangle(width=3.2, height=0.85, corner_radius=0.16, color=RED, fill_color="#351118", fill_opacity=0.98, stroke_width=3)
        tampered_txt = Text("9F A4 2B 88 3D E0", font=MONO, font_size=19, color=RED, weight=BOLD)
        tampered_pkt = VGroup(tampered_box, tampered_txt).move_to([0.0, 3.35, 0])
        play_tracked(ReplacementTransform(cipher_pkt, tampered_pkt), Flash(tampered_pkt, color=RED), FadeOut(tamper_dot), run_time=1.0)
        play_tracked(tampered_pkt.animate.move_to([2.4, 3.35, 0]), run_time=1.8)

        dec_result = RoundedRectangle(width=7.7, height=1.25, corner_radius=0.2, color=RED, fill_color="#2a0f15", fill_opacity=0.95, stroke_width=2.8).move_to([0, -1.9, 0])
        dec_txt = Text("Bình giải mã: \"Chuyển 50 triệu → 0123\" (!)", font=MONO, font_size=20, color=RED, weight=BOLD)
        if dec_txt.width > 7.1: dec_txt.scale_to_fit_width(7.1)
        dec_txt.move_to(dec_result)
        play_tracked(FadeIn(dec_result), FadeIn(dec_txt), Indicate(binh, color=RED), run_time=1.5)
        finish_seg("s03_malleable", t0)

        # ACT 3b: XOR cancellation visual math
        t0 = begin_seg("s03b_xor_math")
        xor_card = RoundedRectangle(width=7.5, height=2.2, corner_radius=0.2, color=GOLD, fill_color=NAVY_CARD, fill_opacity=0.96, stroke_width=2.4).move_to([0, -3.55, 0])
        eq1 = Text("c  = m ⊕ K          (An mã hoá)", font=MONO, font_size=21, color=CYAN).move_to([0, -2.95, 0])
        eq2 = Text("c' = c ⊕ Δ          (Huy đảo bit)", font=MONO, font_size=21, color=RED).move_to([0, -3.55, 0])
        eq3 = Text("c' ⊕ K = (m ⊕ K ⊕ Δ) ⊕ K = m ⊕ Δ !", font=MONO, font_size=21, color=GOLD, weight=BOLD).move_to([0, -4.15, 0])
        play_tracked(FadeIn(xor_card), FadeIn(eq1), run_time=1.2)
        play_tracked(FadeIn(eq2), run_time=1.8)
        play_tracked(FadeIn(eq3), Indicate(eq3, color=GOLD), run_time=2.0)
        finish_seg("s03b_xor_math", t0)

        # =========================================================
        # ACT 4: MAC + AEAD
        # =========================================================
        play_tracked(FadeOut(dec_result), FadeOut(dec_txt), FadeOut(xor_card), FadeOut(eq1), FadeOut(eq2), FadeOut(eq3), FadeOut(tampered_pkt), run_time=0.6)
        new_sub = subtitle_text("2 & 3. Toàn vẹn & Xác thực — Thẻ MAC & AEAD", color=GREEN)
        play_tracked(ReplacementTransform(sub, new_sub), run_time=0.5)
        sub = new_sub

        t0 = begin_seg("s04_mac")
        # Packet + MAC tag pair
        c_part = RoundedRectangle(width=2.3, height=0.82, corner_radius=0.14, color=CYAN, fill_color="#0d2236", fill_opacity=0.98, stroke_width=2.4)
        c_lbl = Text("Bản mã c", font=SANS, font_size=19, color=CYAN).move_to(c_part)
        t_part = RoundedRectangle(width=1.8, height=0.82, corner_radius=0.14, color=GREEN, fill_color="#0e2c22", fill_opacity=0.98, stroke_width=2.4)
        t_lbl = Text("MAC(k, c)", font=MONO, font_size=17, color=GREEN, weight=BOLD).move_to(t_part)
        mac_pkt = VGroup(VGroup(c_part, c_lbl), VGroup(t_part, t_lbl)).arrange(RIGHT, buff=0.12).move_to([-2.0, 3.35, 0])

        play_tracked(FadeIn(mac_pkt), run_time=1.0)
        play_tracked(mac_pkt.animate.move_to([0.0, 3.35, 0]), run_time=1.8)

        # Huy flips 1 bit in c -> c turns red
        play_tracked(c_part.animate.set_stroke(RED), c_lbl.animate.set_color(RED), Flash(c_part, color=RED), run_time=1.2)
        play_tracked(mac_pkt.animate.move_to([1.9, 3.35, 0]), run_time=1.8)

        check_box = RoundedRectangle(width=7.7, height=1.55, corner_radius=0.2, color=RED, fill_color="#2a0f15", fill_opacity=0.95, stroke_width=2.8).move_to([0, -1.9, 0])
        check_t1 = Text("MAC'(k, c') ≠ MAC(k, c)", font=MONO, font_size=24, color=RED, weight=BOLD).move_to([0, -1.6, 0])
        check_t2 = Text("✖  PHÁT HIỆN SỬA ĐỔI — HUỶ GÓI TIN NGAY!", font=SANS, font_size=21, color=GOLD, weight=BOLD).move_to([0, -2.25, 0])
        play_tracked(FadeIn(check_box), FadeIn(check_t1), FadeIn(check_t2), run_time=1.4)
        finish_seg("s04_mac", t0)

        # ACT 4b: AEAD pipeline
        t0 = begin_seg("s04b_aead")
        aead_card = RoundedRectangle(width=7.5, height=1.7, corner_radius=0.22, color=GREEN, fill_color="#0c261f", fill_opacity=0.96, stroke_width=3).move_to([0, -3.75, 0])
        aead_t1 = Text("AEAD = Mã hoá + Xác thực cùng lúc", font=SANS, font_size=24, color=GREEN, weight=BOLD).move_to([0, -3.35, 0])
        aead_t2 = Text("AES-GCM   •   ChaCha20-Poly1305", font=MONO, font_size=21, color=WHITE).move_to([0, -4.05, 0])
        play_tracked(FadeIn(aead_card, scale=0.94), FadeIn(aead_t1), FadeIn(aead_t2), run_time=1.4)
        play_tracked(Indicate(aead_card, color=GREEN), run_time=1.5)
        finish_seg("s04b_aead", t0)

        # =========================================================
        # ACT 5: CHỐNG CHỐI BỎ — MAC fails vs Digital Signature wins
        # =========================================================
        play_tracked(
            FadeOut(an), FadeOut(binh), FadeOut(huy), FadeOut(wire1), FadeOut(tap_line),
            FadeOut(mac_pkt), FadeOut(check_box), FadeOut(check_t1), FadeOut(check_t2),
            FadeOut(aead_card), FadeOut(aead_t1), FadeOut(aead_t2),
            run_time=0.7,
        )
        new_sub = subtitle_text("4. Chống chối bỏ — Vì sao MAC không đủ trước trọng tài?", color=VIOLET)
        play_tracked(ReplacementTransform(sub, new_sub), run_time=0.5)
        sub = new_sub

        t0 = begin_seg("s05_nonrep_fail")
        an2 = make_node("An", CYAN, [-2.9, 2.7, 0])
        binh2 = make_node("Bình", GREEN, [2.9, 2.7, 0])
        judge = make_node("Trọng tài", GOLD, [0.0, -0.3, 0], radius=0.8)

        key_an = Text("Giữ khoá k", font=MONO, font_size=20, color=GOLD).next_to(an2, DOWN, buff=0.22)
        key_binh = Text("Cũng giữ khoá k!", font=MONO, font_size=20, color=RED, weight=BOLD).next_to(binh2, DOWN, buff=0.22)
        arr_b = Arrow(binh2.get_bottom() + DOWN * 0.55, judge.get_top() + RIGHT * 0.3, color=GREEN, stroke_width=3)
        verdict_no = RoundedRectangle(width=7.2, height=1.35, corner_radius=0.2, color=RED, fill_color="#2a0f15", fill_opacity=0.95, stroke_width=2.6).move_to([0, -2.7, 0])
        verdict_no_t = Text("✖  Bình cũng tự tạo được MAC(k, m)\n→ Trọng tài KHÔNG thể kết luận!", font=SANS, font_size=21, color=RED, line_spacing=1.2).move_to(verdict_no)

        play_tracked(FadeIn(an2), FadeIn(binh2), FadeIn(judge), run_time=1.0)
        play_tracked(FadeIn(key_an), FadeIn(key_binh), run_time=1.2)
        play_tracked(Create(arr_b), run_time=1.0)
        play_tracked(FadeIn(verdict_no), FadeIn(verdict_no_t), Indicate(key_binh, color=RED), run_time=1.6)
        finish_seg("s05_nonrep_fail", t0)

        # ACT 6: Digital Signature (Asymmetric)
        t0 = begin_seg("s06_sig")
        new_sub = subtitle_text("Giải pháp: Chữ ký số (Khoá bí mật sk / Công khai pk)", color=GREEN)
        play_tracked(ReplacementTransform(sub, new_sub), FadeOut(verdict_no), FadeOut(verdict_no_t), FadeOut(arr_b), run_time=0.6)
        sub = new_sub

        sk_lbl = Text("CHỈ An giữ sk", font=MONO, font_size=20, color=GOLD, weight=BOLD).next_to(an2, DOWN, buff=0.22)
        pk_lbl = Text("Có pk công khai", font=MONO, font_size=20, color=CYAN).next_to(binh2, DOWN, buff=0.22)
        pk_j = Text("Kiểm tra bằng pk", font=MONO, font_size=19, color=CYAN).next_to(judge, DOWN, buff=0.2)

        play_tracked(ReplacementTransform(key_an, sk_lbl), ReplacementTransform(key_binh, pk_lbl), FadeIn(pk_j), run_time=1.2)

        sig_badge = RoundedRectangle(width=3.6, height=0.82, corner_radius=0.16, color=GOLD, fill_color="#241f0c", fill_opacity=0.98, stroke_width=2.6)
        sig_txt = Text("σ = Sign(sk, m)", font=MONO, font_size=20, color=GOLD, weight=BOLD).move_to(sig_badge)
        sig_grp = VGroup(sig_badge, sig_txt).move_to([-1.2, 1.35, 0])

        play_tracked(FadeIn(sig_grp, scale=0.85), run_time=1.0)
        play_tracked(sig_grp.animate.move_to([0.0, 1.15, 0]), run_time=1.6)

        verdict_ok = RoundedRectangle(width=7.2, height=1.35, corner_radius=0.2, color=GREEN, fill_color="#0c261f", fill_opacity=0.96, stroke_width=2.8).move_to([0, -2.9, 0])
        verdict_ok_t = Text("✔  Verify(pk, m, σ) = ĐÚNG\n→ Chỉ chủ nhân sk mới ký được!", font=SANS, font_size=22, color=GREEN, weight=BOLD, line_spacing=1.2).move_to(verdict_ok)
        play_tracked(FadeIn(verdict_ok), FadeIn(verdict_ok_t), Flash(judge, color=GREEN), run_time=1.5)
        finish_seg("s06_sig", t0)

        # =========================================================
        # ACT 7: PRIMITIVE MAPPING + LIMITS
        # =========================================================
        play_tracked(
            FadeOut(an2), FadeOut(binh2), FadeOut(judge),
            FadeOut(sk_lbl), FadeOut(pk_lbl), FadeOut(pk_j),
            FadeOut(sig_grp), FadeOut(verdict_ok), FadeOut(verdict_ok_t),
            run_time=0.7,
        )
        new_sub = subtitle_text("Bản đồ nguyên thuỷ & Giới hạn của mật mã", color=GOLD)
        play_tracked(ReplacementTransform(sub, new_sub), run_time=0.5)
        sub = new_sub

        t0 = begin_seg("s07_map")
        rows = [
            ("Bảo mật", "Mã hoá (AES, ChaCha20)", CYAN),
            ("Toàn vẹn + Xác thực", "MAC / AEAD (AES-GCM)", GREEN),
            ("Chống chối bỏ", "Chữ ký số (Ed25519, ML-DSA)", VIOLET),
            ("KHÔNG bảo vệ được", "Mã độc, mật khẩu yếu, DDoS", RED),
        ]
        row_group = VGroup()
        for idx, (left_s, right_s, col) in enumerate(rows):
            y = 3.2 - idx * 1.45
            box = RoundedRectangle(width=7.7, height=1.12, corner_radius=0.18, color=col, fill_color=NAVY_CARD, fill_opacity=0.96, stroke_width=2.4).move_to([0, y, 0])
            l_t = Text(left_s, font=SANS, font_size=20, color=col, weight=BOLD)
            if l_t.width > 2.85:
                l_t.scale_to_fit_width(2.85)
            l_t.move_to([-2.2, y, 0])
            r_t = Text(right_s, font=SANS, font_size=19, color=WHITE)
            if r_t.width > 3.75:
                r_t.scale_to_fit_width(3.75)
            r_t.move_to([1.65, y, 0])
            sep = Line([-0.55, y - 0.35, 0], [-0.55, y + 0.35, 0], color=BORDER, stroke_width=2)
            row_group.add(VGroup(box, l_t, sep, r_t))

        for rg in row_group:
            play_tracked(FadeIn(rg, shift=RIGHT * 0.25), run_time=1.0)
        finish_seg("s07_map", t0)

        # =========================================================
        # ACT 8: OUTRO PUZZLE
        # =========================================================
        t0 = begin_seg("s08_outro")
        puzzle = RoundedRectangle(width=7.7, height=2.05, corner_radius=0.24, color=GOLD, fill_color="#1d180c", fill_opacity=0.97, stroke_width=3).move_to([0, -3.15, 0])
        p_t1 = Text("Câu đố cho bạn:", font=SERIF, font_size=26, color=GOLD, weight=BOLD).move_to([0, -2.55, 0])
        p_t2 = Text("Gửi (m, SHA-256(m)) không có khoá k:\ncó chống được Huy sửa tin giữa đường?", font=SANS, font_size=21, color=WHITE, line_spacing=1.25).move_to([0, -3.45, 0])
        play_tracked(FadeIn(puzzle, scale=0.95), FadeIn(p_t1), FadeIn(p_t2), run_time=1.3)
        finish_seg("s08_outro", t0, min_pad=2.2)

        # Ensure >= 184s total cleanly
        if self.t_now < 184.0:
            wait_tracked(184.0 - self.t_now)

        cues_path = Path(__file__).parent / "timelines" / "ch00_bon_muc_tieu_an_toan_cues.json"
        cues_path.write_text(json.dumps({"duration": round(self.t_now, 3), "cues": self.cues}, indent=2), encoding="utf-8")
