import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Define the skills with corresponding image URLs.
# We will use simple-icons CDN for high-quality SVG logos where possible.
skills = [
    {"name": "Python", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg"},
    {"name": "Machine Learning", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/tensorflow/tensorflow-original.svg"}, # Using TF logo as a proxy for ML
    {"name": "Data Analysis", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/jupyter/jupyter-original.svg"},
    {"name": "Pandas", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg"},
    {"name": "NumPy", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg"},
    {"name": "Scikit-learn", "icon": "https://upload.wikimedia.org/wikipedia/commons/0/05/Scikit_learn_logo_small.svg"},
    {"name": "Matplotlib", "icon": "https://upload.wikimedia.org/wikipedia/commons/8/84/Matplotlib_icon.svg"},
    {"name": "SQL", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/mysql/mysql-original.svg"},
    {"name": "Conversational AI", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pytorch/pytorch-original.svg"}, # Using PyTorch logo
    {"name": "Power BI", "icon": "https://upload.wikimedia.org/wikipedia/commons/c/cf/New_Power_BI_Logo.svg"}
]

skills_html = ""
for skill in skills:
    skills_html += f'''
            <li>
              <div class="skill-card">
                <div class="tooltip">{skill["name"]}</div>
                <div class="card-icon">
                  <img src="{skill["icon"]}" alt="{skill["name"]} logo" style="width: 50px; height: 50px; object-fit: contain;">
                </div>
              </div>
            </li>'''

content = re.sub(
    r'<ul class="skills-list">.*?</ul>',
    f'<ul class="skills-list">{skills_html}\n          </ul>',
    content,
    flags=re.DOTALL
)

tools = [
    {"name": "Cloud Computing", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/amazonwebservices/amazonwebservices-original-wordmark.svg"},
    {"name": "Serverless", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/googlecloud/googlecloud-original.svg"},
    {"name": "Git", "icon": "./assets/images/git.png"},
    {"name": "Docker", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/docker/docker-original.svg"},
    {"name": "VS Code", "icon": "./assets/images/vs-code.png"}
]

tools_html = ""
for tool in tools:
    tools_html += f'''
            <li>
              <div class="skill-card">
                <div class="tooltip">{tool["name"]}</div>
                <div class="card-icon">
                  <img src="{tool["icon"]}" alt="{tool["name"]} logo" style="width: 50px; height: 50px; object-fit: contain;">
                </div>
              </div>
            </li>'''

content = re.sub(
    r'<ul class="tools-list">.*?</ul>',
    f'<ul class="tools-list">{tools_html}\n          </ul>',
    content,
    flags=re.DOTALL
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Icons added successfully.")
