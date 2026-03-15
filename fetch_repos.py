import urllib.request
import json
import re

url = "https://api.github.com/users/chandrama12-ac/repos?sort=updated&per_page=100"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode())
        
        # Sort by updated_at descending
        data.sort(key=lambda x: x['updated_at'], reverse=True)
        
        cards = ""
        for idx, repo in enumerate(data):
            name = repo['name'].replace('-', ' ')
            desc = repo['description'] or "View project on GitHub"
            lang = repo['language'] or "Software Development"
            url = repo['html_url']
            
            # Since we don't have images for all 17 dynamically, we can use the generic dark box style
            # or a default placeholder image if we don't have enough. Let's omit the image for a cleaner text-based card,
            # or use a generic one like project-1.png modulo.
            img_num = (idx % 4) + 1
            img_src = f"./assets/images/project-{img_num}.png"
            
            card = f"""          <li>
            <a href="{url}" class="project-card" target="_blank">
              <figure class="card-banner">
                <img src="{img_src}" class="w-100" alt="{name}">
              </figure>
              <div class="card-content">
                <h3 class="h4 card-title">{name}</h3>
                <time class="publish-date">{lang}</time>
                <p class="section-text" style="font-size: 14px; margin-top: 10px;">{desc[:100] + '...' if len(desc) > 100 else desc}</p>
              </div>
            </a>
          </li>
"""
            cards += card
            
        # Read index.html
        with open("index.html", "r", encoding="utf-8") as f:
            content = f.read()
            
        # Find project-list
        start_marker = '<ul class="project-list">'
        end_marker = '</section>'
        
        start_idx = content.find(start_marker)
        end_idx = content.find(end_marker, start_idx)
        
        if start_idx != -1 and end_idx != -1:
            header_intro = """
          <li>
            <div class="project-content section-content">
              <p class="section-subtitle">My Works</p>
              <h2 class="h3 section-title">See My GitHub Repositories!</h2>
              <p class="section-text">
                Check out all of my recent open-source data science, machine learning, and software engineering projects directly from GitHub.
              </p>
            </div>
          </li>
"""
            new_list = start_marker + "\n" + header_intro + cards + '        </ul>\n\n      '
            new_content = content[:start_idx] + new_list + content[end_idx:]
            
            with open("index.html", "w", encoding="utf-8") as f:
                f.write(new_content)
            print("Successfully updated index.html with all GitHub projects.")
        else:
            print("Could not find project-list section.")

except Exception as e:
    print("Error:", e)
