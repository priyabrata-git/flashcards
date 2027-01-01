import json, re, shutil, os
ROOT=os.path.expanduser('~/workspace/schemes-flashcards'); OUT=os.path.join(ROOT,'seo-candidate')
TITLE="GK Flashcards for Banking, SSC & Railway Exams | 1,359 Cards"
DESC="1,359 GK flashcards for Banking, SSC & Railway exams — schemes, GI tags, UNESCO & sports, with spoken audio, recap quizzes & Wrapped."
OGDESC="1,300+ GK flashcards across 21 topics for Banking, SSC and Railway exam preparation in India and West Bengal — spoken audio on every card, recap quizzes, offline progress and Wrapped."
SEO=f'''<!-- SEO:flashcards -->
<meta name="description" content="{DESC}">
<link rel="canonical" href="https://priyabrata.fun/schemes">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="GK Flashcards">
<meta property="og:title" content="GK Flashcards — Banking, SSC & Railway">
<meta property="og:description" content="{OGDESC}">
<meta property="og:url" content="https://priyabrata.fun/schemes">
<meta property="og:image" content="https://priyabrata.fun/og-flashcards.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="GK Flashcards — Banking, SSC & Railway">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="https://priyabrata.fun/og-flashcards.jpg">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":[
 {"@type":"WebSite","name":"GK Flashcards","alternateName":["General Knowledge Flashcards","Banking SSC Railway GK Flashcards"],"url":"https://priyabrata.fun/schemes","inLanguage":"en-IN","areaServed":[{"@type":"State","name":"West Bengal"},{"@type":"Country","name":"India"}]},
 {"@type":"LearningResource","name":"GK Flashcards for Banking, SSC and Railway Exams","description":OGDESC,"url":"https://priyabrata.fun/schemes","learningResourceType":"Flashcards","educationalLevel":"Competitive exams","teaches":["General knowledge","Government schemes","GI tags","UNESCO sites","Indian sports","Awards","Institutions"],"audience":{"@type":"EducationalAudience","educationalRole":"student"},"inLanguage":"en-IN","isAccessibleForFree":True},
 {"@type":"FAQPage","mainEntity":[
  {"@type":"Question","name":"Which exams are these GK flashcards for?","acceptedAnswer":{"@type":"Answer","text":"Banking, SSC and Railway competitive exams, with general knowledge topics relevant across India and West Bengal."}},
  {"@type":"Question","name":"How many flashcards and topics are there?","acceptedAnswer":{"@type":"Answer","text":"1,359 flashcards across 21 topics, with 1,365 spoken-audio clips, recap quizzes and progress Wrapped."}},
  {"@type":"Question","name":"Does it work offline?","acceptedAnswer":{"@type":"Answer","text":"Yes, cards and progress work offline after first load; voice audio downloads per topic on tap."}}]}
]},ensure_ascii=False)}</script>
<!-- /SEO:flashcards -->'''
NOSCRIPT='''<noscript><main><h1>GK Flashcards for Banking, SSC & Railway Exams</h1><p>1,359 general-knowledge flashcards across 21 topics for Banking, SSC and Railway exam preparation in India and West Bengal: government schemes, ministries, institutions, lakes and dams, dances, hills, national parks, Ramsar sites, GI tags, festivals, military exercises, Padma awards, organisations, Nobel prizes, crops, summits, sports, awards, census, UNESCO sites and first persons. Spoken audio, recap quizzes, offline progress and Wrapped.</p></main></noscript>'''
def patch(html):
 html=re.sub(r'<title>.*?</title>',f'<title>{TITLE}</title>',html,count=1)
 html=re.sub(r'<meta name="description"[^>]*>\n?','',html,count=1)
 html=re.sub(r'<!-- SEO:flashcards -->.*?<!-- /SEO:flashcards -->\n?','',html,flags=re.S)
 html=html.replace('</title>','</title>\n'+SEO,1)
 html=re.sub(r'<noscript><main><h1>GK Flashcards.*?</noscript>','',html,flags=re.S)
 html=html.replace('<body>','<body>\n'+NOSCRIPT,1) if '<body>' in html else html
 return html
for src,dst in [('template.html','template-seo.html')]:
 open(os.path.join(OUT,dst),'w').write(patch(open(os.path.join(ROOT,src)).read()))
# built candidate from live deploy copy (data+audio embedded), do not touch deploy dir
built='/home/hatch/workspace/brainbox-mocks/vercel-deploy/schemes.html'
open(os.path.join(OUT,'schemes.html'),'w').write(patch(open(built).read()))
shutil.copy(os.path.join(OUT,'schemes.html'),os.path.join(OUT,'flashcards.html'))
open(os.path.join(OUT,'robots.txt'),'w').write("User-agent: *\nAllow: /\n\nSitemap: https://priyabrata.fun/sitemap.xml\n")
open(os.path.join(OUT,'sitemap.xml'),'w').write('''<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n<url><loc>https://priyabrata.fun/schemes</loc><changefreq>weekly</changefreq><priority>1.0</priority></url>\n<url><loc>https://travel.priyabrata.fun/</loc><changefreq>weekly</changefreq><priority>0.9</priority></url>\n</urlset>\n''')
man=json.load(open('/home/hatch/workspace/brainbox-mocks/vercel-deploy/schemes-manifest.webmanifest'))
man.update(name="GK Flashcards — Banking, SSC & Railway",short_name="GK Flashcards",description=DESC,lang="en-IN",categories=["education","productivity"])
json.dump(man,open(os.path.join(OUT,'schemes-manifest.webmanifest'),'w'),indent=2,ensure_ascii=False)
print(TITLE,len(TITLE)); print(DESC,len(DESC)); print('ok')
