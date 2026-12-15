from flask import Flask, flash, redirect, request, render_template, render_template_string, make_response, url_for
import json
import sys
#import pandas as pd

app = Flask(__name__)

# =====================================================================
# ข้อมูล CV (แก้ไขที่นี่ที่เดียว หน้าเว็บจะอัปเดตเอง)
# ช่องที่เป็น "TODO" = ข้อมูลที่ยังไม่มี ให้ใส่เองภายหลัง
# =====================================================================
CV = {
    "name": "Iwarin Chuensaen",
    "initials": "IC",
    "headline": {
        "th": "นักศึกษาปริญญาตรี คณะวิทยาศาสตร์ มหาวิทยาลัยขอนแก่น | สถิติ · Machine Learning · Deep Learning ด้านสมุทรศาสตร์",
        "en": "Undergraduate, Faculty of Science, Khon Kaen University | Statistics · Machine Learning · Oceanographic Deep Learning",
    },
    "location": {"th": "ขอนแก่น, ประเทศไทย", "en": "Khon Kaen, Thailand"},
    "school_short": "Khon Kaen University",
    "email": "TODO-your-email@example.com",          # TODO
    "linkedin": "linkedin.com/in/TODO",               # TODO
    "github": "github.com/TODO",                      # TODO
    "kaggle": "kaggle.com/iwarinchuensaen",
    "about": {
        "th": ("นักศึกษาสาขาสถิติ คณะวิทยาศาสตร์ มหาวิทยาลัยขอนแก่น สนใจการประยุกต์สถิติและ Machine Learning "
               "กับข้อมูลจริง โดยเฉพาะข้อมูลด้านสมุทรศาสตร์และภูมิอากาศ กำลังพัฒนาระบบตรวจจับความผิดปกติของคลื่น "
               "และเตือนภัยล่วงหน้าในอ่าวไทยและทะเลอันดามัน ด้วยข้อมูล ERA5, GFS-Wave และดาวเทียม Sentinel-3 "
               "ผสานกับโมเดล XGBoost และ Isolation Forest"),
        "en": ("Statistics undergraduate at Khon Kaen University interested in applying statistics and machine learning "
               "to real-world oceanographic and climate data. Currently building a wave anomaly detection and early-warning "
               "system for the Gulf of Thailand and Andaman Sea using ERA5, GFS-Wave and Sentinel-3 data, "
               "with XGBoost bias correction and Isolation Forest."),
    },
    "about_more": {
        "th": ("นอกจากนี้ยังทำงานวิจัยด้านพยากรณ์ปริมาณฝน (Cluster 6, 7 สถานี), งานวิจัยพฤติกรรมการใช้สื่อสังคมออนไลน์กับความเครียด "
               "ของนักศึกษาสถิติ และเป็นสมาชิกกลุ่มวิจัยนักศึกษา ทำงานเป็นภาษาไทยเป็นหลัก และอ่านงานวิชาการทั้งไทยและต่างประเทศ"),
        "en": ("Also works on rainfall prediction (Cluster 6, 7 stations), a research study on social media usage and stress "
               "among statistics students, and is a member of a student research group. Works primarily in Thai and reads "
               "both Thai and international academic sources."),
    },
    "education": [
        {
            "school": {"th": "มหาวิทยาลัยขอนแก่น", "en": "Khon Kaen University"},
            "degree": {"th": "วิทยาศาสตรบัณฑิต (สถิติ) คณะวิทยาศาสตร์", "en": "B.Sc. in Statistics, Faculty of Science"},
            "period": {"th": "ปัจจุบัน", "en": "Present"},   # TODO: ใส่ปีที่เริ่มเรียน
            "desc": {
                "th": "วิชาสัมมนา 316491/326491 · พื้นฐานสถิติ (parametric/non-parametric, hypothesis testing, cross-validation) และ ML (Decision Tree, KNN, Naive Bayes, Ensemble)",
                "en": "Seminar courses 316491/326491 · Foundations in statistics (parametric/non-parametric tests, hypothesis testing, cross-validation) and ML (Decision Trees, KNN, Naive Bayes, ensembles)",
            },
        }
    ],
    "projects": [
        {
            "title": {"th": "ระบบตรวจจับความผิดปกติของคลื่นและเตือนภัยล่วงหน้า", "en": "Wave Anomaly Detection & Early Warning System"},
            "org": {"th": "อ่าวไทย & ทะเลอันดามัน · โครงงานวิจัย", "en": "Gulf of Thailand & Andaman Sea · Research project"},
            "period": {"th": "2026 – ปัจจุบัน", "en": "2026 – Present"},
            "bullets": {
                "th": [
                    "ใช้ ERA5 (SWH, MWP, SST, ลม ฯลฯ), GFS-Wave พยากรณ์ 0–72 ชม. และ Sentinel-3 L3 เป็นข้อมูลอ้างอิง",
                    "Model A (XGBoost): แก้ไข bias ERA5 ด้วย residual L3 − ERA5 แล้วสร้างเกณฑ์ percentile P90/P95/P99 ตามจุดและวันของปี",
                    "Model B (XGBoost): แก้ไข GFS-Wave แล้วเทียบกับ climatology เพื่อเตือนเหตุคลื่นผิดปกติ (percentile + Isolation Forest)",
                    "เลือกจุด virtual buoy 8 จุดจากการทำ clustering ความสัมพันธ์ของ SWH และจัดการข้อมูล NetCDF ขนาดใหญ่บน Kaggle/Colab",
                ],
                "en": [
                    "Uses ERA5 (SWH, MWP, SST, winds, etc.), GFS-Wave 0–72h forecasts and Sentinel-3 L3 as reference data",
                    "Model A (XGBoost): corrects ERA5 bias via L3 − ERA5 residuals, then builds P90/P95/P99 climatology by buoy and day of year",
                    "Model B (XGBoost): corrects GFS-Wave and compares against the climatology to flag anomalous waves (percentile + Isolation Forest)",
                    "Selected 8 virtual buoys by clustering SWH correlation; handles large NetCDF datasets on Kaggle/Colab",
                ],
            },
            "tags": ["XGBoost", "Isolation Forest", "ERA5", "GFS-Wave", "Sentinel-3", "NetCDF"],
        },
        {
            "title": {"th": "สัมมนา: SAC-ConvLSTM พยากรณ์ความสูงคลื่นนัยสำคัญ", "en": "Seminar: SAC-ConvLSTM for Significant Wave Height Prediction"},
            "org": {"th": "ภาควิชาสถิติ มหาวิทยาลัยขอนแก่น", "en": "Department of Statistics, Khon Kaen University"},
            "period": {"th": "ต.ค. 2026", "en": "Oct 2026"},
            "bullets": {
                "th": [
                    "สรุปและวิพากษ์งานวิจัยของ Hou et al. (2024) ในทะเลจีนใต้ พร้อมเชื่อมโยงกับโครงงานของตนเอง",
                    "ผลงาน: รายงานสรุป, อินโฟกราฟิก และสไลด์นำเสนอภาษาไทย",
                ],
                "en": [
                    "Summarized and critiqued Hou et al. (2024), South China Sea study, and linked it to own project",
                    "Deliverables: written report, infographic and Thai presentation slides",
                ],
            },
            "tags": ["ConvLSTM", "Self-attention", "Literature review"],
        },
        {
            "title": {"th": "พยากรณ์ปริมาณฝนจากดัชนีภูมิอากาศ (Cluster 6)", "en": "Rainfall Prediction from Climate Indices (Cluster 6)"},
            "org": {"th": "กลุ่มวิจัยนักศึกษา · 7 สถานีตรวจอากาศ", "en": "Student research group · 7 weather stations"},
            "period": {"th": "2026", "en": "2026"},
            "bullets": {
                "th": [
                    "ข้อมูลดัชนีภูมิอากาศ 38 ตัวแปร (ม.ค. 1982 – มี.ค. 2025) พยากรณ์ฝน 7 สถานี",
                    "เปรียบเทียบ RegressorChain (Random Forest), RadiusNeighborsRegressor และ LSTM — Random Forest ดีที่สุด (R² ≈ 0.58)",
                ],
                "en": [
                    "38 climate-index predictors (Jan 1982 – Mar 2025) to predict rainfall at 7 stations",
                    "Compared RegressorChain (Random Forest), RadiusNeighborsRegressor and LSTM — Random Forest performed best (R² ≈ 0.58)",
                ],
            },
            "tags": ["Random Forest", "LSTM", "scikit-learn", "Google Colab"],
        },
        {
            "title": {"th": "งานวิจัย: การใช้สื่อสังคมออนไลน์กับความเครียดของนักศึกษาสถิติ", "en": "Research: Social Media Usage and Stress among Statistics Students"},
            "org": {"th": "มหาวิทยาลัยขอนแก่น · n = 84", "en": "Khon Kaen University · n = 84"},
            "period": {"th": "งานวิจัยระดับปริญญาตรี", "en": "Undergraduate research"},
            "bullets": {
                "th": [
                    "วิเคราะห์ด้วยสถิติ non-parametric: Mann-Whitney U, Kruskal-Wallis, Fisher-Freeman-Halton Exact Test, Cramer's V",
                    "พบความเครียดระดับปานกลาง ไม่พบความสัมพันธ์เชิงนัยสำคัญทางสถิติ แต่ Cramer's V ชี้ว่าอาจมีนัยสำคัญเชิงปฏิบัติ ควรศึกษาต่อด้วยกลุ่มตัวอย่างที่ใหญ่ขึ้น",
                ],
                "en": [
                    "Non-parametric analysis: Mann-Whitney U, Kruskal-Wallis, Fisher-Freeman-Halton Exact Test, Cramer's V",
                    "Moderate overall stress, no statistically significant relationships; Cramer's V hinted at practical significance worth a larger-sample follow-up",
                ],
            },
            "tags": ["Non-parametric statistics", "Survey research", "Hypothesis testing"],
        },
        {
            "title": {"th": "แนวคิดแอปมือถือ: ยืดเหยียดและบรรเทาอาการปวด (ภาษาไทย)", "en": "Concept: Thai-language Stretching & Pain-Relief Mobile App"},
            "org": {"th": "ขั้นแนวคิด (Concept stage)", "en": "Concept stage"},
            "period": {"th": "2026", "en": "2026"},
            "bullets": {
                "th": [
                    "ออกแบบแนวคิด PQRST, body mapping, AI ปรับท่าทาง และโมเดลจำแนกระดับความปวด 3 ระดับ (NRS 0–10) ด้วย RF/XGBoost/Logistic Regression + SHAP",
                ],
                "en": [
                    "Designed concept with PQRST assessment, body mapping, AI posture correction and a 3-class pain severity model (NRS 0–10) using RF/XGBoost/Logistic Regression + SHAP",
                ],
            },
            "tags": ["SHAP", "XGBoost", "Product concept"],
        },
    ],
    "skills": [
        {"name": "Python", "cat": "prog"},
        {"name": "Flask", "cat": "prog"},
        {"name": "HTML / CSS / JavaScript", "cat": "prog"},
        {"name": "XGBoost", "cat": "ml"},
        {"name": "Random Forest", "cat": "ml"},
        {"name": "scikit-learn", "cat": "ml"},
        {"name": "LSTM / ConvLSTM", "cat": "ml"},
        {"name": "Isolation Forest", "cat": "ml"},
        {"name": "SHAP", "cat": "ml"},
        {"name": "Hypothesis testing", "cat": "stat"},
        {"name": "Non-parametric statistics", "cat": "stat"},
        {"name": "Cross-validation", "cat": "stat"},
        {"name": "NetCDF data processing", "cat": "data"},
        {"name": "ERA5 / CDS API", "cat": "data"},
        {"name": "Kaggle", "cat": "data"},
        {"name": "Google Colab", "cat": "data"},
    ],
    "languages": [
        {"name": {"th": "ไทย", "en": "Thai"}, "level": {"th": "เจ้าของภาษา", "en": "Native"}},
        {"name": {"th": "อังกฤษ", "en": "English"}, "level": {"th": "อ่านงานวิชาการได้", "en": "Reads academic papers"}},
    ],
}

CV_TEMPLATE = """
<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ cv.name }} | CV</title>
<style>
  :root{
    --bg:#f3f2ef; --card:#ffffff; --text:#191919; --muted:#666666; --line:#e0dfdc;
    --blue:#0a66c2; --blue-d:#004182; --chip:#eef3f8;
  }
  body.dark{
    --bg:#000000; --card:#1b1f23; --text:#e9e9e9; --muted:#a0a4a8; --line:#38434f;
    --blue:#71b7fb; --blue-d:#9fd0ff; --chip:#2a323a;
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--text);font-family:"Sarabun","Noto Sans Thai",-apple-system,"Segoe UI",Roboto,Arial,sans-serif;line-height:1.5}
  /* ภาษา: ซ่อนข้อความของอีกภาษา */
  body.lang-th .en{display:none}
  body.lang-en .th{display:none}

  /* ---------- top nav ---------- */
  .nav{position:sticky;top:0;z-index:10;background:var(--card);border-bottom:1px solid var(--line)}
  .nav-in{max-width:1128px;margin:auto;padding:8px 16px;display:flex;align-items:center;gap:12px}
  .logo{background:var(--blue);color:#fff;font-weight:700;border-radius:4px;width:34px;height:34px;display:grid;place-items:center}
  .search{flex:1;max-width:280px;background:var(--chip);border:0;border-radius:4px;padding:8px 12px;color:var(--text)}
  .nav-btns{margin-left:auto;display:flex;gap:8px}
  .pill{border:1px solid var(--blue);color:var(--blue);background:transparent;border-radius:999px;padding:6px 14px;font-weight:600;cursor:pointer;font-size:14px}
  .pill:hover{background:var(--chip)}
  .pill.fill{background:var(--blue);color:#fff}
  .pill.fill:hover{background:var(--blue-d)}
  .pill.gray{border-color:var(--muted);color:var(--muted)}

  /* ---------- layout ---------- */
  .wrap{max-width:1128px;margin:24px auto;padding:0 16px;display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:24px}
  @media(max-width:900px){.wrap{grid-template-columns:1fr}}
  .card{background:var(--card);border:1px solid var(--line);border-radius:10px;margin-bottom:12px;overflow:hidden}
  .pad{padding:20px 24px}
  h2{margin:0 0 12px;font-size:20px}
  h3{margin:0;font-size:16px}

  /* ---------- hero ---------- */
  .cover{height:220px;position:relative;
    background:url('{{ url_for("static", filename="cover.jpg") }}') center 55%/cover no-repeat,
               linear-gradient(135deg,#0a3d62,#1e6f9f 45%,#48b1d1);overflow:hidden}
  .cover svg{position:absolute;bottom:-1px;left:0;width:100%;height:80px}
  .avatar{width:152px;height:152px;border-radius:50%;border:4px solid var(--card);
    background:linear-gradient(135deg,#0a66c2,#48b1d1);color:#fff;font-size:56px;font-weight:700;
    display:grid;place-items:center;margin:-86px 0 0 24px;position:relative;overflow:hidden}
  .avatar img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 12%}
  .hero-body{padding:0 24px 20px}
  .hero-body h1{margin:12px 0 0;font-size:26px}
  .headline{font-size:16px;margin:2px 0}
  .muted{color:var(--muted);font-size:14px}
  .link{color:var(--blue);font-weight:600;text-decoration:none}
  .link:hover{text-decoration:underline}
  .actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
  .school{display:flex;align-items:center;gap:8px;margin-top:10px;font-size:14px;font-weight:600}
  .school i{width:28px;height:28px;border-radius:4px;background:#8c1d2f;color:#fff;font-style:normal;display:grid;place-items:center;font-size:12px}

  /* ---------- about ---------- */
  .clamp{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
  .more-btn{background:none;border:0;color:var(--muted);font-weight:600;cursor:pointer;padding:6px 0;font-size:14px}
  .more-btn:hover{color:var(--blue)}

  /* ---------- experience / education items ---------- */
  .item{display:flex;gap:14px;padding:14px 0;border-top:1px solid var(--line)}
  .item:first-of-type{border-top:0;padding-top:0}
  .ico{flex:0 0 48px;height:48px;border-radius:6px;background:var(--chip);color:var(--blue);display:grid;place-items:center;font-weight:700}
  .item ul{margin:8px 0 0;padding-left:18px;font-size:14px}
  .item li{margin:3px 0}
  .tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
  .tag{background:var(--chip);color:var(--blue);padding:2px 10px;border-radius:999px;font-size:12px;font-weight:600}

  /* ---------- skills ---------- */
  .filters{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}
  .chip{border:1px solid var(--muted);background:transparent;color:var(--muted);border-radius:999px;padding:4px 14px;cursor:pointer;font-size:14px;font-weight:600}
  .chip.active{background:#01754f;border-color:#01754f;color:#fff}
  .skill{padding:10px 0;border-top:1px solid var(--line);font-weight:600}
  .skill:first-child{border-top:0}
  .skill.hide{display:none}

  /* ---------- sidebar ---------- */
  .side .row{display:flex;justify-content:space-between;gap:8px;padding:6px 0;font-size:14px}
  .side a{color:var(--blue);text-decoration:none;word-break:break-all}
  footer{text-align:center;color:var(--muted);font-size:12px;padding:24px}
  .toast{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#222;color:#fff;padding:8px 18px;border-radius:6px;opacity:0;transition:.3s;pointer-events:none}
  .toast.show{opacity:1}
</style>
</head>
<body class="lang-th">

{% macro t(x) %}<span class="th">{{ x.th }}</span><span class="en">{{ x.en }}</span>{% endmacro %}

<!-- ===== NAV ===== -->
<div class="nav"><div class="nav-in">
  <div class="logo">in</div>
  <input class="search" id="searchBox" placeholder="ค้นหา skill / Search skills">
  <div class="nav-btns">
    <button class="pill" id="langBtn">TH / EN</button>
    <button class="pill" id="themeBtn">🌙</button>
    <a class="pill" href="{{ url_for('hellokku') }}" style="text-decoration:none">AI Prototype</a>
  </div>
</div></div>

<div class="wrap">
<main>

  <!-- ===== HERO ===== -->
  <section class="card">
    <div class="cover">
      <svg viewBox="0 0 1200 80" preserveAspectRatio="none">
        <path d="M0,40 C150,80 350,0 600,40 C850,80 1050,0 1200,40 L1200,80 L0,80 Z" fill="rgba(255,255,255,.18)"/>
        <path d="M0,55 C200,20 400,80 650,50 C900,20 1050,70 1200,50 L1200,80 L0,80 Z" fill="rgba(255,255,255,.28)"/>
      </svg>
    </div>
    <div class="avatar">{{ cv.initials }}<img src="{{ url_for('static', filename='profile.jpg') }}" alt="{{ cv.name }}" onerror="this.remove()"></div>
    <div class="hero-body">
      <h1>{{ cv.name }}</h1>
      <p class="headline">{{ t(cv.headline) }}</p>
      <p class="muted">{{ t(cv.location) }} · <a class="link" href="#contact">{{ t({'th':'ข้อมูลติดต่อ','en':'Contact info'}) }}</a></p>
      <div class="school"><i>KKU</i>{{ cv.school_short }}</div>
      <div class="actions">
        <button class="pill fill" id="connectBtn">{{ t({'th':'เชื่อมต่อ','en':'Connect'}) }}</button>
        <a class="pill" href="mailto:{{ cv.email }}" style="text-decoration:none">{{ t({'th':'ส่งข้อความ','en':'Message'}) }}</a>
        <button class="pill gray" id="copyBtn">{{ t({'th':'คัดลอกลิงก์โปรไฟล์','en':'Copy profile link'}) }}</button>
      </div>
    </div>
  </section>

  <!-- ===== ABOUT ===== -->
  <section class="card pad">
    <h2>{{ t({'th':'เกี่ยวกับ','en':'About'}) }}</h2>
    <div id="aboutText" class="clamp">
      <p style="margin:0 0 8px">{{ t(cv.about) }}</p>
      <p style="margin:0">{{ t(cv.about_more) }}</p>
    </div>
    <button class="more-btn" id="aboutBtn">{{ t({'th':'…ดูเพิ่มเติม','en':'…see more'}) }}</button>
  </section>

  <!-- ===== PROJECTS / EXPERIENCE ===== -->
  <section class="card pad">
    <h2>{{ t({'th':'ประสบการณ์และโครงงาน','en':'Experience & Projects'}) }}</h2>
    {% for p in cv.projects %}
    <div class="item">
      <div class="ico">{{ loop.index }}</div>
      <div>
        <h3>{{ t(p.title) }}</h3>
        <div class="muted">{{ t(p.org) }}</div>
        <div class="muted">{{ t(p.period) }}</div>
        <ul>
          <span class="th">{% for b in p.bullets.th %}<li>{{ b }}</li>{% endfor %}</span>
          <span class="en">{% for b in p.bullets.en %}<li>{{ b }}</li>{% endfor %}</span>
        </ul>
        <div class="tags">{% for tg in p.tags %}<span class="tag">{{ tg }}</span>{% endfor %}</div>
      </div>
    </div>
    {% endfor %}
  </section>

  <!-- ===== EDUCATION ===== -->
  <section class="card pad">
    <h2>{{ t({'th':'การศึกษา','en':'Education'}) }}</h2>
    {% for e in cv.education %}
    <div class="item">
      <div class="ico" style="background:#8c1d2f;color:#fff">KKU</div>
      <div>
        <h3>{{ t(e.school) }}</h3>
        <div>{{ t(e.degree) }}</div>
        <div class="muted">{{ t(e.period) }}</div>
        <p style="font-size:14px;margin:8px 0 0">{{ t(e.desc) }}</p>
      </div>
    </div>
    {% endfor %}
  </section>

  <!-- ===== SKILLS ===== -->
  <section class="card pad">
    <h2>{{ t({'th':'ทักษะ','en':'Skills'}) }}</h2>
    <div class="filters" id="filters">
      <button class="chip active" data-cat="all">All</button>
      <button class="chip" data-cat="prog">Programming</button>
      <button class="chip" data-cat="ml">ML / DL</button>
      <button class="chip" data-cat="stat">Statistics</button>
      <button class="chip" data-cat="data">Data & Tools</button>
    </div>
    <div id="skillList">
      {% for s in cv.skills %}
      <div class="skill" data-cat="{{ s.cat }}">{{ s.name }}</div>
      {% endfor %}
    </div>
  </section>

</main>

<!-- ===== SIDEBAR ===== -->
<aside class="side">
  <section class="card pad" id="contact">
    <h3 style="margin-bottom:8px">{{ t({'th':'ข้อมูลติดต่อ','en':'Contact'}) }}</h3>
    <div class="row"><span>Email</span><a href="mailto:{{ cv.email }}">{{ cv.email }}</a></div>
    <div class="row"><span>LinkedIn</span><a href="#">{{ cv.linkedin }}</a></div>
    <div class="row"><span>GitHub</span><a href="#">{{ cv.github }}</a></div>
    <div class="row"><span>Kaggle</span><a href="https://{{ cv.kaggle }}" target="_blank" rel="noopener">{{ cv.kaggle }}</a></div>
  </section>
  <section class="card pad">
    <h3 style="margin-bottom:8px">{{ t({'th':'ภาษา','en':'Languages'}) }}</h3>
    {% for l in cv.languages %}
    <div class="row"><strong>{{ t(l.name) }}</strong><span class="muted">{{ t(l.level) }}</span></div>
    {% endfor %}
  </section>
</aside>
</div>

<footer>© {{ cv.name }} · Flask + HTML + CSS + JavaScript · Department of Statistics, Khon Kaen University</footer>
<div class="toast" id="toast"></div>

<script>
  const $  = (s, r=document) => r.querySelector(s);
  const $$ = (s, r=document) => [...r.querySelectorAll(s)];
  const toast = (msg) => { const t=$('#toast'); t.textContent=msg; t.classList.add('show'); setTimeout(()=>t.classList.remove('show'),1800); };

  // จำค่าภาษา/ธีมไว้ (ใช้ try/catch เผื่อ browser บล็อก storage)
  const load = (k, d) => { try { return localStorage.getItem(k) || d } catch(e){ return d } };
  const save = (k, v) => { try { localStorage.setItem(k, v) } catch(e){} };

  // 1) สลับภาษา TH/EN
  function setLang(l){ document.body.classList.remove('lang-th','lang-en'); document.body.classList.add('lang-'+l); document.documentElement.lang=l; save('cvLang', l); }
  $('#langBtn').onclick = () => setLang(document.body.classList.contains('lang-th') ? 'en' : 'th');
  setLang(load('cvLang','th'));

  // 2) Dark mode
  function setTheme(d){ document.body.classList.toggle('dark', d); $('#themeBtn').textContent = d ? '☀️' : '🌙'; save('cvDark', d ? '1' : '0'); }
  $('#themeBtn').onclick = () => setTheme(!document.body.classList.contains('dark'));
  setTheme(load('cvDark','0') === '1');

  // 3) About: ดูเพิ่มเติม / ย่อ
  $('#aboutBtn').onclick = () => {
    const box = $('#aboutText'); const open = box.classList.toggle('clamp') === false;
    $('#aboutBtn').innerHTML = open
      ? '<span class="th">ย่อ</span><span class="en">see less</span>'
      : '<span class="th">…ดูเพิ่มเติม</span><span class="en">…see more</span>';
  };

  // 4) Skills: กรองตามหมวด + ค้นหา
  let activeCat = 'all';
  function filterSkills(){
    const q = $('#searchBox').value.trim().toLowerCase();
    $$('#skillList .skill').forEach(el => {
      const okCat = activeCat === 'all' || el.dataset.cat === activeCat;
      const okQ = !q || el.textContent.toLowerCase().includes(q);
      el.classList.toggle('hide', !(okCat && okQ));
    });
  }
  $$('#filters .chip').forEach(c => c.onclick = () => {
    $$('#filters .chip').forEach(x => x.classList.remove('active'));
    c.classList.add('active'); activeCat = c.dataset.cat; filterSkills();
  });
  $('#searchBox').addEventListener('input', filterSkills);

  // 5) ปุ่ม Connect / คัดลอกลิงก์
  let pending = false;
  $('#connectBtn').onclick = (e) => {
    pending = !pending;
    e.target.innerHTML = pending
      ? '<span class="th">รอการตอบรับ</span><span class="en">Pending</span>'
      : '<span class="th">เชื่อมต่อ</span><span class="en">Connect</span>';
    e.target.classList.toggle('fill', !pending);
  };
  $('#copyBtn').onclick = async () => {
    try { await navigator.clipboard.writeText(location.href); toast('Copied!'); }
    catch(e){ toast(location.href); }
  };
</script>
</body>
</html>
"""



@app.route("/")  #บอกว่าเรียกใช้ web ไหน
def helloworld():
    return "Hello, World! IwarinInwza007"

@app.route("/aiprototype")
def hellokku():
    return """<h1>AI Prototype</h1> <h2>Department of Statistics, Khon Kaen University</h2>"""

@app.route("/IwarinCV")   # หน้า CV สไตล์ LinkedIn
def iwarin_cv():
    return render_template_string(CV_TEMPLATE, cv=CV)


if __name__ == "__main__":   # run code
    app.run(host='0.0.0.0',debug=True,port=5002)#host='localhost' = run on internet ,port=5002
