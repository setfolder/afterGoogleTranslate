#!/usr/bin/env python3
# coding: utf-8

def fn():

    ''' Removes the top insert from files translated by Google Translate '''

    import os, re

    os.chdir('.')
    for f in os.listdir():
        if  os.path.splitext(f)[1] == '.htm'  or  os.path.splitext(f)[1] == '.html' :

            try:
                fl = open(f, encoding='utf-8-sig')
                T = fl.read()
            except:
                fl.close()
                try:
                    fl = open(f)
                    T = fl.read()
                except:
                    fl.close()
                    raise ValueError(f'Failed to read file {f} due to encoding')

            M = T.partition('<body')
            del T

            try:
                kdr = re.search(r'(?i)charset *= *["\']?([a-z0-9_-]+)["\']?', M[0]).group(1)
            except:
                kdr = 'utf-8'

            T = M[0]+M[1]+M[2]
            del M

            T = re.sub(r'(?ms)<!\-\-.+?\-\->' , '', T)

            nfile = open(os.path.splitext(f)[0]+' .htm', 'w', encoding=kdr)
            nfile.write(T)
            nfile.close()
            del T


if __name__ == '__main__' :
    fn()