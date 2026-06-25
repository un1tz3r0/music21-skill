import os

base_dir = '/home/owner/Projects/skills/music21-skill/reference'
directories = ['about', 'installing', 'developerReference', 'usersGuide']
out_lines = []

out_lines.append('# MUSIC21 MASTER REFERENCE\n\n')

for d in directories:
    dir_path = os.path.join(base_dir, d)
    if os.path.exists(dir_path):
        out_lines.append(f'# {d.upper()}\n')
        files = sorted([f for f in os.listdir(dir_path) if f.endswith('.md')])
        for f in files:
            file_path = os.path.join(dir_path, f)
            with open(file_path, 'r') as fp:
                out_lines.append(f'\n\n## --- FILE: {d}/{f} ---\n\n')
                out_lines.append(fp.read())
                out_lines.append('\n\n')

out_lines.append('# GENERATED MODULE REFERENCE LINKS\n\n')
mod_dir = os.path.join(base_dir, 'moduleReference')
if os.path.exists(mod_dir):
    mod_files = sorted([f for f in os.listdir(mod_dir) if f.endswith('.md')])
    for mf in mod_files:
        out_lines.append(f'* [{mf}](moduleReference/{mf})\n')

with open(os.path.join(base_dir, 'REFERENCE.md'), 'w') as f:
    f.writelines(out_lines)
