import streamlit as st
import datetime

# 1. Konfigurasi Halaman Streamlit agar melebar penuh
st.set_page_config(page_title="Profil Aleeya Wae", page_icon="🧑‍🎨", layout="wide")

# 2. Data Profil Utama
profile = {
    "full_name": "Aleeya Wae",
    "nickname": ["Ale", "Wae"],
    "birthplace": "Dumai",
    "birthdate": "August 30, 2005",
    "current_city": "Rumbai, Pekanbaru",
    "alumni": "SMAS YKPP Dumai",
    "university": "Politeknik Caltex Riau",
    "study_program": "Electronic Systems Engineering Technology",
    "quote": "Engineering meets artistry – I build circuits and paint worlds."
}

# 3. Hitung Umur Otomatis
birth = datetime.date(2005, 8, 30)
today = datetime.date.today()
age = today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))

# 4. Penggabungan HTML + CSS + JS Estetik Milik Anda Langsung di Sini
html_template = f"""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Aleeya Wae — Personal Introduction</title>
  <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght=300;400;500;600;700&family=Playfair+Display:ital,wght=0,700;1,400&display=swap" rel="stylesheet"/>
  <style>
    :root {{
      --violet:   #7C3AED;
      --fuchsia:  #D946EF;
      --rose:     #FB7185;
      --amber:    #FBBF24;
      --teal:     #2DD4BF;
      --sky:      #38BDF8;
      --dark:     #0F0A1E;
      --card:     #1A1233;
      --surface:  #231A40;
      --text:     #F1F0F5;
      --muted:    #9B8EC4;
    }}

    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      font-family: 'Space Grotesk', sans-serif;
      background: var(--dark);
      color: var(--text);
      overflow-x: hidden;
    }}

    .bg-orbs {{ position: fixed; inset: 0; z-index: 0; pointer-events: none; }}
    .orb {{ position: absolute; border-radius: 50%; filter: blur(80px); opacity: 0.18; animation: drift 12s ease-in-out infinite alternate; }}
    .orb-1 {{ width: 500px; height: 500px; background: var(--violet); top: -150px; left: -150px; }}
    .orb-2 {{ width: 400px; height: 400px; background: var(--fuchsia); top: 30%; right: -100px; animation-delay: -4s; }}
    .orb-3 {{ width: 350px; height: 350px; background: var(--teal); bottom: 0; left: 20%; animation-delay: -8s; }}
    @keyframes drift {{ from {{ transform: translate(0, 0) scale(1); }} to {{ transform: translate(30px, -30px) scale(1.08); }} }}

    nav {{
      position: fixed; top: 0; width: 100%; z-index: 100; backdrop-filter: blur(20px);
      background: rgba(15, 10, 30, 0.7); border-bottom: 1px solid rgba(124, 58, 237, 0.2);
      padding: 0 2rem; display: flex; align-items: center; justify-content: space-between; height: 60px;
    }}
    .nav-logo {{ font-family: 'Playfair Display', serif; font-style: italic; font-size: 1.4rem; background: linear-gradient(135deg, var(--fuchsia), var(--amber)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }}
    .nav-links {{ display: flex; gap: 1.5rem; list-style: none; }}
    .nav-links a {{ color: var(--muted); text-decoration: none; font-size: 0.875rem; font-weight: 500; letter-spacing: 0.05em; text-transform: uppercase; transition: color 0.2s; }}
    .nav-links a:hover {{ color: var(--text); }}

    .wrapper {{ position: relative; z-index: 1; }}
    #hero {{ min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 80px 2rem 2rem; text-align: center; }}
    .hero-inner {{ max-width: 700px; }}
    .avatar-ring {{ width: 130px; height: 130px; margin: 0 auto 1.5rem; border-radius: 50%; background: linear-gradient(135deg, var(--violet), var(--fuchsia), var(--amber)); padding: 4px; animation: spin-ring 6s linear infinite; }}
    @keyframes spin-ring {{ from {{ filter: hue-rotate(0deg); }} to {{ filter: hue-rotate(360deg); }} }}
    .avatar-inner {{ width: 100%; height: 100%; border-radius: 50%; background: var(--card); display: flex; align-items: center; justify-content: center; font-size: 3.5rem; }}
    .badge {{ display: inline-block; padding: 4px 14px; border-radius: 999px; font-size: 0.75rem; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; background: rgba(217, 70, 239, 0.15); border: 1px solid rgba(217, 70, 239, 0.4); color: var(--fuchsia); margin-bottom: 1rem; }}
    h1 {{ font-family: 'Playfair Display', serif; font-size: clamp(2.8rem, 7vw, 5rem); line-height: 1.1; background: linear-gradient(135deg, #fff 30%, var(--fuchsia) 60%, var(--amber)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 0.5rem; }}
    
    .hero-nickname {{ display: flex; gap: 0.5rem; justify-content: center; flex-wrap: wrap; margin-bottom: 1.2rem; }}
    .nick-chip {{ padding: 4px 12px; border-radius: 6px; font-size: 0.85rem; background: rgba(124, 58, 237, 0.2); border: 1px solid rgba(124, 58, 237, 0.5); color: #c4b5fd; }}
    .hero-quote {{ font-style: italic; font-size: 1.05rem; color: var(--muted); margin-bottom: 2rem; }}
    .hero-cta {{ display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap; }}
    .btn {{ padding: 10px 24px; border-radius: 10px; font-size: 0.9rem; font-weight: 600; cursor: pointer; text-decoration: none; transition: all 0.25s; }}
    .btn-primary {{ background: linear-gradient(135deg, var(--violet), var(--fuchsia)); color: #fff; border: none; box-shadow: 0 0 20px rgba(217, 70, 239, 0.4); }}
    .btn-primary:hover {{ transform: translateY(-2px); box-shadow: 0 0 30px rgba(217, 70, 239, 0.6); }}
    .btn-outline {{ background: transparent; color: var(--text); border: 1.5px solid rgba(255,255,255,0.2); }}
    .btn-outline:hover {{ border-color: var(--teal); color: var(--teal); }}

    section {{ padding: 80px 2rem; max-width: 1100px; margin: 0 auto; }}
    .section-label {{ font-size: 0.75rem; font-weight: 700; letter-spacing: 0.15em; text-transform: uppercase; color: var(--teal); margin-bottom: 0.5rem; }}
    .section-title {{ font-family: 'Playfair Display', serif; font-size: clamp(1.8rem, 4vw, 2.8rem); margin-bottom: 2.5rem; }}

    .info-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem; }}
    .info-card {{ background: var(--card); border-radius: 16px; padding: 1.4rem; border: 1px solid rgba(255,255,255,0.06); transition: transform 0.25s, box-shadow 0.25s; position: relative; overflow: hidden; }}
    .info-card::before {{ content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px; }}
    .info-card:nth-child(1)::before {{ background: linear-gradient(90deg, var(--violet), var(--fuchsia)); }}
    .info-card:nth-child(2)::before {{ background: linear-gradient(90deg, var(--fuchsia), var(--rose)); }}
    .info-card:nth-child(3)::before {{ background: linear-gradient(90deg, var(--amber), var(--rose)); }}
    .info-card:nth-child(4)::before {{ background: linear-gradient(90deg, var(--teal), var(--sky)); }}
    .info-card:hover {{ transform: translateY(-4px); box-shadow: 0 12px 30px rgba(0,0,0,0.4); }}
    .info-card-icon {{ font-size: 1.8rem; margin-bottom: 0.6rem; }}
    .info-card-label {{ font-size: 0.7rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.1em; color: var(--muted); margin-bottom: 0.3rem; }}
    .info-card-value {{ font-size: 1rem; font-weight: 600; }}

    .age-display {{ display: inline-flex; align-items: baseline; gap: 0.4rem; font-family: 'Playfair Display', serif; }}
    #age-number {{ font-size: 2.5rem; font-weight: 700; color: var(--amber); }}

    .edu-timeline {{ display: flex; flex-direction: column; gap: 1.2rem; }}
    .edu-item {{ display: flex; gap: 1.2rem; align-items: flex-start; background: var(--card); border-radius: 16px; padding: 1.4rem; border: 1px solid rgba(255,255,255,0.06); transition: transform 0.25s; }}
    .edu-item:hover {{ transform: translateX(6px); }}
    .edu-dot {{ width: 44px; height: 44px; border-radius: 12px; flex-shrink: 0; display: flex; align-items: center; justify-content: center; font-size: 1.4rem; }}
    .edu-dot-1 {{ background: linear-gradient(135deg, var(--violet), var(--fuchsia)); }}
    .edu-dot-2 {{ background: linear-gradient(135deg, var(--teal), var(--sky)); }}
    .edu-name {{ font-weight: 600; margin-bottom: 0.25rem; }}
    .edu-program {{ font-size: 0.85rem; color: var(--muted); }}

    .hobby-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1.2rem; }}
    .hobby-card {{ background: var(--card); border-radius: 20px; padding: 1.8rem 1.4rem; text-align: center; border: 1px solid rgba(255,255,255,0.06); cursor: pointer; transition: all 0.3s; position: relative; overflow: hidden; }}
    .hobby-card::after {{ content: ''; position: absolute; inset: 0; background: radial-gradient(circle at 50% 110%, rgba(217,70,239,0.15) 0%, transparent 70%); opacity: 0; transition: opacity 0.3s; }}
    .hobby-card:hover::after {{ opacity: 1; }}
    .hobby-card:hover {{ transform: translateY(-6px); border-color: rgba(217,70,239,0.3); }}
    .hobby-icon {{ font-size: 2.8rem; margin-bottom: 0.8rem; display: block; }}
    .hobby-name {{ font-weight: 700; font-size: 1.1rem; margin-bottom: 0.4rem; }}
    .hobby-desc {{ font-size: 0.8rem; color: var(--muted); }}

    .skills-grid {{ display: flex; flex-direction: column; gap: 1.4rem; }}
    .skill-meta {{ display: flex; justify-content: space-between; margin-bottom: 0.4rem; }}
    .skill-name {{ font-weight: 600; font-size: 0.95rem; }}
    .skill-pct {{ font-size: 0.85rem; color: var(--muted); }}
    .skill-track {{ height: 10px; background: rgba(255,255,255,0.07); border-radius: 99px; overflow: hidden; }}
    .skill-fill {{ height: 100%; border-radius: 99px; width: 0; transition: width 1.4s cubic-bezier(.22,1,.36,1); }}
    .sf-1 {{ background: linear-gradient(90deg, var(--violet), var(--fuchsia)); }}
    .sf-2 {{ background: linear-gradient(90deg, var(--fuchsia), var(--rose)); }}
    .sf-3 {{ background: linear-gradient(90deg, var(--amber), var(--rose)); }}
    .sf-4 {{ background: linear-gradient(90deg, var(--teal), var(--sky)); }}

    #contact {{ text-align: center; padding: 80px 2rem; }}
    .contact-card {{ max-width: 540px; margin: 0 auto; background: var(--card); border-radius: 24px; padding: 3rem 2rem; border: 1px solid rgba(255,255,255,0.06); position: relative; overflow: hidden; }}
    .contact-card::before {{ content: ''; position: absolute; inset: 0; background: radial-gradient(circle at 50% 0%, rgba(124,58,237,0.2), transparent 60%); }}
    .contact-card > * {{ position: relative; }}
    .contact-emoji {{ font-size: 3rem; margin-bottom: 1rem; }}
    .contact-title {{ font-family: 'Playfair Display', serif; font-size: 1.8rem; margin-bottom: 0.6rem; }}
    .contact-sub {{ color: var(--muted); margin-bottom: 1.8rem; line-height: 1.6; }}
    .location-pill {{ display: inline-flex; align-items: center; gap: 0.5rem; background: rgba(45, 212, 191, 0.1); border: 1px solid rgba(45,212,191,0.3); color: var(--teal); padding: 8px 18px; border-radius: 99px; font-size: 0.875rem; font-weight: 600; }}

    footer {{ text-align: center; padding: 2rem; border-top: 1px solid rgba(255,255,255,0.06); color: var(--muted); font-size: 0.8rem; }}
    footer span {{ color: var(--fuchsia); }}
    .reveal {{ opacity: 0; transform: translateY(30px); transition: opacity 0.7s ease, transform 0.7s ease; }}
    .reveal.visible {{ opacity: 1; transform: none; }}
    @media (max-width: 600px) {{ .nav-links {{ display: none; }} section {{ padding: 60px 1rem; }} }}
  </style>
</head>
<body>

<div class="bg-orbs">
  <div class="orb orb-1"></div>
  <div class="orb orb-2"></div>
  <div class="orb orb-3"></div>
</div>

<nav>
  <span class="nav-logo">Aleeya Wae</span>
  <ul class="nav-links">
    <li><a href="#about">About</a></li>
    <li><a href="#education">Education</a></li>
    <li><a href="#hobbies">Hobbies</a></li>
    <li><a href="#skills">Skills</a></li>
    <li><a href="#contact">Contact</a></li>
  </ul>
</nav>

<div class="wrapper">
  <!-- HERO -->
  <section id="hero">
    <div class="hero-inner">
      <div class="avatar-ring"><div class="avatar-inner">🧑‍🎨</div></div>
      <div class="badge">✦ Electronic Systems Engineer · Artist · Athlete</div>
      <h1>{profile["full_name"]}</h1>
      <div class="hero-nickname">
        <span class="nick-chip">Ale</span>
        <span class="nick-chip">Wae</span>
      </div>
      <p class="hero-quote">"{profile['quote']}"</p>
      <div class="hero-cta">
        <a href="#about" class="btn btn-primary">Explore My Story →</a>
        <a href="#contact" class="btn btn-outline">Say Hello 👋</a>
      </div>
    </div>
  </section>

  <!-- ABOUT -->
  <section id="about">
    <p class="section-label">01 — About</p>
    <h2 class="section-title">Nice to Meet You 👋</h2>
    <div class="info-grid reveal">
      <div class="info-card">
        <div class="info-card-icon">🎂</div>
        <div class="info-card-label">Birthday</div>
        <div class="info-card-value">{profile["birthdate"]}</div>
      </div>
      <div class="info-card">
        <div class="info-card-icon">🏙️</div>
        <div class="info-card-label">Birthplace</div>
        <div class="info-card-value">{profile["birthplace"]}</div>
      </div>
      <div class="info-card">
        <div class="info-card-icon">📍</div>
        <div class="info-card-label">Lives In</div>
        <div class="info-card-value">{profile["current_city"]}</div>
      </div>
      <div class="info-card">
        <div class="info-card-icon">🎂</div>
        <div class="info-card-label">Age</div>
        <div class="age-display">
          <span id="age-number">{age}</span>
          <span style="color:var(--muted);font-size:0.9rem">years old</span>
        </div>
      </div>
    </div>
  </section>

  <!-- EDUCATION -->
  <section id="education">
    <p class="section-label">02 — Education</p>
    <h2 class="section-title">Academic Journey 🎓</h2>
    <div class="edu-timeline reveal">
      <div class="edu-item">
        <div class="edu-dot edu-dot-1">🏫</div>
        <div>
          <div class="edu-name">{profile["alumni"]}</div>
          <div class="edu-program">High School · Dumai, Riau</div>
        </div>
      </div>
      <div class="edu-item">
        <div class="edu-dot edu-dot-2">🎓</div>
        <div>
          <div class="edu-name">{profile["university"]}</div>
          <div class="edu-program">{profile["study_program"]}</div>
        </div>
      </div>
    </div>
  </section>

  <!-- HOBBIES -->
  <section id="hobbies">
    <p class="section-label">03 — Hobbies</p>
    <h2 class="section-title">What I Love Doing 🌈</h2>
    <div class="hobby-grid reveal">
      <div class="hobby-card">
        <span class="hobby-icon">✏️</span>
        <div class="hobby-name">Drawing</div>
        <div class="hobby-desc">Sketching ideas and characters</div>
      </div>
      <div class="hobby-card">
        <span class="hobby-icon">🎨</span>
        <div class="hobby-name">Painting</div>
        <div class="hobby-desc">Bringing colors to life on canvas</div>
      </div>
      <div class="hobby-card">
        <span class="hobby-icon">🏸</span>
        <div class="hobby-name">Badminton</div>
        <div class="hobby-desc">Smashing it on the court</div>
      </div>
      <div class="hobby-card">
        <span class="hobby-icon">🎮</span>
        <div class="hobby-name">Gaming</div>
        <div class="hobby-desc">Exploring virtual worlds</div>
      </div>
    </div>
  </section>

  <!-- SKILLS -->
  <section id="skills">
    <p class="section-label">04 — Skills</p>
    <h2 class="section-title">My Strengths ⚡</h2>
    <div class="skills-grid reveal" id="skills-grid">
      <div class="skill-row">
        <div class="skill-meta"><span class="skill-name">Electronics</span><span class="skill-pct">80%</span></div>
        <div class="skill-track"><div class="skill-fill sf-1" data-level="80"></div></div>
      </div>
      <div class="skill-row">
        <div class="skill-meta"><span class="skill-name">Drawing & Art</span><span class="skill-pct">90%</span></div>
        <div class="skill-track"><div class="skill-fill sf-2" data-level="90"></div></div>
      </div>
      <div class="skill-row">
        <div class="skill-meta"><span class="skill-name">Badminton</span><span class="skill-pct">75%</span></div>
        <div class="skill-track"><div class="skill-fill sf-3" data-level="75"></div></div>
      </div>
      <div class="skill-row">
        <div class="skill-meta"><span class="skill-name">Problem Solving</span><span class="skill-pct">85%</span></div>
        <div class="skill-track"><div class="skill-fill sf-4" data-level="85"></div></div>
      </div>
    </div>
  </section>

  <!-- CONTACT -->
  <section id="contact" style="max-width:100%">
    <div class="contact-card reveal">
      <div class="contact-emoji">✨</div>
      <div class="contact-title">Let's Connect!</div>
      <p class="contact-sub">
        I'm a student of Electronic Systems Engineering who loves to draw, paint, smash shuttlecocks, and explore virtual worlds. Always open to fun collaborations and new friendships!
      </p>
      <div class="location-pill">📍 {profile["current_city"]}, Indonesia</div>
    </div>
  </section>

  <footer>Made with 💜 by <span>Aleeya Wae</span> · Politeknik Caltex Riau</footer>
</div>

<script>
  const reveals = document.querySelectorAll('.reveal');
  const ro = new IntersectionObserver((entries) => {{
    entries.forEach(e => {{ if (e.isIntersecting) {{ e.target.classList.add('visible'); ro.unobserve(e.target); }} }});
  }}, {{ threshold: 0.15 }});
  reveals.forEach(el => ro.observe(el));

  const skillObserver = new IntersectionObserver((entries) => {{
    entries.forEach(e => {{
      if (e.isIntersecting) {{
        e.target.querySelectorAll('.skill-fill').forEach(bar => {{ bar.style.width = bar.dataset.level + '%'; }});
        skillObserver.unobserve(e.target);
      }}
    }});
  }}, {{ threshold: 0.3 }});
  const skillGrid = document.getElementById('skills-grid');
  if (skillGrid) skillObserver.observe(skillGrid);

  document.querySelectorAll('.hobby-card').forEach(card => {{
    card.addEventListener('click', () => {{
      card.style.transform = 'scale(0.95)';
      setTimeout(() => card.style.transform = '', 200);
    }});
  }});
</script>
</body>
</html>
"""

# 5. Tampilkan Ke Layar Streamlit Tanpa Ampun
st.components.v1.html(html_template, height=2000, scrolling=True)

# 6. Sembunyikan aksesoris Streamlit biar 100% full screen murni web Anda
st.markdown("""
    <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        .block-container {padding: 0rem;}
        iframe {border: none;}
    </style>
""", unsafe_allow_html=True)