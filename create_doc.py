from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

title = doc.add_heading('Git Branching & Merging Assignment', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('GitHub Repository: https://github.com/urvish16/git-assignment')
run.bold = True
doc.add_paragraph()

def code(doc, text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = 'Courier New'
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x00, 0x00, 0x80)

def out(doc, text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = 'Courier New'
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x00, 0x60, 0x00)

# ── TASK 1 ──────────────────────────────────────────────────────────────────
doc.add_heading('Task 1: SSH Setup, Clone, Branch & Merge', level=1)
doc.add_paragraph(
    'Generated an SSH key, added the public key to GitHub, created a new repository, '
    'cloned it via SSH, created a branch named urvish16, added Flask project files, '
    'committed, and merged into main.'
)

doc.add_heading('Step 1 – Generate SSH Key:', level=2)
code(doc, 'ssh-keygen -t ed25519 -C "urvish.soni@mantratec.com" -f ~/.ssh/id_ed25519 -N ""')
doc.add_paragraph(
    'This generates a private key (~/.ssh/id_ed25519) and a public key (~/.ssh/id_ed25519.pub). '
    'The public key is added to GitHub under Settings → SSH and GPG Keys → New SSH Key.'
)

doc.add_heading('Step 2 – Clone via SSH:', level=2)
code(doc, 'git clone git@github.com:urvish16/git-assignment.git')
doc.add_paragraph('Clones the remote repository to the local machine using SSH authentication.')

doc.add_heading('Step 3 – Create branch, add files, commit, merge:', level=2)
code(doc,
"""git checkout -b urvish16
# ... add app.py, data.json, requirements.txt, templates/
git add .
git commit -m "Task 1: Add Flask project files on urvish16 branch"
git checkout main
git merge urvish16""")

doc.add_heading('Output:', level=2)
out(doc, '[urvish16 (root-commit) d2f1184] Task 1: Add Flask project files on urvish16 branch\n'
         '4 files changed, 46 insertions(+)')

doc.add_paragraph()

# ── TASK 2 ──────────────────────────────────────────────────────────────────
doc.add_heading('Task 2: Update data.json, Conflict Resolution', level=1)
doc.add_paragraph(
    'Created branch urvish16_new, updated data.json with new items. '
    'A conflict was created by also modifying data.json on main. '
    'The conflict was resolved by accepting the urvish16_new changes.'
)

doc.add_heading('Commands:', level=2)
code(doc,
"""git checkout -b urvish16_new
# Update data.json with new todo items
git add data.json
git commit -m "Task 2: Update data.json with new todo items in urvish16_new branch"

git checkout main
# Modify data.json on main (creates conflict)
git add data.json
git commit -m "Task 2: Add Study Flask item to data.json on main"

git merge urvish16_new   # CONFLICT!
# Resolve by accepting urvish16_new changes (remove conflict markers)
git add data.json
git commit -m "Task 2: Resolve conflict - accept changes from urvish16_new branch" """)

doc.add_heading('Conflict Output:', level=2)
out(doc,
"""CONFLICT (content): Merge conflict in data.json
<<<<<<< HEAD
  { "id": 4, "item": "Study Flask", "description": "Build REST APIs" }
=======
  { "id": 4, "item": "Learn Git",   "description": "Practice branching" },
  { "id": 5, "item": "Cook dinner", "description": "Try a new recipe"   }
>>>>>>> urvish16_new""")

doc.add_heading('Resolution:', level=2)
doc.add_paragraph('Kept the urvish16_new version (items 1-5) and removed conflict markers. Then staged and committed.')
doc.add_paragraph()

# ── TASK 3 ──────────────────────────────────────────────────────────────────
doc.add_heading('Task 3: master_1 (Frontend) & master_2 (Backend)', level=1)

doc.add_heading('master_1 – To-Do Frontend Page:', level=2)
code(doc,
"""git checkout -b master_1
# Create templates/todo.html with Item Name & Item Description form
git add templates/todo.html
git commit -m "Task 3 (master_1): Add To-Do frontend page with Item Name and Item Description form" """)

doc.add_heading('master_2 – Backend /submittodoitem Route:', level=2)
code(doc,
"""git checkout main
git checkout -b master_2
# Add /submittodoitem POST route to app.py (saves to MongoDB)
git add app.py
git commit -m "Task 3 (master_2): Add /submittodoitem POST route that saves to MongoDB" """)

doc.add_heading('/submittodoitem route (app.py):', level=2)
code(doc,
"""@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    try:
        todo = {
            "itemName":        request.form.get("itemName"),
            "itemDescription": request.form.get("itemDescription")
        }
        get_db()["todos"].insert_one(todo)
        return redirect(url_for("index"))
    except Exception as e:
        return jsonify({"error": str(e)}), 500""")

doc.add_heading('Merge both into main:', level=2)
code(doc,
"""git checkout main
git merge master_1 -m "Task 3: Merge master_1 - Todo frontend page"
git merge master_2 -m "Task 3: Merge master_2 - /submittodoitem backend route" """)
doc.add_paragraph()

# ── TASK 4 ──────────────────────────────────────────────────────────────────
doc.add_heading('Task 4: Separate Commits, git reset --soft, Rebase', level=1)

doc.add_heading('Three separate commits on master_1:', level=2)
code(doc,
"""git checkout master_1

# Commit 1 – Item ID
# Add Item ID field to todo.html
git add templates/todo.html
git commit -m "Task 4: Add Item ID field to To-Do form"

# Commit 2 – Item UUID
# Add Item UUID field to todo.html
git add templates/todo.html
git commit -m "Task 4: Add Item UUID field to To-Do form"

# Commit 3 – Item Hash
# Add Item Hash field to todo.html
git add templates/todo.html
git commit -m "Task 4: Add Item Hash field to To-Do form" """)

doc.add_heading('Merge master_1 into main:', level=2)
code(doc, 'git checkout main\ngit merge master_1 -m "Task 4: Merge master_1 with Item ID, UUID, Hash fields"')

doc.add_heading('git reset --soft to Item ID commit:', level=2)
code(doc,
"""git reset --soft 0dad5c3   # hash of Item ID commit
git commit -m "Task 4: Re-commit - rolled back to Item ID state using git reset --soft" """)
doc.add_paragraph(
    'git reset --soft moves HEAD back to the specified commit but keeps all staged changes intact. '
    'This effectively removes the UUID and Hash commits while preserving their file changes in the staging area.'
)

doc.add_heading('Rebase master_1 onto main:', level=2)
code(doc, 'git rebase main master_1')
doc.add_paragraph(
    'Replays commits from master_1 on top of main, preserving individual commit history. '
    'Each commit (Item ID, Item UUID, Item Hash) remains separate — no squashing.'
)

doc.add_heading('Final Git Log:', level=2)
out(doc,
"""ff36211 Task 4: Add Item Hash field to To-Do form
209e7ed Task 4: Add Item UUID field to To-Do form
c6d6d42 Task 4: Re-commit - rolled back to Item ID state using git reset --soft
0dad5c3 Task 4: Add Item ID field to To-Do form
f8ae194 Task 3 (master_1): Add To-Do frontend page
659d4c5 Task 2: Resolve conflict - accept changes from urvish16_new branch
1440eb8 Task 2: Add Study Flask item to data.json on main
99a6798 Task 2: Update data.json with new todo items in urvish16_new branch
d2f1184 Task 1: Add Flask project files on urvish16 branch""")

doc.save('/home/urvish-soni/Desktop/git-assignment/Git_Assignment.docx')
print('Saved: Git_Assignment.docx')
