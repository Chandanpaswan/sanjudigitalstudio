"""Single source of truth for the studio's services, gallery and booking steps.

Everything here describes what the studio actually offers. Do not add prices,
ratings or review counts here unless they come from real, verified data.
"""

SERVICES = [
    {
        "key": "wedding",
        "title": "Wedding photography",
        "short": "Weddings",
        "image": "img/wedding-1.jpg",
        "alt": "Bride and groom during their wedding ceremony",
        "text": "Natural, cinematic coverage for the moments you will keep returning to.",
    },
    {
        "key": "prewedding",
        "title": "Pre-wedding shoots",
        "short": "Pre-wedding",
        "image": "img/prewedding-1.jpg",
        "alt": "Couple posing outdoors during a pre-wedding shoot",
        "text": "A relaxed outdoor session built around your chemistry and favourite places.",
    },
    {
        "key": "events",
        "title": "Events and receptions",
        "short": "Events",
        "image": "img/reception-1.jpg",
        "alt": "Decorated reception venue with warm lighting",
        "text": "Energetic event coverage that catches the atmosphere as it unfolds.",
    },
    {
        "key": "baby",
        "title": "Baby and maternity",
        "short": "Baby & maternity",
        "image": "img/baby-maternity.jpg",
        "alt": "Gentle maternity and baby portrait",
        "text": "Gentle, expressive portraits for new chapters and growing families.",
    },
    {
        "key": "portrait",
        "title": "Portraits and passports",
        "short": "Portraits",
        "image": "img/portrait-1.jpg",
        "alt": "Studio portrait with soft directional light",
        "text": "Polished portraits and quick, professional passport photos in the studio.",
    },
    {
        "key": "product",
        "title": "Product photography",
        "short": "Product",
        "image": "img/product-1.jpg",
        "alt": "Product photographed on a clean background",
        "text": "Clean, considered images that help your products earn attention online.",
    },
]

SERVICE_BY_KEY = {service["key"]: service for service in SERVICES}
SERVICE_CHOICES = [(service["key"], service["title"]) for service in SERVICES]

GALLERY_ITEMS = [
    {"image": "img/wedding-1.jpg", "title": "Wedding stories", "category": "wedding", "alt": "Bride and groom during their wedding ceremony"},
    {"image": "img/prewedding-1.jpg", "title": "Pre-wedding moments", "category": "prewedding", "alt": "Couple posing outdoors during a pre-wedding shoot"},
    {"image": "img/baby-maternity.jpg", "title": "Baby and maternity", "category": "baby", "alt": "Gentle maternity and baby portrait"},
    {"image": "img/portrait-1.jpg", "title": "Portraits", "category": "portrait", "alt": "Studio portrait with soft directional light"},
    {"image": "img/reception-1.jpg", "title": "Reception details", "category": "events", "alt": "Decorated reception venue with warm lighting"},
    {"image": "img/product-1.jpg", "title": "Product photography", "category": "product", "alt": "Product photographed on a clean background"},
    {"image": "img/portrait-editorial.jpg", "title": "Editorial portrait", "category": "portrait", "alt": "Editorial-style portrait in natural light"},
]

BOOKING_STEPS = [
    ("Share your date", "Tell us the occasion, date and venue through the form, a call or WhatsApp."),
    ("We check availability", "We confirm whether your date is free and talk through what you have in mind."),
    ("Agree the plan", "Coverage, deliverables and pricing are discussed and agreed before you confirm."),
    ("The shoot", "Calm direction on the day, so you can stay present while we take care of the frames."),
    ("Edit and delivery", "We carefully edit your photographs and share the final set with you."),
]
