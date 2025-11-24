from django.shortcuts import render

def home(request):
    context = {
        'name': 'Akhil R',
        'role': 'Full Stack Developer (Python/Django)',
        'summary': 'Results-driven Full Stack Developer with a strong foundation in Python, Django, JavaScript, HTML, CSS, and relational databases. Proficient in building and maintaining responsive web applications with clean and efficient code.',
        'socials': {
            'github': 'https://github.com/Akhil818211',
            'email': 'akhilakhi031999@gmail.com',
            'phone': '+91-9567033283'
        },
        'skills': [
            'Python', 'Django', 'JavaScript', 'React.js', 'SQL', 
            'HTML/CSS', 'Docker', 'Git', 'Linux', 'REST APIs'
        ],
        'projects': [
            {
                'name': 'Job Portal',
                'desc': 'A platform where employers can post jobs and candidates can apply. Built with Python, Django, SQLite, and Bootstrap.'
            },
            {
                'name': 'Online Crime Register System',
                'desc': 'Web application for citizens to register and track crime complaints. Admins can manage responses. Tech: Django, SQLite.'
            },
            {
                'name': 'CineData Project',
                'desc': 'Movie database management system using Django REST Framework for backend APIs and a dynamic frontend.'
            }
        ],
        'experience': [
            {
                'company': 'Luminar TechnoLabs',
                'role': 'Python Full Stack Developer',
                'time': 'Jan 2025 - Present', # Note: Future date from CV
                'details': 'Building responsive web apps using Django and React.js. Creating RESTful APIs and managing PostgreSQL databases.'
            }
        ]
    }
    return render(request, 'home.html', context)