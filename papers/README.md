# Paper materials

One folder per paper, with the same file names in every folder. The website itself lives at the repository root
(`index.html`, `style.css`, `script.js`, `favicon.svg`, `profile/`, `thumbs/`, `JunGyu_Lee_CV.pdf`, `generate_cv.py`);
nothing in `papers/` is loaded by the site.

| File | Content | In git |
|:--|:--|:-:|
| `paper.pdf` | paper (submission or camera-ready copy) | no |
| `appendix.pdf` | supplementary material | no |
| `demo.mp4` | demonstration video | yes |
| `slides.pptx`, `slides_media/` | slides and their extracted media | no |
| `code/` | local copy of the source code (the public code is in the paper's GitHub repository) | no |
| `media/` | older teaser clips and figures used on earlier versions of the homepage | yes |

| Paper | Contents |
|:--|:--|
| `ACG/` | paper.pdf, appendix.pdf, demo.mp4, code/ |
| `Ctrl-CWM/` | paper.pdf, demo.mp4 (revised demonstration), media/ (earlier teaser, demo_previous.mp4) |
| `MoRE/` | paper.pdf, slides.pptx, slides_media/, media/ |
| `PSCT-Net/` | paper.pdf, media/ |
| `NLA/`, `V-NAW/`, `DTC-TRUS/`, `IEIE/`, `SGP-TTA/`, `ComPose/` | media/ |

Homepage thumbnails are built from these materials and stored in `thumbs/<Paper>.mp4` and `thumbs/<Paper>.jpg`
(960 × 480 video, 2:1, plus a poster frame). Site images that are no longer used are kept in `archive/`.
