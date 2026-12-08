import json,re
d=json.load(open('content.json',encoding='utf8'))
P=lambda p:'{{%s}}'%p
out=[];A=out.append
A('''<a class="skip" href="#main">Skip to content</a>

<header class="site-head" id="top">
  <div class="wrap head-inner">
    <a class="brand" href="#top"><span class="brand-mark" aria-hidden="true">AD</span><span class="brand-text">'''+P('meta.name')+'''</span></a>
    <nav class="nav" id="nav" aria-label="Sections">
      <a href="#about">About</a><a href="#services">Services</a><a href="#work">Work</a><a href="#experience">Experience</a><a href="#certificates">Certificates</a><a href="#contact" class="nav-cta">Contact</a>
    </nav>
  </div>
</header>

<main id="main">

  <section class="hero">
    <div class="wrap hero-inner">
      <p class="kicker">'''+P('hero.kicker')+'''</p>
      <div class="hero-avatar"><img src="{{img:assets/profile.jpg}}" alt="Portrait of '''+P('meta.name')+'''" width="168" height="168"></div>
      <h1>'''+P('hero.title')+'''</h1>
      <p class="role">'''+P('hero.role')+'''</p>
      <p class="lede">'''+P('hero.lede')+'''</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="'''+P('meta.whatsapp')+'''" target="_blank" rel="noopener noreferrer">WhatsApp me</a>
        <a class="btn" href="mailto:'''+P('meta.email')+'''">Email</a>
        <a class="btn" href="'''+P('meta.linkedin')+'''" target="_blank" rel="noopener noreferrer">LinkedIn</a>
      </div>
      <p class="hero-note">'''+P('hero.note')+'''</p>
    </div>
  </section>

  <section class="stats" aria-label="Numbers">
    <div class="wrap stats-grid">
''')
for i in range(len(d['stats'])):
    A('      <div class="stat"><span class="stat-num">'+P('stats[%d].value'%i)+'</span><span class="stat-label">'+P('stats[%d].label'%i)+'</span></div>\n')
A('''    </div>
  </section>

  <section id="about" class="section">
    <div class="wrap about-grid">
      <div>
        <p class="label">About</p>
        <h2>'''+P('about.heading')+'''</h2>
        <p>'''+P('about.intro')+'''</p>
''')
for i in range(len(d['about']['blocks'])):
    A('        <details class="cardx"><summary><span class="t">'+P('about.blocks[%d].label'%i)+'</span><span class="s">Tap to read</span></summary><div class="cardx-body"><p>'+P('about.blocks[%d].text'%i)+'</p></div></details>\n')
A('        <p>'+P('about.closing')+'</p>\n      </div>\n      <aside class="fact-card">\n        <p class="label">At a glance</p>\n        <dl>\n')
for i in range(len(d['about']['facts'])):
    A('          <div><dt>'+P('about.facts[%d].term'%i)+'</dt><dd>'+P('about.facts[%d].value'%i)+'</dd></div>\n')
A('        </dl>\n      </aside>\n    </div>\n  </section>\n\n')

A('  <section id="services" class="section section-alt">\n    <div class="wrap">\n      <p class="label">Services</p>\n      <h2>'+P('services.heading')+'</h2>\n      <p class="section-intro">'+P('services.intro')+'</p>\n      <div class="tabwrap">\n')
for i in range(len(d['services']['items'])):
    A('        <input class="tab-in" type="radio" name="svc" id="svc-%d"%s>\n'%(i+1,' checked' if i==0 else ''))
A('        <div class="tabs">\n')
for i in range(len(d['services']['items'])):
    A('          <label for="svc-%d">%s</label>\n'%(i+1,P('services.items[%d].title'%i)))
A('        </div>\n        <div class="panels">\n')
for i,it in enumerate(d['services']['items']):
    A('          <div class="panel" id="p-%d"><h3>%s</h3><p>%s</p><ul>'%(i+1,P('services.items[%d].title'%i),P('services.items[%d].blurb'%i)))
    for j in range(len(it['points'])):
        A('<li>'+P('services.items[%d].points[%d]'%(i,j))+'</li>')
    A('</ul></div>\n')
A('        </div>\n      </div>\n      <p class="services-note">Not sure which one? <a href="'+P('meta.whatsapp')+'" target="_blank" rel="noopener noreferrer">Message me on WhatsApp</a> and I will tell you honestly.</p>\n    </div>\n  </section>\n\n')

A('  <section id="work" class="section">\n    <div class="wrap">\n      <p class="label">Selected work</p>\n      <h2>'+P('work.heading')+'</h2>\n')
for i in range(len(d['work']['items'])):
    A('      <details class="cardx"%s><summary><span class="t">%s</span><span class="s">%s</span><span class="m">%s</span></summary><div class="cardx-body"><p>%s</p></div></details>\n'%(' open' if i==0 else '',P('work.items[%d].title'%i),P('work.items[%d].tag'%i),P('work.items[%d].metric'%i),P('work.items[%d].text'%i)))
A('    </div>\n  </section>\n\n')

A('  <section id="experience" class="section section-alt">\n    <div class="wrap">\n      <p class="label">Experience</p>\n      <h2>'+P('experience.heading')+'</h2>\n')
for i in range(len(d['experience']['items'])):
    A('      <details class="cardx"><summary><span class="t">%s</span><span class="s">%s</span></summary><div class="cardx-body"><p>%s</p></div></details>\n'%(P('experience.items[%d].role'%i),P('experience.items[%d].when'%i)+' · '+P('experience.items[%d].org'%i),P('experience.items[%d].text'%i)))
A('    </div>\n  </section>\n\n')

A('  <section id="certificates" class="section">\n    <div class="wrap">\n      <p class="label">Certificates</p>\n      <h2>'+P('certificates.heading')+'</h2>\n      <p class="section-intro">'+P('certificates.intro')+'</p>\n      <div class="cert-grid">\n')
for i,it in enumerate(d['certificates']['items']):
    slug=it['img'].split('/')[-1].replace('.jpg','')
    A('        <a href="#lb-%s" class="cert lb-open"><img src="assets/thumbs/%s.jpg" alt="%s certificate" loading="lazy" decoding="async"><span class="cert-body"><strong>%s</strong><span>%s</span></span></a>\n'%(slug,slug,P('certificates.items[%d].title'%i),P('certificates.items[%d].title'%i),P('certificates.items[%d].detail'%i)))
A('      </div>\n      <p class="cert-also">'+P('certificates.also')+'</p>\n    </div>\n  </section>\n\n')

A('  <section id="awards" class="section section-alt">\n    <div class="wrap">\n      <p class="label">Awards</p>\n      <h2>'+P('awards.heading')+'</h2>\n      <ul class="awards">\n')
for i in range(len(d['awards']['items'])):
    A('        <li><span class="aw-when">%s</span><span class="aw-what">%s</span></li>\n'%(P('awards.items[%d].when'%i),P('awards.items[%d].what'%i)))
A('      </ul>\n    </div>\n  </section>\n\n')

A('  <section id="education" class="section">\n    <div class="wrap">\n      <p class="label">Education and skills</p>\n')
for i in range(len(d['education']['items'])):
    A('      <details class="cardx"><summary><span class="t">%s</span><span class="s">%s</span></summary><div class="cardx-body"><p>%s</p></div></details>\n'%(P('education.items[%d].school'%i),P('education.items[%d].programme'%i),P('education.items[%d].text'%i)))
A('      <p>')
for j in range(len(d['education']['skills'])):
    A('<span class="chip">'+P('education.skills[%d]'%j)+'</span>')
A('</p>\n    </div>\n  </section>\n\n')

A('''  <section id="contact" class="section section-alt">
    <div class="wrap contact-wrap">
      <p class="label">Contact</p>
      <h2>'''+P('contact.heading')+'''</h2>
      <p>'''+P('contact.lede')+'''</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="'''+P('meta.whatsapp')+'''" target="_blank" rel="noopener noreferrer">WhatsApp '''+P('meta.phone_display')+'''</a>
        <a class="btn" href="mailto:'''+P('meta.email')+'''">'''+P('meta.email')+'''</a>
        <a class="btn" href="'''+P('meta.linkedin')+'''" target="_blank" rel="noopener noreferrer">'''+P('meta.linkedin_display')+'''</a>
      </div>
    </div>
  </section>

</main>
''')
for it in d['certificates']['items']:
    slug=it['img'].split('/')[-1].replace('.jpg','')
    A('<div class="lb" id="lb-%s"><a class="lb-close" href="#certificates" aria-label="Close">&#215;</a><figure><img src="assets/certs/%s.jpg" alt="%s" loading="lazy" decoding="async"><figcaption>%s</figcaption><p class="lb-desc">%s</p></figure></div>\n'%(slug,slug,it['title'],it['title'],it.get('desc','')))
A('''
<footer class="site-foot">
  <div class="wrap foot-inner">
    <p>&copy; 2026 '''+P('meta.name')+''' · '''+P('meta.location')+'''</p>
    <p><a href="'''+P('meta.whatsapp')+'''" target="_blank" rel="noopener noreferrer">WhatsApp</a> · <a href="mailto:'''+P('meta.email')+'''">Email</a> · <a href="'''+P('meta.linkedin')+'''" target="_blank" rel="noopener noreferrer">LinkedIn</a></p>
  </div>
</footer>
''')
body='\n'.join(out)
open('template.body.html','w',encoding='utf8').write(body)
print('body bytes',len(body),'tokens',len(re.findall(r'\{\{',body)))
