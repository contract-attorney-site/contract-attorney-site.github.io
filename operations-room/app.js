const L={done:"منجزة",active:"جارية",open:"مفتوحة",paused:"متوقفة",cancelled:"ملغاة",unknown:"غير محددة"};
const $=s=>document.querySelector(s);let D,f="all";
fetch("data.json?"+Date.now()).then(r=>r.json()).then(d=>{D=d;$("#upd").textContent="آخر تحديث: "+d.updated;kpis();agents();filters();tasks();links()});
function kpis(){const t=D.tasks,c=s=>t.filter(x=>x.status==s).length,p=D.income.payhip,g=D.traffic.goatcounter;
const open=c("open")+c("active")+c("paused");
const k=[["مهام مفتوحة وجارية",open],["مهام منجزة",c("done")],["مبيعات Payhip",p.sales],["منتجات Payhip",p.products],["الدخل (دولار)","$"+p.revenue_usd],["زيارات المواقع (الإجمالي)","<a href='"+g.url+"'>"+g.total+"</a>"],["مشاهدات اليوم",g.today_views??"-"],["زوار اليوم",g.today_visitors??"-"]];
$("#kpis").innerHTML=k.map(x=>`<div class="card"><b>${x[1]}</b><small>${x[0]}</small></div>`).join("")}
function agents(){$("#agents").innerHTML=D.agents.map(a=>`<li><span class="t">${a.name}</span>${a.task?`<span class="n">${a.task}</span>`:""}<span class="badge ${a.status}">${L[a.status]||a.status}</span></li>`).join("")}
function filters(){$("#filters").innerHTML=[["all","الكل"],...Object.entries(L)].map(([k,v])=>`<button data-k="${k}" class="${k==f?"on":""}">${v}</button>`).join("");
document.querySelectorAll("#filters button").forEach(b=>b.onclick=()=>{f=b.dataset.k;filters();tasks()})}
function tasks(){const q=$("#q").value.trim();const r=D.tasks.filter(t=>(f=="all"||t.status==f)&&(!q||t.title.includes(q)||String(t.n)==q));
$("#tlist").innerHTML=r.map(t=>`<li><span class="n">مهمة ${t.n}</span><span class="t">${t.title}</span><span class="badge ${t.status}">${L[t.status]}</span></li>`).join("")||"<li>لا نتائج</li>"}
$("#q").oninput=()=>tasks();
function links(){$("#llist").innerHTML=D.links.map(l=>`<a href="${l.u}" target="_blank" rel="noopener">${l.t}</a>`).join("")}
function route(){const h=(location.hash||"#home").slice(1);document.querySelectorAll(".pg").forEach(s=>s.hidden=s.id!=h);document.querySelectorAll("nav a").forEach(a=>a.classList.toggle("on",a.getAttribute("href")=="#"+h))}
addEventListener("hashchange",route);route();
