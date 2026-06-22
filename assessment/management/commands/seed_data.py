"""
Management command to seed the database with quizzes, questions, and career paths.
Run with: python manage.py seed_data
"""

from django.core.management.base import BaseCommand
from assessment.models import Quiz, Question, Choice
from roadmap.models import CareerPath, Milestone


class Command(BaseCommand):
    help = 'Seeds the database with skill assessment quizzes and career path roadmaps'

    def handle(self, *args, **options):
        self.stdout.write('[*] Seeding database...\n')

        self._create_quizzes()
        self._create_career_paths()

        self.stdout.write(self.style.SUCCESS('\n[OK] Database seeded successfully!'))

    def _create_quizzes(self):
        """Create skill assessment quizzes with questions and choices."""

        # --- Quiz 1: Technical Aptitude Assessment ---
        quiz1, created = Quiz.objects.get_or_create(
            title='Technical Aptitude Assessment',
            defaults={
                'description': 'Discover which technical career aligns best with your problem-solving style, interests, and natural abilities.',
                'career_category': 'Technical Skills',
            }
        )
        if not created:
            self.stdout.write('  Quiz 1 already exists, skipping...')
        else:
            self.stdout.write('  [+] Created Quiz: Technical Aptitude Assessment')
            questions_data = [
                {
                    'text': 'When faced with a complex problem, what is your first instinct?',
                    'choices': [
                        ('Break it down into data and look for patterns', 'data_science', 3),
                        ('Build a prototype or working solution quickly', 'web_dev', 3),
                        ('Research mathematical models that could solve it', 'ai_ml', 3),
                        ('Identify potential security vulnerabilities', 'cybersecurity', 3),
                        ('Design an automated workflow to handle it', 'devops', 3),
                    ]
                },
                {
                    'text': 'Which type of project excites you the most?',
                    'choices': [
                        ('Analyzing customer behavior from millions of records', 'data_science', 3),
                        ('Building a beautiful, interactive website', 'web_dev', 3),
                        ('Teaching a computer to recognize images', 'ai_ml', 3),
                        ('Finding and fixing security flaws in a system', 'cybersecurity', 3),
                        ('Creating a mobile app used by thousands', 'mobile_dev', 3),
                    ]
                },
                {
                    'text': 'Which subject did you enjoy most in school?',
                    'choices': [
                        ('Statistics and probability', 'data_science', 2),
                        ('Art and creative projects', 'ui_ux', 3),
                        ('Advanced mathematics', 'ai_ml', 2),
                        ('Computer networking and systems', 'cybersecurity', 2),
                        ('Physics and engineering', 'game_dev', 2),
                    ]
                },
                {
                    'text': 'How do you prefer to work?',
                    'choices': [
                        ('Diving deep into spreadsheets and data', 'data_science', 2),
                        ('Seeing visual results of my work immediately', 'web_dev', 2),
                        ('Running experiments and testing hypotheses', 'ai_ml', 2),
                        ('Working in a high-stakes, security-critical environment', 'cybersecurity', 2),
                        ('Automating repetitive processes', 'devops', 3),
                    ]
                },
                {
                    'text': 'Which tool would you be most excited to learn?',
                    'choices': [
                        ('Jupyter Notebooks and Pandas', 'data_science', 3),
                        ('React.js or Django', 'web_dev', 3),
                        ('TensorFlow or PyTorch', 'ai_ml', 3),
                        ('Wireshark or Metasploit', 'cybersecurity', 3),
                        ('Docker and Kubernetes', 'devops', 3),
                    ]
                },
                {
                    'text': 'What kind of impact do you want your work to have?',
                    'choices': [
                        ('Help businesses make better decisions with data', 'data_science', 2),
                        ('Create products that millions of people use daily', 'web_dev', 2),
                        ('Advance technology and create intelligent systems', 'ai_ml', 2),
                        ('Protect people and organizations from cyber threats', 'cybersecurity', 2),
                        ('Make systems faster, more reliable, and scalable', 'devops', 2),
                    ]
                },
                {
                    'text': 'Which programming language appeals to you most?',
                    'choices': [
                        ('Python (for data analysis)', 'data_science', 2),
                        ('JavaScript (for web and mobile)', 'web_dev', 2),
                        ('Python (for AI/ML)', 'ai_ml', 2),
                        ('C/C++ or Rust (for systems)', 'cybersecurity', 2),
                        ('Go or Bash (for infrastructure)', 'devops', 2),
                    ]
                },
                {
                    'text': 'How do you feel about mathematics?',
                    'choices': [
                        ('I enjoy statistics and data analysis', 'data_science', 2),
                        ('I prefer practical problem-solving over theory', 'web_dev', 1),
                        ('I love linear algebra and calculus', 'ai_ml', 3),
                        ('I understand crypto and logical reasoning', 'cybersecurity', 2),
                        ('I like optimization problems', 'cloud', 2),
                    ]
                },
                {
                    'text': 'What type of work environment do you prefer?',
                    'choices': [
                        ('Research lab or analytics team', 'data_science', 1),
                        ('Fast-paced startup building products', 'web_dev', 2),
                        ('Innovation team working on cutting-edge tech', 'ai_ml', 2),
                        ('Security operations center (SOC)', 'cybersecurity', 2),
                        ('Designing apps with great user experiences', 'mobile_dev', 2),
                    ]
                },
                {
                    'text': 'Which of these daily tasks sounds most appealing?',
                    'choices': [
                        ('Creating visualizations and dashboards', 'data_science', 2),
                        ('Writing clean, maintainable code', 'web_dev', 2),
                        ('Training and tuning ML models', 'ai_ml', 3),
                        ('Monitoring systems for suspicious activity', 'cybersecurity', 2),
                        ('Managing cloud infrastructure and pipelines', 'devops', 2),
                    ]
                },
            ]

            for i, q_data in enumerate(questions_data, 1):
                question = Question.objects.create(
                    quiz=quiz1,
                    question_text=q_data['text'],
                    order=i
                )
                for choice_text, tag, weight in q_data['choices']:
                    Choice.objects.create(
                        question=question,
                        choice_text=choice_text,
                        career_tag=tag,
                        weight=weight
                    )

        # --- Quiz 2: Career Interest Profiler ---
        quiz2, created = Quiz.objects.get_or_create(
            title='Career Interest Profiler',
            defaults={
                'description': 'Explore your personality traits and interests to find careers that match who you are, not just what you know.',
                'career_category': 'Personality & Interests',
            }
        )
        if not created:
            self.stdout.write('  Quiz 2 already exists, skipping...')
        else:
            self.stdout.write('  [+] Created Quiz: Career Interest Profiler')
            questions_data = [
                {
                    'text': 'How would your friends describe you?',
                    'choices': [
                        ('Analytical and detail-oriented', 'data_science', 2),
                        ('Creative and expressive', 'ui_ux', 3),
                        ('Curious and always experimenting', 'ai_ml', 2),
                        ('Careful and security-conscious', 'cybersecurity', 2),
                        ('Organized and systematic', 'devops', 2),
                    ]
                },
                {
                    'text': 'What do you do in your free time?',
                    'choices': [
                        ('Read tech blogs and analyze trends', 'data_science', 1),
                        ('Build personal websites or side projects', 'web_dev', 2),
                        ('Play with AI tools and new tech', 'ai_ml', 2),
                        ('Play video games competitively', 'game_dev', 3),
                        ('Design things — graphics, layouts, sketches', 'ui_ux', 3),
                    ]
                },
                {
                    'text': 'When learning something new, you prefer to:',
                    'choices': [
                        ('Watch tutorials and take courses online', 'web_dev', 1),
                        ('Read research papers and documentation', 'ai_ml', 2),
                        ('Jump in and learn by doing', 'mobile_dev', 2),
                        ('Follow structured certification programs', 'cloud', 2),
                        ('Experiment in a sandbox or lab environment', 'cybersecurity', 2),
                    ]
                },
                {
                    'text': 'Which industry interests you the most?',
                    'choices': [
                        ('Finance and business analytics', 'data_science', 2),
                        ('E-commerce and digital products', 'web_dev', 2),
                        ('Healthcare and biotech', 'ai_ml', 1),
                        ('Government and defense', 'cybersecurity', 2),
                        ('Entertainment and gaming', 'game_dev', 3),
                    ]
                },
                {
                    'text': 'How do you handle deadlines and pressure?',
                    'choices': [
                        ('I plan meticulously and work systematically', 'devops', 2),
                        ('I thrive under pressure and work fast', 'web_dev', 2),
                        ('I prefer deep, uninterrupted focus time', 'ai_ml', 2),
                        ('I stay calm and follow established procedures', 'cybersecurity', 2),
                        ('I collaborate with the team to divide work', 'cloud', 1),
                    ]
                },
                {
                    'text': 'What motivates you the most?',
                    'choices': [
                        ('Discovering hidden insights in data', 'data_science', 3),
                        ('Building something people love to use', 'mobile_dev', 3),
                        ('Pushing the boundaries of what AI can do', 'ai_ml', 3),
                        ('Keeping people safe in the digital world', 'cybersecurity', 3),
                        ('Creating immersive digital experiences', 'game_dev', 3),
                    ]
                },
                {
                    'text': 'Which of these challenges sounds most interesting?',
                    'choices': [
                        ('Predicting stock market trends from historical data', 'data_science', 3),
                        ('Building a real-time collaborative editing tool', 'web_dev', 3),
                        ('Creating an AI that writes poetry', 'ai_ml', 3),
                        ('Setting up a zero-trust security architecture', 'cybersecurity', 3),
                        ('Deploying an app to serve 1 million users', 'cloud', 3),
                    ]
                },
                {
                    'text': 'How important is creativity in your ideal job?',
                    'choices': [
                        ('Somewhat — I like finding creative solutions to data problems', 'data_science', 1),
                        ('Very — I want to design and build creative products', 'ui_ux', 3),
                        ('Important — I want to innovate and create new algorithms', 'ai_ml', 2),
                        ('Not crucial — I prefer following proven methodologies', 'devops', 1),
                        ('Extremely — I want to create worlds and experiences', 'game_dev', 3),
                    ]
                },
                {
                    'text': 'Do you prefer working solo or in teams?',
                    'choices': [
                        ('Solo — I like deep individual analysis work', 'data_science', 1),
                        ('Team — I enjoy building things collaboratively', 'web_dev', 1),
                        ('Small teams with smart people', 'ai_ml', 1),
                        ('In a security team with clear roles', 'cybersecurity', 1),
                        ('Cross-functional teams bridging dev and ops', 'devops', 2),
                    ]
                },
                {
                    'text': 'Where do you see yourself in 5 years?',
                    'choices': [
                        ('Leading a data analytics team', 'data_science', 2),
                        ('Running my own tech startup or freelancing', 'web_dev', 2),
                        ('Publishing AI research or leading an AI lab', 'ai_ml', 2),
                        ('Becoming a Chief Information Security Officer', 'cybersecurity', 2),
                        ('Architecting cloud infrastructure for major companies', 'cloud', 3),
                    ]
                },
            ]

            for i, q_data in enumerate(questions_data, 1):
                question = Question.objects.create(
                    quiz=quiz2,
                    question_text=q_data['text'],
                    order=i
                )
                for choice_text, tag, weight in q_data['choices']:
                    Choice.objects.create(
                        question=question,
                        choice_text=choice_text,
                        career_tag=tag,
                        weight=weight
                    )

    def _create_career_paths(self):
        """Create career paths with learning milestones."""

        paths_data = [
            {
                'name': 'Data Science',
                'description': 'Master the art of turning raw data into actionable insights using Python, statistics, and machine learning.',
                'icon': 'fa-chart-bar',
                'color': '#4f8ef7',
                'duration': '4-6 months',
                'difficulty': 'intermediate',
                'milestones': [
                    ('Python Fundamentals', 'Learn Python basics: variables, data types, loops, functions, and OOP concepts.', 'https://python.org,https://realpython.com'),
                    ('Statistics & Probability', 'Study descriptive statistics, probability distributions, hypothesis testing, and A/B testing.', 'https://khanacademy.org'),
                    ('Data Manipulation with Pandas', 'Master Pandas for data cleaning, transformation, grouping, and analysis on real datasets.', 'https://pandas.pydata.org'),
                    ('Data Visualization', 'Create compelling charts using Matplotlib, Seaborn, and Plotly. Learn storytelling with data.', 'https://matplotlib.org'),
                    ('SQL for Data Analysis', 'Write complex queries, joins, subqueries, and window functions to extract insights from databases.', 'https://sqlzoo.net'),
                    ('Machine Learning Basics', 'Learn supervised and unsupervised learning using Scikit-learn: regression, classification, clustering.', 'https://scikit-learn.org'),
                    ('Portfolio Projects', 'Build 3-5 data science projects: EDA, predictive modeling, and a full end-to-end analysis.', 'https://kaggle.com'),
                ]
            },
            {
                'name': 'Full-Stack Web Development',
                'description': 'Build modern, responsive web applications from scratch using HTML, CSS, JavaScript, and Django.',
                'icon': 'fa-code',
                'color': '#00d4aa',
                'duration': '3-5 months',
                'difficulty': 'beginner',
                'milestones': [
                    ('HTML & CSS Mastery', 'Learn semantic HTML5, CSS3, Flexbox, Grid, responsive design, and modern layouts.', 'https://developer.mozilla.org'),
                    ('JavaScript Essentials', 'Master JS fundamentals: DOM manipulation, events, async/await, fetch API, and ES6+ features.', 'https://javascript.info'),
                    ('Version Control with Git', 'Learn Git commands, branching strategies, pull requests, and GitHub collaboration workflows.', 'https://git-scm.com'),
                    ('Backend with Django', 'Build server-side apps with Django: models, views, templates, forms, authentication, and REST APIs.', 'https://djangoproject.com'),
                    ('Database Design', 'Design schemas, write migrations, understand relationships, and work with PostgreSQL or SQLite.', 'https://postgresql.org'),
                    ('Frontend Framework', 'Learn React or Vue.js for building dynamic, component-based user interfaces.', 'https://react.dev'),
                    ('Deployment & DevOps Basics', 'Deploy apps using Heroku or Railway. Learn environment variables, CI/CD basics, and domain setup.', 'https://railway.app'),
                    ('Full-Stack Project', 'Build and deploy a complete full-stack application: a blog, e-commerce site, or SaaS tool.', 'https://github.com'),
                ]
            },
            {
                'name': 'AI & Machine Learning',
                'description': 'Dive into artificial intelligence — from neural networks to NLP — and build intelligent systems.',
                'icon': 'fa-brain',
                'color': '#8b5cf6',
                'duration': '6-9 months',
                'difficulty': 'advanced',
                'milestones': [
                    ('Python & Math Foundations', 'Strong Python skills plus Linear Algebra, Calculus, and Probability/Statistics.', 'https://3blue1brown.com'),
                    ('Classical Machine Learning', 'Study regression, classification, clustering, and ensemble methods using Scikit-learn.', 'https://scikit-learn.org'),
                    ('Deep Learning Foundations', 'Understand neural networks, backpropagation, CNNs, and RNNs using TensorFlow or PyTorch.', 'https://pytorch.org'),
                    ('Natural Language Processing', 'Learn text processing, sentiment analysis, transformers, and work with Hugging Face models.', 'https://huggingface.co'),
                    ('Computer Vision', 'Study image classification, object detection, and image generation using CNNs and GANs.', 'https://opencv.org'),
                    ('MLOps & Deployment', 'Learn model versioning, experiment tracking (MLflow), containerization, and serving models via APIs.', 'https://mlflow.org'),
                    ('Research & Innovation', 'Read and implement papers from arXiv, contribute to open-source AI, build novel AI projects.', 'https://paperswithcode.com'),
                ]
            },
            {
                'name': 'Cybersecurity',
                'description': 'Learn to defend digital systems — from network security to ethical hacking and incident response.',
                'icon': 'fa-shield-alt',
                'color': '#ef4444',
                'duration': '4-6 months',
                'difficulty': 'intermediate',
                'milestones': [
                    ('Networking Fundamentals', 'Learn TCP/IP, DNS, HTTP, firewalls, VPNs, and network architecture.', 'https://networklessons.com'),
                    ('Linux & Command Line', 'Master Linux commands, file permissions, process management, and shell scripting.', 'https://linuxjourney.com'),
                    ('Security Fundamentals', 'Study CIA triad, authentication, encryption, security policies, and risk management.', 'https://cybrary.it'),
                    ('Ethical Hacking Basics', 'Learn reconnaissance, scanning, exploitation, and post-exploitation techniques.', 'https://tryhackme.com'),
                    ('Web Application Security', 'Study OWASP Top 10, SQL injection, XSS, CSRF, and secure coding practices.', 'https://owasp.org'),
                    ('Incident Response', 'Learn threat detection, forensic analysis, incident handling, and security reporting.', 'https://sans.org'),
                    ('Certifications & Practice', 'Prepare for CompTIA Security+, CEH, or OSCP. Practice on CTF platforms.', 'https://hackthebox.com'),
                ]
            },
            {
                'name': 'Mobile App Development',
                'description': 'Create stunning mobile apps for iOS and Android using modern cross-platform frameworks.',
                'icon': 'fa-mobile-alt',
                'color': '#ec4899',
                'duration': '3-5 months',
                'difficulty': 'intermediate',
                'milestones': [
                    ('Programming Foundations', 'Learn Dart (for Flutter) or JavaScript (for React Native) fundamentals.', 'https://dart.dev'),
                    ('UI Design Principles', 'Study Material Design, Human Interface Guidelines, responsive layouts, and accessibility.', 'https://material.io'),
                    ('Framework Basics', 'Build your first app: understand widgets, state management, navigation, and layouts.', 'https://flutter.dev'),
                    ('API Integration', 'Connect to REST APIs, handle JSON, implement authentication, and manage async data.', 'https://pub.dev'),
                    ('State Management', 'Learn state management patterns: Provider, BLoC, Redux, or Riverpod.', 'https://flutter.dev/docs'),
                    ('Advanced Features', 'Implement push notifications, camera, maps, local storage, and animations.', 'https://firebase.google.com'),
                    ('App Store Deployment', 'Build, test, and publish your app to Google Play Store and Apple App Store.', 'https://play.google.com/console'),
                ]
            },
            {
                'name': 'DevOps Engineering',
                'description': 'Master the tools and practices that bridge development and operations for reliable, scalable systems.',
                'icon': 'fa-server',
                'color': '#f59e0b',
                'duration': '4-6 months',
                'difficulty': 'intermediate',
                'milestones': [
                    ('Linux Administration', 'Master Linux: system administration, networking, services, security, and troubleshooting.', 'https://linux.org'),
                    ('Scripting & Automation', 'Write Bash and Python scripts to automate repetitive tasks and system management.', 'https://python.org'),
                    ('Docker Containerization', 'Learn Docker: images, containers, Dockerfiles, Docker Compose, and container networking.', 'https://docker.com'),
                    ('CI/CD Pipelines', 'Set up continuous integration and deployment with GitHub Actions, Jenkins, or GitLab CI.', 'https://github.com/features/actions'),
                    ('Cloud Infrastructure', 'Learn AWS/Azure/GCP: compute, storage, networking, IAM, and managed services.', 'https://aws.amazon.com'),
                    ('Kubernetes Orchestration', 'Deploy and manage containerized apps with Kubernetes: pods, services, deployments, scaling.', 'https://kubernetes.io'),
                    ('Monitoring & Observability', 'Implement monitoring with Prometheus, Grafana, and log aggregation with ELK stack.', 'https://prometheus.io'),
                ]
            },
        ]

        for path_data in paths_data:
            path, created = CareerPath.objects.get_or_create(
                name=path_data['name'],
                defaults={
                    'description': path_data['description'],
                    'icon': path_data['icon'],
                    'color': path_data['color'],
                    'estimated_duration': path_data['duration'],
                    'difficulty_level': path_data['difficulty'],
                }
            )

            if created:
                self.stdout.write(f'  [+] Created Career Path: {path_data["name"]}')
                for i, (title, desc, resources) in enumerate(path_data['milestones'], 1):
                    Milestone.objects.create(
                        career_path=path,
                        title=title,
                        description=desc,
                        resources=resources,
                        order=i
                    )
            else:
                self.stdout.write(f'  Career Path "{path_data["name"]}" already exists, skipping...')
