# -*- coding: utf-8 -*-
import subprocess, re, sys
from urllib.parse import quote

src = r"E:\快速传输\839-波动光学与激光原理\03-光的电磁理论-概念辨析\03-光的电磁理论-概念辨析-互动版.html"
tmp = r"E:\快速传输\839-波动光学与激光原理\03-光的电磁理论-概念辨析\_shots\_selftest-tmp.html"

with open(src, encoding='utf-8') as f:
    html = f.read()

selftest = """
<script>
(async function(){
  var sleep=function(ms){return new Promise(function(r){setTimeout(r,ms);});};
  var out={};
  try{
    var wave=document.querySelector('.wave');
    var cs=getComputedStyle(wave);
    out.animName=cs.animationName;
    out.animDur=cs.animationDuration;
    var t1=cs.transform;
    await sleep(450);
    var t2=getComputedStyle(wave).transform;
    out.transformChanged=(t1!==t2);
  }catch(e){out.animName='err:'+e.message;}
  document.getElementById('btn-start').click();
  await sleep(200);
  out.quizVisible=!document.getElementById('quiz-view').hidden;
  out.firstQ=document.getElementById('q-pos').textContent;
  out.group1=document.getElementById('q-group').textContent;
  out.fbShown=0; out.lastBtnLabel='';
  for(var i=0;i<12;i++){
    var opts=document.querySelectorAll('#q-card .opt');
    if(!opts.length){out.errAt=i;break;}
    opts[0].click();
    await sleep(40);
    if(document.querySelector('#feedback.show'))out.fbShown++;
    var btn=document.getElementById('btn-next');
    out.lastBtnLabel=btn.textContent;
    btn.click();
    await sleep(40);
  }
  out.resultVisible=!document.getElementById('result-view').hidden;
  var stat=document.querySelector('.stat-line');
  out.stat=stat?stat.textContent.trim():null;
  var title=document.querySelector('.result-title');
  out.title=title?title.textContent.trim():null;
  out.reviewItems=document.querySelectorAll('.review-item').length;
  out.scoreNum=document.querySelector('.score-num .n')?document.querySelector('.score-num .n').textContent:null;
  document.getElementById('btn-again').click();
  await sleep(200);
  out.afterResetQuiz=!document.getElementById('quiz-view').hidden;
  out.afterResetPos=document.getElementById('q-pos').textContent;
  var el=document.createElement('div');el.id='selftest-result';el.textContent=JSON.stringify(out);
  document.body.appendChild(el);
})();
</script>
"""

html2 = html.replace('</body>', selftest + '</body>')
with open(tmp, 'w', encoding='utf-8') as f:
    f.write(html2)

edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
url = 'file:///' + quote(tmp.replace('\\', '/'))
try:
    r = subprocess.run([edge, '--headless=new', '--disable-gpu',
                        '--user-data-dir=' + tmp + '_profile',
                        '--no-first-run', '--disable-extensions',
                        '--virtual-time-budget=9000', '--dump-dom', url],
                       capture_output=True, text=True, encoding='utf-8',
                       errors='replace', timeout=120)
except Exception as e:
    print('RUN_ERR', repr(e)); sys.exit(1)

dom = r.stdout
m = re.search(r'<div id="selftest-result">(.*?)</div>', dom, re.S)
print('EXIT', r.returncode, 'STDERR_LEN', len(r.stderr or ''))
print('STDERR_HEAD', (r.stderr or '')[:400])
if m:
    print('RESULT', m.group(1).strip())
else:
    print('NOT_FOUND domlen', len(dom))
    idx = dom.find('selftest')
    print(dom[max(0, idx - 200):idx + 600] if idx >= 0 else 'no selftest marker')
