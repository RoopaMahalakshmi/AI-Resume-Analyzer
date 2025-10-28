import re
import string
import PyPDF2
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Technical skills list
TECH_SKILLS = [
    "python", "java", "javascript", "html", "css", "sql", "nosql", "mongodb", "postgresql",
    "mysql", "oracle", "aws", "azure", "gcp", "docker", "kubernetes", "terraform", "jenkins",
    "git", "github", "gitlab", "bitbucket", "jira", "confluence", "agile", "scrum", "kanban",
    "react", "angular", "vue", "node", "express", "django", "flask", "spring", "hibernate",
    "typescript", "php", "ruby", "rails", "c++", "c#", ".net", "scala", "swift", "kotlin",
    "rust", "go", "r", "tableau", "power bi", "excel", "word", "powerpoint", "figma", "sketch",
    "ai", "ml", "deep learning", "nlp", "computer vision", "data analysis", "data science",
    "big data", "hadoop", "spark", "kafka", "elasticsearch", "kibana", "logstash", "grafana",
    "prometheus", "linux", "unix", "windows", "macos", "android", "ios", "mobile development",
    "web development", "backend", "frontend", "full stack", "devops", "sre", "security",
    "networking", "redux", "graphql", "rest api", "soap", "microservices", "architecture",
    "cloud", "serverless", "aws lambda", "azure functions", "firebase", "heroku", "digital ocean",
    "vercel", "netlify", "github actions", "ci/cd", "tdd", "bdd", "unit testing", "integration testing",
    "selenium", "cypress", "jest", "mocha", "pytest", "junit", "webpack", "babel", "sass", "less"
]

# Common job roles
JOB_ROLES = [
    "software engineer", "software developer", "frontend developer", "backend developer",
    "full stack developer", "devops engineer", "site reliability engineer", "data scientist",
    "data engineer", "data analyst", "machine learning engineer", "ai engineer", "cloud engineer",
    "cloud architect", "solution architect", "system architect", "database administrator",
    "network engineer", "security engineer", "product manager", "project manager", "scrum master",
    "technical lead", "engineering manager", "cto", "vp of engineering", "qa engineer",
    "quality assurance", "test engineer", "ui developer", "ux designer", "ui/ux designer",
    "graphic designer", "content writer", "technical writer", "marketing specialist",
    "sales representative", "customer support", "system administrator", "it support",
    "business analyst", "operations manager", "finance manager", "hr manager", "recruiter",
    "mobile developer", "android developer", "ios developer", "game developer", "blockchain developer",
    "web designer", "seo specialist", "digital marketer", "growth hacker", "content strategist"
]

# Education terms
EDUCATION_TERMS = [
    "bachelor", "master", "phd", "doctorate", "bs", "ms", "ba", "ma", "mba", "btech", "mtech",
    "bsc", "msc", "associate", "diploma", "certificate", "university", "college", "school",
    "institute", "academy", "degree", "major", "minor", "concentration", "specialization",
    "graduated", "gpa", "honors", "cum laude", "magna cum laude", "summa cum laude"
]

def extract_text_from_pdf(pdf_path_or_file):
    """Extract text content from a PDF file or BytesIO object"""
    text = ""
    try:
        # Check if the input is a BytesIO object
        if hasattr(pdf_path_or_file, 'read'):
            pdf_reader = PyPDF2.PdfReader(pdf_path_or_file)
        else:
            # If it's a file path
            pdf_reader = PyPDF2.PdfReader(pdf_path_or_file)
            
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            text += page.extract_text()
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
    return text

def preprocess_text(text):
    """Preprocess text by removing punctuation, lowercase, and tokenizing"""
    # Convert to lowercase
    text = text.lower()
    
    # Remove punctuation
    text = re.sub(r'[^\w\s]', ' ', text)
    
    # Tokenize
    tokens = word_tokenize(text)
    
    # Remove stopwords
    stop_words = set(stopwords.words('english'))
    tokens = [token for token in tokens if token not in stop_words]
    
    # Lemmatize
    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(token) for token in tokens]
    
    return tokens

def identify_skills(text):
    """Identify technical skills from resume text"""
    tokens = preprocess_text(text)
    skills = []
    
    # Check for single word skills
    for token in tokens:
        if token.lower() in TECH_SKILLS:
            skills.append(token.lower())
    
    # Check for multi-word skills
    text_lower = text.lower()
    for skill in TECH_SKILLS:
        if ' ' in skill and skill in text_lower:
            skills.append(skill)
    
    # Remove duplicates and sort
    return sorted(list(set(skills)))

def identify_job_roles(text):
    """Identify potential job roles from resume text"""
    text_lower = text.lower()
    roles = []
    
    for role in JOB_ROLES:
        if role in text_lower:
            roles.append(role)
    
    return roles

def extract_education(text):
    """Extract education information from resume text"""
    text_lower = text.lower()
    education_info = []
    
    for term in EDUCATION_TERMS:
        if term in text_lower:
            # Find sentences or sections containing education terms
            matches = re.finditer(
                r'([^.!?]' + term + r'[^.!?][.!?])',
                text_lower,
                re.IGNORECASE
            )
            
            for match in matches:
                education_info.append(match.group(0).strip())
    
    # Remove duplicates
    education_info = list(set(education_info))
    
    # Clean up education info
    cleaned_info = []
    for info in education_info:
        # Remove extra whitespace, newlines, etc.
        cleaned = re.sub(r'\s+', ' ', info).strip()
        if len(cleaned) > 10:  # Only keep substantial entries
            cleaned_info.append(cleaned)
    
    return cleaned_info

def extract_keywords(text):
    """Extract important keywords from resume text"""
    # First, remove email addresses, phone numbers, and URLs from the text
    text = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '', text)  # Remove emails
    text = re.sub(r'\b(?:\+\d{1,2}\s)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}\b', '', text)  # Remove phone numbers
    text = re.sub(r'https?://\S+|www\.\S+', '', text)  # Remove URLs
    text = re.sub(r'\b\d{9,12}\b', '', text)  # Remove numbers that look like IDs or phone numbers
    
    # Remove any capitalized words that are likely names (look for patterns like "Name: John Smith")
    text = re.sub(r'\b(?:Name|Full Name|Full|Candidate)[:\s]+([A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,3})\b', '', text, flags=re.IGNORECASE)
    
    # Remove common name format patterns (First M. Last)
    text = re.sub(r'\b[A-Z][a-z]+\s+(?:[A-Z]\.?\s+)?[A-Z][a-z]+\b', '', text)
    
    # Now tokenize and preprocess
    tokens = preprocess_text(text)
    
    # Define a comprehensive list of common and irrelevant words to filter out
    common_words = [
        # Personal info type words
        "name", "phone", "email", "address", "number", "contact", "born", "birth", "mobile",
        "gmail", "telephone", "cell", "mail", "residence", "street", "avenue", "linkedin",
        "facebook", "twitter", "instagram", "pincode", "zip", "postal", "website", "github",
        "first", "last", "middle", "initial", "applicant", "candidate", "resume", "curriculum",
        "vitae", "cv", "profile", "professional", "personal", "details", "information",
        
        # Common filler words
        "the", "and", "are", "for", "with", "that", "have", "this", "from", "was", "whom",
        "were", "has", "been", "would", "could", "should", "will", "shall", "may", "about",
        "which", "when", "what", "where", "who", "why", "how", "all", "any", "both", "each",
        "few", "more", "most", "some", "such", "only", "then", "than", "very", "ever", "also",
        
        # Common action words
        "used", "made", "done", "get", "got", "take", "took", "went", "come", "came", "see",
        "seen", "give", "gave", "given", "find", "found", "leave", "left", "put", "run", "set",
        
        # Common pronouns
        "me", "my", "mine", "his", "her", "they", "them", "their", "our", "your", 
        
        # Numbers and dates
        "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
        "first", "second", "third", "fourth", "fifth", "january", "february", "march",
        "april", "may", "june", "july", "august", "september", "october", "november",
        "december", "year", "month", "day", "date", "present"
    ]
    
    # Function to check if a token is a personal name (improved heuristic)
    def is_likely_name(token):
        # Check for name-like patterns:
        # - Starts with a capital letter
        # - Not in our skill lists
        # - Not a month or day name
        # - Not a common abbreviation
        return (token[0].isupper() and 
                len(token) > 1 and 
                token.lower() not in TECH_SKILLS and
                not any(token.lower() == s.lower() for s in JOB_ROLES) and
                token.lower() not in ["jan", "feb", "mar", "apr", "jun", "jul", "aug", "sep", "oct", "nov", "dec",
                                     "mon", "tue", "wed", "thu", "fri", "sat", "sun"])
    
    # Count token frequency for tokens that pass the filter
    token_freq = {}
    for token in tokens:
        # Multi-tier filtering
        if (len(token) > 2 and 
            token.lower() not in common_words and 
            not is_likely_name(token) and
            not token.isdigit()):
            # Additional check for likely name patterns
            if not re.match(r'^[A-Z][a-z]+$', token):  # Simple first/last name pattern
                token_freq[token] = token_freq.get(token, 0) + 1
    
    # Sort by frequency
    sorted_tokens = sorted(token_freq.items(), key=lambda x: x[1], reverse=True)
    
    # Get the top keywords, focusing on technical terms
    tech_keywords = []
    general_keywords = []
    
    for token, _ in sorted_tokens:
        if token.lower() in TECH_SKILLS:
            tech_keywords.append(token)
        else:
            general_keywords.append(token)
    
    # Add identified skills to keywords
    skills = identify_skills(text)
    
    # Combine keywords with priority on technical terms
    keywords = tech_keywords + [s for s in skills if s not in tech_keywords] + general_keywords
    
    # Ensure uniqueness and filter out any remaining common words or names
    unique_keywords = []
    for k in keywords:
        if (k.lower() not in [uk.lower() for uk in unique_keywords] and
            k.lower() not in common_words and
            not is_likely_name(k)):
            unique_keywords.append(k)
    
    return unique_keywords[:30]  # Limit to top 30 keywords