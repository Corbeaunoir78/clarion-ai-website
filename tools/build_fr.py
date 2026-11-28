"""Build the French site (fr/*.html) from the English pages.

Usage: python tools/build_fr.py
Every English string that changes needs its EN->FR pair updated here, or the
script reports NOT FOUND. Never hand-edit fr/*.html: it is overwritten.
"""
import os, re, sys, io

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("FR_OUT") or os.path.join(SRC, "fr")
os.makedirs(OUT, exist_ok=True)

TALLY_EN = "https://tally.so/r/PR1v5b"
TALLY_FR = "https://tally.so/r/5XjEAb"
BASE = "https://clarion-ai-website-alpha.vercel.app"

errors = []

def sub(text, pairs, page):
    for en, fr in pairs:
        if en not in text:
            errors.append(f"[{page}] NOT FOUND: {en[:80]}")
            continue
        text = text.replace(en, fr)
    return text

# ---------- common (all pages) ----------
def common(text, page):
    text = text.replace('<html lang="en">', '<html lang="fr">')
    text = text.replace('src="brand_assets/', 'src="../brand_assets/').replace('href="brand_assets/', 'href="../brand_assets/')
    text = text.replace(TALLY_EN, TALLY_FR)
    # language switch next to the nav CTA
    btn = f'<a href="{TALLY_FR}" target="_blank" rel="noopener" class="btn btn-cta !py-3 !px-5 text-sm">Free AI check-up</a>'
    if btn not in text:
        errors.append(f"[{page}] nav button not found")
    else:
        sw = (f'<div class="flex items-center gap-3 sm:gap-4"><a href="../{page}" hreflang="en" lang="en" class="lnk text-sm" '
              f'aria-label="English version">EN</a>{btn}</div>')
        text = text.replace(btn, sw)
    # hreflang alternates
    alt = (f'<link rel="alternate" hreflang="en" href="{BASE}/{page}" />\n'
           f'  <link rel="alternate" hreflang="fr" href="{BASE}/fr/{page}" />\n'
           f'  <link rel="alternate" hreflang="x-default" href="{BASE}/{page}" />\n')
    text = text.replace('  <link rel="icon"', '  ' + alt + '  <link rel="icon"', 1)
    # shared strings
    text = sub(text, [
        ("Free AI check-up", "Check-up IA gratuit"),
    ], page)
    text = text.replace('text-sm">Check-up IA gratuit</a>', 'text-sm whitespace-nowrap">Check-up<span class="hidden sm:inline">&nbsp;gratuit</span></a>')
    text = text.replace('class="d text-[0.95rem] !tracking', 'class="d whitespace-nowrap text-[0.95rem] !tracking')
    return text

FOOT = [
    (">Home</a>", ">Accueil</a>"),
    (">The audit</a>", ">L\u2019audit</a>"),
    (">Legal notice</a>", ">Mentions légales</a>"),
    (">Privacy</a>", ">Confidentialité</a>"),
]

# ---------- INDEX ----------
def build_index(t):
    t = common(t, "index.html")
    t = sub(t, [
        ("Find where AI fits in your business, <span class=\"scribble\">and where it doesn't.<svg", "Trouvez où l\u2019IA a sa place dans votre entreprise, <span class=\"scribble\">et où elle n\u2019en a pas.<svg"),
        ("Find where AI fits in your business", "Trouvez où l\u2019IA a sa place dans votre entreprise"),
        ("Clarion AI helps small businesses, from solo founders to teams of 250, find where AI genuinely helps, and where it doesn't. Start with a free AI check-up.",
         "Clarion AI aide les petites entreprises, des indépendants aux équipes de 250 personnes, à trouver où l\u2019IA aide vraiment, et où elle n\u2019aide pas. Commencez par un check-up IA gratuit."),
        ("An honest, vendor-neutral look at where AI helps your business, and where it doesn't. Start with a free AI check-up.",
         "Un regard honnête, indépendant des fournisseurs, sur ce que l\u2019IA peut faire pour votre entreprise, et ce qu\u2019elle ne peut pas faire. Commencez par un check-up IA gratuit."),
        ('<meta property="og:type" content="website" />', '<meta property="og:type" content="website" />\n  <meta property="og:locale" content="fr_FR" />'),
        ('aria-label="Clarion AI, back to top"', 'aria-label="Clarion AI, retour en haut"'),
        (">Sound familiar?</a>", ">Ça vous parle ?</a>"),
        (">Sound familiar?</h2>", ">Ça vous parle ?</h2>"),
        (">How it works</a>", ">Comment ça marche</a>"),
        (">The audit</a>", ">L\u2019audit</a>"),
        (">Questions</a>", ">Questions</a>"),
        ("We help small businesses, from solo founders to teams of 250, separate the AI worth doing from the hype. You get an honest, vendor-neutral diagnosis in plain language, and a clear plan for what to do first.",
         "Nous aidons les petites entreprises, des indépendants aux équipes de 250 personnes, à distinguer l\u2019IA qui vaut la peine du simple effet de mode. Vous obtenez un diagnostic honnête, indépendant des fournisseurs, en langage clair, et un plan précis de ce qu\u2019il faut faire en premier."),
        ("Start your free AI check-up", "Commencez votre check-up IA gratuit"),
        ("See how it works", "Voir comment ça marche"),
        ("Takes a few minutes. Free, with no commitment.", "Quelques minutes suffisent. Gratuit, sans engagement."),
        ("Where AI usually fits", "Là où l\u2019IA est généralement utile"),
        ("Pick your kind of business", "Choisissez votre type d\u2019activité"),
        ('aria-label="Kind of business"', 'aria-label="Type d\u2019activité"'),
        (">Services</button>", ">Services</button>"),
        (">Shops</button>", ">Commerces</button>"),
        (">Trades</button>", ">Artisans</button>"),
        (">Hospitality</button>", ">Restauration &amp; hôtellerie</button>"),
        ("Solo &amp; micro</button>", "Indépendants &amp; micro</button>"),
        ("</span>Strong fit</span>", "</span>Bien adapté</span>"),
        ("</span>Worth testing</span>", "</span>À tester</span>"),
        ("</span>Not yet</span>", "</span>Pas encore</span>"),
        ("A typical pattern, not your diagnosis. The free check-up looks at your business specifically.",
         "Un schéma courant, pas votre diagnostic. Le check-up gratuit examine votre entreprise en particulier."),
        ("These are the things owners tell us in the first five minutes of every conversation.",
         "Voici ce que les dirigeants nous disent dans les cinq premières minutes de chaque conversation."),
        ("There's a fix", "Il y a une solution"),
        ("“Admin eats my evenings.”", "« L\u2019administratif mange mes soirées. »"),
        ("Quotes, invoices and emails get done after hours, when you should be resting or growing the business.",
         "Devis, factures et e-mails se font après les heures de travail, quand vous devriez vous reposer ou développer l\u2019entreprise."),
        ("“We answer the same questions all day.”", "« On répond aux mêmes questions toute la journée. »"),
        ("Your team spends hours on repeat enquiries instead of the customers who need real attention.",
         "Votre équipe passe des heures sur des demandes répétitives au lieu de s\u2019occuper des clients qui ont vraiment besoin d\u2019attention."),
        ("“Money slips through the cracks.”", "« L\u2019argent nous file entre les doigts. »"),
        ("Unbilled hours, late payments and stock you didn't need. Small leaks that add up every month.",
         "Heures non facturées, retards de paiement, stock inutile. De petites fuites qui s\u2019additionnent chaque mois."),
        ("“We’re stretched thin.”", "« On est à flux tendu. »"),
        ("Whether it’s just you or a team of twenty, there are never enough hands, and hiring is slow and expensive.",
         "Que vous soyez seul ou une équipe de vingt, il n\u2019y a jamais assez de bras, et recruter est long et coûteux."),
        ("“Everyone says use AI. Nobody says where.”", "« Tout le monde dit d\u2019utiliser l\u2019IA. Personne ne dit où. »"),
        ("You hear about AI every day, but no one has looked at your business and told you where to start.",
         "On vous parle d\u2019IA tous les jours, mais personne n\u2019a regardé votre entreprise pour vous dire par où commencer."),
        ("“We bought a tool. Nobody uses it.”", "« On a acheté un outil. Personne ne s\u2019en sert. »"),
        ("A subscription that looked promising in the demo now quietly renews every month.",
         "Un abonnement prometteur lors de la démo, qui se renouvelle désormais discrètement chaque mois."),
        ("Each of these has a fix. Some need AI, some don't. The free check-up tells you which, for your business.",
         "Chacun de ces problèmes a une solution. Certaines passent par l\u2019IA, d\u2019autres non. Le check-up gratuit vous dit lesquelles, pour votre entreprise."),
        ("How the free check&#8209;up works", "Comment fonctionne le check&#8209;up gratuit"),
        ("No call to book and no commitment. Just a few questions and an honest answer.",
         "Aucun appel à réserver, aucun engagement. Quelques questions et une réponse honnête."),
        (">Answer a few questions</h3>", ">Répondez à quelques questions</h3>"),
        ("About your team, your tools and what takes up most of your time. It takes a few minutes.",
         "Sur votre équipe, vos outils et ce qui vous prend le plus de temps. Quelques minutes suffisent."),
        ("We review your answers", "Nous analysons vos réponses"),
        ("We map your answers against what works for businesses like yours and flag the likely quick wins.",
         "Nous comparons vos réponses à ce qui fonctionne pour des entreprises comme la vôtre et repérons les gains rapides probables."),
        ("You get a first read", "Vous recevez un premier avis"),
        ("A short summary of where AI could help you, by email. Then we invite you to a free discovery call to go further.",
         "Un court résumé de ce que l\u2019IA pourrait vous apporter, par e-mail. Nous vous invitons ensuite à un appel découverte gratuit pour aller plus loin."),
        ("When you want the full picture", "Pour avoir la vue d\u2019ensemble"),
        ("The AI Opportunity Audit", "L\u2019Audit d\u2019opportunités IA"),
        ("In two to three weeks, we look at how your business actually runs, rate every process, hand you a costed plan and set up your first quick win with you. It starts with the free check-up and a free discovery call.",
         "En deux à trois semaines, nous observons comment votre entreprise fonctionne réellement, évaluons chaque processus, vous remettons un plan chiffré et mettons en place avec vous votre premier gain rapide. Tout commence par le check-up gratuit et un appel découverte gratuit."),
        ("See what the audit includes", "Voir ce que comprend l\u2019audit"),
        ("A map of your processes with an AI rating for each", "Une cartographie de vos processus, avec une note IA pour chacun"),
        ("Your top three opportunities, with expected time or cost savings", "Vos trois principales opportunités, avec les gains de temps ou d\u2019argent attendus"),
        ("The best solution for each opportunity: built by us or recommended", "La meilleure solution pour chaque opportunité : construite par nous ou recommandée"),
        ("A 12-month plan with budgets, and a first step for next week", "Un plan sur 12 mois avec budgets, et une première étape dès la semaine prochaine"),
        ("Your first quick win, set up with you in week three", "Votre premier gain rapide, mis en place avec vous en semaine trois"),
        ('"Which of our processes could AI actually help with?" Every engagement starts there.',
         "« Lesquels de nos processus l\u2019IA pourrait-elle vraiment améliorer ? » Chaque mission commence par cette question."),
        ('aria-label="Example: how we sort a business\'s tasks"', 'aria-label="Exemple : comment nous trions les tâches d’une entreprise"'),
        (">Answering the same client questions<", ">Répondre aux mêmes questions des clients<"),
        (">Quotes and follow-ups<", ">Devis et relances<"),
        (">Weekly reporting<", ">Reporting hebdomadaire<"),
        (">Calming an unhappy client<", ">Apaiser un client mécontent<"),
        ("</span>Stays human</span>", "</span>Reste humain</span>"),
        ("Built for businesses of 1 to 250 people","Conçu pour les entreprises de 1 à 250 personnes"),
        ("From solo founders and teams of under 20 to established businesses of 250. We only work with businesses this size, and that shapes how we work, our pace and how practical our advice is.",
         "Des indépendants et équipes de moins de 20 personnes aux entreprises établies de 250. Nous ne travaillons qu\u2019avec des entreprises de cette taille, ce qui façonne notre méthode, notre rythme et le côté concret de nos conseils."),
        (">Plain language</h3>", ">Langage clair</h3>"),
        ("Written for owners and managers, not engineers.", "Écrit pour les dirigeants et les managers, pas pour les ingénieurs."),
        (">Independent</h3>", ">Indépendant</h3>"),
        ("No vendor partnerships or referral fees. We build or recommend the best solution, whichever gets you the result for less.",
         "Aucun partenariat avec des fournisseurs, aucune commission. Nous construisons ou recommandons la meilleure solution, celle qui vous donne le résultat au meilleur coût."),
        ('>Honest about "not yet"</h3>', ">Honnête sur le « pas encore »</h3>"),
        ("If AI isn't the right answer today, we'll say so and explain why.", "Si l\u2019IA n\u2019est pas la bonne réponse aujourd\u2019hui, nous vous le dirons et expliquerons pourquoi."),
        ("Questions owners ask us", "Les questions que les dirigeants nous posent"),
        ("Something else? ", "Une autre question ? "),
        (">Email us</a>", ">Écrivez-nous</a>"),
        ("Is the check-up really free?", "Le check-up est-il vraiment gratuit ?"),
        ("Yes. You answer a few questions and get a first read on where AI could help. There's no obligation to buy anything afterwards.",
         "Oui. Vous répondez à quelques questions et recevez un premier avis sur ce que l\u2019IA pourrait vous apporter. Aucune obligation d\u2019acheter quoi que ce soit ensuite."),
        ("Do we need technical staff to work with you?", "Faut-il du personnel technique pour travailler avec vous ?"),
        ("No. We work with owners, managers and the people who do the day-to-day work. Our job is to translate between your business and the technology.",
         "Non. Nous travaillons avec les dirigeants, les managers et les personnes qui font le travail au quotidien. Notre rôle est de faire le lien entre votre activité et la technologie."),
        ("What if AI isn't a good fit for us?", "Et si l\u2019IA ne nous convient pas ?"),
        ('Then we\'ll tell you. A clear "not yet", with the reasons and what would change that, is a useful result on its own.',
         "Nous vous le dirons. Un « pas encore » clair, avec les raisons et ce qui pourrait changer la donne, est déjà un résultat utile."),
        ("What happens after the check-up?", "Que se passe-t-il après le check-up ?"),
        ('You decide. Many owners act on the quick wins themselves. If you want to go further, we talk it through on a free discovery call, including whether the <a href="audit.html" class="lnk text-teal-deep">AI Opportunity Audit</a> is right for you.',
         'C\u2019est vous qui décidez. Beaucoup de dirigeants appliquent eux-mêmes les gains rapides. Si vous voulez aller plus loin, nous en discutons lors d\u2019un appel découverte gratuit, y compris pour savoir si l\u2019<a href="audit.html" class="lnk text-teal-deep">Audit d\u2019opportunités IA</a> vous convient.'),
        ("What happens to our data?", "Que deviennent nos données ?"),
        ("We treat it as confidential and only use what the assessment needs. Data protection is part of every recommendation.",
         "Nous les traitons de façon confidentielle et n\u2019utilisons que ce dont l\u2019évaluation a besoin. La protection des données fait partie de chaque recommandation."),
        ("Start with the free AI check&#8209;up", "Commencez par le check&#8209;up IA gratuit"),
        ("Answer a few questions about your business. We'll reply with a first read on where AI could help, whether or not we end up working together.",
         "Répondez à quelques questions sur votre entreprise. Nous vous répondrons avec un premier avis sur ce que l\u2019IA pourrait vous apporter, que nous travaillions ensemble ou non."),
        ("Start the free check-up", "Commencer le check-up gratuit"),
        ("Book a free 20&#8209;minute call", "Réserver un appel gratuit de 20&nbsp;minutes"),
        (">Free check-up</a>", ">Check-up gratuit</a>"),
        # --- Websites section ---
        (">Websites</a>", ">Sites web</a>"),
        ("A website that brings you customers", "Un site qui vous amène des clients"),
        ("Many small businesses still run on an Instagram page or a site nobody updates. We build a clear, fast site that shows what you do, your prices, and how to book, so new customers can say yes without calling you first.",
         "Beaucoup de petites entreprises tournent encore avec une page Instagram ou un site que personne ne met à jour. Nous créons un site clair et rapide qui montre ce que vous faites, vos prix et comment réserver, pour que vos nouveaux clients puissent dire oui sans devoir vous appeler d’abord."),
        (">Live in 7 to 10 days</h3>", ">En ligne en 7 à 10 jours</h3>"),
        ("You send us your content and photos. We handle the rest.", "Vous nous envoyez vos textes et vos photos. Nous nous occupons du reste."),
        (">Made for phones first</h3>", ">Pensé d’abord pour le mobile</h3>"),
        ("Most of your visitors arrive from a phone, so we design for it.", "La plupart de vos visiteurs arrivent depuis un téléphone, alors nous concevons pour lui."),
        (">In your customers' languages</h3>", ">Dans les langues de vos clients</h3>"),
        ("English, French, Portuguese, or whatever your customers speak.", "Français, anglais, portugais, ou toute langue que parlent vos clients."),
        (">Room for AI when it helps</h3>", ">De la place pour l’IA quand elle aide</h3>"),
        ("Add a booking assistant, a quote form or automatic reminders when you're ready.", "Ajoutez un assistant de réservation, un formulaire de devis ou des rappels automatiques quand vous êtes prêt."),
        (">Website design</p>", ">Création de site web</p>"),
        ('<span class="text-slate">From</span> <span class="price text-[2.5rem]">€300</span>',
         '<span class="text-slate">À partir de</span> <span class="price text-[2.5rem]">300&nbsp;€</span>'),
        ("For a one-page site. You get a fixed quote after a free 20-minute call, before any work starts. Hosting and updates are available as a monthly plan.",
         "Pour un site d’une page. Vous recevez un devis ferme après un appel gratuit de 20 minutes, avant tout travail. L’hébergement et les mises à jour sont disponibles en forfait mensuel."),
        (">See our work</a>", ">Voir nos réalisations</a>"),
        # --- Our work section ---
        (">Our work</a>", ">Nos réalisations</a>"),
        (">Our work</h2>", ">Nos réalisations</h2>"),
        ("A recent project, live today. Click through and try it on your phone.",
         "Un projet récent, en ligne aujourd’hui. Cliquez et essayez-le sur votre téléphone."),
        ('aria-label="Visit the Casa Kreyol website (opens in a new tab)"', 'aria-label="Voir le site de Casa Kreyol (nouvel onglet)"'),
        ("alt=\"Casa Kreyol home page on a computer: 'The Caribbean on your plate', with a barbecue photo and a booking card\"",
         "alt=\"Page d’accueil de Casa Kreyol sur ordinateur : « The Caribbean on your plate », avec une photo de barbecue et une carte de réservation\""),
        (">Caribbean catering, Lisbon</p>", ">Traiteur caribéen, Lisbonne</p>"),
        (">Before</dt>", ">Avant</dt>"),
        ("No website. Customers found the business through Instagram and a poster.", "Pas de site web. Les clients découvraient l’entreprise via Instagram et une affiche."),
        (">What we built</dt>", ">Ce que nous avons créé</dt>"),
        ("A site in French, English and Portuguese with the menus and prices, the story, upcoming events and a booking request form.",
         "Un site en français, anglais et portugais avec les menus et les prix, l’histoire de la maison, les prochains événements et un formulaire de demande de réservation."),
        ('<span class="tag">Website</span><span class="tag">Booking requests</span><span class="tag">3 languages</span>',
         '<span class="tag">Site web</span><span class="tag">Demandes de réservation</span><span class="tag">3 langues</span>'),
        (">Visit the site</a>", ">Voir le site</a>"),
        # --- FAQ: website price ---
        ("How much does a website cost?", "Combien coûte un site web ?"),
        ("From €300 excl. VAT for a one-page site. The price depends on the number of pages, languages and features. You get a fixed quote after a free 20-minute call, before any work starts.",
         "À partir de 300&nbsp;€ HT pour un site d’une page. Le prix dépend du nombre de pages, de langues et de fonctionnalités. Vous recevez un devis ferme après un appel gratuit de 20 minutes, avant tout travail."),
        # --- Hero photo + floating card ---
        ('alt="A child\'s finger touching the fingertip of a white robotic hand"', 'alt="Le doigt d\'un enfant touche le bout du doigt d\'une main robotique blanche"'),
        ("Prefer to talk first?", "Envie d’en parler d’abord ?"),
        ("A free 20-minute call, in English or French.", "Un appel gratuit de 20 minutes, en français ou en anglais."),
        (">Pick a time</a>", ">Choisir un créneau</a>"),
        # --- Where AI fits section + stats ---
        ("See where AI usually helps a business like yours", "Voyez où l’IA aide le plus souvent une entreprise comme la vôtre"),
        ("Some tasks are a strong fit, some are worth testing, and some should stay human. Here is the usual picture, sector by sector.",
         "Certaines tâches s’y prêtent bien, d’autres méritent un test, et certaines doivent rester humaines. Voici le tableau habituel, secteur par secteur."),
        (">Business size</dt>", ">Taille d’entreprise</dt>"),
        (">Discovery call</dt>", ">Appel découverte</dt>"),
        (">Website delivery</dt>", ">Délai pour un site</dt>"),
        ("people: the size of businesses we work with", "personnes : la taille des entreprises avec lesquelles nous travaillons"),
        (">free discovery call</dd>", ">appel découverte gratuit</dd>"),
        ("days to get a new website live", "jours pour mettre un nouveau site en ligne"),
        # --- Price checklist ---
        ("Fixed price, agreed before we start</li>", "Prix ferme, convenu avant de commencer</li>"),
        ("Revisions until you approve it</li>", "Retouches jusqu’à votre validation</li>"),
        ("Live in 7 to 10 days</li>", "En ligne en 7 à 10 jours</li>"),
        # --- Promise ---
        ("No risk in finding out", "Aucun risque à vous renseigner"),
        ("Four commitments we make to every business, before you spend anything.", "Quatre engagements que nous prenons envers chaque entreprise, avant que vous ne dépensiez quoi que ce soit."),
        (">Free to start</h3>", ">Gratuit pour commencer</h3>"),
        ("The AI check-up and the 20-minute call cost nothing, and you're not committing to anything.", "Le check-up IA et l’appel de 20 minutes ne coûtent rien et ne vous engagent à rien."),
        (">A fixed price</h3>", ">Un prix ferme</h3>"),
        ("You approve a fixed quote before any work starts. No surprise extras on the invoice.", "Vous validez un devis ferme avant tout travail. Aucun supplément surprise sur la facture."),
        (">Revisions until you approve</h3>", ">Des retouches jusqu’à votre validation</h3>"),
        ("Your website goes live only when you're happy with it. We adjust it until you approve.", "Votre site n’est mis en ligne que lorsqu’il vous plaît. Nous l’ajustons jusqu’à votre validation."),
        ('>An honest "not yet"</h3>', ">Un « pas encore » honnête</h3>"),
        ("If AI isn't worth it for you today, we tell you, explain why, and don't sell you anything.", "Si l’IA n’en vaut pas la peine pour vous aujourd’hui, nous vous le disons, expliquons pourquoi, et ne vous vendons rien."),
        # --- FAQ objections ---
        ("We're a small business. Is AI really for us?", "Nous sommes une petite entreprise. L’IA, c’est vraiment pour nous ?"),
        ("Small teams feel every hour saved. We only work with businesses of 1 to 250 people, so our advice fits your size and budget. If it isn't worth it yet, we'll say so.",
         "Dans une petite équipe, chaque heure gagnée compte. Nous ne travaillons qu’avec des entreprises de 1 à 250 personnes, donc nos conseils sont adaptés à votre taille et à votre budget. Si cela n’en vaut pas encore la peine, nous vous le dirons."),
        ("How much of my time will this take?", "Combien de temps cela va-t-il me prendre ?"),
        ("The check-up takes a few minutes, and the discovery call 20 minutes. For a website, you send us your content and photos, and we handle the rest.",
         "Le check-up prend quelques minutes, et l’appel découverte 20 minutes. Pour un site, vous nous envoyez vos textes et vos photos, et nous nous occupons du reste."),
        ("What if I don't like the website?", "Et si le site ne me plaît pas ?"),
        ("It doesn't go live until you approve it. We adjust it until you're happy, and the price stays the one you agreed.",
         "Il n’est mis en ligne qu’une fois validé par vous. Nous l’ajustons jusqu’à ce qu’il vous plaise, et le prix reste celui convenu."),
        ('Our <a href="privacy.html" class="lnk text-teal-deep">privacy policy</a> lists what we collect, who handles it and how long we keep it.',
         'Notre <a href="privacy.html" class="lnk text-teal-deep">politique de confidentialité</a> détaille ce que nous collectons, qui le traite et combien de temps nous le conservons.'),
        # --- Audit price + website framing ---
        ("A custom price, fixed before any work starts.", "Un prix sur mesure, fixé avant tout travail."),
        ("We set it once your free check-up is done, so you only pay for what your business needs.", "Nous le fixons une fois votre check-up gratuit terminé, pour que vous ne payiez que ce dont votre entreprise a besoin."),
        (">A first step into AI</p>", ">Un premier pas vers l’IA</p>"),
        ("Your site is also the easiest place to start with AI: a booking assistant, a quote form or automatic reminders. To go further, the AI Opportunity Audit shows what else is worth doing.",
         "Votre site est aussi l’endroit le plus simple pour commencer avec l’IA : un assistant de réservation, un formulaire de devis ou des rappels automatiques. Pour aller plus loin, l’Audit d’opportunités IA montre ce qui vaut la peine d’être fait ensuite."),
        ("Most audits for small businesses: €1,500 to 3,000&nbsp;excl.&nbsp;VAT.", "La plupart des audits pour petites entreprises : 1&nbsp;500 à 3&nbsp;000&nbsp;€&nbsp;HT."),
        ('<span class="text-sm text-slate">excl. VAT</span>', '<span class="text-sm text-slate">HT</span>'),
        # --- Sticky bar ---
        ("A first read on where AI could help your business.", "Un premier avis sur ce que l’IA pourrait apporter à votre entreprise."),
    ] + [FOOT[2:][0]] * 0, "index.html")
    t = t.replace(">Legal notice</a>", ">Mentions légales</a>").replace(">Privacy</a>", ">Confidentialité</a>")

    data_fr = '''const data = {
      services: [
        ["fit", "Propositions et rapports", "Rédiger des propositions me prend mes week-ends.", "Un premier jet structuré à partir de vos notes, prêt à être retouché."],
        ["fit", "Comptes rendus de réunion", "Les points d’action se perdent après les appels clients.", "Résumés et listes de tâches après chaque appel."],
        ["test", "Revue de documents", "Trouver la bonne clause prend des heures.", "Recherche rapide dans vos fichiers. C’est vous qui validez."],
        ["test", "Temps et facturation", "La moitié de nos heures n’est jamais facturée.", "Feuilles de temps pré-remplies à partir de votre agenda et de vos e-mails."],
        ["no", "Conseil aux clients", "Les clients paient pour mon jugement.", "Cela reste avec vous. L’IA ne doit pas conseiller en votre nom."],
      ],
      retail: [
        ["fit", "Questions clients", "Les cinq mêmes questions remplissent ma boîte mail.", "Brouillons de réponses sur les commandes, la livraison et les retours."],
        ["fit", "Fiches produits", "Référencer de nouveaux articles prend une éternité.", "Premiers textes rédigés à partir de vos fiches techniques."],
        ["test", "Gestion des stocks", "On est toujours en rupture sur nos best-sellers.", "Prévisions de ventes, dès que vous avez un an de données."],
        ["test", "Comptabilité", "Les tickets s’empilent jusqu’à l’appel du comptable.", "Tickets lus et dépenses classées pour vous."],
        ["no", "Service en magasin", "Les clients viennent pour nos conseils.", "Vos équipes font l’expérience. Gardez-la ainsi."],
      ],
      trades: [
        ["fit", "Devis", "J’écris mes devis sur la table de la cuisine, le soir.", "Devis construits à partir de vos notes de chantier et de vos photos."],
        ["fit", "Factures et relances", "Relancer les paiements est un deuxième métier.", "Relances automatiques, et paiements rapprochés des factures."],
        ["test", "Planning des chantiers", "Chaque lundi, le planning est un casse-tête.", "Itinéraires et plannings d’équipe suggérés pour la semaine."],
        ["test", "Paperasse de sécurité", "Les évaluations de risques ralentissent chaque nouveau chantier.", "Formulaires pré-remplis, à vérifier et à signer."],
        ["no", "Le travail sur le chantier", "Le travail lui-même demande des mains expertes.", "Pas de raccourci ici, et c’est très bien."],
      ],
      solo: [
        ["fit", "E-mails et administratif", "Ma boîte mail dicte ma journée.", "Brouillons de réponses, et les messages qui ont besoin de vous remontés en tête."],
        ["fit", "Publications sur les réseaux", "Je sais que je devrais publier, mais je n’ai jamais le temps.", "Un mois d’idées et de brouillons de publications, dans votre voix."],
        ["test", "Facturation et comptabilité", "Je fais la compta le dimanche soir.", "Tickets lus et factures préparées, à vous de vérifier."],
        ["test", "Propositions et devis", "Chaque proposition commence sur une page blanche.", "Premiers jets à partir de vos notes et de vos réalisations passées."],
        ["no", "Votre relation client", "Les clients achètent chez moi, pas chez un système.", "Gardez ça personnel. C’est votre atout."],
      ],
      hospitality: [
        ["fit", "Réservations et demandes", "Le téléphone sonne pendant le coup de feu du dîner.", "Réponses aux questions courantes à toute heure."],
        ["fit", "Réponses aux avis", "On ne trouve jamais le temps de répondre aux avis.", "Réponses rédigées dans votre voix."],
        ["test", "Planning du personnel", "On manque de personnel pile quand ça déborde.", "Suggestions de plannings d’après les périodes de forte affluence passées."],
        ["test", "Approvisionnement", "On jette trop de nourriture.", "Suggestions de commandes qui réduisent le gaspillage."],
        ["no", "Accueillir les clients", "Les clients reviennent pour les gens.", "Gardez ça humain."],
      ],
    };
    const label = { fit: "Bien adapté", test: "À tester", no: "Pas encore" };'''
    t, n = re.subn(r"const data = \{.*?\n    \};\n    const label = \{[^\n]*\};", lambda m: data_fr, t, flags=re.S)
    if n != 1:
        errors.append("[index.html] JS data block not replaced")
    t = sub(t, [
        ("${lvl === 'no' ? 'Our view:' : 'With AI:'}", "${lvl === 'no' ? 'Notre avis :' : 'Avec l\u2019IA :'}"),
        ("<p class=\"mt-0.5 text-[0.95rem] leading-snug text-ink/75\">“${pain}”</p>", "<p class=\"mt-0.5 text-[0.95rem] leading-snug text-ink/75\">« ${pain} »</p>"),
    ], "index.html")
    return t

# ---------- AUDIT ----------
def build_audit(t):
    t = common(t, "audit.html")
    t = sub(t, [
        ("AI Opportunity Audit | Clarion AI", "Audit d\u2019opportunités IA | Clarion AI"),
        ("The AI Opportunity Audit from Clarion AI: in three weeks, know exactly where AI will save your business time and money. Plain language and vendor-neutral. Start with a free AI check-up.",
         "L\u2019Audit d\u2019opportunités IA de Clarion AI : en trois semaines, sachez précisément où l\u2019IA fera gagner du temps et de l\u2019argent à votre entreprise. Langage clair, indépendant des fournisseurs. Commencez par un check-up IA gratuit."),
        ('aria-label="Clarion AI home"', 'aria-label="Clarion AI, accueil"'),
        (">What you get</a>", ">Ce que vous obtenez</a>"),
        (">What you get</h2>", ">Ce que vous obtenez</h2>"),
        (">Get started</a>", ">Pour commencer</a>"),
        (">Questions</a>", ">Questions</a>"),
        (">The AI Opportunity Audit</p>", ">L\u2019Audit d\u2019opportunités IA</p>"),
        ("Know exactly where AI will save your business time, in three weeks.", "Sachez précisément où l\u2019IA vous fera gagner du temps, en trois semaines."),
        ("We map how your business really runs, find the tasks AI can take off your plate, give you a costed plan, and set up your first quick win with you. Plain language, and no vendor strings attached.",
         "Nous cartographions le fonctionnement réel de votre entreprise, repérons les tâches que l\u2019IA peut vous retirer, vous remettons un plan chiffré et mettons en place avec vous votre premier gain rapide. Un langage clair, sans aucune attache à un fournisseur."),
        ("Start with the free check-up", "Commencer par le check-up gratuit"),
        ("Start the free check-up", "Commencer le check-up gratuit"),
        (">Free check-up</a>", ">Check-up gratuit</a>"),
        ("A custom price, fixed before any work starts.", "Un prix sur mesure, fixé avant tout travail."),
        ("We set it once your free check-up is done, so you only pay for what your business needs.", "Nous le fixons une fois votre check-up gratuit terminé, pour que vous ne payiez que ce dont votre entreprise a besoin."),
        ("Most audits for small businesses: €1,500 to 3,000&nbsp;excl.&nbsp;VAT.", "La plupart des audits pour petites entreprises : 1&nbsp;500 à 3&nbsp;000&nbsp;€&nbsp;HT."),
        ("Start with a free check-up, then a free discovery call.","Commencez par un check-up gratuit, puis un appel découverte gratuit."),
        (">Audit summary</h2>", ">Synthèse de l\u2019audit</h2>"),
        ("Accounting firm, 35 people", "Cabinet comptable, 35 personnes"),
        (">Proposals and reports<", ">Propositions et rapports<"),
        ("~6 h saved / week", "~6 h gagnées / semaine"),
        (">Meeting notes<", ">Comptes rendus de réunion<"),
        ("~4 h saved / week", "~4 h gagnées / semaine"),
        (">Time and billing<", ">Suivi du temps et facturation<"),
        (">Document search<", ">Recherche documentaire<"),
        (">Test first<", ">À tester d\u2019abord<"),
        (">Client advice<", ">Conseil aux clients<"),
        (">Not yet<", ">Pas encore<"),
        ("Recommended first step", "Première étape recommandée"),
        ("Start with meeting notes. Low risk, and it works with tools the firm already pays for.",
         "Commencez par les comptes rendus de réunion. Peu de risque, et cela fonctionne avec des outils que le cabinet paie déjà."),
        ("Illustrative example. Your audit is built from your own processes.", "Exemple illustratif. Votre audit est construit à partir de vos propres processus."),
        ("If this sounds like your week, the audit is for you", "Si cela ressemble à votre semaine, l\u2019audit est fait pour vous"),
        ("Each pain point gets a concrete answer, specific to your business.", "Chaque difficulté reçoit une réponse concrète, propre à votre entreprise."),
        ("There&#39;s a fix", "Il y a une solution"),
        ("The audit gives you", "L\u2019audit vous apporte"),
        ("“Admin eats my evenings.”", "« L\u2019administratif mange mes soirées. »"),
        ("A ranked list of the admin tasks AI can take over, with the time each one saves.", "Une liste classée des tâches administratives que l\u2019IA peut reprendre, avec le temps gagné pour chacune."),
        ("“Everyone says use AI. I don't know where to start.”", "« Tout le monde dit d\u2019utiliser l\u2019IA. Je ne sais pas par où commencer. »"),
        ("A clear first step you can take next week, and the reasons behind it.", "Une première étape claire à franchir dès la semaine prochaine, et les raisons qui la justifient."),
        ("“We bought a tool. Nobody uses it.”", "« On a acheté un outil. Personne ne s\u2019en sert. »"),
        ("An honest review of the tools you already pay for: what to keep, change or cancel.", "Un examen honnête des outils que vous payez déjà : lesquels garder, changer ou résilier."),
        ("“I can't tell which vendor is honest.”", "« Je ne sais pas quel fournisseur est honnête. »"),
        ("We build it or recommend the best existing solution, whichever gets the result for less. You buy directly, and we take no commissions.",
         "Nous la construisons ou recommandons la meilleure solution existante, celle qui donne le résultat au meilleur coût. Vous achetez directement, et nous ne prenons aucune commission."),
        ("“My team worries AI will replace them.”", "« Mon équipe craint que l\u2019IA la remplace. »"),
        ("Recommendations built with you and your team, aimed at the work nobody wants to do.", "Des recommandations construites avec vous et votre équipe, ciblant le travail dont personne ne veut."),
        ("“I can't afford an expensive mistake.”", "« Je ne peux pas me permettre une erreur coûteuse. »"),
        ("The cost, risk and expected payback of every recommendation, before you spend anything.", "Le coût, le risque et le retour attendu de chaque recommandation, avant de dépenser quoi que ce soit."),
        ("What waiting costs", "Ce que coûte l\u2019attente"),
        ("Doing nothing feels free. It isn't.", "Ne rien faire semble gratuit. Ce n\u2019est pas le cas."),
        (">Hours</h3>", ">Du temps</h3>"),
        ("Repetitive work keeps eating your week, and your team's. Every week you put it off, those hours are gone.",
         "Le travail répétitif continue de dévorer votre semaine, et celle de votre équipe. Chaque semaine de report, ces heures sont perdues."),
        (">Money</h3>", ">De l\u2019argent</h3>"),
        ("Subscriptions that don't fit keep renewing, and the next tool gets bought on a hunch.", "Les abonnements inadaptés continuent de se renouveler, et le prochain outil s\u2019achète au flair."),
        (">Ground</h3>", ">Du terrain</h3>"),
        ("Competitors who start small now are learning what works. That head start grows every month.", "Les concurrents qui démarrent petit aujourd\u2019hui apprennent ce qui marche. Cette avance grandit chaque mois."),
        ("Finding out where you stand costs nothing. The free check-up takes a few minutes.", "Savoir où vous en êtes ne coûte rien. Le check-up gratuit prend quelques minutes."),
        ("Everything is written for owners and managers, and yours to keep.", "Tout est rédigé pour les dirigeants et les managers, et vous le conservez."),
        (">A map of your processes<", ">Une cartographie de vos processus<"),
        ("Each one rated strong fit, worth testing or not yet.", "Chacun noté : bien adapté, à tester ou pas encore."),
        (">Your top three opportunities<", ">Vos trois principales opportunités<"),
        ("With expected time or cost savings for each.", "Avec les gains de temps ou d\u2019argent attendus pour chacune."),
        (">The best solution for each opportunity<", ">La meilleure solution pour chaque opportunité<"),
        ("We build it, or recommend the best existing solution. Whichever gets the result for less.", "Nous la construisons, ou recommandons la meilleure solution existante. Celle qui donne le résultat au meilleur coût."),
        (">A 12-month plan with budgets<", ">Un plan sur 12 mois avec budgets<"),
        ("Starting with one step you can take next week.", "À commencer par une étape que vous pouvez franchir dès la semaine prochaine."),
        (">A written report and presentation<", ">Un rapport écrit et une présentation<"),
        ("We walk you and your team through every finding.", "Nous présentons chaque constat à vous et à votre équipe."),
        (">Your first quick win, up and running<", ">Votre premier gain rapide, opérationnel<"),
        ("In week three we put it in place with you, and show your team how to use it.", "En semaine trois, nous le mettons en place avec vous et montrons à votre équipe comment l\u2019utiliser."),
        ("How the three weeks run", "Le déroulé des trois semaines"),
        ("Week 1: Listen", "Semaine 1 : Écouter"),
        ("Interviews with you and the people who do the work. We review your tools and data.", "Entretiens avec vous et les personnes qui font le travail. Nous passons en revue vos outils et vos données."),
        ("Week 2: Rate", "Semaine 2 : Évaluer"),
        ("Every process is scored on impact, effort, risk and cost, and we decide whether to build it or recommend an existing solution.",
         "Chaque processus est noté sur l\u2019impact, l\u2019effort, le risque et le coût, et nous décidons de le construire ou de recommander une solution existante."),
        ("Week 3: Plan and implement", "Semaine 3 : Planifier et mettre en œuvre"),
        ("We present the report and roadmap to you and your team, then set up your first quick win together so you see results straight away.",
         "Nous présentons le rapport et la feuille de route à vous et à votre équipe, puis mettons en place ensemble votre premier gain rapide pour que vous voyiez des résultats tout de suite."),
        (">After week three<", ">Après la semaine trois<"),
        ("Want help with the rest of your roadmap? We build what you need, or recommend the best existing solution, which you buy directly from the provider. Either way, we choose the option that gets the result for less.",
         "Besoin d\u2019aide pour le reste de votre feuille de route ? Nous construisons ce dont vous avez besoin, ou recommandons la meilleure solution existante, que vous achetez directement auprès du fournisseur. Dans les deux cas, nous choisissons l\u2019option qui donne le résultat au meilleur coût."),
        ("How to get started", "Comment démarrer"),
        ("It starts with two free steps, and there's no commitment until you're sure the audit is right for you.",
         "Tout commence par deux étapes gratuites, sans engagement tant que vous n\u2019êtes pas sûr que l\u2019audit vous convient."),
        ("Our promise:", "Notre promesse :"),
        ("if AI isn't worth it for you yet, we'll tell you, and explain what would need to change.", "si l\u2019IA n\u2019en vaut pas encore la peine pour vous, nous vous le dirons et expliquerons ce qui devrait changer."),
        ("Answer a few questions about your business online. It takes a few minutes, and you get a first read on where AI could help.",
         "Répondez en ligne à quelques questions sur votre entreprise. Quelques minutes suffisent, et vous recevez un premier avis sur ce que l\u2019IA pourrait vous apporter."),
        (">Free discovery call<", ">Appel découverte gratuit<"),
        ("We talk through your results and your goals, and work out together whether the audit makes sense for you.",
         "Nous passons en revue vos résultats et vos objectifs, et déterminons ensemble si l\u2019audit a du sens pour vous."),
        (">Your audit begins<", ">Votre audit commence<"),
        ("If it's a fit, we agree the scope and timing, then start with week one.", "Si cela vous convient, nous convenons du périmètre et du calendrier, puis commençons par la semaine un."),
        ("Is it right for you?", "Est-ce fait pour vous ?"),
        ("A good fit if you", "C\u2019est fait pour vous si vous"),
        ("Run a business of 1 to 250 people, solo founders included", "Dirigez une entreprise de 1 à 250 personnes, indépendants compris"),
        ("Lose hours every week to repetitive admin", "Perdez des heures chaque semaine en tâches administratives répétitives"),
        ("Are open to changing how some work gets done", "Êtes ouvert à changer la façon dont certaines tâches sont réalisées"),
        ("Want an independent view before you spend", "Voulez un avis indépendant avant de dépenser"),
        ("Not the right fit if you", "Ce n\u2019est pas pour vous si vous"),
        ("Want a tool installed without anyone looking at how you work", "Voulez qu\u2019un outil soit installé sans que personne n\u2019examine votre façon de travailler"),
        ("Already have an in-house data team", "Avez déjà une équipe data en interne"),
        ("Are looking for someone to sell you a specific tool", "Cherchez quelqu\u2019un pour vous vendre un outil précis"),
        ("Questions about the audit", "Questions sur l\u2019audit"),
        ("Something else? ", "Une autre question ? "),
        (">Email us</a>", ">Écrivez-nous</a>"),
        ("How long does it take?", "Combien de temps cela prend-il ?"),
        ("Usually three weeks from kick-off. Very small businesses often need less time, larger ones a little more. We agree the timing upfront.",
         "En général trois semaines à partir du lancement. Les très petites entreprises ont souvent besoin de moins de temps, les plus grandes d\u2019un peu plus. Nous convenons du calendrier dès le départ."),
        ("How much of our time does it need?", "Combien de notre temps cela demande-t-il ?"),
        ("A few hours in total: a kick-off with you, short interviews with the people who do the work, and the final presentation.",
         "Quelques heures au total : un lancement avec vous, de courts entretiens avec les personnes qui font le travail, et la présentation finale."),
        ("Do you build or implement the AI?", "Construisez-vous ou déployez-vous l\u2019IA ?"),
        ("Yes. In week three we set up your first quick win with you and train your team to use it. After the audit, we can build the rest of your roadmap. For every step, we either build it or recommend the best existing solution, whichever gets the same result for less. If we recommend a tool, you buy it directly from the provider.",
         "Oui. En semaine trois, nous mettons en place votre premier gain rapide avec vous et formons votre équipe à l\u2019utiliser. Après l\u2019audit, nous pouvons construire le reste de votre feuille de route. À chaque étape, nous la construisons ou recommandons la meilleure solution existante, celle qui donne le même résultat au meilleur coût. Si nous recommandons un outil, vous l\u2019achetez directement auprès du fournisseur."),
        ("What if you find nothing worth doing?", "Et si vous ne trouvez rien qui vaille la peine ?"),
        ('Then you get a clear "not yet", with the reasons and what would need to change. That alone can save you from buying tools that don\'t fit.',
         "Vous obtenez alors un « pas encore » clair, avec les raisons et ce qui devrait changer. Cela peut à lui seul vous éviter d\u2019acheter des outils inadaptés."),
        ("What happens to our data?", "Que deviennent nos données ?"),
        ("We treat it as confidential, can work under NDA, and only use what the audit needs. Data protection is part of every recommendation.",
         "Nous les traitons de façon confidentielle, pouvons travailler sous NDA, et n\u2019utilisons que ce dont l\u2019audit a besoin. La protection des données fait partie de chaque recommandation."),
        ("Start with the free AI check&#8209;up", "Commencez par le check&#8209;up IA gratuit"),
        ("Answer a few questions about your business. You'll get a first read on where AI could help, and we'll invite you to a free discovery call.",
         "Répondez à quelques questions sur votre entreprise. Vous recevrez un premier avis sur ce que l\u2019IA pourrait vous apporter, et nous vous inviterons à un appel découverte gratuit."),
        ("Book a free 20&#8209;minute call", "Réserver un appel gratuit de 20&nbsp;minutes"),
        (">Home</a>", ">Accueil</a>"),
        (">Legal notice</a>", ">Mentions légales</a>"),
        (">Privacy</a>", ">Confidentialité</a>"),
    ], "audit.html")
    # "See what's included" may use straight or curly apostrophe
    for a in ("See what's included", "See what&#39;s included", "See what’s included"):
        if a in t:
            t = t.replace(a, "Voir ce qui est inclus")
            break
    else:
        errors.append("[audit.html] See what's included not found")
    return t

# ---------- LEGAL ----------
def build_legal(t):
    t = common(t, "legal.html")
    t = sub(t, [
        ("Legal notice | Clarion AI", "Mentions légales | Clarion AI"),
        ("Legal notice for the Clarion AI website: publisher, contact details and hosting.", "Mentions légales du site Clarion AI : éditeur, coordonnées et hébergement."),
        ('aria-label="Clarion AI home"', 'aria-label="Clarion AI, accueil"'),
        ('>Legal notice</h1>', '>Mentions légales</h1>'),
        ("<h2>Publisher</h2>", "<h2>Éditeur</h2>"),
        ("<dt>Name</dt><dd>Yann Moreau, sole trader (empresário em nome individual), trading as Clarion AI</dd>",
         "<dt>Nom</dt><dd>Yann Moreau, entrepreneur individuel (empresário em nome individual), exerçant sous le nom Clarion AI</dd>"),
        ("<dt>Address</dt>", "<dt>Adresse</dt>"),
        ("<dt>Email</dt>", "<dt>E-mail</dt>"),
        ("<h2>Hosting</h2>", "<h2>Hébergement</h2>"),
        ("This website is hosted by Vercel Inc.", "Ce site est hébergé par Vercel Inc."),
        ("<h2>About the content</h2>", "<h2>À propos du contenu</h2>"),
        ("The information on this site is general. It is not a diagnosis of your business or professional advice. Where AI fits depends on your situation, which we look at in the free check-up and the AI Opportunity Audit.",
         "Les informations de ce site sont générales. Elles ne constituent ni un diagnostic de votre entreprise ni un conseil professionnel. La place de l\u2019IA dépend de votre situation, que nous examinons lors du check-up gratuit et de l\u2019Audit d\u2019opportunités IA."),
        ("<h2>Your data</h2>", "<h2>Vos données</h2>"),
        ('How we handle personal data is explained in our <a href="privacy.html">privacy policy</a>.',
         'La façon dont nous traitons les données personnelles est expliquée dans notre <a href="privacy.html">politique de confidentialité</a>.'),
        ("<h2>Applicable law</h2>", "<h2>Droit applicable</h2>"),
        ("This site and any services offered through it are governed by Portuguese law.", "Ce site et les services proposés par son intermédiaire sont régis par le droit portugais."),
    ] + FOOT, "legal.html")
    return t

# ---------- PRIVACY ----------
def build_privacy(t):
    t = common(t, "privacy.html")
    t = sub(t, [
        ("Privacy policy | Clarion AI", "Politique de confidentialité | Clarion AI"),
        ("How Clarion AI collects, uses and protects your personal data, in plain language.", "Comment Clarion AI collecte, utilise et protège vos données personnelles, en langage clair."),
        ('aria-label="Clarion AI home"', 'aria-label="Clarion AI, accueil"'),
        (">Privacy policy</h1>", ">Politique de confidentialité</h1>"),
        ("Last updated: 17 November 2026", "Dernière mise à jour : 17 novembre 2026"),
        ("<h2>Who is responsible for your data</h2>", "<h2>Qui est responsable de vos données</h2>"),
        ("Yann Moreau, trading as Clarion AI. NIF 259042145.", "Yann Moreau, exerçant sous le nom Clarion AI. NIF 259042145."),
        ("Email: <a", "E-mail : <a"),
        ("<h2>What we collect</h2>", "<h2>Ce que nous collectons</h2>"),
        ("Check-up IA gratuit form: your name, email, business type and size, and your answers about how your business works.",
         "Formulaire du check-up IA gratuit : votre nom, votre e-mail, le type et la taille de votre entreprise, et vos réponses sur le fonctionnement de votre activité."),
        ("Discovery call booking: your name, email and the time of the call.", "Réservation de l\u2019appel découverte : votre nom, votre e-mail et l\u2019horaire de l\u2019appel."),
        ("Emails you send us.", "Les e-mails que vous nous envoyez."),
        ("<h2>Why we use it, and our legal basis</h2>", "<h2>Pourquoi nous les utilisons, et notre base légale</h2>"),
        ("To send you your check-up summary and answer your questions. This is the service you asked for (GDPR art. 6(1)(b)).",
         "Pour vous envoyer le résumé de votre check-up et répondre à vos questions. C\u2019est le service que vous avez demandé (RGPD, art. 6, 1, b)."),
        ("To contact you about a call or an offer you asked about. We do this with your consent (art. 6(1)(a)), and you can withdraw it at any time.",
         "Pour vous contacter au sujet d\u2019un appel ou d\u2019une offre dont vous avez demandé des nouvelles. Nous le faisons avec votre consentement (art. 6, 1, a), que vous pouvez retirer à tout moment."),
        ("To meet legal and tax duties if you become a client (art. 6(1)(c)).", "Pour respecter nos obligations légales et fiscales si vous devenez client (art. 6, 1, c)."),
        ("We do not sell your data and we do not use it for anything else.", "Nous ne vendons pas vos données et nous ne les utilisons à aucune autre fin."),
        ("<h2>Who handles it for us</h2>", "<h2>Qui les traite pour nous</h2>"),
        ("We use these providers to run the service: Tally (check-up form), Google (email, documents and spreadsheets), Calendly (call bookings), Anthropic (the Claude AI assistant) and Vercel (website hosting). Where a provider is outside the European Union, the transfer relies on safeguards such as the EU standard contractual clauses or the EU-US Data Privacy Framework.",
         "Nous faisons appel à ces prestataires pour faire fonctionner le service : Tally (formulaire du check-up), Google (e-mail, documents et feuilles de calcul), Calendly (réservation des appels), Anthropic (l\u2019assistant IA Claude) et Vercel (hébergement du site). Lorsqu\u2019un prestataire est situé hors de l\u2019Union européenne, le transfert repose sur des garanties telles que les clauses contractuelles types de l\u2019UE ou le cadre de protection des données UE-États-Unis."),
        ("We use AI tools to help analyse your answers and draft your check-up summary. We review every summary before we send it, and we do not make decisions about you by automated means alone.",
         "Nous utilisons des outils d\u2019IA pour aider à analyser vos réponses et rédiger le résumé de votre check-up. Nous relisons chaque résumé avant de l\u2019envoyer, et nous ne prenons aucune décision vous concernant par des moyens exclusivement automatisés."),
        ("<h2>How long we keep it</h2>", "<h2>Combien de temps nous les conservons</h2>"),
        ("Check-up answers and emails: up to 12 months after our last contact, unless you become a client.", "Réponses au check-up et e-mails : jusqu\u2019à 12 mois après notre dernier contact, sauf si vous devenez client."),
        ("Client records and invoices: for as long as Portuguese law requires.", "Dossiers clients et factures : aussi longtemps que le droit portugais l\u2019exige."),
        ("<h2>Your rights</h2>", "<h2>Vos droits</h2>"),
        ('You can ask to see, correct, delete, restrict or move your data, or object to how we use it. Email <a href="mailto:ai.clarion.consult@gmail.com">ai.clarion.consult@gmail.com</a> and we will reply within 30 days. You can also complain to the Portuguese data protection authority, the <a href="https://www.cnpd.pt" target="_blank" rel="noopener">CNPD</a>.',
         'Vous pouvez demander à consulter, corriger, supprimer, limiter ou transférer vos données, ou vous opposer à leur utilisation. Écrivez à <a href="mailto:ai.clarion.consult@gmail.com">ai.clarion.consult@gmail.com</a> et nous répondrons sous 30 jours. Vous pouvez aussi déposer une plainte auprès de l\u2019autorité portugaise de protection des données, la <a href="https://www.cnpd.pt" target="_blank" rel="noopener">CNPD</a>.'),
        ("<h2>Cookies</h2>", "<h2>Cookies</h2>"),
        ("This site does not use analytics or advertising cookies. If that changes, we will update this page and ask for your consent first.",
         "Ce site n\u2019utilise ni cookies de mesure d\u2019audience ni cookies publicitaires. Si cela change, nous mettrons cette page à jour et demanderons d\u2019abord votre consentement."),
    ] + FOOT, "privacy.html")
    return t

# ---------- THANKS ----------
def build_thanks(t):
    t = common(t, "thanks.html")
    t = sub(t, [
        ("Thank you | Clarion AI", "Merci | Clarion AI"),
        ("Your check-up answers have been received.", "Vos réponses au check-up ont bien été reçues."),
        ('aria-label="Clarion AI home"', 'aria-label="Clarion AI, accueil"'),
        ("Thank you, we have your answers.", "Merci, nous avons bien reçu vos réponses."),
        ("We will review them and email you a first read on where AI could help your business. If nothing arrives, check your spam folder or email us.",
         "Nous les analysons et vous envoyons par e-mail un premier avis sur ce que l’IA pourrait apporter à votre entreprise. Si rien n’arrive, vérifiez vos courriers indésirables ou écrivez-nous."),
        ("Want to talk it through sooner? Pick a time that suits you in the calendar.", "Envie d’en parler plus vite ? Choisissez un créneau qui vous convient dans le calendrier."),
        ("Book a free 20&#8209;minute call", "Réserver un appel gratuit de 20&nbsp;minutes"),
        (">Back to the home page<", ">Retour à l’accueil<"),
    ] + FOOT, "thanks.html")
    return t

def pristine(text, page):
    """Strip the EN->FR switch and hreflang links so FR is built from the plain English page."""
    btn = f'<a href="{TALLY_EN}" target="_blank" rel="noopener" class="btn btn-cta !py-3 !px-5 text-sm">Free AI check-up</a>'
    sw = (f'<div class="flex items-center gap-4"><a href="fr/{page}" hreflang="fr" lang="fr" class="lnk text-sm" '
          f'aria-label="Version française">FR</a>{btn}</div>')
    text = text.replace(sw, btn)
    NL = chr(10)
    alt = ('<link rel="alternate" hreflang="en" href="%s/%s" />' % (BASE, page) + NL
           + '  <link rel="alternate" hreflang="fr" href="%s/fr/%s" />' % (BASE, page) + NL
           + '  <link rel="alternate" hreflang="x-default" href="%s/%s" />' % (BASE, page) + NL)
    text = text.replace('  ' + alt, '')
    return text

BUILDERS = {"index.html": build_index, "audit.html": build_audit, "legal.html": build_legal, "privacy.html": build_privacy, "thanks.html": build_thanks}

for page, fn in BUILDERS.items():
    with io.open(os.path.join(SRC, page), encoding="utf-8") as f:
        text = f.read()
    text = pristine(text, page)
    out = fn(text)
    with io.open(os.path.join(OUT, page), "w", encoding="utf-8", newline="\n") as f:
        f.write(out)

# ---------- English pages: add switch + hreflang (idempotent) ----------
for page in BUILDERS:
    p = os.path.join(SRC, page)
    with io.open(p, encoding="utf-8") as f:
        text = f.read()
    if 'hreflang="fr"' in text:
        continue
    btn = f'<a href="{TALLY_EN}" target="_blank" rel="noopener" class="btn btn-cta !py-3 !px-5 text-sm">Free AI check-up</a>'
    if btn not in text:
        errors.append(f"[EN {page}] nav button not found")
        continue
    sw = (f'<div class="flex items-center gap-4"><a href="fr/{page}" hreflang="fr" lang="fr" class="lnk text-sm" '
          f'aria-label="Version française">FR</a>{btn}</div>')
    text = text.replace(btn, sw, 1)
    alt = (f'<link rel="alternate" hreflang="en" href="{BASE}/{page}" />\n'
           f'  <link rel="alternate" hreflang="fr" href="{BASE}/fr/{page}" />\n'
           f'  <link rel="alternate" hreflang="x-default" href="{BASE}/{page}" />\n')
    text = text.replace('  <link rel="icon"', '  ' + alt + '  <link rel="icon"', 1)
    with io.open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

print("\n".join(errors) if errors else "OK, no errors")
