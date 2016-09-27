import os

def list_wiki():
    cwd = os.getcwd()
    for root, dirs, files in os.walk(cwd):
        level = root.replace(cwd, '').count(os.sep)
        name = os.path.basename(root)
        if name.startswith('.') or name.startswith('_'):
            continue
        print('{}{}/'.format(' ' * 4 * (level), name))
        subindent = ' ' * 4 * (level + 1)
        for f in files:
            if f.startswith('.') or f.startswith('_'):
                continue
            print('{}{}'.format(subindent, f))

list_wiki()