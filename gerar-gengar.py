from pathlib import Path
from html.parser import HTMLParser
import urllib.request, datetime, json, base64, re, sys

ROOT=Path(__file__).resolve().parent
ASSETS=ROOT/'assets'
USER='pcprocursotecnico-hub'

class Calendar(HTMLParser):
    def __init__(self):super().__init__();self.days={}
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'data-date' in a and 'data-level' in a:
            self.days[a['data-date']]=int(a['data-level'])

def build_calendar():
    url=f'https://github.com/users/{USER}/contributions'
    request=urllib.request.Request(url,headers={'User-Agent':'Mortinale-Gengar-Profile'})
    with urllib.request.urlopen(request,timeout=30) as response:html=response.read().decode('utf-8')
    parser=Calendar();parser.feed(html)
    if len(parser.days)<300:raise RuntimeError('Calendário público incompleto; conservar o gráfico anterior.')
    days=sorted((datetime.date.fromisoformat(d),level) for d,level in parser.days.items())
    first=days[0][0]-datetime.timedelta(days=(days[0][0].weekday()+1)%7)
    colors=['#20172f','#42235f','#713ba4','#a267df','#d5a4ff']
    boxes=[];active=0
    for day,level in days:
        delta=(day-first).days;week=delta//7;row=delta%7
        if level:active+=1
        boxes.append(f'<rect x="{62+week*20}" y="{88+row*20}" width="14" height="14" rx="3" fill="{colors[level]}"><title>{day.isoformat()}: nível público {level}</title></rect>')
    columns=max((d-first).days//7 for d,l in days)+1
    route=[]
    for col in range(columns):
        for row in (range(7) if col%2==0 else range(6,-1,-1)):
            route.append(f'{col*20},{row*20}')
    route_path='M'+' L'.join(route)
    jpg=base64.b64encode((ASSETS/'gengar-pinterest-full.jpg').read_bytes()).decode()
    picture='data:image/jpeg;base64,'+jpg
    date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).date().isoformat()
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="292" viewBox="0 0 1200 292" role="img" aria-labelledby="t d">
<title id="t">Gengar explorando a atividade pública de Pedro Henrique</title><desc id="d">Calendário público do GitHub. Os níveis dos dias são reais; o personagem é uma animação decorativa.</desc>
<defs><clipPath id="avatar"><circle r="21"/></clipPath></defs>
<rect x="1" y="1" width="1198" height="290" rx="20" fill="#100d18" stroke="#4f326c" stroke-width="2"/>
<circle cx="42" cy="37" r="5" fill="#c58bff"/><text x="60" y="43" font-family="monospace" font-size="18" letter-spacing="2" fill="#d9b8ff">GHOST MODE / CONTRIBUTIONS</text>
<text x="1156" y="43" text-anchor="end" font-family="monospace" font-size="15" fill="#9e86b7">GENGAR #094</text>
{''.join(boxes)}
<g transform="translate(69 95)"><g><animateMotion dur="32s" repeatCount="indefinite" path="{route_path}" calcMode="paced"/>
<circle r="23" fill="#c58bff"/><g clip-path="url(#avatar)"><svg x="-22" y="-22" width="44" height="44" viewBox="330 267 105 105"><image x="0" y="0" width="735" height="410" xlink:href="{picture}"/></svg></g><circle r="22" fill="none" stroke="#e5cfff" stroke-width="2"/></g></g>
<text x="42" y="262" font-family="monospace" font-size="16" fill="#9e86b7">ATIVIDADE PÚBLICA · {active} DIAS COM CONTRIBUIÇÕES · {date}</text>
<g transform="translate(1030 251)">{''.join(f'<rect x="{i*22}" y="-8" width="14" height="14" rx="3" fill="{color}"/>' for i,color in enumerate(colors))}</g></svg>'''
    (ASSETS/'gengar-contribuicoes.svg').write_text(svg,encoding='utf-8')
    (ROOT/'dados-contribuicoes.json').write_text(json.dumps({'source':url,'date':date,'days':parser.days},indent=2),encoding='utf-8')
    print(json.dumps({'calendarCells':len(days),'activeDays':active,'date':date}),flush=True)

build_calendar()
if '--calendar-only' in sys.argv:raise SystemExit(0)

# The remaining assets are original vector layout; the Gengar image is preserved
# byte-for-byte from its public Pinterest Pin and attributed separately.
(ASSETS/'gengar-titulo.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="252" viewBox="0 0 1200 252" role="img" aria-labelledby="t"><title id="t">Pedro Henrique — Mortinale. Ghost type, builder mindset.</title><rect x="1" y="1" width="1198" height="250" rx="20" fill="#100d18" stroke="#4f326c" stroke-width="2"/><text x="42" y="43" font-family="monospace" font-size="18" letter-spacing="3" fill="#bc8de4">MORTINALE // GHOST TYPE</text><text x="38" y="126" font-family="Arial,sans-serif" font-size="70" font-weight="800" letter-spacing="-2" fill="#f3eaff">Pedro Henrique.</text><text x="42" y="180" font-family="Arial,sans-serif" font-size="27" fill="#b5a2c8">Transformando ideias em sites, apps e automações.</text><path d="M42 213H134" stroke="#b66aff" stroke-width="3"/><g transform="translate(1054 91)" fill="none" stroke="#b66aff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M-33-20L-58 0L-33 20M33-20L58 0L33 20M12-36L-12 36"/></g></svg>''',encoding='utf-8')

readme='''<p align="center">
  <img src="./assets/gengar-titulo.svg" alt="Pedro Henrique · Mortinale — sites, apps e automações" width="100%" />
</p>
<p align="center">
  <img src="./assets/gengar-pinterest-full.jpg" alt="Gengar em uma rua chuvosa, arte em pixels encontrada no Pinterest" width="100%" />
</p>
<p align="center"><sub>Gengar é meu Pokémon favorito. Roxo, um pouco de mistério e muita vontade de criar.</sub></p>

<p align="center">
  <a href="https://mortinale.com.br"><strong>PORTFÓLIO ↗</strong></a>
  &nbsp;&nbsp; · &nbsp;&nbsp;
  <a href="https://manverse.netlify.app"><strong>MANVERSE ↗</strong></a>
  &nbsp;&nbsp; · &nbsp;&nbsp;
  <a href="https://linkedin.com/in/pedro-henrique-0b31863b4"><strong>LINKEDIN ↗</strong></a>
</p>

<br />

### Entre uma ideia e a próxima evolução

Sou **Pedro Henrique**, por trás da **Mortinale**. Crio experiências para a web, aplicativos Android e automações, acompanhando o caminho da identidade visual até as integrações que fazem o produto funcionar.

Estou desenvolvendo a **Manverse**: um universo de leitura com site, aplicativo próprio, comunidade e ferramentas de publicação. Gosto de interfaces com personalidade e de ferramentas que economizam trabalho no dia a dia.

<br />

<a href="https://manverse.netlify.app"><img src="./assets/manverse.svg" alt="Manverse — Web, Android e automação" width="100%" /></a>

<br /><br />

### Meu inventário de ferramentas

<img src="./assets/stack.svg" alt="JavaScript, TypeScript, Python, Node.js, Android e Supabase" width="100%" />

| Interfaces com personalidade | Produtos conectados | Menos trabalho repetitivo |
| :--- | :--- | :--- |
| Layouts próprios e responsivos, com atenção à identidade e aos detalhes. | Site e app Android integrados a contas, leitura e serviços de backend. | Filas persistentes, processamento de arquivos e integrações em Python e Node.js. |

<br />

### Outros projetos em campo

<a href="https://github.com/pcprocursotecnico-hub/Recanto-da-pizza---site2"><img src="./assets/recanto.svg" alt="Recanto da Pizza — website com interação temática" width="49%" /></a>
<a href="https://github.com/pcprocursotecnico-hub/rankforge"><img src="./assets/rankforge.svg" alt="Rankforge — convites e ranking para comunidades no Telegram" width="49%" /></a>

<br /><br />

### O Gengar também acompanha a jornada

<img src="./assets/gengar-contribuicoes.svg" alt="Gengar percorrendo o calendário público de contribuições do GitHub" width="100%" />

<p align="center"><sub>O calendário usa a atividade pública real do perfil. A animação do Gengar é decorativa.</sub></p>

<br />

<p align="center"><strong>Construindo no meu ritmo. Evoluindo a cada projeto.</strong><br /><sub>Pedro Henrique · Mortinale</sub></p>

<details><summary>Arte e referências</summary>

- Arte do Gengar: [Pin no Pinterest](https://br.pinterest.com/pin/600245456632631576/). O Pin não identifica de forma verificável o autor original; a arte não é apresentada como criação minha.
- Referência da animação de contribuições: [tutorial de mari4souza](https://www.youtube.com/watch?v=Sc3aNzYExbg).
- Gengar e Pokémon pertencem a seus respectivos titulares. Perfil pessoal de fã, sem afiliação oficial.
- Diagramação, cartões e animação deste perfil são personalizados para este projeto.

</details>
'''
(ROOT/'README.md').write_text(readme,encoding='utf-8')
for name in ('stack.svg','hero.svg'):
    p=ASSETS/name
    if p.exists():
        text=p.read_text(encoding='utf-8')
        for old,new in {'#d7fa79':'#c58bff','#101210':'#100d18','#111510':'#100d18','#303b29':'#4f326c','#c5d2ba':'#c9b2dd','#333a2d':'#4f326c'}.items():text=text.replace(old,new)
        p.write_text(text,encoding='utf-8')
print('GENGAR_PROFILE_PREPARED',flush=True)
