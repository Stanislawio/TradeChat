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
def _grab(widget,name):
    from PIL import ImageGrab
    widget.update()
    x,y=widget.winfo_rootx(),widget.winfo_rooty()
    pad=(14,12) if widget is root else (16,14)
    ImageGrab.grab(bbox=(x-pad[0],y-pad[1],x+widget.winfo_width()+pad[0],y+widget.winfo_height()+pad[1]),
                   xdisplay=os.environ.get('DISPLAY')).save(OUT+'/'+name+'.png')
def _tour(steps,i=0,last=None):
    try:
        if last:_grab(*last)
        if last and last[1].endswith('welcome'):welcome_window.destroy()
        if i==len(steps):return root.destroy()
        name=steps[i]
        n='%02d_'%(i+1)
        target=(root,n+name)
        if name in pages:page(name)
        elif name=='welcome':
            if not (globals().get('welcome_window') and welcome_window.winfo_exists()):return _tour(steps,i+1)
            target=(welcome_window,n+name)
        elif name=='telegram':
            if 'welcome_window' in globals() and welcome_window:welcome_window.destroy()
            telegram();target=(tg_window,n+name)
        elif name=='hud':
            tg_window.destroy();page('Обмен')
            for v,c in zip(counts,['2','0','7','0','5']):v.set(c)
            mini()
        elif name=='hud_alert':alert('Заявка в твой отряд')
        root.after(800,lambda:_tour(steps,i+1,target))
    except Exception:
        import traceback;traceback.print_exc();root.destroy()
root.after(1500,lambda:_tour(['welcome']+list(pages)+['telegram','hud','hud_alert']))
'''
src=src.replace('\nroot.mainloop()',tail+'\nroot.mainloop()')
os.chdir(work)
exec(compile(src,str(work/'gifts.py'),'exec'),{'__name__':'__main__','__file__':str(work/'gifts.py'),'OUT':str(out),'os':os})
print('Screenshots:',out)
