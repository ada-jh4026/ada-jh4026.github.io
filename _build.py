"""Run python _build.py in the site root. Article bodies live in p/*/index.html."""
import html, json, re
from pathlib import Path
from urllib.parse import urljoin

base = 'https://ada-jh4026.github.io'
github = 'https://github.com/ada-jh4026'
repo = github+'/sciml-bench'
avatar = '/img/avatar_hu17946783734494809016.png'
bili = 'https://space.bilibili.com/40617058'
notes = [
 ('npp-lecture1-review',0,'01   Floating-point arithmetic & Python basics','01   浮点数与 Python 基础'),
 ('npp-lecture2-review',0,'02   NumPy & Pandas','02   NumPy 与 Pandas'),
 ('npp-lecture3-review',0,'03   Debugging Python','03   Python 调试'),
 ('npp-lecture4-review',0,'04   Data structures, classes & deep learning','04   数据结构、类与深度学习'),
 ('llm-lecture1',1,'LLMs from scratch: tokenization & embeddings','从零构建大语言模型：分词与嵌入'),
 ('marcov_chain_prediction_algorithm',2,'Prediction with Markov chains','用马尔可夫链做预测'),
 ('disease-detection-program-logbookcontinuously_updated',3,'Disease detection: a project log','疾病检测项目开发日志'),
]
topics = [('Scientific Python','科学计算'),('Language models','语言模型'),('Probability','概率模型'),('Project logs','项目日志')]
catalog = [
    (('Machine learning & data', '机器学习与数据分析'), [
        ('DeepSeek-R1-Distill-Qwen-1.5B-4-bit-QLoRA-COT', 'DeepSeek CoT Lab', 'QLoRA',
         'Test whether shorter, verified reasoning traces preserve math accuracy at a fixed training budget.',
         '固定训练词元预算，研究较短且答案经过验证的推理链能否保留数学解题准确率。'),
        ('BLG-Bin-2026MSI-', 'Bin · MSI 2026', 'Python',
         'Track how topics and sentiment around esports player Bin change on Weibo.',
         '用关键词、主题模型和情感时间序列分析微博上围绕电竞选手 Bin 的讨论。'),
    ]),
    (('Applications & tools', '应用与工具'), [
        ('NooNooBook', 'NooNooBook', 'Flutter · Python',
         'Annotate PDFs, follow live interpretation and generate study summaries.',
         '把 PDF 批注、实时口译和 AI 摘要放进同一个学习工作区。'),
        ('HCI-POSTURE-DETECTION', 'PostureGuard', 'TypeScript',
         'Use computer vision and subtle screen-edge cues to flag changes in neck angle.',
         '用计算机视觉检测颈部倾角，通过屏幕边缘的颜色变化提醒坐姿。'),
        ('logistics-load-planner', 'Logistics Load Planner', 'Python',
         'A team prototype that plans delivery routes, 3D packing and unloading order on simulated orders.',
         '团队参赛原型，基于模拟订单规划配送路线、三维装箱和卸货顺序。'),
        ('Disk-Space-Assistant', 'Disk Space Assistant', 'Windows · Python',
         'Explore disk usage by folder and review files before moving them to the Recycle Bin.',
         '逐层查看 Windows 目录占用，确认后将选中文件移至回收站。'),
    ]),
    (('Coursework', '课程实践'), [
        ('EDSML-PREP', 'EDSML Prep', 'Jupyter',
         'Python, mathematics and tooling exercises for environmental data science and machine learning.',
         '面向环境数据科学与机器学习的 Python、数学和开发工具练习。'),
        ('OOAD', 'Room Management · OOAD', 'Java',
         'Explore object-oriented design through room registration, lookup and storage.',
         '通过客房登记、查询和存储练习面向对象设计。'),
        ('vaadin_Accommodation', 'Accommodation Rental', 'Vaadin · Spring Boot',
         'A Java web project for accommodation rentals.', '使用 Vaadin 和 Spring Boot 开发的住宿租赁 Web 项目。'),
    ]),
]
log_path='projects/sciml-bench/#log'
log_title=('SciML Bench · Why normalize subdomain counts?', 'SciML Bench · 为什么要归一化子域点数？')
log_text=(
    'I built a bilingual dashboard to compare three sampling strategies for 1D PINNs and FBPINNs. In the final Burgers sampling round, D0 received 38 points and D1 received 87. Their uniform expectations were 40.53 and 81.07. The normalized loads were much closer, at 0.94 and 1.07. I’ll look for sustained dips across rounds before calling a subdomain starved.',
    '我搭了一个双语看板，对比一维 PINN 和 FBPINN 的三种采样策略。Burgers 实验最后一轮，D0 只有 38 个点，D1 有 87 个。考虑支集宽度后，两者的均匀预期分别为 40.53 和 81.07，归一化负载为 0.94 和 1.07。接下来我会看哪些子域连续多轮低于基准。')
urls = []
def write(path, text):
    p=Path(path.lstrip('/'))
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(text,encoding='utf8')

def page(path,title,body,active='',extra='',alt=None):
    url=root+path
    urls.append(url)
    other=alt or ('/' if zh else '/zh-cn/')+path
    nav=''.join(f'<a href="{root}{dest}" class="{"active" if dest==active else ""}">{name}</a>'
                for dest,name in [('',t('Home','首页')),('projects/',t('Projects','项目')),('archives/',t('Notes','笔记')),('about/',t('About','关于'))])
    write(url+'index.html',f'''<!doctype html>
<html lang="{'zh-CN' if zh else 'en'}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · Carlos Hu</title><link rel="canonical" href="{base+url}">
<link rel="icon" href="{avatar}"><link rel="alternate" type="application/rss+xml" href="{root}index.xml">
<link rel="stylesheet" href="/assets/site.css"><script src="/assets/site.js" defer></script>
<script>try{{document.documentElement.dataset.theme=localStorage.getItem('theme')||'light'}}catch{{}}</script>{extra}</head>
<body><header><a class="brand" href="{root}"><img src="{avatar}" alt="">Carlos Hu</a>
<nav>{nav}</nav><div class="tools"><a href="{other}">{t('中文','EN')}</a><button id="theme" aria-label="{t('Toggle theme','切换明暗主题')}">◐</button></div></header>
<main>{body}</main>
<footer><span>© Carlos Hu</span><a href="{github}">GitHub ↗</a><a href="{bili}">Bilibili ↗</a><a href="{root}index.xml">RSS</a></footer></body></html>''')

articles={}
for slug,*_ in notes:
    src=Path('p',slug,'index.html').read_text(encoding='utf8')
    content=src.split('<section class="article-content">',1)[1].split('</section>',1)[0].strip()
    if slug=='llm-lecture1':
        origin='https://github.com/rasbt/LLMs-from-scratch/tree/main/ch02/01_main-chapter-code/'
        content=re.sub(r'href="(\.[^"]+)"',lambda m:'href="'+urljoin(origin,m[1]).replace('/tree/','/blob/')+'"' if m[1].endswith('.ipynb') else 'href="'+urljoin(origin,m[1])+'"',content)
    articles[slug]=content

def rows():
    items=f'<a class="row" data-topic="3" href="{root}{log_path}"><small>{t(*topics[3])}</small><strong>{t(*log_title)}</strong><time>2026-12-12</time><span>↗</span></a>'
    for slug,cat,en,cn in notes:
        date='2026-10-08' if cat==0 else '2024-11-29'
        items+=f'<a class="row" data-topic="{cat}" href="/p/{slug}/"><small>{t(*topics[cat])}</small><strong>{html.escape(t(en,cn))}</strong><time>{date}</time><span>↗</span></a>'
    return items

def heading(label,title):
    return f'<div class="eyebrow">{label}</div><h1>{title}</h1>'

for zh in [True,False]:
    root='/zh-cn/' if zh else '/'
    def t(en,cn): return cn if zh else en
    projects=t('Projects','项目')
    library=t('Study notes','学习笔记')
    cards=f'''<div class="cards">
<a class="card primary" href="{root}projects/sciml-bench/"><div class="preview"><img src="/assets/dashboard.png" alt="SciML Bench dashboard"></div>
<div class="copy"><small>PYTORCH  /  STREAMLIT</small><h3>SciML Bench <span>↗</span></h3>
<p>{t('Compare adaptive samplers and see which parts of a physics-informed network receive too few training points.','对比自适应采样策略，找出物理信息神经网络中长期缺少训练点的子域。')}</p></div></a>
<a class="card" href="/dl-quiz/"><div class="quiz"><div>∂L / ∂w</div><b>01</b><b>02</b><b>03</b><b>04</b></div>
<div class="copy"><small>DEEP LEARNING  /  QUIZ</small><h3>{t('DL Practice','深度学习刷题')} <span>↗</span></h3>
<p>{t('Practice PyTorch and neural network questions by topic or take a mock exam. In Chinese.','按章节练习 PyTorch 与神经网络题目，或进入模拟考检验学习效果。')}</p></div></a></div>'''
    hero=f'''<section class="hero"><div><div class="eyebrow"><i></i>{t('Machine learning · Field notes','机器学习 · 个人笔记')}</div>
<h1>Carlos Hu<span>.</span></h1>
<p>{t('I build tools for scientific computing and write about what I learn from training neural networks.','我做科学计算工具，也记录训练神经网络时遇到的问题和学到的方法。')}</p>
<a class="btn" href="{root}projects/">{t('Explore projects','查看项目')} ↗</a><a class="more" href="{github}">GitHub ↗</a></div>
<figure><canvas id="surface" width="1080" height="600" aria-hidden="true"></canvas><figcaption>01 &nbsp; / &nbsp; u(x, t) = sin(πx) exp(−t)</figcaption></figure></section>'''
    count=2+sum(len(group) for _,group in catalog)
    page('',t('Projects & notes','项目与笔记'),hero+f'<h2>{t("Featured projects","精选项目")} <a href="{root}projects/">{t("All projects","全部项目")} ({count}) →</a></h2>'+cards+f'<h2>{library} <a href="{root}archives/">{t("Browse all","查看全部")} →</a></h2>'+rows())
    directory=''
    for category,group in catalog:
        directory+=f'<h2>{t(*category)}</h2><div class="repos">'
        for name,title,stack,en,cn in group:
            directory+=f'<a class="card copy" href="{github}/{name}"><small>{stack}</small><h3>{title} <span>↗</span></h3><p>{t(en,cn)}</p></a>'
        directory+='</div>'
    page('projects/',projects,heading(t('Featured','精选'),projects)+cards+directory,'projects/')
    filters=''.join(f'<button data-filter="{j}">{t(*pair)}</button>' for j,pair in enumerate(topics))
    page('archives/',library,heading('02 / 02',library)+f'''
<input id="search" type="search" placeholder="{t('Search titles and full text…','搜索标题或正文…')}" aria-label="{t('Search notes','搜索笔记')}">
<div class="filters"><button class="chosen" data-filter="all">{t('All','全部')}</button>{filters}</div>
{rows()}<p hidden id="empty">{t('No matching notes. Try a different topic or keyword.','没有匹配的笔记，请换个分类或关键词。')}</p>''','archives/')
    page('about/',t('About','关于'),f'''<article>{heading(t("About","关于"),"Carlos Hu")}
<p>{t("I study machine learning through code. I write about numerical computing in Python, neural networks and the experiments I build while learning.","我通过写代码学习机器学习，在这里分享 Python 数值计算、神经网络和实验项目的笔记。")}</p>
<p>{t("My current project is","我最近在做")} <a href="{root}projects/sciml-bench/">SciML Bench</a>{t(". I’m exploring what happens when a sampler keeps choosing the hardest points in one region of a differential equation.","。我在研究自适应采样反复选中一个区域的难点时，其他子域能否获得足够的训练点。")}</p>
<p>{t("You can follow my work on","欢迎在这些平台交流")} <a href="{github}">GitHub</a> · <a href="{bili}">Bilibili</a></p></article>''','about/')
    page('projects/sciml-bench/','SciML Bench',f'''<article class="project">
{heading("SCIENTIFIC MACHINE LEARNING","SciML Bench")}
<p>{t("Train 1D PINNs and FBPINNs on a CPU. Compare uniform sampling, global RAD and subdomain quota RAD on Poisson, multiscale and Burgers equations.","用 CPU 训练一维 PINN 与 FBPINN，在 Poisson、多尺度与 Burgers 方程上对比均匀采样、全局 RAD 和子域配额 RAD。")}</p>
<a class="btn" href="{repo}">{t('Source & setup','源码与运行说明')} ↗</a>
<a class="more" href="#log">{t('Project log','项目日志')} ↓</a>
<h2>{t('How evenly are points distributed?','各子域分到的点均匀吗？')}</h2>
<p>{t('Drag through 20 sampling rounds from a Burgers run. Each bar shows the actual count divided by the count expected under uniform sampling. A ratio of 1 is the uniform baseline. Overlapping regions share points.','拖动滑块查看一次 Burgers 实验的 20 轮采样。每条柱表示实际点数除以均匀采样预期点数，1 为均匀基准。重叠区的点会计入多个子域。')}</p>
<div class="demo"><small>FBPINN · QUOTA RAD · ν = 0.03 · SEED 11</small>
<div id="bars" aria-live="polite"></div><label for="round">{t('Round','采样轮次')} <output id="step"></output></label>
<input type="range" id="round" min="0" max="19" value="19"></div>
<section id="log"><small>{t(*topics[3])} · 2026-12-12</small><h3>{t(*log_title)}</h3><p>{t(*log_text)}</p></section>
<p>{t("This preview replays recorded results. Run the bilingual dashboard locally to train a model or compare seeds.","此处回放已保存的实验结果。要训练模型或比较多个种子，请在本地启动双语看板。")}</p>
<pre>git clone {repo}.git
cd sciml-bench
python -m pip install -r requirements.txt
python -m streamlit run dashboard/app.py</pre>
<a href="/assets/dashboard.png"><img src="/assets/dashboard.png" alt="SciML Bench dashboard"></a></article>''','projects/')
    link=base+root+log_path
    feed=f'<item><title>{t(*log_title)}</title><link>{link}</link><guid>{link}</guid><description>{t(*log_text)}</description></item>'
    for slug,cat,en,cn in notes:
        url=f'{base}/p/{slug}/'
        feed+=f'<item><title>{html.escape(t(en,cn))}</title><link>{url}</link><guid>{url}</guid></item>'
    write(root+'index.xml',f'<?xml version="1.0" encoding="utf-8"?><rss version="2.0"><channel><title>Carlos Hu</title><link>{base+root}</link><description>{library}</description>{feed}</channel></rss>')

math='''<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>'''
index={prefix+'projects/sciml-bench/':' '.join(log_title+log_text).lower() for prefix in ['/','/zh-cn/']}
for slug,cat,title,_ in notes:
    content=articles[slug]
    index[f'/p/{slug}/']=html.unescape(re.sub('<[^>]+>',' ',content)).lower()
    heading_html='' if content.startswith('<h1') else f'<h1>{html.escape(title)}</h1>'
    page(f'p/{slug}/',title,f'''<article><a href="/archives/">← Notes</a> &nbsp; / &nbsp; {topics[cat][0]}
{heading_html}<section class="article-content">{content}</section>
<a href="/archives/">← All notes</a><script async src="https://utteranc.es/client.js" repo="ada-jh4026/ada-jh4026.github.io" issue-term="pathname" theme="preferred-color-scheme" crossorigin="anonymous"></script></article>''','archives/',math,'/zh-cn/archives/')
write('search/index.json',json.dumps(index,ensure_ascii=False))
write('sitemap.xml','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{base+u}</loc></url>' for u in urls+['/dl-quiz/'])+'</urlset>')
for old in map(Path, ['about-hugo/index.html', 'about-us/index.html', 'about/index.html', 'archives/index.html', 'categories/index.html', 'categories/page/1/index.html', 'categories/test/index.html', 'categories/test/page/1/index.html', 'contact/index.html', 'en/index.html', 'index.html', 'links/index.html', 'p/disease-detection-program-logbookcontinuously_updated/index.html', 'p/index.html', 'p/llm-lecture1/index.html', 'p/marcov_chain_prediction_algorithm/index.html', 'p/math-typesetting/index.html', 'p/npp-lecture1-review/index.html', 'p/npp-lecture2-review/index.html', 'p/npp-lecture3-review/index.html', 'p/npp-lecture4-review/index.html', 'page/1/index.html', 'page/2/index.html', 'page/index.html', 'page/page/1/index.html', 'page/page/2/index.html', 'post/index.html', 'post/page/1/index.html', 'post/page/2/index.html', 'search/index.html', 'tags/index.html', 'tags/page/1/index.html', 'zh-cn/categories/index.html', 'zh-cn/categories/page/1/index.html', 'zh-cn/index.html', 'zh-cn/page/1/index.html', 'zh-cn/page/index.html', 'zh-cn/page/page/1/index.html', 'zh-cn/tags/index.html', 'zh-cn/tags/page/1/index.html', 'zh-cn/关于/index.html']):
    url='/'+old.as_posix()[:-10]
    if url in urls or url=='/dl-quiz/': continue
    prefix='/zh-cn/' if url.startswith('/zh-cn/') else '/'
    dest=prefix+'archives/'
    if url in ['/en/','/page/1/','/zh-cn/page/1/']: dest=prefix
    if url=='/p/': dest='/p/llm-lecture1/'
    if url in ['/about-hugo/','/about-us/','/links/','/contact/','/zh-cn/关于/']: dest=prefix+'about/'
    write(old.as_posix(),f'<!doctype html><meta charset="utf-8"><title>Carlos Hu</title><link rel="canonical" href="{base+dest}"><meta http-equiv="refresh" content="0;url={dest}"><a href="{dest}">Carlos Hu →</a>')
for path in map(Path, ['categories/index.xml', 'categories/test/index.xml', 'en/sitemap.xml', 'index.xml', 'page/index.xml', 'post/index.xml', 'sitemap.xml', 'tags/index.xml', 'zh-cn/categories/index.xml', 'zh-cn/index.xml', 'zh-cn/page/index.xml', 'zh-cn/sitemap.xml', 'zh-cn/tags/index.xml']):
    if path.as_posix() in ['index.xml','sitemap.xml','zh-cn/index.xml']:continue
    write(path.as_posix(),Path('sitemap.xml' if path.name=='sitemap.xml' else 'index.xml').read_text(encoding='utf8'))
for locale in ['', 'zh-cn/']:
    write(locale+'404.html',f'<!doctype html><meta charset="utf-8"><title>404 · Carlos Hu</title><link rel="stylesheet" href="/assets/site.css"><main><h1>404</h1><a href="/{locale}">← Carlos Hu · Home / 首页</a></main>')
