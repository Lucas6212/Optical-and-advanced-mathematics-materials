const sleep = ms => new Promise(r => setTimeout(r, ms));
const out = {};

// 1) hero 动画是否在播放（两次取样 transform 不同）
try {
  const wave = document.querySelector('.wave');
  const t1 = getComputedStyle(wave).transform;
  await sleep(450);
  const t2 = getComputedStyle(wave).transform;
  out.heroAnimating = t1 !== t2;
  out.t1 = t1; out.t2 = t2;
} catch (e) { out.heroAnimating = 'err:' + e.message; }

// 2) 开始
document.getElementById('btn-start').click();
await sleep(250);
out.quizVisible = !document.getElementById('quiz-view').hidden;
out.firstQ = document.getElementById('q-pos').textContent;
out.group1 = document.getElementById('q-group').textContent;

// 3) 12 题全选第一个选项
const n = 12;
out.fbShown = 0;
for (let i = 0; i < n; i++) {
  const opts = document.querySelectorAll('#q-card .opt');
  if (!opts.length) { out.errAt = i; break; }
  opts[0].click();
  await sleep(50);
  if (document.querySelector('#feedback.show')) out.fbShown++;
  const btn = document.getElementById('btn-next');
  if (btn && btn.textContent) { out.lastBtnLabel = btn.textContent; }
  btn.click();
  await sleep(50);
}

// 4) 结果页
out.resultVisible = !document.getElementById('result-view').hidden;
const stat = document.querySelector('.stat-line');
out.stat = stat ? stat.textContent.trim() : null;
const title = document.querySelector('.result-title');
out.title = title ? title.textContent.trim() : null;
out.reviewItems = document.querySelectorAll('.review-item').length;
out.scoreNum = document.querySelector('.score-num .n') ? document.querySelector('.score-num .n').textContent : null;

// 5) 重刷
document.getElementById('btn-again').click();
await sleep(250);
out.afterResetQuiz = !document.getElementById('quiz-view').hidden;
out.afterResetPos = document.getElementById('q-pos').textContent;
out.afterResetFb = !!document.querySelector('#feedback.show');

return out;
