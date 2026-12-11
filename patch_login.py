import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

# 1. Add users + current user
t = t.replace(
"let tab='sell'",
"""let CURRENT_USER=null;
const USERS=[
 {id:'owner',name:'Owner',pin:'1111',role:'owner'},
 {id:'w1',name:'Worker 1',pin:'2222',role:'worker'},
 {id:'w2',name:'Worker 2',pin:'3333',role:'worker'},
 {id:'w3',name:'Worker 3',pin:'4444',role:'worker'},
 {id:'dev',name:'Developer',pin:'9999',role:'dev'}
];
let tab='sell'"""
)

# 2. Staff on receipt
t = t.replace(
"<div class=\"rr\"><span>Date</span><span>${dt}</span></div>",
"<div class=\"rr\"><span>Date</span><span>${dt}</span></div><div class=\"rr\"><span>Served by</span><span>${esc(s.staff||'')}</span></div>"
)

# 3. Staff on sale
t = t.replace(
"const sale={id:'TT-'",
"const sale={staff:CURRENT_USER?CURRENT_USER.name:'',id:'TT-'"
)

# 4. Workers cannot use Manager PIN - Owner/Dev auto-pass
t = t.replace(
"async function needPin(){if(Date.now()<unlockUntil)return true;",
"""async function needPin(){if(CURRENT_USER&&(CURRENT_USER.role==='owner'||CURRENT_USER.role==='dev'))return true;if(CURRENT_USER&&CURRENT_USER.role==='worker'){toast('Workers cannot do this');return false}if(Date.now()<unlockUntil)return true;"""
)

# 5. Block workers from Stock/Reports tabs
t = t.replace(
"tab:async v=>{if((v==='stock'||v==='rep')&&!await needPin())return;",
"tab:async v=>{if(CURRENT_USER&&CURRENT_USER.role==='worker'&&v!=='sell'){toast('Workers can only Sell');return}if((v==='stock'||v==='rep')&&!await needPin())return;"
)

# 6. Hide Stock/Reports/More buttons for workers in nav
t = t.replace(
"<nav>${[['sell','Sell'],['stock','Stock'],['rep','Reports'],['more','More']].map",
"<nav>${(CURRENT_USER&&CURRENT_USER.role==='worker'?[['sell','Sell']]:[['sell','Sell'],['stock','Stock'],['rep','Reports'],['more','More']]).map"
)

# 7. Add login screen functions before start
t = t.replace(
"/* ---------- start ---------- */",
"""function showLogin(){
  const opts = USERS.map(u=>`<button class="btn s" style="width:100%;margin-bottom:8px" data-a="loginas" data-v="${u.id}">${esc(u.name)} - ${u.role}</button>`).join('');
  $('app').innerHTML=`<header><b>TAN TECIE</b><span>${SHOP.loc}</span></header><div class="wrap"><div class="card"><h3>Who is using this phone?</h3>${opts}<small>Tap your name, then enter your PIN</small></div></div>`;
}
async function doLogin(id){
  const u = USERS.find(x=>x.id===id);
  const v = await ask('PIN for '+u.name,'','password');
  if(v===null){showLogin();return}
  if(v===u.pin){CURRENT_USER=u;unlockUntil=0;tab='sell';render();toast('Welcome '+u.name)}
  else{toast('Wrong PIN');showLogin()}
}
act.loginas = doLogin;
/* ---------- start ---------- */"""
)

# 8. Show login on start instead of straight render
t = t.replace(
"applyPaper();render();",
"applyPaper();showLogin();"
)

p.write_text(t)
print("PATCH OK - logins added")

