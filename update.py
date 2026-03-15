import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace skills
skills = ["Python", "Machine Learning", "Data Analysis", "Pandas", "NumPy", "Scikit-learn", "Matplotlib", "SQL", "Conversational AI", "NLP", "Predictive Modeling", "Power BI"]
skills_html = ""
for skill in skills:
    skills_html += f'''
            <li>
              <div class="skill-card">
                <div class="tooltip">{skill}</div>
                <div class="card-icon">
                  <h3 style="margin:auto; font-size:1.1rem; color:var(--white)">{skill}</h3>
                </div>
              </div>
            </li>'''

content = re.sub(
    r'<ul class="skills-list">.*?</ul>',
    f'<ul class="skills-list">{skills_html}\n          </ul>',
    content,
    flags=re.DOTALL
)

# Replace tools label (Lines 413 to 535) - we can just remove the tools-list or replace it with cloud skills
tools = ["Cloud Computing", "Serverless", "AWS", "Git", "Docker", "VS Code"]
tools_html = ""
for tool in tools:
    tools_html += f'''
            <li>
              <div class="skill-card">
                <div class="tooltip">{tool}</div>
                <div class="card-icon">
                  <h3 style="margin:auto; font-size:1.1rem; color:var(--white)">{tool}</h3>
                </div>
              </div>
            </li>'''

content = re.sub(
    r'<ul class="tools-list">.*?</ul>',
    f'<ul class="tools-list">{tools_html}\n          </ul>',
    content,
    flags=re.DOTALL
)

# Replace projects list
projects = [
    {
        "title": "RAG Chatbot using Python",
        "date": "Conversational AI, NLP, LLMs",
        "img": "./assets/images/project-1.png"
    },
    {
        "title": "Student Marks Prediction using ML",
        "date": "Machine Learning, Scikit-learn",
        "img": "./assets/images/project-2.png"
    },
    {
        "title": "Real-time Flipkart Data Scraping",
        "date": "Python, Web Scraping, Data Engineering",
        "img": "./assets/images/project-3.png"
    },
    {
        "title": "Serverless Website Deployment",
        "date": "Cloud Computing, Serverless Architecture",
        "img": "./assets/images/project-4.png"
    }
]

projects_html = ""
for p in projects:
    projects_html += f'''
          <li>
            <a href="#" class="project-card">
              <figure class="card-banner">
                <img src="{p["img"]}" class="w-100" alt="{p["title"]}">
              </figure>
              <div class="card-content">
                <h3 class="h4 card-title">{p["title"]}</h3>
                <time class="publish-date">{p["date"]}</time>
              </div>
            </a>
          </li>'''

# For the projects, we also need to keep the "Load more work" button if it was there? Let's just remove it or keep it.
projects_html += '''
          <li>
            <button class="load-more">Load more work</button>
          </li>'''

# The projects list starts at line 551, but there is an introductory <li>:
intro_li = '''
          <li>
            <div class="project-content section-content">
              <p class="section-subtitle">My Works</p>
              <h2 class="h3 section-title">See My Works Which Will Amaze You!</h2>
              <p class="section-text">
                Check out some of my recent data science, machine learning, and cloud engineering projects below.
              </p>
            </div>
          </li>'''

content = re.sub(
    r'<ul class="project-list">.*?</ul>',
    f'<ul class="project-list">\n{intro_li}{projects_html}\n        </ul>',
    content,
    flags=re.DOTALL
)

# Replace contact placeholders
content = content.replace('941 Saqrqorish Road, alandalos, grnata, wa 47122-4194', '[City, State]')
content = content.replace('(01) 234 567 789', '[Your Phone Number]')
content = content.replace('(09) 765 432 200', '')
content = content.replace('info@jack.com', '[Your Email]')
content = content.replace('support@jack.com', '')
content = content.replace('Jack<span>.</span>', 'Chandrama<span>.</span>')
content = content.replace('codewithsadee', 'Chandrama Kumar')


with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("HTML updated successfully.")
