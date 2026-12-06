import streamlit as st
import pandas as pd
import json
import re
from datetime import date

# ------------------------------------------------------------
# FutureWise AI - Career Guidance Platform
# Class XII Capstone Project | Built with Python + Streamlit
# ------------------------------------------------------------

st.set_page_config(
    page_title="FutureWise AI | Career Guidance",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Theme ----------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp { background: linear-gradient(180deg,#f5f8ff 0%,#ffffff 48%,#f7f9ff 100%); }
    h1,h2,h3 { font-family: 'Manrope', sans-serif; color:#14213d; }
    .hero {
        padding: 2.2rem 2.4rem; border-radius: 24px;
        background: linear-gradient(120deg,#14213d 0%,#244b86 58%,#3976bd 100%);
        color: white; margin-bottom: 1.3rem;
        box-shadow: 0 14px 35px rgba(24,55,103,.16);
    }
    .hero h1 { color:white; font-size:2.45rem; margin-bottom:.35rem; }
    .hero p { color:#e4edff; font-size:1.05rem; margin-bottom:0; }
    .tag { display:inline-block; padding:5px 11px; border-radius:30px;
        background:#e8f0ff; color:#244b86; font-size:.78rem; font-weight:700; }
    .panel { background:white; padding:1.1rem 1.25rem; border:1px solid #e5ebf5;
        border-radius:17px; box-shadow:0 5px 18px rgba(28,53,91,.045); }
    .career-card { background:white; border:1px solid #e4eaf4; border-radius:16px;
        padding:1rem 1.1rem; margin:.45rem 0; }
    .muted { color:#65748b; font-size:.91rem; }
    div[data-testid="stMetric"] { background:white; border:1px solid #e6ebf4;
        padding:14px 16px; border-radius:15px; }
    .stButton>button { border-radius:11px; font-weight:700; }
    section[data-testid="stSidebar"] { background:#f0f4fb; }
    .small-note { color:#69778c; font-size:.82rem; }
</style>
""", unsafe_allow_html=True)

# ---------- Career dataset ----------
CAREERS = [
    {"career":"Doctor (MBBS)","stream":"Science (PCB)","subjects":["Biology","Chemistry","Physics"],"skills":["Helping people","Research","Communication"],"course":"MBBS","duration":"5.5 years","salary":"Varies widely; depends on role, location and experience","areas":"Hospitals, clinics, public health","description":"Diagnose, treat and help prevent illnesses. Admission and licensing requirements apply."},
    {"career":"Dentist","stream":"Science (PCB)","subjects":["Biology","Chemistry","Physics"],"skills":["Helping people","Precision","Communication"],"course":"BDS","duration":"5 years","salary":"Varies by practice, location and experience","areas":"Dental hospitals, clinics, teaching","description":"Provide oral healthcare, prevention and dental treatment."},
    {"career":"Veterinarian","stream":"Science (PCB)","subjects":["Biology","Chemistry"],"skills":["Animals","Helping people","Research"],"course":"BVSc & AH","duration":"About 5.5 years","salary":"Varies by sector and experience","areas":"Veterinary hospitals, farms, research","description":"Care for animal health and support animal welfare."},
    {"career":"Nurse","stream":"Science (PCB)","subjects":["Biology","Chemistry"],"skills":["Helping people","Communication","Teamwork"],"course":"BSc Nursing / approved nursing programme","duration":"Usually 4 years for BSc Nursing","salary":"Varies by employer, state and experience","areas":"Hospitals, community health, education","description":"Provide patient care, health education and clinical support."},
    {"career":"Pharmacist","stream":"Science (PCB/PCM)","subjects":["Chemistry","Biology"],"skills":["Research","Precision","Helping people"],"course":"B.Pharm","duration":"Usually 4 years","salary":"Varies by sector and experience","areas":"Pharmacies, pharmaceutical industry, hospitals","description":"Work with medicines, their safe use, development and supply."},
    {"career":"Biotechnologist","stream":"Science (PCB/PCM)","subjects":["Biology","Chemistry"],"skills":["Research","Technology","Problem solving"],"course":"BSc / BTech Biotechnology","duration":"Usually 3–4 years","salary":"Varies by qualification, sector and experience","areas":"Biotech companies, laboratories, research","description":"Apply biology and technology in healthcare, agriculture and industry."},
    {"career":"Microbiologist","stream":"Science (PCB/PCM)","subjects":["Biology","Chemistry"],"skills":["Research","Laboratory work","Problem solving"],"course":"BSc Microbiology / related degree","duration":"Usually 3 years","salary":"Varies by role and experience","areas":"Labs, hospitals, food and pharma industries","description":"Study microorganisms and their effects on people and the environment."},
    {"career":"Psychologist","stream":"Arts / Science","subjects":["Psychology","Biology","English"],"skills":["Helping people","Communication","Research"],"course":"BA/BSc Psychology; further study for many professional roles","duration":"3 years or more, depending on pathway","salary":"Varies by qualification, role and experience","areas":"Education, research, organisations, eligible clinical settings","description":"Study behaviour and mental processes. Protected clinical roles require specified qualifications and registration."},
    {"career":"Data Scientist","stream":"Science (PCM) / Commerce / Arts with maths and computing","subjects":["Mathematics","Computer Science","Statistics"],"skills":["Technology","Problem solving","Research"],"course":"BSc / BTech / related degree","duration":"Usually 3–4 years","salary":"Varies significantly by skills, employer and experience","areas":"Technology, finance, healthcare, research","description":"Use data, statistics and programming to answer practical questions."},
    {"career":"Software Developer","stream":"Science (PCM) / any eligible stream depending on course","subjects":["Mathematics","Computer Science","English"],"skills":["Technology","Problem solving","Creativity"],"course":"BTech / BCA / BSc Computer Science and other routes","duration":"Usually 3–4 years","salary":"Varies significantly by skills, employer and experience","areas":"Software companies, startups, public and private organisations","description":"Design, build, test and maintain software applications."},
    {"career":"Engineer","stream":"Science (PCM)","subjects":["Physics","Chemistry","Mathematics"],"skills":["Technology","Problem solving","Design"],"course":"BTech / BE","duration":"Usually 4 years","salary":"Varies by branch, employer and experience","areas":"Industry, infrastructure, technology, research","description":"Use scientific and mathematical principles to design and improve systems."},
    {"career":"Architect","stream":"Science (PCM)","subjects":["Mathematics","Physics","Fine Arts"],"skills":["Creativity","Design","Problem solving"],"course":"B.Arch","duration":"Usually 5 years","salary":"Varies by firm, location and experience","areas":"Architecture firms, planning, construction","description":"Plan and design buildings and spaces. Check current admission and aptitude-test rules."},
    {"career":"Chartered Accountant","stream":"Commerce / any eligible stream","subjects":["Accountancy","Mathematics","Business Studies"],"skills":["Numbers","Problem solving","Precision"],"course":"CA qualification pathway","duration":"Depends on exam progress and training","salary":"Varies by role, qualification and experience","areas":"Audit, taxation, finance, consulting","description":"Work in accounting, audit, taxation and financial reporting."},
    {"career":"Company Secretary","stream":"Commerce / any eligible stream","subjects":["Business Studies","English","Accountancy"],"skills":["Communication","Organisation","Analysis"],"course":"Company Secretary professional pathway","duration":"Depends on exam progress and training","salary":"Varies by role and experience","areas":"Corporate governance, compliance, legal teams","description":"Support corporate governance, regulatory compliance and board processes."},
    {"career":"Economist","stream":"Commerce / Arts / Science with mathematics","subjects":["Economics","Mathematics","Statistics"],"skills":["Research","Numbers","Problem solving"],"course":"BA/BSc Economics; postgraduate study may be useful","duration":"Usually 3 years or more","salary":"Varies by sector, qualification and experience","areas":"Government, research, finance, policy","description":"Analyse markets, public policy and economic behaviour."},
    {"career":"Teacher / Educator","stream":"All streams","subjects":["English","Biology","Mathematics","History"],"skills":["Communication","Helping people","Creativity"],"course":"Subject degree plus required teacher education/eligibility","duration":"Varies by teaching level and route","salary":"Varies by institution, location and experience","areas":"Schools, coaching, online education","description":"Help learners build knowledge and skills. Qualification rules differ by role."},
    {"career":"Journalist","stream":"Arts / Commerce / Science","subjects":["English","Political Science","History"],"skills":["Communication","Research","Creativity"],"course":"BA Journalism / Mass Communication or related route","duration":"Usually 3 years","salary":"Varies by organisation, medium and experience","areas":"Newsrooms, digital media, broadcasting","description":"Research, verify and communicate news and public-interest information."},
    {"career":"Graphic Designer","stream":"Arts / all streams","subjects":["Fine Arts","Computer Science","English"],"skills":["Creativity","Design","Technology"],"course":"Design degree / diploma / portfolio-based routes","duration":"Varies, often 1–4 years","salary":"Varies by portfolio, clients and experience","areas":"Design studios, media, advertising, freelance","description":"Create visual communication for digital and print media."},
    {"career":"Civil Services Officer","stream":"All streams","subjects":["History","Political Science","Geography","English"],"skills":["Communication","Research","Leadership"],"course":"Recognised bachelor's degree followed by relevant competitive examination","duration":"Graduation plus exam preparation","salary":"As per applicable government pay rules and post","areas":"Public administration and government services","description":"Work in public administration through competitive recruitment."},
    {"career":"Lawyer","stream":"All streams","subjects":["English","Political Science","History"],"skills":["Communication","Research","Problem solving"],"course":"5-year integrated law degree after school or 3-year LLB after graduation","duration":"Usually 5 years or 3 years after graduation","salary":"Varies by practice, employer and experience","areas":"Courts, firms, companies, public service","description":"Advise clients, interpret law and represent matters within professional rules."},
    {"career":"Hotel Management Professional","stream":"All streams","subjects":["English","Business Studies","Fine Arts"],"skills":["Communication","Teamwork","Creativity"],"course":"Hotel management degree / diploma","duration":"Varies, commonly 1–4 years","salary":"Varies by employer, role and experience","areas":"Hotels, tourism, events, food services","description":"Manage hospitality operations and guest experiences."},
    {"career":"Agricultural Scientist","stream":"Science (PCB/PCM)","subjects":["Biology","Chemistry","Mathematics"],"skills":["Research","Problem solving","Nature"],"course":"BSc Agriculture / related degree","duration":"Usually 4 years","salary":"Varies by specialisation, employer and experience","areas":"Agriculture research, farms, government, agribusiness","description":"Improve crops, soil, food systems and sustainable farming."},
    {"career":"Environmental Scientist","stream":"Science / Arts with relevant subjects","subjects":["Biology","Chemistry","Geography"],"skills":["Research","Nature","Problem solving"],"course":"BSc Environmental Science / related degree","duration":"Usually 3 years or more","salary":"Varies by sector, location and experience","areas":"Consulting, government, research, NGOs","description":"Study environmental systems and support conservation and sustainability."},
]

SUBJECTS = ["Biology","Chemistry","Physics","Mathematics","English","Fine Arts","Psychology","Accountancy","Business Studies","Economics","Computer Science","History","Political Science","Geography","Statistics"]
SKILLS = ["Helping people","Research","Communication","Technology","Problem solving","Creativity","Design","Numbers","Animals","Teamwork","Leadership","Nature","Organisation","Precision","Laboratory work"]
STREAMS = ["Science (PCB)","Science (PCM)","Commerce","Arts / Humanities","Diploma / Vocational","Graduate / Other"]

# ---------- Helpers ----------
def normalise(value):
    return re.sub(r"[^a-z0-9]+", " ", str(value).lower()).strip()

def recommend_careers(selected_subjects, selected_skills, stream, interests, limit=8):
    results = []
    for item in CAREERS:
        score = 0
        reasons = []
        matched_subjects = [s for s in selected_subjects if s in item["subjects"]]
        matched_skills = [s for s in selected_skills if s in item["skills"]]
        if matched_subjects:
            score += 3 * len(matched_subjects)
            reasons.append("matches your subjects: " + ", ".join(matched_subjects))
        if matched_skills:
            score += 2 * len(matched_skills)
            reasons.append("matches your strengths: " + ", ".join(matched_skills))
        if stream.lower() in item["stream"].lower() or item["stream"] == "All streams":
            score += 3
            reasons.append("is listed for your selected education stream")
        if interests and any(word in normalise(item["description"] + " " + item["areas"] + " " + item["career"]) for word in [normalise(x) for x in interests]):
            score += 2
            reasons.append("connects with your stated interests")
        if score:
            results.append({**item, "score": score, "reason": "; ".join(reasons) or "potential area to explore"})
    return sorted(results, key=lambda x: x["score"], reverse=True)[:limit]

def career_chat_reply(question):
    q = normalise(question)
    if any(w in q for w in ["neet","mbbs","doctor","medical"]):
        return ("For medical careers in India, first compare the course, entrance requirements, duration and recognition. "
                "MBBS admission generally uses NEET-UG. Other healthcare routes include nursing, dentistry, pharmacy, "
                "physiotherapy and allied health programmes; each has its own eligibility rules. Verify current details "
                "from the official counselling body and institution.")
    if any(w in q for w in ["salary","income","package","earn"]):
        return ("Career earnings vary by location, employer, qualification, experience and skills. Treat salary figures "
                "as estimates rather than promises. Compare current job postings, official pay scales and reliable "
                "career reports before making a decision.")
    if any(w in q for w in ["scholarship","financial aid","fee"]):
        return ("To find scholarships, check the National Scholarship Portal, state scholarship portals, institution "
                "websites and the official website of the relevant foundation. Check eligibility, deadlines, required "
                "documents and renewal conditions directly with the provider.")
    if any(w in q for w in ["engineering","jee","btech","software","coding"]):
        return ("Engineering and technology pathways include BTech/BE, BCA, BSc Computer Science and selected diploma "
                "routes. Mathematics requirements and entrance tests differ by institution and programme. Compare "
                "the course curriculum, accreditation and admission rules.")
    if any(w in q for w in ["law","lawyer","clat"]):
        return ("Law pathways include a five-year integrated law degree after school or a three-year LLB after "
                "graduation. Entrance requirements vary. Check the current rules of the university and the relevant "
                "law admission test.")
    if any(w in q for w in ["how to choose","confused","interest","career"]):
        return ("Start with four questions: Which subjects do you enjoy? What activities keep your attention? Which "
                "skills do others notice in you? What kind of work environment would you prefer? Shortlist 3–5 careers, "
                "then compare eligibility, course cost, duration, daily work and future opportunities.")
    return ("I can help you explore career options, courses, eligibility, skills, scholarships and planning. "
            "For a useful starting point, tell me your current education level, favourite subjects and the type of "
            "work you enjoy. I provide general educational guidance, not guaranteed admission or employment advice.")

def roadmap_for(career):
    c = career.lower()
    if "doctor" in c or "dentist" in c or "veterinarian" in c:
        return ["Complete Class 12 with the required science subjects","Check the current entrance examination and eligibility rules","Apply through the official counselling/admission process","Complete the recognised professional degree and required training","Meet applicable registration/licensing requirements"]
    if "engineer" in c or "software" in c or "data scientist" in c:
        return ["Build foundations in mathematics and logical reasoning","Compare eligible degree/diploma routes and entrance requirements","Choose a recognised programme","Build projects, practical skills and internships","Keep learning tools and technologies used in the field"]
    if "chartered accountant" in c:
        return ["Review the current ICAI entry route and eligibility","Register for the applicable entry-level examination","Complete required intermediate stages and training","Complete the final examination and membership requirements","Develop specialisation and professional experience"]
    if "lawyer" in c:
        return ["Compare integrated law and post-graduation LLB routes","Check current entrance and university eligibility","Complete a recognised law degree","Meet applicable bar enrolment and examination requirements","Build research, drafting and advocacy experience"]
    return ["Explore the field through reliable career information","Check course eligibility and recognised institutions","Choose a suitable degree, diploma or training route","Build practical experience, projects and relevant skills","Review further study, certification and job opportunities"]

# ---------- Session state ----------
if "recommendations" not in st.session_state:
    st.session_state.recommendations = []
if "saved_career" not in st.session_state:
    st.session_state.saved_career = ""
if "assessment_done" not in st.session_state:
    st.session_state.assessment_done = False

# ---------- Sidebar navigation ----------
st.sidebar.markdown("## 🎓 FutureWise AI")
st.sidebar.caption("Explore. Plan. Grow.")
page = st.sidebar.radio(
    "NAVIGATION",
    ["Home","Career Finder","AI Career Assistant","Skill Assessment","Course Explorer","Scholarship Guide","Career Roadmap","About & Help"],
)
st.sidebar.markdown("---")
st.sidebar.info("A student capstone demonstration. Use official sources to verify admissions, fees, scholarships and professional requirements.")

# ---------- Header ----------
st.markdown('<div class="hero"><span class="tag">AI-ASSISTED CAREER EXPLORATION</span><h1>FutureWise AI</h1><p>Discover possibilities. Understand pathways. Plan your next step.</p></div>', unsafe_allow_html=True)

if page == "Home":
    st.subheader("A clearer starting point for your future.")
    st.write("Explore career options based on your subjects, interests and strengths. Compare learning pathways and create a practical next-step plan.")
    c1,c2,c3 = st.columns(3)
    c1.metric("Career profiles", len(CAREERS))
    c2.metric("Interest & skill tags", len(SKILLS))
    c3.metric("Learning pathways", "Multiple")
    st.markdown("### What can you do here?")
    cols = st.columns(2)
    cards = [
        ("🧭 Career Finder","Get a ranked shortlist based on your education stream, subjects and strengths."),
        ("🤖 AI Career Assistant","Ask common questions about courses, career planning and admissions."),
        ("🧠 Skill Assessment","Reflect on work preferences and identify strengths to explore."),
        ("📚 Course Explorer","Review sample courses, durations and typical pathways."),
        ("🎓 Scholarship Guide","Find official places to search for financial support."),
        ("🗺️ Career Roadmap","Turn a career idea into practical next steps."),
    ]
    for i,(title,desc) in enumerate(cards):
        with cols[i%2]:
            st.markdown(f'<div class="panel"><h4>{title}</h4><p class="muted">{desc}</p></div>',unsafe_allow_html=True)
    st.markdown("### Start exploring")
    if st.button("Open Career Finder", type="primary"):
        st.session_state["jump_to_finder"] = True
        st.info("Choose **Career Finder** from the navigation menu.")

elif page == "Career Finder":
    st.subheader("🧭 Find careers that may suit you")
    st.write("Choose your current pathway and select the subjects and strengths you want to use. The recommendation engine ranks matching career profiles.")
    with st.form("career_form"):
        stream = st.selectbox("Your education background", STREAMS)
        subjects = st.multiselect("Subjects you study or have studied", SUBJECTS, default=["Biology","Chemistry","English"])
        skills = st.multiselect("Your strengths or preferred activities", SKILLS, default=["Helping people","Research"])
        interest_text = st.text_input("Interests (optional)", placeholder="e.g. healthcare, technology, design, nature")
        submitted = st.form_submit_button("✨ Generate career recommendations", type="primary")
    if submitted:
        interests = [x.strip() for x in re.split(r"[,;]", interest_text) if x.strip()]
        st.session_state.recommendations = recommend_careers(subjects, skills, stream, interests)
        st.session_state.saved_career = ""
    if st.session_state.recommendations:
        st.markdown("### Your career shortlist")
        st.caption("These are exploratory matches, not a psychometric test or a guarantee of suitability.")
        for idx,item in enumerate(st.session_state.recommendations,1):
            with st.expander(f"{idx}. {item['career']}  ·  Match score {item['score']}"):
                st.write(item["description"])
                st.write("**Why it appeared:** " + item["reason"])
                a,b = st.columns(2)
                a.write("**Typical course:** " + item["course"])
                b.write("**Typical duration:** " + item["duration"])
                st.write("**Possible work areas:** " + item["areas"])
                st.write("**Earnings:** " + item["salary"])
                if st.button("Use for my roadmap", key=f"save_{idx}"):
                    st.session_state.saved_career = item["career"]
                    st.success(f"{item['career']} selected. Open Career Roadmap.")
        st.download_button("Download my career shortlist (CSV)",pd.DataFrame(st.session_state.recommendations).drop(columns=["subjects","skills"],errors="ignore").to_csv(index=False).encode("utf-8"),"futurewise_career_shortlist.csv","text/csv")
    else:
        st.info("Complete the form and select **Generate career recommendations** to see your shortlist.")

elif page == "AI Career Assistant":
    st.subheader("🤖 AI Career Assistant")
    st.write("Ask a question about career exploration, course pathways, admissions or planning.")
    st.caption("This built-in assistant uses Python rule-based automation. It does not connect to an external generative-AI service.")
    with st.form("chat_form",clear_on_submit=True):
        question = st.text_area("Your question",placeholder="Example: What are some career options after Class 12 PCB?")
        ask = st.form_submit_button("Get guidance",type="primary")
    if ask:
        if question.strip():
            st.markdown("**FutureWise Assistant**")
            st.info(career_chat_reply(question))
        else:
            st.warning("Please enter a question first.")
    st.markdown("#### Suggested questions")
    examples = ["What career options are available after PCB?","How should I compare two careers?","Where can I search for scholarships?","What should I check before choosing a course?"]
    for ex in examples:
        st.markdown(f"- {ex}")

elif page == "Skill Assessment":
    st.subheader("🧠 Skill and interest reflection")
    st.write("Answer these reflection questions to identify areas you may want to explore. This is not a clinical or validated aptitude assessment.")
    with st.form("assessment_form"):
        q1 = st.radio("Which activity sounds most interesting?",["Helping people and improving health","Solving technical or numerical problems","Creating designs, stories or media","Understanding society, law or business","Working with nature and the environment"])
        q2 = st.radio("Which task would you enjoy most?",["Researching and investigating","Building or fixing something","Explaining ideas to others","Organising a team or project","Making something visually creative"])
        q3 = st.radio("Which work setting appeals to you?",["Healthcare or community setting","Laboratory or research centre","Office or technology workplace","Creative studio or media organisation","Outdoor or field-based work"])
        q4 = st.radio("What would you most like to develop?",["Empathy and communication","Logical reasoning and analysis","Creativity and design","Leadership and organisation","Scientific observation"])
        done = st.form_submit_button("Analyse my preferences",type="primary")
    if done:
        answers = [q1,q2,q3,q4]
        labels = ["Healthcare & helping","Technology & analysis","Creative communication","Business & leadership","Nature & research"]
        counts = {
            labels[0]:sum("Helping" in x or "health" in x.lower() or "Empathy" in x for x in answers),
            labels[1]:sum("technical" in x.lower() or "numerical" in x.lower() or "Logical" in x or "technology" in x.lower() for x in answers),
            labels[2]:sum("creative" in x.lower() or "design" in x.lower() or "visually" in x.lower() for x in answers),
            labels[3]:sum("team" in x.lower() or "Organising" in x or "Leadership" in x for x in answers),
            labels[4]:sum("nature" in x.lower() or "research" in x.lower() or "Scientific" in x for x in answers),
        }
        st.session_state.assessment_done = True
        st.session_state.assessment_result = counts
    if st.session_state.assessment_done:
        result = st.session_state.assessment_result
        best = max(result,key=result.get)
        st.success(f"Your strongest reflection theme: **{best}**")
        st.bar_chart(pd.DataFrame({"Reflection points":result}).sort_values("Reflection points",ascending=False))
        st.write("Use this as a conversation starter. Explore several fields and compare real course requirements before deciding.")

elif page == "Course Explorer":
    st.subheader("📚 Course Explorer")
    query = st.text_input("Search careers or courses",placeholder="Try biology, engineering, law, design...")
    rows = CAREERS
    if query.strip():
        q = normalise(query)
        rows = [x for x in CAREERS if q in normalise(x["career"]+" "+x["course"]+" "+x["stream"]+" "+x["description"])]
    if rows:
        df = pd.DataFrame([{"Career":x["career"],"Typical course":x["course"],"Duration":x["duration"],"Stream / route":x["stream"]} for x in rows])
        st.dataframe(df,use_container_width=True,hide_index=True)
        selected = st.selectbox("View course profile", [x["career"] for x in rows])
        item = next(x for x in rows if x["career"]==selected)
        st.markdown(f"### {item['career']}")
        st.write(item["description"])
        st.write("**Course route:** "+item["course"])
        st.write("**Duration:** "+item["duration"])
        st.write("**Possible work areas:** "+item["areas"])
        st.warning("Course names, durations and eligibility can change. Confirm details with the official institution and regulator.")
    else:
        st.warning("No matching profile found. Try a broader search.")

elif page == "Scholarship Guide":
    st.subheader("🎓 Scholarship and financial-aid guide")
    st.write("Use official portals and institution websites to discover current scholarship opportunities.")
    scholarship_sources = [
        ("National Scholarship Portal (NSP)","Central government scholarship discovery and application portal","https://scholarships.gov.in/"),
        ("UP Scholarship Portal","Uttar Pradesh scholarship and fee reimbursement information","https://scholarship.up.gov.in/"),
        ("AICTE","Check current schemes and eligibility for technical education","https://www.aicte-india.org/"),
        ("University / College Websites","Check institution-specific merit, need-based and category scholarships","Search the official website of your target institution"),
    ]
    for title,desc,url in scholarship_sources:
        st.markdown(f'<div class="career-card"><h4>{title}</h4><p class="muted">{desc}</p></div>',unsafe_allow_html=True)
        if url.startswith("http"):
            st.markdown(f"[Visit official website]({url})")
        else:
            st.caption(url)
    st.info("Never pay an unofficial agent to apply for a scholarship. Verify eligibility, deadlines, documents and application status on the official portal.")

elif page == "Career Roadmap":
    st.subheader("🗺️ Build a career roadmap")
    names = [x["career"] for x in CAREERS]
    default_index = names.index(st.session_state.saved_career) if st.session_state.saved_career in names else 0
    selected = st.selectbox("Choose a career to explore",names,index=default_index)
    item = next(x for x in CAREERS if x["career"]==selected)
    st.markdown(f"### Roadmap: {selected}")
    st.write(item["description"])
    for i,step in enumerate(roadmap_for(selected),1):
        st.markdown(f"**Step {i}.** {step}")
    st.markdown("#### Before you commit")
    st.checkbox("I will verify current eligibility and entrance requirements.")
    st.checkbox("I will compare at least two recognised institutions.")
    st.checkbox("I will consider course cost, duration and location.")
    st.checkbox("I will speak with a teacher, counsellor or professional.")
    st.download_button("Download roadmap (TXT)",("\n".join([f"FutureWise AI - {selected} Roadmap",""]+[f"{i}. {x}" for i,x in enumerate(roadmap_for(selected),1)])).encode("utf-8"),"futurewise_roadmap.txt","text/plain")

else:
    st.subheader("ℹ️ About FutureWise AI")
    st.markdown("""
    **FutureWise AI** is a Python and Streamlit-based career exploration website created as a Class XII capstone project.

    **Project objectives**
    - Help users explore career fields and educational pathways.
    - Provide a structured career shortlist using subjects, interests and skills.
    - Offer automated guidance through a rule-based assistant.
    - Make course and scholarship research easier to organise.

    **How the recommendation automation works**

    The Career Finder compares the subjects and skills entered by a user with a locally stored career dataset. It awards match points for overlapping subjects, strengths and education pathways, then ranks career profiles by score. The assistant uses Python keyword rules to provide relevant guidance topics.

    **Technology used:** Python, Streamlit and Pandas. No API key or paid AI service is required for this version.
    """)
    st.warning("Educational information only. Recommendations are exploratory, not professional counselling, admission confirmation, salary guarantees or employment guarantees. Always verify current course eligibility, entrance tests, fees, scholarships and professional licensing with official authorities.")
    st.markdown("**Privacy:** This demonstration does not require a user account and does not intentionally save personal profile details to a database. Avoid entering sensitive personal information.")

st.markdown("---")
left,right = st.columns([3,1])
with left:
    st.markdown("**FutureWise AI** · Class XII Capstone Project")
    st.markdown('<p class="small-note">Built with Python + Streamlit · Explore responsibly and verify official information.</p>',unsafe_allow_html=True)
with right:
    st.markdown('<p class="small-note" style="text-align:right;">Version 1.0</p>',unsafe_allow_html=True)
