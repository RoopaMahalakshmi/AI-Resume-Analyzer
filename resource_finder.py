import logging
import random
from collections import defaultdict

# Define resource categories
RESOURCE_CATEGORIES = [
    'Courses',
    'YouTube Tutorials',
    'Documentation',
    'Books',
    'Articles',
    'Practice Platforms'
]

# Sample resource database organized by keywords
# In a production environment, this would be fetched from a database or API
RESOURCE_DATABASE = {
    # Programming Languages
    'python': {
        'Courses': [
            {
                'title': 'Python for Everybody - Coursera',
                'url': 'https://www.coursera.org/specializations/python',
                'description': 'Learn to Program and Analyze Data with Python'
            },
            {
                'title': 'Complete Python Bootcamp - Udemy',
                'url': 'https://www.udemy.com/course/complete-python-bootcamp/',
                'description': 'Learn Python like a Professional'
            }
        ],
        'YouTube Tutorials': [
            {
                'title': 'Python Tutorial - Python Full Course for Beginners',
                'url': 'https://www.youtube.com/watch?v=_uQrJ0TkZlc',
                'description': 'Programming with Mosh'
            },
            {
                'title': 'Python Tutorial for Beginners - Full Course',
                'url': 'https://www.youtube.com/watch?v=rfscVS0vtbw',
                'description': 'freeCodeCamp.org'
            }
        ],
        'Documentation': [
            {
                'title': 'Python Official Documentation',
                'url': 'https://docs.python.org/3/',
                'description': 'The official Python documentation'
            }
        ],
        'Books': [
            {
                'title': 'Automate the Boring Stuff with Python',
                'url': 'https://automatetheboringstuff.com/',
                'description': 'Practical Programming for Total Beginners'
            }
        ],
        'Practice Platforms': [
            {
                'title': 'Exercism - Python Track',
                'url': 'https://exercism.org/tracks/python',
                'description': 'Solve Python exercises and get mentored'
            },
            {
                'title': 'HackerRank - Python',
                'url': 'https://www.hackerrank.com/domains/python',
                'description': 'Practice Python coding challenges'
            }
        ]
    },
    'java': {
        'Courses': [
            {
                'title': 'Java Programming Masterclass - Udemy',
                'url': 'https://www.udemy.com/course/java-the-complete-java-developer-course/',
                'description': 'Learn Java In-Depth'
            },
            {
                'title': 'Object Oriented Programming in Java - Coursera',
                'url': 'https://www.coursera.org/specializations/object-oriented-programming',
                'description': 'Learn OOP principles with Java'
            }
        ],
        'YouTube Tutorials': [
            {
                'title': 'Java Tutorial for Beginners',
                'url': 'https://www.youtube.com/watch?v=eIrMbAQSU34',
                'description': 'Programming with Mosh'
            }
        ],
        'Documentation': [
            {
                'title': 'Java Documentation',
                'url': 'https://docs.oracle.com/en/java/',
                'description': 'Official Java documentation'
            }
        ]
    },
    'javascript': {
        'Courses': [
            {
                'title': 'The Complete JavaScript Course - Udemy',
                'url': 'https://www.udemy.com/course/the-complete-javascript-course/',
                'description': 'From Zero to Expert!'
            },
            {
                'title': 'JavaScript: Understanding the Weird Parts - Udemy',
                'url': 'https://www.udemy.com/course/understand-javascript/',
                'description': 'Deep dive into JavaScript'
            }
        ],
        'YouTube Tutorials': [
            {
                'title': 'JavaScript Tutorial for Beginners: Learn JavaScript in 1 Hour',
                'url': 'https://www.youtube.com/watch?v=W6NZfCO5SIk',
                'description': 'Programming with Mosh'
            },
            {
                'title': 'JavaScript Programming - Full Course',
                'url': 'https://www.youtube.com/watch?v=jS4aFq5-91M',
                'description': 'freeCodeCamp.org'
            }
        ],
        'Documentation': [
            {
                'title': 'MDN Web Docs - JavaScript',
                'url': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript',
                'description': 'JavaScript references and guides'
            }
        ],
        'Practice Platforms': [
            {
                'title': 'Exercism - JavaScript Track',
                'url': 'https://exercism.org/tracks/javascript',
                'description': 'Solve JavaScript exercises and get mentored'
            }
        ]
    },
    
    # Frameworks & Libraries
    'react': {
        'Courses': [
            {
                'title': 'React - The Complete Guide - Udemy',
                'url': 'https://www.udemy.com/course/react-the-complete-guide-incl-redux/',
                'description': 'Dive in and learn React.js from scratch'
            }
        ],
        'YouTube Tutorials': [
            {
                'title': 'React Tutorial for Beginners',
                'url': 'https://www.youtube.com/watch?v=Ke90Tje7VS0',
                'description': 'Programming with Mosh'
            }
        ],
        'Documentation': [
            {
                'title': 'React Documentation',
                'url': 'https://reactjs.org/docs/getting-started.html',
                'description': 'Official React documentation'
            }
        ]
    },
    'django': {
        'Courses': [
            {
                'title': 'Django for Beginners - Udemy',
                'url': 'https://www.udemy.com/course/django-python/',
                'description': 'Learn Django from the ground up'
            }
        ],
        'YouTube Tutorials': [
            {
                'title': 'Python Django Tutorial',
                'url': 'https://www.youtube.com/watch?v=F5mRW0jo-U4',
                'description': 'freeCodeCamp.org'
            }
        ],
        'Documentation': [
            {
                'title': 'Django Documentation',
                'url': 'https://docs.djangoproject.com/en/stable/',
                'description': 'Official Django documentation'
            }
        ]
    },
    'flask': {
        'Courses': [
            {
                'title': 'REST APIs with Flask and Python - Udemy',
                'url': 'https://www.udemy.com/course/rest-api-flask-and-python/',
                'description': 'Build professional REST APIs with Python, Flask and more'
            }
        ],
        'YouTube Tutorials': [
            {
                'title': 'Flask Tutorial - Full Series',
                'url': 'https://www.youtube.com/watch?v=MwZwr5Tvyxo&list=PL-osiE80TeTs4UjLw5MM6OjgkjFeUxCYH',
                'description': 'Corey Schafer'
            }
        ],
        'Documentation': [
            {
                'title': 'Flask Documentation',
                'url': 'https://flask.palletsprojects.com/',
                'description': 'Official Flask documentation'
            }
        ]
    },
    
    # Data Science & ML
    'machine learning': {
        'Courses': [
            {
                'title': 'Machine Learning - Coursera',
                'url': 'https://www.coursera.org/learn/machine-learning',
                'description': 'Andrew Ng\'s famous machine learning course'
            },
            {
                'title': 'Machine Learning A-Z - Udemy',
                'url': 'https://www.udemy.com/course/machinelearning/',
                'description': 'Hands-On Python & R In Data Science'
            }
        ],
        'YouTube Tutorials': [
            {
                'title': 'Machine Learning for Everybody',
                'url': 'https://www.youtube.com/watch?v=i_LwzRVP7bg',
                'description': 'freeCodeCamp.org'
            }
        ],
        'Books': [
            {
                'title': 'Hands-On Machine Learning with Scikit-Learn and TensorFlow',
                'url': 'https://www.oreilly.com/library/view/hands-on-machine-learning/9781491962282/',
                'description': 'Concepts, Tools, and Techniques to Build Intelligent Systems'
            }
        ]
    },
    'data science': {
        'Courses': [
            {
                'title': 'Data Science Specialization - Coursera',
                'url': 'https://www.coursera.org/specializations/jhu-data-science',
                'description': 'Johns Hopkins University data science specialization'
            }
        ],
        'YouTube Tutorials': [
            {
                'title': 'Data Science Full Course',
                'url': 'https://www.youtube.com/watch?v=ua-CiDNNj30',
                'description': 'Learn Data Science in 10 Hours - Edureka'
            }
        ]
    },
    
    # Web Development
    'web developer': {
        'Courses': [
            {
                'title': 'The Web Developer Bootcamp - Udemy',
                'url': 'https://www.udemy.com/course/the-web-developer-bootcamp/',
                'description': 'The only course you need to learn web development'
            },
            {
                'title': 'The Complete 2023 Web Development Bootcamp - Udemy',
                'url': 'https://www.udemy.com/course/the-complete-web-development-bootcamp/',
                'description': 'Become a Full-Stack Web Developer'
            }
        ],
        'YouTube Tutorials': [
            {
                'title': 'Web Development Full Course - 10 Hours',
                'url': 'https://www.youtube.com/watch?v=Q33KBiDriJY',
                'description': 'Learn Web Development from A to Z - Edureka'
            }
        ],
        'Books': [
            {
                'title': 'Eloquent JavaScript',
                'url': 'https://eloquentjavascript.net/',
                'description': 'A Modern Introduction to Programming'
            }
        ]
    },
    
    # Generic programming resources
    'software developer': {
        'Courses': [
            {
                'title': 'CS50: Introduction to Computer Science - edX',
                'url': 'https://www.edx.org/course/introduction-computer-science-harvardx-cs50x',
                'description': 'Harvard University\'s introduction to computer science'
            }
        ],
        'YouTube Tutorials': [
            {
                'title': 'Software Engineering Basics',
                'url': 'https://www.youtube.com/watch?v=jRUGbKQAgME',
                'description': 'Programming with Mosh'
            }
        ],
        'Books': [
            {
                'title': 'Clean Code: A Handbook of Agile Software Craftsmanship',
                'url': 'https://www.amazon.com/Clean-Code-Handbook-Software-Craftsmanship/dp/0132350882',
                'description': 'By Robert C. Martin (Uncle Bob)'
            }
        ]
    },
    'software engineer': {
        'Courses': [
            {
                'title': 'Software Engineering for Everyone',
                'url': 'https://www.coursera.org/learn/software-engineering-for-everyone',
                'description': 'Learn the fundamentals of software engineering'
            }
        ],
        'Books': [
            {
                'title': 'The Pragmatic Programmer',
                'url': 'https://pragprog.com/titles/tpp20/the-pragmatic-programmer-20th-anniversary-edition/',
                'description': 'Your Journey To Mastery'
            }
        ]
    },
    
    # Default resources (when no specific match is found)
    'default': {
        'Courses': [
            {
                'title': 'CS50: Introduction to Computer Science - edX',
                'url': 'https://www.edx.org/course/introduction-computer-science-harvardx-cs50x',
                'description': 'Harvard University\'s introduction to computer science'
            },
            {
                'title': 'The Odin Project',
                'url': 'https://www.theodinproject.com/',
                'description': 'Free Full Stack Curriculum'
            }
        ],
        'YouTube Tutorials': [
            {
                'title': 'freeCodeCamp.org',
                'url': 'https://www.youtube.com/c/Freecodecamp',
                'description': 'Full courses on various programming topics'
            }
        ],
        'Practice Platforms': [
            {
                'title': 'LeetCode',
                'url': 'https://leetcode.com/',
                'description': 'Practice coding interview questions'
            },
            {
                'title': 'HackerRank',
                'url': 'https://www.hackerrank.com/',
                'description': 'Coding challenges in different domains'
            }
        ]
    }
}

def find_resources(keywords, max_resources_per_category=3):
    """Find relevant resources based on extracted keywords"""
    if not keywords:
        return {category: RESOURCE_DATABASE['default'].get(category, [])[:max_resources_per_category] 
                for category in RESOURCE_CATEGORIES if category in RESOURCE_DATABASE['default']}
    
    # Organize resources by category
    resources_by_category = defaultdict(list)
    
    # Track keywords that matched resources
    matched_keywords = set()
    
    # First, try to find exact matches for keywords
    for keyword in keywords:
        if keyword in RESOURCE_DATABASE:
            for category, items in RESOURCE_DATABASE[keyword].items():
                # Add resources to respective categories
                for item in items:
                    if item not in resources_by_category[category]:
                        resources_by_category[category].append(item)
            matched_keywords.add(keyword)
    
    # If no matches found, try partial matches
    if not matched_keywords:
        for keyword in keywords:
            for db_keyword in RESOURCE_DATABASE:
                # Skip default, as we'll use it as fallback
                if db_keyword == 'default':
                    continue
                    
                if keyword in db_keyword or db_keyword in keyword:
                    for category, items in RESOURCE_DATABASE[db_keyword].items():
                        for item in items:
                            if item not in resources_by_category[category]:
                                resources_by_category[category].append(item)
                    matched_keywords.add(keyword)
    
    # If still no matches, use default resources
    if not matched_keywords:
        for category, items in RESOURCE_DATABASE['default'].items():
            for item in items:
                if item not in resources_by_category[category]:
                    resources_by_category[category].append(item)
    
    # Limit the number of resources per category
    for category in resources_by_category:
        if len(resources_by_category[category]) > max_resources_per_category:
            # Shuffle to get a random selection
            random.shuffle(resources_by_category[category])
            resources_by_category[category] = resources_by_category[category][:max_resources_per_category]
    
    return dict(resources_by_category)
