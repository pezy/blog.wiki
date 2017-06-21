#! python3
'''
wiki.py - Generate Home.md from the wiki directory.
'''

import os


def search_wiki(file_obj, cur_folder, pre='-'):
    for entry in os.scandir(cur_folder):
        if entry.is_dir():
            file_obj.write('%s %s\n' % (pre, entry.name))
            search_wiki(file_obj, entry.path, ' '*2 + pre)
        if entry.is_file():
            file_obj.write('%s [[%s]]\n' % (pre, entry.name[:-3]))

with open('Home.md', 'w', encoding='utf-8') as home:
    for item in os.scandir():
        if not item.name.startswith('.') and item.is_dir():
            home.write('## %s\n\n' % item.name)
            search_wiki(home, item)
            home.write('\n')
