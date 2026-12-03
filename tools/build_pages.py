"""Builds the 10 HTML pages of the Hervé Gilles website.
Run: python3 build_pages.py   (only needed if you want to regenerate pages)."""
import json

SITE = "https://[ADD: your-github-username].github.io/[ADD: repo-name]"

def head(file, title, desc, bodycls):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0B0B0D">
<link rel="canonical" href="{SITE}/{file}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/images/1.jpg">
<meta property="og:url" content="{SITE}/{file}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="assets/images/favicon.svg">
<link rel="apple-touch-icon" href="assets/images/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Inter:wght@300;400;500;600&family=Pinyon+Script&display=swap" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css" rel="stylesheet">
<link href="assets/css/style.css" rel="stylesheet">
</head>
<body class="{bodycls}">
<a class="skip-link" href="#main">Skip to main content</a>
<div id="site-header"></div>
<main id="main">
'''

def foot(videos=False):
    v = '<script src="assets/js/videos.js"></script>\n' if videos else ''
    return f'''</main>
<div id="site-footer"></div>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
{v}<script src="assets/js/main.js"></script>
</body>
</html>
'''

def page_hero(crumb, eyebrow, title, lead, img, note=""):
    n = f'<div class="hero-note reveal" data-delay="400">{note}</div>' if note else ''
    return f'''<section class="page-hero img-{img}" aria-labelledby="page-title">
  <div class="orb gold" style="width:380px;height:380px;top:8%;left:-6%"></div>
  <div class="orb rose" style="width:420px;height:420px;bottom:-10%;right:-8%"></div>
  <div class="container position-relative">
    <p class="breadcrumb-lux reveal"><a href="index.html">Home</a><span>/</span>{crumb}</p>
    <span class="eyebrow both reveal">{eyebrow}</span>
    <h1 id="page-title" class="reveal" data-delay="100"><span class="text-gold">{title}</span></h1>
    <p class="lead-lux reveal" data-delay="200">{lead}</p>
    {n}
    <div class="waveform mt-4" data-waveform="56"></div>
  </div>
</section>
<div class="keys-divider" aria-hidden="true"></div>
'''

def band(img, quote, cite, velvet=False):
    return f'''<section class="photo-band quote-band img-{img}{' velvet' if velvet else ''}" aria-label="Quote">
  <div class="container"><blockquote class="reveal"><span class="q-mark" aria-hidden="true">&ldquo;</span>
  <p class="q-text">{quote}</p><footer>{cite}</footer></blockquote></div>
</section>
'''

def head_sec(eyebrow, title, lead="", center=True):
    c = ' text-center' if center else ''
    e = ' both' if center else ''
    l = f'<p class="lead-lux mx-auto mw-760 mt-3">{lead}</p>' if lead and center else (f'<p class="lead-lux mt-3">{lead}</p>' if lead else '')
    return f'<div class="{c.strip()} mb-5 reveal"><span class="eyebrow{e}">{eyebrow}</span><h2>{title}</h2><div class="gold-rule{" center" if center else " left"}"><i class="bi bi-music-note-beamed"></i></div>{l}</div>'

def icon_card(icon, title, text, delay=0):
    return f'<div class="col-md-6 col-lg-4 reveal" data-delay="{delay}"><div class="glass-card icon-card"><div class="icon"><i class="bi {icon}"></i></div><h3>{title}</h3><p>{text}</p></div></div>'

pages = {}

# =========================================================== HOME
home_ld = json.dumps({
 "@context": "https://schema.org", "@type": "Person", "name": "Hervé Gilles",
 "jobTitle": "Composer and Pianist", "url": SITE + "/index.html",
 "image": SITE + "/assets/images/1.jpg",
 "sameAs": ["https://www.youtube.com/@hervich", "https://www.facebook.com/herve.gilles.3532",
            "https://www.instagram.com/compositeur_hervegilles/", "https://x.com/herve_gill60519",
            "https://www.threads.com/@compositeur_hervegilles"],
 "description": "French composer, music creator and pianist with over 110,000 YouTube subscribers."
}, ensure_ascii=False)

h = head("index.html", "Hervé Gilles | Compositeur & Pianiste, Composer and Pianist",
         "Hervé Gilles is a French composer and pianist who turns feelings, moments and stories into piano music. 110K+ YouTube subscribers.", "img-3")
h = h.replace("</head>", f'<script type="application/ld+json">{home_ld}</script>\n</head>')
h += '''
<section class="hero" aria-labelledby="hero-title">
  <div class="hero-media"><img src="assets/images/1.jpg" alt="Hervé Gilles, French composer and pianist, at the piano" fetchpriority="high"></div>
  <div class="orb gold" style="width:520px;height:520px;top:6%;right:12%"></div>
  <div class="orb rose" style="width:460px;height:460px;bottom:-8%;left:-6%"></div>
  <div class="container">
    <div class="row align-items-center g-5">
      <div class="col-lg-7">
        <div class="hero-content">
          <span class="badge-pill reveal"><i class="bi bi-youtube"></i> 110K+ subscribers on YouTube</span>
          <p class="script reveal" data-delay="100" style="font-size:clamp(1.8rem,4vw,2.6rem);margin:0 0 .4rem">Compositeur &amp; Pianiste</p>
          <h1 id="hero-title" class="hero-title reveal" data-delay="200"><span class="text-gold">Hervé</span><span>Gilles</span></h1>
          <p class="hero-tagline reveal" data-delay="300">Where a feeling becomes a melody, and a moment becomes music.</p>
          <p class="hero-sub reveal" data-delay="400">Original piano compositions that capture a mood, a memory or a story, shaped through rhythm, tempo and melody.</p>
          <div class="hero-cta reveal" data-delay="500">
            <a class="btn btn-gold" href="music.html"><i class="bi bi-play-circle"></i> Listen to the Music</a>
            <a class="btn btn-ghost" href="about.html">Discover the Artist</a>
          </div>
        </div>
      </div>
      <div class="col-lg-5 d-none d-lg-block">
        <div class="hero-card reveal-right" data-delay="500">
          <small>Now on stage</small>
          <span class="big text-gold">110K+</span>
          <small>Listeners subscribed on YouTube</small>
          <div class="waveform mt-4" data-waveform="30"></div>
        </div>
      </div>
    </div>
  </div>
  <a class="hero-scroll text-decoration-none" href="#stats" aria-label="Scroll down">Scroll</a>
</section>

<section id="stats" class="stats-strip" aria-label="The artist in numbers">
  <div class="container"><div class="row g-0">
    <div class="col-6 col-md-3"><div class="stat"><span class="stat-num" data-count="110" data-suffix="K+">110K+</span><span class="stat-label">YouTube subscribers</span></div></div>
    <div class="col-6 col-md-3"><div class="stat"><span class="stat-num" data-count="21">21</span><span class="stat-label">Featured pieces</span></div></div>
    <div class="col-6 col-md-3"><div class="stat"><span class="stat-num" data-count="50" data-suffix="+">50+</span><span class="stat-label">Years of life in every note</span></div></div>
    <div class="col-6 col-md-3"><div class="stat"><span class="stat-num"><i class="bi bi-music-note-beamed"></i></span><span class="stat-label">One instrument: the piano</span></div></div>
  </div></div>
</section>

<section class="section surface-midnight" aria-labelledby="about-t">
  <div class="container"><div class="row align-items-center g-5">
    <div class="col-lg-6 reveal-left"><div class="overlap"><img class="ov-a" src="assets/images/2.jpg" alt="Portrait of Hervé Gilles" loading="lazy"><img class="ov-b" src="assets/images/8.jpg" alt="Hands on the piano keys, candlelit atmosphere" loading="lazy"></div></div>
    <div class="col-lg-6 reveal-right">
      <span class="eyebrow">The Artist</span>
      <h2 id="about-t">He does not simply make songs.</h2>
      <div class="gold-rule left"><i class="bi bi-music-note-beamed"></i></div>
      <p class="lead-lux drop-cap">Hervé Gilles is a French composer, music creator and pianist. He listens for the feeling inside a moment, the weight inside a memory, the story inside a silence, and then he gives it a voice at the piano.</p>
      <p>Tempo, rhythm and melody are his language. Together they make music that feels personal to the person listening, which is why more than 110,000 people have chosen to follow him on YouTube.</p>
      <div class="signature mb-4">Hervé Gilles</div>
      <a class="btn btn-ghost" href="about.html">Read his story</a>
    </div>
  </div></div>
</section>

<section class="section surface-dark" aria-labelledby="feat-t">
  <div class="container">
    ''' + head_sec("Featured Performance", "Press play, close your eyes") .replace('<h2>', '<h2 id="feat-t">') + '''
    <div class="row justify-content-center"><div class="col-lg-9 reveal-zoom"><div data-featured-video="1"></div></div></div>
    <p class="text-center text-muted mt-4 small">Videos load only when you press play, keeping the page fast and private.</p>
  </div>
</section>

<section class="section surface-velvet" aria-labelledby="latest-t">
  <div class="container">
    ''' + head_sec("Latest Music", "A taste of the collection", "Six pieces from the collection of 21. Each one is a small world with its own tempo and colour.").replace('<h2>', '<h2 id="latest-t">') + '''
    <div class="row g-4" data-piece-grid data-ids="2,3,4,6,12,15"></div>
    <div class="text-center mt-5 reveal"><a class="btn btn-gold" href="music.html">Explore all 21 pieces</a></div>
  </div>
</section>

''' + band(13, "Music begins where words run out. I try to catch the feeling before it disappears.", "Artistic philosophy &middot; paraphrased [ADD: confirm wording with client]") + '''

<section class="section surface-midnight" aria-labelledby="craft-t">
  <div class="container">
    ''' + head_sec("The Craft", "Rhythm. Tempo. Melody.", "Three elements, one emotional signature.").replace('<h2>', '<h2 id="craft-t">') + '''
    <div class="row g-4">
      ''' + icon_card("bi-activity", "Rhythm", "The pulse beneath the piece. It decides whether a moment feels restless, tender or resolute.", 0) + icon_card("bi-speedometer2", "Tempo", "The speed of feeling. Slow tempos let emotion open up; brisker ones carry stories forward.", 120) + icon_card("bi-music-note-list", "Melody", "The line you remember afterward. Simple enough to hum, deep enough to keep returning to.", 240) + '''
    </div>
  </div>
</section>

<section class="section surface-dark" aria-labelledby="voice-t">
  <div class="container"><div class="row align-items-center g-5">
    <div class="col-lg-6 order-lg-2 reveal-right"><div class="frame-gold"><img class="media ar-4x5" src="assets/images/5.jpg" alt="Atmospheric portrait representing Hervé Gilles' civic voice" loading="lazy"></div></div>
    <div class="col-lg-6 order-lg-1 reveal-left">
      <span class="eyebrow">Voice &amp; Commitment</span>
      <h2 id="voice-t">An artist who also pays attention to the world.</h2>
      <div class="gold-rule left"><i class="bi bi-chat-heart"></i></div>
      <p class="lead-lux">Alongside the music, Hervé is a democratic socialist voice who comments on political developments in France, with thought, humanity and respect.</p>
      <p>It is a quieter side of the artist, shaped by solidarity, shared public life and the belief that culture belongs to everyone. The music always comes first.</p>
      <a class="btn btn-ghost" href="voice.html">Read Voice &amp; Commitment</a>
    </div>
  </div></div>
</section>

<section class="section surface-velvet" aria-labelledby="glimpse-t">
  <div class="container">
    ''' + head_sec("Gallery", "Glimpses of the artist").replace('<h2>', '<h2 id="glimpse-t">') + '''
    <div class="row g-3 g-strip">
      <div class="col-6 col-lg-3 reveal"><a class="g-item" href="gallery.html"><img src="assets/images/9.jpg" alt="Concert hall atmosphere" loading="lazy"></a></div>
      <div class="col-6 col-lg-3 reveal" data-delay="100"><a class="g-item" href="gallery.html"><img src="assets/images/10.jpg" alt="Grand piano in low light" loading="lazy"></a></div>
      <div class="col-6 col-lg-3 reveal" data-delay="200"><a class="g-item" href="gallery.html"><img src="assets/images/11.jpg" alt="Hervé Gilles in a thoughtful moment" loading="lazy"></a></div>
      <div class="col-6 col-lg-3 reveal" data-delay="300"><a class="g-item" href="gallery.html"><img src="assets/images/12.jpg" alt="Sheet music and candlelight" loading="lazy"></a></div>
    </div>
    <div class="text-center mt-5 reveal"><a class="link-gold" href="gallery.html">Open the full gallery</a></div>
  </div>
</section>

<section class="section surface-midnight" aria-labelledby="social-t">
  <div class="container text-center">
    ''' + head_sec("Follow Along", "Find Hervé everywhere").replace('<h2>', '<h2 id="social-t">') + '''
    <div class="reveal" data-social data-labels="true" style="justify-content:center"></div>
  </div>
</section>

<section class="photo-band img-16" aria-labelledby="cta-t">
  <div class="container reveal">
    <span class="eyebrow both">Stay in Touch</span>
    <h2 id="cta-t" class="mb-3"><span class="text-gold">Let the music find you.</span></h2>
    <p class="lead-lux mx-auto mw-640">Subscribe on YouTube for new compositions, or get in touch about collaborations, commissions and bookings.</p>
    <div class="hero-cta justify-content-center">
      <a class="btn btn-gold" href="https://www.youtube.com/@hervich" target="_blank" rel="noopener noreferrer"><i class="bi bi-youtube"></i> Subscribe</a>
      <a class="btn btn-ghost" href="contact.html">Contact Hervé</a>
    </div>
  </div>
</section>
''' + foot(True)
pages["index.html"] = h

# =========================================================== ABOUT
h = head("about.html", "About Hervé Gilles | The Man Behind the Music",
         "The story, philosophy and creative process of Hervé Gilles, French composer and pianist with 110K+ YouTube subscribers.", "img-4")
h += page_hero("About", "The Man Behind the Music", "Hervé Gilles",
               "A composer who listens first, a pianist who answers in melody, and a creator who has built a community of more than 110,000 listeners.", 4, "Compositeur &amp; Pianiste") + '''
<section class="section surface-midnight" aria-labelledby="intro-t">
  <div class="container"><div class="row align-items-center g-5">
    <div class="col-lg-5 reveal-left"><div class="frame-gold"><img class="media ar-4x5" src="assets/images/2.jpg" alt="Portrait of Hervé Gilles, composer and pianist" loading="lazy"></div></div>
    <div class="col-lg-7 reveal-right">
      <span class="eyebrow">Introduction</span>
      <h2 id="intro-t">Music made from what he feels</h2>
      <div class="gold-rule left"><i class="bi bi-music-note-beamed"></i></div>
      <p class="lead-lux drop-cap">Hervé Gilles is a French composer, music creator and pianist. His main instrument is the piano, and his main subject is human feeling: the quiet ones, the sudden ones, and the ones that take years to name.</p>
      <p>He does not simply make songs. He captures a feeling, a moment or a story and turns it into music, blending rhythm, tempo and melody in a way that is unmistakably his. Whoever presses play is invited into that moment too.</p>
      <p>Today his work reaches an audience of more than 110,000 YouTube subscribers, and his music is spread widely across the platform.</p>
      <p>What sets him apart is not volume or speed but sincerity. A listener does not need to know music theory to feel what a Hervé Gilles piece is saying; the feeling arrives first, and the understanding follows. That honesty is the thread running through every composition he shares, and it is why people return to them again and again, often at the end of a long day.</p>
      <div class="signature">Hervé Gilles</div>
    </div>
  </div></div>
</section>

<section class="section surface-dark" aria-labelledby="phil-t">
  <div class="container"><div class="row align-items-center g-5">
    <div class="col-lg-6 reveal-left">
      <span class="eyebrow">Artistic Philosophy</span>
      <h2 id="phil-t">Capturing a moment through sound</h2>
      <div class="gold-rule left"><i class="bi bi-hourglass-split"></i></div>
      <p>A photograph freezes a second. A piece of music can do something rarer: it lets that second keep unfolding. Hervé&rsquo;s compositions begin with a moment worth holding on to, such as the stillness after rain, the weight of an old memory or the lift of an unexpected good day.</p>
      <p>From that spark he builds a piece that does not explain the feeling but lets you stand inside it. Nothing is added for show. Every note has a reason to be there, and the silences are composed as carefully as the sounds.</p>
      <blockquote class="pull-quote">Music that does not announce its emotion, but lets you find it yourself.<cite>Interpretive summary of his approach</cite></blockquote>
    </div>
    <div class="col-lg-6 reveal-right"><div class="overlap"><img class="ov-a" src="assets/images/6.jpg" alt="Piano keys in low candlelight" loading="lazy"><img class="ov-b" src="assets/images/7.jpg" alt="Composer's hands on the piano" loading="lazy"></div></div>
  </div></div>
</section>

''' + band(16, "Every piece begins as a feeling that does not yet have a name.", "The spirit of the music &middot; [ADD: replace with a verified quote]", True) + '''

<section class="section surface-velvet" aria-labelledby="how-t">
  <div class="container">
    ''' + head_sec("How He Composes", "Tempo, rhythm, harmony and emotion", "An interpretive portrait of the way Hervé shapes a piece.").replace('<h2>', '<h2 id="how-t">') + '''
    <div class="row g-4">
      ''' + icon_card("bi-speedometer2", "Tempo is breath", "A slower tempo gives emotion room to open. A moving tempo carries a story forward. Hervé treats tempo as the breathing of the piece, never as a mere speed setting.", 0) + icon_card("bi-activity", "Rhythm is the heartbeat", "Beneath the melody sits a pulse that tells you how to feel: patient, restless, hopeful. A subtle shift in rhythm can turn a memory into a promise.", 100) + icon_card("bi-layers", "Harmony is colour", "Chords paint the light in the room. Warm voicings feel like candlelight; open ones feel like morning. Harmony gives a melody its atmosphere.", 200) + icon_card("bi-heart", "Melody is the voice", "The melody is what stays with you after the last note. Hervé favours lines that feel almost sung, simple to remember and rich to return to.", 300) + icon_card("bi-soundwave", "Silence is part of the score", "The pauses between phrases are composed on purpose. They let listeners breathe, remember and feel the music land.", 400) + icon_card("bi-person-heart", "Emotion leads", "Technique serves feeling. If a passage is impressive but does not move anyone, it does not belong in the piece.", 500) + '''
    </div>
  </div>
</section>

<section class="section surface-midnight" aria-labelledby="yt-t">
  <div class="container"><div class="row align-items-center g-5">
    <div class="col-lg-6 order-lg-2 reveal-right"><div class="frame-gold"><img class="media ar-3x2" src="assets/images/3.jpg" alt="Atmospheric image representing the YouTube journey" loading="lazy"></div></div>
    <div class="col-lg-6 order-lg-1 reveal-left">
      <span class="eyebrow">The YouTube Journey</span>
      <h2 id="yt-t">110,000 listeners and counting</h2>
      <div class="gold-rule left"><i class="bi bi-youtube"></i></div>
      <p>Hervé is also a YouTuber, and his channel has grown to more than 110,000 subscribers. For an independent composer playing solo piano, that is a remarkable achievement: it means 110,000 people chose to come back for more.</p>
      <p>On YouTube his music is spread widely across the platform, finding people at all hours: someone studying late, someone missing a person, someone simply needing a few quiet minutes.</p>
      <div class="row g-3 mt-2 text-center">
        <div class="col-6"><div class="glass-card py-3"><span class="stat-num" data-count="110" data-suffix="K+">110K+</span><span class="stat-label">Subscribers</span></div></div>
        <div class="col-6"><div class="glass-card py-3"><span class="stat-num" data-count="21">21</span><span class="stat-label">Featured pieces</span></div></div>
      </div>
      <a class="btn btn-gold mt-4" href="https://www.youtube.com/@hervich" target="_blank" rel="noopener noreferrer"><i class="bi bi-youtube"></i> Visit the channel</a>
    </div>
  </div></div>
</section>

<section class="section surface-dark" aria-labelledby="fr-t">
  <div class="container"><div class="row align-items-center g-5">
    <div class="col-lg-6 reveal-left"><div class="overlap"><img class="ov-a" src="assets/images/14.jpg" alt="French-inspired elegant atmosphere" loading="lazy"><img class="ov-b" src="assets/images/15.jpg" alt="Detail of an old piano" loading="lazy"></div></div>
    <div class="col-lg-6 reveal-right">
      <span class="eyebrow">French Roots</span>
      <h2 id="fr-t">A French sensibility</h2>
      <div class="gold-rule left"><i class="bi bi-flower1"></i></div>
      <p>France has a long tradition of piano music built on colour, restraint and atmosphere, where a gesture can say more than a flourish. Hervé is French, and that heritage shapes his taste for clarity, lyricism and emotional understatement.</p>
      <p>His music speaks across borders, yet it carries a distinctly French way of feeling: elegant, reflective and unhurried.</p>
      <p>Think of the French love of the quiet salon, the late-evening conversation, the café table by a rainy window. These are settings where feeling is allowed to take its time, and his piano pieces often sound like they belong there.</p>
      <p><span class="placeholder-tag">[ADD: birthplace and region]</span> <span class="placeholder-tag">[ADD: musical influences confirmed by Hervé]</span></p>
    </div>
  </div></div>
</section>

<section class="section surface-velvet" aria-labelledby="proc-t">
  <div class="container">
    ''' + head_sec("Creative Process", "From feeling to finished piece", "A step-by-step interpretation of how a composition comes to life.").replace('<h2>', '<h2 id="proc-t">') + '''
    <div class="row g-4 steps">
      <div class="col-md-6 col-lg-3 reveal"><div class="glass-card step"><h3>Listen</h3><p>He notices a feeling, a scene or a story worth turning into sound.</p></div></div>
      <div class="col-md-6 col-lg-3 reveal" data-delay="120"><div class="glass-card step"><h3>Find the pulse</h3><p>Rhythm and tempo are chosen first, because they set how the feeling will breathe.</p></div></div>
      <div class="col-md-6 col-lg-3 reveal" data-delay="240"><div class="glass-card step"><h3>Sing the melody</h3><p>A theme is shaped until it feels natural, like something you already knew.</p></div></div>
      <div class="col-md-6 col-lg-3 reveal" data-delay="360"><div class="glass-card step"><h3>Share it</h3><p>The piece is performed and shared with his audience on YouTube.</p></div></div>
    </div>
  </div>
</section>

<section class="photo-band img-17" aria-label="Feelings">
  <div class="container"><div class="reveal">
    <span class="eyebrow both">What His Music Makes You Feel</span>
    <h2 class="mb-4"><span class="text-gold">Calm. Memory. Hope. Wonder.</span></h2>
    <p class="lead-lux mx-auto mw-760">Listeners often describe his music in the same quiet words: a space to breathe, a way of remembering, a lift at the end of a heavy day. It is music made to accompany real life, not to interrupt it.</p>
    <div class="mt-4"><span class="chip">Calm</span><span class="chip">Nostalgia</span><span class="chip">Tenderness</span><span class="chip">Focus</span><span class="chip">Hope</span><span class="chip">Wonder</span></div>
  </div></div>
</section>

<section class="section surface-midnight" aria-labelledby="civ-t">
  <div class="container"><div class="row align-items-center g-5">
    <div class="col-lg-6 reveal-left">
      <span class="eyebrow">Voice &amp; Commitment</span>
      <h2 id="civ-t">The citizen beside the composer</h2>
      <div class="gold-rule left"><i class="bi bi-chat-heart"></i></div>
      <p>Beyond music, Hervé is a democratic socialist voice who comments on and highlights political developments in France. He sees it as part of being a thoughtful member of a shared society.</p>
      <p>On this website, that side of him has its own space, kept separate from the music so the two never compete. It is civic, humane and measured.</p>
      <a class="btn btn-ghost" href="voice.html">Read Voice &amp; Commitment</a>
    </div>
    <div class="col-lg-6 reveal-right"><div class="frame-gold"><img class="media ar-3x2" src="assets/images/18.jpg" alt="Evocative image for Hervé's civic voice" loading="lazy"></div></div>
  </div></div>
</section>

<section class="section surface-dark" aria-labelledby="lis-t">
  <div class="container"><div class="row align-items-center g-5">
    <div class="col-lg-6 reveal-left"><div class="frame-gold"><img class="media ar-3x2" src="assets/images/19.jpg" alt="Quiet listening atmosphere with piano" loading="lazy"></div></div>
    <div class="col-lg-6 reveal-right">
      <span class="eyebrow">A Listening Guide</span>
      <h2 id="lis-t">How to listen to Hervé Gilles</h2>
      <div class="gold-rule left"><i class="bi bi-headphones"></i></div>
      <p>His music is made for attention, but it does not demand it. You can listen closely with headphones on, or let it sit in the background of an evening and notice that your shoulders have dropped.</p>
      <p>If you are new to the channel, start with a slow piece and let the first minute settle. Notice where the melody pauses, and how the left hand keeps a steady pulse underneath. Then try a brighter piece and hear how the same instrument can feel like a different room.</p>
      <p>Whatever you choose, give each piece the time of a short walk. Most of them are small journeys, with a beginning that invites you in and an ending that lets you go gently.</p>
      <blockquote class="pull-quote">Listen the way you would look at a view: patiently, without hurrying toward the end.<cite>A listening suggestion</cite></blockquote>
    </div>
  </div></div>
</section>

<section class="section surface-dark" aria-labelledby="tl-t">
  <div class="container">
    ''' + head_sec("Timeline", "Milestones", "Verified dates will be added together with the artist.").replace('<h2>', '<h2 id="tl-t">') + '''
    <div class="timeline">
      <div class="tl-item reveal-left"><div class="glass-card"><span class="tl-year">[ADD: year]</span><h3>First notes at the piano</h3><p>[ADD: verified milestone about how Hervé began playing]</p></div></div>
      <div class="tl-item reveal-right"><div class="glass-card"><span class="tl-year">[ADD: year]</span><h3>Composing begins</h3><p>[ADD: verified milestone about his first compositions]</p></div></div>
      <div class="tl-item reveal-left"><div class="glass-card"><span class="tl-year">[ADD: year]</span><h3>The YouTube channel opens</h3><p>[ADD: verified date the channel was created]</p></div></div>
      <div class="tl-item reveal-right"><div class="glass-card"><span class="tl-year">Milestone</span><h3>110,000 subscribers</h3><p>A community of more than 110,000 listeners gathers around his music.</p></div></div>
    </div>
  </div>
</section>

<section class="section surface-velvet" aria-labelledby="val-t">
  <div class="container">
    ''' + head_sec("Values", "What guides the work").replace('<h2>', '<h2 id="val-t">') + '''
    <div class="row g-4">
      ''' + icon_card("bi-emoji-smile", "Authenticity", "Music that is true to a real feeling, never decoration for its own sake.", 0) + icon_card("bi-people", "Connection", "A bond with listeners who have become a genuine community.", 120) + icon_card("bi-brightness-high", "Beauty in simplicity", "A well-placed note is worth a hundred busy ones.", 240) + icon_card("bi-globe-europe-africa", "Culture for all", "Art should be shared widely, not kept behind closed doors.", 360) + icon_card("bi-hand-thumbs-up", "Respect", "For listeners, for fellow citizens and for different points of view.", 480) + icon_card("bi-infinity", "Curiosity", "A lifelong willingness to keep listening, learning and creating.", 600) + '''
    </div>
  </div>
</section>

''' + band(18, "I do not write songs. I keep moments from slipping away.", "In the spirit of Hervé Gilles &middot; [ADD: replace with a verified quote]") + '''
<section class="section surface-midnight text-center">
  <div class="container reveal"><span class="eyebrow both">Continue</span><h2 class="mb-4">Hear it for yourself</h2>
    <div class="hero-cta justify-content-center"><a class="btn btn-gold" href="music.html">Listen to the music</a><a class="btn btn-ghost" href="journey.html">See the journey</a></div></div>
</section>
''' + foot()
pages["about.html"] = h

# =========================================================== MUSIC
h = head("music.html", "Music | Hervé Gilles, 21 Featured Piano Pieces",
         "Explore 21 featured piano compositions by Hervé Gilles, from lyrical to cinematic, nocturnal to luminous.", "img-5")
h += page_hero("Music", "The Collection", "The Sound of Hervé Gilles",
               "Twenty-one featured pieces for solo piano, each one a feeling given shape.", 6) + '''
<section class="section surface-midnight" aria-labelledby="sound-t">
  <div class="container"><div class="row align-items-center g-5">
    <div class="col-lg-6 reveal-left">
      <span class="eyebrow">Philosophy of His Sound</span>
      <h2 id="sound-t">Warm, unhurried, deeply human</h2>
      <div class="gold-rule left"><i class="bi bi-soundwave"></i></div>
      <p class="lead-lux">His piano sound is intimate rather than showy. Melodies are carried by patient rhythm and harmony that glows rather than glitters.</p>
      <p>Each piece starts from a feeling, a moment or a story. You will hear gentle tempos that leave space, rhythmic patterns that move a story along, and themes you may find yourself humming later.</p>
    </div>
    <div class="col-lg-6 reveal-right"><div class="row g-3">
      <div class="col-6"><div class="glass-card text-center"><i class="bi bi-moon-stars fs-2 text-gold"></i><h3 class="mt-2">Nocturnal</h3><p class="small">Hushed, candlelit, late-hour pieces.</p></div></div>
      <div class="col-6"><div class="glass-card text-center"><i class="bi bi-brightness-high fs-2 text-gold"></i><h3 class="mt-2">Luminous</h3><p class="small">Open, bright and quietly joyful.</p></div></div>
      <div class="col-6"><div class="glass-card text-center"><i class="bi bi-film fs-2 text-gold"></i><h3 class="mt-2">Cinematic</h3><p class="small">Widescreen drama for solo piano.</p></div></div>
      <div class="col-6"><div class="glass-card text-center"><i class="bi bi-heart fs-2 text-gold"></i><h3 class="mt-2">Lyrical</h3><p class="small">Song-like themes that linger.</p></div></div>
    </div></div>
  </div></div>
</section>

<section class="section surface-velvet" id="pieces" aria-labelledby="pieces-t">
  <div class="container">
    ''' + head_sec("21 Featured Pieces", "Choose a mood", "Filter by atmosphere. Descriptions are interpretive, and real titles will be added with the client.").replace('<h2>', '<h2 id="pieces-t">') + '''
    <div class="filter-bar reveal" data-filter-bar data-target="#piece-grid" role="group" aria-label="Filter pieces by mood">
      <button class="filter-btn active" type="button" data-filter="all" aria-pressed="true">All</button>
      <button class="filter-btn" type="button" data-filter="lyrical" aria-pressed="false">Lyrical</button>
      <button class="filter-btn" type="button" data-filter="nocturnal" aria-pressed="false">Nocturnal</button>
      <button class="filter-btn" type="button" data-filter="cinematic" aria-pressed="false">Cinematic</button>
      <button class="filter-btn" type="button" data-filter="luminous" aria-pressed="false">Luminous</button>
    </div>
    <div class="row g-4" id="piece-grid" data-piece-grid></div>
  </div>
</section>

''' + band(19, "A melody is a conversation between the pianist and the silence.", "The spirit of the music &middot; [ADD: replace with a verified quote]", True) + '''

<section class="section surface-dark" aria-labelledby="mf-t">
  <div class="container">
    ''' + head_sec("Featured Performances", "Watch and listen", "Press play on any card. Nothing loads until you ask it to.").replace('<h2>', '<h2 id="mf-t">') + '''
    <div class="row g-4" data-video-grid data-ids="1,7,13,18" data-cols="col-12 col-lg-6"></div>
  </div>
</section>

<section class="photo-band img-20" aria-label="Listen on YouTube">
  <div class="container reveal"><span class="eyebrow both">Listen on YouTube</span>
    <h2 class="mb-3"><span class="text-gold">The full catalogue lives on the channel</span></h2>
    <p class="lead-lux mx-auto mw-640">More music is spread widely across YouTube. Subscribe so you never miss a new piece.</p>
    <div class="hero-cta justify-content-center"><a class="btn btn-gold" href="https://www.youtube.com/@hervich" target="_blank" rel="noopener noreferrer"><i class="bi bi-youtube"></i> Listen on YouTube</a><a class="btn btn-ghost" href="videos.html">Open the video gallery</a></div></div>
</section>
''' + foot(True)
pages["music.html"] = h

# =========================================================== VIDEOS
h = head("videos.html", "Videos | Hervé Gilles, Cinematic Piano Gallery",
         "Watch all 21 featured piano performances by Hervé Gilles in a cinematic video gallery.", "img-6")
h += page_hero("Videos", "Video Gallery", "Watch the Music",
               "All twenty-one featured performances, presented in the dark, as they deserve.", 3) + '''
<section class="section surface-dark" aria-labelledby="vg-t">
  <div class="container">
    ''' + head_sec("21 Performances", "The complete gallery", "Videos load when you press play, which keeps the page quick.").replace('<h2>', '<h2 id="vg-t">') + '''
    <div class="filter-bar reveal" data-filter-bar data-target="#video-grid" role="group" aria-label="Filter videos by mood">
      <button class="filter-btn active" type="button" data-filter="all" aria-pressed="true">All 21</button>
      <button class="filter-btn" type="button" data-filter="lyrical" aria-pressed="false">Lyrical</button>
      <button class="filter-btn" type="button" data-filter="nocturnal" aria-pressed="false">Nocturnal</button>
      <button class="filter-btn" type="button" data-filter="cinematic" aria-pressed="false">Cinematic</button>
      <button class="filter-btn" type="button" data-filter="luminous" aria-pressed="false">Luminous</button>
    </div>
    <div class="row g-4" id="video-grid" data-video-grid></div>
  </div>
</section>

''' + band(9, "Turn the lights down. Let the piano do the rest.", "An invitation", True) + '''
<section class="section surface-midnight text-center">
  <div class="container reveal"><span class="eyebrow both">There Is More</span><h2 class="mb-3">The channel is always growing</h2>
    <p class="lead-lux mx-auto mw-640">Over 110,000 people already follow along. Join them for new music as it is released.</p>
    <a class="btn btn-gold" href="https://www.youtube.com/@hervich" target="_blank" rel="noopener noreferrer"><i class="bi bi-youtube"></i> Subscribe on YouTube</a></div>
</section>
''' + foot(True)
pages["videos.html"] = h

# =========================================================== JOURNEY
h = head("journey.html", "Journey | A Life in Music and Conviction, Hervé Gilles",
         "The story of Hervé Gilles: a life in music and conviction, from first notes to 110K+ YouTube subscribers.", "img-7")
h += page_hero("Journey", "Story", "A Life in Music and Conviction",
               "More than fifty years of living, listening and creating, told as a path rather than a résumé.", 8) + '''
<section class="section surface-midnight" aria-labelledby="jn-t">
  <div class="container"><div class="row align-items-center g-5">
    <div class="col-lg-6 reveal-left"><div class="frame-gold"><img class="media ar-3x2" src="assets/images/7.jpg" alt="Pianist at work in a softly lit room" loading="lazy"></div></div>
    <div class="col-lg-6 reveal-right"><span class="eyebrow">The Path</span><h2 id="jn-t">Not a career. A way of living.</h2><div class="gold-rule left"><i class="bi bi-signpost-split"></i></div>
      <p class="lead-lux">Hervé&rsquo;s story is the story of someone who kept listening. Over five decades he gathered experiences, and he now turns them into music.</p>
      <p>Below is the path as it can be told today, with spaces left for the verified milestones that only he can confirm.</p></div>
  </div></div>
</section>

<section class="section surface-dark" aria-labelledby="tl2-t">
  <div class="container">
    ''' + head_sec("Timeline", "Milestones along the way").replace('<h2>', '<h2 id="tl2-t">') + '''
    <div class="timeline">
      <div class="tl-item reveal-left"><div class="glass-card"><span class="tl-year">[ADD: year]</span><h3>Early years</h3><p>[ADD: childhood, family and first contact with music]</p></div></div>
      <div class="tl-item reveal-right"><div class="glass-card"><span class="tl-year">[ADD: year]</span><h3>The piano becomes home</h3><p>[ADD: training, teachers or self-learning]</p></div></div>
      <div class="tl-item reveal-left"><div class="glass-card"><span class="tl-year">[ADD: year]</span><h3>First original compositions</h3><p>[ADD: first pieces written]</p></div></div>
      <div class="tl-item reveal-right"><div class="glass-card"><span class="tl-year">[ADD: year]</span><h3>Going online</h3><p>[ADD: start of the YouTube channel]</p></div></div>
      <div class="tl-item reveal-left"><div class="glass-card"><span class="tl-year">Milestone</span><h3>110,000 subscribers</h3><p>The audience passes 110,000, a landmark for an independent solo-piano creator.</p></div></div>
      <div class="tl-item reveal-right"><div class="glass-card"><span class="tl-year">Today</span><h3>Music and conviction</h3><p>Hervé continues to compose, to share his music and to speak thoughtfully as a citizen.</p></div></div>
    </div>
  </div>
</section>

''' + band(10, "Fifty years of living is a lot of music waiting to be played.", "Spirit of the story &middot; [ADD: replace with a verified quote]") + '''

<section class="section surface-velvet" aria-labelledby="num-t">
  <div class="container">
    ''' + head_sec("The Artist in Numbers", "A few figures that matter").replace('<h2>', '<h2 id="num-t">') + '''
    <div class="row g-4 text-center">
      <div class="col-6 col-lg-3 reveal"><div class="glass-card"><span class="stat-num" data-count="110" data-suffix="K+">110K+</span><span class="stat-label">Subscribers</span></div></div>
      <div class="col-6 col-lg-3 reveal" data-delay="100"><div class="glass-card"><span class="stat-num" data-count="21">21</span><span class="stat-label">Featured pieces</span></div></div>
      <div class="col-6 col-lg-3 reveal" data-delay="200"><div class="glass-card"><span class="stat-num" data-count="50" data-suffix="+">50+</span><span class="stat-label">Years of life experience</span></div></div>
      <div class="col-6 col-lg-3 reveal" data-delay="300"><div class="glass-card"><span class="stat-num" data-count="5">5</span><span class="stat-label">Platforms to follow</span></div></div>
    </div>
    <p class="text-center text-muted small mt-4">[ADD: more verified numbers, such as total views or years composing]</p>
  </div>
</section>

<section class="section surface-midnight text-center">
  <div class="container reveal"><span class="eyebrow both">Next Chapter</span><h2 class="mb-3">The story is still being written</h2>
    <div class="hero-cta justify-content-center"><a class="btn btn-gold" href="music.html">Hear the music</a><a class="btn btn-ghost" href="voice.html">Voice &amp; Commitment</a></div></div>
</section>
''' + foot()
pages["journey.html"] = h

# =========================================================== VOICE
h = head("voice.html", "Voice & Commitment | Hervé Gilles",
         "The civic side of Hervé Gilles: a democratic socialist voice commenting thoughtfully on political developments in France.", "img-8")
h += page_hero("Voice &amp; Commitment", "Voice &amp; Commitment", "A Citizen&rsquo;s Voice",
               "Music is the heart of Hervé&rsquo;s work. Alongside it, he speaks thoughtfully about the France he lives in.", 10) + '''
<section class="section surface-midnight" aria-labelledby="vi-t">
  <div class="container"><div class="row align-items-center g-5">
    <div class="col-lg-6 reveal-left"><span class="eyebrow">Perspective</span><h2 id="vi-t">Why an artist speaks</h2><div class="gold-rule left"><i class="bi bi-chat-heart"></i></div>
      <p class="lead-lux">Hervé is a democratic socialist voice who comments on and highlights political developments in France.</p>
      <p>He believes artists live in the same world as everyone else, so paying attention to public life is part of being a citizen. This page presents that side of him with dignity and balance. It is a reflection of values, not a campaign.</p>
      <p class="text-muted small">Music remains the heart of this website. Hervé&rsquo;s own words and positions will be added only where he confirms them.</p></div>
    <div class="col-lg-6 reveal-right"><div class="frame-gold"><img class="media ar-4x5" src="assets/images/10.jpg" alt="Quiet, contemplative atmosphere" loading="lazy"></div></div>
  </div></div>
</section>

<section class="section surface-dark" aria-labelledby="th-t">
  <div class="container">
    ''' + head_sec("Themes", "What matters to a democratic socialist", "Broad themes of the tradition he speaks from. Specific positions are for him to state.").replace('<h2>', '<h2 id="th-t">') + '''
    <div class="row g-4">
      ''' + icon_card("bi-balance-scale" if False else "bi-people", "Social justice", "The idea that a fair society gives every person a real chance to live with dignity.", 0) + icon_card("bi-hospital", "Public services", "Health, education and transport understood as shared foundations of a common life.", 120) + icon_card("bi-palette", "Culture as a public good", "Music, books and art belong to everyone, not only to those who can afford them.", 240) + icon_card("bi-hand-index-thumb", "Solidarity", "Looking after one another, especially in difficult times, is a strength of a community.", 360) + icon_card("bi-bank", "Democracy", "Open debate, informed citizens and respect for institutions and for people who disagree.", 480) + icon_card("bi-chat-square-text", "Respectful dialogue", "Speaking with conviction while keeping the conversation civil and human.", 600) + '''
    </div>
  </div>
</section>

''' + band(11, "Culture is not a luxury. It is part of what makes a society humane.", "Theme of the page &middot; [ADD: replace with a verified quote from Hervé]", True) + '''

<section class="section surface-midnight" aria-labelledby="ap-t">
  <div class="container"><div class="row g-5">
    <div class="col-lg-6 reveal-left"><span class="eyebrow">Our Approach</span><h2 id="ap-t">How this voice is shared</h2><div class="gold-rule left"><i class="bi bi-shield-check"></i></div>
      <ul class="check-list">
        <li>Grounded in values and public issues, never in personal attacks.</li>
        <li>Focused on ideas, policies and developments rather than on individuals.</li>
        <li>Open to other viewpoints and to honest debate.</li>
        <li>Clearly separate from the music, which stays the hero.</li>
      </ul></div>
    <div class="col-lg-6 reveal-right"><div class="glass-card"><h3>Add Hervé&rsquo;s own words</h3><p>This space is reserved for statements that Hervé has written or approved himself.</p><p><span class="placeholder-tag">[ADD: a short statement from Hervé about his commitment]</span></p><p><span class="placeholder-tag">[ADD: a verified topic he often comments on]</span></p></div></div>
  </div></div>
</section>

<section class="section surface-velvet" aria-labelledby="fw-t">
  <div class="container text-center">
    ''' + head_sec("Follow the Conversation", "Where Hervé shares his thoughts", "Follow his commentary on social media.").replace('<h2>', '<h2 id="fw-t">') + '''
    <div class="row g-3 justify-content-center reveal">
      <div class="col-auto"><a class="btn btn-ghost" href="https://x.com/herve_gill60519" target="_blank" rel="noopener noreferrer"><i class="bi bi-twitter-x"></i> X (Twitter)</a></div>
      <div class="col-auto"><a class="btn btn-ghost" href="https://www.threads.com/@compositeur_hervegilles" target="_blank" rel="noopener noreferrer"><i class="bi bi-threads"></i> Threads</a></div>
      <div class="col-auto"><a class="btn btn-ghost" href="https://www.facebook.com/herve.gilles.3532" target="_blank" rel="noopener noreferrer"><i class="bi bi-facebook"></i> Facebook</a></div>
    </div>
    <p class="text-muted small mt-4">Opinions on those platforms are Hervé&rsquo;s personal views.</p>
  </div>
</section>
''' + foot()
pages["voice.html"] = h

# =========================================================== GALLERY
alts = ["Hervé Gilles at the grand piano", "Portrait of the composer", "Candlelit piano keys", "Concert hall at night", "Hands on the keyboard",
        "Sheet music in warm light", "Composer in a quiet moment", "Black grand piano, gold reflections", "Studio atmosphere", "Thoughtful portrait",
        "Piano detail", "Evening performance mood", "Elegant concert interior", "Pianist in profile", "Old piano, new music",
        "Warm light across the keys", "Composer at work", "Quiet room, open piano", "Stage lights and silence", "Gold-toned piano atmosphere"]
g = ''.join(f'<button class="g-item reveal" type="button" data-lightbox data-src="assets/images/{i}.jpg" aria-label="Open image {i}"><img src="assets/images/{i}.jpg" alt="{alts[i-1]}" loading="lazy"></button>' for i in range(1, 21))
h = head("gallery.html", "Gallery | Hervé Gilles", "A photo gallery of Hervé Gilles, composer and pianist: portraits, piano details and concert atmosphere.", "img-9")
h += page_hero("Gallery", "Photographs", "Moments in Light and Shadow",
               "A visual companion to the music: portraits, keys, candlelight and stage.", 12) + f'''
<section class="section surface-dark" aria-labelledby="gl-t">
  <div class="container">
    {head_sec("Gallery", "Twenty frames").replace('<h2>', '<h2 id="gl-t">')}
    <div class="masonry">{g}</div>
    <p class="text-center text-muted small mt-4">Click any photo to enlarge. Use the arrow keys to browse and Esc to close.</p>
  </div>
</section>
''' + band(14, "Between the notes, there is a picture waiting to be seen.", "A gallery thought", True) + foot()
pages["gallery.html"] = h

# =========================================================== PRESS
h = head("press.html", "Press & Recognition | Hervé Gilles",
         "Achievements, audience praise and media kit for Hervé Gilles: 110K+ YouTube subscribers, bios and photo pack.", "img-10")
h += page_hero("Press", "Achievements &amp; Recognition", "110K+ Subscribers",
               "A community of more than 110,000 people who chose to follow a pianist&rsquo;s music.", 13) + '''
<section class="section surface-midnight" aria-labelledby="ms-t">
  <div class="container text-center">
    <div class="reveal-zoom"><span class="eyebrow both">The Headline</span><div class="stat-num" style="font-size:clamp(5rem,16vw,11rem)" data-count="110" data-suffix="K+">110K+</div>
      <h2 id="ms-t" class="mt-3">YouTube subscribers</h2>
      <p class="lead-lux mx-auto mw-760 mt-3">A major achievement for an independent composer: an audience built one piece at a time, through the quality of the music and the loyalty of the people who listen.</p></div>
    <p class="text-muted small mt-4">[ADD: verified press mentions, awards or features, if any]</p>
  </div>
</section>

<section class="section surface-dark" aria-labelledby="wl-t">
  <div class="container">
    ''' + head_sec("Why Audiences Love His Music", "Six reasons people keep listening").replace('<h2>', '<h2 id="wl-t">') + '''
    <div class="row g-4">
      ''' + icon_card("bi-heart", "Genuine emotion", "Every piece comes from a real feeling, which listeners can sense.", 0) + icon_card("bi-cloud-moon", "A place to rest", "Perfect for study, work, evenings or quiet reflection.", 100) + icon_card("bi-music-note-beamed", "Memorable melodies", "Themes that stay with you after the video ends.", 200) + icon_card("bi-stars", "Elegant simplicity", "No clutter, only music that is shaped with care.", 300) + icon_card("bi-person-hearts", "A personal connection", "A creator who is part of his audience's daily life.", 400) + icon_card("bi-collection-play", "Plenty to explore", "Music spread widely across YouTube, ready to discover.", 500) + '''
    </div>
  </div>
</section>

<section class="section surface-velvet" aria-labelledby="ts-t">
  <div class="container">
    ''' + head_sec("Testimonials", "In listeners&rsquo; words", "Replace these placeholders with real, permitted comments or reviews.").replace('<h2>', '<h2 id="ts-t">') + '''
    <div class="row g-4">
      <div class="col-lg-4 reveal"><div class="glass-card"><div class="testimonial-mark">&ldquo;</div><p class="testimonial"><span class="placeholder-tag">[ADD: real testimonial]</span></p><small class="text-muted">[ADD: name or channel]</small></div></div>
      <div class="col-lg-4 reveal" data-delay="120"><div class="glass-card"><div class="testimonial-mark">&ldquo;</div><p class="testimonial"><span class="placeholder-tag">[ADD: real testimonial]</span></p><small class="text-muted">[ADD: name or channel]</small></div></div>
      <div class="col-lg-4 reveal" data-delay="240"><div class="glass-card"><div class="testimonial-mark">&ldquo;</div><p class="testimonial"><span class="placeholder-tag">[ADD: real testimonial]</span></p><small class="text-muted">[ADD: name or channel]</small></div></div>
    </div>
  </div>
</section>

<section class="section surface-midnight" aria-labelledby="mk-t">
  <div class="container">
    ''' + head_sec("Media Kit", "For journalists and organisers").replace('<h2>', '<h2 id="mk-t">') + '''
    <div class="row g-4">
      <div class="col-lg-6 reveal-left"><div class="glass-card"><h3>Short bio</h3>
        <p>Hervé Gilles is a French composer, music creator and pianist. He turns feelings, moments and stories into piano music and shares it with an audience of more than 110,000 subscribers on YouTube.</p>
        <button class="btn btn-ghost btn-sm" type="button" onclick="navigator.clipboard&&navigator.clipboard.writeText(this.previousElementSibling.textContent.trim());this.textContent='Copied'">Copy short bio</button></div></div>
      <div class="col-lg-6 reveal-right"><div class="glass-card"><h3>Long bio</h3>
        <p>Hervé Gilles is a French composer, music creator and pianist whose work centres on one idea: capturing a feeling, a moment or a story and turning it into music. Through rhythm, tempo and melody, he shapes piano pieces that feel personal to each listener. His YouTube channel has passed 110,000 subscribers, and his music is spread widely across the platform. Alongside music, he is a democratic socialist voice who comments thoughtfully on French political developments.</p>
        <p><span class="placeholder-tag">[ADD: verified biographical details, education, awards]</span></p></div></div>
      <div class="col-12 reveal"><div class="glass-card text-center"><h3>Photo pack</h3><p>High-resolution press photos for media use.</p><span class="placeholder-tag">[ADD: photo pack download link]</span></div></div>
    </div>
  </div>
</section>

''' + band(14, "A quiet audience, 110,000 strong.", "The community behind the music") + foot()
pages["press.html"] = h

# =========================================================== CONTACT
faq = [("Can I commission an original piece?", "Commissions are considered case by case. Send a message describing the occasion, mood and timeline. [ADD: commission details confirmed by Hervé]"),
       ("Is Hervé available for bookings or events?", "Please use the form with the date, place and type of event. [ADD: booking policy and availability]"),
       ("Can I use his music in my project?", "Please get in touch before using any piece, so that rights and credit can be agreed. [ADD: licensing policy]"),
       ("Where can I hear the music?", "All the featured pieces are on the YouTube channel and on the Videos page of this website."),
       ("How can I follow his news?", "Subscribe on YouTube and follow on Instagram, Facebook, X and Threads. All links are in the footer.")]
acc = ''.join(f'<div class="accordion-item"><h3 class="accordion-header"><button class="accordion-button{"" if i == 0 else " collapsed"}" type="button" data-bs-toggle="collapse" data-bs-target="#f{i}" aria-expanded="{"true" if i == 0 else "false"}" aria-controls="f{i}">{q}</button></h3><div id="f{i}" class="accordion-collapse collapse{" show" if i == 0 else ""}" data-bs-parent="#faq"><div class="accordion-body">{a}</div></div></div>' for i, (q, a) in enumerate(faq))
h = head("contact.html", "Contact | Hervé Gilles", "Contact Hervé Gilles for collaborations, bookings and commissions, or follow him on social media.", "img-11")
h += page_hero("Contact", "Get in Touch", "Let&rsquo;s Talk Music",
               "Collaborations, commissions, bookings or simply a kind word, Hervé would be glad to hear from you.", 15) + f'''
<section class="section surface-midnight" aria-labelledby="ct-t">
  <div class="container"><div class="row g-5">
    <div class="col-lg-7 reveal-left"><span class="eyebrow">Write to Hervé</span><h2 id="ct-t" class="mb-4">Send a message</h2>
      <form data-form data-endpoint="[ADD: form endpoint]" data-email="[ADD: email address]" novalidate>
        <div class="row g-3">
          <div class="col-md-6"><label class="form-label" for="name">Name</label><input class="form-control" id="name" name="name" required autocomplete="name" placeholder="Your name"></div>
          <div class="col-md-6"><label class="form-label" for="email">Email</label><input class="form-control" id="email" name="email" type="email" required autocomplete="email" placeholder="you@example.com"></div>
          <div class="col-12"><label class="form-label" for="subject">Subject</label><select class="form-select" id="subject" name="subject"><option>Collaboration</option><option>Booking</option><option>Commission</option><option>Press</option><option>Other</option></select></div>
          <div class="col-12"><label class="form-label" for="message">Message</label><textarea class="form-control" id="message" name="message" rows="6" required placeholder="Tell Hervé about your idea"></textarea></div>
          <input class="hp-field" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
          <div class="col-12"><button class="btn btn-gold" type="submit"><i class="bi bi-send"></i> Send message</button><div class="form-status" role="status" aria-live="polite"></div></div>
        </div>
      </form></div>
    <div class="col-lg-5 reveal-right"><div class="glass-card"><h3>Collaboration &amp; booking</h3>
      <ul class="check-list mb-4"><li>Collaborations with artists and creators</li><li>Commissions for original piano music</li><li>Live events and bookings</li><li>Press and media requests</li></ul>
      <h3>Follow</h3><div data-social></div>
      <p class="small text-muted mt-4 mb-0">Email: <span class="placeholder-tag">[ADD: email address]</span></p></div></div>
  </div></div>
</section>

<section class="section surface-velvet" aria-labelledby="fq-t">
  <div class="container"><div class="mw-900 mx-auto">
    {head_sec("FAQ", "Questions, answered").replace('<h2>', '<h2 id="fq-t">')}
    <div class="accordion reveal" id="faq">{acc}</div>
  </div></div>
</section>
''' + band(16, "Every message begins a new conversation, and sometimes a new melody.", "An invitation") + foot()
pages["contact.html"] = h

# =========================================================== 404
h = head("404.html", "Page not found | Hervé Gilles", "This page could not be found. Return to Hervé Gilles' website.", "img-12")
h += '''<section class="page-hero img-12" style="min-height:100vh" aria-labelledby="page-title">
  <div class="orb gold" style="width:420px;height:420px;top:10%;left:5%"></div><div class="orb rose" style="width:420px;height:420px;bottom:0;right:5%"></div>
  <div class="container position-relative">
    <span class="eyebrow both">Silence</span>
    <div class="err-code text-gold" aria-hidden="true">404</div>
    <h1 id="page-title" style="font-size:clamp(2rem,5vw,3.4rem)">This page has fallen silent</h1>
    <p class="lead-lux">The note you were looking for is not here. Let us take you back to the music.</p>
    <div class="hero-cta justify-content-center"><a class="btn btn-gold" href="index.html">Back to Home</a><a class="btn btn-ghost" href="music.html">Listen to the music</a></div>
  </div>
</section>
''' + foot()
pages["404.html"] = h

for name, html in pages.items():
    with open(name, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", name, len(html.split()), "words (incl. markup)")
