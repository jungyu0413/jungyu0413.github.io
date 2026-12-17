#!/usr/bin/env python3
"""Generate JunGyu Lee CV PDF from homepage content."""

from pathlib import Path

from fpdf import FPDF

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "JunGyu_Lee_CV.pdf"

FONT_DIR = Path("/System/Library/Fonts/Supplemental")
ACCENT = (9, 105, 218)  # homepage link blue
INK = (0, 0, 0)
HEAD = (35, 45, 60)
MUTED = (90, 93, 105)
FAINT = (130, 133, 145)
ME = "JunGyu Lee"  # bolded wherever it appears in an author list


class CV(FPDF):
    def __init__(self):
        super().__init__(format="A4", unit="mm")
        self.left = 18
        self.right = 192
        self.content_w = self.right - self.left
        self.set_margins(self.left, 14, 210 - self.right)
        self.set_auto_page_break(auto=True, margin=13)
        self.add_font("cv", "", FONT_DIR / "Arial.ttf")
        self.add_font("cv", "B", FONT_DIR / "Arial Bold.ttf")
        self.add_font("cv", "I", FONT_DIR / "Arial Italic.ttf")
        self.add_font("cv", "BI", FONT_DIR / "Arial Bold Italic.ttf")

    # ---- helpers -------------------------------------------------------
    def set_body(self, size=10):
        self.set_font("cv", "", size)

    def set_bold(self, size=10):
        self.set_font("cv", "B", size)

    def set_italic(self, size=10):
        self.set_font("cv", "I", size)

    def line_text(self, w, h, text, **kwargs):
        """multi_cell that always returns to the left margin and never justifies."""
        self.multi_cell(w, h, text, align="L", new_x="LMARGIN", new_y="NEXT", **kwargs)

    def ensure_space(self, h):
        """Start a new page if fewer than h mm remain, so headings stay with their first entry."""
        if self.get_y() + h > self.page_break_trigger:
            self.add_page()

    # ---- blocks --------------------------------------------------------
    def section_title(self, title: str, note: str = ""):
        self.ensure_space(30)
        self.ln(3.5)
        self.set_bold(11)
        self.set_text_color(*HEAD)
        self.cell(0, 7, title.upper(), new_x="LMARGIN", new_y="NEXT")
        y = self.get_y()
        self.set_draw_color(*ACCENT)
        self.set_line_width(0.6)
        self.line(self.left, y, self.left + 34, y)
        if note:
            self.set_body(8.5)
            self.set_text_color(*FAINT)
            self.set_xy(self.left + 38, y - 5)
            self.cell(0, 4, note, new_x="LMARGIN", new_y="NEXT")
            self.set_y(y)
        self.ln(3)
        self.set_text_color(*INK)

    def body_text(self, text: str, size=10, bold=False):
        self.set_font("cv", "B" if bold else "", size)
        self.line_text(self.content_w, 4.8, text)

    def bullet_item(self, title: str, subtitle: str = "", right: str = ""):
        """Bold title with an optional right-aligned date, then a muted subtitle."""
        self.ensure_space(14)
        self.set_bold(10)
        if right:
            self.set_body(9.5)
            rw = self.get_string_width(right) + 1
            self.set_bold(10)
            self.cell(self.content_w - rw, 5, f"• {title}")
            self.set_body(9.5)
            self.set_text_color(*FAINT)
            self.cell(rw, 5, right, align="R", new_x="LMARGIN", new_y="NEXT")
            self.set_text_color(*INK)
        else:
            self.line_text(self.content_w, 5, f"• {title}")
        if subtitle:
            self.set_body(9.5)
            self.set_x(self.left + 3)
            self.set_text_color(*MUTED)
            self.line_text(self.content_w - 3, 4.6, subtitle)
            self.set_text_color(*INK)
        self.ln(1.6)

    def media_item(self, title: str, source: str, label: str, url: str):
        """Title on one line, then the outlet/date and a clickable label on the next."""
        self.ensure_space(14)
        self.set_bold(10)
        self.line_text(self.content_w, 5, f"• {title}")
        self.set_x(self.left + 3)
        self.set_body(9.5)
        self.set_text_color(*MUTED)
        self.write(4.6, f"{source}  ·  ")
        self.set_text_color(*ACCENT)
        self.write(4.6, label, link=url)
        self.set_text_color(*INK)
        self.ln(4.6)
        self.ln(1.6)

    def links_width(self, links, size, sep):
        self.set_body(size)
        w = sum(self.get_string_width(label) for label, _ in links)
        w += self.get_string_width(sep) * (len(links) - 1)
        return w

    def write_links(self, links, size=9, h=4.2, sep="  ·  "):
        """Clickable labels laid out with cells so a label never breaks across lines."""
        self.set_body(size)
        for i, (label, url) in enumerate(links):
            if i:
                self.set_text_color(*FAINT)
                self.cell(self.get_string_width(sep), h, sep)
            self.set_text_color(*ACCENT)
            self.cell(self.get_string_width(label), h, label, link=url)
        self.set_text_color(*INK)

    def link_row(self, links, size=9, h=4.2, sep="  ·  "):
        """Short clickable labels instead of printing full URLs."""
        self.write_links(links, size, h, sep)
        self.ln(h)

    def year_heading(self, label: str):
        self.ensure_space(26)
        self.ln(1.2)
        self.set_bold(10.5)
        self.set_text_color(*HEAD)
        self.cell(0, 5.5, label, new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(*INK)
        self.ln(1)

    def authors_line(self, authors: str, size=9.5, h=4.4):
        for i, part in enumerate(authors.split(ME)):
            if i:
                self.set_bold(size)
                self.write(h, ME)
            self.set_body(size)
            self.write(h, part)
        self.ln(h)

    def publication(self, title: str, authors: str, venue: str, links=()):
        """Title, authors, then venue with the links right-aligned on the same line when they fit."""
        self.ensure_space(16)
        self.set_bold(10)
        self.line_text(self.content_w, 4.6, title)
        self.authors_line(authors)
        self.set_italic(9.5)
        vw = self.get_string_width(venue)
        lw = self.links_width(links, 9, "  ·  ") if links else 0
        self.set_italic(9.5)
        self.set_text_color(*MUTED)
        if links and vw + lw + 6 <= self.content_w:
            self.cell(vw + 1, 4.4, venue)
            self.set_x(self.right - lw - 1)
            self.write_links(links, 9, 4.4)
            self.ln(4.4)
        else:
            self.line_text(self.content_w, 4.4, venue)
            self.set_text_color(*INK)
            if links:
                self.link_row(links, 9, 4.4)
        self.set_text_color(*INK)
        self.ln(2.4)


def build_cv() -> CV:
    pdf = CV()
    pdf.add_page()

    # Header
    pdf.set_bold(22)
    pdf.cell(0, 10, "JunGyu Lee", new_x="LMARGIN", new_y="NEXT")
    pdf.set_body(11)
    pdf.set_text_color(*MUTED)
    pdf.cell(0, 6, "Ph.D. Student, Artificial Intelligence", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "Graduate School of Artificial Intelligence, Yonsei University", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.link_row([
        ("jungyu.lee@yonsei.ac.kr", "mailto:jungyu.lee@yonsei.ac.kr"),
        ("jungyu0413.github.io", "https://jungyu0413.github.io/"),
        ("GitHub", "https://github.com/jungyu0413"),
        ("Google Scholar", "https://scholar.google.com/citations?user=fAaH1PIAAAAJ"),
        ("LinkedIn", "https://www.linkedin.com/in/jungyu-lee-0315sb/"),
    ], size=9.5, h=4.5, sep="   |   ")
    pdf.ln(1)

    # Research interests
    pdf.section_title("Research Interests")
    pdf.body_text("Crowd Generation, Social Robot Navigation, World Models")

    # Education
    pdf.section_title("Education")
    pdf.bullet_item(
        "Ph.D. in Engineering, Artificial Intelligence",
        "Yonsei University, Seoul, Korea  ·  Advisor: Prof. Hae-Gon Jeon, Visual AI Lab",
    )
    pdf.bullet_item(
        "M.S. in AI Robotics",
        "KIST School, University of Science and Technology (UST)  ·  Advisor: Prof. Gi Pyo Nam, VIG",
    )
    pdf.bullet_item(
        "B.S. in Big Data Analytics",
        "Kookmin University, Seoul, Korea",
    )

    # Experience
    pdf.section_title("Experience")
    pdf.bullet_item("AI Researcher", "Seoul National University Hospital (SNUH)", "Jun 2025 – Nov 2025")
    pdf.bullet_item("AI Researcher", "Korea Institute of Science and Technology (KIST)", "Jan 2023 – Jun 2025")
    pdf.bullet_item("Research Internship", "Asan Medical Center (AMC)", "Aug 2021 – Nov 2021")

    # Publications
    pdf.section_title("Publications", note="* equal contribution")

    pdf.year_heading("Under Review")
    pdf.publication(
        "Attribute-Aware Crowd Generation",
        "JunGyu Lee*, Chaemin Hwang*, Jisu Shin, Seunghyun Shin, Hae-Gon Jeon",
        "arXiv preprint, arXiv:2611.37014, 2026",
        [("Project", "https://jungyu0413.github.io/ACG/"), ("arXiv", "https://arxiv.org/abs/2611.37014"), ("Code", "https://github.com/jungyu0413/ACG")],
    )
    pdf.publication(
        "Controllable Crowd Generation through World-Model Planning",
        "JunGyu Lee, Jisu Shin, Seunghyun Shin, Hae-Gon Jeon",
        "arXiv preprint, arXiv:2610.09438, 2026",
        [("Project", "https://jungyu0413.github.io/Ctrl-CWM/"), ("arXiv", "https://arxiv.org/abs/2610.09438"), ("Code", "https://github.com/jungyu0413/Ctrl-CWM")],
    )
    pdf.publication(
        "ε̃: Does Initial Noise Induce Directional Bias in Vision-Language-Action Models?",
        "Junmyeong Lee, Dongmin Shin, Wooseok Jeon, JunGyu Lee, Seunghyun Shin, Hae-Gon Jeon",
        "arXiv preprint, arXiv:2611.33816, 2026",
        [("Project", "https://june65.github.io/Epsilon-Tilde/"), ("arXiv", "https://arxiv.org/abs/2611.33816"), ("Code", "https://github.com/june65/Epsilon-Tilde")],
    )
    pdf.publication(
        "IORA: Irregular Object Immobilization under Restricted Actuation",
        "Sang-Hun Han, Changyeon Won, JunGyu Lee, Min-Gyu Park, Hae-Gon Jeon",
        "arXiv preprint, arXiv:2610.30969, 2026",
        [("Project", "https://sanghunhan92.github.io/conference/IORA/"), ("arXiv", "https://arxiv.org/abs/2610.30969")],
    )

    pdf.year_heading("2027")
    pdf.publication(
        "Revisiting Numerical Forecasting Models for Language-Based Trajectory Prediction",
        "JunGyu Lee, Inhwan Bae, Hae-Gon Jeon",
        "International Conference on Learning Representations (ICLR), 2027",
        [("Project", "https://jungyu0413.github.io/MoRE/"), ("arXiv", "https://arxiv.org/abs/2610.07954"), ("Code", "https://github.com/jungyu0413/MoRE")],
    )
    pdf.publication(
        "Skeleton-Guided Progressive Test-Time Adaptation for Thin Curvilinear Structures",
        "Boa Jang*, JunGyu Lee*, Gwanho Lee, Jinwook Choi, Young-Gon Kim",
        "AAAI Conference on Artificial Intelligence (AAAI), 2027",
        [("Project", "https://boa-jang.github.io/SGP-TTA/"), ("arXiv", "https://arxiv.org/abs/2610.11104"), ("Code", "https://github.com/Boa-Jang/SGPTTA")],
    )

    pdf.year_heading("2026")
    pdf.publication(
        "ComPose: When to Trust Hands for Object Pose Tracking",
        "Jisu Shin, Junoh Lee, JunGyu Lee, Inhwan Bae, Dohyeon Lee, Hokyun Im, Youngwoon Lee, Hae-Gon Jeon",
        "Conference on Neural Information Processing Systems (NeurIPS), 2026",
        [("Project", "https://jsshin.com/ComPose/"), ("arXiv", "https://arxiv.org/abs/2605.23523")],
    )
    pdf.publication(
        "Distilling Temporal Coherence into 2D Networks for TRUS Prostate Video Segmentation",
        "Dong Yeong Kim*, JunGyu Lee*, Jaewon Choi, June Young Seo, Myeongseop Kim, Jinwook Choi, Taek Min Kim, Young-Gon Kim",
        "Medical Image Computing and Computer-Assisted Intervention (MICCAI), 2026",
        [("Project", "https://dydevelop.github.io/DTC-TRUS/"), ("Paper", "https://papers.miccai.org/miccai-2026/0295-Paper0460.html"), ("arXiv", "https://arxiv.org/abs/2606.31198"),
         ("Code", "https://github.com/DYDevelop/DTC-TRUS")],
    )
    pdf.publication(
        "PSCT-Net: Geometry-Aware Pediatric Skull CT Reconstruction via Differentiable Back-Projection and Attention-Guided Refinement",
        "Dong Yeong Kim, Jaewon Choi, Youmin Shin, JunGyu Lee, Myeongseop Kim, Jinwook Choi, Joo Whan Kim, Young-Gon Kim",
        "MICCAI Workshops (PedAItrics), 2026",
        [("Project", "https://dydevelop.github.io/PSCT-Net/"), ("Paper", "https://papers.miccai.org/miccai-2026-sat/PedAItrics_004.html"), ("arXiv", "https://arxiv.org/abs/2606.19867"),
         ("Code", "https://github.com/DYDevelop/PSCT-Net")],
    )

    pdf.year_heading("2025")
    pdf.publication(
        "V-NAW: Video-based Noise-aware Adaptive Weighting for Facial Expression Recognition",
        "JunGyu Lee, Kunyoung Lee, Haesol Park, Ig-Jae Kim, Gi Pyo Nam",
        "Computer Vision and Pattern Recognition Workshops (CVPRW), 2025",
        [("Project", "https://jungyu0413.github.io/V-NAW/"), ("Paper", "https://openaccess.thecvf.com/content/CVPR2025W/ABAW/html/Lee_V-NAW_Video-based_Noise-aware_Adaptive_Weighting_for_Facial_Expression_Recognition_CVPRW_2025_paper.html"), ("arXiv", "https://arxiv.org/abs/2503.15970"), ("Code", "https://github.com/jungyu0413/V-NAW")],
    )
    pdf.publication(
        "Navigating Label Ambiguity for Facial Expression Recognition in the Wild",
        "JunGyu Lee*, Yeji Choi*, Haksub Kim, Ig-Jae Kim, Gi Pyo Nam",
        "AAAI Conference on Artificial Intelligence (AAAI), 2025",
        [("Project", "https://jungyu0413.github.io/NLA/"), ("Paper", "https://ojs.aaai.org/index.php/AAAI/article/view/32476"), ("arXiv", "https://arxiv.org/abs/2502.09993"), ("Code", "https://github.com/jungyu0413/NLA")],
    )

    pdf.year_heading("2024")
    pdf.publication(
        "Study on Facial Composite Feature Analysis for Determining Subject Anxiety Levels on Low-Power Computing Modules",
        "JunGyu Lee, Sanghyun Alex Lee, Gi Pyo Nam",
        "IEIE Summer Annual Conference, 2024",
        [("Project", "https://jungyu0413.github.io/Eye_Blink_Detection/"), ("Paper", "https://www.dbpia.co.kr/Journal/articleDetail?nodeId=NODE11890880"), ("Code", "https://github.com/jungyu0413/Eye_Blink_Detection")],
    )

    # Awards
    pdf.section_title("Honors & Awards")
    pdf.bullet_item("Top 5 Placement, 8th ABAW Competition @ CVPR Workshop", right="2025")
    pdf.bullet_item("Best Paper Award, KIST Convergence Conference", "Korea Institute of Science and Technology (KIST)", "2024")
    pdf.bullet_item("Outstanding Technology Award, AI-Robotics Research Division", "Korea Institute of Science and Technology (KIST)", "2024")

    # Selected projects
    pdf.section_title("Selected Projects")
    pdf.bullet_item(
        "Expression Recognition App",
        "PyQt-based facial expression recognition from images, videos, or real-time webcam",
    )
    pdf.bullet_item(
        "Realtime FER / VA Estimation / Eye Blink Detection / Face Detector",
        "Real-time facial analysis pipelines for expression, affect, and behavioral monitoring",
    )

    # Media
    pdf.section_title("Media")
    pdf.media_item(
        "AI, Reading Inner Feelings",
        "Chosun Ilbo · Jul 2023",
        "Article", "https://www.chosun.com/economy/science/2023/07/27/CTQOEOWBRRFHBKFVO7P34P5QGM/",
    )
    pdf.media_item(
        "On-site Verification: Drugs, from Inflow to Distribution — Can They Be Stopped?",
        "MBC Newsdesk · May 2023",
        "Video", "https://www.youtube.com/watch?v=v42dA6POA84&t=144s",
    )
    pdf.media_item(
        "Customs' Cutting-Edge Detection Technology on the Front Line of the 'War on Drugs'",
        "JTBC News (D:Issue) · Apr 2023",
        "Video", "https://www.youtube.com/watch?v=Ey1pFt8AXhQ&t=31s",
    )

    return pdf


def main():
    pdf = build_cv()
    pdf.output(str(OUTPUT))
    print(f"Generated: {OUTPUT} ({pdf.pages_count} pages)")


if __name__ == "__main__":
    main()
