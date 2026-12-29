"""channel-plan.md -> plan.html (keeps the page style). usage: build_plan.py header.jpg"""
import re,sys,base64,os,markdown
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','');old=open(R+'plan.html').read();css=re.search(r'<style>.*?</style>',old,re.S).group(0)
if 'header img' not in css:css=css.replace('</style>','header img{width:100%;height:auto;display:block}</style>')
t=open(R+'channel-plan.md').read().split('\n',1)[1];t=re.sub(r'\[([^\]]+)\]\((?:<[^>]*>|(?!http)[^)]*)\)',r'\1',t);t=re.sub(r'(?m)^(?!- |\s|\|)(.+)\n(?=- )',r'\1\n\n',t);h=markdown.markdown(t,extensions=['tables','sane_lists'])
ids=[];k=0
def f(m):
    global k;k+=1;ids.append((k,re.sub('<.*?>','',m.group(1))));return f'<h2 id="plan-{k}">{m.group(1)}</h2>'
h=re.sub(r'<h2>(.*?)</h2>',f,h);h=h.replace('<table>','<div class="tw"><table class="stack">').replace('</table>','</table></div>')
im=base64.b64encode(open(sys.argv[1],'rb').read()).decode();nav=''.join(f'<a href="#plan-{i}">{n}</a>' for i,n in ids[1:])
open(R+'plan.html','w').write(f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>MEMORY CARD FC 채널 기획</title>
<meta name="claude:search" content="축구 명장면을 플스2 시절 게임 그래픽으로 재구현하는 채널의 기획서. 컨셉, 한 편의 구성, 원본 일치 판정 기준, 얼굴 제작 방식, 라인업, 운영 규칙.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap">
{css}</head><body><header><div><div><h1>그 골을, 그 시절 게임 화면으로</h1><p>모두가 기억하는 축구 명장면을 플스2 시절 게임 그래픽으로 다시 만듭니다. 카메라, 움직임, 타이밍은 원본에 맞춥니다.</p><small>그림은 1편 손흥민 골의 리플레이 장면입니다. 원본 중계 화면에서 잰 움직임으로 그렸습니다.</small></div><img src="data:image/jpeg;base64,{im}" alt="골망 안에서 본 게임풍 골 장면. 골키퍼가 쓰러져 있고 흰 유니폼의 7번 선수가 슛을 마쳤다" width="720" height="493"></div></header>
<nav aria-label="목차">{nav}</nav><main>
{h}</main>
<script>for(const c of document.querySelectorAll('.stack td'))c.dataset.l=c.closest('table').rows[0].cells[c.cellIndex].textContent;</script></body></html>''')
