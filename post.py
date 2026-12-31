import json,copy
from pptx import Presentation
from pptx.util import Inches,Emu
from pptx.dml.color import RGBColor
F='out/kasauti-round2.pptx'; spec=json.load(open('kasauti-round2.json'))
p=Presentation(F); sl=list(p.slides); assert len(sl)==len(spec['slides'])
for s,d in zip(sl,spec['slides']): s.notes_slide.notes_text_frame.text=d['speaker_notes']
i=[d['id'] for d in spec['slides']].index('11'); s=sl[i]
# the two white column boxes are the tallest rectangles on the slide
boxes=sorted([x for x in s.shapes if x.height>Inches(2.5) and Inches(4)<x.width<Inches(8)],key=lambda x:x.left)
cols=sorted({(b.left,b.top,b.width,b.height) for b in boxes}); cols=[c for c in cols if c[3]==max(k[3] for k in cols)][:2]; assert len(cols)==2,cols
CROP={'image-4-1.png':(.075,.385,.925,.96),'image-4-3.png':(.075,.36,.925,.985)}
M='assets/'
for (x,y,w,h),(f,alt) in zip(cols,[('image-4-1.png','Kasauti scorecard: one mark per question for each of three models, wrong answers in red and pink'),('image-4-3.png','Kasauti guard: a reply of ₹10,000 is replaced by ₹15,000 with the Cabinet release link')]):
    top=y+Inches(1.62); H=y+h-top-Inches(.12); W=w-Inches(.24)
    pic=s.shapes.add_picture(M+f,x+Inches(.12),top); L,Tp,R_,Bt=CROP[f]; ar=((R_-L)*2560)/((Bt-Tp)*1600)
    if W/ar>H: W=int(H*ar)
    H=int(W/ar); pic.crop_left,pic.crop_top,pic.crop_right,pic.crop_bottom=L,Tp,1-R_,1-Bt
    pic.left,pic.top,pic.width,pic.height=x+(w-W)//2,top,W,H; pic.name=alt.split(':')[0]; pic._element.nvPicPr.cNvPr.set('descr',alt)
    pic.line.color.rgb=RGBColor(0xB9,0xC3,0xCE); pic.line.width=Emu(9525)
q1=sl[[d['id'] for d in spec['slides']].index('1')]; closed=0   # the template opens each quote with an ornament and never closes it
orn=[x for x in q1.shapes if x.has_text_frame and x.text_frame.text.strip()=='\u201c']
for o in orn:
    t=min((x for x in q1.shapes if x.has_text_frame and x.top>=o.top and abs(x.left-o.left)<Inches(.4) and len(x.text_frame.text)>40),key=lambda x:x.top)
    rs=[z for para in t.text_frame.paragraphs for z in para.runs if z.text]; rs[0].text='\u201c'+rs[0].text; rs[-1].text=rs[-1].text.rstrip()+'\u201d'
    d_=t.top-o.top; t.top=o.top; t.height=t.height+d_; o._element.getparent().remove(o._element); closed+=1
assert closed==3,closed
from pptx.enum.shapes import MSO_SHAPE,MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
from pptx.util import Pt
from lxml import etree
def C(h): return RGBColor.from_string(h)
s=sl[[d['id'] for d in spec['slides']].index('8')]
for x in list(s.shapes):   # clear the step list; the diagram below carries the same content
    if Inches(1.6)<x.top<Inches(6.75) and x.top+x.height<Inches(6.95): x._element.getparent().remove(x._element)
def box(x,y,w,h,t,sub,kind):
    fill,fg={'m':('0B1F33','FFFFFF'),'c':('EDF1F6','0B1F33'),'k':('2E5BFF','FFFFFF'),'p':('FFFFFF','0B1F33')}[kind]
    b=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h)); b.name=t; b.shadow.inherit=False
    b.fill.solid(); b.fill.fore_color.rgb=C(fill); b.line.color.rgb=C('B9C3CE' if kind in 'cp' else fill); b.line.width=Pt(.75)
    f=b.text_frame; f.word_wrap=True; f.vertical_anchor=MSO_ANCHOR.MIDDLE
    for m in ('margin_left','margin_right'): setattr(f,m,Inches(.08))
    for k,(tx,sz,bo) in enumerate(((t,14,True),(sub,12,False))):
        pp=f.paragraphs[0] if k==0 else f.add_paragraph(); pp.alignment=PP_ALIGN.CENTER
        rr=pp.add_run(); rr.text=tx; rr.font.size=Pt(sz); rr.font.bold=bo; rr.font.name='Arial'; rr.font.color.rgb=C(fg)
    return b
def lab(x,y,w,t,sz=12,bold=False,col='0B1F33'):
    b=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(.3)); b.text_frame.word_wrap=True; b.text_frame.margin_left=0; rr=b.text_frame.paragraphs[0].add_run(); rr.text=t; rr.font.size=Pt(sz); rr.font.bold=bold; rr.font.name='Arial'; rr.font.color.rgb=C(col)
def arrow(x1,y1,x2,y2):
    c=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Inches(x1),Inches(y1),Inches(x2),Inches(y2)); c.line.color.rgb=C('5B6770'); c.line.width=Pt(1.5)
    ln=c.line._get_or_add_ln(); etree.SubElement(ln,'{http://schemas.openxmlformats.org/drawingml/2006/main}tailEnd',type='triangle')
W5,G5,X0=2.1,.4075,.6; X=[X0+i*(W5+G5) for i in range(5)]; HB=.92; YA,YM,YB=2.05,3.62,5.19
lab(X0,1.72,6,'Test bench: before launch, and after every rule change',12,True)
A=[('Question builder','802 questions','c'),('Model under test','answers in batches','m'),('Saved replies','every raw reply kept','c'),('Claim reader','second reading if it looks wrong','m'),('Scorecard','wrong answers, with ranges','c')]
Bx=[('A person asks','any words','p'),('Rule matcher','finds the rule; if none fits, reply goes out unchecked','m'),('Any chatbot','replies to the person','m'),('Claim reader','rereads if it looks wrong','m'),('The person reads','the reply, or the official figure and link','p')]
for i in range(5):
    box(X[i],YA,W5,HB,*A[i]); box(X[i],YB,W5,HB,*Bx[i])
    if i<3: arrow(X[i]+W5,YA+HB/2,X[i+1],YA+HB/2)
    if i in (0,2): arrow(X[i]+W5,YB+HB/2,X[i+1],YB+HB/2)
box(X[0],YM,X[2]+W5-X[0],HB,'Table of 98 official rules','figure, older figure, date, link and place on the page','k')
box(X[3],YM,X[4]+W5-X[3],HB,'Judge','plain code compares the claimed figure with the rule','k')
mid=lambda i:X[i]+W5/2
arrow(mid(0),YM,mid(0),YA+HB);  arrow(mid(1)-.2,YB,mid(1)-.2,YM+HB); arrow(mid(1)+.2,YM+HB,mid(1)+.2,YB)
def seg(x1,y1,x2,y2):
    c=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Inches(x1),Inches(y1),Inches(x2),Inches(y2)); c.line.color.rgb=C('5B6770'); c.line.width=Pt(1.5)
YL=YB+HB+.16; seg(mid(0),YB+HB,mid(0),YL); seg(mid(0),YL,mid(2),YL); arrow(mid(2),YL,mid(2),YB+HB)
arrow(X[2]+W5,YM+HB/2,X[3],YM+HB/2)
arrow(mid(3),YA+HB,mid(3),YM); arrow(mid(3),YB,mid(3),YM+HB); arrow(mid(4),YM,mid(4),YA+HB); arrow(mid(4),YM+HB,mid(4),YB)
lab(X0,4.86,3.0,'Live guard: on every reply',12,True)
for lx,col,t in ((.6,'0B1F33','Language model, at its provider'),(4.1,'EDF1F6','Plain code, your computer'),(7.2,'2E5BFF','Shared core, your computer')):
    k=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(lx),Inches(6.48),Inches(.18),Inches(.18)); k.shadow.inherit=False; k.fill.solid(); k.fill.fore_color.rgb=C(col); k.line.color.rgb=C('B9C3CE'); lab(lx+.26,6.40,2.8,t)
for sh in sl[0].shapes:
    if sh.has_text_frame:
        for para in sh.text_frame.paragraphs:
            for rr in para.runs:
                if '2027-01-02' in rr.text: rr.text=rr.text.replace('2027-01-02','2 January 2027')
URL='https://github.com/hey-rum-ba/kasauti'; n=0
for s in sl:
    for sh in s.shapes:
        if sh.has_text_frame:
            for para in sh.text_frame.paragraphs:
                for r in para.runs:
                    if 'github.com/hey-rum-ba/kasauti' in r.text: r.hyperlink.address=URL; n+=1
p.core_properties.last_modified_by='Team Hash Code'; p.core_properties.comments=''
p.core_properties.title='Kasauti, GHCI 27 Round 2'; p.core_properties.author='Team Hash Code'
p.save(F); q=Presentation(F)
print('notes',sum(x.has_notes_slide for x in q.slides),'links',n,'pics',sum(x.shape_type==13 for s in q.slides for x in s.shapes))

# workbook: numbers that appear only in slide text get their own sheet
import openpyxl
from openpyxl.styles import Font,Alignment
X_=F.replace('.pptx','-sources.xlsx'); w=openpyxl.load_workbook(X_); page={d['id']:k for k,d in enumerate(spec['slides'],1)}
shown={str(r[0]) for n in w.sheetnames if n.startswith('p') for r in w[n].iter_rows(min_row=5,values_only=True) if r[0]}
src={x['id']:x for x in spec['sources']}; rows=[d for d in spec['data_points'] if d['label'] not in shown]
sh=w.create_sheet('Numbers in text',len(w.sheetnames)-2); sh.append(['Numbers that appear in slide text (titles, bullets, notes at the foot), with their sources']); sh.append(['First page','Data point','Value','Unit','Source','URL','Excerpt','Locator','How it was calculated','Checked on the page'])
for d in sorted(rows,key=lambda d:page[d['slide_id']]):
    z=src[d['source_id']]; sh.append([page[d['slide_id']],d['label'],d['value'],d['unit'],z['name'],z.get('url',''),d.get('excerpt',''),d.get('locator',''),d.get('formula',''),(d.get('verified') or {}).get('result','')])
for c in list(sh[1])+list(sh[2]): c.font=Font(bold=True)
for c,wd in zip('ABCDEFGHIJ',(10,55,12,12,40,40,60,50,25,14)): sh.column_dimensions[c].width=wd
for r in sh.iter_rows(min_row=3):
    for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
w.save(X_); print('text-only numbers',len(rows))
