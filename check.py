import argparse, importlib.util, pathlib, sys, traceback
ROOT=pathlib.Path(__file__).resolve().parent

def check(lesson, solution=False):
    if not lesson.isdigit() or len(lesson)!=2: raise ValueError('Invalid lesson ID')
    if not __debug__: raise RuntimeError('Do not use Python -O')
    folder=ROOT/'labs'/lesson
    spec=importlib.util.spec_from_file_location('learner',folder/('solution.py' if solution else 'exercise.py'))
    f=importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    path=folder/'test_lab.py'
    exec(compile(path.read_text(encoding='utf-8'),str(path),'exec'),{'f':f,'__name__':'__main__'})
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('lesson'); p.add_argument('--solution',action='store_true'); a=p.parse_args()
    try: check(a.lesson,a.solution)
    except Exception: traceback.print_exc(); sys.exit(1)
    print(f'PASS: Lab {a.lesson}')
