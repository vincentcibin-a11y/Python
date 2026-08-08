import py_compile
import glob
import traceback
import sys

def main():
    files = glob.glob('**/*.py', recursive=True)
    errors = []
    for f in files:
        try:
            py_compile.compile(f, doraise=True)
        except Exception:
            errors.append((f, traceback.format_exc()))
    if errors:
        for f, tb in errors:
            print('ERROR in', f)
            print(tb)
        sys.exit(1)
    else:
        print('ALL_OK')

if __name__ == '__main__':
    main()
