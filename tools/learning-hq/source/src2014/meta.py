# McLearn original course. Folder tag 2014 is only a build number; the course id is "mental_wellness".
DIS = ("Educational and awareness content only. McLearn Media is not a healthcare provider, therapist or accredited institution. This course does not diagnose, treat or replace "
       "licensed medical or mental health care. If you or someone else is in immediate crisis in the U.S., call or text 988 (Suicide & Crisis Lifeline) or call 911.")
META = {
    "id": "mental_wellness", "schema": 2,
    "title": "Mental Health and Wellness",
    "tagline": "Understand mental health, cope with hard days, find care and help someone you love.",
    "description": ("A complete McLearn Media course for teens and adults in eight units: understanding mental health, mental fatigue and burnout, common conditions, coping skills, finding care, "
        "supporting someone, mental health at home, school and work, and crisis help with a safety plan. " + DIS),
    "objectives": [
        "Tell a hard day from a health condition, and talk about mental health without shame",
        "Recognize mental fatigue, stress and burnout, and plan rest that works",
        "Describe common conditions, what helps and what not to assume",
        "Use skills for the body, for thoughts and for daily life",
        "Find a professional, ask good questions and look for care that you can afford",
        "Listen so that people feel heard, and care for someone without burning out",
        "Support children, teens and teams",
        "Notice warning signs, take five steps to help, and write a safety and wellness plan"],
    "refs": [
        ["National Institute of Mental Health: Caring for Your Mental Health", "https://www.nimh.nih.gov/health/topics/caring-for-your-mental-health"],
        ["988 Suicide and Crisis Lifeline: What to expect", "https://988lifeline.org/get-help/what-to-expect/"],
        ["National Institute of Mental Health: 5 Action Steps to Help Someone Having Thoughts of Suicide", "https://www.nimh.nih.gov/health/publications/5-action-steps-to-help-someone-having-thoughts-of-suicide"],
        ["World Health Organization: Burn-out an occupational phenomenon", "https://www.who.int/standards/classifications/frequently-asked-questions/burn-out-an-occupational-phenomenon"],
        ["SAMHSA National Helpline", "https://www.samhsa.gov/find-help/helplines/national-helpline"],
        ["EEOC: Depression, PTSD, and Other Mental Health Conditions in the Workplace", "https://www.eeoc.gov/laws/guidance/depression-ptsd-other-mental-health-conditions-workplace-your-legal-rights"]],
    "reviewed": "2026-12-31",
    "reviewStatus": ("Complete McLearn Media course, waiting for review by a licensed mental health professional. Main facts, phone numbers and laws were checked on December 31, 2026 against NIMH, CDC, SAMHSA, 988, "
        "WHO, FDA, EEOC and U.S. Department of Labor pages. It has not been clinically reviewed yet."),
    "legalNotice": {"date": "December 31, 2026", "text": DIS},
    "finalTest": {"count": 40, "note": "A 40-question mixed review of the whole course. Aim for 80 percent. It checks what you learned. It says nothing about your own mental health."},
}
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse
META["legalNotice"]["lessons"] = [l["title"] for u in parse.course() for l in u["lessons"]]
