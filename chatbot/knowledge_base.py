"""
Career Knowledge Base

Contains career information, advice, and responses for the chatbot.
"""

CAREER_INFO = {
    'data science': {
        'description': 'Data Science involves analyzing large datasets to discover patterns, build predictive models, and help organizations make data-driven decisions.',
        'skills': 'Python, R, SQL, Statistics, Machine Learning, Data Visualization (Matplotlib, Tableau), Pandas, NumPy, Scikit-learn',
        'salary': 'Entry: $65,000-$85,000 | Mid: $95,000-$130,000 | Senior: $140,000-$180,000',
        'education': 'A bachelor\'s degree in CS, Math, or Statistics is common. Many data scientists also have master\'s degrees. Online certifications from Coursera, edX, or DataCamp can also help.',
        'roadmap': '1. Learn Python & SQL basics\n2. Study Statistics & Probability\n3. Learn Pandas & NumPy\n4. Study Machine Learning (Scikit-learn)\n5. Practice with Kaggle competitions\n6. Learn Data Visualization\n7. Build portfolio projects\n8. Apply for internships/jobs',
        'resources': 'Kaggle.com, Coursera (Andrew Ng\'s ML course), DataCamp, "Python for Data Analysis" book',
    },
    'web development': {
        'description': 'Web Development involves building websites and web applications. Front-end focuses on user interfaces, back-end handles server logic, and full-stack covers both.',
        'skills': 'HTML, CSS, JavaScript, React/Vue/Angular, Node.js/Django/Flask, SQL/NoSQL databases, Git, REST APIs, responsive design',
        'salary': 'Entry: $55,000-$75,000 | Mid: $80,000-$120,000 | Senior: $130,000-$160,000',
        'education': 'Self-taught developers are common! A CS degree helps but isn\'t required. Bootcamps like freeCodeCamp, The Odin Project, or paid bootcamps are popular paths.',
        'roadmap': '1. Learn HTML & CSS\n2. Master JavaScript fundamentals\n3. Learn a front-end framework (React)\n4. Study back-end (Node.js or Django)\n5. Learn databases (SQL & MongoDB)\n6. Build full-stack projects\n7. Learn Git & deployment\n8. Create portfolio & apply',
        'resources': 'freeCodeCamp.org, The Odin Project, MDN Web Docs, Udemy, "Eloquent JavaScript" book',
    },
    'artificial intelligence': {
        'description': 'AI/ML Engineering involves designing, building, and deploying machine learning models and AI systems that can learn from data and make predictions or decisions.',
        'skills': 'Python, TensorFlow, PyTorch, Deep Learning, NLP, Computer Vision, Mathematics (Linear Algebra, Calculus), MLOps, Cloud Computing',
        'salary': 'Entry: $80,000-$110,000 | Mid: $120,000-$160,000 | Senior: $170,000-$220,000+',
        'education': 'Typically requires a strong background in mathematics and CS. Master\'s or PhD is common but not always required. Online courses and research papers are essential.',
        'roadmap': '1. Strong Python fundamentals\n2. Study Mathematics (Linear Algebra, Calculus, Probability)\n3. Learn Machine Learning basics\n4. Study Deep Learning (Neural Networks)\n5. Specialize (NLP, Computer Vision, or Reinforcement Learning)\n6. Learn MLOps & deployment\n7. Contribute to open-source AI projects\n8. Build AI portfolio',
        'resources': 'fast.ai, DeepLearning.AI (Andrew Ng), Stanford CS229, Papers With Code, Hugging Face',
    },
    'cybersecurity': {
        'description': 'Cybersecurity focuses on protecting computer systems, networks, and data from digital attacks, unauthorized access, and other security threats.',
        'skills': 'Network Security, Ethical Hacking, Penetration Testing, SIEM Tools, Firewalls, Cryptography, Risk Assessment, Compliance (GDPR, HIPAA)',
        'salary': 'Entry: $60,000-$80,000 | Mid: $90,000-$130,000 | Senior: $140,000-$180,000',
        'education': 'A CS or IT degree is helpful. Certifications like CompTIA Security+, CEH (Certified Ethical Hacker), CISSP are highly valued in this field.',
        'roadmap': '1. Learn networking fundamentals (TCP/IP, DNS)\n2. Study Linux and command line\n3. Get CompTIA Security+ certification\n4. Learn ethical hacking basics\n5. Practice on TryHackMe/HackTheBox\n6. Study incident response\n7. Get specialized certifications (CEH, OSCP)\n8. Build a home lab',
        'resources': 'TryHackMe.com, HackTheBox, Cybrary, CompTIA study guides, OWASP.org',
    },
    'mobile development': {
        'description': 'Mobile App Development involves creating applications for smartphones and tablets, either for iOS, Android, or cross-platform.',
        'skills': 'Swift (iOS), Kotlin (Android), Flutter, React Native, UI/UX principles, REST APIs, App Store guidelines, Firebase',
        'salary': 'Entry: $60,000-$80,000 | Mid: $90,000-$125,000 | Senior: $130,000-$165,000',
        'education': 'A CS degree helps but many mobile developers are self-taught. Apple and Google provide excellent free documentation and courses.',
        'roadmap': '1. Choose your path: Native (Swift/Kotlin) or Cross-platform (Flutter/React Native)\n2. Learn the fundamentals of your chosen language\n3. Study UI/UX design principles\n4. Build simple apps (todo, weather)\n5. Learn API integration\n6. Study state management\n7. Build complex apps\n8. Publish to App Store/Play Store',
        'resources': 'Apple Developer docs, Android Developer docs, Flutter.dev, React Native docs, Udemy courses',
    },
    'devops': {
        'description': 'DevOps bridges software development and IT operations. It focuses on automating deployments, managing infrastructure, and ensuring reliable, scalable systems.',
        'skills': 'Docker, Kubernetes, CI/CD (Jenkins, GitHub Actions), Cloud (AWS/Azure/GCP), Linux, Terraform, Ansible, Monitoring (Prometheus, Grafana)',
        'salary': 'Entry: $70,000-$90,000 | Mid: $100,000-$140,000 | Senior: $150,000-$190,000',
        'education': 'CS or IT degree recommended. AWS/Azure/GCP certifications are very valuable. Hands-on experience is highly prized.',
        'roadmap': '1. Master Linux fundamentals\n2. Learn scripting (Bash, Python)\n3. Study networking basics\n4. Learn Docker containerization\n5. Study CI/CD pipelines\n6. Learn cloud platforms (AWS)\n7. Study Kubernetes orchestration\n8. Get cloud certifications',
        'resources': 'Linux Academy, AWS free tier, Docker docs, KodeKloud, "The Phoenix Project" book',
    },
    'cloud computing': {
        'description': 'Cloud Computing involves designing, deploying, and managing applications and services on cloud platforms like AWS, Azure, and Google Cloud.',
        'skills': 'AWS/Azure/GCP, Architecture Design, Networking, Security, Serverless, Containers, Cost Optimization, IaC (Terraform)',
        'salary': 'Entry: $80,000-$100,000 | Mid: $120,000-$160,000 | Senior: $170,000-$210,000',
        'education': 'Cloud certifications (AWS Solutions Architect, Azure Administrator, GCP Professional) are extremely valued. CS/IT degree is beneficial.',
        'roadmap': '1. Learn networking & OS fundamentals\n2. Choose a cloud platform (AWS recommended)\n3. Get Associate-level certification\n4. Build projects using cloud services\n5. Study architecture patterns\n6. Learn Infrastructure as Code\n7. Get Professional-level certification\n8. Specialize in an area',
        'resources': 'AWS Skill Builder, Microsoft Learn, Google Cloud training, A Cloud Guru, Whizlabs',
    },
    'ui ux design': {
        'description': 'UI/UX Design focuses on creating intuitive, beautiful user interfaces and crafting seamless user experiences through research, prototyping, and usability testing.',
        'skills': 'Figma, Adobe XD, User Research, Wireframing, Prototyping, Design Systems, Typography, Color Theory, Usability Testing',
        'salary': 'Entry: $55,000-$70,000 | Mid: $80,000-$110,000 | Senior: $120,000-$150,000',
        'education': 'Design degrees help but aren\'t required. Google\'s UX Design Certificate on Coursera is a popular entry point. Portfolio matters more than degree.',
        'roadmap': '1. Study design fundamentals\n2. Learn Figma\n3. Study UX research methods\n4. Practice wireframing\n5. Create interactive prototypes\n6. Study accessibility (WCAG)\n7. Build a design portfolio\n8. Take on freelance projects',
        'resources': 'Google UX Design Certificate, Figma tutorials, Nielsen Norman Group, Dribbble, Behance',
    },
}

# General career advice
GENERAL_ADVICE = {
    'career change': 'Thinking about a career change? Here are some tips:\n\n1. Identify your transferable skills\n2. Research your target field thoroughly\n3. Start learning the required skills (online courses, bootcamps)\n4. Build projects to showcase your abilities\n5. Network with professionals in the field\n6. Consider freelancing to gain experience\n7. Update your resume to highlight relevant skills\n\nRemember: Many successful professionals changed careers. It\'s never too late!',

    'interview': 'Here are some tech interview tips:\n\n1. Practice coding problems on LeetCode/HackerRank\n2. Study system design concepts\n3. Prepare STAR-format answers for behavioral questions\n4. Research the company thoroughly\n5. Prepare thoughtful questions to ask\n6. Practice mock interviews with peers\n7. Review your projects and be ready to discuss them\n8. Stay calm and think out loud',

    'resume': 'Resume tips for tech careers:\n\n1. Keep it to 1-2 pages\n2. Lead with a strong summary statement\n3. Highlight technical skills prominently\n4. Include links to GitHub, portfolio, or LinkedIn\n5. Quantify achievements (e.g., "Reduced load time by 40%")\n6. Tailor your resume for each application\n7. Use action verbs (built, designed, implemented)\n8. Include relevant projects if lacking experience',

    'freelancing': 'Getting started with freelancing:\n\n1. Choose your niche (web dev, design, data analysis)\n2. Build a strong portfolio\n3. Start with platforms like Upwork, Fiverr, or Toptal\n4. Set competitive but fair rates\n5. Deliver quality work and get good reviews\n6. Network and ask for referrals\n7. Gradually increase your rates as you gain experience',

    'learning': 'Tips for effective learning:\n\n1. Set clear, specific goals\n2. Follow structured learning paths\n3. Practice with real projects, not just tutorials\n4. Join communities (Discord, Reddit, forums)\n5. Teach others what you learn\n6. Take breaks — avoid burnout\n7. Track your progress\n8. Consistency beats intensity — learn a bit daily',

    'salary': 'Salary negotiation tips:\n\n1. Research market rates on Glassdoor, Levels.fyi\n2. Know your worth — list your achievements\n3. Let the employer make the first offer\n4. Consider total compensation (benefits, equity, remote work)\n5. Practice negotiation conversations\n6. Be confident but professional\n7. Get the offer in writing',
}

# Greeting responses
GREETINGS = [
    "Hello! 👋 I'm your AI Career Advisor. I can help you with:\n\n• Career information & advice\n• Salary expectations\n• Required skills for different careers\n• Learning roadmaps\n• Interview & resume tips\n\nWhat would you like to know about?",
]

# Fallback responses
FALLBACKS = [
    "I'm not sure I understand that. I can help you with career information, skills advice, salary expectations, and learning roadmaps. Try asking me about a specific career like 'Tell me about data science' or 'What skills do I need for web development?'",
    "Hmm, I didn't quite catch that. Here are some things you can ask me:\n• Tell me about [career name]\n• What skills do I need for [career]?\n• What's the salary for [career]?\n• How do I learn [career]?\n• Tips for interviews/resume/freelancing",
    "I'm still learning! Try asking me about specific careers, skills, salaries, or career advice topics. For example: 'What does a data scientist do?' or 'How do I get into cybersecurity?'",
]
