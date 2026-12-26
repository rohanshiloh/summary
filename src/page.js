(function(){
var REL=__REL__, R=document.documentElement, $=function(s,c){return Array.from((c||document).querySelectorAll(s))};
var put=function(k,v){try{localStorage.setItem(k,v)}catch(e){}}, mq=matchMedia("(prefers-color-scheme: dark)");
function sync(){
  $("[data-look-to]").forEach(function(b){b.setAttribute("aria-pressed",b.dataset.lookTo===R.dataset.look)});
  $("[data-theme-to]").forEach(function(b){b.setAttribute("aria-pressed",b.dataset.themeTo===R.dataset.pick)});
}
function theme(){R.dataset.theme=R.dataset.pick==="auto"?(mq.matches?"dark":"light"):R.dataset.pick}
$("[data-look-to]").forEach(function(b){b.onclick=function(){shut();R.dataset.look=b.dataset.lookTo;put("sum-look",b.dataset.lookTo);sync();scrollTo(0,0)}});
$("[data-theme-to]").forEach(function(b){b.onclick=function(){R.dataset.pick=b.dataset.themeTo;put("sum-theme",b.dataset.themeTo);theme();sync()}});
mq.addEventListener("change",theme); sync();

var pop=null, from=null;
function shut(back){
  if(pop){pop.remove();pop=null}
  $(".node.on,.node.kin").forEach(function(n){n.classList.remove("on","kin")});
  $("svg.busy").forEach(function(s){s.classList.remove("busy")});
  $(".cites").forEach(function(g){g.innerHTML=""});
  if(back&&from)from.focus(); from=null;
}
function open(n){
  shut(); from=n;
  var id=n.dataset.id, svg=n.ownerSVGElement, stage=svg.parentNode, v=n.getAttribute("href").slice(1,2);
  var node={}; $(".node",svg).forEach(function(m){node[m.dataset.id]=m});
  var kin=Object.keys(REL).filter(function(k){return k!==id&&(REL[id].indexOf(k)>=0||REL[k].indexOf(id)>=0)});
  svg.classList.add("busy"); n.classList.add("on"); kin.forEach(function(k){node[k].classList.add("kin")});
  var x=+n.dataset.x,y=+n.dataset.y,g=svg.querySelector(".cites");
  if(g)g.innerHTML=kin.map(function(k){var a=+node[k].dataset.x,b=+node[k].dataset.y;return '<path d="M'+x+' '+y+'Q'+((x+a)/2+(b-y)*.14)+' '+((y+b)/2-(a-x)*.14)+' '+a+' '+b+'"/>'}).join("");
  var src=document.getElementById(v+"-"+id);
  pop=document.createElement("div"); pop.className="pop "+src.className.replace("entry",""); pop.setAttribute("role","dialog"); pop.setAttribute("aria-label",n.getAttribute("aria-label"));
  pop.innerHTML='<button class="x" aria-label="Close">&times;</button>'+src.querySelector(".body").innerHTML+(kin.length?'<p class="kinline">Linked with '+kin.length+(kin.length===1?" other paper":" other papers")+', highlighted.</p>':'');
  stage.appendChild(pop);
  var k=svg.clientWidth/1400, px=x*k, py=(y-svg.viewBox.baseVal.y)*k, w=pop.offsetWidth, h=pop.offsetHeight, W=stage.clientWidth, H=stage.clientHeight;
  var left=px+34*k+w<W-8?px+34*k:px-34*k-w; if(left<8)left=Math.max(8,Math.min(W-w-8,px-w/2));
  pop.style.left=left+"px"; pop.style.top=Math.max(8,Math.min(H-h-8,py-h/2))+"px";
  pop.querySelector(".x").onclick=function(){shut(true)}; pop.querySelector("h3 a").focus({preventScroll:true});
}
$(".node").forEach(function(n){n.addEventListener("click",function(ev){if(ev.metaKey||ev.ctrlKey)return;ev.preventDefault();ev.stopPropagation();n===from?shut():open(n)})});
document.addEventListener("click",function(ev){if(pop&&!pop.contains(ev.target))shut()});
document.addEventListener("keydown",function(ev){if(ev.key==="Escape"&&pop)shut(true)});
})();
