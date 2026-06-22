"""
AI Career Recommendation Engine

A rule-based recommendation system that analyzes quiz responses
and generates career match scores using weighted scoring algorithms.
"""


# Career database with descriptions and required skills
CAREER_DATABASE = {
    'data_science': {
        'title': 'Data Scientist',
        'icon': 'fa-chart-bar',
        'color': '#4f8ef7',
        'description': 'Analyze complex datasets, build predictive models, and extract actionable insights using statistical methods and machine learning.',
        'skills': ['Python', 'Statistics', 'Machine Learning', 'SQL', 'Data Visualization'],
        'avg_salary': '$95,000 - $150,000',
    },
    'web_dev': {
        'title': 'Full-Stack Web Developer',
        'icon': 'fa-code',
        'color': '#00d4aa',
        'description': 'Build responsive websites and web applications using modern frameworks, databases, and deployment tools.',
        'skills': ['HTML/CSS', 'JavaScript', 'React/Django', 'Databases', 'APIs'],
        'avg_salary': '$70,000 - $130,000',
    },
    'ai_ml': {
        'title': 'AI/ML Engineer',
        'icon': 'fa-brain',
        'color': '#8b5cf6',
        'description': 'Design, develop, and deploy artificial intelligence and machine learning systems that solve real-world problems.',
        'skills': ['Python', 'TensorFlow/PyTorch', 'Deep Learning', 'Mathematics', 'MLOps'],
        'avg_salary': '$110,000 - $170,000',
    },
    'cybersecurity': {
        'title': 'Cybersecurity Analyst',
        'icon': 'fa-shield-alt',
        'color': '#ef4444',
        'description': 'Protect organizations from cyber threats by identifying vulnerabilities, monitoring networks, and implementing security measures.',
        'skills': ['Network Security', 'Ethical Hacking', 'SIEM Tools', 'Risk Assessment', 'Compliance'],
        'avg_salary': '$80,000 - $140,000',
    },
    'mobile_dev': {
        'title': 'Mobile App Developer',
        'icon': 'fa-mobile-alt',
        'color': '#ec4899',
        'description': 'Create native and cross-platform mobile applications for iOS and Android with great user experiences.',
        'skills': ['Flutter/React Native', 'Swift/Kotlin', 'UI/UX', 'APIs', 'App Store Deployment'],
        'avg_salary': '$75,000 - $135,000',
    },
    'devops': {
        'title': 'DevOps Engineer',
        'icon': 'fa-server',
        'color': '#f59e0b',
        'description': 'Bridge development and operations by automating deployments, managing infrastructure, and ensuring system reliability.',
        'skills': ['Docker', 'Kubernetes', 'CI/CD', 'Cloud (AWS/Azure)', 'Linux'],
        'avg_salary': '$90,000 - $150,000',
    },
    'ui_ux': {
        'title': 'UI/UX Designer',
        'icon': 'fa-palette',
        'color': '#14b8a6',
        'description': 'Design intuitive, beautiful user interfaces and craft seamless user experiences through research, prototyping, and testing.',
        'skills': ['Figma', 'User Research', 'Wireframing', 'Prototyping', 'Design Systems'],
        'avg_salary': '$65,000 - $120,000',
    },
    'cloud': {
        'title': 'Cloud Solutions Architect',
        'icon': 'fa-cloud',
        'color': '#06b6d4',
        'description': 'Design and implement scalable cloud architectures, migrate workloads, and optimize cloud infrastructure costs.',
        'skills': ['AWS/Azure/GCP', 'Architecture Design', 'Networking', 'Security', 'Cost Optimization'],
        'avg_salary': '$120,000 - $180,000',
    },
    'game_dev': {
        'title': 'Game Developer',
        'icon': 'fa-gamepad',
        'color': '#a855f7',
        'description': 'Build engaging video games using game engines, 3D graphics, physics simulations, and creative storytelling.',
        'skills': ['Unity/Unreal', 'C#/C++', '3D Modeling', 'Game Design', 'Physics'],
        'avg_salary': '$60,000 - $120,000',
    },
    'blockchain': {
        'title': 'Blockchain Developer',
        'icon': 'fa-link',
        'color': '#f97316',
        'description': 'Develop decentralized applications, smart contracts, and blockchain protocols for the next generation of the web.',
        'skills': ['Solidity', 'Smart Contracts', 'Web3.js', 'Cryptography', 'DeFi'],
        'avg_salary': '$100,000 - $160,000',
    },
}


def analyze_responses(quiz, answers_dict):
    """
    Analyze user's quiz responses and generate career recommendations.

    Args:
        quiz: The Quiz model instance
        answers_dict: Dict of {question_id: choice_id}

    Returns:
        dict with 'scores', 'recommendations', and 'top_career'
    """
    from .models import Choice

    # Collect weighted scores for each career tag
    career_scores = {}
    total_weight = 0

    for question_id, choice_id in answers_dict.items():
        try:
            choice = Choice.objects.get(id=int(choice_id))
            tag = choice.career_tag
            weight = choice.weight

            if tag not in career_scores:
                career_scores[tag] = 0
            career_scores[tag] += weight
            total_weight += weight
        except (Choice.DoesNotExist, ValueError):
            continue

    if total_weight == 0:
        return {
            'scores': {},
            'recommendations': [],
            'top_career': 'Unknown',
        }

    # Calculate percentage scores
    percentage_scores = {}
    for tag, score in career_scores.items():
        percentage_scores[tag] = round((score / total_weight) * 100, 1)

    # Sort by score descending
    sorted_careers = sorted(percentage_scores.items(), key=lambda x: x[1], reverse=True)

    # Build recommendation list (top 3)
    recommendations = []
    for tag, score in sorted_careers[:3]:
        if tag in CAREER_DATABASE:
            career = CAREER_DATABASE[tag]
            recommendations.append({
                'tag': tag,
                'title': career['title'],
                'score': score,
                'description': career['description'],
                'skills': career['skills'],
                'avg_salary': career['avg_salary'],
                'icon': career['icon'],
                'color': career['color'],
            })

    top_career = recommendations[0]['title'] if recommendations else 'Unknown'

    return {
        'scores': percentage_scores,
        'recommendations': recommendations,
        'top_career': top_career,
    }
