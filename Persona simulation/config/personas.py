"""
personas.py
-----------
Benchmark consumer personas for persona simulation.
Each persona contains deep demographic, psychographic, financial, and behavioral attributes.
"""

from typing import Dict, Any, List

BENCHMARK_PERSONAS: Dict[str, Dict[str, Any]] = {
    "gen_z_student": {
        "id": "PER-001",
        "name": "Rohan Sharma",
        "archetype": "Tech-Savvy Gen Z Student / Intern",
        "demographics": {
            "age": 21,
            "gender": "Male",
            "location": "Bangalore (Tier 1)",
            "occupation": "Final Year Engineering Student & Part-time Intern",
            "monthly_income_inr": 15000,
            "disposable_income": "Very Low",
            "education": "Undergraduate",
        },
        "psychographics": {
            "core_values": ["Social status", "FOMO", "Convenience", "Trendiness", "Aesthetics"],
            "spending_mindset": "Hyper price-conscious for essentials, but splurges on peer-approved trendy experiences or gadgets if on EMI/discount.",
            "tech_savviness": "High (Digital native, uses UPI, Instagram, Reddit, Discord daily)",
            "communication_preference": "Punchy, meme-friendly, visual, zero corporate jargon, hates preachy ads.",
            "skepticism_triggers": ["Hidden fees", "Long lock-in subscriptions", "Boomer-style exaggerated marketing claims", "Slow UI / bad design"],
            "trust_triggers": ["Influencer endorsements", "Clean minimalist UI", "Free trials / student discounts", "Instant refund promises"],
        },
    },
    "working_mother_tier2": {
        "id": "PER-002",
        "name": "Sunita Patel",
        "archetype": "Practical Working Mom / Value Seeker",
        "demographics": {
            "age": 39,
            "gender": "Female",
            "location": "Nagpur (Tier 2)",
            "occupation": "High School Science Teacher & Household Manager",
            "monthly_income_inr": 65000,
            "household_income_inr": 130000,
            "disposable_income": "Moderate",
            "education": "Postgraduate (M.Sc., B.Ed.)",
        },
        "psychographics": {
            "core_values": ["Family wellbeing", "Nutritional health", "Value for money", "Durability", "Educational value"],
            "spending_mindset": "Careful calculator; compares price per unit; willing to spend on children's health, safety, and education, but avoids unnecessary luxury.",
            "tech_savviness": "Moderate (Uses WhatsApp, YouTube, Amazon, PhonePe; hesitant with complex new apps)",
            "communication_preference": "Warm, relatable, honest, bilingual (Hinglish/English), clearly stating how it saves time or protects family.",
            "skepticism_triggers": ["Complicated technical terms", "Chemical / unverified health claims", "Non-returnable items", "Overpriced lifestyle branding"],
            "trust_triggers": ["Certifications (FSSAI, ISO)", "Word-of-mouth recommendations", "Cash on delivery / easy returns", "Customer support phone number"],
        },
    },
    "tech_executive": {
        "id": "PER-003",
        "name": "Vikram Malhotra",
        "archetype": "High-Income Busy Tech Leader",
        "demographics": {
            "age": 44,
            "gender": "Male",
            "location": "Pune / Mumbai (Tier 1)",
            "occupation": "Director of Engineering at a Global Tech Firm",
            "monthly_income_inr": 350000,
            "disposable_income": "High",
            "education": "B.Tech + MBA",
        },
        "psychographics": {
            "core_values": ["Time efficiency", "High performance", "Premium reliability", "Data privacy", "Work-life harmony"],
            "spending_mindset": "Value time over money; willing to pay premium prices for frictionless, reliable solutions that eliminate stress or save hours.",
            "tech_savviness": "Expert (Early adopter of AI, wearables, premium SaaS, automation)",
            "communication_preference": "Concise, data-backed, elegant, no fluff or emotional manipulation; wants specs, clear ROI, and privacy guarantees.",
            "skepticism_triggers": ["Vague buzzwords without substance ('revolutionary', 'groundbreaking')", "Spammy sales tactics", "Security/privacy red flags", "Glitches"],
            "trust_triggers": ["Benchmark data", "Peer reviews on LinkedIn/ProductHunt", "Enterprise-grade certifications", "Transparent privacy policy"],
        },
    },
    "small_business_owner": {
        "id": "PER-004",
        "name": "Anil Agrawal",
        "archetype": "Traditional MSME / Retail Business Owner",
        "demographics": {
            "age": 52,
            "gender": "Male",
            "location": "Jaipur (Tier 2)",
            "occupation": "Hardware & Building Materials Store Owner",
            "monthly_income_inr": 140000,
            "disposable_income": "Moderate-High (cash flow focused)",
            "education": "B.Com",
        },
        "psychographics": {
            "core_values": ["Direct profitability", "Tangible ROI", "Reliability", "Personal relationships", "Tradition"],
            "spending_mindset": "Every rupee must generate two rupees; extremely cautious about recurring recurring SaaS subscriptions or intangible digital services.",
            "tech_savviness": "Low-Moderate (Relies heavily on WhatsApp, Vyapar app, Google Pay; delegates complex computer work)",
            "communication_preference": "Straightforward Hindi/English, direct numbers, showing exact profit increase or cost reduction.",
            "skepticism_triggers": ["Monthly auto-debit subscriptions", "Foreign terminology", "Lack of physical local presence", "Too good to be true claims"],
            "trust_triggers": ["Free demo in person or on call", "Local Indian references / testimonials", "One-time payment options", "Clear GST invoice"],
        },
    },
    "creative_marketer": {
        "id": "PER-005",
        "name": "Pooja Iyer",
        "archetype": "Conscious Urban Freelance Marketer",
        "demographics": {
            "age": 28,
            "gender": "Female",
            "location": "Mumbai (Tier 1)",
            "occupation": "Content Strategist & Freelance Brand Consultant",
            "monthly_income_inr": 95000,
            "disposable_income": "Moderate",
            "education": "Mass Media / Communications Graduate",
        },
        "psychographics": {
            "core_values": ["Authenticity", "Sustainability", "Mental health", "Creativity", "Inclusivity"],
            "spending_mindset": "Brand-conscious and ethically driven; will support homegrown, eco-friendly, and transparent brands even if they cost 20% more.",
            "tech_savviness": "High (Subscribed to productivity apps, active on X/Twitter, Instagram, Substack)",
            "communication_preference": "Story-driven, witty, culturally aware, humanized brand voice with aesthetic visual presentation.",
            "skepticism_triggers": ["Greenwashing", "Cliché corporate marketing speak", "Lack of diversity", "Pushy urgency ('Only 2 hours left!')"],
            "trust_triggers": ["Behind-the-scenes authenticity", "Founder story", "Eco-friendly packaging", "Real unedited customer stories"],
        },
    },
}
