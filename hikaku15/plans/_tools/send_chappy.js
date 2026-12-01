// チャッピー（ChatGPTのボット、Chromeのタブ）にメッセージを送るJS。javascript_toolで実行する。msgを書き換えて使う。
// 送る前に作業中かを確認：[...document.querySelectorAll('button[aria-label*="停止"]')].filter(b=>b.offsetParent!==null).length
const msg=`ここに指示文`;
const ed=document.querySelector('.ProseMirror[contenteditable="true"]');ed.focus();
document.execCommand('selectAll');document.execCommand('delete');document.execCommand('insertText',false,msg);
let ok=false;for(let i=0;i<3&&!ok;i++){await new Promise(r=>setTimeout(r,800));
 const b=[...document.querySelectorAll('button')].find(b=>/送信|Send/.test(b.getAttribute('aria-label')||'')&&!b.disabled);if(b){b.click();ok=true}}
await new Promise(r=>setTimeout(r,8000));({ok,tail:document.body.innerText.slice(-200)})
