#! python3
'''
wiki.py - Generate Home.md from the wiki directory.
'''

import os


def search_wiki(file_obj, cur_folder, pre='##'):
    file_obj.write('%s %s\n\n' % (pre, os.path.basename(cur_folder)))
    file_str = ''
    for entry in os.scandir(cur_folder):
        if entry.is_dir():
            search_wiki(file_obj, entry.path, pre + '#')
        if entry.is_file():
            file_str += ('[[%s]] | ' % entry.name[:-3])
    file_obj.write('%s\n\n' % file_str[:-3])

with open('Home.md', 'w', encoding='utf-8') as home:
    home.write("# pezy's wiki\n\n")
    for item in os.scandir():
        if not item.name.startswith('.') and item.is_dir():
            search_wiki(home, item)
