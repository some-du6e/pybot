"""Common misspellings of job-search words, so work knowledge entries still match.
Only non-words are listed ("carer" and "resumé"-style accents are left alone)."""

REPLACE = {
    "interveiw": "interview", "intervew": "interview", "interiew": "interview", "inteview": "interview",
    "interveiws": "interviews", "intervews": "interviews",
    "carrer": "career", "carreer": "career", "carear": "career", "carrers": "careers", "carreers": "careers",
    "sallary": "salary", "salery": "salary", "salry": "salary",
    "promtion": "promotion", "promostion": "promotion",
    "certifcation": "certification", "certfication": "certification", "certificaton": "certification",
    "certifcations": "certifications", "certfications": "certifications",
    "reccomendation": "recommendation", "recomendation": "recommendation",
    "proffesional": "professional", "profesional": "professional", "proffessional": "professional",
    "intership": "internship", "interships": "internships", "internshp": "internship",
    "employeer": "employer", "emplyer": "employer", "resignaton": "resignation", "resignition": "resignation",
    "coverletter": "cover letter", "jobhunting": "job hunting", "jobsearch": "job search",
    "fulltime": "full time", "parttime": "part time",
}
