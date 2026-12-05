import html
from pathlib import Path

A='https://www.instagram.com/cake_a_boo_colombo'
W='https://www.instagram.com/cake_a_boo_weddingseries'
IG='https://www.instagram.com'
H={
'top':('Top reviews','18005683952323733'),
'love':('Client Love','18046996103357411'),
'review4':('Review 4','17989322974987618'),
'review5':('Review 5','17874933477401949'),
'flavours':('Flavours','17956265741399379'),
'book':('CakeBook','18112241638916962'),
'sugar':('Sugar figures','17897965292818829'),
'wedding':('Weddings with us','17954334727901819'),
'bento':('Bento Box','17949660626153489'),
'dates':('Availability','17984626305062027'),
}
def ext(url,label,classes=''):
    return f'<a class="{classes}" href="{html.escape(url)}" target="_blank" rel="noopener noreferrer">{html.escape(label)}</a>'
def highlight(key, label=None, classes=''):
    title,id=H[key]
    return ext(f'{IG}/stories/highlights/{id}/',label or title,classes)
def post(account,kind,id):
    return f'{account}/{kind}/{id}/'
def embed(kind,id,label, eager=False):
    return f'<iframe src="{IG}/{kind}/{id}/embed/" title="{html.escape(label)} on Instagram" loading="{"eager" if eager else "lazy"}" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>'
P=[
('DgKcE4bEgTK','Fruit and fresh florals','Wedding',A),
('DfmxQmeDaQm','A Minnie Mouse cake','Celebration',A),
('DgKbiY3jY6W','From the wedding cake collection','Wedding',A),
('DePTb3mjdLm','A duckling-themed cake','Celebration',A),
('DgKaPIcjZZ_','A wedding centrepiece','Wedding',A),
('DePXcMcDVWr','A football-themed cake','Celebration',A),
('Dfm0WrkEdrH','A floral design from the Wedding Series','Wedding',W),
('DfmyIeKjXAc','Piped frosting and flowers','Celebration',A),
('DfmzqpaEQL3','From the Wedding Series','Wedding',W),
('DfmxAKtmcse','A cake from the November collection','Celebration',A),
('DfmzkNWEWpK','Wedding Series cake detail','Wedding',W),
('DfU1zDjDeCY','A cake from the design book','Celebration',A),
('DfmzS1oEUtH','A Wedding Series design','Wedding',W),
('DePUS6FDTDI','A cake with wafer details','Celebration',A),
('DfmzG3wkXWN','Florals from the Wedding Series','Wedding',W),
('DePR-kzgu0P','Chocolate cake from the feed','Celebration',A),
('DfmxZBQGcIW','Wedding cake with florals','Wedding',A),
('DeJ5KifEpnR','Chocolate and cake inspiration','Celebration',A),
('DfU3wUcjTOY','A floral wedding cake','Wedding',A),
('DePVRy2Ehne','Wedding cake and floral styling','Wedding',A),
('DePSm0iAqDO','A floral wedding cake detail','Wedding',A),
('DePRhzHguxQ','Another look at the wedding collection','Wedding',A),
('Dfmy-XKEf9m','A Wedding Series centrepiece','Wedding',W),
]
P=[p for p in P if p[1]]
V=[('DbJAnYqsB4z','Pinned Cake-A-Boo reel'),('Db0aWPctfZH','From the Cake-A-Boo reels'),('Db0YBWhtuMY','A clip from Cake-A-Boo'),('Dbs4G-UgO_V','More from the Cake-A-Boo feed')]
N=[('index.html','Home'),('gallery.html','Gallery'),('flavours.html','Flavours & details'),('reviews.html','Reviews'),('plan.html','Plan a cake')]
ART='<img src="assets/cake-illustration.svg" width="620" height="560" alt="Decorative illustration of a tiered cake with pink piping and cherries">'
def root(page,title,desc,body):
    nav=''.join(f'<a href="{file}"'+(' aria-current="page"' if file==page else '')+f'>{label}</a>' for file,label in N)
    Path(page).write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#ffeff5"><meta name="description" content="{html.escape(desc)}"><title>{html.escape(title)} | Cake-A-Boo Colombo</title><link rel="icon" href="assets/rosette.svg"><link rel="stylesheet" href="assets/inline-media.css"><script defer src="assets/inline-media.js"></script></head>
<body><a class="skip" href="#main">Skip to content</a><div class="preview-note">Website concept · Not an official ordering site</div>
<header class="masthead"><div class="wrap mast-inner"><a class="wordmark" href="index.html" aria-label="Cake-A-Boo home">Cake<span>-a-</span>Boo<i>.</i><small>COLOMBO</small></a><nav aria-label="Main navigation">{nav}</nav><a class="button small mast-cta" href="plan.html">Plan a cake</a></div></header>
<main id="main">{body}</main>
<footer class="foot"><div class="wrap foot-inner"><a href="index.html" class="wordmark">Cake<span>-a-</span>Boo<i>.</i></a><p>Wellawatta, Colombo 06<br>Unofficial website concept</p>{ext(A+'/', '@cake_a_boo_colombo','text-link')}</div></footer>
</body></html>''')
def intro(kicker,title,desc):
    return f'<section class="page-title"><div class="wrap"><p class="eyebrow">{kicker}</p><h1>{title}</h1><p class="lead">{desc}</p></div></section>'
def cta(title,desc,href='plan.html',label='Build a cake brief'):
    return f'<section class="cta"><div class="wrap"><div><h2>{title}</h2><p>{desc}</p></div><a class="button" href="{href}">{label}</a></div></section>'
def card(label,desc,href,optional=''):
    return f'<article class="link-card"><h3>{label}</h3><p>{desc}</p><a class="text-link" href="{href}">{optional or label}</a></article>'
featured=f'''<figure class="feature-frame"><div class="feature-embed">{embed('p','DgKcE4bEgTK','Fruit and fresh florals',True)}</div><figcaption><span>From the Cake-A-Boo feed</span>{ext(post(A,'p','DgKcE4bEgTK'),'Original post','text-link')}</figcaption></figure>'''
root('index.html','Custom cakes in Wellawatta','A five-page unofficial Cake-A-Boo Colombo website concept.',f'''
<section class="hero"><div class="wrap hero-grid"><div class="hero-copy"><p class="eyebrow">Handmade by Vidurshi · Colombo 06</p><h1>Make a wish.<br><em>Make it cake.</em></h1><p class="lead">From a little birthday surprise to the cake at the centre of a wedding. Find a design you love, then make it yours.</p><div class="actions"><a class="button" href="plan.html">Plan your cake</a><a class="button outline" href="gallery.html">Browse the cakes</a></div></div>{featured}</div></section>
<div class="ribbon"><div class="wrap"><span>Made in Wellawatta</span><span>Custom celebrations & weddings</span><span>By Vidurshi · Since 2016</span></div></div>
<section class="section wrap"><div class="section-top"><div><p class="eyebrow">Start with the occasion</p><h2>What are we celebrating?</h2></div><p>Pick an occasion to prefill your cake brief.</p></div><div class="cards">
{card('Birthday','Tell the baker about the theme, favourite colours, and who it’s for.','plan.html?occasion=birthday','Plan a birthday cake')}
{card('Wedding','Collect the details that connect the cake to the rest of the day.','plan.html?occasion=wedding','Plan a wedding cake')}
{card('Anniversary','A favourite flavour, a little message, and something just for two.','plan.html?occasion=anniversary','Plan an anniversary cake')}
</div></section>
<section class="pink-band"><div class="wrap split"><figure class="art-frame">{ART}<figcaption>Illustration · Not a product photo</figcaption></figure><div><p class="eyebrow">Browse the highlights</p><h2>From flavour to finish.</h2><p>A few places to start: Cake-A-Boo’s flavour highlight, its design book, and what customers shared after the celebration.</p><div class="actions"><a class="button" href="flavours.html">Explore flavours & details</a><a class="text-link" href="reviews.html">Read the reviews</a></div></div></div></section>
''')
def media(kind,id,label,category,acct):
    return f'''<article class="media-card" data-kind="{category}"><div class="media-slot" data-embed="{IG}/{kind}/{id}/embed/" data-title="{html.escape(label)}"><button class="load-media button outline" type="button">{'Play reel' if kind=='reel' else 'Show cake photo'}</button></div><div class="media-meta"><p class="eyebrow">{category}</p><h3>{label}</h3>{ext(post(acct,kind,id),'Original on Instagram','text-link')}</div></article>'''
photos=''.join(media('p',id,label,cat,acct) for id,label,cat,acct in P)
reels=''.join(media('reel',id,l,'Reel',A) for id,l in V)
root('gallery.html','Cake gallery and reels','Original posts and reels from Cake-A-Boo Colombo on Instagram.',intro('The Cake-A-Boo cake book','Find your <em>inspiration.</em>',f'{len(P)} cake photo posts and {len(V)} reels from Cake-A-Boo’s own Instagram accounts. View the photos and play the videos here; the original links are backups.')+
f'''<section class="section wrap gallery"><div class="gallery-bar"><div class="filters" aria-label="Gallery filters"><button type="button" data-filter="All" aria-pressed="true">All</button><button type="button" data-filter="Wedding" aria-pressed="false">Wedding</button><button type="button" data-filter="Celebration" aria-pressed="false">Celebration</button><button type="button" data-filter="Reel" aria-pressed="false">Reels</button></div><p id="gallery-count" role="status"></p></div>
<noscript><p>Use the original Instagram links below to open each photo or reel.</p></noscript><div id="gallery-grid" class="media-grid">{photos}{reels}</div>
<div class="pagination" id="pagination" hidden><button type="button" class="button outline" id="prev">Previous</button><span id="page-text"></span><button type="button" class="button outline" id="next">Next</button></div></section>'''+cta('Found a detail you love?','Drop the original post link into your cake brief.'))
def hcard(key,desc):
    label,id=H[key]
    return f'<article class="link-card"><h3>{label}</h3><p>{desc}</p>{highlight(key,"Open highlight","text-link")}</article>'
def detail_example(id,label):
    return f'<figure class="detail-example">{embed("p",id,label)}<figcaption><h3>{label}</h3>{ext(post(A,"p",id),"Original post","text-link")}</figcaption></figure>'
root('flavours.html','Flavours and details','Explore Cake-A-Boo’s own flavour, wedding, sugar figure, and bento cake highlights.',intro('The little details','Flavours <em>& finishes.</em>','Start with Cake-A-Boo’s own Highlights. Confirm the final flavour, finish, and any dietary requirements with the baker.')+
f'''<section class="section wrap"><div class="section-top"><div><p class="eyebrow">From the cake book</p><h2>See the details up close.</h2></div><p>See the frosting, florals, and themed details in Cake-A-Boo’s original cake photos. These are design references, not a confirmed flavour menu.</p></div>
<div class="detail-media">{detail_example('DgKcE4bEgTK','Fresh fruit and florals')}{detail_example('DfmxQmeDaQm','A Minnie Mouse cake')}{detail_example('DePXcMcDVWr','A football-themed cake')}</div>
</section><section class="pink-band"><div class="wrap"><div class="section-top"><h2>More from Cake-A-Boo.</h2><p>Original Highlights on Instagram.</p></div><div class="cards">
{hcard('flavours','See the bakery’s original flavour guide before choosing a filling.')}
{hcard('book','Explore designs and save anything you’d like to reference.')}
{hcard('wedding','See the wedding Highlight before planning your centrepiece.')}
{hcard('sugar','Look through the sugar figures for custom cake inspiration.')}
{hcard('bento','Browse the bakery’s bento cake Highlight for smaller celebrations.')}
{hcard('dates','Check for the latest availability before making plans.')}
</div></div></section>
<section class="pink-band"><div class="wrap split"><figure class="art-frame">{ART}<figcaption>Illustration · Not a product photo</figcaption></figure><div><p class="eyebrow">Make it yours</p><h2>Bring a photo, a colour, or a story.</h2><p>If you have a reference from the gallery, add it to the brief along with the event date, servings, and the details you care about.</p><a class="button" href="gallery.html">Browse the cake gallery</a></div></div></section>'''+cta('Know what you want?','Put the practical details in one message.'))
reviews='''<section class="section wrap press-note"><p class="eyebrow">From the Colombo cake guide</p><h2>Playful birthdays, elegant events.</h2><p>YAMU’s guide features Cake-A-Boo as a Wellawatta home bakery with bespoke, limited-order cakes, ranging from playful birthday designs to elegant event pieces.</p><a class="text-link" href="https://www.yamu.lk/highlights/7-stores-to-get-customized-cakes/" target="_blank" rel="noopener noreferrer">Read the YAMU guide</a></section>'''
rfile=Path('reviews-content.html')
if rfile.exists():reviews=rfile.read_text()+reviews
root('reviews.html','Customer reviews','Browse the customer feedback Cake-A-Boo shared in its own Instagram Highlights.',intro('From the people who ordered','A little <em>client love.</em>','Read customer feedback shared by Cake-A-Boo. The original Instagram Highlights are linked below.')+
f'''{reviews}<section class="section wrap"><div class="section-top"><h2>Read the originals.</h2><p>Cake-A-Boo’s own collection of feedback. Instagram may ask you to sign in.</p></div><div class="cards">
{hcard('top','The bakery’s Top Reviews collection.')}
{hcard('love','More customer feedback shared in Client Love.')}
{hcard('review5','A further collection of feedback on Instagram.')}
{hcard('review4','Another review Highlight from the bakery.')}
</div></section>'''+cta('Planning something of your own?','Start with the occasion, your date, and how many people you’re serving.'))
root('plan.html','Plan a cake','Prepare a cake inquiry draft for Cake-A-Boo. Nothing is submitted or saved.',intro('The cake brief','Make it <em>personal.</em>','Put your occasion, servings, date, and design ideas into one draft you can copy. This demo never sends a message or reserves a date.')+
f'''<section class="section wrap plan-grid"><div class="plan-note"><p class="eyebrow">Before you start</p><h2>Check your date.</h2><p>See the bakery’s latest Availability Highlight. Confirm the price, pickup or delivery, and date with Cake-A-Boo directly.</p>{highlight('dates','See Availability on Instagram','button outline')}
<details><summary>Does a draft reserve my date?</summary><p>No. Cake-A-Boo must confirm the booking directly.</p></details><details><summary>Where is the bakery?</summary><p>Cake-A-Boo is based in Wellawatta, Colombo 06.</p></details><details><summary>Can I include a reference?</summary><p>Yes. Paste a link to a cake from the Gallery in the design notes.</p></details></div>
<form id="cake-form"><div class="form-title"><img alt="" width="42" height="42" src="assets/rosette.svg"><h2>Your cake brief</h2></div>
<label>Occasion<select name="occasion" required><option value="">Choose an occasion</option><option>Birthday</option><option>Wedding or engagement</option><option>Anniversary</option><option>Other celebration</option></select></label>
<div class="fields"><label>Event date<input type="date" name="date" required></label><label>Servings<input type="number" name="servings" min="1" step="1" placeholder="e.g. 16" required></label></div>
<label>Design notes <small>(optional)</small><textarea name="notes" maxlength="450" rows="4" placeholder="Colours, flavour preferences, or a link to a design"></textarea></label><button type="submit" class="button">Create inquiry draft</button><p class="muted">Nothing is stored or sent.</p>
<div id="draft" hidden><label for="message">Your draft</label><textarea id="message" rows="7" readonly></textarea><div class="actions"><button id="copy" type="button" class="button outline">Copy draft</button>{ext(A+'/','Open Cake-A-Boo on Instagram','text-link')}</div><p id="status" role="status" class="muted"></p></div></form></section>''')
