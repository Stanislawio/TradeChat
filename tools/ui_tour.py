"""Screenshots of every tab without Windows or the game.

Linux:  sudo apt install python3-tk xvfb && pip install customtkinter pillow
        Xvfb :99 -screen 0 1440x1200x24 &  DISPLAY=:99 python3 tools/ui_tour.py
Windows: python tools/ui_tour.py
Without customtkinter (the fallback every old install starts with):  python3 tools/ui_tour.py --no-ctk
Pictures go to tools/shots/. Settings files are written to a temporary copy, not to your folder.
"""
import os,shutil,sys,tempfile
from pathlib import Path
here=Path(__file__).resolve().parent
if '--no-ctk' in sys.argv:
    sys.modules['customtkinter']=None  # makes "import customtkinter" fail like on a machine without it
work=Path(tempfile.mkdtemp())
shutil.copy(here.parent/'gifts.py',work/'gifts.py')
out=here/'shots'
out.mkdir(exist_ok=True)
src=(work/'gifts.py').read_text(encoding='utf-8')
tail='''
def _tour(keys,i=0):
    from PIL import ImageGrab
    try:
        if i:
            root.update()
            x,y=root.winfo_rootx(),root.winfo_rooty()
            ImageGrab.grab(bbox=(x-14,y-12,x+root.winfo_width()+14,y+root.winfo_height()+12),
                           xdisplay=os.environ.get('DISPLAY')).save(OUT+'/%d_%s.png'%(i,keys[i-1]))
        if i<len(keys):
            page(keys[i])
            root.after(700,lambda:_tour(keys,i+1))
        else:root.destroy()
    except Exception:
        import traceback;traceback.print_exc();root.destroy()
root.after(1200,lambda:_tour(list(pages)))
'''
src=src.replace('\nroot.mainloop()',tail+'\nroot.mainloop()')
os.chdir(work)
exec(compile(src,str(work/'gifts.py'),'exec'),{'__name__':'__main__','__file__':str(work/'gifts.py'),'OUT':str(out),'os':os})
print('Screenshots:',out)
