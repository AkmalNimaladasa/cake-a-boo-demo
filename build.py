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
    home=page=='index.html'
    home_css='<link rel="stylesheet" href="assets/home-cakebook.css">' if home else ''
    body_attr=' class="home-page"' if home else ''
    notice='<div class="preview-note">Website concept · Not an official ordering site</div>'
    Path(page).write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#ffeff5"><meta name="description" content="{html.escape(desc)}"><title>{html.escape(title)} | Cake-A-Boo Colombo</title><link rel="icon" href="assets/rosette.svg"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&amp;family=Manrope:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet"><link rel="stylesheet" href="assets/cake-editorial.css">{home_css}<script defer src="assets/cake-editorial.js"></script></head>
<body{body_attr}><a class="skip" href="#main">Skip to content</a>{"" if home else notice}
<header class="masthead"><div class="wrap mast-inner"><a class="wordmark" href="index.html" aria-label="Cake-A-Boo home">Cake<span>-a-</span>Boo<i>.</i><small>COLOMBO</small></a><nav aria-label="Main navigation">{nav}</nav><a class="button small mast-cta" href="plan.html">Plan a cake</a></div></header>{notice if home else ""}
<main id="main">{body}</main>
<footer class="foot"><div class="wrap foot-inner"><a href="index.html" class="wordmark">Cake<span>-a-</span>Boo<i>.</i></a><p>Wellawatta, Colombo 06<br>Unofficial website concept</p>{ext(A+'/', '@cake_a_boo_colombo','text-link')}</div></footer>
</body></html>''')
def intro(kicker,title,desc):
    return f'<section class="page-title"><div class="wrap"><p class="eyebrow">{kicker}</p><h1>{title}</h1><p class="lead">{desc}</p></div></section>'
def cta(title,desc,href='plan.html',label='Build a cake brief'):
    return f'<section class="cta"><div class="wrap"><div><h2>{title}</h2><p>{desc}</p></div><a class="button" href="{href}">{label}</a></div></section>'
def card(label,desc,href,optional=''):
    return f'<article class="link-card"><h3>{label}</h3><p>{desc}</p><a class="text-link" href="{href}">{optional or label}</a></article>'

K=[
 ('floral-celebrations','Painted florals','Tall floral cakes and matching cupcakes'),
 ('pink-cakebook','All things pink','Two pink cakes, one with a character topper and one with piped ribbons'),
 ('daisy-cupcakes','Daisy cupcakes','Pastel daisy cupcakes with smiling yellow centres on a wooden board'),
 ('sugar-animals','Sugar animals','A cake with a sugar pig, cow, and ducks'),
 ('unicorn-piping','Unicorn details','A pastel cake with a unicorn and pink piping'),
 ('storybook-figure','Storybook sugar figure','A figure with a lilac dress on a green cake'),
 ('bunny-cookies','Bunny cookies','White and pink cookies decorated with small sculpted rabbits'),
 ('mermaid-cupcakes','Mermaid cupcakes','Colourful cupcakes with swirled blue and pink frosting and mermaid tails'),
 ('jungle-cupcakes','Jungle party cupcakes','Cupcakes decorated with jungle-animal toppers'),
 ('lychee-rose','Sweet Lychee Rose','A round dessert topped with pale lychees'),
]
R=[
 ('review-showstopper','A celebration showstopper','The cake structure looked stunning and guests kept calling it the showstopper.'),
 ('review-delivery','A stress-free surprise','The customer loved how the cakes turned out and appreciated help sorting delivery.'),
 ('review-wedding','A wedding cake that tasted as good as it looked','The customer called the tiered cake gorgeous and very tasty.'),
 ('review-finishing','Beautiful finishing','Customers praised the fine finish, flavour, and care put into the design.'),
 ('review-artistry','Artistic cakery','A customer called the cakes a gallery of artistic cakery.'),
 ('review-sculptural','Sculptural wedding tiers','A customer thanked Cake-A-Boo for bringing their wedding-cake vision to life.'),
 ('review-floral','A cake described as a work of art','The floral tiered cake was praised for its design.'),
 ('review-celebrations','Part of the family’s celebrations','A returning customer thanked the baker for bringing joy to celebrations at home.'),
 ('review-team','Team Cake-A-Boo','A customer sent a short note of support for the bakery.'),
]
def picture(id,alt,classes='',hero=False):
    return f'<img class="{classes}" src="assets/highlights/{id}.webp" alt="{html.escape(alt)}" {"fetchpriority=high" if hero else "loading=lazy"} decoding="async">'
def photo_gallery(rows,kind='cake-photo'):
    return ''.join(f'<figure class="local-media {kind}"><a class="zoom-media" href="assets/highlights/{id}.webp" aria-label="Enlarge {html.escape(title)}">{picture(id,alt)}</a><figcaption><h3>{title}</h3></figcaption></figure>' for id,title,alt in rows)
def feedback():
    return ''.join(f'<article class="review-card"><h3>{title}</h3><p>{summary}</p><a class="zoom-media" href="assets/highlights/{id}.webp" aria-label="Read the original: {html.escape(title)}">{picture(id,"Customer feedback screenshot: "+summary)}</a></article>' for id,title,summary in R)
def viewer():
    return '<dialog id="media-viewer" aria-label="Enlarged photo"><button class="button outline" type="button" id="media-close">Close</button><img alt="" id="media-large"></dialog>'

featured=f'''<figure class="feature-frame"><div class="feature-embed">{embed('p','DgKcE4bEgTK','Fruit and fresh florals',True)}</div><figcaption><span>From the Cake-A-Boo feed</span>{ext(post(A,'p','DgKcE4bEgTK'),'Original post','text-link')}</figcaption></figure>'''
def home_card(pic,title,desc,href,kind):
    id,label,alt=pic
    return f'<a class="occasion-photo" href="{href}">{picture(id,alt)}<div class="occasion-caption"><p class="eyebrow">{kind}</p><h3>{title}</h3><p>{desc}</p></div></a>'

EXTRA_HOME=[
 ('ribbon-pink-cake','Pink ribbon piping','Close-up of a round cake covered in swirls of pink icing'),
 ('sculptural-wedding-cake','Sculptural wedding cake','Tall white sculptural tiers with folded icing'),
 ('cherry-character-cake','Cherries and pink piping','Pink character cake with a ring of cherries on top'),
 ('seashell-cake','Sugar seashells','Pink beach-themed cake with shells and a starfish'),
 ('white-wedding-tiers','White wedding tiers','Slim white wedding tiers dotted with pale flowers'),
 ('painted-night-cake','Painted night sky','Square cake painted with swirls of blue and midnight icing'),
 ('pink-character-cake','Pink character cake','Pink cake with a rainbow and small character topper'),
 ('daisy-tier-cake','Pink and white daisies','Tall pastel cake with white daisies and sugar bubbles'),
]
def home_feed(id,label):
    return f'<figure class="home-feed-card">{embed("p",id,label)}<figcaption>{ext(post(A,"p",id),label,"text-link")}</figcaption></figure>'

root('index.html','Custom cakes in Wellawatta','A five-page unofficial Cake-A-Boo Colombo website concept.',f'''
<section class="hero cover-hero" aria-labelledby="home-title">
{picture('daisy-cupcakes','Pink daisy cupcakes from Cake-A-Boo','cover-photo',True)}
<div class="wrap hero-copy"><p class="eyebrow">Handmade by Vidurshi · Colombo 06</p><h1 id="home-title">Make a wish.<br><em>Make it cake.</em></h1><p class="lead">From a little birthday surprise to the cake at the centre of a wedding. Find a design you love, then make it yours.</p><div class="actions"><a class="button" href="plan.html">Plan your cake</a><a class="button outline" href="#photo-strip">See the cakes</a></div></div>
</section>
<div class="ribbon"><div class="wrap"><span>Made in Wellawatta</span><span>Custom celebrations & weddings</span><span>By Vidurshi · Since 2016</span></div></div>
<section class="home-first-gallery" id="photo-strip"><div class="wrap"><div class="photo-strip-heading"><div><p class="eyebrow">From Cake-A-Boo’s CakeBook</p><h2>A first look.</h2></div><a class="text-link" href="#photo-wall">See more cakes</a></div><div class="photo-grid photo-strip-grid">{photo_gallery(EXTRA_HOME[:6])}</div></div></section>
<div class="word-of-mouth"><div class="wrap review-strip"><p>“It was a gallery of artistic cakery.”</p><p>“Cake looked gorgeous and it was very tasty.”</p><a class="text-link" href="reviews.html">Read the reviews</a></div></div>

<section class="section wrap split editorial-feature home-feature"><figure class="featured-local">{picture('floral-celebrations','Two custom floral cakes with matching cupcakes')}<figcaption>From Cake-A-Boo’s CakeBook Highlight</figcaption></figure><div><p class="eyebrow home-kicker">The finishing touches</p><h2>A cake to gather <em>around.</em></h2><p>Hand-piped flowers for one celebration. A cake full of tiny sugar characters for another. Bring a detail you love, and start a design of your own.</p><a class="button" href="flavours.html">Explore flavours & details</a></div></section>

<section class="occasion-band"><div class="wrap"><div class="home-centered"><p class="eyebrow">Start with the occasion</p><h2>What are we <em>celebrating?</em></h2><p>Pick a starting point to prefill your cake brief.</p></div><div class="occasion-photos">
{home_card(K[1],'Birthday','A favourite colour or a playful theme.','plan.html?occasion=birthday','Make it playful')}
{home_card(K[0],'Wedding or engagement','Let your flowers and colours set the tone.','plan.html?occasion=wedding','For the big day')}
{home_card(K[9],'Anniversary','Something personal to share.','plan.html?occasion=anniversary','Just for two')}
</div></div></section>

<section class="section wrap split editorial-feature studio-feature">
<div><p class="eyebrow home-kicker">A little Cake-A-Boo film</p><h2>See it <em>in motion.</em></h2><p>Take a closer look at the cakes as Cake-A-Boo shares them. You can play this reel here or see the rest in the gallery.</p><a class="button" href="gallery.html">Explore the gallery</a></div>
<figure class="studio-film">{embed('reel','DbJAnYqsB4z','A Cake-A-Boo reel')}<figcaption>{ext(post(A,'reel','DbJAnYqsB4z'),'Original reel on Instagram','text-link')}</figcaption></figure>
</section>

<section class="home-look" id="photo-wall"><div class="wrap"><div class="home-centered"><p class="eyebrow">The CakeBook</p><h2>Look <em>a little closer.</em></h2><p>Tap any photo to see the real cake details up close.</p></div><div class="photo-grid home-photo-grid">{photo_gallery([EXTRA_HOME[6],K[7],K[4],EXTRA_HOME[7],K[3],K[6],K[2],K[5],K[8],K[0],K[1],K[9]])}</div><a class="button outline" href="gallery.html">See all cakes and reels</a></div></section>

<section class="section wrap home-feed"><div class="section-top"><div><p class="eyebrow">From the Cake-A-Boo feed</p><h2>More cakes, <em>right here.</em></h2></div><p>Four original Instagram posts, including a floral showpiece and a playful character cake.</p></div><div class="home-feed-grid">
{home_feed('DgKcE4bEgTK','Fruit and fresh florals')}{home_feed('DfmxQmeDaQm','Minnie Mouse cake')}{home_feed('DePTb3mjdLm','Duckling-themed cake')}{home_feed('DePVRy2Ehne','Wedding cake with florals')}
</div></section>
<section class="home-finale" aria-labelledby="home-finale-title">
{picture('jungle-cupcakes','Cake-A-Boo cupcakes with jungle-animal toppers','cover-photo')}
<div class="wrap"><p class="eyebrow">Your date, your design</p><h2 id="home-finale-title">Leave room <em>for cake.</em></h2><p>Bring your date, guest count and a photo you love. Put it all in one brief for the baker.</p><div class="actions"><a class="button" href="plan.html">Build a cake brief</a><a class="button outline" href="reviews.html">Read customer reviews</a></div></div>
</section>{viewer()}
''')
def media(kind,id,label,category,acct):
    return f'''<article class="media-card" data-kind="{category}"><div class="media-slot" data-embed="{IG}/{kind}/{id}/embed/" data-title="{html.escape(label)}"><button class="load-media button outline" type="button">{'Play reel' if kind=='reel' else 'Show cake photo'}</button></div><div class="media-meta"><p class="eyebrow">{category}</p><h3>{label}</h3>{ext(post(acct,kind,id),'Original on Instagram','text-link')}</div></article>'''
photos=''.join(media('p',id,label,cat,acct) for id,label,cat,acct in P)
reels=''.join(media('reel',id,l,'Reel',A) for id,l in V)
root('gallery.html','Cake gallery and reels','Original posts and reels from Cake-A-Boo Colombo on Instagram.',intro('The Cake-A-Boo cake book','Find your <em>inspiration.</em>',f'{len(P)} cake photo posts and {len(V)} reels from Cake-A-Boo’s own Instagram accounts. View the photos and play the videos here; the original links are backups.')+
f'''<section class="section wrap highlight-section"><div class="section-top"><div><p class="eyebrow">CakeBook & Sugar Figure Highlights</p><h2>See the cakes up close.</h2></div><p>Tap any photo to enlarge it here.</p></div><div class="photo-grid">{photo_gallery(K[:9])}</div></section>
<section class="section wrap gallery"><div class="section-top"><div><p class="eyebrow">Photos & films</p><h2>More from the Instagram feed.</h2></div></div><div class="gallery-bar"><div class="filters" aria-label="Gallery filters"><button type="button" data-filter="All" aria-pressed="true">All</button><button type="button" data-filter="Wedding" aria-pressed="false">Wedding</button><button type="button" data-filter="Celebration" aria-pressed="false">Celebration</button><button type="button" data-filter="Reel" aria-pressed="false">Reels</button></div><p id="gallery-count" role="status"></p></div>
<noscript><p>Use the original Instagram links below to open each photo or reel.</p></noscript><div id="gallery-grid" class="media-grid">{photos}{reels}</div>
<div class="pagination" id="pagination" hidden><button type="button" class="button outline" id="prev">Previous</button><span id="page-text"></span><button type="button" class="button outline" id="next">Next</button></div></section>{viewer()}'''+cta('Found a detail you love?','Drop the original post link into your cake brief.'))
def hcard(key,desc):
    label,id=H[key]
    return f'<article class="link-card"><h3>{label}</h3><p>{desc}</p>{highlight(key,"Open highlight","text-link")}</article>'
def detail_example(id,label):
    return f'<figure class="detail-example">{embed("p",id,label)}<figcaption><h3>{label}</h3>{ext(post(A,"p",id),"Original post","text-link")}</figcaption></figure>'
root('flavours.html','Flavours and details','Explore Cake-A-Boo’s flavour inspiration and sugar details.',intro('The little details','Flavours <em>& finishes.</em>','See the bakery’s own flavour and design examples before putting together your cake brief.')+
f'''<section class="section wrap split editorial-feature"><figure class="featured-local">{picture('lychee-rose','Sweet Lychee Rose dessert topped with pale lychees')}<figcaption>From the Flavours Highlight</figcaption></figure><div><p class="eyebrow">From the flavour book</p><h2>Sweet Lychee <em>Rose.</em></h2><p>Featured as a personal favourite in Cake-A-Boo’s Flavours Highlight. Ask the baker about current flavour options and any dietary requirements before ordering.</p><a class="button" href="plan.html">Plan a cake</a></div></section>
<section class="pink-band"><div class="wrap"><div class="section-top"><div><p class="eyebrow">Piping, petals & sugar figures</p><h2>It’s in the details.</h2></div><p>Tap a photo to see it closer.</p></div><div class="photo-grid detail-photos">{photo_gallery([K[1],K[3],K[4],K[5],K[6],K[7]])}</div></div></section>
<section class="section wrap"><div class="section-top"><h2>More from the cake book.</h2></div><div class="detail-media">{detail_example('DgKcE4bEgTK','Fresh fruit and florals')}{detail_example('DfmxQmeDaQm','A Minnie Mouse cake')}{detail_example('DePXcMcDVWr','A football-themed cake')}</div></section>
{viewer()}'''+cta('Know what you want?','Put the practical details in one message.'))
reviews='''<section class="section wrap press-note"><p class="eyebrow">From the Colombo cake guide</p><h2>Playful birthdays, elegant events.</h2><p>YAMU’s guide features Cake-A-Boo as a Wellawatta home bakery with bespoke, limited-order cakes, ranging from playful birthday designs to elegant event pieces.</p><a class="text-link" href="https://www.yamu.lk/highlights/7-stores-to-get-customized-cakes/" target="_blank" rel="noopener noreferrer">Read the YAMU guide</a></section>'''
rfile=Path('reviews-content.html')
if rfile.exists():reviews=rfile.read_text()+reviews
root('reviews.html','Customer reviews','Read original customer feedback from Cake-A-Boo’s Review 5 Highlight.',intro('From the people who ordered','A little <em>client love.</em>','Customer feedback from Cake-A-Boo’s Review 5 Highlight, with personal details removed.')+
f'''<section class="section wrap"><div class="section-top"><div><p class="eyebrow">Original customer feedback</p><h2>After the celebrations.</h2></div><p>Open any screenshot to read the full note.</p></div><div class="reviews-grid">{feedback()}</div></section>{viewer()}{reviews}'''+cta('Planning something of your own?','Start with the occasion, your date, and how many people you’re serving.'))
root('plan.html','Plan a cake','Prepare a cake inquiry draft for Cake-A-Boo. Nothing is submitted or saved.',intro('The cake brief','Make it <em>personal.</em>','Put your occasion, servings, date, and design ideas into one draft you can copy. This demo never sends a message or reserves a date.')+
f'''<section class="section wrap plan-grid"><div class="plan-note"><p class="eyebrow">Before you start</p><h2>Check your date.</h2><p>See the bakery’s latest Availability Highlight. Confirm the price, pickup or delivery, and date with Cake-A-Boo directly.</p>{highlight('dates','See Availability on Instagram','button outline')}
<details><summary>Does a draft reserve my date?</summary><p>No. Cake-A-Boo must confirm the booking directly.</p></details><details><summary>Where is the bakery?</summary><p>Cake-A-Boo is based in Wellawatta, Colombo 06.</p></details><details><summary>Can I include a reference?</summary><p>Yes. Paste a link to a cake from the Gallery in the design notes.</p></details></div>
<form id="cake-form"><div class="form-title"><img alt="" width="42" height="42" src="assets/rosette.svg"><h2>Your cake brief</h2></div>
<label>Occasion<select name="occasion" required><option value="">Choose an occasion</option><option>Birthday</option><option>Wedding or engagement</option><option>Anniversary</option><option>Other celebration</option></select></label>
<div class="fields"><label>Event date<input type="date" name="date" required></label><label>Servings<input type="number" name="servings" min="1" step="1" placeholder="e.g. 16" required></label></div>
<label>Design notes <small>(optional)</small><textarea name="notes" maxlength="450" rows="4" placeholder="Colours, flavour preferences, or a link to a design"></textarea></label><button type="submit" class="button">Create inquiry draft</button><p class="muted">Nothing is stored or sent.</p>
<div id="draft" hidden><label for="message">Your draft</label><textarea id="message" rows="7" readonly></textarea><div class="actions"><button id="copy" type="button" class="button outline">Copy draft</button>{ext(A+'/','Open Cake-A-Boo on Instagram','text-link')}</div><p id="status" role="status" class="muted"></p></div></form></section>''')
