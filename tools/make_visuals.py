#!/usr/bin/env python3
"""Create six original SVG explainers from the actual source catalog."""
from pathlib import Path
from collections import Counter
import html,json
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets';OUT.mkdir(exist_ok=True)
CAT=json.loads((ROOT/'skills/bezhaev-megaai-skills/catalog.json').read_text())
COUNTS=Counter(x['source'] for x in CAT)
def text(x,y,value,size=24,color='#c5d6e1',weight=400):
 return f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{html.escape(str(value))}</text>'
def rect(x,y,w,h,fill='#142c3d',stroke='#2c4a60',r=18):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'
def line(x1,y1,x2,y2,color='#6caccd',width=3,dash=''):return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="{width}" fill="none" stroke-dasharray="{dash}"/>'
def base(title,subtitle):
 return '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900"><defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0b1723"/><stop offset="1" stop-color="#142c3b"/></linearGradient><linearGradient id="steel"><stop stop-color="#405d72"/><stop offset=".35" stop-color="#dbedf6"/><stop offset=".55" stop-color="#6d96b2"/><stop offset=".8" stop-color="#dbedf6"/><stop offset="1" stop-color="#375267"/></linearGradient><pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse"><path d="M50 0H0V50" fill="none" stroke="#9bcce5" stroke-width=".5" opacity=".07"/></pattern></defs><rect width="1600" height="900" fill="url(#bg)"/><rect width="1600" height="900" fill="url(#grid)"/>'+text(80,80,'BEZHAEV / megaAI skills',18,'#81abc3',600)+text(80,160,title,52,'#f1f6f8',600)+text(80,210,subtitle,23,'#96b4c7')
def save(name,body):
 (OUT/name).write_text(body+text(80,858,'Оригинальная схема проекта • данные каталога, не оценка качества моделей',16,'#6b92aa')+'</svg>')
def tree(x,y,scale=1):
 out=f'<g transform="translate({x},{y}) scale({scale})">'
 out+='<ellipse cx="0" cy="165" rx="100" ry="24" fill="#10202e" stroke="#547c98"/>'
 for i in range(9):
  dx=(i-4)*18
  out+=f'<path d="M{dx} 150 C{dx*.2} 80 {dx*.2} 40 {dx*.4} -15 S{dx} -85 {dx*1.45} -115" fill="none" stroke="url(#steel)" stroke-width="10" stroke-linecap="round"/>'
 out+='<path d="M-70 96 C120 120 100 10 -65 28 S-95 -55 65 -50" fill="none" stroke="#b88d6a" stroke-width="5"/>'
 return out+'</g>'
# 02: actual workflow, with distinct model and runtime outputs.
s=base('Из слов — в работающую 3D-сцену','Навыки помогают агенту выбирать процедуру и проверять результат на каждом этапе.')
items=[('Задача','Что создаём?','Объект, стиль, устройство'),('Blender','Собираем сцену','Геометрия, свет, люди'),('GLB','Готовим передачу','Имена, материалы, клипы'),('Веб','Оживляем опыт','Камера, скролл, отражения')]
for i,(a,b,c) in enumerate(items):
 x=80+i*380;s+=rect(x,310,330,280)+text(x+28,360,a,22,'#d1a680',600)+text(x+28,420,b,29,'#e5f1f8',600)+text(x+28,465,c,18,'#9ab6c9')
 if i<3:s+=line(x+340,450,x+370,450)+line(x+359,440,x+370,450)+line(x+359,460,x+370,450)
s+=rect(80,650,1440,110,'#0b202d')+text(110,697,'Сохраняем два результата',24,'#e1edf4',600)+text(110,733,'.blend — редактируемый оригинал; GLB + сайт — версия для посетителя.',23,'#9ebdd0');save('02-workflow.svg',s)
# 03: exact source counts.
s=base('Шесть источников. Один каталог.','Количество модулей взято из закреплённых ревизий; дубликаты папок Claude/Cursor удалены.')
order=['arjun988','el4cteo','grapeot','czlonkowski','freshtechbro','cth9191']
for i,key in enumerate(order):
 y=310+i*69;s+=text(80,y,key,24,'#d8e9f2')+rect(335,y-24,COUNTS[key]/94*815+8,32,'#69abc6' if key not in ['grapeot','cth9191'] else '#c8a17b','none',5)+text(1185,y,COUNTS[key],26,'#f0f7fa',600)
s+=rect(1270,282,250,235)+text(1300,350,len(CAT),70,'#f3f8fa',600)+text(1300,390,'модуля всего',22)+text(1300,444,'124 в составе',20,'#81c0d7')+text(1300,478,'9 по ссылкам',20,'#d1a77f')
s+=text(80,774,'Число модулей не означает рейтинг авторов или измеренное улучшение AI.',22,'#9eb7c9');save('03-source-catalog.svg',s)
# 04: honest support matrix.
s=base('Одна библиотека — разные AI-инструменты','Четыре клиента читают SKILL.md нативно; два используют явную загрузку инструкции.')
clients=[('Claude Code','.claude/skills/','Нативный навык'),('Cursor','.cursor/skills/','Нативный навык'),('Codex','.agents/skills/','Нативный навык'),('Kimi Code','.agents/skills/','Нативный навык'),('Grok','.ai-skills/grok/','Прочитать SKILL.md явно'),('DeepSeek Harness','.ai-skills/deepseek/','Прочитать SKILL.md явно')]
for i,(a,b,c) in enumerate(clients):
 x=80+(i%3)*495;y=285+(i//3)*235;s+=rect(x,y,455,195)+text(x+25,y+50,a,29,'#f0f6f9',600)+text(x+25,y+98,b,23,'#8fbdd5')+text(x+25,y+146,c,19,'#d2a781' if i>3 else '#a7c9d9')
s+=text(80,797,'Совместимость формата проверяется отдельно от доступности Blender и инструментов агента.',21,'#9db8c9');save('04-client-adapters.svg',s)
# 05: three storyboard poses, explicitly schematic.
s=base('Прокрутка становится движением камеры','Схематический пример: один прогресс управляет ракурсом, позой рабочего и состоянием инструмента.')
for i,(label,pct) in enumerate([('Общий план','0%'),('Обход скульптуры','50%'),('Работа у основания','100%')]):
 x=80+i*495;s+=rect(x,285,455,390)+tree(x+225,470,.72)+text(x+25,328,label,25,'#eff6fa',600)+text(x+25,640,pct,28,'#d0a47b',600)
 s+=f'<ellipse cx="{x+225}" cy="495" rx="170" ry="65" fill="none" stroke="#63acc8" stroke-width="2" stroke-dasharray="8 10"/>'
 a=i*2.4;import math;cx=x+225+170*math.cos(a);cy=495+65*math.sin(a);s+=rect(cx-20,cy-14,40,28,'#d1ad87','none',5)
s+=text(80,752,'Остановка скролла = остановка действия. Обратный скролл = та же траектория назад.',23,'#a5c3d4');save('05-scroll-storyboard.svg',s)
# 06: contract with a real naming example, not branded production screenshot.
s=base('Что должно пережить экспорт в GLB','Геометрия сама по себе недостаточна: интерактивность зависит от стабильного устройства сцены.')
s+=rect(80,285,550,470)+text(110,335,'Дерево объектов',28,'#f0f6fa',600)
for i,t in enumerate(['Scene_Root','  Pipe_Sculpture','  Worker_01_Root','    Shoulder_L','      Elbow_L','        Tool','  Service_Valve']):s+=text(115,390+i*43,t,24,'#c4dce9' if i not in [2,5] else '#d2a67d')
for i,(a,b) in enumerate([('Геометрия','Масштаб, нормали, UV'),('Материалы','Металл, ткань, стекло'),('Движение','Пивоты, клипы, rest pose'),('Проверка','Новый импорт + браузер')]):
 x=720+(i%2)*410;y=285+(i//2)*235;s+=rect(x,y,380,205)+text(x+25,y+55,a,27,'#f0f6fa',600)+text(x+25,y+110,b,21,'#9fc0d4')
s+=line(645,520,700,520,'#d2a67d',4);save('06-runtime-contract.svg',s)
# 07: validation dimensions, no unmeasured performance claims.
s=base('Красивый кадр — начало проверки','Проверяем содержимое, установку, структуру GLB и реальный браузер, а не обещаем универсальные FPS.')
checks=[('Каталог','133 записи','Пути, источники, лицензии'),('Установка','6 клиентов','Повторный запуск без потерь'),('Модель','GLB / glTF','Структура, размер, pivots'),('Браузер','Реальная сцена','Мобильный экран и fallback')]
for i,(a,b,c) in enumerate(checks):
 x=80+i*380;s+=rect(x,300,330,370)+f'<circle cx="{x+55}" cy="355" r="24" fill="#1d4054" stroke="#70bdd5"/>'+line(x+44,355,x+52,363,'#92d6e8',3)+line(x+52,363,x+68,345,'#92d6e8',3)+text(x+28,430,a,27,'#f1f7fa',600)+text(x+28,480,b,23,'#d2a67d')+text(x+28,535,c,17,'#a3c1d3')
s+=text(80,755,'Измерения производительности зависят от сцены, GPU, экрана и устройства.',23,'#a4bfce');save('07-quality-gates.svg',s)
print('Created 6 SVG explainers and retained the generated cover.')
