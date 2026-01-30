import os

files_to_fix = [
    r'tasks/management/__init__.py',
    r'tasks/management/commands/__init__.py',
    r'tasks/__init__.py',
    r'tasks/apps.py',
    r'tasks/models.py',
    r'tasks/views.py',
    r'tasks/urls.py',
]

# Specifically focus on the ones detected with null bytes
detected = [
    r'tasks/management/__init__.py',
    r'tasks/management/commands/__init__.py',
]

for f in detected:
    try:
        path = os.path.join(os.getcwd(), f)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write('# Fixed\n')
        print(f"Fixed {f}")
    except Exception as e:
        print(f"Failed to fix {f}: {e}")
