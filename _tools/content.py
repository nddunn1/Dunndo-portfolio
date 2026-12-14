# All site text and images live here. Edit this file, then run build.py.
# Images are referenced by their 8-character id in assets/img/<id>.webp.
# Gallery rows: ('full', id) one big image | ('two', id1, id2) side by side |
#               ('three', id1, id2, id3) | ('video', video_id) | ('text', 'paragraph')

SITE = dict(
    name='Nathan Dunn',
    role='Graphic Designer & Creative Director',
    email='designbydunn@gmail.com',
    phone='425-295-1833',
    instagram='https://www.instagram.com',
    linkedin='https://www.linkedin.com/in/dunndo420',
    location='Seattle, WA',
)

HOME = dict(
    headline='Design that drives.',
    sub="I'm Nathan Dunn, a Seattle graphic designer and creative director. For over a decade I've made brand identities, apparel, posters and campaigns, starting in the automotive world.",
    portrait='ec240e38',
)

ABOUT = dict(
    headline='Hi, I’m Nathan.',
    intro=["I was born and raised in Seattle, WA, and have lived and learned in both Washington and San Diego, CA. I'm a designer and creative director leaving my fingerprints on the creative industry in every field. From directing video shoots in Seattle to designing behind the scenes, I'm inspired by culture and the people behind it."],
    more_title='What I get up to.',
    more=["When I'm not designing, I provide creative consulting and love filming and directing for brands across the greater Seattle area. My travels inspired my love for filmmaking and running my own YouTube channel.",
          "I’m just as passionate about film and photography as I am about design. I believe a strong understanding of both gives me a wider realm of ideas."],
    photos=['416b7c40', 'e82fd277', '9d64db01'],
    services=['Brand identity & logos', 'Apparel & merchandise', 'Posters & illustration', 'Packaging concepts', 'Digital marketing design', 'Video direction & photography'],
)

CATEGORIES = ['Branding', 'Apparel', 'Automotive', 'Music', 'Commissions']

PROJECTS = [
  dict(slug='cascade-bicycle-company', title='Cascade Bicycle Studio', cat=['Apparel', 'Commissions'],
       tagline='A 20-year anniversary shirt and a one-off bike livery.',
       client='Cascade Bicycle Studio', year=None, location='Seattle, WA', services='Apparel, Custom livery',
       cover='26ca5c5d', cover_bg='#4a6b3a', cover_fit='cover', hero='34038bdb',
       intro=["I led the design of the 20-year anniversary shirt for Cascade Bicycle Studio, a piece that celebrates two decades of craftsmanship and community. Clean, minimal typography and a thoughtful layout mirror the studio’s seamless mix of custom bikes and rider relationships.",
              "I also designed a fully custom bike livery for their client Anthony Ridnell, with every rugby team he’s played for on the frame. The logos run along the top tube between two illustrated rugby goal posts, turning his new road bike into a rolling tribute to his athletic history."],
       gallery=[('two', '6db778b5', '26ca5c5d'),
                ('text', 'Seeing client reactions like this is the reason I love what I do.'),
                ('two-video', 'd0028dcf', 'ea7faf43'),
                ('three', '95b88f8c', '130ee4cb', '9b01fc46')]),
  dict(slug='thecove', title='The Cove Wine Bar', cat=['Apparel', 'Branding'],
       tagline='Waterfront apparel for a new spot on Lake Union.',
       client='The Cove / Ackley Brands', year='2025', location='South Lake Union, Seattle', services='Apparel, Icons, Merchandise',
       cover='d69e4b64', cover_bg='#e9e4da', cover_fit='cover', hero='eb9dbf08',
       intro=["I design apparel for The Cove Wine Bar, a new spot on Lake Union in Seattle. The bar is part of the Ackley Brands portfolio, home to breweries like Mac & Jack’s and Silver City Brewing and wineries like Betz Family Winery and Montinore Estate.",
              "The work reflects The Cove’s relaxed, waterfront atmosphere while tying into the premium feel of the Ackley portfolio, blending lifestyle design with the region’s brewing and winemaking culture."],
       gallery=[('full', '6b1ba14e'), ('two', 'a5d17e92', '01d3413b'), ('two-video', '8578568d', None), ('two', 'bf29bf80', '3bd5285a')]),
  dict(slug='amaxi-autogroup', title='Amaxi Autosport', cat=['Automotive'],
       tagline='A three-poster set for a German classics restoration shop.',
       client='Amaxi Autosport', year=None, location='Seattle, WA', services='Poster series, Illustration',
       cover='06024af0', cover_bg='#f1e9ee', cover_fit='cover', hero='a19cc6f0',
       intro=["Amaxi Autosport is an up-and-coming restoration and fabrication shop in the automotive industry. Their attention to detail and love for German classics made this a very enjoyable three-poster project that captures what they’re all about."],
       gallery=[('three', 'fae0ce02', '1d90780d', 'baf5a4d0'), ('full', '06024af0')]),
  dict(slug='avants', title='AVANTS', cat=['Automotive'],
       tagline='Event posters for one of the country’s largest car clubs.',
       client='AVANTS Car Club', year='2017 – 2025', location='Pacific Northwest', services='Event posters, Illustration',
       cover='ab9f7d08', cover_bg='#f6a21a', cover_fit='cover', hero=None,
       intro=["I got my big break in design creating some of my first poster designs for AVANTS Car Club, one of the largest and most influential automotive communities in the country. Working with a brand of that scale gave my work immediate visibility and credibility in the automotive and creative scenes.",
              "I’m incredibly grateful to have been trusted with that responsibility at just 17 years old. It remains a defining moment in my creative journey."],
       gallery=[('two', '3baf3125', 'd502afb6'), ('two', 'ab9f7d08', 'bd1ae943')]),
  dict(slug='fountain-brewing', title='Fountain Brewing', cat=['Branding'],
       tagline='A brewery brand built from the ground up.',
       client='Fountain Brewing', year='2023', location='Bellingham, WA', services='Brand identity, Logo, Packaging, Signage',
       cover='7857b556', cover_bg='#dfe8e3', cover_fit='cover', hero='f00f5d63',
       intro=["I was the founding and lead graphic designer for Fountain Brewing in Bellingham, where I developed the brewery’s brand identity from the ground up. I created the logo and set the visual direction that shaped the company’s overall look.",
              "Every design choice, from packaging to promotional materials, was led and executed by me to keep the brand consistent and impactful."],
       quote='This was one of the most influential projects I’ve done, as it was the first time I had full creative control over a brand’s aesthetic and guidelines.',
       gallery=[('two', '24805596', '7857b556'), ('two', 'b83e8163', 'b59e19aa')]),
  dict(slug='beatballoon', title='Beat Balloon', cat=['Music', 'Branding'],
       tagline='Visual identity for a music blog spotlighting new artists.',
       client='Beat Balloon', year=None, location='Seattle, WA', services='Branding, Social design, Promo',
       cover='e69d15aa', cover_bg='#f4f1ea', cover_fit='cover', hero=None,
       intro=["I’m the graphic designer for Beat Balloon, a small music blog and artist highlight platform dedicated to showcasing emerging talent and creative voices.",
              "I handle all visual design, branding and promotional materials, giving each feature a unique and professional look and connecting artists with audiences through thoughtful storytelling and a cohesive identity."],
       gallery=[('full-video', 'eac98830'), ('three', 'e69d15aa', 'b8ec8406', 'ba4dae67'), ('full', 'ce74d48c')]),
  dict(slug='escort-project-1', title='Craig’s Escort', cat=['Commissions', 'Automotive'],
       tagline='A first car, turned into a poster for the office wall.',
       client='Craig Bradley', year=None, location='Seattle, WA', services='Commissioned poster',
       cover='670651d1', cover_bg='#0f1724', cover_fit='cover', hero=None,
       intro=["Craig Bradley’s first car was a Mexico-edition Ford Escort. He gave me the opportunity to turn it into a memorable poster that he can now look at in his office every day."],
       gallery=[('two', '670651d1', '4bebd6ee')]),
  dict(slug='craigs-944', title='Craig’s 944', cat=['Commissions', 'Automotive'],
       tagline='A Sixteen Candles moment, with his very own 944 Turbo.',
       client='Craig Bradley', year=None, location='Seattle, WA', services='Commissioned poster, Illustration',
       cover='e9d545ec', cover_bg='#c9302c', cover_fit='cover', hero=None,
       intro=["Craig Bradley wanted to put himself in front of his own period-correct red Porsche 944, inspired by the iconic movie Sixteen Candles.",
              "Cars hold a special place in our hearts. Sixteen Candles famously showcases a red 944 and made it a cultural icon for a generation. Craig was lucky enough to buy an identical 944 Turbo, and wanted to step into the same style as that famous scene."],
       gallery=[('two', 'e9d545ec', '078e32e2')]),
  dict(slug='personal-projects-concepts', title='Packaging Concepts', cat=['Branding'],
       tagline='Personal projects in packaging and marketing.',
       client='Personal', year=None, location='Seattle, WA', services='Packaging, Marketing concepts',
       cover='0c78a0cc', cover_bg='#5b7a2c', cover_fit='cover', hero=None,
       intro=["Self-initiated packaging and marketing concepts, where I explore new product ideas, label systems and campaign visuals."],
       gallery=[('full', '0c78a0cc')]),
]

BRANDS = ['b271ae9c', '0ab741b0', '04dc52e4', '24805596', '8ca1929b', 'af3a5e78', '8aee6508', '5dc20714', 'e5de946b', '62f25af0', '7ef00647', 'ec5c3cc1']
