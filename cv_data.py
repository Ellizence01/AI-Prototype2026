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
