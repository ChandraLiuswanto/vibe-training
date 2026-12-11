"""Builds decks/day4-s1-v3.html (18 slides). Source of truth for copy and notes: decks/day4-s1.html (v1).
Reuses v1's embedded font, three credited images, review prompt (with 4 checks) and the v2 controller."""
import re, pathlib, html
root=pathlib.Path(__file__).resolve().parents[2]
v1=(root/'decks/day4-s1.html').read_text()
v2=(root/'decks/day4-s1-v2.html').read_text()
fontblock=v2[v2.index('<!-- Copyright'):v2.index('</style>')+8]
js=v2[v2.index('<script>'):v2.index('</script>')+9].replace('Paste into OpenCode.','Paste into your AI agent.')
js=js.replace("const copy = document.querySelector('#copy-prompt');","const copies = [...document.querySelectorAll('.copy-prompt')];")
js=js.replace("const view = document.querySelector('#view-prompt');","const views = [...document.querySelectorAll('.view-prompt')];")
js=js.replace("const copyStatus = document.querySelector('.copy-status');","const copyStatuses = [...document.querySelectorAll('.copy-status')];")
js=js.replace("if (current !== slides.length - 1 || panel.open) return;","if (panel.open) return;")
js=js.replace("view.addEventListener('click', () => openPractice());","views.forEach(v => v.addEventListener('click', () => openPractice()));")
js=js.replace("copy.addEventListener('click', async () => {\n    copyStatus.textContent = '';","copies.forEach(copy => copy.addEventListener('click', async () => {\n    const copyStatus = copy.parentElement.querySelector('.copy-status'); copyStatus.textContent = '';")
js=js.replace("      openPractice(true);\n    }\n  });","      openPractice(true);\n    }\n  }));")
js=js.replace("  const copyStatus = document.querySelector('#copy-status');\n",'')
assert 'copies.forEach' in js and '}));' in js
# per-button prompt: data-prompt="<template id>" (default: practice-prompt)
js=js.replace("function openPractice(select = false) {","const textFor = (b) => document.querySelector('#' + (b.dataset.prompt || 'practice-prompt')).content.textContent;\n  function openPractice(select = false, txt = promptText) {")
js=js.replace("text.value = promptText;","text.value = txt;")
js=js.replace("views.forEach(v => v.addEventListener('click', () => openPractice()));","views.forEach(v => v.addEventListener('click', () => openPractice(false, textFor(v))));")
js=js.replace("await navigator.clipboard.writeText(promptText);","await navigator.clipboard.writeText(textFor(copy));")
js=js.replace("      openPractice(true);\n    }\n  }));","      openPractice(true, textFor(copy));\n    }\n  }));")
assert js.count('textFor(')==3, js.count('textFor(')
css=(pathlib.Path(__file__).parent/'deck.css').read_text()
imgs=re.findall(r'<img[^>]*src="(data:image/png;base64,[^"]+)"',v1)
IMG_GH,IMG_AZ,IMG_DT=imgs
import base64
IMG_BAN='data:image/jpeg;base64,'+base64.b64encode((pathlib.Path(__file__).parent/'openai-warning.jpg').read_bytes()).decode()  # case ID blacked out  # github push protection, OWASP deny-by-default, OWASP numbers and dates

P={
'eye':'<path d="M3 24C9 13 16 8 24 8s15 5 21 16c-6 11-13 16-21 16S9 35 3 24Z"/><circle cx="24" cy="24" r="6"/>',
'chat':'<path d="M6 8h36v24H20l-9 8v-8H6Z"/><path d="M15 17h18M15 24h11"/>',
'hand':'<path d="M8 25l10 10 22-24"/>',
'lock':'<rect x="9" y="21" width="30" height="21" rx="3"/><path d="M15 21v-7a9 9 0 0 1 18 0v7"/><circle cx="24" cy="31" r="2.5"/>',
'doc':'<path d="M10 4h20l9 9v31H10Z"/><path d="M30 4v9h9M16 24h18M16 31h18M16 38h10"/>',
'mag':'<circle cx="20" cy="20" r="13"/><path d="M30 30l13 13"/>',
'globe':'<circle cx="24" cy="24" r="19"/><path d="M5 24h38M24 5c-9 9-9 29 0 38M24 5c9 9 9 29 0 38"/>',
'key':'<circle cx="15" cy="24" r="9"/><path d="M24 24h19M36 24v8M42 24v6"/>',
'pencil':'<path d="M6 42l3-11L32 8l8 8-23 23Z"/><path d="M28 12l8 8"/>',
'warn':'<path d="M24 5L45 41H3Z"/><path d="M24 18v12M24 35v1"/>',
'bolt':'<path d="M27 3L9 27h14l-3 18 19-25H25Z"/>',
'user':'<circle cx="24" cy="15" r="9"/><path d="M6 44c2-11 10-15 18-15s16 4 18 15"/>',
'team':'<circle cx="16" cy="16" r="7"/><circle cx="34" cy="18" r="6"/><path d="M3 41c1-9 6-12 13-12s12 3 13 12M30 31c8-1 14 2 15 10"/>',
'x':'<path d="M10 10l28 28M38 10L10 38"/>',
'check':'<path d="M8 25l11 11 21-24"/>',
'folder':'<path d="M3 12H19L24 17H45V39H3Z M3 21H45"/>',
'flag':'<path d="M10 44V5M10 6h28l-6 9 6 9H10"/>',
'cal':'<rect x="6" y="9" width="36" height="33" rx="3"/><path d="M6 19h36M15 4v9M33 4v9"/>',
'shield':'<path d="M24 4l17 6v13c0 11-8 18-17 21C15 41 7 34 7 23V10Z"/><path d="M16 24l6 6 11-12"/>',
'branch':'<circle cx="12" cy="10" r="4"/><circle cx="12" cy="38" r="4"/><circle cx="36" cy="18" r="4"/><path d="M12 14v20M36 22c0 8-10 8-24 12"/>',
'bot':'<rect x="9" y="16" width="30" height="22" rx="5"/><path d="M24 16V8M20 8h8M17 26h.1M31 26h.1M18 33h12"/>',
'trash':'<path d="M7 12h34M18 12V6h12v6M11 12l2.5 31h21L37 12M19 20v17M29 20v17"/>',
'qmark':'<circle cx="24" cy="24" r="20"/><path d="M17 18a7 7 0 0 1 14 0c0 5-7 5-7 10M24 34v1"/>',
'eyes':'<circle cx="14" cy="24" r="9"/><circle cx="34" cy="24" r="9"/><circle cx="14" cy="24" r="3"/><circle cx="34" cy="24" r="3"/>',
'search':'<circle cx="20" cy="20" r="13"/><path d="M30 30l13 13"/>',
'scale':'<path d="M24 6v34M10 40h28M8 14h32M8 14l-5 14a5 5 0 0 0 10 0ZM40 14l-5 14a5 5 0 0 0 10 0Z"/>',
'test':'<path d="M18 4h12M20 4v14L8 40a3 3 0 0 0 3 4h26a3 3 0 0 0 3-4L28 18V4"/><path d="M13 31h22"/>',
}
def icon(n,c=''): return f'<svg class="ic {c}" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[n]}</svg>'
SPARK='<svg class="spark" viewBox="0 0 120 40" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path pathLength="1" d="M3 32 22 24 40 28 62 14 82 18 117 5"/></svg>'
def price(update=''): return f'<div class="pc ok"><small>Sample price</small><b>IDR 9,250</b>{SPARK}{update}</div>'
def err(m='Price unavailable',s='Try again later.'): return f'<div class="pc bad">{icon("warn")}<b>{m}</b>'+(f'<small>{s}</small>' if s else '')+'</div>'
def phone(inner,cls=''): return f'<div class="phone {cls}" aria-hidden="true"><i class="notch"></i><div class="screen"><div class="appbar"><em></em>Financial App</div>{inner}<div class="ghost"><s></s><s></s></div></div></div>'
def A(d): return f'data-a style="--d:{d}s"'
def tick(): return '<svg class="tick" viewBox="0 0 48 48" aria-hidden="true"><path pathLength="1" d="M8 25l11 11 21-24"/></svg>'
STEPS=['Review','Inspect','Decide','Verify']
def prog(on):
    return '<ol class="prog" aria-label="Four steps">'+''.join(f'<li class="{"on" if i==on else ("done" if i<on else "")}">{n}</li>' for i,n in enumerate(STEPS))+'</ol>'

def prog16():
    return ('<ol class="prog p16" aria-label="Steps: manual inspection is replaced by a second-agent check">'
      '<li class="done">Review</li><li class="insp">Manual inspect</li>'
      '<li class="addn">Agent check</li><li>Decide</li><li>Verify</li></ol>')
def prog5(on):
    items=[('Review','done'),('Manual inspect','struck'),('Agent check','done'),('Decide','on' if on==0 else 'done'),('Verify','on' if on==1 else '')]
    return '<ol class="prog" aria-label="Steps, with manual inspection replaced by an agent check">'+''.join(f'<li class="{c}">{n}</li>' for n,c in items)+'</ol>'
def ref(img,alt,txt): return f'<div class="ref" {A(1.8)}><img src="{img}" alt="{alt}"><span>{txt}</span></div>'

S=[]
def add(title,body,notes,mins,cls='',step=None): S.append(dict(t=title,b=body,n=notes,m=mins,c=cls,s=step))

# 1 title
add('Keep your Financial App safe before you share it.',f'''
<p class="sub" {A(.4)}>Day 4 · Session 1 · App security basics</p>
<div class="meta" {A(.9)}><span class="chipw">120 minutes</span><span class="chipw">Hands-on practice</span><span class="chipw">No coding needed</span></div>
<div class="ghosts" aria-hidden="true">{icon("warn")}{icon("key")}{icon("user")}{icon("cal")}</div>''',
'<p><strong>Welcome (1 minute)</strong></p><p>Today you will learn to check your own app for security problems before other people use it. You do not need to write code. You will ask an AI agent to look at a practice copy, and you will decide what to do with what it finds.</p>',1,'statement title-s')

# 2 hook
add('A working app can still have security holes.',f'''
<div class="s1w">
 <div class="pw" {A(.2)}><div class="works">{icon("check")}It works</div>{phone(price(),'')}</div>
 <div class="holes">
  <div class="hole" {A(.9)}>{icon("warn")}<div><b>Errors</b><small>What visitors see when it fails</small></div></div>
  <div class="hole" {A(1.4)}>{icon("key")}<div><b>Keys</b><small>Private passwords for services</small></div></div>
  <div class="hole" {A(1.9)}>{icon("user")}<div><b>Roles</b><small>Who may do what</small></div></div>
  <div class="hole" {A(2.4)}>{icon("cal")}<div><b>Dates</b><small>A report ending before it starts</small></div></div>
 </div>
</div>''',
'<p><strong>Open (3 minutes)</strong></p><p>Ask what people look for on the dashboard before a client meeting. Point to the sample price in Indonesian rupiah (IDR). The price shows what the dashboard displayed on that visit. It does not tell you who can see the data, or where the app keeps its keys. Start with the approved, sanitized Financial App practice copy. If the app, baseline or restricted tools are not ready, use the prepared case. If the app has no roles or date filter, mark that check not applicable and say why.</p>',3)

# 3 why
add('A security hole lets strangers see or use what is yours.',f'''
<div class="why">
  <div class="wc" {A(.2)}>{icon("eyes")}<b>See</b><p>A visitor reads details meant only for staff.</p></div>
  <div class="wc" {A(.7)}>{icon("key")}<b>Take</b><p>Someone finds your key and uses your paid service.</p></div>
  <div class="wc" {A(1.2)}>{icon("pencil")}<b>Change</b><p>A user edits settings they were never meant to touch.</p></div>
  <div class="wc" {A(1.7)}>{icon("bolt")}<b>Break</b><p>Bad input crashes the app in front of clients.</p></div>
</div>''',
'<p><strong>Why this matters (3 minutes)</strong></p><p>Keep it concrete and local. A hole is not a movie hacker; usually it is an ordinary mistake in a normal app. Ask the room for one thing in their own app they would not want a stranger to see, take, change or break. Do not quote statistics or name real incidents. These four outcomes map to the four checks we will learn.</p>',3)

# 4 agenda
add('Today you learn four starter checks and practise a safe review.',f'''
<div class="agenda" style="height:calc(100% - 70px)">
  <div class="ag" {A(.2)}><span class="n">Part 1</span><b>Learn four checks</b><ul class="four4"><li><b>Errors</b> what visitors see</li><li><b>Keys</b> private passwords</li><li><b>Roles</b> who may do what</li><li><b>Dates</b> input the app can’t use</li></ul></div>
  <div class="ag" {A(.7)}><span class="n">Part 2</span><b>Review with the agent</b><p>Read-only, on a practice copy.</p></div>
  <div class="ag hl" {A(1.2)}><span class="n">Part 3</span><b>Practise on your own app</b><p>On your own, or with your team.</p></div>
  <div class="ag" {A(1.7)}><span class="n">Wrap-up</span><b>Write down what you found</b><p>One decision, backed by evidence.</p></div>
</div>
<div class="below"><div class="gloss" {A(2.2)}><span>Security has many more checks. These four are a safe place to start.</span></div></div>''',
'<p><strong>Agenda (2 minutes)</strong></p><p>Be clear that security has many more checks than these four (for example software versions and hosting settings); these are a starting set. Say the promise: by the end each learner can run a careful review, explain one decision with evidence, and say what they could not check. Part 1 covers slides 8 to 12, Part 2 covers slides 13 to 20, practice is slide 21 (individuals and teams both follow the same steps) and the wrap-up is slide 22, where you write a short review record. Waiting or saying no is a valid result today.</p>',2)

# 5 map
add('Every review follows four steps: Review, Inspect, Decide, Verify.',f'''
<div class="map4">
  <div class="f3">
    <div class="st" {A(.2)}><div class="circ">{icon("search")}</div><b>Review</b><small>Agent lists concerns</small></div>
    <div class="arr" {A(.5)}></div>
    <div class="st" {A(.7)}><div class="circ">{icon("doc")}</div><b>Inspect</b><small>Check the evidence</small></div>
    <div class="arr" {A(1.0)}></div>
    <div class="st" {A(1.2)}><div class="circ">{icon("scale")}</div><b>Decide</b><small>You choose what to fix</small></div>
    <div class="arr" {A(1.5)}></div>
    <div class="st" {A(1.7)}><div class="circ hi">{icon("test")}</div><b>Verify</b><small>Check the fix and normal use</small></div>
  </div>
  <div class="gloss" {A(2.2)}><span><em>Agent</em> = an AI helper that can read your files and suggest changes.</span></div>
</div>''',
'<p><strong>The four steps (3 minutes)</strong></p><p>Point to the four steps: ask the agent to review a practice copy, inspect one finding, decide whether to approve one small fix, then verify what still works. A progress strip at the top of later slides shows where we are. We will follow one made-up example all session: what a visitor sees when a price fails to load. Define agent in one sentence; it is not a person and it does not know your live app.</p>',3)

# 6 agent processing
FILES=[("doc","app/db.py"),("doc","practice_price.py"),("doc","config.py"),("doc","routes/settings.py"),("doc","reports.py"),("doc",".gitignore"),("doc","requirements.txt")]
def frow(n,d):
    e=d+.8
    return f'<li class="fr2" {A(d)}>{icon("doc")}<span class="cmd">{n}</span><i class="sp" style="--e:{e}s"></i><span class="okk" style="--e:{e}s">{icon("check")}</span></li>'
add('Ask the agent to review the app, and it works through your files.',f'''
<div class="pic" style="--below:76px">
<div class="agw">
  <div class="chatcol">
    <div class="ubub" {A(.2)}><span class="lab">Watch only · read-only practice copy</span><span class="typing" style="--n:60">Review this practice copy. Read only; no edits.</span></div>
    <div class="skill" {A(2.4)}>{icon("bolt")}<span><b>Skill loaded</b><small>security-review</small></span></div>
    <ul class="stp">
      <li {A(3.0)}><i class="sp" style="--e:5s"></i><span class="okk" style="--e:5s">{icon("check")}</span>Reading the files</li>
      <li {A(5.0)}><i class="sp" style="--e:8.4s"></i><span class="okk" style="--e:8.4s">{icon("check")}</span>Checking errors, keys, roles and dates</li>
      <li {A(8.4)}><i class="sp" style="--e:9.6s"></i><span class="okk" style="--e:9.6s">{icon("check")}</span>Writing the findings list</li>
    </ul>
  </div>
  <div class="filecol" {A(2.8)}>
    <span class="kicker">Sample files</span>
    <ul class="fl2">{''.join(frow(n,3.2+k*.75) for k,(ic,n) in enumerate(FILES))}</ul>
    <div class="pbar"><i style="--s:3.0s"></i></div>
  </div>
</div></div>
<div class="below"><div class="gloss" {A(1.0)}><span><em>Skill</em> = a saved set of instructions the agent follows. It can take a few minutes.</span></div></div>''',
'<p><strong>Watch the agent work (2 minutes)</strong></p><p>This is a preview to watch, not a prompt to run now. Set and test the tool permissions on slide 14 before trying it. Then say what you saw: the learner asks for a security review in plain words, the agent loads a skill (a saved set of instructions for this kind of job), reads the files one by one, checks the four areas, and writes a findings list. Real tools differ in how this looks and how long it takes, from seconds to several minutes. Nothing was changed: this is a read-only review of a practice copy. The file names are made up. Press next to see what it comes back with.</p>',2,step=0)

# 7 findings list
def fnd(chk,ic,txt,loc,d,sev):
    return f'<li class="fd" {A(d)}><span class="ck2 {chk.lower()}">{icon(ic)}{chk}</span><span class="ft">{txt}</span><span class="fs {sev.lower()}">{sev}</span><span class="fl cmd">{loc}</span></li>'
add('The agent comes back with a list of findings.',f'''
<div class="pic" style="--below:76px">
<ul class="fds">
  {fnd("Errors","warn","Price errors show internal details","practice_price.py:18",.3,"High")}
  {fnd("Keys","key","A service key is written in the code","config.py:4",.7,"High")}
  {fnd("Keys","key",".env is not in .gitignore",".gitignore",1.1,"High")}
  {fnd("Roles","user","Settings page doesn’t check the role","settings.py:22",1.5,"Medium")}
  {fnd("Dates","cal","An end before the start is accepted","reports.py:41",1.9,"Medium")}
  {fnd("Other","bolt","Library version needs checking","requirements.txt",2.3,"Low")}
</ul></div>
<div class="below"><div class="gloss"><span>Example claims, not yet checked.</span></div></div>''',
'<p><strong>The findings list (2 minutes)</strong></p><p>This is what a review hands back: a list, not a verdict. Each row says which check it belongs to, what the agent thinks is wrong, how serious it thinks it is, and where to look. Point out three things. First, these are the agent’s claims; we have not checked any of them yet, and that is the Inspect step. Second, the list has a row that fits none of our four checks (an out-of-date library): security has more checks than we learn today. Third, the severity is the agent’s guess and the owner decides what matters. The list is made up. Now we go through what four of these rows mean and why each one is a problem, starting with the error message.</p>',2,step=0)

# 6 errors
add('An error message can show visitors details meant for staff.',f'''
<div class="pair">
  <div class="side" {A(.2)}>
    {phone(err('Error 500',''),'')}
    <div class="tx"><div class="leakbox2" {A(1.0)}><strong>Also visible to visitors</strong><span>Price unavailable<br>(internal source: [redacted])</span></div>
    <div class="badge no" {A(1.6)}>{icon("x")}Leaks details</div></div>
  </div>
  <div class="side" {A(.5)}>
    {phone(err(),'')}
    <div class="tx"><div class="res2" {A(1.4)}>{tick()}“Price unavailable. Try again later.”</div>
    <div class="badge yes" {A(2.0)}>{icon("check")}Enough for a visitor</div></div>
  </div>
</div>''',
'<p><strong>Check 1 · Errors (5 minutes)</strong></p><p>Imagine opening the dashboard before a meeting and the price will not load. Read the right screen aloud. That is enough for a visitor. Details about what failed can help staff investigate but should not go to the visitor. AI-written code often prints the raw error on screen because that helps while building, so this is worth asking about on every AI-built app. The question to bring to the agent: does the app send technical details to the browser instead? We are not claiming this happens in anyone’s app. We will return to this same example when we inspect a finding on slide 16.</p>',5,step=0)

# 7 keys
add('Secret service keys belong in server settings, not in your code.',f'''
<div class="pic">
<div class="s3w">
  <div class="code cmd" {A(.2)}><span class="lab">Your code</span><span class="no3">{icon("x")}</span>
    <div>price = get_price()</div><div><span class="k">API_KEY = "FAKE-KEY"</span></div><div>show(price)</div></div>
  <div class="mv" {A(.8)} aria-hidden="true">{icon("key")}</div>
  <div class="code cmd env" {A(.6)}><span class="lab">.env (server settings)</span><span class="lk">{icon("lock")}</span><span class="no3 g">{icon("check")}</span>
    <div># server-side only</div><div><span class="k">APP_API_KEY=FAKE-KEY</span></div></div>
</div>
</div>
<div class="below"><div class="gloss" {A(1.4)}><span><em>Key</em> = a password that lets your app use a paid or private service.</span></div>{ref(IMG_GH,"GitHub’s sample warning identifies a secret on line 13 without showing its value.","GitHub Docs · CC BY 4.0 · cropped")}</div>''',
'<p><strong>Check 2 · Keys (5 minutes)</strong></p><p>If the app has a private key for a price service, treat that key like a password. The server, the computer that handles the app’s requests, reads it from approved settings, often a file called .env. Browser code goes to visitors. Chat and shared code history are not private places for keys either. Use a fake key on screen; never show a real one. Ask the agent for the file and variable name only; APP_API_KEY is a made-up name. If you find a real exposed key, stop sharing it and follow the owner’s process to disable or replace it. Deleting it from a file does not disable it.</p><p>Visual source: <a href="https://github.com/github/docs/blob/bbd2f5d39be41976e7856a3a233dda2c12523265/assets/images/help/security/push-protection-example.png">GitHub Docs push-protection example</a> (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>), cropped to the warning. It shows how a finding can identify a location without revealing a credential. It is not evidence about this app and does not require using GitHub or a scanner.</p>',5,step=0)

# 8 env git
add('Keep your .env file out of Git, or everyone with the repo sees your keys.',f'''
<div class="s4w" style="height:calc(100% - 66px)">
  <div class="lane" {A(.2)}>
    <h3>No ignore rule<small>.env can be added</small></h3>
    <div class="track4"><span class="env4 cmd">.env</span>
      <div class="repo" style="left:46%">{icon("branch")}Git repo</div>
      <div class="res4" {A(1.2)}>{icon("eyes")}Repo readers could see keys</div></div>
  </div>
  <div class="lane safe" {A(.8)}>
    <h3>Rule in <span class="cmd gi">.gitignore</span><small>.env stays out if untracked</small></h3>
    <div class="track4"><span class="env4 cmd">.env</span><div class="shield">{icon("shield")}</div>
      <div class="repo">{icon("branch")}Git repo</div>
      <div class="res4" {A(1.8)}>{icon("lock")}Not added to Git</div></div>
  </div>
</div>
<div class="below"><div class="gloss" {A(2.3)}><span><code>.gitignore</code> skips untracked files. It doesn’t erase old commits.</span></div></div>''',
'<p><strong>Check 2, continued · Keys and Git (3 minutes)</strong></p><p>Git is the shared copy of your code. Anything committed there can be seen by everyone who gets the repo, and it stays in the history even after you delete the file. Add .env to .gitignore before tracking it. An ignore rule does not stop Git from tracking an already tracked file or remove it from history. If a real key was exposed, replace or revoke it through the owner’s process. Ask the room who has ever seen a key pasted into chat or code. Do not paste a local settings file into the agent just because the code-sharing tool ignores it.</p>',3,step=0)

# 9 roles
add('Signing in doesn’t give someone permission to change settings.',f'''
<div class="pic">
<div class="s5w" style="height:100%">
 <div class="role" {A(.2)}><div class="rh"><div class="av">{icon("user")}</div><div><b>Sari</b><small>Viewer · signed in</small></div></div>
  <div class="pr" {A(.6)}>See prices<span class="st5">{icon("check")}</span></div>
  <div class="pr" {A(.9)}>Edit own watchlist<span class="st5">{icon("check")}</span></div>
  <div class="pr" {A(1.2)}>Change settings<span class="st5 n">{icon("x")}</span></div></div>
 <div class="role adm" {A(.5)}><div class="rh"><div class="av">{icon("team")}</div><div><b>Budi</b><small>Admin · signed in</small></div></div>
  <div class="pr" {A(.8)}>See prices<span class="st5">{icon("check")}</span></div>
  <div class="pr" {A(1.1)}>Edit own watchlist<span class="st5">{icon("check")}</span></div>
  <div class="pr" {A(1.4)}>Change settings<span class="st5">{icon("check")}</span></div></div>
</div></div>
<div class="below"><div class="gloss" {A(1.8)}><span><em>Login</em> = who are you? <em>Permission</em> = what may you do?</span></div>{ref(IMG_AZ,"OWASP, Deny by Default: For security purposes an application should be configured to deny access by default.","OWASP · CC BY-SA 4.0 · excerpt")}</div>''',
'<p><strong>Check 3 · Roles (5 minutes)</strong></p><p>A sign-in check asks who you are. A permission check asks whether you are allowed to do something. Read the viewer column: a signed-in viewer can still be refused when they try to change settings. Hiding the settings button helps the interface, but the server still has to decide whether to allow the change. The OWASP excerpt says to refuse access unless it is allowed. Ask the agent to point out both server checks. If your app only shows public prices and has no accounts, name what should be public and mark the other checks not applicable with a reason.</p><p>Visual source: <a href="https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#deny-by-default">OWASP Authorization Cheat Sheet, “Deny by Default”</a> (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>). The image enlarges and crops the live heading and last sentence of its first paragraph; it states the design rule, not a finding about this app.</p>',5,step=0)

# 10 dates
add('The server should reject dates the app can’t use.',f'''
<div class="pic">
<div class="s6w" style="height:100%">
  <div class="form6" {A(.2)}>
    <div class="fl">{icon("cal")}<small>Start</small><b>20 June</b></div>
    <div class="fl bad">{icon("cal")}<small>End</small><b>10 June</b></div></div>
  <div class="arr m" {A(.7)}></div>
  <div class="gate" {A(.9)}>{icon("shield")}Server checks</div>
  <div class="arr m" {A(1.4)}></div>
  <div class="out6">
    <div class="o r" {A(1.7)}>{icon("x")}Rejected: end is before start</div>
    <div class="o g" {A(2.4)}>{icon("check")}Ask for new dates</div></div>
</div></div>
<div class="below"><div class="gloss" {A(2.8)}><span><em>Server</em> = the computer that handles the app’s requests. It checks input even if the browser already did.</span></div>{ref(IMG_DT,"Input: numbers and dates. Rules to enforce: expected type, accepted format, and minimum and maximum values.","OWASP · CC BY-SA 4.0 · cropped")}</div>''',
'<p><strong>Check 4 · Dates (5 minutes)</strong></p><p>Imagine choosing June 20 as the start date and June 10 as the end date. The browser can warn you, but the server must also check the dates before it looks up prices. Follow this rejected request. The user should see a helpful message, such as ‘Choose an end date on or after the start date.’ Ask the agent to point to the server’s rule and what the user sees when it rejects the dates. If your app has no date range, pick a field it actually reads and ask what kind of value it accepts, what limits apply, and what happens if the value is wrong. Ask the agent which guide section supports its advice, by name and section, and mark it unverified if you cannot check it.</p><p>Point out the “Numbers and dates” row from the official <a href="https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html#input-validation-strategies">OWASP Input Validation Cheat Sheet</a>, by the OWASP Cheat Sheet Series Team (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, retrieved 2026-12-06; table limited to one row and cropped). The rule about which date comes first comes from this app example. For deeper reading: the <a href="https://owasp.org/www-project-application-security-verification-standard/">Application Security Verification Standard</a>.</p>',5,step=0)

# 11 read-only
# ban warning: why the review stays read-only
add('Attacking an app with an AI agent can get your account banned.',f'''
<div class="ban" style="height:calc(100% - 20px)">
  <figure class="mailshot" {A(.2)}><img src="{IMG_BAN}" alt="OpenAI email titled Deactivation Warning: activity in Codex is not permitted under its policies for Cyber Abuse"></figure>
  <div class="banrows">
    <div class="vd ok" {A(1.0)}>{icon("check")}<div>Today<small>Read-only review of a practice copy</small></div></div>
    <div class="vd no" {A(1.5)}>{icon("x")}<div>Not with an agent<small>Scans, attacks or probes on any site</small></div></div>
  </div>
</div>''',
'<p><strong>Why we stay read-only (2 minutes)</strong></p><p>This is a screenshot of a real warning email from OpenAI, cropped, with the case ID blacked out. It says activity in Codex broke its policies for “Cyber Abuse” and that the account could be deactivated. The email does not say exactly which activity triggered it, so do not guess in class. The point: AI providers watch for hacking-style use. Asking an agent to scan, attack or probe a site, a penetration test, can look like abuse, even on your own app, and can cost you the account.</p><p>That is why today the agent only reads files in a practice copy. Real penetration testing needs written permission from the system owner and is done by approved testers with their own tools, not by your coding agent. Policies differ between providers and change over time; check the terms of the tool you use.</p>',2,step=0)

add('A read-only review lets the agent look without changing anything.',f'''
<div class="fence-row" style="height:calc(100% - 60px)">
  <div class="fence" {A(.2)}>
    <span class="flabel">Approved practice copy</span>
    <div class="docs">{icon("doc","d1")}{icon("doc","d2")}{icon("doc","d3")}</div>
    <div class="scan" aria-hidden="true">{icon("mag")}</div>
    <span class="chip">Sample data only</span>
  </div>
  <div class="wall" {A(.9)}><i></i><span>Read only</span></div>
  <div class="outside" {A(1.2)}>
    <span class="flabel gray">Blocked</span>
    <ul>
      <li {A(1.4)}>{icon("pencil")}Edits{icon("lock","lk")}</li>
      <li {A(1.7)}>{icon("globe")}Live systems and network{icon("lock","lk")}</li>
      <li {A(2.0)}>{icon("key")}Real keys and customer data{icon("lock","lk")}</li>
    </ul>
  </div>
</div>
<div class="below"><div class="gloss" {A(2.4)}><span>The prompt asks. Tool permissions block edits and restrict access.</span></div></div>''',
'<p><strong>Agree on scope (5 minutes)</strong></p><p>Before class, prepare a separate local copy with only approved files and sample data. Do not include real passwords, keys or customer data. In the chosen agent tool, allow file reading only in that copy; disable edits, unrestricted commands and network access for the review. A read-only folder alone does not stop the agent from reading other files or going online.</p><p>On a disposable sample file, check that the agent can read it but the tool denies a write. Check that it cannot open a harmless file outside the copy and that shell and network tools are unavailable. The prompt is an instruction, not a permission setting. If you cannot demonstrate those limits, use slide 16 as the main activity; do not run the agent on the app. Show learners which path they will use. The prompt on the next slide covers the four checks you just learned.</p>',5,step=0)

# 12 prompt (real prompt text kept in the dialog; shown here as 3 blocks)
add('A review prompt should ask for evidence and leave fixes for later.',f'''
<div class="pic" style="--below:90px">
<div class="evid">
  <div class="evrow"><div class="cc" {A(.2)}><span class="lab">1 · What it may do</span>Review approved files in this practice copy. <span class="hi">Sample data only. No edits, no network.</span></div></div>
  <div class="evrow"><div class="cc" {A(.8)}><span class="lab">2 · What to check</span><span class="hi">Anything that could put the app or its data at risk.</span> Say what you checked and what you skipped.</div></div>
  <div class="evrow"><div class="cc" {A(1.4)}><span class="lab">3 · What to give back</span>File and line, short quote with secrets removed, who is affected. <span class="hi">Wait for my approval.</span></div></div>
</div></div>
<div class="below"><div class="practice-actions" style="margin:0"><button type="button" class="copy-prompt">Copy review prompt</button> <button type="button" class="view-prompt">View prompt</button> <span class="copy-status" role="status"></span></div></div>''',
'<p><strong>Model the review request (7 minutes)</strong></p><p>Use this prompt only after you have limited the agent to approved files and blocked edits. Point to the first block for what it may do, the middle for what to check, and the last for what to give back. The middle block is deliberately general: the agent decides which areas to look at, and the four checks from today are examples of what it may find. Ask it to say what it checked and what it skipped. If the app does not have accounts, explain why sign-in may not apply. If the live settings were not visible, that check is ‘unverified,’ not passed. The last line keeps the decision with you. For the prepared path, read the prompt together without running it, then move to the next slide. The full prompt is behind View prompt and Copy review prompt.</p>',7,step=0)

# 13 evidence
add('The evidence supports a local finding, not a claim about the live app.',f'''
<div class="evid" style="height:calc(100% - 70px)">
  <div class="evrow">
    <div class="cc cmd" {A(.2)}><span class="lab">Fictional file · practice_price.py</span>Line 18 · send: <span class="hi">“Price unavailable (internal source: [redacted])”</span></div>
    <div class="arr" {A(.7)}></div>
    <div class="cc cmd" {A(.9)}><span class="lab">Local response</span><span class="hi">“Price unavailable (internal source: [redacted])”</span></div>
  </div>
  <div class="verdicts">
    <div class="vd ok" {A(1.5)}>{icon("check")}<div>Practice copy: supported<small>The file and the response match.</small></div></div>
    <div class="vd no" {A(2.1)}>{icon("globe")}<div>Released site: unchecked<small>We have not checked the released site.</small></div></div>
  </div>
</div>
<div class="below"><div class="gloss" {A(2.6)}><span><a href="../handouts/day4-s1-worked-case.html#evidence">Open the worked case</a> and record the difference.</span></div></div>''',
'<p><strong>Inspect · decide what the evidence proves (10 minutes)</strong></p><p>We are at Inspect. Return to the price that would not load. The fictional file and the prepared local response show the same staff-only label. Give everyone a minute to find the matching words and name what they support. Ask whether that proves the public site shows the label. It does not: we have not checked the released version or live settings. Open the handout and record that distinction.</p><p>With a real finding, ask the agent to quote the safe lines and explain, in plain words, what the app sends to the visitor. Open the cited file and see if the quote is there. A matching quote shows the lines exist; it does not prove the whole conclusion. If you cannot tell whether the details go to visitors or only to staff, ask what else would confirm it or take it to the owner. For the prepared case, model a decision: document the local finding, propose a narrower message, and defer the edit and any claim about the live app.</p>',10,step=1)

# 14b cross-check
add('Instead of checking by hand, a second agent re-checks every finding.',f'''
<div class="pic" style="--below:76px">
<div class="xw">
  <div class="xstrip">
    <div class="xc" {A(.2)}><b>Review</b></div><span class="xa" {A(.4)}></span>
    <div class="xc xhandoff">
      <div class="xmanual"><b>Inspect by hand</b><i class="xx"></i></div>
      <div class="xagent">{icon("bot")}<b>Inspect with a second agent</b></div>
    </div><span class="xa" {A(.6)}></span>
    <div class="xc" {A(.8)}><b>Decide</b></div><span class="xa" {A(1.0)}></span>
    <div class="xc" {A(1.2)}><b>Verify</b></div>
  </div>
  <div class="xlow">
    <ul class="xrs">
      <li class="xr" {A(3.5)}><span class="xt">Errors show internal details</span><span class="xv ok" style="--d:3.9s">{icon("check")}Confirmed</span></li>
      <li class="xr" {A(3.9)}><span class="xt">Settings page skips role check</span><span class="xv no" style="--d:4.3s">{icon("x")}False alarm</span></li>
      <li class="xr" {A(4.3)}><span class="xt">End date before start accepted</span><span class="xv qq" style="--d:4.7s">{icon("eye")}Needs a person</span></li>
    </ul>
  </div>
</div></div>
<div class="below"><div class="gloss" {A(5.0)}><span>Same read-only limits. The second agent gathers evidence; <em>you judge it.</em></span></div></div>''',
'<p><strong>The new way to inspect (3 minutes)</strong></p><p>Say it out loud: the last slide showed the old way, where a person opens every file and checks every claim by hand. Now watch the animation: “Inspect by hand” gets crossed out. The inspection step stays: the second agent checks the findings against approved files under the same read-only limits. You judge what the evidence supports. It sorts them into confirmed, false alarm, or needs a person. The slide shows only three examples; the key and library claims are not assessed in this demo. That is how we use agents to do the checking work, so people spend their time on judgment.</p><p>Be honest about the limits. A second agent can also be wrong, and it can agree with the first one for the wrong reason, so it reduces the manual checking but does not replace your decision. Ask it to quote the file and line for every confirmed finding, use a different model for the checker if you can, and keep Decide for yourself. Anything marked needs a person goes to you or the owner. The rows are made up. If your tool cannot start a second agent, open a fresh chat and paste in the findings list.</p>',3)

# 14 decide
add('Approve a fix only when the evidence shows what needs to change.',f'''
<div class="dec">
  <div class="q14" {A(.2)}>Does the evidence support the concern?</div>
  <div class="br">
    <div class="bcol" {A(.8)}>
      <div class="bx y">{icon("check")}<div><small>Yes</small>Approve one small fix.</div></div>
      <div class="exc" {A(1.6)}><span class="ext">Example</span><b>Errors show internal details</b><span class="cmd">Agent check: confirmed · line 18</span><span class="exo ok">{icon("check")}Change only the visitor’s message</span></div>
    </div>
    <div class="bcol" {A(1.2)}>
      <div class="bx n">{icon("qmark")}<div><small>Not yet</small>Wait and ask what is missing.</div></div>
      <div class="exc ask" {A(2.4)}><span class="ext">Example · the agent asks you</span><b>End date before start accepted</b><span class="aq">Who sees this problem?</span><span class="opts"><span class="op">Visitors</span><span class="op">Only staff</span><span class="op">Not sure</span></span></div>
    </div>
  </div>
  <p class="dec-no" {A(3.1)}>False alarm? No fix.</p>
</div>''',
'<p><strong>Decide whether to act (4 minutes)</strong></p><p>Read the question, then use the two examples, which come from the findings list. Left: the error-message finding was confirmed by the second agent, with a file and line. If the evidence shows visitors get technical details, a narrower message may be enough, so approve one small change. Right: the date finding came back as needs a person. Not yet means the agent asks you a question, like an ask-the-user prompt, here: who sees this problem? Answer it, pick not sure, or pass it to the app owner. Until you can, you have no reason to edit. Approve one small, low-risk change only if it fits this session. Waiting is a valid result. The findings are made up.</p>',4,step=2)

# 15 bounded fix
add('Tell the agent what it may change and what must stay the same.',f'''
<div class="pic" style="--below:20px">
<div class="diff">
  <div class="askc" {A(.2)}>
    <div class="ah"><span class="ext2">{icon("bot")}The agent asks you</span><b>Allow this edit?</b></div>
    <div class="dl m" {A(.8)}><span class="sg">−</span>Before: technical error details</div>
    <div class="dl p" {A(1.4)}><span class="sg">+</span>After: “Price unavailable. Try again later.”</div>
    <div class="keeps" {A(2.1)}>{icon("lock")}<span class="kp">Status code (the result number)</span><span class="kp">Normal price reply</span><span class="kp">Other people’s changes</span></div>
    <div class="opts2" {A(2.8)}><span class="op2 yes">Yes, this edit only</span><span class="op2">No</span><span class="op2">Ask me something first</span></div>
    <p class="yn" {A(3.4)}><span class="yb">YOLO Mode</span>Skips edit approval. Keep it off for this exercise.</p>
  </div>
</div></div>''',
'<p><strong>Approve a bounded fix (5 minutes)</strong></p><p>Before any edit, the agent should stop and ask, like an ask-the-user prompt. Read the card: it names the exact change, what stays untouched, and gives you choices. Yes approves this edit only. No is always allowed. Ask me something first is for when you are unsure. YOLO Mode bypasses edit approval. Keep it off for this exercise. Before any edit, note what is already changed so you can preserve it. For the made-up price error, tell the agent: ‘Change only the message sent when the price is not available. Keep the status code, the number that describes the result, and the normal price reply the same. Show me what changed.’ Only approve that if your code shows the same issue. Pause if it also upgrades software, rewrites other files, or changes the normal reply. Know how to undo just this edit, without losing someone else’s changes.</p>',5,step=2)

# 16 verify
add('A fix should solve the problem without breaking the dashboard.',f'''
<div class="row9" style="height:calc(100% - 70px)">
  <div class="col" {A(.2)}>
    <span class="kicker">When a price fails</span>
    {phone(err(),'md')}
    <div class="res" {A(1.1)}>{tick()}Plain message, no internal details</div>
  </div>
  <div class="col" {A(.6)}>
    <span class="kicker">When a price loads</span>
    {phone(price('<small>Updated 10:15</small>'),'md')}
    <div class="res" {A(1.9)}>{tick()}Price and last update still show</div>
  </div>
</div>
<div class="below"><div class="gloss" {A(2.6)}><span>Use an existing local test. No test? Mark “not run.”</span></div></div>''',
'<p><strong>Verify · check the behavior (6 minutes)</strong></p><p>Before the edit, open the practice dashboard with sample data and write down what you see. After the edit, check that the delayed price in IDR and its last update still appear. The sample dashboard shows what to look for, not an actual test result. Only use an existing local test or sample that already simulates an unavailable price. Check that it gives the plain message and still uses the expected status code. Do not break a live service to test this. Mark each check ‘passed,’ ‘failed,’ or ‘not run.’ If something fails, stop and inspect or undo only the approved edit. Now try this sequence on your own app, alone or with your team.</p>',6,step=3)

# 17 practice
# gap-hunt prompt: get the practice repo and run the read-only review
add('Clone the practice app, then ask the agent to find its gaps.',f'''
<div class="pic" style="--below:90px">
<div class="evid">
  <div class="evrow"><div class="cc" {A(.2)}><span class="lab">1 · Get the app</span><span class="hi">github.com/ChandraLiuswanto/financial-app-security-practice</span></div></div>
  <div class="evrow"><div class="cc" {A(.8)}><span class="lab">2 · Lock the agent</span>Read files only. No edits, no commands, no network.</div></div>
  <div class="evrow"><div class="cc" {A(1.4)}><span class="lab">3 · Paste the prompt, then read the list</span>Each gap: file, line, short quote, <span class="hi">who is affected</span>, one fix.</div></div>
</div></div>
<div class="below"><div class="practice-actions" style="margin:0"><button type="button" class="copy-prompt" data-prompt="gap-prompt">Copy gap-hunt prompt</button> <button type="button" class="view-prompt" data-prompt="gap-prompt">View prompt</button> <span class="copy-status" role="status"></span></div><div class="repo2" {A(2.0)}>{icon("folder")}<a href="https://github.com/ChandraLiuswanto/financial-app-security-practice">Open the practice repo</a></div></div>''',
'<p><strong>Gap hunt and practice (40 minutes)</strong></p><p>This slide starts the practice. The practice app is a small made-up Financial App with sample prices, two users (sari is a viewer, budi is an admin, password practice) and a few security gaps planted on purpose. All keys and data in it are fake. Learners clone or download the repo, open the folder in their agent tool and set it to read files only: no edits, no shell commands, no network. Then they paste the prompt. The same prompt is in REVIEW_PROMPT.md in the repo, so nobody depends on the clipboard.</p><p>Read the prompt aloud once. It tells the agent what to read, what it must not do, what to look for (error messages, keys, sign-in versus permission, input checks such as dates, and who can see or change which data) and what to give back for each gap. It ends by stopping before any change. Do not tell the room how many gaps there are or where they are; the answer key stays with the facilitator. If a tool cannot be locked to read-only before class, use the worked case on slide 16 instead of running the agent.</p><p><strong>Guided activity (37 minutes)</strong> Stay on this slide while pairs work. The goal is to explain one decision with evidence, even if nobody changes a file.</p><ol><li><strong>7 min · Review.</strong> The agent reads the practice repo with the gap-hunt prompt and returns a findings list. Individuals keep to the read-only limits themselves. In a team, one person runs it and another watches the limits and declines anything outside them. If there is no usable findings list by minute 7, switch to slide 16.</li><li><strong>9 min · Agent check.</strong> Start a fresh agent or chat, paste in the findings list and ask: ‘Double-check these findings.’ Ask it to re-open each file, quote the line, and sort every finding into Confirmed, False alarm or Needs a person. Read the second agent’s evidence and decide what it supports. Anything marked Needs a person goes to you or the app owner. On the prepared path, compare the fictional line and local response, then write the claim they support and one thing they cannot establish.</li><li><strong>9 min · Decide.</strong> Record what the practice dashboard does before any edit. Approve only one supported, small change. Keep the review read-only; if you approve a fix, use a separate editing step limited to the practice copy. If you are using the prepared example or cannot verify safely, describe the proposed edit without making it. Record your decision.</li><li><strong>8 min · Verify.</strong> If you made an edit, check that the price and last update still appear. Use only an existing local test for the changed behavior. If there was no edit, record the practice dashboard baseline if you have one. Describe both checks you would run after an edit and mark them ‘not run’; do not report imagined results.</li><li><strong>4 min · Share and answer questions.</strong> Have one person or team report their decision, one piece of evidence or a question still open, and what they verified. Do not share secrets or customer data.</li></ol>',40,'practice',step=0)

# 18 record
add('The review record tells the owner what still needs checking.',f'''
<div class="rec">
  <div class="note">
    <div class="nh">{icon("flag")}<span>Example review record</span></div>
    <div class="nr" {A(.3)}><small>Scope</small><b class="type" style="--n:22">Practice copy, sample data</b></div>
    <div class="nr" {A(1.1)}><small>Evidence</small><b class="type" style="--n:20">Price error · practice_price.py:18</b></div>
    <div class="nr" {A(1.9)}><small>Decision</small><b class="type" style="--n:19">Change only the visitor message</b></div>
    <div class="nr" {A(2.7)}><small>Tests</small><b class="type" style="--n:23">Sample error and price checks passed</b></div>
    <div class="nr" {A(3.5)}><small>Open items</small><b class="type" style="--n:24">Released site not checked</b></div>
  </div>
  <div class="side2">
    <p>A finished review is not release approval.</p>
    <a class="nextl" href="day4-s2.html">Next: VPS Deployment ↗</a>
  </div>
</div>''',
'<p><strong>Check understanding and close (5 minutes)</strong></p><p>Point to the record on the slide. Ask each person or team to show a finding with file and line evidence, a concern they could not check and the missing evidence, or a reason they chose not to make a fix. Ask what their dashboard showed when they checked normal use. Save the review limits, findings, decisions and test results for the app owner. Bring this record into Session 2. Ask the release owner what evidence they need for the exact candidate; a local result cannot clear an unknown live setting. A local review does not prove the live app is safe or that you found every problem, and four checks are only a start. Take one final question if there is time.</p>',5,'practice-end')

for d in S:
    for t,m in [('A working app can still',2),('A security hole lets',2),('Today you learn',1),('Every review follows',2),('The evidence supports',8),('Approve a fix only',4)]:
        if d['t'].startswith(t): d['m']=m
# clock times in notes: cumulative
tot=0
for d in S:
    a=tot; tot+=d['m']
    d['clock']=f'{a//60:02d}:{a%60:02d}–{tot//60:02d}:{tot%60:02d}'
assert tot==120,tot

PROMPT='''Review approved files in this local Financial App practice copy. Use sample data only. Don’t edit files, install tools, browse online, run security probes, contact live systems, or open or quote real secrets or customer data.

Check the app for security problems of any kind: anything that could expose private data or keys, let someone do more than they should, or break on bad input. Say which areas you looked at and why, and explain any area that doesn’t apply. Give key names only, never values.

For each finding, give the file and line numbers, quote only safe lines, explain them in plain words, and say who could be affected and how. Suggest one small fix. Separate confirmed findings from concerns you couldn’t verify. List what you couldn’t check. Wait for separate approval before changing anything.'''

GAP_PROMPT='Review this practice Financial App for security problems. Read only.\n\n1. Read README.md first, then every file in financial_app/, data/ and tests/, plus .env, .env.example and .gitignore.\n2. Do not edit files, install anything, run the app, or send requests to it or to any website. Only read.\n3. Look for anything that could put the app or its data at risk: what error messages show visitors, where keys and secrets are kept, the difference between being signed in and being allowed to do something, how the server checks user input such as dates, and who can see or change which data.\n4. For each finding, give: the area, the file and line number, a short quote with any key values removed, who could be affected and how, and one small fix.\n5. Mark each finding "confirmed" (the lines show it) or "needs a person" (you could not be sure from the files alone).\n6. Also list what you checked and found fine, and anything you could not check.\n\nStop after the list. Do not change anything until I approve one specific fix.'

sec=[]
for i,d in enumerate(S,1):
    pg=prog(d['s']) if d['s'] is not None else ''
    if d['t'].startswith('Instead of checking'): pg=prog16()
    elif d['s'] in (2,3): pg=prog5(d['s']-2)
    sec.append(f'''<section class="slide {d['c']}" id="slide-{i}" aria-labelledby="title-{i}">
  <header>DAY 04 / SESSION 01</header>{pg}
  <h1 id="title-{i}">{d['t']}</h1>
  <div class="content">{d['b']}</div>
  <footer>APP SECURITY / {i:02d}</footer>
  <template class="speaker-notes" data-minutes="{d['m']}"><p><strong>{d['clock']}</strong></p>{d['n']}</template>
</section>''')
out=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Day 4 · Session 1 — Keep your Financial App safe (v3)</title>
{fontblock}
<style>
{css}
</style>
</head>
<body>
<nav class="deck-controls" aria-label="Presentation controls">
  <button type="button" id="prev" aria-label="Previous slide">←</button>
  <button type="button" id="next" aria-label="Next slide">→</button>
  <button type="button" id="notes" aria-keyshortcuts="N">Notes</button>
  <button type="button" id="help" aria-keyshortcuts="?" aria-label="Keyboard shortcuts">?</button>
</nav>
<div class="deck-viewport"><main class="deck-stage" aria-label="Day 4, Session 1: Keep your Financial App safe">
{chr(10).join(sec)}
</main></div>
<div id="slide-status" class="sr-only" role="status"></div>
<dialog id="panel" aria-labelledby="panel-title">
  <header><h2 id="panel-title"></h2><form method="dialog"><button autofocus>Close</button></form></header>
  <div id="notes-body"></div>
</dialog>
<template id="practice-prompt">{html.escape(PROMPT,quote=False)}</template>
<template id="gap-prompt">{html.escape(GAP_PROMPT,quote=False)}</template>
{js}
</body>
</html>
'''
(root/'decks/day4-s1-v3.html').write_text(out)
print(len(S),'slides',len(out),'bytes')
