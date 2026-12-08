"""Generate the service pages in services/ from the SERVICES data below.

Run:  python build.py
Edit the text in SERVICES, then run again. The homepage (index.html) is edited by hand.
"""
import hashlib
import html
import json
import re
from pathlib import Path

from sketches import sketch

SITE = "https://windfall-ctrl.github.io"
ROOT = Path(__file__).parent
OUT = ROOT / "services"


def _ver(rel):
    """Short content hash, added as ?v= so browsers fetch the new file after every change."""
    return hashlib.md5((ROOT / rel).read_bytes()).hexdigest()[:8]


CSS_V, JS_V = _ver("css/site.css"), _ver("js/site.js")

ICONS = {
    "cart": '<path d="M3 4h2l2.4 11.2a2 2 0 0 0 2 1.6h7.7a2 2 0 0 0 2-1.5L21 8H6"/><circle cx="10" cy="20" r="1"/><circle cx="17" cy="20" r="1"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "screen": '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 9h18M8 21h8"/>',
    "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M9 11h.01M12 11h.01M15 11h.01"/>',
    "whatsapp": '<path d="M4 20l1.3-3.9A8 8 0 1 1 8 18.8L4 20z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 1a3.5 3.5 0 0 1-2-2l1-1-1-2L9 9.5z"/>',
    "funnel": '<path d="M3 4h18l-7 8.5V19l-4 2v-8.5L3 4z"/>',
    "phone": '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18h2"/>',
    "pen": '<path d="M4 20h4L19 9a2.8 2.8 0 0 0-4-4L4 16v4z"/><path d="m13.5 6.5 4 4"/>',
    "wp": '<circle cx="12" cy="12" r="9"/><path d="M6.5 8.5l3 8 2.5-6 2.5 6 3-8"/>',
    "wrench": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4 2.6-2.6z"/>',
}

SERVICES = [
    {
        "slug": "ecommerce-website-development",
        "name": "E-commerce websites",
        "short": "e-commerce website",
        "option": "E-commerce website",
        "icon": "cart",
        "title": "E-commerce Website Development | Shopify & WooCommerce Stores | Windfall",
        "desc": "Fast, mobile-first online stores on Shopify, WooCommerce or custom code, with payments, shipping and WhatsApp order updates set up from day one.",
        "eyebrow": "E-commerce website development",
        "h1": "Online stores built to <em>sell</em>, not just look good.",
        "lede": "We design and build fast, mobile-first stores with payments, shipping, inventory and WhatsApp order updates ready on launch day, so you can start taking orders straight away.",
        "tags": ["Shopify", "WooCommerce", "Custom builds", "Payment gateways", "WhatsApp orders"],
        "included": [
            ("Custom store design", "A store that looks like your brand, not a template, and makes the buy button impossible to miss."),
            ("Payments & shipping", "UPI, cards, wallets and cash on delivery, plus shipping rates and courier integrations."),
            ("Product setup", "Product pages, variants, collections and filters, with your catalogue uploaded and organised."),
            ("Speed & mobile first", "Compressed images, clean code and a checkout that works smoothly on any phone."),
            ("SEO-ready structure", "Clean URLs, product schema, sitemaps and meta tags so Google can find every product."),
            ("Admin training", "A walkthrough of your dashboard so your team can add products and manage orders without us."),
        ],
        "for_who": [
            "D2C brands launching their first online store",
            "Retail shops that want to sell beyond their city",
            "Businesses stuck on a slow or outdated store",
            "Sellers who want to move off marketplaces and keep their margins",
        ],
        "outcome": ("A store that runs itself", "Orders come in, customers get automatic WhatsApp and email updates, and stock syncs, so you spend time growing rather than updating spreadsheets."),
        "steps": [
            ("Discovery", "We learn your products, customers and margins, and agree the platform and features."),
            ("Design", "You see the homepage, product and checkout designs and approve them before we build."),
            ("Build & load", "We develop the store, set up payments and shipping, and upload your catalogue."),
            ("Launch & handover", "We test every order flow, go live, and train your team on the dashboard."),
        ],
        "faqs": [
            ("Shopify or WooCommerce, which is better for me?", "Shopify is quicker to run and great if you want everything managed in one place. WooCommerce gives more control and lower monthly costs if you are comfortable with WordPress. We'll recommend one after hearing your plans."),
            ("Can you move my existing store to a new platform?", "Yes. We migrate products, customers and order history, and set up redirects so you keep your Google rankings."),
            ("Do you set up payment gateways like Razorpay or Stripe?", "Yes. We set up and test the payment gateways you need, including UPI and cash on delivery."),
            ("How long does a store take?", "Most stores launch in 2–4 weeks depending on the number of products and custom features."),
        ],
        "related": ["seo", "whatsapp-automation", "website-maintenance"],
    },
    {
        "slug": "wordpress-website-design",
        "name": "WordPress websites",
        "short": "WordPress design",
        "option": "WordPress website",
        "icon": "wp",
        "title": "WordPress Website Design | Fast Sites You Can Edit Yourself | Windfall",
        "desc": "Custom WordPress websites that load fast, rank on Google and are easy to edit yourself. Light builds, few plugins, copy and SEO included, plus training at handover.",
        "eyebrow": "WordPress website design",
        "h1": "A WordPress site you can <em>run yourself.</em>",
        "lede": "We design and build clean, fast WordPress websites with only the plugins you need, SEO set up before launch and a dashboard simple enough that you can change text, photos and prices without calling a developer.",
        "tags": ["Custom design", "Light build", "Easy editing", "SEO ready", "Migrations"],
        "included": [
            ("Designed for your brand", "A layout made for your business, not a stock theme you'll spot on three competitor sites."),
            ("Light, stable build", "Clean code and only the plugins that earn their place, so updates don't break the site."),
            ("Fast on every phone", "Designed for mobile first, with compressed images and caching so pages open quickly."),
            ("SEO set up at launch", "Titles, headings, meta descriptions, schema and a sitemap configured, not just a plugin installed."),
            ("Copy that sells", "We write or polish every page so visitors understand what you do and how to reach you."),
            ("Training at handover", "A short walkthrough, plus a simple guide, so you can update pages and posts on your own."),
        ],
        "for_who": [
            "Businesses that want to edit their own website",
            "Owners stuck with a slow or confusing WordPress site",
            "Clinics, consultants, schools and local services",
            "Anyone moving from Wix, Blogger or an old custom site",
        ],
        "outcome": ("A site you're in charge of", "Your website loads fast, shows up on Google and stays stable through updates. When something needs changing, you can do it in minutes, and we're a message away if you'd rather not."),
        "steps": [
            ("Plan", "We learn your business and customers, then agree the pages, content and features."),
            ("Design", "You see and approve the key page designs before any building starts."),
            ("Build & write", "We build the site on WordPress, add your content and set up SEO and speed."),
            ("Launch & train", "We test on phones and browsers, go live and show you how to manage it."),
        ],
        "faqs": [
            ("Is WordPress right for my business?", "For most service businesses, blogs and small stores, yes. You own the site, you can edit it yourself and it's strong for SEO. If something else suits you better, such as Shopify for a big catalogue, we'll say so."),
            ("Will I be able to update it myself?", "Yes. We keep the dashboard simple and train you at handover, so changing text, photos, prices or blog posts takes minutes."),
            ("How long does a WordPress site take?", "Most sites go live in 2–3 weeks, depending on the number of pages and how quickly content is ready."),
            ("Will my site be fast?", "Yes. We avoid heavy page builders and extra plugins, compress images and set up caching, then test speed before launch."),
            ("Can you move my current site to WordPress?", "Yes. We move your pages, posts and images and set up redirects so you keep your Google rankings."),
            ("Who looks after it after launch?", "You can manage it yourself, or add our website maintenance plan for updates, backups and security every month."),
        ],
        "problems": [
            "The site is slow and scores red on every speed test.",
            "There are so many plugins that every update breaks something.",
            "I was told I could edit it myself, but the dashboard makes no sense.",
            "Our theme looks exactly like three of our competitors' sites.",
        ],
        "paths": [
            ("Your first WordPress site", "We handle domain, hosting, design, copy and SEO, then hand over a site you understand and can update.", "Plan my new site"),
            ("Fixing a WordPress site that isn't working", "Slow, hard to edit or not bringing in enquiries? We review it, then speed it up or rebuild it properly.", "Get a free site review"),
        ],
        "related": ["website-maintenance", "seo", "content-writing"],
    },
    {
        "slug": "seo",
        "name": "SEO",
        "short": "SEO",
        "option": "SEO / Local SEO",
        "icon": "search",
        "title": "SEO Services | Rank Higher on Google & Get More Customers | Windfall",
        "desc": "Technical SEO, keyword strategy and content that moves your website up Google and brings in visitors ready to buy. Clear monthly reports, no jargon.",
        "eyebrow": "Search engine optimisation",
        "h1": "Get found by people who are ready to <em>buy.</em>",
        "lede": "We fix what's holding your site back on Google, target the searches your customers actually make, and write content that ranks, with monthly reports in plain English.",
        "tags": ["Technical SEO", "Keyword research", "On-page", "Content", "Link building"],
        "included": [
            ("SEO audit", "A full review of speed, indexing, structure and content, with a prioritised fix list."),
            ("Keyword strategy", "We find the searches that bring buyers, not just traffic, and map them to pages."),
            ("On-page optimisation", "Titles, headings, internal links and schema tuned on every important page."),
            ("Technical fixes", "Site speed, Core Web Vitals, broken links, redirects and crawl errors sorted."),
            ("Content that ranks", "Blog posts and landing pages written around real questions your customers ask."),
            ("Monthly reporting", "Rankings, traffic and leads in a simple report, with what we did and what's next."),
        ],
        "for_who": [
            "Businesses with a website that gets almost no Google traffic",
            "E-commerce stores that want more organic sales",
            "Service businesses competing in a crowded market",
            "Anyone tired of paying for every click with ads",
        ],
        "outcome": ("Traffic that compounds", "Unlike ads, good rankings keep bringing visitors month after month. Each page we improve becomes a long-term source of enquiries."),
        "steps": [
            ("Audit", "We review your site and competitors and show you exactly where you stand."),
            ("Strategy", "We pick target keywords and agree a 3–6 month plan with clear priorities."),
            ("Optimise & create", "We fix technical issues, improve pages and publish new content every month."),
            ("Report & refine", "Monthly reports show progress, and we double down on what's working."),
        ],
        "faqs": [
            ("How long does SEO take to work?", "Quick technical wins can show within weeks. Ranking for competitive keywords usually takes 3–6 months of steady work."),
            ("Can you guarantee first place on Google?", "No honest agency can, because Google controls the rankings. We can promise a clear plan, real work every month and transparent reporting."),
            ("Do I need to write the content?", "No. Our writers handle it, and you approve anything before it goes live."),
            ("Will you work on my existing website?", "Yes. SEO works on whatever platform you use, including WordPress, Shopify, Wix and custom sites."),
        ],
        "related": ["local-seo", "content-writing", "lead-generation"],
    },
    {
        "slug": "local-seo",
        "name": "Local SEO",
        "short": "local SEO",
        "option": "SEO / Local SEO",
        "icon": "pin",
        "title": "Local SEO Services | Rank on Google Maps & Near Me Searches | Windfall",
        "desc": "Show up first on Google Maps and 'near me' searches. Google Business Profile optimisation, local citations, reviews and location pages for local businesses.",
        "eyebrow": "Local SEO & Google Maps",
        "h1": "Be the first name locals see on <em>Google Maps.</em>",
        "lede": "When someone nearby searches for what you offer, you should be in the top three. We optimise your Google Business Profile, build local listings and help you earn more reviews.",
        "tags": ["Google Business Profile", "Maps ranking", "Reviews", "Citations", "Location pages"],
        "included": [
            ("Google Business Profile", "Complete setup and optimisation: categories, services, photos, hours and posts."),
            ("Maps ranking", "Local signals and consistent business details so you climb the Maps results."),
            ("Review growth", "Simple WhatsApp and QR flows that make it easy for happy customers to leave reviews."),
            ("Local citations", "Your business listed accurately on the directories Google trusts."),
            ("Location pages", "Dedicated pages for each area or branch you serve, built to rank locally."),
            ("Call & direction tracking", "See how many calls, direction requests and visits come from Google each month."),
        ],
        "for_who": [
            "Clinics, salons, gyms and restaurants",
            "Home services like plumbers, electricians and cleaners",
            "Shops and showrooms that rely on walk-ins",
            "Businesses with several branches across a city",
        ],
        "outcome": ("More calls from nearby customers", "Local searchers are ready to act. Showing up in the Maps top three means more calls, more direction requests and more people walking through your door."),
        "steps": [
            ("Local audit", "We check your profile, reviews and listings against your top local competitors."),
            ("Fix & optimise", "We clean up your business details everywhere and fully optimise your profile."),
            ("Grow reviews", "We set up review requests that fit into how you already serve customers."),
            ("Post & report", "Regular profile posts plus monthly reports on calls, visits and rankings."),
        ],
        "faqs": [
            ("What's the difference between SEO and local SEO?", "SEO helps you rank across Google. Local SEO focuses on Maps and 'near me' searches in the areas you serve, which matters most for businesses that serve customers in person."),
            ("I don't have a Google Business Profile yet. Can you set it up?", "Yes. We create and verify it, then optimise it fully."),
            ("Can you remove bad reviews?", "We can't delete genuine reviews, but we help you reply professionally and earn more positive ones so they carry more weight."),
            ("Does local SEO work for multiple locations?", "Yes. Each branch gets its own optimised profile and location page."),
        ],
        "related": ["seo", "lead-generation", "whatsapp-automation"],
    },
    {
        "slug": "ui-design",
        "name": "UI design",
        "short": "UI design",
        "option": "UI design",
        "icon": "screen",
        "title": "UI/UX Design Services | Website & App Interface Design | Windfall",
        "desc": "Clean, on-brand interfaces for websites and apps. Wireframes, clickable prototypes and design systems in Figma, designed so visitors know exactly where to click.",
        "eyebrow": "UI & UX design",
        "h1": "Interfaces that feel <em>effortless</em> to use.",
        "lede": "Good design isn't decoration. It's how quickly a visitor understands what you do and takes the next step. We design websites and apps that are clear, on-brand and easy to build.",
        "tags": ["Figma", "Wireframes", "Prototypes", "Design systems", "Mobile-first"],
        "included": [
            ("User flows & wireframes", "We map how people move through your site or app before any pixels are styled."),
            ("Visual design", "Polished screens in your brand colours, type and tone, for desktop and mobile."),
            ("Clickable prototypes", "Try the experience before it's built, and share it with your team or investors."),
            ("Design systems", "Reusable components and rules so every new page stays consistent."),
            ("Redesigns", "A fresh, modern look for your existing site or app, without losing what works."),
            ("Developer handoff", "Organised Figma files with specs, so any developer can build it accurately."),
        ],
        "for_who": [
            "Startups designing a new product or app",
            "Businesses whose website looks dated or confusing",
            "Teams that need a consistent design system",
            "Developers who need clean designs to build from",
        ],
        "outcome": ("Clarity that converts", "When people instantly understand what to do next, they do it. Clear design means more sign-ups, more enquiries and fewer support questions."),
        "steps": [
            ("Understand", "We learn your users, goals and brand, and review what you have today."),
            ("Wireframe", "Low-detail layouts to agree structure and flow quickly."),
            ("Design", "Full visual design for every key screen, refined with your feedback."),
            ("Prototype & hand off", "A clickable prototype and developer-ready Figma files."),
        ],
        "faqs": [
            ("What's the difference between UI and UX?", "UX is how the experience works: the flow, structure and ease of use. UI is how it looks: colours, type and components. We do both."),
            ("Can you also build what you design?", "Yes. Our development team can build it, or we can hand off clean files to your own developers."),
            ("Which tool do you design in?", "Figma. You get full access to the files."),
            ("Do you create logos and branding too?", "We can create simple logos and brand styles alongside UI work. Tell us what you need."),
        ],
        "related": ["ecommerce-website-development", "app-development", "content-writing"],
    },
    {
        "slug": "ai-chatbots",
        "name": "AI chatbots",
        "short": "AI chatbot",
        "option": "AI chatbot",
        "icon": "chat",
        "title": "AI Chatbot Development | Website, WhatsApp & Instagram Bots | Windfall",
        "desc": "AI chatbots that answer customer questions, qualify leads and book appointments 24/7 on your website, WhatsApp and Instagram, connected to your CRM.",
        "eyebrow": "AI chatbot development",
        "h1": "A sales assistant that never <em>sleeps.</em>",
        "lede": "Our AI chatbots answer customer questions, qualify leads and book appointments around the clock, trained on your business and handing over to your team when a human is needed.",
        "tags": ["Website chat", "WhatsApp", "Instagram DMs", "Lead qualification", "CRM sync"],
        "included": [
            ("Trained on your business", "The bot learns your services, prices, FAQs and policies, so its answers are accurate."),
            ("Lead qualification", "It asks the right questions and passes hot leads to your team with all the details."),
            ("Appointment booking", "Customers can book, reschedule or cancel without a single phone call."),
            ("Multi-channel", "One bot across your website, WhatsApp and Instagram DMs."),
            ("Human handover", "When a conversation needs a person, it hands off smoothly with full context."),
            ("CRM & sheets sync", "Every conversation and lead lands in your CRM, Google Sheets or inbox."),
        ],
        "for_who": [
            "Businesses that get the same questions all day",
            "Teams that lose leads arriving after hours",
            "Clinics, coaching centres and service businesses that book appointments",
            "E-commerce stores fielding order and delivery questions",
        ],
        "outcome": ("Every lead answered in seconds", "Faster replies win more customers. Your chatbot responds instantly at any hour, so no enquiry goes cold while your team is busy or offline."),
        "steps": [
            ("Map conversations", "We list the questions your customers ask and what a good answer looks like."),
            ("Train & build", "We set up the bot, train it on your content and connect your tools."),
            ("Test", "We test real scenarios together and tune answers until they're right."),
            ("Launch & improve", "We go live, review conversations and keep improving the bot."),
        ],
        "faqs": [
            ("Will the chatbot give wrong answers?", "We train it only on your approved information and set clear limits. If it isn't sure, it hands over to your team instead of guessing."),
            ("Can it speak Hindi or other languages?", "Yes. Modern AI chatbots handle Hindi, English, Hinglish and many regional languages."),
            ("Which platforms does it work on?", "Your website, WhatsApp and Instagram, all managed from one place."),
            ("Do I need technical knowledge to manage it?", "No. You'll get a simple dashboard to see conversations and update answers."),
        ],
        "related": ["whatsapp-automation", "lead-generation", "ecommerce-website-development"],
    },
    {
        "slug": "whatsapp-automation",
        "name": "WhatsApp automation",
        "short": "WhatsApp automation",
        "option": "WhatsApp automation",
        "icon": "whatsapp",
        "title": "WhatsApp Business API & Automation Services | Windfall",
        "desc": "Automate WhatsApp with the official Business API: instant replies, order updates, abandoned-cart reminders, broadcasts and lead capture connected to your website and CRM.",
        "eyebrow": "WhatsApp Business API automation",
        "h1": "Turn WhatsApp into your best <em>sales channel.</em>",
        "lede": "Your customers already live on WhatsApp. We set up the official WhatsApp Business API with automatic replies, order updates, cart reminders and broadcasts, connected to your store and CRM.",
        "tags": ["Official Business API", "Auto-replies", "Broadcasts", "Cart recovery", "Green tick help"],
        "included": [
            ("Business API setup", "Official WhatsApp Business API onboarding, number verification and profile setup."),
            ("Instant auto-replies", "Greeting messages, menus and FAQs answered automatically, day and night."),
            ("Order & booking updates", "Automatic confirmations, shipping updates and appointment reminders."),
            ("Abandoned-cart recovery", "Friendly reminders that bring shoppers back to complete their purchase."),
            ("Broadcast campaigns", "Send offers and updates to opted-in customers, with approved message templates."),
            ("Shared team inbox", "Your whole team replies from one WhatsApp number, with chats assigned and tracked."),
        ],
        "for_who": [
            "E-commerce stores that want fewer abandoned carts",
            "Clinics and salons sending booking reminders",
            "Businesses getting more enquiries on WhatsApp than they can answer",
            "Brands that want to run offers and campaigns on WhatsApp",
        ],
        "outcome": ("Conversations that convert", "WhatsApp messages get opened and read far more than emails. Automating the routine messages means faster replies, fewer no-shows and more repeat orders."),
        "steps": [
            ("Plan the flows", "We map which messages to automate, from welcome to order updates."),
            ("API onboarding", "We set up your official Business API account and message templates."),
            ("Build & connect", "We build the flows and connect them to your website, store or CRM."),
            ("Launch & optimise", "We go live, track replies and conversions, and refine the messages."),
        ],
        "faqs": [
            ("Is this the official WhatsApp Business API?", "Yes. We only use the official API through approved providers, so your number stays safe and compliant."),
            ("Can I keep using my current number?", "Usually yes, the number can be moved to the API. We'll walk you through it."),
            ("Are there WhatsApp charges?", "Meta charges per conversation for business-started messages. We'll explain the costs up front so there are no surprises."),
            ("Can you help me get the green tick?", "We help you prepare and apply for verification. Approval is decided by Meta."),
        ],
        "related": ["ai-chatbots", "ecommerce-website-development", "lead-generation"],
    },
    {
        "slug": "lead-generation",
        "name": "Lead generation",
        "short": "lead generation",
        "option": "Lead generation",
        "icon": "funnel",
        "title": "Lead Generation Services | Landing Pages, Ads & Funnels | Windfall",
        "desc": "Landing pages, Google and Meta ads, and automated follow-up funnels that turn traffic into qualified enquiries your team can actually close.",
        "eyebrow": "Lead generation",
        "h1": "More qualified leads. Less <em>guesswork.</em>",
        "lede": "We build the full system: high-converting landing pages, targeted ads, and instant follow-ups on WhatsApp and email, so every rupee you spend is tracked back to real enquiries.",
        "tags": ["Landing pages", "Google Ads", "Meta Ads", "Funnels", "Lead tracking"],
        "included": [
            ("Landing pages", "Focused pages with one goal, built and tested to turn visitors into enquiries."),
            ("Google & Meta ads", "Campaigns targeted at people actively looking for what you offer."),
            ("Lead magnets & offers", "Free audits, guides and offers that give people a reason to get in touch."),
            ("Instant follow-up", "Leads get an automatic WhatsApp or email reply within seconds."),
            ("Lead tracking", "See where each lead came from, what it cost and whether it converted."),
            ("Ongoing testing", "We test headlines, offers and audiences to keep lowering your cost per lead."),
        ],
        "for_who": [
            "Service businesses that need a steady flow of enquiries",
            "Real estate, education and healthcare businesses",
            "B2B companies looking for qualified meetings",
            "Anyone spending on ads without knowing what's working",
        ],
        "outcome": ("A predictable pipeline", "When you know what a lead costs and where it comes from, growth becomes a decision rather than a gamble. Spend more on what works and cut what doesn't."),
        "steps": [
            ("Define the offer", "We agree who you want to reach and what will make them respond."),
            ("Build the funnel", "Landing page, tracking and automatic follow-ups, all connected."),
            ("Launch campaigns", "We start ads with tight targeting and a sensible test budget."),
            ("Optimise weekly", "We review results, cut waste and scale what brings good leads."),
        ],
        "faqs": [
            ("How much should I spend on ads?", "It depends on your market and goals. We'll suggest a starting test budget and scale up only once the numbers work."),
            ("Is the ad budget included in your fee?", "No. Ad spend is paid directly to Google or Meta, so you always own and see it. Our fee covers strategy, setup and management."),
            ("How soon will I get leads?", "Ads usually start producing enquiries within days of launch. The first few weeks are spent finding the best audiences and messages."),
            ("Do you only do paid ads?", "No. We combine ads with SEO, local SEO and WhatsApp follow-ups for steadier, lower-cost leads over time."),
        ],
        "related": ["seo", "ai-chatbots", "whatsapp-automation"],
    },
    {
        "slug": "app-development",
        "name": "App development",
        "short": "app",
        "option": "App development",
        "icon": "phone",
        "title": "Mobile App Development | Android, iOS & Web Apps | Windfall",
        "desc": "Android, iOS and web apps built to be fast, reliable and easy to update. From MVPs to customer and booking apps, designed, developed and launched by one team.",
        "eyebrow": "Mobile & web app development",
        "h1": "Apps your customers <em>keep</em> using.",
        "lede": "From a first MVP to a full customer app, we design, build and launch Android, iOS and web apps that are fast, reliable and simple to update as your business grows.",
        "tags": ["Android", "iOS", "Flutter", "React", "Web apps & dashboards"],
        "included": [
            ("Android & iOS apps", "One codebase for both platforms, so you launch faster and spend less."),
            ("Web apps & dashboards", "Admin panels, customer portals and internal tools that run in the browser."),
            ("MVPs for startups", "A focused first version to test your idea with real users quickly."),
            ("Payments & logins", "Secure sign-in, payments, notifications and the integrations your app needs."),
            ("App store launch", "We handle Play Store and App Store submission and approval."),
            ("Support & updates", "Bug fixes, OS updates and new features after launch."),
        ],
        "for_who": [
            "Startups building their first product",
            "Businesses that want a booking, ordering or loyalty app",
            "Teams replacing spreadsheets with a custom tool",
            "Companies that need a customer or partner portal",
        ],
        "outcome": ("Your business in their pocket", "An app keeps you one tap away from your customers, with push notifications, faster reordering and a smoother experience than a website alone."),
        "steps": [
            ("Scope", "We define features, users and must-haves, and give you a fixed quote."),
            ("Design", "App screens and a clickable prototype to test the flow before coding."),
            ("Build & test", "Development in short cycles with a test build for you every week or two."),
            ("Launch & support", "Store submission, launch and ongoing improvements."),
        ],
        "faqs": [
            ("How much does an app cost?", "It depends on features and complexity. We'll scope it with you and send a fixed quote, often starting with a smaller MVP."),
            ("Do I need separate apps for Android and iPhone?", "Usually not. We build cross-platform apps (Flutter or React Native) that run on both from one codebase."),
            ("Who owns the code?", "You do. You get full source code and store accounts in your name."),
            ("How long does it take to build an app?", "A focused MVP often takes 6–10 weeks. Larger apps get a detailed timeline in your quote."),
        ],
        "related": ["ui-design", "ai-chatbots", "website-maintenance"],
    },
    {
        "slug": "content-writing",
        "name": "Content writing",
        "short": "content writing",
        "option": "Content writing",
        "icon": "pen",
        "title": "Content Writing Services | Website Copy, Blogs & SEO Content | Windfall",
        "desc": "Website copy, SEO blogs and product descriptions written for your customers and for Google. Clear, persuasive content in your brand's voice.",
        "eyebrow": "Content writing",
        "h1": "Words that make people <em>say yes.</em>",
        "lede": "We write website copy, blogs and product descriptions that sound like you, answer what your customers are really asking, and are built to rank on Google.",
        "tags": ["Website copy", "SEO blogs", "Product descriptions", "Email & WhatsApp", "Social captions"],
        "included": [
            ("Website copy", "Homepage, service and about pages that explain what you do clearly and persuasively."),
            ("SEO blog posts", "Researched articles that target real search questions and bring in readers."),
            ("Product descriptions", "Descriptions that sell the benefit, not just list features."),
            ("Landing page copy", "Focused copy written to drive one action: call, buy or enquire."),
            ("Email & WhatsApp messages", "Campaigns and automated messages that people actually read."),
            ("Editing & refresh", "We update old content to improve clarity, accuracy and rankings."),
        ],
        "for_who": [
            "Businesses whose website doesn't explain what they do",
            "Stores with hundreds of products to describe",
            "Brands that want to rank with regular blog content",
            "Busy founders with no time to write",
        ],
        "outcome": ("A clearer message", "When your words are clear, the right customers recognise themselves and act. Good copy quietly lifts every other channel: SEO, ads and sales."),
        "steps": [
            ("Brief", "We learn your business, audience, tone and goals."),
            ("Research", "We study keywords, competitors and the questions your customers ask."),
            ("Write", "We draft the content in your voice, ready for review."),
            ("Revise & publish", "We refine it with your feedback and can publish it for you."),
        ],
        "faqs": [
            ("Will the content sound like my brand?", "Yes. We start with a short brief on your tone and audience, and refine the voice with your feedback on the first pieces."),
            ("Is the content original?", "Yes. Everything is written for you and checked for accuracy before delivery."),
            ("Do you write in Hindi?", "Yes, we can write in English, Hindi or both."),
            ("Can you publish the content on my website?", "Yes. We can format and publish it, including images, headings and SEO settings."),
        ],
        "related": ["seo", "ui-design", "lead-generation"],
    },
    {
        "slug": "website-maintenance",
        "name": "Website maintenance",
        "short": "website maintenance",
        "option": "Website maintenance",
        "icon": "wrench",
        "title": "Website Maintenance & Support Services | Updates, Security, Backups | Windfall",
        "desc": "Monthly website maintenance: updates, backups, security monitoring, speed checks and small content changes, so your website never breaks when it matters.",
        "eyebrow": "Website maintenance & support",
        "h1": "Your website, looked after <em>every month.</em>",
        "lede": "Updates, backups, security and speed checks handled for you, plus a team on call for changes and fixes. You focus on your business; we keep the site running.",
        "tags": ["Updates", "Backups", "Security", "Speed", "Content changes"],
        "included": [
            ("Software updates", "Themes, plugins and platform updates applied safely and tested."),
            ("Regular backups", "Automatic backups stored off-site, so your site can always be restored."),
            ("Security monitoring", "Malware scans, firewall and login protection to keep attackers out."),
            ("Uptime monitoring", "We're alerted the moment your site goes down, and we fix it fast."),
            ("Speed checks", "Regular performance tuning so your site stays fast as it grows."),
            ("Content changes", "Text, image and price updates done for you within your monthly plan."),
        ],
        "for_who": [
            "Business owners who don't have time to manage their site",
            "WordPress and WooCommerce sites that need regular updates",
            "Stores where downtime means lost sales",
            "Anyone whose original developer is no longer around",
        ],
        "outcome": ("Peace of mind", "No more surprise crashes, hacked pages or broken checkouts. Your website stays secure, fast and up to date, and you have a team to call when you need a change."),
        "steps": [
            ("Health check", "We audit your site's security, speed and setup and fix urgent issues."),
            ("Set up monitoring", "Backups, uptime alerts and security tools put in place."),
            ("Monthly care", "Updates, checks and your requested changes every month."),
            ("Monthly report", "A short summary of what we did and anything that needs attention."),
        ],
        "faqs": [
            ("Can you maintain a website you didn't build?", "Yes. We start with a health check, then take over updates and support."),
            ("What platforms do you support?", "WordPress, WooCommerce, Shopify and most custom-built sites."),
            ("What if my site gets hacked?", "We clean it, restore it from backup and harden security so it doesn't happen again."),
            ("How quickly do you respond to changes?", "Small changes are usually done within one working day."),
            ("Do content changes cost extra?", "Small edits like text, photos, prices or a new team member are included in your monthly plan. Bigger jobs, such as new pages or features, get a fixed quote first."),
            ("What happens if my site goes down?", "Our monitoring alerts us straight away. We find the cause, bring the site back, often from a backup, and tell you what happened."),
            ("How are my backups kept?", "Backups run automatically and are stored away from your hosting server. We test that they can actually be restored, so a backup is there when you need it."),
            ("Will maintenance help my Google rankings?", "Indirectly, yes. A fast, secure site with no broken pages is easier for Google to trust. For active ranking work, pair it with our SEO service."),
            ("Is there a long contract?", "No. Plans run month to month, and you can stop with 30 days' notice."),
        ],
        "problems": [
            "My site was down all weekend and I only found out from a customer.",
            "Nobody has updated the plugins in a year, and now I'm scared to touch anything.",
            "The homepage still shows last year's prices.",
            "The site got slow and I don't know why or who to ask.",
            "Our old developer stopped replying, and only they had the login.",
        ],
        "paths": [
            ("Your site has been left alone for a while", "We start with a health check, fix what's broken or out of date, and then look after it every month from a clean starting point.", "Book a free health check"),
            ("Your site is new or in good shape", "We set up backups, monitoring and an update schedule straight away, so it stays that way.", "Start monthly care"),
        ],
        "related": ["wordpress-website-design", "ecommerce-website-development", "seo"],
    },
]

BY_SLUG = {s["slug"]: s for s in SERVICES}
E = html.escape

FORM_OPTIONS = ["Free website audit", "E-commerce website", "WordPress website", "SEO / Local SEO", "UI design", "AI chatbot",
                "WhatsApp automation", "Lead generation", "App development", "Content writing",
                "Website maintenance", "Something else"]

WA_SVG = ('<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.8-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2c.2-.6.2-1.1.2-1.2-.1-.1-.2-.2-.4-.3z"/></svg>')


def header(prefix, active=""):
    cur = lambda k: ' class="is-active" aria-current="page"' if active == k else ""
    return f"""<header class="nav" id="nav">
  <div class="nav-inner">
    <a href="{prefix}" class="logo" aria-label="Windfall home"><img class="logo-mark" src="{prefix}assets/logo/mark-128.png" alt="" width="32" height="32"><span>Windfall</span></a>
    <ul class="nav-links">
      <li><a href="{prefix}">Home</a></li>
      <li><a href="{prefix}#services"{cur("services")}>Services</a></li>
      <li><a href="{prefix}industries"{cur("industries")}>Industries</a></li>
      <li><a href="{prefix}#work">Work</a></li>
      <li><a href="{prefix}pricing"{cur("pricing")}>Pricing</a></li>
      <li><a href="{prefix}about"{cur("about")}>About</a></li>
      <li><a href="#faq">FAQ</a></li>
    </ul>
    <a href="#contact" class="btn btn-primary">Get a free audit</a>
    <button class="menu-btn" aria-label="Open menu" aria-expanded="false" id="menuBtn">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#1A1A1A" stroke-width="1.8" stroke-linecap="round"><path d="M4 8h16M4 16h16"/></svg>
    </button>
  </div>
</header>"""


def footer(prefix, in_services):
    links = "".join(
        f'<li><a href="{"" if in_services else "services/"}{s["slug"]}">{E(s["name"])}</a></li>' for s in SERVICES)
    return f"""<footer>
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a href="{prefix}" class="logo"><img class="logo-mark" src="{prefix}assets/logo/mark-128.png" alt="" width="32" height="32"><span>Windfall</span></a>
        <p style="color:var(--ink-70);margin-top:16px;max-width:340px;font-size:16px">Websites, SEO and automation for businesses that want more customers, not more busywork.</p>
      </div>
      <div><h4>Services</h4><ul>{links}</ul></div>
      <div><h4>Company</h4><ul><li><a href="{prefix}about">About</a></li><li><a href="{prefix}industries">Industries</a></li><li><a href="{prefix}pricing">Pricing</a></li><li><a href="{prefix}#work">Work</a></li><li><a href="{prefix}#process">Process</a></li><li><a href="{prefix}#faq">FAQ</a></li><li><a href="#contact">Contact</a></li><li><a href="mailto:windfalldigital00@gmail.com">Email us</a></li><li><a href="{prefix}privacy">Privacy</a></li></ul></div>
    </div>
    <div class="foot-big">Wind<em>fall.</em></div>
    <div class="foot-base"><span>© <span id="yr">2026</span> Windfall. All rights reserved.</span><span>Made with care.</span></div>
  </div>
</footer>

<a href="#" class="wa js-wa" aria-label="Chat with us on WhatsApp">{WA_SVG}</a>"""


def contact_section(heading_html, lede):
    opts = "".join(f"<option>{E(o)}</option>" for o in FORM_OPTIONS)
    return f"""<section id="contact">
  <div class="wrap contact-grid">
    <div class="reveal">
      <p class="eyebrow">Contact</p>
      <h2>{heading_html}</h2>
      <p class="lede" style="margin-top:24px">{E(lede)}</p>
      <ul class="contact-ways">
        <li><a href="#" class="js-wa"><span>WhatsApp<small>+91 96674 45102 · fastest way to reach us</small></span><span aria-hidden="true">→</span></a></li>
        <li><a href="mailto:windfalldigital00@gmail.com"><span>Email<small>windfalldigital00@gmail.com</small></span><span aria-hidden="true">→</span></a></li>
      </ul>
    </div>
    <form class="reveal" id="leadForm" novalidate>
      <div class="field-row">
        <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" required autocomplete="name" placeholder="Your name"></div>
        <div class="field"><label for="f-biz">Business</label><input id="f-biz" name="business" autocomplete="organization" placeholder="Business name"></div>
      </div>
      <div class="field"><label for="f-svc">What do you need?</label><select id="f-svc" name="service">{opts}</select></div>
      <div class="field"><label for="f-site">Current website <span style="color:var(--ink-50);font-weight:500">(optional)</span></label><input id="f-site" name="website" placeholder="yourbusiness.com"></div>
      <div class="field"><label for="f-msg">Tell us more</label><textarea id="f-msg" name="message" placeholder="What are you trying to achieve?"></textarea></div>
      <button class="btn btn-primary" type="submit">Send on WhatsApp</button>
      <p class="form-note">Opens WhatsApp with your message ready to send.</p>
    </form>
  </div>
</section>"""


def head(title, desc, url, prefix, extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/logo/og-image.png">
<link rel="icon" href="{prefix}assets/logo/mark-64.png" type="image/png">
<link rel="apple-touch-icon" href="{prefix}assets/logo/mark-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}css/site.css?v={CSS_V}">
{extra}</head>"""


def service_page(s):
    url = f"{SITE}/services/{s['slug']}"
    p = "../"
    schema = [
        {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["eyebrow"],
         "description": s["desc"], "url": url,
         "provider": {"@type": "Organization", "name": "Windfall", "url": SITE + "/",
                      "telephone": "+91-9667445102", "email": "windfalldigital00@gmail.com"},
         "areaServed": "IN"},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "/#services"},
            {"@type": "ListItem", "position": 3, "name": s["name"], "item": url}]},
    ]
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in schema)

    tags = "".join(f'<span class="chip">{E(t)}</span>' for t in s["tags"])
    inc = "".join(f'<div class="inc reveal"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in s["included"])
    who = "".join(f"<li>{E(w)}</li>" for w in s["for_who"])
    steps = "".join(
        f'<div class="step"><span class="num">0{i}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>'
        for i, (t, d) in enumerate(s["steps"], 1))
    faqs = "".join(
        f"<details{' open' if i == 0 else ''}><summary>{E(q)}</summary><p>{E(a)}</p></details>"
        for i, (q, a) in enumerate(s["faqs"]))
    related = "".join(
        f'<a href="{r}">{E(BY_SLUG[r]["name"])}<span aria-hidden="true">→</span></a>' for r in s["related"])
    ot, od = s["outcome"]
    problems = ""
    if s.get("problems"):
        pl = "".join(f"<li>{E(x)}</li>" for x in s["problems"])
        problems = f"""
<section style="padding-top:0">
  <div class="wrap pain-grid">
    <div class="reveal">
      <p class="eyebrow">Sound familiar?</p>
      <h2>Problems we <em>fix</em> every week.</h2>
    </div>
    <ul class="pain-list reveal">{pl}</ul>
  </div>
</section>
"""
    paths = ""
    if s.get("paths"):
        cards = "".join(
            f'<div class="path reveal"><h3>{E(h)}</h3><p>{E(t)}</p><a href="#contact" class="btn btn-ghost">{E(b)}</a></div>'
            for h, t, b in s["paths"])
        paths = f"""
<section style="padding-top:0">
  <div class="wrap">
    <div class="reveal" style="max-width:760px"><p class="eyebrow">Where you're starting from</p><h2>Start from <em>where you are.</em></h2></div>
    <div class="paths">{cards}</div>
  </div>
</section>
"""

    caveat = '<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500&display=swap" rel="stylesheet">\n'

    return f"""{head(s["title"], s["desc"], url, p, caveat + ld)}
<body data-service="{E(s["short"])}" data-option="{E(s["option"])}">

{header(p, "services")}

<main id="top">

<section class="sp-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{p}">Home</a><span>/</span><a href="{p}#services">Services</a><span>/</span><span aria-current="page">{E(s["name"])}</span></nav>
    <div class="sp-hero-grid">
    <div>
    <div class="sp-icon"><svg viewBox="0 0 24 24">{ICONS[s["icon"]]}</svg></div>
    <p class="eyebrow">{E(s["eyebrow"])}</p>
    <h1>{s["h1"]}</h1>
    <p class="lede">{E(s["lede"])}</p>
    <div class="btn-row">
      <a href="#contact" class="btn btn-primary">Get a free quote</a>
      <a href="#" class="btn btn-ghost js-wa">Chat on WhatsApp</a>
    </div>
    <div class="sp-hero-meta">{tags}</div>
    </div>
    <div class="sp-hero-art">{sketch(s["slug"])}</div>
    </div>
  </div>
</section>

<section style="padding-top:24px">
  <div class="wrap">
    <div class="reveal" style="max-width:760px">
      <p class="eyebrow">What's included</p>
      <h2>Everything you need, <em>handled.</em></h2>
    </div>
    <div class="inc-grid">{inc}</div>
  </div>
</section>
{problems}
<section style="padding-top:0">
  <div class="wrap split">
    <div class="reveal">
      <p class="eyebrow">Who it's for</p>
      <h2 style="margin-bottom:32px">Made for businesses <em>like yours.</em></h2>
      <ul class="ticks">{who}</ul>
    </div>
    <div class="result-card reveal">
      <p class="eyebrow">The result</p>
      <h3>{E(ot)}</h3>
      <p>{E(od)}</p>
      <div style="margin-top:28px"><a href="#contact" class="btn btn-primary">Let's talk</a></div>
    </div>
  </div>
</section>

<div class="wrap reveal" id="process">
  <div class="panel">
    <p class="eyebrow">How it works</p>
    <h2 style="max-width:760px">Four steps. <em>No surprises.</em></h2>
    <div class="steps">{steps}</div>
  </div>
</div>
{paths}
<section id="faq">
  <div class="wrap faq-grid">
    <div class="reveal">
      <p class="eyebrow">FAQ</p>
      <h2>{E(s["name"])}, <em>explained.</em></h2>
    </div>
    <div class="reveal">{faqs}</div>
  </div>
</section>

<div class="wrap reveal">
  <div class="panel audit">
    <p class="eyebrow">Free consultation</p>
    <h2>Let's see what {E(s["short"])} can do for <em style="color:var(--lavender)">your business.</em></h2>
    <p>Tell us where you are today and where you want to be. We'll reply within one working day with honest advice and a clear quote.</p>
    <div class="btn-row">
      <a href="#contact" class="btn btn-primary">Get my free quote</a>
      <a href="#" class="btn btn-ghost js-wa">Ask on WhatsApp</a>
    </div>
  </div>
</div>

{contact_section("Ready when <em>you</em> are.", "Tell us a little about your business and what you need. We'll get back to you within one working day.")}

<section style="padding-top:0">
  <div class="wrap">
    <p class="eyebrow">Related services</p>
    <h2>Works well <em>with.</em></h2>
    <div class="related">{related}</div>
  </div>
</section>

</main>

{footer(p, True)}

<script src="{p}js/site.js?v={JS_V}"></script>
</body>
</html>
"""


# ---------------------------------------------------------------- industries
# (anchor, name, who, what we build, related service slugs)
INDUSTRIES = [
    ("retail", "D2C & retail", "Clothing, beauty, food and lifestyle brands selling online and in store.",
     ["An online store that's quick to browse and easy to pay on", "WhatsApp order updates and cart reminders", "Product SEO so shoppers find you on Google"],
     ["ecommerce-website-development", "whatsapp-automation", "seo"]),
    ("health", "Clinics & health", "Dental, skin, physio, diagnostic and wellness clinics.",
     ["A calm, trustworthy site with online booking", "Local SEO and a Google Business Profile that ranks nearby", "WhatsApp reminders that cut no-shows"],
     ["local-seo", "ai-chatbots", "whatsapp-automation"]),
    ("education", "Education", "Schools, coaching institutes, colleges and online course creators.",
     ["Course and admission pages parents can follow", "Enquiry forms that go straight to your team", "A chatbot that answers fee and timing questions"],
     ["wordpress-website-design", "ai-chatbots", "lead-generation"]),
    ("local-services", "Local services", "Plumbers, electricians, salons, repair shops, cleaners and other trades.",
     ["A simple site built to make the phone ring", "Top spots on Google Maps for 'near me' searches", "A steady flow of reviews from happy customers"],
     ["local-seo", "wordpress-website-design", "lead-generation"]),
    ("real-estate", "Real estate", "Agents, brokers and property developers.",
     ["Property listings with photos, maps and floor plans", "Enquiry and site-visit booking forms", "Instant WhatsApp replies so no buyer waits"],
     ["wordpress-website-design", "lead-generation", "whatsapp-automation"]),
    ("professional", "Professional services", "Lawyers, CAs, consultants, coaches and architects.",
     ["A credible site that shows your expertise clearly", "Service pages written to rank for what clients search", "Easy consultation booking"],
     ["wordpress-website-design", "seo", "content-writing"]),
    ("financial", "Financial services", "Financial advisers, accountants, insurance agents and loan consultants.",
     ["A trust-first website with clear credentials", "Local SEO so nearby clients find you first", "Lead forms and follow-ups that don't let enquiries go cold"],
     ["wordpress-website-design", "local-seo", "lead-generation"]),
    ("logistics", "Logistics & cargo", "Freight forwarders, courier companies, transporters and warehouses.",
     ["A clear site showing your routes, services and coverage", "Quote-request forms that collect the right details", "SEO for the routes and services shippers search for"],
     ["wordpress-website-design", "seo", "lead-generation"]),
]


def industries_page():
    url = f"{SITE}/industries"
    p = "./"
    title = "Industries We Work With | Websites, SEO & Automation by Sector | Windfall"
    desc = "Websites, SEO and WhatsApp automation for retail, clinics, education, local services, real estate, professional and financial services, and logistics."
    cards = "".join(f"""<article class="indp reveal" id="{a}">
  <h3>{E(n)}</h3>
  <p class="indp-who">{E(who)}</p>
  <ul class="ticks">{"".join(f"<li>{E(x)}</li>" for x in what)}</ul>
  <div class="indp-links">{"".join(f'<a href="services/{r}">{E(BY_SLUG[r]["name"])}</a>' for r in rel)}</div>
</article>""" for a, n, who, what, rel in INDUSTRIES)
    schema = {"@context": "https://schema.org", "@type": "CollectionPage", "url": url, "name": title, "description": desc}
    ld = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>\n'
    return f"""{head(title, desc, url, p, ld)}
<body>

{header(p, "industries")}

<main id="top">

<section class="sp-hero center" style="padding-bottom:40px">
  <div class="wrap">
    <p class="eyebrow">Industries</p>
    <h1 style="margin:0 auto;max-width:960px">Built around how <em>your</em> customers buy.</h1>
    <p class="lede" style="margin:28px auto 0">A clinic, a law firm and a freight company all need different things from a website. We start with how your customers search, compare and decide, then build around that.</p>
  </div>
</section>

<section style="padding-top:24px">
  <div class="wrap">
    <div class="indp-grid">{cards}</div>
    <p class="indp-more reveal">Don't see your industry? <a href="#" class="js-wa">Ask us on WhatsApp</a>. We'll tell you honestly whether we're a good fit.</p>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="reveal" style="max-width:720px"><p class="eyebrow">Why it matters</p><h2>Generic sites get <em>generic results.</em></h2></div>
    <div class="why-grid">
      <div class="why reveal"><h3>Your customers' language</h3><p>We write and structure pages around the words your buyers actually search for and the questions they ask before they call.</p></div>
      <div class="why reveal"><h3>The right trust signals</h3><p>Credentials for advisers, before-and-after for clinics, coverage maps for logistics. Each industry needs different proof up front.</p></div>
      <div class="why reveal"><h3>One team for all of it</h3><p>Website, SEO, chatbots and WhatsApp follow-ups built by the same people, so they work together.</p></div>
    </div>
  </div>
</section>

<div class="wrap reveal">
  <div class="panel audit">
    <p class="eyebrow">Free website audit</p>
    <h2>Tell us your industry. We'll show you <em style="color:var(--lavender)">what to fix first.</em></h2>
    <p>We'll look at your website, Google presence and how enquiries reach you, then send a clear list of next steps.</p>
    <div class="btn-row">
      <a href="#contact" class="btn btn-primary">Get my free audit</a>
      <a href="#" class="btn btn-ghost js-wa">Ask on WhatsApp</a>
    </div>
  </div>
</div>

{contact_section("Tell us about <em>your business.</em>", "Share your industry and what you need. We'll get back to you within one working day.")}

</main>

{footer(p, False)}

<script src="{p}js/site.js?v={JS_V}"></script>
</body>
</html>
"""


# ---------------------------------------------------------------- privacy
def privacy_page():
    url = f"{SITE}/privacy"
    p = "./"
    title = "Privacy Policy | Windfall"
    desc = "How Windfall handles the information you share with us through this website, WhatsApp and email."
    sections = [
        ("Who we are", "Windfall is a digital agency based in Dwarka, New Delhi, India. This policy explains what happens to information you share with us through windfall-ctrl.github.io."),
        ("What we collect", "This website has no login and no database. When you fill in our contact form, it opens WhatsApp with your message ready to send; nothing is stored on this website. We only receive what you choose to send us on WhatsApp or by email, such as your name, business name, website and message."),
        ("How we use it", "We use your details only to reply to you, prepare a quote or audit, and deliver work you ask for. We don't sell your information or share it with anyone for marketing."),
        ("Cookies and tracking", "We don't use analytics or advertising cookies on this site. Our fonts load from Google Fonts, which means Google receives basic technical details such as your IP address when the page loads. If we add analytics later, we'll update this page first."),
        ("Services we rely on", "Messages you send us go through WhatsApp (Meta) or Gmail (Google), and are handled under their own privacy policies. The site itself is hosted on GitHub Pages."),
        ("How long we keep it", "We keep conversations and project details for as long as we're working together and for a reasonable time afterwards for records and support. Ask us any time and we'll delete what we hold, unless the law requires us to keep it."),
        ("Your choices", "You can ask to see, correct or delete the information we have about you by emailing windfalldigital00@gmail.com or messaging us on WhatsApp."),
        ("Changes", "If this policy changes, we'll update this page and the date below."),
    ]
    body = "".join(f"<h2>{E(h)}</h2><p>{E(t)}</p>" for h, t in sections)
    return f"""{head(title, desc, url, p)}
<body>

{header(p)}

<main id="top">

<section class="sp-hero" style="padding-bottom:24px">
  <div class="wrap">
    <p class="eyebrow">Legal</p>
    <h1>Privacy <em>policy.</em></h1>
    <p class="lede">Short and plain: what we collect, why, and what you can ask us to do with it.</p>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap legal">
    {body}
    <p class="legal-date">Last updated: 8 December 2026</p>
  </div>
</section>

</main>

{footer(p, False)}

<script src="{p}js/site.js?v={JS_V}"></script>
</body>
</html>
"""


# ---------------------------------------------------------------- pricing
# Edit prices here, then run `python build.py`.
WEBSITE_PLANS = [
    {
        "name": "Starter", "price": "$55", "unit": "one-time", "for": "For new businesses that need a professional presence fast.",
        "time": "Live in about 7 days", "cta": "Starter website",
        "features": ["Up to 5 pages", "Mobile-friendly design", "WhatsApp chat button & contact form",
                     "Basic SEO setup (titles, sitemap)", "Google Business Profile setup", "1 month of free support"],
    },
    {
        "name": "Business", "price": "$125", "unit": "one-time", "for": "For growing businesses that want a site that brings in leads.",
        "time": "Live in 2–3 weeks", "popular": True, "cta": "Business website",
        "features": ["Up to 12 pages, custom design", "Easy dashboard to edit content yourself", "On-page SEO for every page",
                     "Speed optimisation", "Blog & lead-capture forms", "Google Analytics & Search Console", "3 months of free support"],
    },
    {
        "name": "E-commerce", "price": "$210", "unit": "one-time", "for": "For brands ready to sell online on Shopify or WooCommerce.",
        "time": "Live in 3–4 weeks", "cta": "E-commerce store",
        "features": ["Custom store design", "Up to 50 products uploaded", "UPI, cards & cash on delivery",
                     "Shipping & courier setup", "WhatsApp order updates", "Product SEO & schema", "Admin training + 3 months support"],
    },
]

GROWTH_PLANS = [
    ("Local SEO", "$55", "/month", "Rank on Google Maps and 'near me' searches.",
     ["Google Business Profile management", "Weekly profile posts", "Review growth system", "Local citations", "Monthly report"], "local-seo"),
    ("SEO", "$75", "/month", "Climb Google for the searches that bring buyers.",
     ["Keyword strategy", "Technical & on-page fixes", "2 SEO blog posts a month", "Link building", "Monthly report & call"], "seo"),
    ("Website care", "$25", "/month", "Updates, backups and fixes, handled for you.",
     ["Software & plugin updates", "Weekly backups", "Security & uptime monitoring", "Up to 1 hour of changes", "Monthly health report"], "website-maintenance"),
]

OTHER_PRICES = [
    ("WordPress website", "from $125", "one-time", "Custom design, light build, SEO set up and training so you can edit it yourself.", "wordpress-website-design"),
    ("WhatsApp automation", "from $155", "setup", "Business API, auto-replies, order updates & broadcasts. Meta's per-message charges are extra.", "whatsapp-automation"),
    ("AI chatbot", "from $210", "setup", "Trained on your business, for website, WhatsApp & Instagram.", "ai-chatbots"),
    ("Lead generation", "from $105", "/month", "Landing page, ads management and follow-ups. Ad spend is paid directly to Google or Meta.", "lead-generation"),
    ("UI design", "from $155", "project", "Website or app screens in Figma with a clickable prototype.", "ui-design"),
    ("App development", "from $1,575", "project", "Android & iOS app from one codebase, MVP scope.", "app-development"),
    ("Content writing", "from $10", "per blog", "1,000-word SEO blog post. Website copy quoted per page.", "content-writing"),
]

PRICING_FAQS = [
    ("Are these prices final?", "They're starting prices for the scope listed. After a short call we send a fixed quote in writing, so you know the exact cost before we begin."),
    ("Do prices include domain and hosting?", "Not by default. A domain costs roughly $10–15 a year and hosting depends on the platform. We help you buy them in your own name, so you always own them."),
    ("How do payments work?", "For one-time projects: 50% to start and 50% before launch. Monthly plans are billed at the start of each month, and you can cancel with 30 days' notice."),
    ("Which currency do you charge in?", "All prices are in US dollars (USD) and exclude any applicable taxes. Clients in India can pay the equivalent in rupees at the day's exchange rate."),
    ("Can I combine services?", "Yes, and most clients do. Ask about a bundle, for example a Business website plus Local SEO, and we'll put together a combined quote."),
    ("What if I need something not listed?", "Tell us what you need. We'll scope it and send a quote, or point you to someone better suited if it's outside what we do."),
]

CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 12.5l4 4 8-9"/></svg>'


def pricing_page():
    url = f"{SITE}/pricing"
    p = "./"
    title = "Pricing | Website, SEO & Automation Packages | Windfall"
    desc = "Clear starting prices in US dollars: websites from $55, e-commerce stores from $210, SEO from $75/month, plus WhatsApp automation and AI chatbots. Fixed quotes, no hidden extras."

    def plan_card(pl):
        feats = "".join(f"<li>{CHECK}<span>{E(f)}</span></li>" for f in pl["features"])
        pop = pl.get("popular")
        return f"""<div class="plan{' plan--pop' if pop else ''} reveal">
  {'<span class="plan-flag">Most popular</span>' if pop else ''}
  <h3>{E(pl["name"])}</h3>
  <p class="plan-for">{E(pl["for"])}</p>
  <div class="plan-price"><small>from</small><b>{E(pl["price"])}</b><span>{E(pl["unit"])}</span></div>
  <p class="plan-time">{E(pl["time"])}</p>
  <a href="#" class="btn {'btn-primary' if pop else 'btn-ghost'} js-wa-plan" data-plan="{E(pl["cta"])} ({E(pl["price"])})">Get started</a>
  <ul class="plan-feats">{feats}</ul>
</div>"""

    plans = "".join(plan_card(pl) for pl in WEBSITE_PLANS)
    growth = "".join(f"""<div class="gplan reveal">
  <div class="gplan-top"><h3>{E(n)}</h3><div class="plan-price"><small>from</small><b>{E(pr)}</b><span>{E(u)}</span></div></div>
  <p class="plan-for">{E(d)}</p>
  <ul class="plan-feats">{''.join(f'<li>{CHECK}<span>{E(f)}</span></li>' for f in fs)}</ul>
  <div class="gplan-foot"><a href="#" class="btn btn-ghost js-wa-plan" data-plan="{E(n)} plan ({E(pr)}{E(u)})">Get started</a><a class="work-link" href="services/{slug}">Details →</a></div>
</div>""" for n, pr, u, d, fs, slug in GROWTH_PLANS)
    others = "".join(f"""<a class="orow reveal" href="services/{slug}">
  <div><h3>{E(n)}</h3><p>{E(d)}</p></div>
  <div class="orow-price"><small>from</small><b>{E(pr.replace("from ", ""))}</b><span>{E(u)}</span></div>
</a>""" for n, pr, u, d, slug in OTHER_PRICES)
    faqs = "".join(f"<details{' open' if i == 0 else ''}><summary>{E(q)}</summary><p>{E(a)}</p></details>"
                   for i, (q, a) in enumerate(PRICING_FAQS))

    offers = []
    for pl in WEBSITE_PLANS:
        offers.append({"@type": "Offer", "name": f"{pl['name']} website", "price": pl["price"].replace("$", "").replace(",", ""), "priceCurrency": "USD"})
    schema = [
        {"@context": "https://schema.org", "@type": "Service", "name": "Website development", "url": url,
         "provider": {"@type": "Organization", "name": "Windfall", "url": SITE + "/"},
         "offers": offers},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in PRICING_FAQS]},
    ]
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in schema)

    return f"""{head(title, desc, url, p, ld)}
<body>

{header(p, "pricing")}

<main id="top">

<section class="sp-hero center" style="padding-bottom:40px">
  <div class="wrap">
    <p class="eyebrow">Pricing</p>
    <h1 style="margin:0 auto;max-width:900px">Honest prices. <em>No surprises.</em></h1>
    <p class="lede" style="margin:28px auto 0">Clear starting prices for every service. After a free call you get a fixed quote in writing, so you know exactly what you'll pay before we start.</p>
  </div>
</section>

<section style="padding-top:24px" id="websites">
  <div class="wrap">
    <div class="price-head reveal"><p class="eyebrow">Websites</p><h2>One-time website <em>packages.</em></h2></div>
    <div class="plans">{plans}</div>
    <p class="price-note reveal">All prices in US dollars, excluding taxes. Domain and hosting are bought in your name and billed at cost.</p>
  </div>
</section>

<div class="wrap reveal">
  <div class="panel">
    <p class="eyebrow">Monthly plans</p>
    <h2 style="max-width:760px;margin-bottom:48px">Keep growing <em>every month.</em></h2>
    <div class="gplans">{growth}</div>
    <p class="price-note" style="color:var(--on-dark-70)">No long contracts. Cancel any time with 30 days' notice.</p>
  </div>
</div>

<section id="other">
  <div class="wrap">
    <div class="price-head reveal"><p class="eyebrow">Automation, apps & more</p><h2>Everything <em>else.</em></h2></div>
    <div class="orows">{others}</div>
  </div>
</section>

<section id="faq" style="padding-top:0">
  <div class="wrap faq-grid">
    <div class="reveal">
      <p class="eyebrow">FAQ</p>
      <h2>Pricing, <em>explained.</em></h2>
    </div>
    <div class="reveal">{faqs}</div>
  </div>
</section>

<div class="wrap reveal">
  <div class="panel audit">
    <p class="eyebrow">Not sure what you need?</p>
    <h2>Start with a free audit, and we'll <em style="color:var(--lavender)">recommend a plan.</em></h2>
    <p>We'll look at where you are today and suggest the smallest package that gets you results. No pressure, no obligation.</p>
    <div class="btn-row">
      <a href="#contact" class="btn btn-primary">Get my free audit</a>
      <a href="#" class="btn btn-ghost js-wa">Ask on WhatsApp</a>
    </div>
  </div>
</div>

{contact_section("Get your <em>fixed quote.</em>", "Tell us what you need and we'll send a clear, fixed price within one working day.")}

</main>

{footer(p, False)}

<script src="{p}js/site.js?v={JS_V}"></script>
</body>
</html>
"""


TEAM = [
    # (photo, name, role, profile)
    ("harsh-720.webp", "Harsh Dubey", "Founder",
     "Started Windfall and leads every project from the first call to launch. Writes your quote and makes sure what we build actually brings in customers."),
    ("pratiksha-720.webp", "Pratiksha Pandey", "Client Relations Associate",
     "Your day-to-day contact once we start working together. Answers your questions, sets up calls, shares progress updates and makes sure nothing you ask for slips through."),
    ("dev-720.webp", "Harsh Srivastava", "Lead Developer",
     "Builds and maintains what we ship: websites, online stores, apps, AI chatbots and WhatsApp automations, and keeps them fast, secure and up to date."),
]

VALUES = [
    ("Fixed quotes", "You get a clear price in writing before we start. No hourly meters, no surprise invoices."),
    ("Plain English", "No jargon. You'll always know what we're doing, why we're doing it, and what it changed."),
    ("You own everything", "Your domain, hosting, website and accounts are set up in your name. Nothing is held hostage."),
    ("No lock-in", "Monthly plans have no long contracts. Stay because it's working, not because you're stuck."),
]

OFFICE = "Dwarka Sector 7, New Delhi, India"


def about_page():
    url = f"{SITE}/about"
    p = "./"
    title = "About Windfall | The Team Behind Your Website, SEO & Automation"
    desc = "Meet the team at Windfall, a digital agency in Dwarka, New Delhi. We build websites, online stores, SEO, AI chatbots and WhatsApp automation for growing businesses."

    team = "".join(f"""<article class="member reveal">
  <div class="member-photo"><img src="{p}assets/team/{ph}" alt="{E(n)}, {E(r)} at Windfall" width="720" height="900" loading="lazy"></div>
  <p class="member-role">{E(r)}</p>
  <h3>{E(n)}</h3>
  <p>{E(bio)}</p>
</article>""" for ph, n, r, bio in TEAM)
    values = "".join(f'<div class="inc reveal"><h3>{E(h)}</h3><p>{E(t)}</p></div>' for h, t in VALUES)
    maps = "https://www.google.com/maps/search/?api=1&query=" + OFFICE.replace(" ", "+").replace(",", "%2C")

    schema = {"@context": "https://schema.org", "@type": "AboutPage", "url": url, "name": title,
              "mainEntity": {"@type": "Organization", "name": "Windfall", "url": SITE + "/",
                             "email": "windfalldigital00@gmail.com", "telephone": "+91 96674 45102",
                             "address": {"@type": "PostalAddress", "streetAddress": "Dwarka Sector 7",
                                         "addressLocality": "New Delhi", "addressCountry": "IN"},
                             "founder": {"@type": "Person", "name": TEAM[0][1], "jobTitle": "Founder"}}}
    ld = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>\n'

    return f"""{head(title, desc, url, p, ld)}
<body>

{header(p, "about")}

<main id="top">

<section class="sp-hero center" style="padding-bottom:40px">
  <div class="wrap">
    <p class="eyebrow">About</p>
    <h1 style="margin:0 auto;max-width:960px">Small team. Real people. <em>Real work.</em></h1>
    <p class="lede" style="margin:28px auto 0">Windfall is a digital agency in New Delhi. We build websites, online stores and automations for businesses that want more customers, and we stay around after launch to keep them working.</p>
  </div>
</section>

<section style="padding-top:24px" id="team">
  <div class="wrap">
    <div class="price-head reveal"><p class="eyebrow">The team</p><h2>The people you'll <em>work with.</em></h2></div>
    <div class="team-grid">{team}</div>
  </div>
</section>

<section style="padding-top:0" id="story">
  <div class="wrap split">
    <div class="reveal">
      <p class="eyebrow">Why Windfall</p>
      <h2>One team instead of <em>five vendors.</em></h2>
    </div>
    <div class="reveal story">
      <p>Most businesses end up juggling a web designer, an SEO freelancer, someone for ads and someone else for WhatsApp. Nobody owns the result, and the owner is left connecting the dots.</p>
      <p>We started Windfall to be the one team that handles all of it: the website, the search rankings, the chatbot and the follow-ups, built to work together and judged by one thing, whether it brings you customers.</p>
    </div>
  </div>
</section>

<section style="padding-top:0" id="values">
  <div class="wrap">
    <div class="reveal" style="max-width:720px"><p class="eyebrow">What we believe</p><h2>How we treat <em>every client.</em></h2></div>
    <div class="inc-grid values-grid">{values}</div>
  </div>
</section>

<div class="wrap reveal" id="process">
  <div class="panel">
    <p class="eyebrow">How we work</p>
    <h2 style="max-width:760px">Simple steps. <em>No surprises.</em></h2>
    <div class="steps">
      <div class="step"><span class="num">01</span><h3>Free audit</h3><p>We review your site, SEO and lead flow and send a clear list of what's holding you back.</p></div>
      <div class="step"><span class="num">02</span><h3>Plan &amp; quote</h3><p>A fixed scope, timeline and price. You'll know exactly what you're paying for.</p></div>
      <div class="step"><span class="num">03</span><h3>Design &amp; build</h3><p>You see progress every week and approve each stage before we move on.</p></div>
      <div class="step"><span class="num">04</span><h3>Launch &amp; grow</h3><p>We go live, track results, and keep improving with SEO, automation and support.</p></div>
    </div>
  </div>
</div>

<section id="office">
  <div class="wrap split">
    <div class="reveal">
      <p class="eyebrow">Our office</p>
      <h2>Based in <em>Dwarka,</em> New Delhi.</h2>
    </div>
    <div class="reveal office-card">
      <p class="member-role">Address</p>
      <p class="office-addr">Dwarka Sector 7<br>New Delhi, India</p>
      <div class="btn-row"><a class="btn btn-ghost" href="{maps}" target="_blank" rel="noopener">Open in Google Maps</a><a href="#" class="btn btn-primary js-wa">Message us first</a></div>
    </div>
  </div>
</section>

<div class="wrap reveal">
  <div class="panel audit">
    <p class="eyebrow">Let's talk</p>
    <h2>Tell us about your business, and we'll <em style="color:var(--lavender)">show you what to fix first.</em></h2>
    <p>Start with a free audit of your website, search presence and lead flow. No pressure, no obligation.</p>
    <div class="btn-row">
      <a href="#contact" class="btn btn-primary">Get my free audit</a>
      <a href="#" class="btn btn-ghost js-wa">Ask on WhatsApp</a>
    </div>
  </div>
</div>

{contact_section("Say <em>hello.</em>", "Tell us what you're working on. You'll hear back from a real person on our team within one working day.")}

</main>

{footer(p, False)}

<script src="{p}js/site.js?v={JS_V}"></script>
</body>
</html>
"""


def sitemap():
    urls = [SITE + "/", SITE + "/about", SITE + "/industries", SITE + "/pricing", SITE + "/privacy"] + [f"{SITE}/services/{s['slug']}" for s in SERVICES]
    body = "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n'


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for s in SERVICES:
        (OUT / f"{s['slug']}.html").write_text(service_page(s), encoding="utf-8", newline="\n")
    (ROOT / "pricing.html").write_text(pricing_page(), encoding="utf-8", newline="\n")
    (ROOT / "about.html").write_text(about_page(), encoding="utf-8", newline="\n")
    (ROOT / "industries.html").write_text(industries_page(), encoding="utf-8", newline="\n")
    (ROOT / "privacy.html").write_text(privacy_page(), encoding="utf-8", newline="\n")
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8", newline="\n")
    # hand-edited homepage: only refresh the version tags
    home = ROOT / "index.html"
    page = home.read_bytes().decode("utf-8")
    page = re.sub(r'href="css/site\.css(\?v=\w+)?"', f'href="css/site.css?v={CSS_V}"', page)
    page = re.sub(r'src="js/site\.js(\?v=\w+)?"', f'src="js/site.js?v={JS_V}"', page)
    home.write_bytes(page.encode("utf-8"))
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8", newline="\n")
    print(f"Built {len(SERVICES)} service pages, pricing.html, about.html, industries.html, privacy.html, sitemap.xml and robots.txt")
