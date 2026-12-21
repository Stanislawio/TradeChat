import ctypes,json,subprocess,sys
import tkinter as tk
from pathlib import Path
icons=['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']
names = ['Огромные', 'Большие', 'Обычные','Маленькие','Скромные']
def speak(total):
    command="""Add-Type -AssemblyName System.Speech
$s=New-Object System.Speech.Synthesis.SpeechSynthesizer
$v=$s.GetInstalledVoices() | Where-Object {$_.VoiceInfo.Culture.Name -eq 'ru-RU'} | Select-Object -First 1
if($v){$s.SelectVoice($v.VoiceInfo.Name)}
$s.Speak('"""+str(total)+"')"
    subprocess.Popen(['powershell.exe','-NoProfile','-Command',command],creationflags=0x08000000)

if sys.platform=='win32': ctypes.windll.user32.SetProcessDPIAware()
root=tk.Tk()
root.title('TradeChat Pro')
root.attributes('-topmost',True)
root.geometry('+18+60')
root.resizable(False,False)
# ---- THEME: TradeChat Pro design (palette and rules in COLLAB.md) ----
T=dict(bg='#0A0C0F',deep='#07090B',card='#10141A',line='#1D232B',btn='#12161C',btn_line='#1F262F',hover='#1A2028',
       field='#0E1217',text='#ECEFF3',text2='#9AA4B1',text3='#8B95A2',signal='#CCFF4D',scan='#4CC9F0',
       alert='#FFB340',plus='#4ADE80',violet='#B48CFF',on_color='#0A0C0F',on_alert='#1C1406',tg='#12202A')
GIFT_COLORS=['#FFB340','#B48CFF','#4CC9F0','#6EE7A0','#8E9AA8']
bg=T['bg']
mint=T['signal']
blue=T['scan']
import tkinter.font as tkfont
_families=set(tkfont.families(root))
FONT=next((f for f in ('Segoe UI Variable Text','Segoe UI','Inter','DejaVu Sans') if f in _families),'TkDefaultFont')
MONO=next((f for f in ('JetBrains Mono','Cascadia Mono','Consolas','DejaVu Sans Mono') if f in _families),'TkFixedFont')
root.config(bg=bg,padx=14,pady=12)
for attr,val in [('Font','{'+FONT+'} 10'),('Background',bg),('Foreground',T['text']),('relief','flat'),('borderWidth',0),
                 ('highlightThickness',0),('Button.cursor','hand2'),('Button.padY',7),('Button.padX',5),
                 ('activeBackground',T['hover']),('activeForeground',T['text']),('selectColor',T['field']),
                 ('troughColor',T['btn'])]:
    root.option_add('*'+attr,val)

# Rounded buttons and switches come from customtkinter when it is installed (Start.bat installs it).
# Without it the app falls back to plain tkinter with the same colors.
try:
    import customtkinter as ctk
    ctk.set_appearance_mode('dark')
except Exception:
    ctk=None
def _light(color):
    try:
        r,g,b=(int(color[i:i+2],16) for i in (1,3,5))
        return .2126*r+.7152*g+.0722*b>140
    except (TypeError,ValueError):return False
def _mix(color,amount=.14):
    try:
        r,g,b=(int(color[i:i+2],16) for i in (1,3,5))
        return '#%02x%02x%02x'%tuple(round(c+(255-c)*amount) for c in (r,g,b))
    except (TypeError,ValueError):return color
_tk_only={'padx','pady','relief','highlightthickness','bd','borderwidth','justify','activeforeground','overrelief',
          'width','selectcolor','wraplength'}
def _ctk_options(kw):
    out={}
    for k,v in kw.items():
        if k in _tk_only:continue
        if k=='bg':
            out['fg_color']=v
            out['hover_color']=T['hover'] if v==T['btn'] else _mix(v)
            out['border_width']=1 if v==T['btn'] else 0
        elif k=='fg':out['text_color']=v
        elif k=='activebackground':out['hover_color']=v
        elif k=='image':out['image']=v or None
        else:out[k]=v
    return out
if ctk:
    class Btn(ctk.CTkButton):
        # Accepts the tkinter options used in this file (bg, fg, pady...) and maps them to customtkinter.
        def __init__(self,master=None,**kw):
            options=dict(text='',corner_radius=9,height=34,width=20,border_width=1,border_color=T['btn_line'],
                         fg_color=T['btn'],hover_color=T['hover'],text_color=T['text'],font=(FONT,12,'bold'))
            options.update(_ctk_options(kw))
            if 'fg' not in kw:options['text_color']=T['on_color'] if _light(options['fg_color']) else T['text']
            super().__init__(master,**options)
        def config(self,**kw):
            options=_ctk_options(kw)
            if 'fg_color' in options and 'text_color' not in options:
                options['text_color']=T['on_color'] if _light(options['fg_color']) else T['text']
            self.configure(**options)
        def cget(self,key):
            return super().cget({'bg':'fg_color','fg':'text_color'}.get(key,key))
    class Check(ctk.CTkSwitch):
        def __init__(self,master=None,**kw):
            options=dict(progress_color=T['signal'],button_color=T['text'],button_hover_color='#FFFFFF',
                         fg_color=T['hover'],text_color=T['text'],font=(FONT,12),switch_width=36,switch_height=18,
                         onvalue=True,offvalue=False)
            options.update({k:v for k,v in kw.items() if k not in _tk_only and k!='bg'})
            super().__init__(master,**options)
        def config(self,**kw):
            self.configure(**{k:v for k,v in kw.items() if k not in _tk_only and k!='bg'})
else:
    # Updates replace only gifts.py, so install customtkinter here for the next start as well.
    if sys.platform=='win32' and Path(sys.executable).parent.parent.name=='env':
        try:subprocess.Popen([sys.executable,'-m','pip','install','-q','--disable-pip-version-check','customtkinter'],creationflags=0x08000000)
        except OSError:pass
    def Btn(master=None,**kw):
        kw.setdefault('bg',T['btn'])
        kw.setdefault('fg',T['on_color'] if _light(kw['bg']) else T['text'])
        return tk.Button(master,**kw)
    def Check(master=None,**kw):
        if 'bg' in kw:kw.setdefault('activebackground',kw['bg'])
        return tk.Checkbutton(master,**kw)
file=Path(__file__).with_name('presets.json')
def read(path):
    try:
        data=json.loads(path.read_text('utf8'))
        return data if isinstance(data,dict) else {}
    except (OSError,ValueError): return {}
rates={'buy':[13200,10200,5000,5000,5000],'sell':[14500,11000,6500,6500,6500]}
saved=read(file) if file.exists() else {'buy':read(file.with_name('trade.json')).get('prices')}
for key in rates:
    v=saved.get(key)
    if isinstance(v,list) and len(v)==5 and all(type(n)==int and n>=0 for n in v): rates[key]=v
mode='buy'
loading=False
prices=[tk.StringVar() for _ in names]
counts=[tk.StringVar(value='0') for _ in names]
total=tk.StringVar()
status=tk.StringVar()
fields=[]
buttons={}
photos=[]
import sqlite3,datetime
from tkinter import messagebox
prefs_path=file.with_name('view.json')
prefs=read(prefs_path)
def save_view():
    replace(prefs_path,json.dumps(prefs).encode())
def option(key,default=False):
    var=tk.BooleanVar(value=prefs.get(key,default))
    def change(*_):
        prefs[key]=var.get()
        save_view()
    var.trace_add('write',change)
    return var
auction=tk.BooleanVar()
def net(n,fee):
    return n*95//100 if fee else n
def money(n):
    return f'{n:,} ₽'.replace(',',' ')
def today():
    return datetime.date.today().isoformat()
db=sqlite3.connect(file.with_name('trades.sqlite3'),isolation_level=None)
db.execute('CREATE TABLE IF NOT EXISTS deals(id INTEGER PRIMARY KEY, stamp TEXT, side TEXT, fee INTEGER, items TEXT, amount INTEGER, profit INTEGER)')
db.execute('CREATE TABLE IF NOT EXISTS reports(day TEXT PRIMARY KEY)')
def inventory():
    stock=[[0,0] for _ in names]
    for side,items in db.execute('SELECT side,items FROM deals ORDER BY id'):
        for s,(q,cost,price) in zip(stock,json.loads(items)):
            sign=1 if side=='buy' else -1
            s[0]+=sign*q
            s[1]+=sign*cost
    return stock
def profit(day=None):
    return db.execute('SELECT coalesce(sum(profit),0) FROM deals'+(' WHERE substr(stamp,1,10)=?' if day else ''),(day,) if day else ()).fetchone()[0]
def record():
    if scanning and reader_auto and has_input():stop_scan()
    if scanning:return assist.set('Сначала «В расчёт» или «Стоп»')
    n=calc()
    if n is None:return
    q=[int(v.get() or 0) for v in counts]
    if not sum(q):return status.set('Введи количество')
    if n>10**15:return status.set('Слишком большая сумма')
    db.execute('BEGIN IMMEDIATE')
    try:
        items=[]
        for name,qty,p,(units,cost) in zip(names,q,rates[mode],inventory()):
            if mode=='sell' and qty>units:return status.set(f'{name} • на складе {units}')
            basis=qty*p if mode=='buy' else (cost*qty+units//2)//units if units else 0
            items.append([qty,basis,p])
        gain=n-sum(i[1] for i in items) if mode=='sell' else 0
        db.execute('INSERT INTO deals(stamp,side,fee,items,amount,profit) VALUES(?,?,?,?,?,?)',
          (time.strftime('%Y-%m-%d %H:%M:%S'),mode,int(mode=='sell' and auction.get()),json.dumps(items),n,gain))
        db.commit()
    finally:
        if db.in_transaction:db.rollback()
    clear()
    after_trade()
    status.set('Записано • '+money(n) if mode=='buy' else 'Прибыль • '+money(gain))

def calc(*_):
    if loading:return
    if 'reader_auto' in globals() and reader_auto and has_input():stop_scan()
    status.set('')
    try:
        p=[int(v.get()) for v in prices]
        if min(p)<0:raise ValueError
        if rates[mode]!=p or not file.exists():
            rates[mode]=p
            if 'auto_ad' in globals():
                generate_ad()
                if scanning:invalidate()
            try:
                tmp=file.with_suffix('.tmp')
                tmp.write_text(json.dumps(rates),'utf8')
                tmp.replace(file)
            except OSError:status.set('Не удалось сохранить цены')
        q=[int(v.get() or '0') for v in counts]
        if min(q)<0:raise ValueError
    except ValueError:
        if globals().get('scanning'):stop_scan()
        exchange_details([0]*5,[0]*5,0)
        estimate.config(text='—')
        badge.config(text='—')
        balance_after.config(text='—')
        total.set('Проверь числа')
        return
    n=sum(x*y for x,y in zip(p,q))
    if mode=='sell' and auction.get():
        status.set('Комиссия 5% • '+money(n-net(n,True)))
        n=net(n,True)
    total.set(f'{n:,} ₽'.replace(',',' '))
    badge.config(text=f'{sum(q)} шт.')
    exchange_details(p,q,n)
    return n

def switch(key):
    global loading,mode
    if any(not x.get().strip().isdecimal() for x in prices) and not loading:
        status.set('Сначала заполни цены')
        return
    loading=True
    mode=key
    if 'scanning' in globals():stop_scan()
    if 'fee_button' in globals():
        page('Обмен')
    for var,v in zip(prices,rates[key]):var.set(str(v))
    color=mint if key=='buy' else blue
    for k,b in buttons.items():
        b.config(bg=color if k==key else T['btn'],fg=bg if k==key else T['text2'])
    caption.config(text='К ОПЛАТЕ' if key=='buy' else 'АУКЦИОН −5%' if auction.get() else 'К ПОЛУЧЕНИЮ')
    amount.config(fg=color)
    loading=False
    calc()
    if 'auto_ad' in globals():generate_ad()
    fields[0].focus_set()
    fields[0].select_range(0,'end')

def clear():
    for v in counts:v.set('0')
    fields[0].focus_set()
    fields[0].select_range(0,'end')

def output(voice=False):
    global last_copy
    if change_streak:return assist.set("Дождись проверки стопок")
    n=single_preview()
    from_scan=n is not None
    if n is None:
        if scanning and not has_input():
            return status.set('Сначала выбери область в «В расчёт»' if len(screen_quotes)>1 else 'Нет готовой оценки')
        n=calc()
    if n is None:return
    if voice:speak(n)
    else:
        root.clipboard_clear()
        root.clipboard_append(str(n))
        last_copy=str(n) if from_scan else None
        status.set('Сумма скопирована')

def put(w,r,c=0,span=1):
    w.grid(row=r,column=c,columnspan=span,sticky='nsew',padx=2,pady=2)
    return w
bold=(FONT,11,'bold')
tabs=put(tk.Frame(),0,0,3)
for j,(k,title) in enumerate([('buy','Скупка'),('sell','Продажа')]):
    tabs.columnconfigure(j,weight=1,uniform='tab')
    buttons[k]=Btn(tabs,text=title,font=bold,command=lambda k=k:switch(k))
    buttons[k].grid(row=0,column=j,sticky='ew',padx=(0,2) if not j else (2,0))
def trade_card(parent):
    if ctk:
        return ctk.CTkFrame(parent,fg_color=T['card'],border_color=T['line'],border_width=1,corner_radius=12)
    return tk.Frame(parent,bg=T['card'],highlightbackground=T['line'],highlightthickness=1)

def trade_label(parent,text='',color=None,size=12,mono=False,heavy=False,**kwargs):
    return tk.Label(parent,text=text,bg=T['card'],fg=color or T['text'],
        font=(MONO if mono else FONT,-size,'bold' if heavy else 'normal'),**kwargs)

def projected_stock():
    # Refresh cost bases only when the local ledger or another connection changed.
    key=(db.total_changes,db.execute('PRAGMA data_version').fetchone()[0])
    if getattr(projected_stock,'key',None)!=key:
        projected_stock.stock=inventory()
        projected_stock.key=key
    return projected_stock.stock

def exchange_details(p,q,n):
    accent=mint if mode=='buy' else blue
    gross=sum(a*b for a,b in zip(p,q))
    for i,(price,qty) in enumerate(zip(p,q)):
        subtotals[i].config(text=money(price*qty),fg=T['text'] if qty else T['text3'])
        fields[i].config(fg=accent if qty else T['text2'],highlightcolor=accent)
    composition(p,q)
    if mode=='buy':
        revenue=net(sum(a*b for a,b in zip(rates['sell'],q)),auction.get())
        gain=revenue-gross
        title='Прогноз прибыли'+(' с комиссией' if auction.get() else '')
    else:
        stock=projected_stock()
        valid=all(qty<=u for qty,(u,c) in zip(q,stock))
        gain=n-sum((c*qty+u//2)//u for qty,(u,c) in zip(q,stock) if u) if valid else None
        title='Прибыль от продажи'
    margin.config(text=title)
    estimate.config(text='Не хватает на складе' if gain is None else ('+' if gain>0 else '')+money(gain),
                    fg=T['plus'] if gain and gain>0 else '#FF8585' if gain is None or gain<0 else T['text2'])
    cash=balance() if 'balance' in globals() else None
    remaining=None if cash is None else cash+(-n if mode=='buy' else n)
    balance_after.config(text='Задать баланс' if remaining is None else money(remaining),
                         fg=blue if remaining is None else '#FF8585' if remaining<0 else T['text'])
    if 'record_button' in globals() and record_button.cget('bg')!=accent:record_button.config(bg=accent)

def composition(p,q):
    mix.delete('all')
    width=max(1,mix.winfo_width())
    costs=[a*b for a,b in zip(p,q)]
    value=sum(costs)
    offset=0
    for cost,color in zip(costs,GIFT_COLORS):
        if cost and value:
            end=offset+width*cost/value
            mix.create_rectangle(offset,0,end,5,fill=color,outline='')
            offset=end

def step(i,delta):
    counts[i].set(str(max(0,int(counts[i].get() or 0)+delta)))

overview_panel=put(tk.Frame(root),1,0,3)
head=trade_card(overview_panel)
head.pack(fill='x')
head.columnconfigure(0,weight=1)
head.columnconfigure(1,weight=1)
caption=trade_label(head,color=T['text2'],size=11,heavy=True)
caption.grid(row=0,column=0,sticky='w',padx=14,pady=(10,0))
badge=trade_label(head,color=blue,mono=True,heavy=True)
badge.grid(row=0,column=1,sticky='e',padx=14,pady=(10,0))
amount=trade_label(head,mono=True,size=42,heavy=True,textvariable=total,cursor='hand2')
amount.grid(row=1,column=0,columnspan=2,sticky='w',padx=12)
amount.bind('<Button-1>',lambda e:output())
mix=tk.Canvas(head,height=5,width=1,bg=T['line'],highlightthickness=0)
mix.grid(row=2,column=0,columnspan=2,sticky='ew',padx=15,pady=5)
mix.bind('<Configure>',lambda e:composition(rates[mode],[int(v.get() or 0) for v in counts]))
margin=trade_label(head,color=T['text2'])
margin.grid(row=3,column=0,sticky='w',padx=(14,0))
estimate=trade_label(head,mono=True,heavy=True)
estimate.grid(row=3,column=1,sticky='e',padx=(0,14))
quick=tk.Frame(head,bg=T['card'])
quick.grid(row=4,column=0,columnspan=2,sticky='ew',padx=10,pady=(6,10))
for j,(text,fn) in enumerate([('Копировать',output),('Озвучить',lambda:output(True))]):
    quick.columnconfigure(j,weight=1,uniform='quick')
    Btn(quick,text=text,command=fn).grid(row=0,column=j,sticky='ew',padx=2)
scan_box=trade_card(overview_panel)
scan_box.pack(fill='x',pady=(4,0))
scan_box.columnconfigure(0,weight=1)
subtotals=[]
gift_images=[]
gift_rows=[]
validate_num=(root.register(lambda s:not s or (s.isdecimal() and len(s)<=12)),'%P')
for i,name in enumerate(names):
    photos.append(tk.PhotoImage(data=icons[i]).subsample(2))
    gift=put(trade_card(root),3+i,0,3)
    gift_rows.append(gift)
    gift.columnconfigure(3,weight=1)
    tk.Frame(gift,width=3,bg=GIFT_COLORS[i]).grid(row=0,column=0,rowspan=2,sticky='ns',padx=(7,4),pady=8)
    icon=trade_label(gift,image=photos[i],cursor='hand2')
    icon.grid(row=0,column=1,rowspan=2,pady=4)
    icon.bind('<Button-1>',lambda e,i=i:fields[i].focus_set())
    gift_images.append(icon)
    trade_label(gift,name,size=13,heavy=True).grid(row=0,column=2,sticky='w',padx=(5,0),pady=(5,0))
    unit=tk.Frame(gift,bg=T['card'])
    unit.grid(row=1,column=2,sticky='w',padx=(5,0),pady=(0,5))
    price=tk.Entry(unit,textvariable=prices[i],width=7,validate='key',validatecommand=validate_num,
                   font=(MONO,-12),bg=T['field'],fg=T['text2'],insertbackground='white',highlightcolor=blue,
                   highlightthickness=1,highlightbackground=T['line'])
    price.pack(side='left')
    trade_label(unit,' ₽/шт',T['text3'],10).pack(side='left')
    subtotal=trade_label(gift,mono=True,size=12,heavy=True,width=12,anchor='e')
    subtotal.grid(row=0,column=3,rowspan=2,sticky='e',padx=5)
    subtotals.append(subtotal)
    for col,symbol,delta in [(4,'−',-1),(6,'+',1)]:
        Btn(gift,text=symbol,command=lambda i=i,d=delta:step(i,d),width=2,pady=3).grid(
            row=0,column=col,rowspan=2,sticky='ew',padx=(3,9 if col==6 else 3),pady=5,ipadx=4)
    qty=tk.Entry(gift,textvariable=counts[i],width=5,justify='center',font=(MONO,-14,'bold'),
                 bg=T['field'],insertbackground='white',validate='key',validatecommand=validate_num,
                 highlightthickness=1,highlightbackground=T['btn_line'])
    qty.grid(row=0,column=5,rowspan=2,ipady=6)
    fields.append(qty)
    for e in (price,qty):e.bind('<FocusIn>',lambda ev:ev.widget.select_range(0,'end'))
    qty.bind('<Return>',lambda ev,i=i:fields[(i+1)%5].focus_set())
    for v in (prices[i],counts[i]):v.trace_add('write',calc)
root.iconphoto(True,photos[0])
balance_row=put(tk.Frame(root),8,0,3)
balance_row.columnconfigure(1,weight=1)
tk.Label(balance_row,text='Баланс после сделки',fg=T['text2'],font=(FONT,-12)).grid(row=0,column=0)
balance_after=tk.Label(balance_row,font=(MONO,-13,'bold'),cursor='hand2')
balance_after.grid(row=0,column=1,sticky='e')
balance_after.bind('<Button-1>',lambda e:budget())
put(tk.Label(textvariable=status,fg=blue,font=(FONT,-12)),9,0,3)
def exchange_size(*_):
    small=compact.get()
    for widget in [quick,margin,estimate,*gift_images]:
        if small:widget.grid_remove()
        else:widget.grid()
    for gift in gift_rows:gift.grid_configure(pady=1 if small else 2)
loading=True
switch('buy')
import time
panel=tk.Frame(root)
def show_chat():
    if panel.winfo_manager():
        stop('Остановлено • '+"F7"+' для запуска')
        panel.grid_remove()
    else:panel.grid(row=11,column=0,columnspan=3,sticky='ew')
put(Btn(text='Авточат и разворот  ›',command=lambda:page('Чат'),bg=T['btn']),10,0,3)
settings=file.with_name('chat.json')
opts=read(settings)
msg=tk.StringVar(value=opts.get('text',''))
travel=tk.BooleanVar(value=opts.get('travel',False))
note=tk.StringVar(value="F7"+' — запуск в игре   •   F10 — стоп')
editor=tk.Text(panel,height=3,width=31,wrap='word',bg=T['field'],insertbackground='white')
editor.insert('1.0',msg.get())
editor.grid(row=0,column=0,columnspan=2,sticky='ew',pady=4)
chat_on=tk.BooleanVar(value=opts.get('chat',True))
turn_on=tk.BooleanVar(value=opts.get('rotate',travel.get()))
modes=tk.Frame(panel)
modes.grid(row=1,column=0,columnspan=2)
for j,(label,var) in enumerate([('Авточат',chat_on),('Разворот',turn_on)]):
    Check(modes,text=label,variable=var,selectcolor=T['field']).grid(row=0,column=j)
transition=Check(modes,text='Менять локацию через F',variable=travel,selectcolor=T['field'])
transition.grid(row=1,column=0,columnspan=2)
def sync_modes(*_):
    both=chat_on.get() and turn_on.get()
    if not both:travel.set(False)
    transition.config(state='normal' if both else 'disabled')
    note.set('F7 — один разворот' if turn_on.get() and not chat_on.get() else 'F7 — старт • F10 — стоп')
for var in (chat_on,turn_on):var.trace_add('write',sync_modes)
sync_modes()
opener=tk.StringVar(value=opts.get('opener','Enter'))
tk.Label(panel,text='Открыть чат').grid(row=8,column=0,sticky='w')
menu=tk.OptionMenu(panel,opener,'Enter','/','/ + Backspace')
menu.config(bg=T['btn'],highlightthickness=0)
menu['menu'].config(bg=T['btn'],fg='white')
menu.grid(row=8,column=1)
repeat_last=tk.BooleanVar(value=opts.get('repeat_last',False))
def sync_repeat():
    state='disabled' if repeat_last.get() else 'normal'
    editor.config(state=state)
    menu.config(state=state)
    if repeat_last.get():
        if 'auto_ad' in globals():auto_ad.set(False)
        note.set('Проверь канал и последнее сообщение перед F7')
    else:note.set('F7 — запуск • F10 — стоп')
Check(panel,text='Из истории: Enter → ↑ → Enter',variable=repeat_last,
               command=sync_repeat,selectcolor=T['field']).grid(row=9,column=0,columnspan=2)
sync_repeat()
params={}
for i,(key,title,default) in enumerate([('interval','КД локации, с',30),('turn','Сдвиг мыши для 180°',1200),('load','Загрузка, сек',10),('hold','Удержание F, мс',200)]):
    tk.Label(panel,text=title).grid(row=i+2,column=0,sticky='w')
    v=tk.StringVar(value=opts.get(key,default))
    params[key]=v
    tk.Entry(panel,textvariable=v,width=9,bg=T['field'],insertbackground='white').grid(row=i+2,column=1,pady=2)
tk.Label(panel,text='F6 — привязать игру • F7 — старт',fg=blue).grid(row=6,column=0,columnspan=2)
tk.Label(panel,textvariable=note,wraplength=285,fg=mint).grid(row=7,column=0,columnspan=2)
panel.columnconfigure(0,weight=1)
task=None
held=set()
previous=set()
due=0
def title(hwnd):
    buf=ctypes.create_unicode_buffer(512)
    win.GetWindowTextW(hwnd,buf,512)
    return buf.value.upper()
def release(code):
    win.keybd_event(code,win.MapVirtualKeyW(code,0),3 if code==38 else 2,0)
    held.discard(code)
def stop(reason):
    global task
    task=None
    for code in list(held):release(code)
    note.set(reason)
def press(code,ms):
    held.add(code)
    win.keybd_event(code,win.MapVirtualKeyW(code,0),1 if code==38 else 0,0)
    yield ms
    release(code)
def rotate(o):
    note.set('Поворот • F10 — стоп')
    for i in range(32):
        dx=round((i+1)*o['turn']/32)-round(i*o['turn']/32)
        win.mouse_event(1,dx,0,0,0)
        yield 12

def cycle(o):
    if not o['chat']:
        yield from rotate(o)
        return
    location=0
    ready=[0.0,0.0]
    while True:
        note.set(f'Чат {location+1} • F10 — стоп')
        if o.get('repeat_last'):
            yield from press(13,50)
            yield 300
            yield from press(38,70)
        else:
            yield from press(13 if o['opener']=='Enter' else 0xBF,50)
            yield 300
            if o['opener']=='/ + Backspace':
                yield from press(8,50)
                yield 80
            root.clipboard_clear()
            root.clipboard_append(o['text'])
            yield 60
            if root.clipboard_get()!=o['text']:raise ValueError('Буфер изменился')
            held.add(17)
            win.keybd_event(17,29,0,0)
            yield from press(86,60)
            release(17)
        yield 250
        yield from press(13,50)
        ready[location]=time.monotonic()+o['interval']
        yield 650
        if o['rotate']:
            yield from rotate(o)
        if o['travel']:
            yield 450
            yield from press(70,o['hold'])
            location=1-location
            note.set(f'Переход в локацию {location+1} • F10 — стоп')
            yield o['load']*1000
        next_send=ready[location]
        while time.monotonic()<next_send:
            note.set(f'Локация {location+1} • КД {int(next_send-time.monotonic())+1} с • F10 — стоп')
            yield 100

import os,re
bound=None
def foreground():
    hwnd=win.GetForegroundWindow()
    if not hwnd:return None
    pid=ctypes.c_ulong()
    win.GetWindowThreadProcessId(hwnd,ctypes.byref(pid))
    if not pid.value or pid.value==os.getpid():return None
    return hwnd,pid.value

def bind_game():
    global bound
    current=foreground()
    if not current:
        note.set('Перейди в игру и нажми F6')
        return
    bound=current
    note.set('Привязано: '+(title(current[0])[:35] or 'PID '+str(current[1]))+' • '+"F7"+' — старт')

def interval_seconds(text):
    import math
    try: v=float(text.strip().replace(',','.'))
    except ValueError: v=0
    if not math.isfinite(v) or v<=0:raise ValueError('Интервал должен быть больше 0 с')
    return v

def begin():
    global task,target,due
    target=foreground()
    if not target:
        note.set('Перейди в окно игры')
        return
    if bound is not None:
        if target!=bound:
            note.set('Другое окно • F6 в игре для привязки')
            return
    elif not re.match(r'^(?:STALCRAFT|STALZONE?|СТАЛЗОНА?|СТАЛКРАФТ)(?:$|[: —–-])',title(target[0]).strip()):
        note.set('Нажми F6 в игре для привязки')
        return
    o={k:v.get() for k,v in params.items()}
    o.update(text=editor.get('1.0','end-1c').strip(),chat=chat_on.get(),rotate=turn_on.get(),travel=travel.get(),opener=opener.get(),repeat_last=repeat_last.get())
    if not (o['chat'] or o['rotate']):raise ValueError('Выбери авточат или разворот')
    if o['chat']:
        o['interval']=interval_seconds(o['interval'])
        if not o['repeat_last'] and (not o['text'] or not o['text'].isprintable()):raise ValueError('Введи одну строку')
    if o['rotate']:
        o['turn']=int(o['turn'])
        if not 1<=abs(o['turn'])<=50000:raise ValueError('Проверь сдвиг мыши')
    if o['travel']:
        o['load'],o['hold']=int(o['load']),int(o['hold'])
        if not 1<=o['load']<=600 or not 30<=o['hold']<=10000:raise ValueError('Проверь загрузку и F')
    settings.write_text(json.dumps(o),'utf8')
    task=cycle(o)
    due=time.monotonic()+.35
updating=False
def tick():
    global previous,due
    if updating:
        root.after(100,tick)
        return
    try:
        down={k for k in (17,117,118,121,27) if win.GetAsyncKeyState(k)&32768}
        new=down-previous
        previous=down
        if new & {121,27,118,117}:
            if resume_job:note.set('Возврат отменён • F7 для запуска')
            cancel_resume()
            if scanning and 121 in new:pause_reader()
            elif not reader_auto or 27 not in new:stop_scan()
        bind=117 in new
        start=118 in new
        if new & {121,27} and (accept.get() or accept_req.get() or learning or pending_until):
            accept.set(False)
            accept_req.set(False)
            cancel_squad()
            hint.set('Автопринятие остановлено')
        if task is not None:
            if down & {121,27} or foreground()!=target:
                stop('Остановлено • '+"F7"+' для запуска')
            elif 17 in down and 17 not in held:
                due=time.monotonic()+.15
            elif time.monotonic()>=due:
                wait=next(task)
                due=time.monotonic()+wait/1000
        elif bind:
            bind_game()
            if bound and bound==foreground():
                hint.set('Игра привязана')
                if learning:freeze()
        elif not down & {121,27} and start and not pending_until and not learning and panel.winfo_manager():
            begin()
    except StopIteration:stop('Остановлено')
    except Exception as e:
        stop(str(e))
        report_error('Авточат • '+type(e).__name__)
    root.after(10,tick)
if sys.platform=='win32':
    win=ctypes.windll.user32
    win.GetWindowThreadProcessId.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_ulong)]
    win.GetForegroundWindow.restype=ctypes.c_void_p
    win.GetWindowTextW.argtypes=[ctypes.c_void_p,ctypes.c_wchar_p,ctypes.c_int]
    root.protocol('WM_DELETE_WINDOW',lambda:(stop(''),root.destroy()))
from tkinter import filedialog,messagebox
import tempfile,zipfile
VERSION='2.3.0'
script=Path(__file__).resolve()
backup=script.with_name('gifts.previous.py')
def checked(data):
    if len(data)>2000000 or not all(t in data for t in (b'def cycle(',b'presets.json',b'root.mainloop()')):
        raise ValueError('Это не обновление калькулятора подарков.')
    compile(data,'gifts.py','exec')
    return data

def package(path):
    with zipfile.ZipFile(path) as z:
        entries=[i for i in z.infolist() if i.filename=='gifts.py']
        if len(entries)!=1 or entries[0].file_size>2000000:
            raise ValueError('В архиве нужен один gifts.py в корне.')
        return checked(z.read(entries[0]))

def replace(path,data):
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        tmp=Path(f.name)
        f.write(data)
    try:os.replace(tmp,path)
    finally:tmp.unlink(missing_ok=True)

def install(data):
    old=script.read_bytes()
    if old==data:raise ValueError('Эта версия уже установлена.')
    replace(backup,old)
    replace(script,checked(data))
    try:subprocess.Popen([sys.executable,str(script)],cwd=str(script.parent))
    except OSError:
        replace(script,old)
        raise

def update_app(rollback=False):
    global updating
    if updating:return
    updating=True
    cancel_squad()
    stop('Авточат остановлен')
    try:
        if rollback:
            data=checked(backup.read_bytes())
            text='Вернуть предыдущую версию?'
        else:
            name=filedialog.askopenfilename(parent=root,title='Выбери обновление TradeChat',initialdir=str(Path.home()/'Downloads'),filetypes=[('Обновление ZIP','*.zip')])
            if not name:return
            data=package(name)
            if data==script.read_bytes():
                messagebox.showinfo('Обновление','Эта версия уже установлена.',parent=root)
                return
            text='Установить '+Path(name).name+'? Приложение выполнит код из архива. Продолжай только если доверяешь источнику.'
        if not messagebox.askyesno('Обновление',text+'\nПрограмма перезапустится. Количество подарков сбросится.',parent=root,default='no'):return
        config={k:v.get() for k,v in params.items()}
        config.update(text=editor.get('1.0','end-1c'),chat=chat_on.get(),rotate=turn_on.get(),travel=travel.get(),opener=opener.get(),repeat_last=repeat_last.get())
        replace(settings,json.dumps(config).encode())
        if rollback: replace(pause_file,b'paused')
        install(data)
        root.destroy()
    except Exception as exc:messagebox.showerror('Ошибка обновления',str(exc),parent=root)
    finally:updating=False

put(Btn(text='Обновить из ZIP',command=update_app,bg=T['btn']),12)
put(Btn(text='Откат',command=lambda:update_app(True),state='normal' if backup.exists() else 'disabled',bg=T['btn']),12,1)
put(tk.Label(text='v'+VERSION,fg=blue),12,2)
import hashlib,io,urllib.request
pause_file=script.with_name('updates.paused')
api='https://api.github.com/repositories/1505834041/releases/latest'
def fetch(url,limit):
    req=urllib.request.Request(url,headers={'User-Agent':'TradeChat/'+VERSION})
    with urllib.request.urlopen(req,timeout=4) as response:
        if not response.geturl().startswith('https://'):raise ValueError()
        data=response.read(limit+1)
        if len(data)>limit:raise ValueError()
        return data

def available():
    info=json.loads(fetch(api,300000))
    tag=info['tag_name']
    if info['draft'] or info['prerelease'] or not re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+',tag):
        return
    if tuple(map(int,tag[1:].split('.')))<=tuple(map(int,VERSION.split('.'))):return
    url='https://raw.githubusercontent.com/Stanislawio/TradeChat/'+tag+'/TradeChat.zip'
    blob=fetch(url,3000000)
    if 'sha256:'+hashlib.sha256(blob).hexdigest() not in info['body'].splitlines():raise ValueError()
    data=package(io.BytesIO(blob))
    if ("VERSION='"+tag[1:]+"'").encode() not in data.splitlines():raise ValueError()
    return data

enabled=tk.BooleanVar(value=not pause_file.exists())
def change_updates():
    if enabled.get():pause_file.unlink(missing_ok=True)
    else:replace(pause_file,b'paused')
put(Check(text='Автообновление при запуске',variable=enabled,command=change_updates,selectcolor=T['field']),13,0,3)
if enabled.get() and sys.platform=='win32':
    try:
        print('TradeChat: checking GitHub Releases...')
        newer=available()
        if newer:
            install(newer)
            sys.exit(0)
    except Exception as exc:
        print('Update skipped:',type(exc).__name__)
        status.set('Обновление недоступно')
# Read only a local rectangle of the visible game. Optional Telegram photos are limited to the notification line.
import struct,base64
def pixels(box):
    x,y,w,h=box
    if w<1 or h<1 or w*h>24000000:raise ValueError('Размер области')
    ptr=ctypes.c_void_p
    g=ctypes.windll.gdi32
    for fn in (win.GetDC,g.CreateCompatibleDC,g.CreateDIBSection,g.SelectObject):
        fn.restype=ptr
    src=ptr(win.GetDC(0))
    dst=ptr(g.CreateCompatibleDC(src))
    info=struct.pack('<IiiHHIIiiII',40,w,-h,1,32,0,0,0,0,0,0)
    data=ptr()
    bitmap=ptr(g.CreateDIBSection(dst,info,0,ctypes.byref(data),0,0))
    before=ptr(g.SelectObject(dst,bitmap))
    try:
        if not data or not before or not g.BitBlt(dst,0,0,w,h,src,x,y,0x00CC0020):
            raise RuntimeError('Не удалось прочитать экран')
        g.GdiFlush()
        return ctypes.string_at(data,w*h*4)
    finally:
        if before:g.SelectObject(dst,before)
        g.DeleteObject(bitmap)
        g.DeleteDC(dst)
        win.ReleaseDC(0,src)

def mask(raw):
    # White text over a changing dark background.
    return {i for i,v in enumerate(raw[1::4]) if v>=165 and raw[4*i]>=145 and raw[4*i+2]>=145}

def violet(raw):
    return {i for i,b in enumerate(raw[0::4]) if b>=125 and b-raw[4*i+1]>=38
            and raw[4*i+2]>=95 and raw[4*i+2]-raw[4*i+1]>=22}

def match(ref,all_rows=False):
    matches=[]
    x,y,w,h=ref['box']
    if ref['screen']!=[root.winfo_screenwidth(),root.winfo_screenheight()]:return False
    if any(ref is refs.get(k) for k in ('confirm','request','request_confirm','invite','cross')):
        toast=any(ref is refs.get(k) for k in kinds)
        pad=min(round(ref['screen'][1]*.15),y,ref['screen'][1]-y-h) if toast else 0
        margin=5 if toast and ref is not refs.get('request') else 190
        left=min(x,margin)
        stride=w+left+min(margin,ref['screen'][0]-x-w)
        raw=pixels((x-left,y-pad,stride,h+2*pad))
        now=violet(raw) if ref is refs.get('cross') else mask(raw)
        if ref is refs.get('cross') and len(now)<35:return False
        rows=[0]*(h+2*pad)
        target=[0]*h
        for i in now:rows[i//stride]|=1<<(i%stride)
        for i in ref['points']:target[i//w]|=1<<(i%w)
        size=len(ref['points'])
        if size<35:return False
        limit=(1<<w)-1
        anchor=max(range(h),key=lambda i:target[i].bit_count())
        pattern=target[anchor]
        threshold=pattern.bit_count()*(.55 if toast else .64)
        for dy in range(2*pad,-1,-1):
            if matches and abs(matches[-1][0]-(y-pad+dy+anchor))<max(10,h//2):continue
            rowbits=rows[dy+anchor]
            if rowbits.bit_count()<threshold:continue
            for offset in range(stride-w+1):
                if ((rowbits>>offset)&pattern).bit_count()<threshold:continue
                common=count=0
                for row,t in zip(rows[dy:dy+h],target):
                    line=(row>>offset)&limit
                    common+=(line&t).bit_count()
                    count+=line.bit_count()
                score=2*common/(count+size)
                if score>=(.79 if toast and size>=100 else .85):
                    if not toast:return True
                    if not all_rows:return y-pad+dy+anchor
                    matches.append((y-pad+dy+anchor,x-left+offset,score))
                    break
        return matches if all_rows else False
    now=mask(pixels((x,y,w,h)))
    old=set(ref['points'])
    return len(old)>=35 and 2*len(old & now)>=.85*(len(old)+len(now))

refsfile=file.with_name('squad.json')
refs=read(refsfile)
watch_file=file.with_name('watch.json')
watch=tk.BooleanVar(value=read(watch_file).get('enabled') is True)
def remember_watch(*args):
    try:replace(watch_file,json.dumps({'enabled':watch.get()}).encode())
    except OSError:hint.set('Не удалось сохранить настройку уведомлений')
watch.trace_add('write',remember_watch)
accept=tk.BooleanVar()
accept_req=tk.BooleanVar()
pending_kind='invite'
kinds=('request','invite','cross')
labels={'cross':'Межфракционный отряд','request':'Заявка в твой отряд','invite':'Тебя приглашают в отряд'}

def allow(k):return accept_req if k=='request' else accept
expiry=None
def alert(text):
    global expiry
    if expiry:root.after_cancel(expiry)
    expiry=root.after(15000,banner.grid_remove)
    banner.config(text=time.strftime('%H:%M:%S  ')+text+'  ×',font=(FONT,10,'bold'))
    if 'bubble' in globals() and bubble.winfo_manager():
        global bubble_alert
        bubble_alert=True
        bubble.config(text='●  '+text,bg=T['alert'],fg=T['on_alert'],font=(FONT,12,'bold'))
    else:
        banner.grid()
        banner.lift()
    if sys.platform=='win32':
        import winsound
        try:
            winsound.PlaySound('SystemExclamation',winsound.SND_ALIAS|winsound.SND_ASYNC)
            return
        except RuntimeError:pass
    root.bell()
banner=put(Btn(text='',font=bold,bg=T['alert'],fg=T['on_alert'],command=lambda:banner.grid_remove()),9,0,3)
banner.grid_remove()
hint=tk.StringVar(value='В игре нажми F6 для привязки')
learning=None
def learn(kind):
    global learning
    stop('Настройка отряда')
    banner.grid_remove()
    accept.set(False)
    accept_req.set(False)
    learning=kind
    if kind.endswith('confirm'):
        hint.set('В игре нажми Y. Когда появятся две кнопки в центре, нажми F6')
    else:
        hint.set('F6 при уведомлении слева. Для звука этого достаточно')
def in_dialog(x,y,r,b,w,h,button=False):
    if button:
        return .30*w<x<r<w*.50 and h*.505<y<b<h*.64
    return w*.29<x<r<w*.71 and h*.40<y<b<h*.505
def freeze():
    global learning
    kind,learning=learning,None
    request=kind.startswith('request')
    if kind=='request_confirm':kind='confirm'
    w,h=root.winfo_screenwidth(),root.winfo_screenheight()
    raw=pixels((0,0,w,h))
    rgb=bytearray(w*h*3)
    for j in range(3):rgb[j::3]=raw[2-j::4]
    photo=tk.PhotoImage(data=f'P6 {w} {h} 255\n'.encode()+rgb,format='PPM')
    top=tk.Toplevel(root)
    top.overrideredirect(True)
    top.geometry(f'{w}x{h}+0+0')
    top.attributes('-topmost',True)
    canvas=tk.Canvas(top,highlightthickness=0,cursor='crosshair')
    canvas.pack(fill='both',expand=True)
    canvas.photo=photo
    canvas.create_image(0,0,image=photo,anchor='nw')
    box=canvas.create_rectangle(0,0,0,0,outline='cyan',width=2)
    prompt='Обведи фразу «Новое приглашение в отряд» без ника' if kind=='invite' else ('Обведи текст кнопки принятия' if kind=='button' else '1/2  Обведи «Новое приглашение в отряд» в центре без ника')
    if request:
        prompt='Обведи «хочет вступить в ваш отряд» без ника '+('в центре окна' if kind=='confirm' else 'в нижнем уведомлении')
    if kind=='cross':prompt='Обведи фиолетовое «Новое приглашение в межфракционный отряд» без ника'
    tip=canvas.create_text(w//2,42,text=prompt+'   •   Esc — отмена',fill='yellow',font=('Arial',15,'bold'))
    start=[0,0]
    staged={}
    def finish(e):
        nonlocal kind
        x,r=sorted((start[0],e.x))
        y,b=sorted((start[1],e.y))
        if not (0<=x<r<=w and 0<=y<b<=h and r-x<=700 and b-y<=100):
            canvas.itemconfig(tip,text='Выдели одну строку текста')
            return
        if kind in ('confirm','button') and not in_dialog(x,y,r,b,w,h,kind=='button'):
            if r<w*.3:
                top.destroy()
                learn('request_confirm' if request else 'confirm')
                hint.set('Это уведомление слева. В игре нажми Y, затем F6 на окне с кнопками')
            else:
                canvas.itemconfig(tip,text='Выдели надпись «Подтвердить» слева от «Отменить»' if kind=='button' else 'Выдели текст в центре окна. Нет окна? Esc, затем Y в игре')
            return
        points=(violet if kind=='cross' else mask)(b''.join(raw[(row*w+x)*4:(row*w+r)*4] for row in range(y,b)))
        if len(points)<35 or len(points)>.55*(b-y)*(r-x):
            canvas.itemconfig(tip,text='Выдели светлый текст на тёмном фоне')
            return
        staged[kind]=dict(screen=[w,h],box=[x,y,r-x,b-y],points=sorted(points))
        if kind=='confirm':
            kind='button'
            canvas.itemconfig(tip,text='2/2  Обведи надпись «Подтвердить» на левой кнопке • Esc — отмена')
            canvas.coords(box,0,0,0,0)
            return
        if kind=='button' and (r>=w//2 or y<staged['confirm']['box'][1]):
            canvas.itemconfig(tip,text='Выдели «Подтвердить» слева под приглашением')
            return
        saved_refs={('request_'+k if request and k!='request' else k):v for k,v in staged.items()}
        replace(refsfile,json.dumps({k:{a:b for a,b in v.items() if a!='_match_x'} for k,v in {**refs,**saved_refs}.items()}).encode())
        refs.update(saved_refs)
        for key,button in training.items():
            if key in refs:button.config(text='✓ '+button.cget('text').removeprefix('✓ '))
        top.destroy()
        if kind in kinds:
            recent[kind].clear()
            candidates.pop(kind,None)
            watch.set(True)
            configure_squad()
            hint.set('Звук включён • Вернись в игру. Окно нужно только для автоприёма')
        else:
            hint.set('Окно сохранено • Автоприём включается отдельно')
    canvas.bind('<Button-1>',lambda e:start.__setitem__(slice(None),[e.x,e.y]))
    canvas.bind('<B1-Motion>',lambda e:canvas.coords(box,*start,e.x,e.y))
    canvas.bind('<ButtonRelease-1>',finish)
    top.bind('<Escape>',lambda e:top.destroy())
    top.focus_force()



pending_until=0
def cancel_squad():
    global pending_until,learning
    pending_until=0
    candidates.clear()
    learning=None
    if 89 in held:release(89)

def configure_squad():
    cancel_squad()
    if watch.get() and not any(k in refs for k in kinds):
        watch.set(False)
        hint.set('Сначала настрой текст заявки или приглашения')
    elif watch.get():
        log_event('Включены • '+', '.join(labels[k] for k in kinds if k in refs))
        hint.set('Слежу: '+', '.join(labels[k] for k in kinds if k in refs) if bound else 'Перейди в игру и нажми F6')
    else:hint.set('Оповещения отключены')
    if not watch.get():
        banner.grid_remove()
        for k in kinds[:2]:allow(k).set(False)

def configure_accept(k):
    cancel_squad()
    if allow(k).get():
        prefix='request_' if k=='request' else ''
        if not all(i in refs for i in (k,prefix+'confirm',prefix+'button')):
            allow(k).set(False)
            hint.set('Настрой текст и окно для этого типа')
            return
        watch.set(True)
        configure_squad()
    else:hint.set('Автоприём выключен для этого типа')

def tap_y():
    held.add(89)
    win.keybd_event(89,win.MapVirtualKeyW(89,0),0,0)
    root.after(70,lambda:release(89) if 89 in held else None)

recent={k:[] for k in kinds}
candidates={}
def signature(row,kind,match_x):
    # Keep only local masks of the message line and the time, never the full frame.
    sw=root.winfo_screenwidth()
    width=min(sw,round(370*sw/1440))
    unit=sw/1440
    def sample(left,top,w,h):
        return mask(pixels((left,max(0,top),w,h)))
    raw=pixels((0,max(0,row-round(7*unit)),width,round(15*unit)))
    full=violet(raw) if kind=='cross' else mask(raw)
    ref=refs[kind]
    x=match_x
    edge=x+ref['box'][2]
    if kind=='request':
        nick={i for i in full if round(58*unit)<=i%width<x}
    else:
        nick={i for i in full if i%width>=edge}
    # Store points relative to the matched phrase, so the same message
    # shown with a horizontal shift (e.g. in the chat history) still compares as equal.
    def rel(points):return {(i//width)*8192+(i%width-x+4096) for i in points}
    return (rel(full),
            sample(round(324*unit),row-round(31*unit),round(42*unit),round(17*unit)),rel(nick))

def alike(a,b,minimum):
    if not a or not b:return not a and not b
    return 2*len(a&b)>=minimum*(len(a)+len(b))

def same_event(a,b):
    if min(len(a[2]),len(b[2]))>=16 and not alike(a[2],b[2],.84):return False
    if min(len(a[2]),len(b[2]))>=16 and min(len(a[1]),len(b[1]))>=16 and alike(a[2],b[2],.91) and alike(a[1],b[1],.95):return True
    return alike(a[0],b[0],.91) and (min(len(a[1]),len(b[1]))<16 or alike(a[1],b[1],.92))

# The notification history has a small white close cross beside the clock.
def history_cross(row):
    scale=root.winfo_screenwidth()/1440
    for unit in {1.0,round(scale,2)}:
        if not .65<=unit<=2.5:continue
        radius=max(3,round(4*unit))
        half=radius+max(4,round(8*unit))
        side=half*2+1
        top=round(row-25*unit)-half
        if top<0:continue
        raw=pixels((round(382*unit)-half,top,side,side))
        bright={i for i,g in enumerate(raw[1::4]) if g>=120 and min(raw[4*i],raw[4*i+2])>=110}
        for y in range(radius,side-radius):
            for x in range(half-2,half+3):
                c=y*side+x
                if not any(c+d in bright for d in (0,1,-1,side,-side)):continue
                # Test both diagonals, including even-width icons.
                for gap in (0,1):
                    hits=0
                    for i in range(1,radius+1):
                        for sign in (-1,1):
                            a=c+sign*i*side
                            hits+=int(a-i in bright or a-i+1 in bright)
                            hits+=int(a+i+gap in bright or a+i+gap-1 in bright)
                    if hits<radius*3:continue
                    edges=sum(c+i*d in bright for d in (side,-side,1,-1) for i in range(2,radius+1))
                    if edges<=radius-1:return True
    return False

def in_chat_area(row):
    # The chat window sits in the bottom-left corner (1440×1200: tabs from y≈883, input to y≈1190,
    # scaled by height). A pop-up toast also shows «01:26 ×» beside its text, so the close cross
    # alone does not prove a row is an old chat entry: it must also be inside the chat window.
    sh=root.winfo_screenheight()
    u=sh/1200
    return sh-round((1200-875)*u)<=row<=sh-round(5*u)

def same_recent(a,b):
    # Within a short time the same request can move: toasts shift when the next one
    # arrives and the chat scrolls, so the area above the line (a[1]) changes. The nick
    # and the line itself stay the same, and that is enough to call it one event.
    if min(len(a[2]),len(b[2]))>=16:return alike(a[2],b[2],.88) and alike(a[0],b[0],.88)
    return alike(a[0],b[0],.93)
REPEAT_WINDOW=30

def fresh(kind,row,match_x,history=False):
    # Returns the event signature for a new event, otherwise None.
    # A record remembers whether the event was only seen as an old chat entry
    # (quiet=True): if it later shows up as a normal notification, it is reported.
    now=time.monotonic()
    if not any(abs(row-old)<=3 for old in candidates.get(kind,())):return None
    sig=signature(row,kind,match_x)
    records=recent[kind]
    records[:]=[r for r in records if now-r[0]<600]
    for i,(seen,s,quiet) in enumerate(records):
        if same_event(s,sig) or (now-seen<REPEAT_WINDOW and same_recent(s,sig)):
            if quiet and not history and foreground()==bound:
                records[i]=(now,s,False)
                return s
            records[i]=(now,s,quiet)
            return None
    if foreground()!=bound:return None
    records.append((now,sig,history))
    del records[:-48]
    return sig
def mark_reported(kind,sig):
    records=recent[kind]
    for i,(t,s,_) in enumerate(records):
        if s is sig:records[i]=(t,s,False)

history_since=None
history_last=0
HISTORY_BURST=2.0
# Open chat, measured for 1440x1200 (bottom-left corner): tab bar y=883-914,
# tab captions x=36-385 y=895-908, message input x=25-460 y=1161-1190.
# The window is anchored to the bottom-left, so coordinates are scaled by height.
# These are estimates from screenshots, so every edge is searched in a +-8 px window.
def chat_open():
    sw,sh=root.winfo_screenwidth(),root.winfo_screenheight()
    u=sh/1200
    def X(v):return min(sw,round(v*u))
    def Y(v):return max(0,min(sh,sh-round((1200-v)*u)))
    def edge(x0,x1,y):
        # A long straight horizontal edge, like a frame border, near row y.
        left,width=X(x0),X(x1)-X(x0)
        top=Y(y-8)
        h=Y(y+8)-top
        if width<20 or h<4:return False
        g=pixels((left,top,width,h))[1::4]
        for r in range(2,h):
            row=g[r*width:(r+1)*width]
            prev=g[(r-2)*width:(r-1)*width]
            if sum(abs(a-b)>=22 for a,b in zip(row,prev))>=.75*width:return True
        return False
    def captions():
        left,top=X(36),Y(895)
        width,h=X(385)-left,Y(908)-top
        if width<20 or h<4:return False
        raw=pixels((left,top,width,h))
        area=width*h
        text=len(mask(raw))
        # Light captions on a dark bar, not bright scenery behind a closed chat.
        return .03*area<=text<=.35*area and sum(raw[1::4])/area<110
    if not (edge(25,460,1161) and edge(25,460,1190)):return False
    return captions() or edge(5,460,883) or edge(5,460,914)
chat_seen=False
def squad_step():
    global pending_kind,pending_until,bound
    # After a game restart the window changes; re-bind to a recognized Stalcraft window by itself.
    fg=foreground()
    if fg and fg!=bound and not learning:
        try:
            if recognized_game(fg[0]):
                bound=fg
                log_event('Игра привязана автоматически')
        except Exception:pass
    if learning or not watch.get() or updating or not bound or foreground()!=bound:
        candidates.clear()
        cancel_pending()
        if watch.get() and not learning and not updating and bound and foreground() is not None:
            hint.set('Другое окно • вернись в игру или нажми F6 для привязки')
        return
    if hint.get().startswith(('Другое окно','Сбой захвата')):
        hint.set('Слежу за уведомлениями')
    if pending_until:
        prefix="request_" if pending_kind=="request" else ""
        if time.monotonic()>pending_until:
            cancel_pending()
            hint.set('Подтверждение не найдено • проверь вручную')
        elif allow(pending_kind).get() and match(refs[prefix+'confirm']) and match(refs[prefix+'button']):
            x,y,w,h=refs[prefix+'button']['box']
            cancel_pending()
            if foreground()==bound and win.SetCursorPos(x+w//2,y+h//2):
                pos=(ctypes.c_long*2)()
                if win.GetCursorPos(ctypes.byref(pos)) and tuple(pos)==(x+w//2,y+h//2) and foreground()==bound:
                    win.mouse_event(2,0,0,0,0)
                    win.mouse_event(4,0,0,0,0)
                    hint.set('Нажата кнопка • проверь вступление')
        return
    global history_since,history_last,chat_seen
    found=[]
    visible=0
    summary=[]
    history_rows=False
    for k,short in zip(kinds,('Заявки','Пригл.','Межфр.')):
        if k not in refs:
            summary.append(short+' —')
            continue
        if refs[k]['screen']!=[root.winfo_screenwidth(),root.winfo_screenheight()]:
            summary.append(short+' масштаб!')
            continue
        rows=match(refs[k],all_rows=True) or []
        summary.append(short+' '+str(len(rows)))
        visible+=len(rows)
        for row,x,score in rows:
            history=history_cross(row) and in_chat_area(row)
            history_rows=history_rows or history
            sig=fresh(k,row,x,history)
            if sig is not None:found.append((k,score,history,row,x,sig))
        candidates[k]=[row for row,x,score in rows]
    scan_status.set('  ·  '.join(summary))
    # Opening the chat shows old entries all at once. Only entries that appear in the
    # first seconds after the history became visible are treated as old; a new entry
    # that arrives later while the chat stays open is still reported.
    now=time.monotonic()
    try:chat=chat_open()
    except Exception:chat=False
    opened=chat and not chat_seen
    if chat!=chat_seen:
        chat_seen=chat
        log_event('Чат открыт' if chat else 'Чат закрыт')
    # The 2 s "old entries" window starts only on a real opening of the chat window.
    # Coming back to the game with the chat still open is not an opening: rows that
    # appeared meanwhile are new. History rows alone are a fallback for when the
    # chat frame is not recognized.
    if opened:history_since=now
    elif history_rows and not chat and (history_since is None or now-history_last>1.0):history_since=now
    if chat or history_rows:history_last=now
    old=[item for item in found if item[2] and now-history_since<=HISTORY_BURST]
    for kind,*_ in old:log_event('Пропущено • '+labels[kind]+' • старая запись в чате')
    found=[item for item in found if item not in old]
    for kind,*_,sig in found:mark_reported(kind,sig)
    found=[item[:5] for item in found]
    if not found:return
    if auto_pause.get() and (task is not None or resume_job):
        pause_for_trade()
        if any(item[2] for item in found):cancel_resume()
    pending_kind=found[0][0]
    for kind,score,history,row,x in found:
        suffix=' • новое в чате' if history else ''
        log_event('Распознано • '+labels[kind]+' • '+str(round(score*100))+'%'+suffix)
        event_notice(kind,row,x,labels[kind]+suffix)
    text=labels[pending_kind] if len(found)==1 else 'Новых событий: '+str(len(found))
    hint.set(text)
    alert(text)
    if not scanning and visible==1 and not found[0][2] and found[0][1]>=.85 and pending_kind!='cross' and allow(pending_kind).get() and foreground()==bound:
        if task is not None and note.get().startswith('Локация'):
            stop('Авточат остановлен • приглашение')
        if task is not None or any(win.GetAsyncKeyState(k)&32768 for k in (17,18,16,89,1)):
            hint.set('Отряд • ввод занят, прими вручную')
        elif foreground()==bound:
            pending_until=time.monotonic()+4
            tap_y()
            hint.set('Отряд • жду подтверждение')

def cancel_pending():
    global pending_until
    pending_until=0
    candidates.clear()

scan_status=tk.StringVar(value='Наблюдение выключено')
def monitor():
    try:
        if learning:scan_status.set('Настройка • F6 или Esc')
        elif not watch.get():scan_status.set('Наблюдение выключено')
        elif not bound:scan_status.set('F6 для отряда')
        elif foreground()!=bound:scan_status.set('Пауза • игра не активна')
        elif pending_until:scan_status.set('Ожидаю подтверждение')
        squad_step()
    except Exception as exc:
        cancel_pending()
        candidates.clear()
        report_error('Захват экрана')
        scan_status.set('Сбой захвата • повтор')
        hint.set('Сбой захвата, повторяю: '+str(exc)[:40])
    state=scan_status.get()
    if state.startswith('Заявки'):
        if 'масштаб!' in state:state='проверь масштаб'
        elif not any(k in refs for k in kinds):state='нет образцов'
        else:state='Слежу'
    elif not watch.get() and not learning:state='выключено'
    squad_button.config(text='Отряд • '+state+' ▾')
    live.config(text='Отряд • '+state,wraplength=165)
    root.after(220,monitor)
def toggle_squad():
    if squad.winfo_manager():squad.grid_remove()
    else:squad.grid(row=15,column=0,columnspan=3,sticky='ew')
squad_button=put(Btn(text='Отряд  ▾',command=toggle_squad,bg=T['btn']),14,0,3)
def section(parent,text):
    # Small caps caption above a group, as in the design.
    return tk.Label(parent,text=text,fg=T['text3'],bg=parent.cget('bg'),font=(FONT,8,'bold'),anchor='w')
def card(parent,color=None,line=None):
    return tk.Frame(parent,bg=color or T['card'],highlightthickness=1,highlightbackground=line or T['line'],
                    highlightcolor=line or T['line'],padx=12,pady=10)
ALERT_BG,ALERT_LINE,ALERT_SOFT,ALERT_TEXT='#17120A','#5C4217','#C99A4F','#FFE0AD'
squad=tk.Frame(root)
squad.columnconfigure(0,weight=1)
event_card=card(squad,ALERT_BG,ALERT_LINE)
event_card.grid(row=0,column=0,sticky='ew')
event_card.columnconfigure(0,weight=1)
tk.Label(event_card,text='ПОСЛЕДНЕЕ СОБЫТИЕ',fg=ALERT_SOFT,bg=ALERT_BG,font=(FONT,8,'bold'),anchor='w').grid(row=0,column=0,sticky='w')
last_name=tk.StringVar(value='Заявок пока не было')
tk.Label(event_card,textvariable=last_name,fg=ALERT_TEXT,bg=ALERT_BG,font=(FONT,12,'bold'),justify='left',anchor='w',
         wraplength=290).grid(row=1,column=0,sticky='w',pady=(4,0))
status_box=tk.Frame(squad)
status_box.grid(row=1,column=0,sticky='ew',pady=(8,0))
tk.Label(status_box,textvariable=scan_status,fg=T['text2'],font=(FONT,9),anchor='w',justify='left',wraplength=300).pack(fill='x')
tk.Label(status_box,textvariable=hint,fg=mint,font=(FONT,9),anchor='w',justify='left',wraplength=300).pack(fill='x')
section(squad,'ОТСЛЕЖИВАТЬ').grid(row=2,column=0,sticky='w',pady=(12,4))
watch_card=card(squad)
watch_card.grid(row=3,column=0,sticky='ew')
watch_card.columnconfigure(0,weight=1)
Check(watch_card,text='Уведомления',variable=watch,command=configure_squad,bg=T['card']).grid(row=0,column=0,sticky='w')
Btn(watch_card,text='Проверить звук',command=lambda:alert('Проверка звука')).grid(row=0,column=1,sticky='e')
training={}
for j,k in enumerate(kinds[:2]):
    box=card(squad)
    box.grid(row=4+j,column=0,sticky='ew',pady=(6,0))
    box.columnconfigure((0,1),weight=1,uniform='squad')
    tk.Label(box,text=['Заявки в мой отряд','Приглашения в отряд'][j],bg=T['card'],font=(FONT,11,'bold'),
             anchor='w').grid(row=0,column=0,sticky='w')
    Check(box,text='Автоприём',variable=allow(k),command=lambda k=k:configure_accept(k),bg=T['card']).grid(row=0,column=1,sticky='e')
    for i,(label,kind) in enumerate([('Образец звука',k),('Образец окна','request_confirm' if j==0 else 'confirm')]):
        training[kind]=Btn(box,text=('✓ ' if kind in refs else '')+label,command=lambda k=kind:learn(k))
        training[kind].grid(row=1,column=i,sticky='ew',padx=(0,3) if i==0 else (3,0),pady=(8,0))
training['cross']=Btn(squad,text=('✓ ' if 'cross' in refs else '')+'Межфракционный отряд • образец звука',bg='#1E1830',
                      fg='#CDB6FF',command=lambda:learn('cross'))
training['cross'].grid(row=6,column=0,sticky='ew',pady=(6,0))
section(squad,'ЖУРНАЛ').grid(row=7,column=0,sticky='w',pady=(12,4))
journal=tk.StringVar(value='Событий пока нет')
journal_lines=[]
tk.Label(squad,textvariable=journal,fg=T['text2'],font=(MONO,9),justify='left',anchor='w').grid(row=8,column=0,sticky='w')

import queue,threading,secrets,urllib.error
tg_file=Path(os.environ.get('LOCALAPPDATA',str(file.parent)))/'TradeChat'/'telegram.dat'
def protect(data,decode=False):
    class Blob(ctypes.Structure):
        _fields_=[('size',ctypes.c_uint32),('ptr',ctypes.c_void_p)]
    buf=ctypes.create_string_buffer(data)
    src=Blob(len(data),ctypes.addressof(buf))
    dst=Blob()
    api=ctypes.windll.crypt32
    fn=api.CryptUnprotectData if decode else api.CryptProtectData
    if not fn(ctypes.byref(src),None,None,None,None,1,ctypes.byref(dst)):
        raise OSError('Windows DPAPI')
    try:return ctypes.string_at(dst.ptr,dst.size)
    finally:ctypes.windll.kernel32.LocalFree(ctypes.c_void_p(dst.ptr))

tg={}
tg_status=tk.StringVar(value='Telegram не подключён')
try:
    if tg_file.exists():
        tg=json.loads(protect(tg_file.read_bytes(),True))
        tg_status.set('Telegram подключён')
except Exception:
    tg={}
    tg_status.set('Повтори подключение Telegram')
tg_on=tk.BooleanVar(value=bool(tg.get('enabled')))
tg_tasks=queue.Queue()
tg_results=queue.Queue()
tg_generation=0
tg_window=None
tg_code=None
def save_tg():
    if not tg:return
    tg['enabled']=tg_on.get()
    try:
        tg_file.parent.mkdir(parents=True,exist_ok=True)
        replace(tg_file,protect(json.dumps(tg).encode()))
        tg_status.set('Telegram включён' if tg_on.get() else 'Telegram выключен')
    except Exception:tg_status.set('Не сохранено • действует до выхода')
def tg_api(token,method,body):
    if not re.fullmatch(r'[0-9]+:[A-Za-z0-9_-]{20,}',token):raise ValueError()
    req=urllib.request.Request('https://api.telegram.org/bot'+token+'/'+method,
        data=json.dumps(body).encode(),headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=8) as response:
        result=json.load(response)
    if not result.get('ok'):raise ValueError()
    return result['result']

def personal_chat(updates,code):
    for update in reversed(updates):
        m=update.get('message',{})
        c=m.get('chat',{})
        if c.get('type')=='private' and c.get('id') and c['id']==m.get('from',{}).get('id') and m.get('text','').strip()==code:
            return c['id']

def tg_worker():
    while True:
        gen,action,config,text=tg_tasks.get()
        if gen!=tg_generation:continue
        linked=None
        try:
            token=config['token']
            if action=='link':
                chat=personal_chat(tg_api(token,'getUpdates',{'timeout':0,'limit':100}),text)
                if not chat:
                    tg_results.put((gen,'Отправь код боту в личку и повтори',None))
                    continue
                config['chat_id']=chat
                text='TradeChat • Уведомления об отряде подключены'
            if gen!=tg_generation:continue
            for attempt in range(3):
                if gen!=tg_generation:break
                try:
                    if config.get('photo'):
                        try:photo_api(token,config['chat_id'],text,config['photo'])
                        except Exception:
                            config.pop('photo',None)
                            tg_api(token,'sendMessage',{'chat_id':config['chat_id'],'text':text})
                            log_event('Снимок не отправлен • доставлен текст')
                    else:tg_api(token,'sendMessage',{'chat_id':config['chat_id'],'text':text})
                    break
                except (OSError,urllib.error.URLError) as err:
                    if attempt==2 or action!='send':raise
                    delay=2*(attempt+1)
                    if isinstance(err,urllib.error.HTTPError):
                        if err.code==429:
                            delay=int(json.load(err).get('parameters',{}).get('retry_after',5))
                            if not 1<=delay<=60:raise
                        elif err.code<500:raise
                    tg_results.put((gen,f'Сбой сети • повтор через {delay} с',None))
                    time.sleep(delay)
            if gen!=tg_generation:continue
            if config.get('report'):linked={'reported':config['report']}
            if action=='link':linked=config
            message='Отправлено в Telegram'
        except urllib.error.HTTPError as err:
            message={401:'Проверь токен',403:'Разблокируй бота',409:'Бот занят другим приложением',429:'Лимит Telegram. Повтори позже'}.get(err.code,'Ошибка Telegram '+str(err.code))
        except ValueError:message='Проверь токен бота'
        except Exception:message='Telegram недоступен • проверь сеть'
        tg_results.put((gen,message,linked))

def tg_poll():
    global tg
    while not tg_results.empty():
        gen,message,linked=tg_results.get()
        if gen!=tg_generation:continue
        log_event(message)
        tg_status.set(time.strftime('%H:%M:%S ')+message)
        if linked and 'reported' in linked:
            db.execute('INSERT OR IGNORE INTO reports VALUES(?)',(linked['reported'],))
        elif linked:
            tg=linked
            tg_on.set(True)
            save_tg()
            if tg_window and tg_window.winfo_exists():tg_window.destroy()
    root.after(200,tg_poll)

eventfile=file.with_name('events.log')
def log_event(text):
    if threading.current_thread() is threading.main_thread():
        journal_lines.insert(0,time.strftime('%H:%M  ')+text)
        del journal_lines[6:]
        journal.set('\n'.join(journal_lines))
    try:
        if eventfile.exists() and eventfile.stat().st_size>100000:
            eventfile.replace(eventfile.with_suffix('.old'))
        with eventfile.open('a',encoding='utf8') as out:
            out.write(time.strftime('%d.%m %H:%M:%S ')+text+'\n')
    except OSError:pass

def tg_send(text,test=False):
    if tg and (test or tg_on.get()):
        tg_status.set('Отправляю…')
        tg_tasks.put((tg_generation,'send',tg.copy(),'TradeChat • '+text+' • '+time.strftime('%H:%M:%S')))
    elif test:tg_status.set('Сначала подключи бота')
    else:log_event('Telegram отключён или не подключён')

def telegram():
    global tg_window
    if tg_window and tg_window.winfo_exists():
        tg_window.lift()
        return
    stop('Настройка Telegram')
    w=tg_window=tk.Toplevel(root)
    w.title('TradeChat • Telegram')
    w.attributes('-topmost',True)
    w.configure(bg=bg,padx=16,pady=14)
    def line(widget):
        widget.pack(fill='x',pady=4)
        return widget
    tk.Label(w,text='Telegram',font=(FONT,16,'bold'),anchor='w').pack(fill='x')
    tk.Label(w,text='Заявки в отряд и итоги дня — в личку твоему боту',fg=T['text2'],anchor='w').pack(fill='x',pady=(0,8))
    code='TC-'+secrets.token_hex(4).upper()
    def step(n,text):
        box=card(w)
        box.pack(fill='x',pady=4)
        box.columnconfigure(1,weight=1)
        tk.Label(box,text=str(n),bg=mint,fg=T['on_color'],font=(MONO,10,'bold'),width=2).grid(row=0,column=0,sticky='n',padx=(0,10))
        tk.Label(box,text=text,bg=T['card'],justify='left',anchor='w',wraplength=280).grid(row=0,column=1,sticky='w')
        return box
    def copy_code():
        root.clipboard_clear()
        root.clipboard_append(code)
    step(1,'Создай отдельного бота: @BotFather → /newbot')
    entry=tk.Entry(step(2,'Вставь токен бота — только в это поле'),show='*',bg=T['field'],insertbackground='white',
                   highlightthickness=1,highlightbackground=T['btn_line'],highlightcolor=mint)
    entry.grid(row=1,column=1,sticky='ew',pady=(8,0),ipady=4)
    Btn(step(3,'Отправь своему боту этот код в личку'),text=code+'  •  Копировать',command=copy_code).grid(row=1,column=1,sticky='ew',pady=(8,0))
    def link():
        global tg_generation
        token=entry.get().strip()
        if not token:return tg_status.set('Вставь токен')
        tg_generation+=1
        tg_status.set('Проверяю код…')
        tg_tasks.put((tg_generation,'link',{'token':token},code))
    line(Btn(w,text='Подключить и отправить тест',command=link,bg=mint,fg=bg))
    def disconnect():
        global tg_generation,tg
        tg_generation+=1
        tg={}
        tg_on.set(False)
        try:tg_file.unlink(missing_ok=True)
        except OSError:return tg_status.set('Не удалось удалить telegram.dat')
        tg_status.set('Telegram отключён')
        w.destroy()
    if tg:
        line(Check(w,text='Пересылать уведомления',variable=tg_on,command=save_tg,selectcolor=T['field']))
        line(Btn(w,text='Проверить доставку',command=lambda:tg_send('Проверка связи',True),bg=T['btn']))
        line(Btn(w,text='Удалить подключение',command=disconnect,bg=T['btn']))
    line(Btn(w,text='Открыть журнал',command=lambda:os.startfile(str(eventfile)) if eventfile.exists() else tg_status.set('Журнал пуст'),bg=T['btn']))
    line(tk.Label(w,textvariable=tg_status,fg=blue))

put(Btn(text='Telegram',command=telegram,bg=T['tg']),16)
put(tk.Label(textvariable=tg_status,fg=blue,wraplength=140),16,1,2)
def action(parent,title,fn):
    b=Btn(parent,text=title,command=fn,bg=T['btn'],pady=5)
    b.pack(fill='x',pady=2)
    return b

def overview(day):
    buys,sales=db.execute("SELECT coalesce(sum(CASE WHEN side='buy' THEN amount END),0),coalesce(sum(CASE WHEN side='sell' THEN amount END),0) FROM deals WHERE substr(stamp,1,10)=?",(day,)).fetchone()
    return f'{day}\nКуплено на {money(buys)}\nПолучено {money(sales)}\nПрибыль {money(profit(day))}'
def send_summary():
    if tg and tg_on.get():tg_send(overview(today()))
    else:tg_status.set('Включи Telegram')
period=tk.StringVar(value='День')
def dashboard_data():
    end=datetime.date.fromisoformat(today())
    days=[end-datetime.timedelta(days=i) for i in range(6,-1,-1)]
    daily_profit=dict(db.execute("SELECT substr(stamp,1,10),sum(profit) FROM deals WHERE stamp>=? AND stamp<? GROUP BY 1",
                               (days[0].isoformat(),(end+datetime.timedelta(days=1)).isoformat())))
    series=[daily_profit.get(day.isoformat(),0) for day in days]
    result={'День':series[-1],'Неделя':sum(series),'Всё':profit()}
    return days,series,result[period.get()]

def draw_week(canvas,days,values):
    canvas.delete('all')
    step=canvas.winfo_width()/7
    high=max(0,*values)
    low=min(0,*values)
    scale=58/max(1,high-low)
    zero=6+high*scale if high!=low else 64
    canvas.create_line(0,zero,step*7,zero,fill=T['line'])
    for i,(day,value) in enumerate(zip(days,values)):
        x=step*(i+.5)
        color=T['plus'] if value>0 else '#FF8585' if value<0 else T['btn_line']
        length=max(2,abs(value)*scale)
        canvas.create_rectangle(x-step*.26,zero,x+step*.26,zero+(length if value<0 else -length),outline='',fill=color)
        canvas.create_text(x,78,text=day.strftime('%d.%m'),fill=mint if i==6 else T['text2'],font=(MONO,-10))

def refresh_book():
    for w in book.winfo_children():w.destroy()
    days,series,gain=dashboard_data()
    def select(key):
        period.set(key)
        refresh_book()
    bar=tk.Frame(book)
    bar.pack(fill='x',pady=(0,6))
    for i,key in enumerate(('День','Неделя','Всё')):
        bar.columnconfigure(i,weight=1,uniform='period')
        Btn(bar,text=key,bg=mint if key==period.get() else T['btn'],
            command=lambda key=key:select(key)).grid(row=0,column=i,sticky='ew',padx=2)
    graph=trade_card(book)
    graph.pack(fill='x')
    graph.columnconfigure(0,weight=1)
    title={'День':'СЕГОДНЯ','Неделя':'ЗА 7 ДНЕЙ','Всё':'ЗА ВСЁ ВРЕМЯ'}[period.get()]
    trade_label(graph,'ПРИБЫЛЬ '+title,T['text2'],11,heavy=True).grid(row=0,column=0,sticky='w',padx=13,pady=(10,0))
    trade_label(graph,money(gain),mint if gain>=0 else '#FF8585',29,True,True).grid(row=1,column=0,sticky='w',padx=12)
    legend=trade_label(graph,'По дням за последнюю неделю',T['text2'],11)
    legend.grid(row=2,column=0,sticky='w',padx=13)
    canvas=tk.Canvas(graph,width=350,height=90,bg=T['card'],highlightthickness=0)
    canvas.grid(row=3,column=0,sticky='ew',padx=10,pady=(1,6))
    canvas.bind('<Configure>',lambda e:draw_week(canvas,days,series))
    def describe_day(e):
        i=min(6,max(0,e.x*7//canvas.winfo_width()))
        legend.config(text=days[i].strftime('%d.%m.%Y')+'   •   '+money(series[i]))
    canvas.bind('<Motion>',describe_day)
    canvas.bind('<Leave>',lambda e:legend.config(text='По дням за последнюю неделю'))
    stock=inventory()
    summary=tk.Frame(book)
    summary.pack(fill='x',pady=6)
    cash=balance()
    for i,(name,value,color) in enumerate([('БАЛАНС  /  ИЗМЕНИТЬ',money(cash) if cash is not None else 'Задать', '#FF8585' if check_budget() else blue),
                                           ('НА СКЛАДЕ • '+str(sum(u for u,c in stock))+' шт.',money(sum(c for u,c in stock)),T['text'])]):
        summary.columnconfigure(i,weight=1,uniform='summary')
        item=trade_card(summary)
        item.grid(row=0,column=i,sticky='ew',padx=(0,3) if not i else (3,0))
        for j,widget in enumerate([trade_label(item,name,T['text2'],10,heavy=True),trade_label(item,value,color,15,True,True)]):
            widget.grid(row=j,column=0,sticky='w',padx=10,pady=(7,0) if not j else (1,7))
            if i==0:
                widget.config(cursor='hand2')
                widget.bind('<Button-1>',lambda e:budget())
    grid=trade_card(book)
    grid.pack(fill='x')
    grid.columnconfigure(1,weight=1)
    def line(i,values):
        for j,value in enumerate(values):
            color=T['text2'] if not i else mint if j==3 else T['text']
            trade_label(grid,value,color,12 if i else 10,bool(i and j),not i).grid(row=i,column=j+1,sticky='e' if j else 'w',padx=8,pady=(9,4) if not i else (4,5))
    line(0,['ПОДАРОК','ШТ.','СРЕДНЯЯ','МИН. ЦЕНА'])
    for i,(u,c) in enumerate(stock):
        tk.Frame(grid,bg=GIFT_COLORS[i],width=3,height=14).grid(row=i+1,column=0,padx=(10,0))
        basis=(c+u-1)//u if u else rates['buy'][i]
        line(i+1,[names[i],u,money(round(c/u)) if u else '—',money((basis*100+94)//95 if auction.get() else basis)])
    Check(book,text='Аукцион • комиссия 5%',variable=auction,command=lambda:(calc(),refresh_book()),selectcolor=T['field']).pack(anchor='w',pady=(7,2))
    tk.Label(book,fg=T['text2'],font=(FONT,-11),text='Без остатка минимум рассчитан по цене скупки.').pack(anchor='w')
    recent_box=trade_card(book)
    recent_box.pack(fill='x',pady=7)
    recent_box.columnconfigure(1,weight=1)
    trade_label(recent_box,'ПОСЛЕДНИЕ СДЕЛКИ',T['text2'],11,heavy=True).grid(row=0,column=0,columnspan=3,sticky='w',padx=10,pady=7)
    rows=db.execute('SELECT stamp,side,fee,amount FROM deals ORDER BY id DESC LIMIT 3').fetchall()
    if not rows:trade_label(recent_box,'Здесь появятся записанные сделки',T['text3']).grid(row=1,column=0,columnspan=3,padx=10,pady=(0,10))
    for i,(stamp,side,fee,n) in enumerate(rows,1):
        trade_label(recent_box,stamp[8:10]+'.'+stamp[5:7]+'  '+stamp[11:16],T['text2'],11,True).grid(row=i,column=0,padx=10,pady=(0,6))
        trade_label(recent_box,'Скупка' if side=='buy' else 'Аукцион' if fee else 'Продажа').grid(row=i,column=1,sticky='w',pady=(0,6))
        trade_label(recent_box,('−' if side=='buy' else '+')+money(n),T['text'] if side=='buy' else T['plus'],12,True).grid(row=i,column=2,sticky='e',padx=10,pady=(0,6))
    action(book,'История сделок',history)
    action(book,'Отправить итог дня в Telegram',send_summary)
def history():
    w=tk.Toplevel(root)
    w.title('TradeChat • История сделок')
    w.attributes('-topmost',True)
    w.config(bg=bg,padx=10,pady=10)
    box=tk.Listbox(w,width=58,height=13,bg=T['card'],selectbackground=T['hover'],exportselection=False)
    bar=tk.Scrollbar(w,command=box.yview)
    box.config(yscrollcommand=bar.set)
    bar.pack(side='right',fill='y')
    box.pack(fill='both',expand=True)
    detail=tk.Label(w,justify='left',fg=blue)
    detail.pack()
    def show(*_):
        if not box.curselection():return
        items=rows[box.curselection()[0]][4]
        detail.config(text='\n'.join(f'{name}   {q} × {money(p)}' for name,(q,c,p) in zip(names,json.loads(items)) if q))
    box.bind('<<ListboxSelect>>',show)
    def undo():
        if rows and messagebox.askyesno('Отмена','Отменить последнюю сделку?\n'+box.get(0),parent=w):
            db.execute('DELETE FROM deals WHERE id=? AND id=(SELECT max(id) FROM deals)',(rows[0][0],))
            w.destroy()
            check_budget(True)
            if push_stock.get():tg_send(stock_text())
            refresh_book()
            history()
    rows=db.execute('SELECT * FROM deals ORDER BY id DESC').fetchall()
    for _,stamp,side,fee,items,n,g in rows:
        title='Скупка' if side=='buy' else 'Аукцион' if fee else 'Продажа'
        box.insert('end',f'{stamp}   {title}   {money(n)}'+('   •   '+money(g) if side=='sell' else ''))
    if rows:
        box.selection_set(0)
        show()
        action(w,'Отменить последнюю сделку',undo)
    else:detail.config(text='Пока нет сделок')

# Keep existing calculator and macro controls in their original grid.
groups={i:root.grid_slaves(row=i) for i in range(17)}
panel.grid(row=11,column=0,columnspan=3,sticky='ew')
squad.grid(row=15,column=0,columnspan=3,sticky='ew')
groups[11]=[panel]
groups[15]=[squad]
book=put(tk.Frame(root),17,0,3)
options=put(tk.Frame(root),18,0,3)
deal=put(tk.Frame(root),19,0,3)
deal.columnconfigure(1,weight=1)
fee_button=Check(deal,text='Аукцион 5%',variable=auction,command=lambda:(calc(),page('Обмен')),selectcolor=T['field'])
fee_button.grid(row=0,column=0,columnspan=2,sticky='w',pady=(0,4))
Btn(deal,text='Очистить',command=clear,bg=T['btn'],pady=10).grid(row=1,column=0,sticky='nsew',padx=(0,6),ipadx=12)
record_button=Btn(deal,text='Записать сделку',command=record,bg=mint,fg=bg,**({'height':50} if ctk else {'pady':12}))
record_button.grid(row=1,column=1,sticky='ew')
groups.update({17:[book],18:[options],19:[deal]})
nav=put(tk.Frame(root),20,0,3)
tools=put(tk.Frame(root),21,0,3)
compact=option('compact')
compact.trace_add('write',exchange_size)
exchange_size()
shots=option('shots')
ocr=option('ocr',True)
daily=option('daily')
errors=option('errors')
for text,var in [('Читать ники через Windows OCR',ocr),('Telegram • снимок строки с ником',shots),('Telegram • итоги за прошлый день',daily),('Telegram • ошибки программы',errors)]:
    Check(options,text=text,variable=var,selectcolor=T['field']).pack(anchor='w')
tk.Label(options,text='Непрозрачность окна',fg=blue).pack()
def opacity(v):
    root.attributes('-alpha',float(v)/100)
    prefs['opacity']=int(float(v))
scale=tk.Scale(options,from_=45,to=100,orient='horizontal',command=opacity,troughcolor=T['btn'])
scale.pack(fill='x')
scale.set(prefs.get('opacity',100))
opacity(scale.get())
scale.bind('<ButtonRelease-1>',lambda e:save_view())
pages={'Обмен':[0,1,2,3,4,5,6,7,8,9,19],'Склад':[17,16],'Чат':[11],'Отряд':[15,16],'Ещё':[10,12,13,16,18]}
NAV=['Обмен','Склад','Отряд','Ещё']
navbuttons={}
current='Обмен'
def page(key):
    global current
    if task is not None and key!='Чат':stop('Остановлено • смена вкладки')
    if 'scanning' in globals() and key!='Обмен':stop_scan()
    if 'resume_job' in globals() and key!='Чат' and resume_job:cancel_resume()
    current=key
    if key=='Склад':refresh_book()
    for i,widgets in groups.items():
        for w in widgets:
            if i in pages[key] and not (compact.get() and i==2):w.grid()
            else:w.grid_remove()
    active='Ещё' if key=='Чат' else key
    for k,b in navbuttons.items():b.config(bg=mint if k==active else T['btn'],fg=bg if k==active else T['text3'])
    small=compact.get() and key=='Обмен'
    for i in range(5):
        for w in groups[i+3]:
            if isinstance(w,tk.Button):w.config(image='' if small else photos[i],pady=1)
    amount.config(font=(MONO,17 if small else 26,'bold'))
    caption.config(text='К ОПЛАТЕ' if mode=='buy' else 'АУКЦИОН −5%' if auction.get() else 'К ПОЛУЧЕНИЮ')

    fee_button.grid() if mode=='sell' else fee_button.grid_remove()
    root.geometry('')
for i,key in enumerate(NAV):
    nav.columnconfigure(i,weight=1,uniform='nav')
    b=Btn(nav,text=key,command=lambda k=key:page(k),padx=4,pady=6)
    b.grid(row=0,column=i,sticky='ew',padx=1)
    navbuttons[key]=b
def mini():
    cancel_resume()
    stop_scan()
    if task is not None:stop('Остановлено • свёрнуто')
    global bubble_alert
    bubble_alert=False
    bubble.config(text=bubble_text(),bg=T['card'],fg=mint,font=(MONO,14,'bold'))
    for w in root.grid_slaves():
        if w!=bubble:w.grid_remove()
    bubble.grid()
    root.overrideredirect(True)
    root.geometry('')
def bubble_text():
    return '◆  '+total.get()
def restore():
    global bubble_alert
    bubble_alert=False
    bubble.grid_remove()
    root.overrideredirect(False)
    nav.grid()
    tools.grid()
    page(current)
bubble_alert=False
bubble=put(Btn(text='◆  TradeChat',bg=T['card'],fg=mint,font=(MONO,14,'bold'),command=restore),22,0,3)
total.trace_add('write',lambda *_:bubble.config(text=bubble_text()) if bubble.winfo_manager() and not bubble_alert else None)
bubble.grid_remove()
def drag_start(e):
    bubble.offset=(e.x_root-root.winfo_x(),e.y_root-root.winfo_y())
def drag(e):
    x,y=bubble.offset
    root.geometry(f'+{max(0,e.x_root-x)}+{max(0,e.y_root-y)}')
bubble.bind('<ButtonPress-3>',drag_start)
bubble.bind('<B3-Motion>',drag)
tools.columnconfigure(0,weight=1)
live=Btn(tools,command=lambda:page('Отряд'),fg=blue,pady=3,padx=2)
live.grid(row=0,column=0,sticky='ew')
Check(tools,text='Мини',variable=compact,command=lambda:page('Обмен'),selectcolor=T['field']).grid(row=0,column=1)
Btn(tools,text='↘',command=mini,bg=T['btn'],pady=4).grid(row=0,column=2)
page('Обмен')

welcome_window=None
def welcome():
    # First start: what the app does, default prices, optional Telegram, hotkeys.
    global welcome_window
    w=welcome_window=tk.Toplevel(root)
    w.title('TradeChat Pro')
    w.attributes('-topmost',True)
    w.configure(bg=bg,padx=22,pady=20)
    w.resizable(False,False)
    def done():
        prefs['welcomed']=True
        save_view()
        w.destroy()
        page('Обмен')
    w.protocol('WM_DELETE_WINDOW',done)
    tk.Label(w,text='TRADECHAT PRO',fg=mint,font=(MONO,9,'bold'),anchor='w').pack(fill='x')
    tk.Label(w,text='Скупка подарков\nбез калькулятора',font=(FONT,20,'bold'),justify='left',anchor='w').pack(fill='x',pady=(6,4))
    tk.Label(w,text='Видит стопки в обмене, считает сумму и следит за заявками в отряд.',fg=T['text2'],
             justify='left',anchor='w',wraplength=320).pack(fill='x',pady=(0,12))
    def step(n,title,text,color=None):
        box=card(w,line=color)
        box.pack(fill='x',pady=4)
        box.columnconfigure(1,weight=1)
        tk.Label(box,text=str(n),bg=color or T['hover'],fg=T['on_color'] if color else T['text2'],font=(MONO,10,'bold'),
                 width=2).grid(row=0,column=0,rowspan=2,sticky='n',padx=(0,10))
        tk.Label(box,text=title,bg=T['card'],font=(FONT,11,'bold'),anchor='w').grid(row=0,column=1,sticky='w')
        tk.Label(box,text=text,bg=T['card'],fg=T['text2'],font=(FONT,9),anchor='w',justify='left',
                 wraplength=250).grid(row=1,column=1,sticky='w')
        return box
    step(1,'Открой Stalcraft','Окно игры найдётся само. Если нет — нажми F6 в игре.',mint)
    prices_text=' · '.join(money(n) for n in rates['buy'][:2])+' · остальные '+money(rates['buy'][2])
    step(2,'Цены скупки',prices_text+'. Меняются на вкладке «Обмен».')
    tg_step=step(3,'Заявки в Telegram','Необязательно, около минуты.')
    Btn(tg_step,text='Подключить',command=telegram,bg=T['tg']).grid(row=0,column=2,rowspan=2,padx=(8,0))
    keys=tk.Frame(w)
    keys.pack(fill='x',pady=(10,0))
    for i,(key,text) in enumerate([('F6','Привязать игру'),('F10','Пауза и стоп'),('Y','Принять в игре')]):
        keys.columnconfigure(i,weight=1,uniform='keys')
        box=card(keys)
        box.grid(row=0,column=i,sticky='ew',padx=(0 if i==0 else 3,0 if i==2 else 3))
        tk.Label(box,text=key,bg=T['hover'],font=(MONO,10,'bold'),padx=6).pack(anchor='w')
        tk.Label(box,text=text,bg=T['card'],fg=T['text2'],font=(FONT,9)).pack(anchor='w',pady=(6,0))
    Btn(w,text='Начать торговать  →',command=done,bg=mint,font=(FONT,13,'bold')).pack(fill='x',pady=(16,8))
    tk.Label(w,text='Экран обрабатывается только на твоём ПК. TradeChat не нажимает «Подтвердить» и не платит за тебя.',
             fg=T['text3'],font=(FONT,8),justify='left',anchor='w',wraplength=320).pack(fill='x')
    w.update_idletasks()
    w.geometry('+%d+%d'%(root.winfo_x()+root.winfo_width()+12,root.winfo_y()))
if not prefs.get('welcomed'):root.after(400,welcome)

import zlib
def png(raw,w,h,zoom=3):
    def chunk(tag,data):
        return struct.pack('>I',len(data))+tag+data+struct.pack('>I',zlib.crc32(tag+data))
    rows=[]
    for y in range(h):
        row=raw[y*w*4:(y+1)*w*4]
        rows.append((b'\0'+b''.join(row[i:i+3][::-1]*zoom for i in range(0,len(row),4)))*zoom)
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w*zoom,h*zoom,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(rows)))+chunk(b'IEND',b'')

# Windows OCR runs locally. Only image bytes go through stdin.
ocr_script=r"""
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null=[Windows.Storage.Streams.InMemoryRandomAccessStream,Windows.Storage.Streams,ContentType=WindowsRuntime]
$null=[Windows.Graphics.Imaging.BitmapDecoder,Windows.Graphics.Imaging,ContentType=WindowsRuntime]
$null=[Windows.Media.Ocr.OcrEngine,Windows.Foundation,ContentType=WindowsRuntime]
$null=[Windows.Globalization.Language,Windows.Globalization,ContentType=WindowsRuntime]
$m=[System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {$_.Name -eq 'AsTask' -and $_.IsGenericMethod -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'} | Select-Object -First 1
function Resolve-Operation($op,$type){
 $t=$m.MakeGenericMethod($type).Invoke($null,@($op))
 $t.GetAwaiter().GetResult()
}
$s=[Windows.Storage.Streams.InMemoryRandomAccessStream]::new()
$stream=[System.IO.WindowsRuntimeStreamExtensions]::AsStreamForWrite($s)
$b=[Convert]::FromBase64String([Console]::ReadLine())
$stream.Write($b,0,$b.Length)
$stream.Flush()
$s.Seek(0)
$d=Resolve-Operation ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($s)) ([Windows.Graphics.Imaging.BitmapDecoder])
$bmp=Resolve-Operation ($d.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
$engine=[Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage([Windows.Globalization.Language]::new('en-US'))
if(!$engine){$engine=[Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()}
$r=Resolve-Operation ($engine.RecognizeAsync($bmp)) ([Windows.Media.Ocr.OcrResult])
[Console]::Write([Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($r.Text)))
"""
def read_name(data):
    cmd=base64.b64encode(ocr_script.encode('utf-16le')).decode()
    out=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-EncodedCommand',cmd],
        input=base64.b64encode(data)+b'\n',capture_output=True,timeout=5,creationflags=0x08000000,check=True)
    name=''.join(base64.b64decode(out.stdout).decode().split())
    return name if re.fullmatch(r'[\w.×-]{1,32}',name) else ''
def photo_api(token,chat,text,data):
    boundary=secrets.token_hex(20)
    body=bytearray()
    for k,v in [('chat_id',str(chat)),('caption',text)]:
        body.extend(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    body.extend(f'--{boundary}\r\nContent-Disposition: form-data; name="photo"; filename="row.png"\r\nContent-Type: image/png\r\n\r\n'.encode())
    body.extend(data+b'\r\n--'+boundary.encode()+b'--\r\n')
    req=urllib.request.Request('https://api.telegram.org/bot'+token+'/sendPhoto',data=bytes(body),headers={'Content-Type':'multipart/form-data; boundary='+boundary})
    with urllib.request.urlopen(req,timeout=8) as response:
        if not json.load(response).get('ok'):raise ValueError()
names_queue=queue.Queue()
named=queue.Queue()
def recognize():
    while True:
        gen,label,crop,photo,send=names_queue.get()
        nick=''
        if crop:
            try:nick=read_name(crop)
            except Exception:pass
        named.put((gen,label,nick,photo,send))
def event_notice(k,row,x,text):
    send=bool(tg and tg_on.get())
    if sys.platform!='win32' or not (ocr.get() or (shots.get() and send)):
        return tg_send(text)
    photo=crop=None
    try:
        unit=root.winfo_screenwidth()/1440
        y=max(0,row-round(8*unit))
        h=min(round(17*unit),root.winfo_screenheight()-y)
        start,end=round(22*unit),round(366*unit)
        if foreground()!=bound:return tg_send(text)
        raw=pixels((start,y,end-start,h))
        if foreground()!=bound:return tg_send(text)
        marks=violet(raw) if k=='cross' else mask(raw)
        if len(marks)<35:raise ValueError()
        # Check the same template again before allowing the crop to leave the device.
        ref=refs[k]
        tw,th=ref['box'][2:]
        anchor=max(range(th),key=lambda j:sum(i//tw==j for i in ref['points']))
        hits=sum((row-y-anchor+i//tw)*(end-start)+x-start+i%tw in marks for i in ref['points'])
        if hits<len(ref['points'])*.65:raise ValueError()
        if shots.get() and send:photo=png(raw,end-start,h)
        if ocr.get():
            # Templates end before the Russian preposition preceding the nickname.
            left,right=(round(57*unit),x) if k=='request' else (x+refs[k]['box'][2]+round(15*unit),end)
            left=max(start,left)
            right=min(end,right)
            width=right-left
            if width>=5:
                bw=b''.join(b'\xff\xff\xff\0' if j*(end-start)+i-start in marks else b'\0'*4 for j in range(h) for i in range(left,right))
                crop=png(bw,width,h,4)
    except Exception:log_event('Не удалось выделить ник')
    names_queue.put((tg_generation,text+' • '+time.strftime('%H:%M:%S'),crop,photo,send))
def deliver_names():
    while not named.empty():
        gen,label,nick,photo,send=named.get()
        last_name.set(label+'\n'+(nick or 'Ник не прочитан'))
        if send and gen==tg_generation and tg and tg_on.get():
            config=tg.copy()
            if photo and shots.get():config['photo']=photo
            tg_tasks.put((gen,'send',config,'TradeChat • '+label+(' • '+nick if nick else '')))
    root.after(150,deliver_names)
last_error={}
def report_error(code):
    now=time.monotonic()
    if now-last_error.get(code,-1000)<300:return
    last_error[code]=now
    log_event('Ошибка • '+code)
    if errors.get():tg_send('Ошибка • '+code)
def callback_error(cls,value,tb):
    status.set('Ошибка • см. журнал')
    report_error('Интерфейс • '+cls.__name__)
root.report_callback_exception=callback_error
def daily_check():
    try:
        day=(datetime.date.today()-datetime.timedelta(days=1)).isoformat()
        if daily.get() and tg and tg_on.get() and not db.execute('SELECT 1 FROM reports WHERE day=?',(day,)).fetchone():
            if db.execute('SELECT 1 FROM deals WHERE substr(stamp,1,10)=?',(day,)).fetchone():
                config=dict(tg,report=day)
                tg_tasks.put((tg_generation,'send',config,'TradeChat • '+overview(day)))
    finally:root.after(300000,daily_check)

# Trading assistant. No trade input is generated.
auto_pause=option('pause_on_squad',True)
auto_return=option('resume_after_record')
auto_ad=option('price_ad')
low_notify=option('low_notify')
exit_notify=option('exit_notify')
push_stock=option('push_stock')
copy_quote=option('quote_copy')
assist=tk.StringVar()
paused_game=None
resume_job=None
def balance():
    if 'cash_base' not in prefs:return None
    return prefs['cash_base']+flow()
def flow():
    return db.execute("SELECT coalesce(sum(CASE WHEN side='sell' THEN amount ELSE -amount END),0) FROM deals").fetchone()[0]
def balance_line():
    cash=balance()
    return 'Баланс не задан' if cash is None else 'Баланс  '+money(cash)
def stock_text():
    return balance_line()+'\n'+'\n'.join(f'{name}  {stock[0]} шт.' for name,stock in zip(names,inventory()))
def check_budget(notify=False):
    cash=balance()
    limit=prefs.get('limit',0)
    low=cash is not None and cash<=limit
    if low:
        assist.set('Мало денег • '+money(cash))
        if notify and low_notify.get() and not prefs.get('low_seen'):tg_send('Мало денег • '+balance_line())
    if low!=prefs.get('low_seen',False):
        prefs['low_seen']=low
        save_view()
    return low
def budget():
    w=popup('Бюджет')
    inputs=[]
    for title,v in [('Деньги сейчас, ₽',balance()),('Предупредить при остатке, ₽',prefs.get('limit',0))]:
        tk.Label(w,text=title,fg=blue).pack()
        e=tk.Entry(w,bg=T['btn'],insertbackground='white')
        e.pack(fill='x',pady=4)
        e.insert(0,'' if v is None else str(v))
        inputs.append(e)
    def save():
        vals=[''.join(e.get().split()) for e in inputs]
        if any(not s.isdecimal() or len(s)>15 for s in vals):
            return messagebox.showwarning('Бюджет','Введи две суммы целыми числами.',parent=w)
        prefs.update(cash_base=int(vals[0])-flow(),limit=int(vals[1]),low_seen=False)
        save_view()
        assist.set('')
        check_budget()
        w.destroy()
        calc()
        refresh_book()
    action(w,'Сохранить',save)
def popup(title):
    w=tk.Toplevel(root)
    w.title('TradeChat • '+title)
    w.attributes('-topmost',True)
    w.config(bg=bg,padx=12,pady=10)
    return w
def ad_text():
    p=rates[mode]
    side='WTB' if mode=='buy' else 'WTS'
    tail=f'Остальные/Others {p[2]}' if len(set(p[2:]))==1 else f'Обыч/Regular {p[2]} | Мал/Small {p[3]} | Скром/Modest {p[4]}'
    return f'{side} GIFTS | Огромный/Huge {p[0]} | Большой/Large {p[1]} | {tail}'
ad_active=False
def generate_ad():
    global ad_active
    if auto_ad.get():
        if not ad_active:
            if 'draft' not in prefs:
                prefs['draft']=editor.get('1.0','end-1c')
                save_view()
            ad_active=True
        repeat_last.set(False)
        sync_repeat()
        editor.delete('1.0','end')
        editor.insert('1.0',ad_text())
    elif ad_active:
        ad_active=False
        editor.config(state='normal')
        editor.delete('1.0','end')
        editor.insert('1.0',prefs.pop('draft',''))
        sync_repeat()
        save_view()
def cancel_resume():
    global paused_game,resume_job
    if resume_job:
        root.after_cancel(resume_job)
        resume_job=None
    paused_game=None
def pause_for_trade():
    global paused_game
    if resume_job:cancel_resume()
    if task is not None:
        paused_game=target if note.get().startswith('Локация') and chat_on.get() and not turn_on.get() and not travel.get() and not repeat_last.get() else None
        stop('Пауза • обмен')
        assist.set('Чат на паузе')
def after_trade():
    global resume_job
    stop_scan()
    assist.set('')
    check_budget(True)
    if push_stock.get():tg_send(stock_text())
    if paused_game and auto_return.get() and paused_game==bound and not repeat_last.get() and messagebox.askyesno('Авточат','Обмен в игре закрыт? Вернуть чат через 8 секунд?',parent=root,default='no'):
        note.set('Вернись в игру за 8 с • F10 отмена')
        page('Чат')
        resume_job=root.after(8000,resume_chat)
    else:cancel_resume()
def resume_chat():
    global resume_job
    resume_job=None
    ok=(auto_return.get() and paused_game and foreground()==paused_game==bound and
        current=='Чат' and panel.winfo_manager() and not (task or learning or pending_until or scanning or updating) and
        chat_on.get() and not (repeat_last.get() or turn_on.get() or travel.get()))
    cancel_resume()
    if ok:begin()
    else:note.set('Чат на паузе • F7 для запуска')
def check_game():
    global bound
    try:
        if bound:
            pid=ctypes.c_ulong()
            win.GetWindowThreadProcessId(bound[0],ctypes.byref(pid))
            if pid.value!=bound[1]:
                bound=None
                cancel_resume()
                stop_scan()
                stop('Окно игры закрыто')
                assist.set('Окно игры закрыто')
                if exit_notify.get():tg_send('Привязанное окно игры закрыто')
    finally:root.after(2500,check_game)

commands=option('private_commands')
requests_in=queue.Queue()
command_results=queue.Queue()
polling=False
offset=0
command_generation=None
commands_since=time.time()
def command_worker():
    while True:
        gen,token,first=requests_in.get()
        try:result=tg_api(token,'getUpdates',{'offset':first,'limit':100,'timeout':0})
        except Exception:result=None
        command_results.put((gen,result))
def valid_query(update,owner,since):
    msg=update.get('message',{})
    chat=msg.get('chat',{})
    if not owner or chat.get('type')!='private' or owner!=chat.get('id') or owner!=msg.get('from',{}).get('id'):return
    if msg.get('date',0)<int(since) or msg.get('forward_origin'):return
    cmd=msg.get('text','').strip().lower()
    if cmd in ('/balance','/stock'):return cmd
def command_poll():
    global polling,offset,command_generation,commands_since
    try:
        active=commands.get() and tg_on.get() and tg and not (tg_window and tg_window.winfo_exists())
        if command_generation!=tg_generation:
            command_generation=tg_generation
            offset=0
            commands_since=time.time()
        if not active:commands_since=time.time()
        while not command_results.empty():
            gen,result=command_results.get()
            polling=False
            if not active or gen!=tg_generation:continue
            if result is None:
                log_event('Не удалось получить команды Telegram')
                continue
            valid=set()
            for upd in result:
                offset=max(offset,upd['update_id']+1)
                cmd=valid_query(upd,tg.get('chat_id'),max(commands_since,time.time()-90))
                if cmd:valid.add(cmd)
            if '/stock' in valid:tg_send(stock_text())
            elif '/balance' in valid:tg_send(balance_line())
        if active and not polling:
            requests_in.put((tg_generation,tg['token'],offset))
            polling=True
    finally:root.after(5000,command_poll)
threading.Thread(target=command_worker,daemon=True).start()
root.after(5000,command_poll)

def preferences():
    w=popup('Помощник')
    for text,var in [('Пауза чата при заявке или приглашении',auto_pause),
                     ('Вернуть текстовый чат через 8 с после записи',auto_return),
                     ('Объявление по ценам вместо своего текста',auto_ad),
                     ('Копировать сумму распознанных стопок',copy_quote),
                     ('Telegram • остаток ниже порога',low_notify),
                     ('Telegram • команды /balance и /stock',commands),
                     ('Telegram • баланс и склад после сделки',push_stock),
                     ('Telegram • закрытие окна игры',exit_notify)]:
        Check(w,text=text,variable=var,command=generate_ad if var==auto_ad else None,selectcolor=T['field']).pack(anchor='w',pady=3)
    tk.Label(w,wraplength=330,fg=blue,text='Автовозврат работает только для обычного текста без поворота и истории. Закрой обмен до записи. F10 отменяет возврат.').pack()
    action(w,'Баланс и склад в Telegram',lambda:tg_send(stock_text()) if tg and tg_on.get() else tg_status.set('Включи Telegram'))
    action(w,'Настроить распознавание',scanner_settings)
action(options,'Помощник и автоматизация',preferences)
Btn(panel,text='Автоматизация',command=preferences,bg=T['btn']).grid(row=20,column=0,columnspan=2,sticky='ew')
auto_ad.trace_add('write',lambda *_:root.after_idle(generate_ad))
generate_ad()
check_budget()

# Local, user-defined slots. Each slot consists of a gift patch and a count box.
slotfile=file.with_name('slots.json')
slots=read(slotfile).get('slots',[])
scanning=False
scan_key=None
scan_result=None
scan_time=0
scan_token=0
last_copy=None
scan_jobs=queue.Queue()
scan_answers=queue.Queue()
def sample_icon(raw,w,h):
    result=[]
    for j in range(12):
        for i in range(12):
            pos=4*(int((j+.5)*h/12)*w+int((i+.5)*w/12))
            result.extend(raw[pos:pos+3])
    return result
def identify(icon):
    scores={}
    for slot in slots:
        score=sum(abs(a-b) for a,b in zip(icon,slot['icon']))/len(icon)
        k=slot['kind']
        scores[k]=min(score,scores.get(k,999))
    best=sorted((v,k) for k,v in scores.items())
    if not best or best[0][0]>19 or (len(best)>1 and best[1][0]-best[0][0]<5):return None
    return best[0][1]
def scanner_settings():
    w=popup('Образцы обмена')
    tk.Label(w,text='Открой обмен и нажми F6 в игре. Выбери вид подарка ниже и вернись в игру за 4 с. На снимке выдели значок без цифр, затем область количества с запасом под все цифры.',fg=blue,wraplength=310).pack()
    def schedule(k):
        if not bound:return messagebox.showwarning('Привязка','Нажми F6 в игре.',parent=w)
        stop_scan()
        pause_for_trade()
        w.destroy()
        page('Обмен')
        assist.set('Снимок через 4 с • вернись в игру')
        root.after(4000,lambda:calibrate(k))
    for i,name in enumerate(names):action(w,'+ '+name,lambda k=i:schedule(k))
    tk.Label(w,text=f'Позиций под наблюдением • {len(slots)}').pack()
    def remove():
        if slots:
            stop_scan()
            slots.pop()
            replace(slotfile,json.dumps({'slots':slots}).encode())
            w.destroy()
            scanner_settings()
    action(w,'Убрать последнюю позицию',remove)
def calibrate(k):
    if not bound or foreground()!=bound or task:return assist.set('Нет игры в фокусе • повтори настройку')
    w,h=root.winfo_screenwidth(),root.winfo_screenheight()
    raw=pixels((0,0,w,h))
    if foreground()!=bound:return assist.set('Окно изменилось')
    rgb=bytearray(w*h*3)
    for i in range(3):rgb[i::3]=raw[2-i::4]
    top=tk.Toplevel(root)
    top.overrideredirect(True)
    top.attributes('-topmost',True)
    top.geometry(f'{w}x{h}+0+0')
    canvas=tk.Canvas(top,width=w,height=h,highlightthickness=0)
    canvas.pack()
    canvas.photo=tk.PhotoImage(data=f'P6 {w} {h} 255\n'.encode()+rgb,format='PPM')
    canvas.create_image(0,0,image=canvas.photo,anchor='nw')
    text=canvas.create_text(w//2,36,text='1/2  Значок подарка без цифр • Esc отмена',fill='yellow',font=bold)
    rect=canvas.create_rectangle(0,0,0,0,outline='cyan',width=2)
    boxes=[]
    start=[]
    def finish(e):
        x,r=sorted((start[0],e.x))
        y,b=sorted((start[1],e.y))
        if not(0<=x<r<=w and 0<=y<b<=h and 8<=r-x<=300 and 7<=b-y<=200):return
        boxes.append([x,y,r-x,b-y])
        if len(boxes)==1:
            canvas.itemconfig(text,text='2/2  Только количество этой стопки • Esc отмена')
            return
        x,y,a,c=boxes[0]
        patch=b''.join(raw[4*(j*w+x):4*(j*w+x+a)] for j in range(y,y+c))
        slot=dict(screen=[w,h],kind=k,icon=sample_icon(patch,a,c),boxes=boxes)
        for i,old in enumerate(slots):
            u,v,m,n=old['boxes'][0]
            if abs(u+m/2-x-a/2)<min(m,a)/2 and abs(v+n/2-y-c/2)<min(n,c)/2:
                slots[i]=slot
                break
        else:slots.append(slot)
        top.destroy()
        replace(slotfile,json.dumps({'slots':slots}).encode())
        while side!='Свои':choose_side()
        assist.set(f'Сохранено позиций • {len(slots)}')
    canvas.bind('<ButtonPress-1>',lambda e:start.__setitem__(slice(None),[e.x,e.y]))
    canvas.bind('<B1-Motion>',lambda e:canvas.coords(rect,*start,e.x,e.y))
    canvas.bind('<ButtonRelease-1>',finish)
    top.bind('<Escape>',lambda e:(top.destroy(),assist.set('Настройка отменена')))
    top.focus_force()
# All frames stay local. Match visible item tiles by their bottom edge,
# footprint, colour and right-aligned stack label.
FULL='Весь экран'
side=FULL if prefs.get('auto_reader',True) else prefs.get('scan_area',FULL)
class ScanGroups(dict):
    def __init__(self):
        super().__init__()
        self.errors={}

screen_quotes=ScanGroups()
trade_visible=False
trade_blocked=False
def full_slots():
    global trade_visible,trade_blocked
    sw,sh=root.winfo_screenwidth(),root.winfo_screenheight()
    raw=pixels((0,0,sw,sh))
    trade=trade_origin(raw[1::4],sw,sh)
    blocked=trade is False
    if trade:
        x,y=trade
        left,top=root.winfo_rootx(),root.winfo_rooty()
        blocked=(root.winfo_viewable() and left<x+592 and left+root.winfo_width()>x
                 and top-32<y+260 and top+root.winfo_height()>y)
    if blocked and not trade_blocked:scan_log('Обмен • панель перекрыта, оценка остановлена')
    trade_blocked=blocked
    if trade_visible!=(trade is not None):
        trade_visible=trade is not None
        scan_log('Обмен • только нижний блок' if trade_visible else 'Обмен • выход')
    if blocked:return None
    return find_gifts(raw,sw,sh,trade)

def count_mask(raw,w,h,aligned=True):
    # Keep antialiased grey strokes on the dark tile, not just bright white cores.
    bits=set()
    for i,g in enumerate(raw[1::4]):
        if g<86:continue
        b,r=raw[4*i],raw[4*i+2]
        if min(r,b)>=75 and max(r,g,b)-min(r,g,b)<=48:bits.add(i)
    if not aligned:return frozenset(bits)
    # Ignore solitary speckles before looking for the gap between icon and label.
    bits={i for i in bits if any(i+d in bits for d in (-w-1,-w,-w+1,-1,1,w-1,w,w+1))}
    ink=sorted({i%w for i in bits})
    if not ink or ink[-1]<w-9:return frozenset()
    for a,b in reversed(list(zip(ink,ink[1:]))):
        if b-a>6 and ink[-1]-b>=9:
            bits={i for i in bits if i%w>=b}
            break
    return frozenset(bits)

# Small inventory counters. Each row is a bit mask, high bit on the left.
_COUNT_FONT={
    '3b':(8,(126,66,194,30,30,3,195,195,126)),
    '8b':(8,(126,67,67,127,126,67,195,67,126)),
    '5b':(8,(126,64,88,126,67,3,195,66,126)),
    # Alternate stroke positions captured in three-digit inventory labels.
    '2b':(8,(8,126,67,67,3,30,124,64,64,127)),
    '9b':(8,(126,99,67,99,127,63,67,99,126)),
    '0':(8,(8,126,195,195,193,193,193,195,67,126)),
    '5':(8,(127,64,92,126,67,3,67,67,126)),
    '8':(8,(126,194,195,126,126,195,195,195,126)),
    'single':(6,(18,18,30,12,28,30,51)),
    '1':(5,(7,15,27,3,3,3,3,3,3)),
    '2':(8,(126,194,194,2,30,124,192,192,255)),
    '3':(8,(126,99,67,30,30,3,195,67,126)),
    '4':(8,(14,30,22,54,102,198,255,6,6)),
    '7':(8,(255,2,6,12,12,24,24,48,96)),
    '9':(8,(126,195,195,195,127,63,67,198,126)),
    '6':(8,(8,126,99,66,252,254,195,195,67,126)),
    'X':(6,(19,27,15,6,15,25,49)),
    '×':(6,(19,27,30,12,14,26,51)),
    'x':(6,(16,26,30,12,30,50,33)),
}

# Store the leftmost pixel in the low bit for sliding comparisons.
_COUNTER_BITS={c:tuple(int(format(r,'0%db'%size)[::-1],2) for r in reversed(rows))
               for c,(size,rows) in _COUNT_FONT.items()}

def counter_rows(bits,w):
    if not bits:return ()
    left=min(i%w for i in bits)
    bottom=max(bits)//w
    rows=[0]*(bottom-min(bits)//w+1)
    for i in bits:rows[bottom-i//w]|=1<<((i%w)-left)
    return tuple(rows)

def bag_counter(bits,w):
    # Pale wrapping can fill the left of the label and extend below the digits.
    # Only discard a connected band of columns with a solid run wider than text.
    if not bits or max(bits)//w-min(bits)//w<10:return bits
    right=max(i%w for i in bits)
    columns={i%w for i in bits}
    solid=dense_rows=0
    for row in counter_rows(bits,w):
        # Exclude the rightmost digit and suffix from the wrapping detector.
        run=row & ((1<<max(0,right-min(columns)-13))-1)
        for _ in range(13):run&=run>>1
        solid|=run
        if run:dense_rows+=1
    if dense_rows<2:return bits
    gap=min(columns)+solid.bit_length()+12
    while gap in columns:gap+=1
    if right-gap<11:return bits
    # The last five columns of × give the baseline even over a bright icon.
    base=max(i//w for i in bits if i%w>right-5)
    return frozenset(i for i in bits if i%w>gap and base-9<=i//w<=base)

def small_bag_counter(bits,w):
    # A 1×1 «Скромный подарок»: the wrapping shows below the digits and touches the
    # left of the first digit. Keep the 9 rows that end at the bottom of ×, then drop
    # at most 3 leading columns with ≤3 points and nothing in the upper half
    # (a leading 1 has its points at the top, so it is never removed).
    if not bits:return bits
    right=max(i%w for i in bits)
    base=max(i//w for i in bits if i%w>right-5)
    top=base-8
    kept=[i for i in bits if top<=i//w<=base]
    for _ in range(3):
        if not kept:break
        first=min(i%w for i in kept)
        column=[i for i in kept if i%w==first]
        if len(column)>3 or any(i//w<top+4 for i in column):break
        kept=[i for i in kept if i%w!=first]
    return frozenset(kept)

def gift_quantity(kind,bits,w):
    # Count for one stack; the 1×1 bag fallback runs only when the normal reading fails.
    label=bag_counter(bits,w) if kind==4 else bits
    count,clean=local_quantity(label,w)
    if count is None and kind==4:
        small=small_bag_counter(bits,w)
        if small and small!=label:
            second,cleaned=local_quantity(small,w)
            if second is not None:return second,cleaned,small
    return count,clean,label

def local_quantity(bits,w):
    # Align each glyph independently. A touching × can share a column
    # with the final digit, so its width must not anchor the entire number.
    # A leading 5 can have an empty first column. Allow one blank column.
    rows=tuple(row<<1 for row in counter_rows(bits,w))
    if not 8<=len(rows)<=10:return None,bits
    width=max(rows).bit_length()
    ink=0
    for row in rows:ink|=row
    def error(start,char):
        size,pattern=_COUNT_FONT[char][0],_COUNTER_BITS[char]
        mask=(1<<size)-1
        return sum(bin(((row>>start)&mask)^(pattern[y] if y<len(pattern) else 0)).count('1')
                   for y,row in enumerate(rows))
    ends=set()
    for start in range(max(1,width-7),width-4):
        if min(error(start,c) for c in ('x','X','×','single'))<=7:ends.add(start)
    if not ends:return None,bits
    results={}
    def visit(pos,value,score):
        if value and any(abs(pos-end)<=1 or (1<end-pos<=3 and not (ink>>pos)&((1<<(end-pos))-1)) for end in ends):
            results[value]=min(score,results.get(value,score))
            return
        if len(value)>=6 or pos+5>max(ends)+1:return
        for char in '0123456789':
            size=_COUNT_FONT[char][0]
            for start in range(pos,min(pos+4,width-size+1)):
                if ink>>pos & ((1<<(start-pos))-1):break
                mismatch=error(start,char)
                if char in '23589':mismatch=min(mismatch,error(start,char+'b'))
                if mismatch<=(5 if char=='1' else 10):
                    visit(start+size,value+char,score+mismatch)
    visit(0,'',0)
    # A close alternative must not veto an exact match. Reject near ties.
    ranked=sorted((score,value) for value,score in results.items())
    if ranked and not ranked[0][1].startswith('0') and (len(ranked)==1 or ranked[1][0]-ranked[0][0]>=4):
        return int(ranked[0][1]),bits
    if ranked:return None,None  # Conflicting readings or leading zero: never guess via OCR.
    if len(ends)==1 and width-6 in ends:
        cut=min(i%w for i in bits)+width-7
        return None,frozenset(i for i in bits if i%w<cut)
    return None,bits

def quantity_images(bits,w,h,trim=True):
    # Leave a quiet border and use dark text on white for the Windows engine.
    def render(points,scale):
        left=min(i%w for i in points)
        top=min(points)//w
        width=max(i%w for i in points)-left+9
        height=max(points)//w-top+9
        buffer=bytearray(b'\xff'*(width*height*4))
        for i in points:
            pos=((i//w-top+4)*width+i%w-left+4)*4
            buffer[pos:pos+4]=b'\0'*4
        return png(buffer,width,height,scale)
    if not bits:return
    cols=sorted({i%w for i in bits})
    # Drop only a separate, shorter x-shaped suffix. Never remove a full-height digit.
    for a,b in reversed(list(zip(cols,cols[1:]))) if trim else ():
        if b-a<2:continue
        suffix=[i for i in bits if i%w>=b]
        digits=bits.difference(suffix)
        if (3<=cols[-1]-b<=8 and len(digits)>=12 and
            min(suffix)//w>=min(digits)//w+2 and abs(max(suffix)//w-max(digits)//w)<=1):
            bits=digits
        break
    yield render(bits,5)
    yield render(bits,4)

def trade_origin(channel,sw,sh):
    # Two 592x260 panels, 407 px apart. The grid rails and player
    # headers stay visible even before the partner unlocks the offer.
    y=sh//2+58
    if y<448 or y+260>sh:return None
    partial=False
    for x in range(max(0,sw//2-650),min(sw-592,sw//2-624)):
        def panel(top):
            def rail(col):
                return sum(v<16 for v in channel[(top+3)*sw+col:(top+257)*sw+col:sw*3])>55
            if not (rail(x) or rail(x+592)):return False
            # Header separators at the player and money columns provide
            # a second anchor when an overlay hides one outer rail.
            if not (rail(x) and rail(x+592)):
                def divider(col):
                    return sum(channel[j*sw+col]+5<channel[j*sw+col-2]
                               for j in range(top-39,top-6,2))>=13
                if not (divider(x+222) and divider(x+370)):return False
            header=channel[(top-32)*sw+x+5:(top-32)*sw+x+587:5]
            return sum(28<=v<=105 for v in header)>75
        lower,upper=panel(y),panel(y-407)
        if lower and upper:return x,y
        if lower or upper:partial=True
    # One panel is not enough to price a trade or resume inventory pricing.
    return False if partial else None

def find_gifts(raw,sw,sh,trade=None):
    if trade is False:return None
    channel=raw[1::4]
    candidates={}
    shelf=None
    if trade is None:
        # 74×76 cells at the game's default UI scale. The light bar has
        # approximately four pixels of inset on both sides of an item.
        for line in re.finditer(rb'[\x66-\xff]{61,}',channel):
            length=line.end()-line.start()
            if 61<=length<=70:cols=1
            elif 134<=length<=144:cols=2
            else:continue
            bottom,x=divmod(line.start(),sw)
            if bottom<74 or x+length>sw:continue
            bar=channel[line.start()+6:line.end()-6]
            if max(bar)-min(bar)>20:continue
            x=x+(length-74*cols)//2
            for rows in range(1,cols+1):
                candidates[x,bottom+1-76*rows,cols,rows]=1
        # Personal storage is a single 8-column grid beside the inventory.
        # Locate its outer rails even on slightly cropped desktops.
        sy=sh//2-320
        if sy>=0 and sy+638<=sh:
            for sx in range(max(0,sw//2-625),min(sw-592,sw//2-600)):
                def rail(x):
                    return sum(v<16 for v in channel[(sy+4)*sw+x:(sy+632)*sw+x:sw*4])>=120
                if rail(sx) and rail(sx+592) and sum(v<16 for v in channel[(sy+4)*sw+sx+5:(sy+632)*sw+sx+5:sw*4])<80:
                    shelf=sx
                    break
        if shelf is not None:
            for j in range(8):
                for i in range(8):
                    for cols,rows in ((1,1),(2,1),(2,2)):
                        if i+cols<=8:
                            candidates[shelf+74*i,sy+76*j,cols,rows]=3 if j+rows>8 else 2
        # Additional anchors for familiar screens when bars are dim.
        for x,y,n in ((-637,-349,3),(-637,58,3),(67,-320,8)):
            for j in range(n):
                for i in range(8):
                    for cols,rows in ((1,1),(2,1),(2,2)):
                        if i+cols<=8 and j+rows<=n:
                            candidates[sw//2+x+74*i,sh//2+y+76*j,cols,rows]=2
        # The last full row can start a 2x2 tile whose bottom bar is clipped.
        # Both trade panels and the inventory still show the label and upper icon.
        for x,y in ((67,212),(-637,-197),(-637,210)):
            for i in range(7):
                candidates[sw//2+x+74*i,sh//2+y,2,2]=3
    else:
        tx,ty=trade
        # Do not send inventory or the player's own offer to the reader.
        candidates={}
        for j in range(3):
            for i in range(8):
                for cols,rows in ((1,1),(2,1),(2,2)):
                    if i+cols<=8:
                        candidates[tx+74*i,ty+76*j,cols,rows]=3 if j+rows>3 else 2
    # In the partner's trade panel the hatched (locked) background lightens the grid lines
    # to ~22 (owner's game 22.12 00:12); its position is already known from trade_origin.
    level=32 if trade is not None else 16
    def dark_vertical(x,y,h):
        return any(sum(v<level for v in channel[(y+4)*sw+x+d:(y+h-3)*sw+x+d:sw])>.72*(h-7) for d in (0,-1,1) if 0<=x+d<sw)
    def dark_horizontal(x,y,w):
        return any(sum(v<level for v in channel[(y+d)*sw+x+4:(y+d)*sw+x+w-3])>.72*(w-7) for d in (0,-1,1) if 0<=y+d<sh)
    found=[]
    for (x,y,cols,rows),source in sorted(candidates.items(),key=lambda a:(a[1],-a[0][2]*a[0][3])):
        w,h=74*cols,76*rows
        if x<0 or y<0 or x+w>sw or y+h>sh:continue
        if any(x<r-4 and x+w>l+4 and y<b-4 and y+h>t+4 for l,t,r,b,*_ in found):continue
        # Quick dismissal of empty cells and unrelated UI.
        right=x+w-2
        if not any(max(channel[j*sw+right-12:j*sw+right])>=100 for j in range(y+5,y+17)):continue
        if source==2 and not (dark_vertical(x,y,h) and dark_horizontal(x,y+h,w)):continue
        if source==3:
            h=106
            if not (dark_vertical(x,y,h) and dark_vertical(x+w,y,h)
                    and dark_horizontal(x,y,w)):continue
        if cols==2 and dark_vertical(x+74,y,h):continue
        if rows==2 and dark_horizontal(x,y+76,w):continue
        k=grid_item(raw,sw,x,y,cols,rows,visible=h)
        if k is None:continue
        label=b''.join(raw[4*(j*sw+right-52):4*(j*sw+right)] for j in range(y+3,y+19))
        bits=count_mask(label,52,16)
        # A real count label (digits and ×) has 45–276 points in the owner's game.
        # A few stray strokes or a fully bright UI block is not a stack, and must not
        # mark its whole screen area as unread.
        if len(bits)<30 or len(bits)>52*16//2:continue
        found.append((x,y,x+w,y+h,k,frozenset(bits)))
    keys=[]
    for x,y,r,b,k,bits in sorted(found,key=lambda item:(item[1],item[0])):
        region='Справа' if (x+r)//2>=sw//2 else 'Слева вверху' if y<sh//2 else 'Слева внизу'
        if shelf is not None and shelf-3<=x and r<=shelf+595 and sy-3<=y<sy+638:
            region='Полка'
        if trade is not None:region='Предложение игрока'
        keys.append((k,52,16,bits,region,x,y))
    return tuple(keys) or None

def single_preview():
    if change_streak:return None
    if mode=='buy' and scanning and len(screen_quotes)==1 and not has_input():
        q=next(iter(screen_quotes.values()))
        if q:return sum(a*b for a,b in zip(q,rates['buy']))
    return None
def show_preview():
    n=single_preview()
    if n is None:return
    q=next(iter(screen_quotes.values()))
    preview.config(text='ОЦЕНКА • '+str(sum(q))+' шт.  /  '+next(iter(screen_quotes))+'\n'+money(n))
    preview.grid()
    preview.lift()
def screen_text(groups):
    return '\n'.join(label+' • '+money(sum(a*b for a,b in zip(q,rates['buy'])))+' • '+str(sum(q))+' шт.' if q else getattr(groups,'errors',{}).get(label,label+' • проверь количество') for label,q in groups.items())

def pick_group():
    snapshot=screen_quotes.copy()
    token=scan_token
    w=popup('Выбери видимые подарки')
    tk.Label(w,text='Огромные / Большие / Обычные / Маленькие / Скромные',fg=blue,wraplength=310).pack()
    def take(q):
        global last_copy
        w.destroy()
        if token!=scan_token or change_streak or not scanning:return assist.set('Снимок устарел • повтори')
        last_copy=None
        stop_scan()
        for v,n in zip(counts,q):v.set(str(n))
        if copy_quote.get():output()
        assist.set('Сверь состав перед обменом')
    for label,q in snapshot.items():
        if q:action(w,screen_text({label:q})+'\n'+' / '.join(map(str,q)),lambda values=q:take(values))
        else:tk.Label(w,text=label+' • не прочитано',fg=T['alert']).pack()
    action(w,'Отмена',w.destroy)

def choose_side():
    global side
    stop_scan()
    side={FULL:'Низ','Низ':'Верх','Верх':'Свои','Свои':FULL}[side]
    auto_reader.set(side==FULL)
    prefs['scan_area']=side
    save_view()
    side_button.config(text=side)
    assist.set({FULL:'Все видимые стопки • по областям','Верх':'Верхние 3 ряда • проверь сторону','Низ':'Нижние 3 ряда • проверь сторону','Свои':'Ручные образцы'}[side])
def grid_item(raw,stride,left,top,cols,rows,visible=None):
    # Sample the lower area to exclude white labels, stack counts and clock.
    colors=[]
    for y in range(top+(53 if rows==2 else 20),top+min(rows*76-14,(visible or rows*76)-3),3):
        for x in range(left+cols*14,left+cols*60,3):
            pos=4*(y*stride+x)
            b,g,r=raw[pos:pos+3]
            colors.append((r,g,b))
    def ratio(fn):return sum(fn(*c) for c in colors)/len(colors)
    if rows==2:
        if ratio(lambda r,g,b:r>=55 and r>1.8*g and r>1.6*b)>.23:return 0
        if ratio(lambda r,g,b:g>r+6 and g>b-3 and g>28)>.085 and ratio(lambda r,g,b:abs(g-r)<15 and 55<g<190)>.26:return 1
    elif cols==2:
        if ratio(lambda r,g,b:b>r+10 and g>r+9 and b>50)>.26:return 2
        if ratio(lambda r,g,b:r>g+5 and g>b+8 and r>=55)>.32:return 3
    elif ratio(lambda r,g,b:r>g+6 and g>b+4 and r>=125)>.19:return 4
    return None
def grid_slots():
    sw,sh=root.winfo_screenwidth(),root.winfo_screenheight()
    if abs(sw-1440)>2 or abs(sh-1200)>2:raise ValueError()
    raw=pixels((83,251 if side=='Верх' else 658,592,260))
    def area(x,y,w,h):
        return b''.join(raw[(j*592+x)*4:(j*592+x+w)*4] for j in range(y,y+h))
    def blank(x,y,h):
        p=area(x+6,y+3,62,h-6)
        return sum(18<=r<=46 for r in p[2::4])>.98*(len(p)//4) and max(p[2::4])<76
    def divider(x,y,vertical):
        for d in (-2,-1,0,1,2):
            line=area(x+d,y+4,1,67) if vertical else area(x+4,y+d,65,1)
            if sum(r<14 for r in line[2::4])>.85*(len(line)//4):return True
        return False
    # A cropped fourth row or a partially visible stack cannot be priced.
    if not all(blank(col*74,228,32) for col in range(8)):return None
    keys=[]
    used=set()
    for j in range(3):
        for i in range(8):
            if (i,j) in used:continue
            x,y=i*74,j*76
            if blank(x,y,76):continue
            cols=1 if i==7 or divider(x+74,y,True) else 2
            rows=1 if j==2 or divider(x,y+76,False) else 2
            if rows==2 and cols==1:return None
            k=grid_item(raw,592,x,y,cols,rows)
            if k is None:return None
            for a in range(cols):
                for b in range(rows):used.add((i+a,j+b))
            # White digits are right aligned and end with x.
            w,h=52,16
            bits=count_mask(area(x+cols*74-w-2,y+3,w,h),w,h)
            if len(bits)<6:return None
            keys.append((k,w,h,frozenset(bits)))
    return tuple(keys) or None
def quote_line(q):
    n=sum(a*b for a,b in zip(q,rates['buy']))
    return side+' • '+money(n)+' • '+str(sum(q))+' шт.\n'+' / '.join(map(str,q))+' • сверь'

def read_slots():
    if side==FULL:return full_slots()
    if side!='Свои':return grid_slots()
    keys=[]
    for slot in slots:
        if slot['screen']!=[root.winfo_screenwidth(),root.winfo_screenheight()]:raise ValueError()
        icon,qty=slot['boxes']
        k=identify(sample_icon(pixels(icon),*icon[2:]))
        if k is None:return None
        bw=count_mask(pixels(qty),*qty[2:],aligned=False)
        if len(bw)<5:return None
        keys.append((k,qty[2],qty[3],frozenset(bw)))
    return tuple(keys)
def parse_quantity(text):
    m=re.fullmatch(r'[xXхХ×]?([1-9][0-9]{0,5})[xXхХ×]?',text)
    if not m:raise ValueError()
    return int(m[1])
def scan_worker():
    while True:
        token,keys=scan_jobs.get()
        q=[0]*5
        try:
            groups=ScanGroups()
            for index,(k,w,h,bits,*location) in enumerate(keys,1):
                if token!=scan_token:break
                started,text=time.monotonic(),None
                sample=None
                try:
                    if len(location)>=3:
                        # Keep samples even when OCR returns a plausible but wrong number.
                        rows='.'.join(format(row,'x') for row in counter_rows(bits,w))
                        scan_log('Цифры v3.10 • маска %s@%s,%s: %s'%(k,location[1],location[2],rows))
                    if location:count,clean,label=gift_quantity(k,bits,w)
                    else:
                        label=bits
                        count,clean=local_quantity(label,w)
                    if clean is None:
                        text='неоднозначные цифры'
                        raise ValueError(text)
                    if count is not None:
                        text='шаблоны'
                    else:
                        for sample in quantity_images(clean,w,h,trim=clean==label):
                            if token!=scan_token:break
                            if len(bits)<12:raise ValueError('sparse')
                            text=read_name(sample)
                            try:count=parse_quantity(text)
                            except ValueError:continue
                            break
                        else:raise ValueError('unreadable')
                    if token!=scan_token:break
                    scan_log('OCR %s: «%s» → %d (%d точек) за %.1f с'%(k,text,count,len(bits),time.monotonic()-started))
                except Exception as exc:
                    if token!=scan_token:break
                    detail=''
                    if sample and location:
                        if clean!=bits:sample=list(quantity_images(bits,w,h))[-1]
                        path=file.with_name('count_error_%d.png'%k)
                        try:
                            replace(path,sample)
                            detail=' • '+path.name
                        except OSError:pass
                    scan_log('OCR %s: не прочитано «%s» (%s, %d точек) за %.1f с%s'%(k,text or '',type(exc).__name__,len(bits),time.monotonic()-started,detail))
                    if not location:raise
                    groups[location[0]]=None
                    groups.errors.setdefault(location[0],f'{location[0]} • №{index}/{len(keys)} {names[k]} • не прочитано')
                    scan_log(f'Сбой №{index}/{len(keys)} • {names[k]} • {location}')

                    continue
                if location:
                    values=groups.setdefault(location[0],[0]*5)
                    if values is not None:values[k]+=count
                else:q[k]+=count
            if groups:q=groups
            if token==scan_token:scan_answers.put((token,q))
        except Exception:scan_answers.put((token,None))
def hide_estimate():
    global last_copy
    preview.grid_remove()
    if last_copy is not None:
        try:
            if root.clipboard_get()==last_copy:root.clipboard_clear()
        except tk.TclError:pass
        last_copy=None

def invalidate():
    global scan_token,scan_key,scan_result,change_streak,candidate_key
    change_streak=0
    candidate_key=None
    scan_token+=1
    scan_key=scan_result=None
    screen_quotes.clear()
    screen_quotes.errors.clear()
    hide_estimate()
def stop_scan():
    global scanning,reader_timer,reader_auto,reader_target
    if reader_timer is not None:
        root.after_cancel(reader_timer)
        reader_timer=None
    reader_auto=False
    reader_target=None
    if scanning:
        scanning=False
        invalidate()
        scan_button.config(text='Считать')
        assist.set('Подсказка выключена')
# The automatic reader gets a separate target, never a keyboard/mouse binding.
auto_reader=option('auto_reader',True)
reader_target=None
reader_timer=None
reader_auto=False
def recognized_game(hwnd):
    label=title(hwnd).strip().upper()
    if not re.match(r'^(?:STALCRAFT|STALZONE?|СТАЛЗОНА?|СТАЛКРАФТ)(?:$|[ :.—–_\-\[])',label):return False
    cls=ctypes.create_unicode_buffer(256)
    if not win.GetClassNameW(ctypes.c_void_p(hwnd),cls,len(cls)):return False
    if cls.value.lower().startswith(('chrome_widget','mozillawindow','applicationframe','cabinetwclass','explorer','notepad','opera','internet explorer','windowsforms')):return False
    if re.search(r'BROWSER|CHROME|FIREFOX|EDGE|ЯНДЕКС|LAUNCHER|ЛАУНЧЕР',label):return False
    rect=(ctypes.c_long*4)()
    if not win.GetClientRect(ctypes.c_void_p(hwnd),ctypes.byref(rect)):return False
    return rect[2]>=800 and rect[3]>=600

def has_input():
    return any(v.get().strip().strip('0') for v in counts)
def reader_ready():
    return (auto_reader.get() and current=='Обмен' and mode=='buy' and side==FULL
        and not (task or updating or learning or pending_until or bubble.winfo_manager()
        or root.state()!='normal' or has_input() or accept.get() or accept_req.get())
        and all(v.get().isdecimal() for v in prices))
def auto_check():
    try:
        if scanning:
            if reader_auto and not reader_ready():stop_scan()
            return
        if not reader_ready():return
        fg=foreground()
        if fg and (fg==bound or recognized_game(fg[0])):
            start_reader(fg,True)
        elif not assist.get() or assist.get()=='Подсказка выключена':
            assist.set('Авто • открой игру')
    finally:root.after(650,auto_check)
def start_reader(game,automatic):
    global scanning,reader_target,reader_auto
    reader_target=game
    reader_auto=automatic
    scanning=True
    scan_button.config(text='Пауза' if automatic else 'Стоп')
    assist.set('Авто • ищу подарки' if automatic else side+' • вернись в игру')
    poll_scan()
def pause_reader():
    if reader_auto:
        auto_reader.set(False)
    stop_scan()
    if side==FULL:assist.set('Пауза • «Считать» для запуска')
def change_auto():
    global side
    stop_scan()
    if auto_reader.get():
        side=FULL
        prefs['scan_area']=side
        save_view()
        side_button.config(text=side)
        assist.set('Авто • открой игру')
    else:assist.set('Автопоиск выключен')
Check(options,text='Автопоиск подарков в игре',variable=auto_reader,
               command=change_auto,selectcolor=T['field']).pack(anchor='w')

def toggle_scan():
    if scanning:return pause_reader()
    if mode!='buy':return assist.set('Выбери «Скупка»')
    if side==FULL:
        if has_input():return assist.set('Сначала очисти количество')
        if accept.get() or accept_req.get():return assist.set('Сначала отключи автоприём')
        auto_reader.set(True)
        assist.set('Авто • открой игру')
        return
    if side=='Свои' and not slots:return scanner_settings()
    if not bound:return assist.set('Сначала F6 в игре')
    pause_for_trade()
    cancel_pending()
    start_reader(bound,False)
def same_stacks(a,b):
    # The game background shimmers under the inventory cells, so the white count label of a
    # stack differs by a few pixels from frame to frame. Treat that as the same stack; a real
    # change of the count (23 -> 22) changes far more pixels and still counts as a change.
    if a is None or b is None:return a is b
    if len(a)!=len(b):return False
    for x,y in zip(a,b):
        if len(x)!=len(y):return False
        for i,(u,v) in enumerate(zip(x,y)):
            if isinstance(u,frozenset):
                if not alike(u,v,.94):return False
                if u!=v and i==3 and len(x)>4:
                    # One changed digit can be less than 6% of a large mask.
                    def reading(points):
                        return gift_quantity(x[0],points,x[1])[0]
                    if reading(u)!=reading(v):return False
            elif i>=5 and type(u)==int and type(v)==int:
                if abs(u-v)>3:return False  # position on screen
            elif u!=v:return False  # kind of gift, label size, screen area
    return True
def stacks_diff(a,b):
    # Short reason for events.log: what made the stacks look different.
    if a is None or b is None:return 'стопок: %d → %d'%(len(a or ()),len(b or ()))
    if len(a)!=len(b):return 'стопок: %d → %d'%(len(a),len(b))
    for n,(x,y) in enumerate(zip(a,b),1):
        if x[0]!=y[0]:return 'стопка %d: вид %s → %s'%(n,x[0],y[0])
        if len(x)>6 and (abs(x[5]-y[5])>3 or abs(x[6]-y[6])>3):return 'стопка %d: место %d,%d → %d,%d'%(n,x[5],x[6],y[5],y[6])
        if len(x)>4 and x[4]!=y[4]:return 'стопка %d: область %s → %s'%(n,x[4],y[4])
        u,v=x[3],y[3]
        if not alike(u,v,.94):return 'стопка %d: надпись %d%% похожа (%d → %d точек)'%(n,round(200*len(u&v)/max(1,len(u)+len(v))),len(u),len(v))
    return 'мелкие отличия'
def scan_log(text):
    try:
        with eventfile.open('a',encoding='utf8') as out:out.write(time.strftime('%d.%m %H:%M:%S ')+'Поиск • '+text+'\n')
    except OSError:pass
change_streak=0
candidate_key=None
def poll_scan():
    global candidate_key
    global scan_key,scan_result,scan_time,last_copy,reader_timer,change_streak
    if not scanning:return
    try:
        if reader_auto and not reader_ready():return stop_scan()
        if not reader_target or foreground()!=reader_target:
            if reader_auto and foreground() is not None:
                stop_scan()
                assist.set('Авто • вернись в игру')
                return
            if change_streak:return
            if screen_quotes:
                assist.set(screen_text(screen_quotes))
                return
            if scan_key and not scan_result:invalidate()
            if scan_result:assist.set('Снимок • '+money(sum(a*b for a,b in zip(scan_result,rates['buy'])))+' • сверь')
            return
        keys=read_slots()
        if side==FULL and trade_blocked:
            if scan_key or screen_quotes:invalidate()
            assist.set('Обмен • открой обе панели и убери окно с предложения')
            return
        if foreground()!=reader_target:return
        if same_stacks(keys,scan_key):keys=scan_key
        if keys==scan_key:
            show_preview_after_reset=bool(change_streak and screen_quotes)
            change_streak=0
            candidate_key=None
            if show_preview_after_reset:
                show_preview()
                assist.set(screen_text(screen_quotes))
        elif scan_key is not None:
            if not change_streak or not same_stacks(keys,candidate_key):
                candidate_key=keys
                change_streak=1
            else:change_streak+=1
            if change_streak<3:
                hide_estimate()
                assist.set('Проверяю изменение стопок…')
                return
            scan_log('состав изменён • '+stacks_diff(scan_key,keys))
            change_streak=0
        if keys==scan_key and scan_result:
            assist.set(quote_line(scan_result))
        if keys!=scan_key:
            changed=scan_key is not None
            invalidate()
            scan_key=keys
            scan_time=time.monotonic()
            if changed and (keys or not reader_auto):
                assist.set('Состав изменился • пересчёт')
            else:assist.set('Проверяю стопки…')
            return
        if not keys and side==FULL and trade_visible:return assist.set('Обмен • внизу нет видимых подарков')
        if not keys:return assist.set('Авто • открой инвентарь или обмен' if reader_auto else 'Нет видимых стопок' if side==FULL else side+' • не вижу все стопки')
        if time.monotonic()-scan_time>.5:
            scan_time=float('inf')
            scan_log('Цифры v3.10 • читаю %d: %s'%(len(keys),', '.join('%s@%d,%d'%(k[0],k[5],k[6]) if len(k)>6 else str(k[0]) for k in keys)))
            scan_jobs.put((scan_token,keys))
            assist.set(side+' • читаю стопки ('+str(len(keys))+')')
        while not scan_answers.empty():
            token,q=scan_answers.get()
            if token!=scan_token:continue
            if isinstance(q,dict):
                screen_quotes.clear()
                screen_quotes.errors.clear()
                screen_quotes.update(q)
                screen_quotes.errors.update(getattr(q,"errors",{}))
                show_preview()
                assist.set(screen_text(q))
                if len(q)==1 and copy_quote.get() and foreground()==reader_target:
                    values=next(iter(q.values()))
                    if values:
                        last_copy=str(sum(a*b for a,b in zip(values,rates['buy'])))
                        root.clipboard_clear()
                        root.clipboard_append(last_copy)
                continue
            scan_result=q
            if not q:
                assist.set('Не прочитано • введи вручную')
                continue
            n=sum(a*b for a,b in zip(q,rates['buy']))
            assist.set(quote_line(q))
            if copy_quote.get() and foreground()==reader_target:
                last_copy=str(n)
                root.clipboard_clear()
                root.clipboard_append(last_copy)
    except Exception:
        invalidate()
        assist.set('Проверь разрешение и образцы')
    finally:
        if scanning:reader_timer=root.after(450 if reader_auto else 250,poll_scan)
def use_quote():
    if change_streak:return assist.set("Дождись проверки стопок")
    if len(screen_quotes)==1 and next(iter(screen_quotes.values())):
        q=next(iter(screen_quotes.values()))
        stop_scan()
        for v,n in zip(counts,q):v.set(str(n))
        if copy_quote.get():output()
        assist.set('Сверь состав перед обменом')
        return
    if screen_quotes and not any(screen_quotes.values()):return assist.set(screen_text(screen_quotes))
    if screen_quotes:return pick_group()
    if not scan_result:return assist.set('Нет готовой подсказки')
    global last_copy
    q=scan_result
    last_copy=None
    stop_scan()
    for v,n in zip(counts,q):v.set(str(n))
    assist.set('Сверь состав перед обменом')
row=tk.Frame(scan_box,bg=T['card'])
row.grid(row=1,column=0,sticky='ew',padx=7,pady=(0,7))
for i,(label,fn) in enumerate([('Считать',toggle_scan),('В расчёт',use_quote),(side,choose_side),('⚙',scanner_settings)]):
    row.columnconfigure(i,weight=1)
    b=Btn(row,text=label,command=fn,pady=4,padx=3,bg=T['btn'])
    b.grid(row=0,column=i,sticky='ew',padx=1)
    if i==0:scan_button=b
    if i==1:b.config(bg=blue,fg=bg)
    if i==2:side_button=b
scan_title=tk.Frame(scan_box,bg=T['card'])
scan_title.grid(row=0,column=0,sticky='ew',padx=10,pady=(6,3))
scan_title.columnconfigure(1,weight=1)
regions=tk.Canvas(scan_title,width=34,height=21,bg=T['card'],highlightthickness=0)
regions.grid(row=0,column=0)
scan_summary=trade_label(scan_title,color=blue,wraplength=290)
scan_summary.grid(row=0,column=1,sticky='w',padx=8)
def render_scan(*_):
    regions.delete('all')
    regions.create_rectangle(0,0,33,20,outline=T['text3'])
    for name,rect in [('Слева вверху',(3,3,15,9)),('Слева внизу',(3,11,15,17)),('Справа',(17,3,30,17))]:
        regions.create_rectangle(*rect,fill=blue if name in screen_quotes or (name=='Слева внизу' and 'Предложение игрока' in screen_quotes) or ('Полка' in screen_quotes and name.startswith('Слева')) else T['line'],outline='')
    scan_summary.config(text=assist.get() or ('Автопоиск подарков' if auto_reader.get() else 'Поиск подарков'))
assist.trace_add('write',render_scan)
render_scan()
exchange_details(rates[mode],[0]*5,0)
preview=tk.Label(head,bg=T['card'],fg=mint,font=(MONO,12,'bold'),anchor='w',justify='left',cursor='hand2')
preview.grid(row=0,column=0,columnspan=2,rowspan=2,sticky='nsew')
preview.grid_remove()
preview.bind('<Button-1>',lambda e:output())
threading.Thread(target=scan_worker,daemon=True).start()

threading.Thread(target=recognize,daemon=True).start()
deliver_names()
root.after(5000,daily_check)
threading.Thread(target=tg_worker,daemon=True).start()
tg_poll()
if sys.platform=='win32':
    root.protocol('WM_DELETE_WINDOW',lambda:(cancel_squad(),stop(''),root.destroy()))
    root.after(350,auto_check)
    tick()
    monitor()
    check_game()
root.mainloop()
