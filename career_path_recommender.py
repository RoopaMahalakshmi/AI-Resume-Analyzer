import logging
from collections import defaultdict

# Define career paths with required skills and details - this is kept for reference but not used in simplified version
ORIGINAL_CAREER_PATHS = {
    'Data Scientist': {
        'required_skills': [
            'python', 'r', 'sql', 'machine learning', 'statistics', 'data analysis', 
            'pandas', 'numpy', 'scikit-learn', 'sklearn', 'tensorflow', 'pytorch', 
            'deep learning', 'big data', 'data mining', 'data visualization'
        ],
        'description': 'Data Scientists analyze large datasets to extract meaningful insights and build predictive models.',
        'growth_potential': 'High',
        'salary_range': '$90,000 - $150,000',
        'learning_path': 'Start with statistics and Python, then move to machine learning algorithms, and finally specialize in a specific domain.'
    },
    'Machine Learning Engineer': {
        'required_skills': [
            'python', 'c++', 'java', 'machine learning', 'deep learning', 'tensorflow', 
            'pytorch', 'keras', 'neural networks', 'nlp', 'computer vision'
        ],
        'description': 'Machine Learning Engineers design and implement machine learning models and put them into production.',
        'growth_potential': 'Very High',
        'salary_range': '$100,000 - $170,000',
        'learning_path': 'Strengthen computer science fundamentals, then focus on ML frameworks and deployment techniques.'
    },
    'Full Stack Developer': {
        'required_skills': [
            'javascript', 'html', 'css', 'react', 'angular', 'vue', 'node', 'nodejs',
            'express', 'python', 'django', 'flask', 'php', 'laravel', 'ruby', 'rails',
            'sql', 'nosql', 'mongodb', 'postgresql', 'mysql'
        ],
        'description': 'Full Stack Developers work on both client and server sides, handling everything from user interfaces to databases.',
        'growth_potential': 'High',
        'salary_range': '$80,000 - $140,000',
        'learning_path': 'Master frontend technologies, then backend frameworks, and finally databases and API design.'
    },
    'Frontend Developer': {
        'required_skills': [
            'javascript', 'html', 'css', 'react', 'angular', 'vue', 'jquery', 'bootstrap',
            'sass', 'less', 'typescript'
        ],
        'description': 'Frontend Developers create user interfaces and focus on the client-side of web applications.',
        'growth_potential': 'Moderate to High',
        'salary_range': '$70,000 - $130,000',
        'learning_path': 'Start with HTML/CSS, then JavaScript fundamentals, and finally modern frameworks like React or Vue.'
    },
    'Backend Developer': {
        'required_skills': [
            'python', 'java', 'c#', 'nodejs', 'php', 'ruby', 'go', 'django', 'flask',
            'spring', 'express', 'laravel', 'rails', 'sql', 'nosql', 'mongodb', 
            'postgresql', 'mysql', 'api'
        ],
        'description': 'Backend Developers build server-side logic, APIs, and databases to power web applications.',
        'growth_potential': 'High',
        'salary_range': '$80,000 - $140,000',
        'learning_path': 'Focus on a backend language, then database design, and finally API architecture and security.'
    },
    'DevOps Engineer': {
        'required_skills': [
            'linux', 'bash', 'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins',
            'terraform', 'ansible', 'ci/cd', 'cicd', 'git', 'monitoring', 'automation'
        ],
        'description': 'DevOps Engineers bridge development and operations, automating processes and ensuring reliable deployments.',
        'growth_potential': 'Very High',
        'salary_range': '$90,000 - $160,000',
        'learning_path': 'Learn Linux administration, then containerization, and finally cloud platforms and infrastructure as code.'
    },
    'Cloud Architect': {
        'required_skills': [
            'aws', 'azure', 'gcp', 'cloud', 'kubernetes', 'docker', 'terraform', 
            'infrastructure', 'networking', 'security', 'microservices'
        ],
        'description': 'Cloud Architects design and implement cloud-based solutions and infrastructure.',
        'growth_potential': 'Very High',
        'salary_range': '$110,000 - $180,000',
        'learning_path': 'Start with general cloud knowledge, then focus on a specific platform, and finally advanced networking and security.'
    },
    'Data Engineer': {
        'required_skills': [
            'python', 'sql', 'nosql', 'hadoop', 'spark', 'kafka', 'etl', 'data warehousing',
            'big data', 'data modeling', 'data pipeline'
        ],
        'description': 'Data Engineers build and maintain data pipelines and infrastructure for data science applications.',
        'growth_potential': 'High',
        'salary_range': '$100,000 - $160,000',
        'learning_path': 'Master database systems, then ETL processes, and finally distributed computing frameworks.'
    },
    'Security Engineer': {
        'required_skills': [
            'security', 'network security', 'penetration testing', 'encryption', 'firewall',
            'ethical hacking', 'threat analysis', 'vulnerability assessment', 'compliance'
        ],
        'description': 'Security Engineers protect systems from cyber threats and develop security protocols.',
        'growth_potential': 'Very High',
        'salary_range': '$90,000 - $160,000',
        'learning_path': 'Start with network security fundamentals, then learn about common vulnerabilities, and finally focus on threat detection and prevention.'
    },
    'Mobile Developer': {
        'required_skills': [
            'android', 'ios', 'swift', 'kotlin', 'objective-c', 'java', 'react native',
            'flutter', 'mobile', 'ui/ux'
        ],
        'description': 'Mobile Developers create applications for iOS and Android platforms.',
        'growth_potential': 'Moderate to High',
        'salary_range': '$80,000 - $140,000',
        'learning_path': 'Choose a platform (iOS or Android) or cross-platform framework, learn UI/UX design principles, and focus on app optimization.'
    },
    'Product Manager': {
        'required_skills': [
            'product management', 'agile', 'scrum', 'project management', 'user research',
            'wireframing', 'roadmap', 'stakeholder management', 'analytics'
        ],
        'description': 'Product Managers oversee product development, defining features and coordinating with stakeholders.',
        'growth_potential': 'High',
        'salary_range': '$90,000 - $170,000',
        'learning_path': 'Develop technical knowledge in your product area, then focus on user research and agile methodologies.'
    },
    'UX/UI Designer': {
        'required_skills': [
            'ui design', 'ux design', 'wireframing', 'prototyping', 'user research',
            'usability testing', 'figma', 'sketch', 'adobe xd'
        ],
        'description': 'UX/UI Designers create intuitive, user-friendly interfaces and experiences for digital products.',
        'growth_potential': 'Moderate to High',
        'salary_range': '$70,000 - $130,000',
        'learning_path': 'Build a foundation in visual design principles, then learn UX research methods, and finally master prototyping tools.'
    }
}

def recommend_career_paths(skills, top_n=3):
    """
    Recommend career paths based on identified skills
    
    Args:
        skills (list): List of skills identified in the resume
        top_n (int): Number of top career paths to recommend
        
    Returns:
        list: List of dictionaries containing career path recommendations
    """
    logging.debug(f"Skills for career recommendations: {skills}")
    
    # Define all possible career paths with their associated skills
    all_career_paths = [
        {
            'title': 'Software Developer',
            'score': 95,
            'skill_keywords': ['python', 'java', 'programming', 'javascript', 'development', 'code', 'coding', 'developer', 'software'],
            'matching_skills': ['python', 'java', 'programming'],
            'missing_skills': ['javascript', 'html', 'css', 'git', 'sql'],
            'description': 'Software Developers design, build, and maintain computer programs and applications, using programming languages and development tools to create solutions for various needs.',
            'growth_potential': 'High',
            'salary_range': '$70,000 - $120,000',
            'learning_path': 'Start with core programming concepts, then learn web technologies, and finally focus on software architecture and design patterns.'
        },
        {
            'title': 'Data Scientist',
            'score': 92,
            'skill_keywords': ['python', 'statistics', 'machine learning', 'data', 'analysis', 'analytics', 'ml', 'ai', 'sklearn', 'tensorflow'],
            'matching_skills': ['python', 'statistics', 'machine learning'],
            'missing_skills': ['r', 'sql', 'tensorflow', 'deep learning', 'data visualization'],
            'description': 'Data Scientists analyze large datasets to extract meaningful insights and build predictive models using statistics and machine learning.',
            'growth_potential': 'Very High',
            'salary_range': '$90,000 - $150,000',
            'learning_path': 'Start with statistics and Python, then move to machine learning algorithms, and finally specialize in a specific domain.'
        },
        {
            'title': 'Machine Learning Engineer',
            'score': 88,
            'skill_keywords': ['python', 'algorithm', 'data', 'machine learning', 'ai', 'artificial intelligence', 'ml', 'neural network'],
            'matching_skills': ['python', 'algorithm', 'data'],
            'missing_skills': ['tensorflow', 'pytorch', 'neural networks', 'deep learning', 'model deployment'],
            'description': 'Machine Learning Engineers design and implement machine learning models and put them into production environments.',
            'growth_potential': 'Very High',
            'salary_range': '$100,000 - $160,000',
            'learning_path': 'Strengthen computer science fundamentals, then focus on ML frameworks and deployment techniques.'
        },
        {
            'title': 'Data Analyst',
            'score': 87,
            'skill_keywords': ['python', 'data', 'analysis', 'analytics', 'excel', 'sql', 'tableau', 'visualization', 'statistics'],
            'matching_skills': ['python', 'data', 'analysis'],
            'missing_skills': ['sql', 'excel', 'tableau', 'statistics', 'visualization'],
            'description': 'Data Analysts collect, process, and analyze data to help organizations make better decisions, using tools and techniques to identify patterns and insights.',
            'growth_potential': 'Moderate to High',
            'salary_range': '$65,000 - $95,000',
            'learning_path': 'Begin with data manipulation and visualization tools, then learn statistical methods, and finally advance to predictive analytics.'
        },
        {
            'title': 'Full-Stack Web Developer',
            'score': 85,
            'skill_keywords': ['java', 'programming', 'javascript', 'html', 'css', 'react', 'node', 'web', 'frontend', 'backend'],
            'matching_skills': ['java', 'programming', 'technology'],
            'missing_skills': ['javascript', 'html', 'css', 'react', 'node.js'],
            'description': 'Full-Stack Developers work on both client and server sides of web applications, handling everything from user interfaces to databases.',
            'growth_potential': 'High',
            'salary_range': '$80,000 - $130,000',
            'learning_path': 'Master frontend technologies, then backend frameworks, and finally databases and API design.'
        },
        {
            'title': 'Cloud Solutions Architect',
            'score': 82,
            'skill_keywords': ['programming', 'technology', 'computer', 'aws', 'azure', 'cloud', 'architecture', 'infrastructure'],
            'matching_skills': ['programming', 'technology', 'computer'],
            'missing_skills': ['aws', 'azure', 'kubernetes', 'docker', 'terraform'],
            'description': 'Cloud Architects design and implement cloud-based solutions, infrastructure, and migration strategies for organizations.',
            'growth_potential': 'Very High',
            'salary_range': '$110,000 - $180,000',
            'learning_path': 'Start with general cloud knowledge, then focus on a specific platform, and finally advanced networking and security.'
        },
        {
            'title': 'DevOps Engineer',
            'score': 80,
            'skill_keywords': ['technology', 'computer', 'programming', 'linux', 'docker', 'kubernetes', 'ci/cd', 'automation'],
            'matching_skills': ['technology', 'computer', 'programming'],
            'missing_skills': ['docker', 'kubernetes', 'ci/cd', 'automation', 'linux'],
            'description': 'DevOps Engineers bridge development and operations, automating processes and ensuring reliable deployments.',
            'growth_potential': 'Very High',
            'salary_range': '$90,000 - $160,000',
            'learning_path': 'Learn Linux administration, then containerization, and finally cloud platforms and infrastructure as code.'
        },
        {
            'title': 'Mobile App Developer',
            'score': 78,
            'skill_keywords': ['java', 'programming', 'technology', 'android', 'ios', 'mobile', 'app', 'swift', 'kotlin'],
            'matching_skills': ['java', 'programming', 'technology'],
            'missing_skills': ['android', 'ios', 'swift', 'kotlin', 'react native'],
            'description': 'Mobile App Developers create applications for iOS and Android platforms, focusing on user experience and device compatibility.',
            'growth_potential': 'High',
            'salary_range': '$75,000 - $130,000',
            'learning_path': 'Choose a platform (iOS or Android) or cross-platform framework, learn UI/UX design principles, and focus on app optimization.'
        }
    ]
    
    # If no skills are provided, return default recommendations
    if not skills or len(skills) == 0:
        # Return the three default career options
        return all_career_paths[:3]
    
    # Convert all skills to lowercase for better matching
    lowercase_skills = [skill.lower() for skill in skills if skill]
    
    # Priority matches for key programming languages: Python and Java
    priority_matches = []
    
    # If Python or Java are in the skills, immediately prioritize related careers
    if any(lang in lowercase_skills for lang in ['python', 'python3']):
        # Add Python-focused careers
        python_careers = [
            career for career in all_career_paths 
            if 'python' in career['skill_keywords']
        ]
        priority_matches.extend(python_careers)
    
    if any(lang in lowercase_skills for lang in ['java', 'javase', 'javaee']):
        # Add Java-focused careers
        java_careers = [
            career for career in all_career_paths 
            if 'java' in career['skill_keywords'] and career not in priority_matches
        ]
        priority_matches.extend(java_careers)
    
    # If we've found priority matches, return them (up to top_n)
    if priority_matches:
        logging.debug(f"Found {len(priority_matches)} priority matches based on Python/Java")
        unique_matches = []
        for career in priority_matches:
            if career not in unique_matches:
                unique_matches.append(career)
                
        if len(unique_matches) >= top_n:
            return unique_matches[:top_n]
    
    # If we don't have enough priority matches, try to match on other skills
    scored_careers = []
    
    for career in all_career_paths:
        # Skip careers already in priority matches
        if career in priority_matches:
            continue
            
        skill_match_count = 0
        for skill in lowercase_skills:
            if skill in [keyword.lower() for keyword in career['skill_keywords']]:
                skill_match_count += 1
                
        if skill_match_count > 0:
            # Calculate a score based on how many skills matched
            match_score = (skill_match_count / len(career['skill_keywords'])) * 100
            scored_careers.append((career, match_score))
    
    # Sort careers by match score (highest first)
    scored_careers.sort(key=lambda x: x[1], reverse=True)
    
    # Combine priority matches with other matches
    final_recommendations = priority_matches.copy()
    
    # Add other matching careers
    for career, score in scored_careers:
        if career not in final_recommendations:
            final_recommendations.append(career)
    
    # If we don't have enough recommendations yet, add remaining careers
    if len(final_recommendations) < top_n:
        for career in all_career_paths:
            if career not in final_recommendations:
                final_recommendations.append(career)
    
    # Ensure we always return at least top_n careers (or all if fewer)
    return final_recommendations[:top_n]