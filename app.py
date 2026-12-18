import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Devyani Pandit | Data & AI Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Visual system ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
:root {
  --ink:#17221f; --muted:#66736d; --paper:#f5f4ee; --lime:#c8f169;
  --mint:#dcebe2; --line:#dce1d8; --coral:#f08c70; --white:#fffefa;
}
html, body, [class*="css"] { font-family:'Manrope',sans-serif; }
.stApp { background:var(--paper); color:var(--ink); }
.block-container { padding-top:2rem; padding-bottom:4rem; max-width:1200px; }
[data-testid="stSidebar"] { background:#e9eee6; border-right:1px solid var(--line); }
[data-testid="stSidebar"] * { color:var(--ink); }
.eyebrow { font-family:'DM Mono',monospace; text-transform:uppercase; letter-spacing:2px;
  font-size:.72rem; color:#63736a; }
.hero { background:var(--ink); color:#f8f8ef; border-radius:26px; padding:3.2rem 3.3rem;
  position:relative; overflow:hidden; }
.hero:after { content:""; position:absolute; width:300px;height:300px;border-radius:50%;
  background:var(--lime); right:-90px;top:-110px; opacity:.95; }
.hero h1 { font-size:clamp(2.8rem,6vw,5.6rem); line-height:.98; letter-spacing:-4px;
  margin:.7rem 0 1rem; color:#fffefa; font-weight:800; position:relative; z-index:1; }
.hero p { max-width:650px; font-size:1.08rem; line-height:1.8; color:#d5ded7; position:relative; z-index:1; }
.hero .tag { display:inline-block; background:var(--lime); color:var(--ink); border-radius:30px;
  padding:.45rem .8rem; font-size:.75rem; font-weight:800; margin:0 .3rem .5rem 0; position:relative; z-index:1; }
.hero .orb { position:absolute; right:50px; bottom:22px; z-index:1; color:var(--ink);
  font-size:4rem; font-weight:800; transform:rotate(-12deg); }
.section-head { display:flex; align-items:end; justify-content:space-between; margin:3rem 0 1.2rem; }
.section-head h2 { font-size:2rem; letter-spacing:-1.5px; margin:0; }
.section-num { font-family:'DM Mono',monospace; color:#89958d; }
.card { background:var(--white); border:1px solid var(--line); border-radius:20px; padding:1.35rem;
  min-height:170px; }
.card h3 { margin:.2rem 0 .6rem; letter-spacing:-.6px; }
.card p { color:var(--muted); line-height:1.65; font-size:.93rem; }
.pill { display:inline-block; background:var(--mint); border-radius:30px; padding:.35rem .65rem;
  margin:.18rem .15rem .18rem 0; font-size:.75rem; font-weight:700; }
.metric { background:var(--lime); border-radius:18px; padding:1.1rem 1.2rem; }
.metric strong { display:block; font-size:1.7rem; letter-spacing:-1px; }
.metric span { font-size:.78rem; font-weight:700; }
.timeline { border-left:2px solid #cbd6cc; padding:0 0 .5rem 1.2rem; margin:.5rem 0 1rem .4rem; }
.timeline b { font-size:1rem; }
.timeline p { color:var(--muted); margin:.35rem 0 0; line-height:1.6; }
a { color:#315b49 !important; }
div.stButton > button { border-radius:30px; border:1px solid var(--ink); background:var(--lime);
  color:var(--ink); font-weight:800; padding:.55rem 1.1rem; }
div.stButton > button:hover { background:var(--ink); color:white; border-color:var(--ink); }
footer { visibility:hidden; }
</style>
""", unsafe_allow_html=True)

# ---------- Sidebar navigation ----------
with st.sidebar:
    st.markdown("<div class='eyebrow'>PORTFOLIO / 2026</div>", unsafe_allow_html=True)
    st.markdown("## Devyani<br>Pandit", unsafe_allow_html=True)
    st.caption("MCA Student · Data & AI")
    page = st.radio("EXPLORE", ["Overview", "About", "Projects", "Skills", "Journey", "Contact"], label_visibility="visible")
    st.markdown("---")
    st.markdown("<div class='eyebrow'>CURRENTLY EXPLORING</div>", unsafe_allow_html=True)
    st.markdown("Data Engineering<br>Cloud · Machine Learning<br>Analytics & AI", unsafe_allow_html=True)
    st.markdown("---")
    st.caption("Curious mind. Structured thinking. Data with purpose.")

def heading(number, title, subtitle=""):
    st.markdown(f"""<div class="section-head"><div><div class="eyebrow">{subtitle}</div>
    <h2>{title}</h2></div><div class="section-num">{number} / 06</div></div>""", unsafe_allow_html=True)

def card(title, description, tags, label="PROJECT"):
    tag_html = "".join(f"<span class='pill'>{t}</span>" for t in tags)
    st.markdown(f"""<div class="card"><div class="eyebrow">{label}</div><h3>{title}</h3>
    <p>{description}</p>{tag_html}</div>""", unsafe_allow_html=True)

if page == "Overview":
    st.markdown("""
    <div class="hero">
      <div class="eyebrow" style="color:#c8f169">HELLO, WORLD — I'M DEVYANI</div>
      <h1>Turning data<br>into direction.</h1>
      <p>MCA student building a foundation across Data Analytics, Data Science and Data Engineering.
      I enjoy transforming raw information into meaningful insights and practical solutions.</p>
      <span class="tag">SQL</span><span class="tag">PYTHON</span><span class="tag">POWER BI</span>
      <span class="tag">MACHINE LEARNING</span><span class="tag">ETL</span>
      <div class="orb">✳</div>
    </div>
    """, unsafe_allow_html=True)
    heading("01", "A little about my work", "THE SHORT VERSION")
    a,b,c = st.columns(3)
    with a: st.markdown("<div class='metric'><strong>Data → Insight</strong><span>My way of thinking</span></div>", unsafe_allow_html=True)
    with b: st.markdown("<div class='metric'><strong>Build · Test · Improve</strong><span>My project approach</span></div>", unsafe_allow_html=True)
    with c: st.markdown("<div class='metric'><strong>Always learning</strong><span>My growth mindset</span></div>", unsafe_allow_html=True)
    st.markdown("")
    x,y = st.columns([1.15, .85])
    with x:
        st.markdown("### What I’m interested in")
        st.write("The space where data, intelligent systems and real-world decisions meet — from clean SQL workflows to machine-learning-powered applications.")
    with y:
        st.markdown("### A current focus")
        st.write("Strengthening practical skills in data pipelines, cloud fundamentals and analytical storytelling.")
    heading("02", "Featured projects", "SELECTED BUILDS")
    p1,p2 = st.columns(2)
    with p1: card("AI Document Processing System", "An end-to-end workflow that reads uploaded documents using OCR, preprocesses text and predicts document categories with machine learning.", ["Python","PaddleOCR","TF-IDF","Logistic Regression","FastAPI"])
    with p2: card("Netflix Content Analysis", "Exploring content data with SQL and visual analytics to identify patterns and communicate findings clearly.", ["SQL","Excel","Power BI"])
    if st.button("Explore all projects →"):
        st.session_state["jump"] = "Projects"
        st.rerun()

elif page == "About":
    heading("01", "More than just the tools", "ABOUT ME")
    st.markdown("""<div class="card"><h3>Curiosity is where my work begins.</h3>
    <p>I’m Devyani Pandit, an MCA student at Deogiri College with a background in Computer Applications and a growing passion for Data Analytics, Data Science and Data Engineering.
I’m fascinated by how technology can transform complex data into meaningful insights and smarter decisions. Beyond understanding how systems work, I’m curious about the problems they solve and the impact they create.
I believe in learning through exploration and practical experience. While reading broadens my understanding of human perspectives, hands-on projects allow me to turn ideas into real-world solutions. I’m continuously working to strengthen my technical expertise, critical thinking, communication and ability to collaborate.
My goal is to keep learning, build meaningful solutions and grow into a professional who connects technology with real-world impact.</p></div>""", unsafe_allow_html=True)
    heading("02", "What motivates me", "MY APPROACH")
    c1,c2,c3 = st.columns(3)
    with c1: card("Understand", "Start with the problem, ask questions and make the concept clear.", ["Curiosity"])
    with c2: card("Build", "Turn ideas into small, testable steps and working solutions.", ["Practical learning"])
    with c3: card("Improve", "Review the result, learn from mistakes and make it better.", ["Consistency"])

elif page == "Projects":
    heading("01", "Things I’ve built", "PROJECTS")
    st.write("A selection of academic and hands-on work. Each project is a step in learning how to solve problems with data.")
    tab1,tab2,tab3 = st.tabs(["All projects", "Machine learning", "Analytics"])
    with tab1:
        card("AI Document Processing System", "A document automation pipeline: upload PDF/image → OCR → text preprocessing → TF-IDF → Logistic Regression classification. The project uses FastAPI for the application flow and stores trained model artifacts for prediction.", ["Python","PaddleOCR","FastAPI","scikit-learn","TF-IDF","Logistic Regression"], "END-TO-END APPLICATION")
        st.markdown("")
        card("Netflix Content Analysis", "A data analysis project exploring a streaming catalogue, using queries and visual summaries to make patterns easier to understand.", ["SQL","Excel","Power BI"], "DATA ANALYTICS")
        st.markdown("")
        card("Olympics Data Analysis", "An analytical exploration of Olympics data, using data preparation and visualisation to communicate trends and comparisons.", ["Excel","SQL","Power BI"], "DATA ANALYTICS")
        st.markdown("")
        card("Document Classification & OCR", "A machine-learning workflow that extracts text from documents and classifies them into categories such as Invoice, Marksheet and Resume.", ["OCR","Text preprocessing","TF-IDF","Machine Learning"], "MACHINE LEARNING")
    with tab2:
        card("AI Document Processing System", "Text is converted into TF-IDF features and passed to a Logistic Regression model to predict a document category. OCR connects image/PDF input to the text-classification workflow.", ["Python","PaddleOCR","TF-IDF","Logistic Regression"])
    with tab3:
        card("Netflix Content Analysis", "Use SQL and dashboard tools to explore catalogue data and present findings.", ["SQL","Excel","Power BI"])
        st.markdown("")
        card("Olympics Data Analysis", "Explore sports data and translate patterns into readable visual insights.", ["Excel","SQL","Power BI"])
    st.info("Tip: Add GitHub repository links and project screenshots here before publishing your portfolio.")

elif page == "Skills":
    heading("01", "My toolkit", "SKILLS")
    st.write("Tools and concepts I’ve been learning and applying in coursework and projects.")
    groups = [
        ("Data & querying", ["SQL","Excel","Power BI","DAX basics","Data cleaning","Data visualisation"]),
        ("Programming", ["Python","Pandas","NumPy","Matplotlib"]),
        ("Machine learning", ["scikit-learn","TF-IDF","Logistic Regression","ML fundamentals","OCR"]),
        ("Data engineering & cloud", ["ETL concepts","Databases","Apache Spark basics","Hadoop / HDFS basics","AWS EC2","AWS S3","Linux basics"]),
        ("Application tools", ["FastAPI","Jupyter Notebook","Git & GitHub","VS Code"]),
    ]
    for title, skills in groups:
        with st.expander(title, expanded=True):
            st.markdown("".join(f"<span class='pill'>{s}</span>" for s in skills), unsafe_allow_html=True)
    st.caption("Skill levels are intentionally not scored here; this portfolio focuses on areas of experience and active learning.")

elif page == "Journey":
    heading("01", "Learning in progress", "EDUCATION & GROWTH")
    st.markdown("""
    <div class="timeline"><div class="eyebrow">2025 — 2027</div><b>Master of Computer Applications (MCA)</b>
    <p>Deogiri College · Building a stronger foundation in computer applications, data and intelligent systems.</p></div>
    <div class="timeline"><div class="eyebrow">COMPLETED · 2025</div><b>Bachelor of Computer Applications (BCA)</b>
    <p>Deogiri College · Undergraduate foundation in computing.</p></div>
    """, unsafe_allow_html=True)
    heading("02", "What I’m exploring next", "NEXT CHAPTER")
    l,r = st.columns(2)
    with l: card("Data Engineering", "Developing a clearer understanding of ETL, data pipelines, distributed processing and cloud data services.", ["SQL","ETL","Spark","AWS"])
    with r: card("Data & AI", "Improving analytical problem-solving and understanding how machine learning can support practical applications.", ["Python","ML","Power BI"])

elif page == "Contact":
    heading("01", "Let’s connect", "CONTACT")
    st.markdown("""<div class="card"><h3>Open to learning, collaboration and opportunities.</h3>
    <p>If you’re working on data, analytics or AI projects — or have an opportunity for an aspiring data professional — I’d be happy to connect.</p>
    <p><b>Based in:</b> Chhatrapati Sambhajinagar, Maharashtra, India</p>
    <p><b>Interested in:</b> Data Analyst · Data Science Intern · Junior Data / BI roles · Data Engineering learning opportunities</p></div>""", unsafe_allow_html=True)
    st.code("Email: your.devyaniajinathpandit@gmail.com\nLinkedIn: https://www.linkedin.com/in/your-devyaniajinathpandit\nGitHub: https://github.com/your-devyaniajinathpandit", language="text")

st.markdown("<br><hr><div style='display:flex;justify-content:space-between;color:#7b8980;font-size:.78rem'><span>DEVYANI PANDIT · DATA & AI</span><span>BUILT WITH PYTHON + STREAMLIT ✳</span></div>", unsafe_allow_html=True)
