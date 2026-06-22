"""
AI Career Chatbot Engine

Keyword-matching chatbot with context awareness and suggestion generation.
"""

import random
from .knowledge_base import CAREER_INFO, GENERAL_ADVICE, GREETINGS, FALLBACKS


# Keyword mappings to career topics
CAREER_KEYWORDS = {
    'data science': ['data science', 'data scientist', 'data analysis', 'data analyst', 'analytics', 'big data'],
    'web development': ['web dev', 'web development', 'web developer', 'frontend', 'front-end', 'backend', 'back-end', 'full stack', 'fullstack', 'website'],
    'artificial intelligence': ['ai', 'artificial intelligence', 'machine learning', 'ml', 'deep learning', 'neural network', 'nlp', 'computer vision'],
    'cybersecurity': ['cybersecurity', 'cyber security', 'security', 'hacking', 'ethical hacking', 'penetration testing', 'infosec'],
    'mobile development': ['mobile', 'mobile dev', 'mobile development', 'ios', 'android', 'flutter', 'react native', 'app development', 'mobile app'],
    'devops': ['devops', 'dev ops', 'docker', 'kubernetes', 'ci/cd', 'deployment', 'infrastructure', 'sre'],
    'cloud computing': ['cloud', 'cloud computing', 'aws', 'azure', 'gcp', 'google cloud', 'cloud architect'],
    'ui ux design': ['ui', 'ux', 'ui/ux', 'design', 'user interface', 'user experience', 'figma', 'prototyping'],
}

# Intent keywords
INTENT_KEYWORDS = {
    'skills': ['skill', 'skills', 'learn', 'study', 'knowledge', 'require', 'need', 'know'],
    'salary': ['salary', 'pay', 'money', 'earn', 'earning', 'income', 'compensation', 'wage'],
    'roadmap': ['roadmap', 'path', 'steps', 'how to become', 'how to start', 'getting started', 'plan', 'guide', 'start'],
    'education': ['education', 'degree', 'college', 'university', 'certification', 'course', 'bootcamp', 'training'],
    'description': ['what is', 'what does', 'tell me about', 'explain', 'describe', 'about', 'overview', 'what are'],
    'resources': ['resource', 'resources', 'book', 'course', 'tutorial', 'platform', 'website', 'where to learn'],
}

# Advice keywords
ADVICE_KEYWORDS = {
    'career change': ['career change', 'switch career', 'change career', 'transition', 'switching', 'new career'],
    'interview': ['interview', 'interviews', 'interview tips', 'job interview'],
    'resume': ['resume', 'cv', 'cover letter', 'portfolio'],
    'freelancing': ['freelance', 'freelancing', 'freelancer', 'self-employed', 'independent'],
    'learning': ['how to learn', 'learning tips', 'study tips', 'effective learning', 'learning advice'],
    'salary': ['salary negotiation', 'negotiate salary', 'ask for raise'],
}


def get_response(user_message, session_context=None):
    """
    Process user message and generate a response.

    Args:
        user_message: The user's input string
        session_context: Optional dict for maintaining conversation context

    Returns:
        dict with 'response' text and 'suggestions' list
    """
    message = user_message.lower().strip()

    # Handle greetings
    if is_greeting(message):
        return {
            'response': random.choice(GREETINGS),
            'suggestions': ['Tell me about data science', 'Web development careers', 'AI/ML career path', 'Interview tips'],
        }

    # Handle thanks
    if is_thanks(message):
        return {
            'response': "You're welcome! 😊 Feel free to ask me anything else about careers, skills, or learning paths. I'm here to help!",
            'suggestions': ['Explore more careers', 'Resume tips', 'How to learn effectively'],
        }

    # Try to match a career topic
    career_topic = identify_career(message)

    # Try to match an intent
    intent = identify_intent(message)

    # Try to match a general advice topic
    advice_topic = identify_advice(message)

    # --- Generate response ---

    # Career + Intent match
    if career_topic and intent and career_topic in CAREER_INFO:
        career = CAREER_INFO[career_topic]
        response = format_career_response(career_topic, career, intent)
        suggestions = get_career_suggestions(career_topic, intent)
        return {'response': response, 'suggestions': suggestions}

    # Career match only — give overview
    if career_topic and career_topic in CAREER_INFO:
        career = CAREER_INFO[career_topic]
        response = f"📌 **{career_topic.title()}**\n\n{career['description']}\n\n"
        response += f"💼 **Key Skills:** {career['skills']}\n\n"
        response += f"💰 **Salary Range:** {career['salary']}\n\n"
        response += "Want to know more? Ask about the skills, salary, roadmap, or resources for this career!"
        suggestions = [
            f'Roadmap for {career_topic}',
            f'Resources for {career_topic}',
            f'Education for {career_topic}',
        ]
        return {'response': response, 'suggestions': suggestions}

    # General advice match
    if advice_topic and advice_topic in GENERAL_ADVICE:
        return {
            'response': f"💡 **{advice_topic.title()} Advice:**\n\n{GENERAL_ADVICE[advice_topic]}",
            'suggestions': get_advice_suggestions(advice_topic),
        }

    # Intent-only match (no specific career)
    if intent == 'salary':
        response = "💰 **Salary Overview by Career:**\n\n"
        for name, info in list(CAREER_INFO.items())[:5]:
            response += f"• **{name.title()}:** {info['salary']}\n"
        response += "\nAsk me about a specific career for more details!"
        return {
            'response': response,
            'suggestions': ['Data science salary', 'Web developer salary', 'AI engineer salary'],
        }

    # Compare careers
    if 'compare' in message or 'vs' in message or 'versus' in message or 'difference' in message:
        careers_found = []
        for career_name in CAREER_KEYWORDS:
            for keyword in CAREER_KEYWORDS[career_name]:
                if keyword in message:
                    careers_found.append(career_name)
                    break
        if len(careers_found) >= 2:
            return compare_careers(careers_found[0], careers_found[1])

    # Help command
    if 'help' in message or 'what can you do' in message:
        return {
            'response': "I'm your AI Career Advisor! Here's what I can help with:\n\n"
                       "🎯 **Career Info** — Ask about any tech career\n"
                       "💼 **Skills** — What skills you need\n"
                       "💰 **Salaries** — Salary expectations\n"
                       "🗺️ **Roadmaps** — Step-by-step learning paths\n"
                       "📚 **Resources** — Best learning resources\n"
                       "💡 **Advice** — Interview, resume, freelancing tips\n\n"
                       "Try: 'Tell me about AI careers' or 'How do I start web development?'",
            'suggestions': ['Data science career', 'Interview tips', 'How to learn programming', 'Career change advice'],
        }

    # Fallback
    return {
        'response': random.choice(FALLBACKS),
        'suggestions': ['Tell me about data science', 'Web development skills', 'Career change advice', 'Help'],
    }


def is_greeting(message):
    """Check if message is a greeting."""
    greetings = ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening',
                 'howdy', 'greetings', 'sup', 'what\'s up', 'yo']
    return any(g in message for g in greetings) and len(message.split()) <= 5


def is_thanks(message):
    """Check if message is a thank you."""
    thanks = ['thanks', 'thank you', 'thank u', 'thx', 'appreciate', 'helpful', 'great help']
    return any(t in message for t in thanks)


def identify_career(message):
    """Identify which career the user is asking about."""
    for career, keywords in CAREER_KEYWORDS.items():
        for keyword in keywords:
            if keyword in message:
                return career
    return None


def identify_intent(message):
    """Identify the user's intent."""
    for intent, keywords in INTENT_KEYWORDS.items():
        for keyword in keywords:
            if keyword in message:
                return intent
    return None


def identify_advice(message):
    """Identify which advice topic the user is asking about."""
    for topic, keywords in ADVICE_KEYWORDS.items():
        for keyword in keywords:
            if keyword in message:
                return topic
    return None


def format_career_response(career_name, career, intent):
    """Format a response based on career and intent."""
    title = career_name.title()

    if intent == 'skills':
        return f"💼 **Skills needed for {title}:**\n\n{career['skills']}\n\nThese are the most in-demand skills. Start with the fundamentals and build up gradually!"

    elif intent == 'salary':
        return f"💰 **{title} Salary Range:**\n\n{career['salary']}\n\nSalaries vary by location, company size, and experience. Top tech hubs tend to pay more."

    elif intent == 'roadmap':
        return f"🗺️ **{title} Learning Roadmap:**\n\n{career['roadmap']}\n\nFollow these steps progressively. Don't try to learn everything at once!"

    elif intent == 'education':
        return f"🎓 **Education for {title}:**\n\n{career['education']}"

    elif intent == 'resources':
        return f"📚 **Learning Resources for {title}:**\n\n{career['resources']}\n\nMost of these have free tiers or trials!"

    elif intent == 'description':
        return f"📌 **About {title}:**\n\n{career['description']}"

    else:
        return f"📌 **{title}:**\n\n{career['description']}\n\n💼 Skills: {career['skills']}"


def get_career_suggestions(career_topic, current_intent):
    """Generate follow-up suggestions based on current career and intent."""
    intents = ['skills', 'salary', 'roadmap', 'education', 'resources']
    suggestions = []
    for intent in intents:
        if intent != current_intent:
            suggestions.append(f'{career_topic.title()} {intent}')
        if len(suggestions) >= 3:
            break
    return suggestions


def get_advice_suggestions(current_topic):
    """Generate follow-up suggestions for advice topics."""
    topics = list(GENERAL_ADVICE.keys())
    suggestions = [t.title() + ' tips' for t in topics if t != current_topic][:3]
    suggestions.append('Explore careers')
    return suggestions


def compare_careers(career1, career2):
    """Compare two careers side by side."""
    c1 = CAREER_INFO.get(career1, {})
    c2 = CAREER_INFO.get(career2, {})

    if not c1 or not c2:
        return {
            'response': "I couldn't find enough information to compare those careers. Try asking about specific ones like 'data science vs web development'.",
            'suggestions': ['Data science vs AI', 'Web dev vs mobile dev'],
        }

    response = f"⚡ **{career1.title()} vs {career2.title()}**\n\n"
    response += f"**{career1.title()}:**\n{c1['description']}\n💰 {c1['salary']}\n\n"
    response += f"**{career2.title()}:**\n{c2['description']}\n💰 {c2['salary']}\n\n"
    response += "Both are great career choices! Your decision should be based on your interests and strengths."

    return {
        'response': response,
        'suggestions': [f'{career1.title()} roadmap', f'{career2.title()} roadmap', 'Career change advice'],
    }
