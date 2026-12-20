import os
from html import escape

import streamlit as st


st.set_page_config(
	page_title="Preetham Rao AI Engineer Portfolio",
	page_icon="◈",
	layout="wide",
	initial_sidebar_state="expanded",
)

STUDENT = {
	"name": "Preetham Rao",
	"role": "AI / MACHINE LEARNING ENGINEER",
	"branch": "Computer Science Engineering",
	"year": "2nd Year",
	"cgpa": "8.7",
	"location": "Bengaluru, India",
	"email": "preetham13092007@gmail.com",
	"github": "https://github.com/preetham-cpu",
	"linkedin": "https://www.linkedin.com/in/preetham05/",
	"skills": ["Python", "Machine Learning", "Generative AI", "SQL", "Pandas", "Scikit-learn", "Git"],
	"projects": [
		{
			"number": "01",
			"name": "Predictive Maintenance",
			"summary": "Unexpected equipment failures cause costly operational downtime and safety hazards across industrial systems. This project leverages machine learning on sensor telemetry data to predict machinery degradation early and enable proactive maintenance..",
			"stack": ["HTML", "CSS", "JavaScript", "Python", "Generative AI", "NLP"],
			"type": "NLP · CAREER TECH",
		},
		{
			"number": "02",
			"name": "Student Performance Predictor",
			"summary": "A machine learning project exploring student performance patterns through structured academic data.",
			"stack": ["Python", "Scikit-learn", "Pandas"],
			"type": "MACHINE LEARNING · EDUCATION",
		},
		{
			"number": "03",
			"name": "Disaster Management System",
			"summary": "During emergencies, real-time visibility can be the difference between chaos and coordinated relief. Developed a Disaster Management System that connects affected communities with rescue teams through live alerts, SOS reporting, and resource mapping..",
			"stack": ["Python", "Machine Learning", "NLP"],
			"type": "TEXT ANALYTICS · NLP",
		},
		{
					"number": "04",
					"name": "Fast-tag-simulator",
					"summary": "The FASTag Toll Plaza Automated Toll Deduction Simulator is a web-based application designed to simulate an intelligent electronic toll collection system using RFID-based FASTag technology. It provides a centralized dashboard to monitor toll plaza operations, vehicle movements, wallet balances, transactions, and toll revenue in real time..",
					"stack": ["Java 17+", "Spring Boot 3.4", "HTML", "CSS", "JavaScript", "H2 Database", "Apache Maven", "REST API", "Apache Tomcat", "Render (Deployment)"],
					"type": "TOLL PLAZA · DIGITAL SYSTEM",
					"category": "APPLICATION",
					"problem": "Traditional toll collection systems often face challenges such as traffic congestion, manual payment delays, inefficient transaction management, and limited real-time monitoring. These issues can increase vehicle waiting times and reduce the overall efficiency of toll plaza operations.",
					"approach": "A web-based toll plaza simulator demonstrating automated toll collection, efficient transaction management, and real-time operational monitoring.",
					"workflow": ["1. Vehicle Registration", "FASTag Identification", "Vehicle Validation", "Toll Calculation", "Wallet Balance Verification", "Automatic Toll Deduction", "Gate Access Simulation", "Transaction Management", "Database Storage", "Real-Time Dashboard Monitoring"],
					"contribution": "The project contributes to smarter toll plaza management by demonstrating automated FASTag-based toll collection, reducing manual intervention, improving vehicle processing efficiency, enabling simulated cashless transactions, providing centralized wallet and transaction management, and supporting real-time monitoring of toll revenue and traffic scenarios through an interactive dashboard.",
					"github_url": "https://github.com/preetham-cpu/fastag-toll-simulator.git", "demo_url": "https://fastag-toll-simulator-1.onrender.com/",
				},
		
		{
		  "number": "05",
		  "name": "Viva-X-Project-Simulator",
		  "summary": "Viva-X is an AI-powered project viva simulator that allows students to upload their project documentation and generate progressively challenging viva questions. It helps students prepare for technical project evaluations by covering architecture, implementation choices, technologies, limitations, testing, and future improvements.",
		  "stack": [
			"Python",
			"Streamlit",
			"Groq API",
			"Large Language Models (LLM)",
			"Plotly",
			"Pandas",
			"Python-dotenv"
		  ],
		  "type": "AI · EDUCATION · VIVA SIMULATOR",
		  "category": "APPLICATION",
		  "problem": "Students often struggle to prepare for project viva examinations due to limited access to personalized technical questioning and realistic evaluation environments. Traditional preparation methods may not adequately cover project architecture, implementation decisions, technology selection, limitations, testing, and future enhancements.",
		  "approach": "An AI-powered web application that analyzes uploaded project documentation and generates context-aware, progressively challenging viva questions to provide an interactive and structured project evaluation experience.",
		  "workflow": [
			"1. Document Upload",
			"Project Documentation Processing",
			"Content Analysis",
			"AI-Based Question Generation",
			"Progressive Difficulty Selection",
			"Interactive Viva Session",
			"Technical Question Evaluation",
			"Performance Analysis",
			"Feedback Generation",
			"Result Visualization"
		  ],
		  "contribution": "The project contributes to AI-powered academic preparation by providing personalized viva practice, automated technical question generation, progressive difficulty levels, and structured project evaluation. It helps students identify knowledge gaps, improve technical understanding, build confidence, and prepare more effectively for academic project demonstrations and evaluations.",
		  "github_url": "https://github.com/preetham-cpu/viva-x",
		  "demo_url": "https://viva-x-trtnv3egvvrltkgcuj7auj.streamlit.app/"
		}
	],
	"certifications": [
		"Infosys Springboard: Introduction to Unix",
		"Microsoft Azure AI Fundamentals",
		"Python Programming",
		"Machine Learning Fundamentals",
	],
}

st.markdown(
	"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');
:root { --bg:#070a12; --panel:#0d1220; --line:rgba(157,177,220,.13); --text:#edf2ff; --muted:#8792aa; --cyan:#63e6ff; --violet:#a78bfa; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { color:var(--text); background:radial-gradient(ellipse at 82% 4%,rgba(72,52,153,.22),transparent 30%),radial-gradient(ellipse at 6% 40%,rgba(24,118,153,.12),transparent 30%),var(--bg); }
.stApp:before { content:''; position:fixed; inset:0; pointer-events:none; opacity:.2; z-index:0; background-image:linear-gradient(rgba(138,162,210,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(138,162,210,.08) 1px,transparent 1px); background-size:48px 48px; mask-image:linear-gradient(to bottom,black,transparent 78%); }
[data-testid="stHeader"] { background:rgba(7,10,18,.75); }
[data-testid="stSidebar"] { background:rgba(10,14,25,.96); border-right:1px solid var(--line); }
[data-testid="stSidebar"] * { color:var(--text); }
.block-container { max-width:1420px; padding-top:2rem; padding-bottom:4rem; position:relative; }
.eyebrow,.mono { font-family:'DM Mono',monospace; letter-spacing:.13em; color:var(--cyan); font-size:.72rem; }
.topline { display:flex; justify-content:space-between; align-items:center; padding:4px 0 24px; border-bottom:1px solid var(--line); margin-bottom:30px; }
.status { color:#b6c1d5; font:11px 'DM Mono',monospace; letter-spacing:.08em; }
.status i { display:inline-block; width:7px; height:7px; margin-right:8px; border-radius:50%; background:#54e6a2; box-shadow:0 0 12px #54e6a2; }
.hero { position:relative; overflow:hidden; padding:50px 52px; border:1px solid rgba(133,160,220,.2); border-radius:24px; background:linear-gradient(115deg,rgba(16,26,45,.96),rgba(17,19,43,.86) 55%,rgba(35,25,72,.72)); box-shadow:0 24px 80px rgba(0,0,0,.26),inset 0 1px rgba(255,255,255,.04); }
.hero:after { content:''; position:absolute; width:370px;height:370px;right:4%;top:-50%; border-radius:50%; background:radial-gradient(circle,rgba(89,217,255,.2),rgba(143,102,255,.11) 38%,transparent 70%); filter:blur(8px); }
.hero h1 { font:600 clamp(2.6rem,6vw,5rem)/1.02 'Space Grotesk',sans-serif; letter-spacing:-.065em; margin:18px 0 14px; color:#f4f7ff; }
.hero h1 span { color:var(--cyan); text-shadow:0 0 32px rgba(99,230,255,.25); }
.hero-copy { max-width:610px; color:#aab5cb; font-size:1.04rem; line-height:1.8; margin:0 0 24px; }
.hero-meta { color:#aebbd2; font:12px 'DM Mono',monospace; letter-spacing:.04em; }
.hero-meta b { color:#eff6ff; font-weight:500; }
.hero-orbit { position:absolute; width:270px; height:270px; border:1px solid rgba(99,230,255,.14); border-radius:50%; right:8%; top:50%; transform:translateY(-50%); box-shadow:0 0 70px rgba(99,230,255,.06),inset 0 0 50px rgba(167,139,250,.05); }
.hero-orbit:before,.hero-orbit:after { content:''; position:absolute; inset:30px; border:1px solid rgba(167,139,250,.17); border-radius:50%; }
.hero-orbit:after { inset:75px; background:radial-gradient(circle,rgba(99,230,255,.19),rgba(99,230,255,.025) 70%); box-shadow:0 0 30px rgba(99,230,255,.18); }
.section-label { color:var(--muted); font:11px 'DM Mono',monospace; letter-spacing:.14em; text-transform:uppercase; margin:34px 0 15px; }
.metric { min-height:104px; padding:20px 21px; border:1px solid var(--line); border-radius:15px; background:linear-gradient(145deg,rgba(18,25,42,.92),rgba(12,17,30,.92)); }
.metric-label { color:var(--muted); font:10px 'DM Mono',monospace; letter-spacing:.12em; text-transform:uppercase; }
.metric-value { color:#f0f5ff; font:600 1.65rem 'Space Grotesk',sans-serif; margin-top:10px; }
.metric-value small { color:var(--cyan); font:11px 'DM Mono',monospace; margin-left:6px; }
.panel { height:100%; min-height:245px; padding:24px; border:1px solid var(--line); border-radius:17px; background:linear-gradient(150deg,rgba(16,23,39,.94),rgba(11,15,27,.95)); transition:transform .22s ease,border-color .22s ease,box-shadow .22s ease; }
.panel:hover { transform:translateY(-4px); border-color:rgba(99,230,255,.45); box-shadow:0 14px 40px rgba(0,0,0,.24),0 0 24px rgba(99,230,255,.06); }
.project-number { color:var(--cyan); font:12px 'DM Mono',monospace; }
.project-type { color:#8792aa; font:9px 'DM Mono',monospace; letter-spacing:.11em; margin-top:17px; }
.panel h3 { color:#eff4ff; font:600 1.27rem 'Space Grotesk',sans-serif; margin:9px 0; }
.panel p { color:#9da9c0; font-size:.91rem; line-height:1.7; min-height:72px; }
.tag { display:inline-block; margin:5px 5px 0 0; padding:5px 9px; border:1px solid rgba(99,230,255,.18); border-radius:20px; color:#b5eefa; background:rgba(99,230,255,.05); font:10px 'DM Mono',monospace; }
.skillbox { padding:18px; border:1px solid var(--line); border-radius:14px; background:rgba(13,18,32,.8); margin-bottom:10px; }
.skilltitle { color:#eef3ff; font:500 14px 'Space Grotesk',sans-serif; margin-bottom:10px; }
.timeline { border-left:1px solid rgba(99,230,255,.35); padding:2px 0 2px 20px; margin:6px 0 20px 5px; }
.timeline h4 { color:#eef3ff; margin:0 0 6px; font:600 15px 'Space Grotesk',sans-serif; }
.timeline p { color:#9da9c0; font-size:13px; line-height:1.65; margin:0; }
.footer { border-top:1px solid var(--line); padding-top:20px; margin-top:44px; color:#77839a; font:11px 'DM Mono',monospace; }
.stButton>button,.stLinkButton>a { border:1px solid rgba(99,230,255,.48)!important; border-radius:10px!important; color:#dffaff!important; background:linear-gradient(110deg,rgba(31,130,157,.2),rgba(121,85,200,.22))!important; box-shadow:0 0 18px rgba(99,230,255,.11),inset 0 0 12px rgba(99,230,255,.04)!important; transition:all .2s ease!important; }
.stButton>button:hover,.stLinkButton>a:hover { border-color:var(--cyan)!important; box-shadow:0 0 24px rgba(99,230,255,.3)!important; transform:translateY(-1px); }
[data-testid="stMetric"] { background:transparent; }
@media(max-width:700px) { .hero { padding:34px 25px; } .hero-orbit { opacity:.28; right:-100px; } .hero-copy { max-width:100%; } }
#portfolio-chat-panel { position:fixed; right:24px; bottom:150px; width:min(340px, calc(100vw - 48px)); max-height:min(480px, calc(100vh - 190px)); overflow:auto; z-index:9998; padding:18px; border:1px solid rgba(99,230,255,.28); border-radius:18px; background:rgba(9,13,24,.97); box-shadow:0 18px 60px rgba(0,0,0,.48),0 0 28px rgba(99,230,255,.09); backdrop-filter:blur(16px); }
.chat-head { display:flex; justify-content:space-between; align-items:center; margin-bottom:12px; color:#eef6ff; font:600 14px 'Space Grotesk',sans-serif; }
.chat-close { color:#8ea0bd!important; text-decoration:none!important; font-size:18px; }
.chat-message { margin:8px 0; padding:10px 12px; border-radius:12px; font-size:.85rem; line-height:1.55; }
.chat-user { margin-left:28px; color:#edfaff; background:rgba(99,230,255,.12); border:1px solid rgba(99,230,255,.16); }
.chat-bot { margin-right:28px; color:#bdc8db; background:rgba(255,255,255,.045); border:1px solid rgba(157,177,220,.09); }
.chat-launcher { position:fixed; right:24px; bottom:24px; z-index:9999; display:grid; place-items:center; width:58px; height:58px; border:1px solid rgba(99,230,255,.55); border-radius:50%; color:#07101a!important; text-decoration:none!important; background:linear-gradient(135deg,#63e6ff,#a78bfa); box-shadow:0 12px 36px rgba(99,230,255,.24),0 0 0 8px rgba(99,230,255,.055); font-size:28px; transition:transform .2s ease,box-shadow .2s ease; }
.chat-launcher:hover { transform:translateY(-3px) scale(1.03); box-shadow:0 16px 42px rgba(99,230,255,.34),0 0 0 10px rgba(99,230,255,.07); color:#07101a!important; }
[data-testid="stChatInput"] { position:fixed!important; right:24px!important; bottom:92px!important; width:min(340px, calc(100vw - 48px))!important; z-index:9999!important; }
</style>
""",
	unsafe_allow_html=True,
)


def get_ai_intro():
	"""Optionally create a short profile intro with Groq when configured."""
	api_key = os.getenv("GROQ_API_KEY")
	if not api_key:
		return None
	try:
		from groq import Groq

		result = Groq(api_key=api_key).chat.completions.create(
			model="openai/gpt-oss-20b",
			messages=[
				{
					"role": "user",
					"content": (
						"Write a concise, professional 2-sentence portfolio introduction "
						"for a second-year Computer Science Engineering student focused on "
						"AI/ML. Skills: Python, Machine Learning, Generative AI, SQL, Pandas, "
						"Scikit-learn, Git. Do not invent achievements. Return plain text only."
					),
				}
			],
			temperature=0.4,
		)
		return result.choices[0].message.content.strip()
	except Exception as exc:
		st.sidebar.warning(f"AI introduction unavailable: {exc}")
		return None


def get_chat_reply(question):
	"""Answer portfolio questions with Groq when available, plus useful local fallbacks."""
	api_key = os.getenv("GROQ_API_KEY")
	if api_key:
		try:
			from groq import Groq

			result = Groq(api_key=api_key).chat.completions.create(
				model="openai/gpt-oss-20b",
				messages=[
					{
						"role": "system",
						"content": (
							"You are Preetham Rao's portfolio assistant. Answer briefly and accurately "
							"about his skills, projects, education, and contact details. Use only "
							"the supplied profile facts and do not invent achievements."
						),
					},
					{
						"role": "system",
						"content": (
							f"Profile: name={STUDENT['name']}; role={STUDENT['role']}; "
							f"branch={STUDENT['branch']}; year={STUDENT['year']}; "
							f"cgpa={STUDENT['cgpa']}; location={STUDENT['location']}; "
							f"email={STUDENT['email']}; skills={', '.join(STUDENT['skills'])}; "
							f"projects={', '.join(project['name'] for project in STUDENT['projects'])}"
						),
					},
					{"role": "user", "content": question},
				],
				temperature=0.3,
			)
			return result.choices[0].message.content.strip()
		except Exception as exc:
			return f"I could not reach the AI assistant right now ({exc}). You can ask me about Preetham's skills, projects, education, or contact details."

	question_lower = question.lower()
	if any(word in question_lower for word in ("skill", "technology", "tech", "tools")):
		return "Preetham's core skills include Python, Machine Learning, Generative AI, SQL, Pandas, Scikit-learn, and Git."
	if any(word in question_lower for word in ("project", "work", "built")):
		names = ", ".join(project["name"] for project in STUDENT["projects"])
		return f"Selected projects include {names}."
	if any(word in question_lower for word in ("education", "study", "college", "cgpa", "year")):
		return f"Preetham is a {STUDENT['year']} {STUDENT['branch']} student with a CGPA of {STUDENT['cgpa']}."
	if any(word in question_lower for word in ("contact", "email", "reach", "hire")):
		return f"You can reach Preetham at {STUDENT['email']}."
	if any(word in question_lower for word in ("hello", "hi", "hey")):
		return "Hi! Ask me about Preetham's skills, projects, education, or contact details."
	return "I can help with Preetham's skills, projects, education, or contact information."


with st.sidebar:
	st.markdown('<div class="eyebrow">◈ PORTFOLIO CONSOLE</div>', unsafe_allow_html=True)
	st.markdown("## Preetham Rao")
	st.caption("AI / ML ENGINEER · STUDENT PROFILE")
	st.markdown("---")
	st.markdown("**NAVIGATION**")
	section = st.radio(
		"Navigate to",
		["Overview", "Projects", "Skills & Education", "Contact"],
		label_visibility="collapsed",
	)
	st.markdown("---")
	st.markdown("**PROFILE STATUS**")
	st.markdown('<div class="status"><i></i> OPEN TO OPPORTUNITIES</div>', unsafe_allow_html=True)
	st.markdown("")
	st.caption("Bengaluru, India · 2nd Year")
	if st.button("⚡ Generate AI introduction", use_container_width=True):
		with st.spinner("Generating profile copy…"):
			st.session_state["ai_intro"] = get_ai_intro()
		if not os.getenv("GROQ_API_KEY"):
			st.info("Add GROQ_API_KEY to your environment to enable AI-generated copy.")


st.markdown(
	'<div class="topline"><span class="eyebrow">PERSONAL PORTFOLIO / 2025—26</span>'
	'<span class="status"><i></i> SYSTEM ONLINE &nbsp;·&nbsp; AVAILABLE FOR OPPORTUNITIES</span></div>',
	unsafe_allow_html=True,
)

intro = st.session_state.get(
	"ai_intro",
	"Building thoughtful, data-driven solutions at the intersection of artificial intelligence and real-world problems.",
)

st.markdown(
	f"""
<section class="hero">
  <div class="hero-orbit"></div>
  <div class="eyebrow">HELLO, I'M</div>
  <h1>Preetham <span>Rao.</span></h1>
  <div class="mono">{STUDENT['role']}</div>
  <p class="hero-copy">{intro}</p>
  <div class="hero-meta"><b>{STUDENT['branch']}</b> &nbsp;·&nbsp; {STUDENT['location']}</div>
</section>
""",
	unsafe_allow_html=True,
)

if section == "Overview":
	st.markdown('<div class="section-label">01 / PROFILE SNAPSHOT</div>', unsafe_allow_html=True)
	cols = st.columns(4)
	metrics = [("ACADEMIC YEAR", STUDENT["year"], "IN PROGRESS"), ("CURRENT CGPA", STUDENT["cgpa"], "/ 10.0"), ("SELECTED PROJECTS", str(len(STUDENT["projects"])), "BUILT & LEARNING"), ("FOCUS AREA", "AI + ML", "CORE INTEREST")]
	for col, (label, value, note) in zip(cols, metrics):
		with col:
			st.markdown(f'<div class="metric"><div class="metric-label">{label}</div><div class="metric-value">{value}<small>{note}</small></div></div>', unsafe_allow_html=True)

	st.markdown('<div class="section-label">02 / SELECTED WORK</div>', unsafe_allow_html=True)
	project_cols = st.columns(3)
	for col, project in zip(project_cols, STUDENT["projects"]):
		tags = "".join(f'<span class="tag">{tech}</span>' for tech in project["stack"])
		with col:
			st.markdown(f'<article class="panel"><div class="project-number">PROJECT / {project["number"]}</div><div class="project-type">{project["type"]}</div><h3>{project["name"]}</h3><p>{project["summary"]}</p>{tags}</article>', unsafe_allow_html=True)

	st.markdown('<div class="section-label">03 / EXPERIENCE & DIRECTION</div>', unsafe_allow_html=True)
	left, right = st.columns([1.2, 1])
	with left:
		st.markdown('<div class="skillbox"><div class="eyebrow">EXPERIENCE</div><div class="timeline"><h4>Data Science Intern</h4><p>Three-month internship experience in data science. Focused on building practical foundations in data analysis and applied machine learning.</p></div></div>', unsafe_allow_html=True)
	with right:
		st.markdown('<div class="skillbox"><div class="eyebrow">CAREER OBJECTIVE</div><div class="timeline"><h4>AI / ML Engineer</h4><p>Interested in creating responsible, useful AI systems and translating technical ideas into clear, impactful products.</p></div></div>', unsafe_allow_html=True)

elif section == "Projects":
	st.markdown('<div class="section-label">PROJECT ARCHIVE / SELECTED WORK</div>', unsafe_allow_html=True)
	for row_start in range(0, len(STUDENT["projects"]), 2):
		cols = st.columns(2)
		for col, project in zip(cols, STUDENT["projects"][row_start : row_start + 2]):
			tags = "".join(f'<span class="tag">{tech}</span>' for tech in project["stack"])
			with col:
				st.markdown(f'<article class="panel"><div class="project-number">PROJECT / {project["number"]}</div><div class="project-type">{project["type"]}</div><h3>{project["name"]}</h3><p>{project["summary"]}</p>{tags}</article>', unsafe_allow_html=True)

elif section == "Skills & Education":
	st.markdown('<div class="section-label">TECHNICAL TOOLKIT</div>', unsafe_allow_html=True)
	skill_cols = st.columns(3)
	categories = [("LANGUAGES & DATA", ["Python", "SQL", "Pandas"]), ("AI & MACHINE LEARNING", ["Machine Learning", "Generative AI", "Scikit-learn"]), ("TOOLS & WORKFLOW", ["Git"]) ]
	for col, (title, items) in zip(skill_cols, categories):
		with col:
			tags = "".join(f'<span class="tag">{skill}</span>' for skill in items)
			st.markdown(f'<div class="skillbox"><div class="skilltitle">{title}</div>{tags}</div>', unsafe_allow_html=True)
	st.markdown('<div class="section-label">EDUCATION & CREDENTIALS</div>', unsafe_allow_html=True)
	edu, certs = st.columns([1, 1])
	with edu:
		st.markdown(f'<div class="skillbox"><div class="eyebrow">EDUCATION</div><div class="timeline"><h4>{STUDENT["branch"]}</h4><p>{STUDENT["year"]} · CGPA {STUDENT["cgpa"]} / 10<br>{STUDENT["location"]}</p></div></div>', unsafe_allow_html=True)
	with certs:
		cert_html = "".join(f'<div class="timeline"><h4>{certificate}</h4><p>Professional certification</p></div>' for certificate in STUDENT["certifications"])
		st.markdown(f'<div class="skillbox"><div class="eyebrow">CERTIFICATIONS</div>{cert_html}</div>', unsafe_allow_html=True)

else:
	st.markdown('<div class="section-label">LET’S BUILD SOMETHING MEANINGFUL</div>', unsafe_allow_html=True)
	contact, links = st.columns([1.1, 1])
	with contact:
		st.markdown(f'<div class="skillbox"><div class="eyebrow">CONTACT</div><h3>{STUDENT["email"]}</h3><p style="color:#9da9c0">For opportunities, collaboration, or a thoughtful conversation about AI and machine learning.</p></div>', unsafe_allow_html=True)
		st.link_button("✉  Send an email", f"mailto:{STUDENT['email']}")
	with links:
		st.markdown('<div class="skillbox"><div class="eyebrow">ELSEWHERE</div><p style="color:#9da9c0">Explore my professional and open-source profiles.</p></div>', unsafe_allow_html=True)
		st.link_button("GitHub ↗", STUDENT["github"])
		st.link_button("LinkedIn ↗", STUDENT["linkedin"])

if "chat_history" not in st.session_state:
	st.session_state["chat_history"] = [
		("assistant", "Hi! I’m Preetham’s portfolio assistant. What would you like to know?")
	]

chat_open = st.query_params.get("chat") == "1"

if chat_open:
	messages = []
	for role, text in st.session_state["chat_history"][-8:]:
		css_class = "chat-user" if role == "user" else "chat-bot"
		messages.append(
			f'<div class="chat-message {css_class}">{escape(text)}</div>'
		)
	message_html = "".join(messages)
	st.markdown(
		f'<div id="portfolio-chat-panel">'
		f'<div class="chat-head"><span>⚡ Portfolio Chat</span>'
		f'<a class="chat-close" href="?chat=0" title="Close chat">×</a></div>'
		f'{message_html}</div>',
		unsafe_allow_html=True,
	)

	question = st.chat_input("Ask about skills, projects, or contact")
	if question:
		st.session_state["chat_history"].append(("user", question))
		st.session_state["chat_history"].append(("assistant", get_chat_reply(question)))
		st.rerun()

if chat_open:
	st.markdown('<a class="chat-launcher" href="?chat=0" title="Close portfolio chat">⚡</a>', unsafe_allow_html=True)
else:
	st.markdown('<a class="chat-launcher" href="?chat=1" title="Open portfolio chat">⚡</a>', unsafe_allow_html=True)

st.markdown('<div class="footer">PREETHAM RAO &nbsp;·&nbsp; DESIGNED WITH INTENTION &nbsp;·&nbsp; BUILT WITH PYTHON + STREAMLIT</div>', unsafe_allow_html=True)
