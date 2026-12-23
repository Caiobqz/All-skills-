"use strict";
const el = id => document.getElementById(id);
const copy = {
  en: {intro:"Discover AI tools, skills and resources. Documentary review, not a security certification.",search:"Search",cat:"Category",env:"Environment (documentary)",status:"Status",all:"All",count:"resources",license:"License",unknown:"Unconfirmed",documentary:"Documentary review",tested:"Tested",experimental:"Experimental",footer:"Check upstream documentation, permissions and licenses before adopting any resource.",error:"Could not load catalog. Open this site through a local HTTP server or GitHub Pages."},
  pt: {intro:"Descubra ferramentas, skills e recursos de IA. Revisão documental, não certificação de segurança.",search:"Pesquisar",cat:"Categoria",env:"Ambiente (documental)",status:"Estado",all:"Todos",count:"recursos",license:"Licença",unknown:"Não confirmada",documentary:"Revisão documental",tested:"Testado",experimental:"Experimental",footer:"Confira documentação, permissões e licenças originais antes de adotar qualquer recurso.",error:"Não foi possível carregar o catálogo. Abra por um servidor HTTP local ou GitHub Pages."}
};
let data;
const searchText = value => value.toLocaleLowerCase().normalize("NFD").replace(/\p{M}/gu, "");
function add(parent, tag, text, className) {
  const node = document.createElement(tag);
  node.textContent = text;
  if (className) node.className = className;
  parent.append(node);
  return node;
}
function option(value, text) {
  const node = document.createElement("option");
  node.value = value; node.textContent = text; return node;
}
function language() {
  const lang=el("language").value, t=copy[lang];
  document.documentElement.lang=lang === "pt" ? "pt-BR" : "en";
  el("intro").textContent=t.intro;
  // Preserve the input nested in the label.
  el("search-label").firstChild.textContent=t.search;
  el("category-label").textContent=t.cat; el("status-label").textContent=t.status;
  el("footer").textContent=t.footer;
  el("environment-label").textContent=t.env;
  const env=el("environment").value;
  const tags=[...new Set(data.entries.flatMap(x=>x.environment_tags))].sort();
  el("environment").replaceChildren(option("",t.all),...tags.map(x=>option(x,x)));
  el("environment").value=env;
  const chosen=el("category").value;
  el("category").replaceChildren(option("",t.all),...data.categories.map(c=>option(c.id,c[lang])));
  el("category").value=chosen;
  const status=el("status").value;
  el("status").replaceChildren(option("",t.all),option("experimental",t.experimental),option("tested",t.tested));
  el("status").value=status;
  render();
}
function render() {
  if(!data) return;
  const lang=el("language").value,t=copy[lang],cat=el("category").value,status=el("status").value,env=el("environment").value;
  const terms=searchText(el("search").value).trim().split(/\s+/).filter(Boolean);
  const entries=data.entries.filter(x=>(!cat||x.category===cat)&&(!env||x.environment_tags.includes(env))&&(!status||(status==="experimental"?x.experimental:x.review_level==="tested"))&&terms.every(v=>searchText(JSON.stringify(x)).includes(v)));
  const out=el("results");out.replaceChildren();
  el("count").textContent=entries.length+" / "+data.entries.length+" "+t.count;
  for(const x of entries) {
    const article=add(out,"article",""),heading=add(article,"h2","");
    const u=new URL(x.url);
    if(u.protocol==="https:" && ["github.com","openverse.org","agentwikis.com"].includes(u.hostname) && !u.username && !u.password) {
      const a=add(heading,"a",x.name); a.href=u.href; a.rel="noopener noreferrer";
    } else heading.textContent=x.name;
    add(article,"p",data.categories.find(c=>c.id===x.category)[lang]+" · "+x[lang].type,"meta");
    add(article,"p",x[lang].description);
    add(article,"p",x[lang].usage);
    if(x.environment_tags.length)add(article,"p",t.env+": "+x.environment_tags.join(", "),"meta");
    add(article,"p",t.license+": "+(x.license||t.unknown)+" · "+t[x.review_level]+(x.experimental?" · "+t.experimental:""),"meta");
  }
}
for(const id of ["search","category","status","environment"]) el(id).addEventListener(id==="search"?"input":"change",render);
el("language").addEventListener("change",()=>{if(data)language();});
fetch("catalog.json",{credentials:"omit"}).then(r=>{if(!r.ok)throw Error("HTTP");return r.json();}).then(v=>{data=v;language();}).catch(()=>{el("count").textContent=copy[el("language").value].error;});
