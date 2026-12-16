let isOwner=true,meId=null,reqs={},userNs=null;
let duan={};
const chatLink=u=>typeof u==='string'&&/^https:\/\/claude\.ai\//.test(u)?u:null;
function chatsOf(d){if(!d)return[];const out=[];if(d.link_chat||d.session_code)out.push({ten:'Chat chính',link:d.link_chat||'',session:d.session_code||'',may:d.may||'',cu:true});for(const c of (d.chats||[]))if(c&&typeof c==='object')out.push(c);return out;}
const chatA=(u,t)=>{const A=document.createElement('a');A.className='drive';A.href=u;A.target='_blank';A.rel='noopener';A.textContent=t||'Mở đoạn chat làm việc ↗';return A;};
// Văn phòng ảo HOT – bản thử 03. Dựa trên mẫu M5 2.5D (Mascot Edition).
// Dữ liệu LTH lấy từ phiếu thật trong repo prompt-kit/hot-office (16/12/2026). Các dự án khác là dữ liệu mẫu.

const ALL=[
{id:'fri',name:'Friday',role:'Trưởng phòng AI',short:'Trưởng phòng',x:6.9,y:2.2,c:'#c9d999',prop:'agenda'},
{id:'tung',name:'Tùng',role:'NV Mô hình · SketchUp',short:'Mô hình',x:1.55,y:2.45,c:'#d7a779',prop:'blocks'},
{id:'teo',name:'Tèo',role:'NV Bản vẽ · hồ sơ',short:'Bản vẽ',x:1.55,y:5.45,c:'#9dbddc',prop:'plan'},
{id:'ti',name:'Tí',role:'NV Phối cảnh · render',short:'Phối cảnh',x:3.6,y:7.35,c:'#b8a3d4',prop:'screens'},
{id:'na',name:'Na',role:'NV Kiểm tra · QC',short:'Kiểm tra',x:7,y:6.05,c:'#8fc7b6',prop:'checks'},
{id:'bap',name:'Bắp',role:'NV Ngoại giao · công văn',short:'Ngoại giao',x:4.45,y:1.34,c:'#d3bc8a',prop:'shelf'},
{id:'kien',name:'Kiến',role:'NV Phản biện',short:'Phản biện',x:5.55,y:7.55,c:'#e3907a',prop:'agenda'},
{id:'xoai',room:'qh',name:'Xoài',role:'NV Danh mục cây · đối chiếu báo giá',short:'Danh mục cây',x:1.55,y:2.45,c:'#f2c14e',prop:'shelf'},
{id:'mit',room:'qh',name:'Mít',role:'NV View · xuất góc nhìn SketchUp',short:'View SketchUp',x:1.55,y:5.45,c:'#b9c44a',prop:'blocks'},
{id:'oi',room:'qh',name:'Ổi',role:'NV Phối cây · Canva',short:'Phối cây',x:3.6,y:7.35,c:'#9ccf6a',prop:'screens'},
{id:'man',room:'qh',name:'Mận',role:'NV Mặt bằng cây · bản vẽ cảnh quan',short:'Mặt bằng cây',x:4.45,y:1.34,c:'#b35a7a',prop:'plan'},
{id:'khe',room:'qh',name:'Khế',role:'NV Kiểm tra · đúng loài, đủ số',short:'Kiểm tra',x:7,y:6.05,c:'#e8d45a',prop:'checks'}];
ALL.forEach(o=>{if(!o.room)o.room=o.id==='fri'?'all':'kt';});
const ROOMS={kt:'Phòng Kiến trúc',qh:'Phòng Quy hoạch'};
let room='kt',people=ALL.filter(o=>o.room==='all'||o.room===room);
const files={fri:'friday',tung:'tung',teo:'teo',ti:'ti',na:'na',bap:'bap',kien:'kien',xoai:'xoai',mit:'mit',oi:'oi',man:'man',khe:'khe'};
const asset=(id)=>window.M5_ASSETS?.[id]||'assets/characters/'+files[id]+'.svg';

// ---------- dữ liệu dự án ----------
const T=(state,status,job,desc,out,next)=>({state,status,job,desc,out,next});
const LTH_TASKS={
 fri:T('wait','Chờ sếp duyệt','Trình duyệt bản LTH 21.1','Phiếu 261216-LTH-02 đã qua QC lần 2 (ĐẠT). Sếp duyệt thì chép bản 21.1 lên ổ G và chuyển 21.0 trên G vào _cu.','Bản 21.1 trên ổ G','Sếp duyệt bản 21.1'),
 tung:T('idle','Xong · QC đạt','Sửa tag model LTH 21.1','Đổi tên 20 tag, tạo tag khung còn thiếu, gắn tag cho 19 khối ngoài cùng, bỏ dấu tên tag. Sếp xoá 4 tấm 25 mm và phần móng không dùng.','161226 - LTH 21.1.skp (PC Bình, ổ E)','Chờ sếp duyệt'),
 teo:T('idle','Chờ việc','Ra lại tờ Phase 3 từ bản 21.1','Hồ sơ Phase 3 bản 21.0: 89/148 tờ đã có trong PDF chính, 1 tờ chờ (CB-PL-03), 58 tờ nội thất chi tiết không nằm trong file chính.','Tờ cập nhật theo 21.1','Nhận phiếu khi 21.1 được duyệt'),
 ti:T('idle','Chờ việc','Render lại khi model sạch tag','Bộ ảnh gần nhất là RENDER v10 (bản AI). Chưa có phiếu render mới.','Ảnh render v11','Chưa có phiếu'),
 na:T('idle','Xong · ĐẠT lần 2','Soát phiếu 261216-LTH-02','Lần 1 trả lại 3 lỗi. Lần 2 ĐẠT: 124 tag, 0 khối ngoài cùng chưa có tag, không còn tag có dấu, lưới hiện lại đủ 7 scene.','Kết luận ĐẠT trong phiếu','Đã báo trưởng phòng'),
 bap:T('idle','Hộp thư trống','Hộp thư công văn tk1 – tk2','Chưa có công văn nào giữa hai tài khoản trên GitHub Issues.','—','Kiểm hộp thư mỗi lần họp'),
 kien:T('idle','Chờ việc','Chưa có việc phản biện','Phản biện dùng cho phương án thiết kế, hồ sơ trước phát hành và thay đổi quy chuẩn.','—','Có thể phản biện bảng quy tắc tag sau phiếu 03')};

const SAMPLE={
 trienkhai:['Chia phiếu ra tờ theo phase','Dọn tag và tách file con','Ra mặt bằng, mặt đứng, mặt cắt','Ảnh minh họa cho bìa hồ sơ','Soát mã tờ và khung tên','Gửi bản nháp cho bên kết cấu','Phản biện chi tiết cấu tạo'],
 render:['Lên danh sách góc render','Chuẩn bị model nhẹ cho Blender','Ghi chú vật liệu lên ảnh','Render góc ngày và đêm','Soát vật liệu bóng và texture thiếu','Nhận phản hồi chủ đầu tư','Phản biện bố cục khung hình'],
 canhquan:['Đối chiếu cây với báo giá cảnh quan','Xuất view chuẩn từ SketchUp','Mặt bằng vị trí cây bóng mát','Phối cây lên phối cảnh','Soát đúng loài, đủ số lượng','Nhận danh sách cây từ nhà cung cấp','Phản biện mật độ cây'],
 ythuong:['Lập khung hồ sơ ý tưởng','Dựng khối ý tưởng','Sơ đồ phân khu và giao thông','Phối cảnh ý tưởng','Soát bố cục trang A3','Thu thập tài liệu chủ đầu tư','Phản biện ý đồ thiết kế'],
 thuyetminh:['Dàn ý thuyết minh','Mô hình khối tổng thể','Bản đồ và sơ đồ minh họa','Phối cảnh chim bay','Soát số liệu và quy chuẩn','Liên hệ chủ đầu tư về số liệu','Phản biện các chỉ tiêu']};
const ORDER=['fri','tung','teo','ti','na','bap','kien'];
const QH=['xoai','mit','oi','man','khe'];
const QH_JOBS=['Đối chiếu loài cây với báo giá cảnh quan','Xuất view chuẩn từ SketchUp','Phối cây lên phối cảnh bằng Canva','Mặt bằng vị trí cây','Soát đúng loài, đủ số lượng'];
const QH_ST=[['','Đang làm · mẫu'],['idle','Sẵn sàng · mẫu'],['','Đang làm · mẫu'],['idle','Sẵn sàng · mẫu'],['idle','Sẵn sàng · mẫu']];
function sampleTasks(type,code){const jobs=SAMPLE[type];const st=[['wait','Chờ quyết định · mẫu'],['','Đang làm · mẫu'],['','Đang làm · mẫu'],['idle','Sẵn sàng · mẫu'],['','Đang làm · mẫu'],['idle','Sẵn sàng · mẫu'],['idle','Sẵn sàng · mẫu']];const o={};ORDER.forEach((id,i)=>{o[id]=T(st[i][0],st[i][1],jobs[i]+' · '+code,'Đầu việc minh họa cho vai này ở dự án '+code+'. Chưa nối phiếu giao việc thật.','Đầu ra mẫu','Chờ phiếu thật');});QH.forEach((id,n)=>{o[id]=T(QH_ST[n][0],QH_ST[n][1],QH_JOBS[n]+' · '+code,'Đầu việc minh họa cho phòng Quy hoạch.','Theo vai','Chờ phiếu thật');});return o;}

const projects=[
 {id:'LTH',name:'LTH Cabin',phase:'Phase 3 · Hồ sơ thi công',model:'cabin',real:true,goal:'Dọn tag model 21.1 trước khi ra tiếp Phase 3',copy:'Vòng thí điểm đầu tiên của văn phòng AI: kiểm tag, sửa tag, QC hai lần, sếp chốt qua họp.',out:'Model 21.1 sạch tag; hồ sơ 148 tờ',decide:'Duyệt bản 21.1 để chép lên ổ G',tasks:LTH_TASKS},
 {id:'GVB',name:'GVB Mặt tiền',phase:'P1 · Concept',type:'ythuong'},
 {id:'DND',name:'DND',phase:'Hồ sơ KS P2 · bản 25.8',type:'trienkhai'},
 {id:'TTR',name:'TTR · Go kart',phase:'P2 · Hồ sơ khu đua xe',type:'trienkhai'},
 {id:'NCM',name:'NCM Render',phase:'Render · PC HOT',type:'render'},
 {id:'GSTAY',name:'GSTAY Hotel',phase:'Phối cây sân trong',type:'canhquan'},
 {id:'SVB',name:'Sun Vista Beach',phase:'Render Blender',type:'render'},
 {id:'HTK',name:'Savvy HTK',phase:'Phối cây phối cảnh',type:'canhquan'},
 {id:'BVLD',name:'BV Lâm Đồng',phase:'Thuyết minh quy hoạch',type:'thuyetminh'},
 {id:'HPH',name:'Hồng Phú DLST',phase:'Hồ sơ ý tưởng',type:'ythuong'},
 {id:'TTHC',name:'TTHC Nghệ An',phase:'Thi tuyển · panel A1',type:'thuyetminh'}];
projects.forEach(p=>{p.room=p.type==='canhquan'?'qh':'kt';});
projects.forEach(p=>{if(p.tasks&&!p.tasks.xoai)QH.forEach(id=>p.tasks[id]=T('idle','Không thuộc phòng','—','Dự án thuộc phòng Kiến trúc.','—','—'));if(!p.tasks){p.tasks=sampleTasks(p.type,p.id);p.goal='Đầu việc minh họa';p.copy='Dự án chưa nối phiếu giao việc thật. Chọn một vai để xem đầu việc mẫu.';p.out='Theo từng vai';p.decide='Chưa có';}});
let cur=projects[0];

// ---------- vẽ sa bàn ----------
const world=document.querySelector('#world'),labels=document.querySelector('#labels'),crew=document.querySelector('#crew'),detail=document.querySelector('#detail'),plist=document.querySelector('#projects');
const ns='http://www.w3.org/2000/svg';const add=(parent,tag,attrs)=>{const n=document.createElementNS(ns,tag);Object.entries(attrs).forEach(([k,v])=>n.setAttribute(k,v));parent.append(n);return n;};
const S=33,V=17,H=42;
const p=(x,y,z=0)=>[382+(x-y)*S,173+(x+y)*V-z*H];
const points=a=>a.map(q=>p(...q).map(n=>n.toFixed(1)).join(',')).join(' ');
const poly=(g,a,fill,other={})=>add(g,'polygon',{points:points(a),fill,...other});
const line=(g,a,b,stroke,w=1)=>{const [x1,y1]=p(...a),[x2,y2]=p(...b);return add(g,'line',{x1,y1,x2,y2,stroke,'stroke-width':w});};
function box(g,x,y,z,w,d,h,c){const a=[x,y,z],b=[x+w,y,z],cc=[x+w,y+d,z],e=[x,y+d,z],A=[x,y,z+h],B=[x+w,y,z+h],C=[x+w,y+d,z+h],E=[x,y+d,z+h];poly(g,[b,cc,C,B],c[1]);poly(g,[e,cc,C,E],c[2]);poly(g,[A,B,C,E],c[0]);}
const oak=['#e4ca9d','#ac8054','#bf9466'],wood=['#bd9166','#765336','#98704a'],cream=['#ede9d6','#bdb495','#d7cfb3'],coal=['#566051','#29332b','#3b483b'],screen=['#65736a','#29363b','#3a5052'],neutral=['#c9c6bb','#8d8a80','#a9a69c'];
function on(g,id,name){g.dataset.id=id;g.setAttribute('tabindex','0');g.setAttribute('role','button');g.setAttribute('aria-label',name);g.addEventListener('click',()=>pick(id));g.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(id);}});return g;}
function plankRoom(){poly(world,[[.18,.18,-.43],[9.45,.18,-.43],[9.45,9.1,-.43],[.18,9.1,-.43]],'#0e120f',{opacity:.54,filter:'url(#blur)'});box(world,0,0,-.23,9.2,8.8,.23,['#e2cfaa','#968163','#b39d78']);for(let y=.3,i=0;y<8.8;y+=.36,i++){let yy=Math.min(y+.36,8.8);poly(world,[[0,y,.003],[9.2,y,.003],[9.2,yy,.003],[0,yy,.003]],['#c7a981','#d5b48c','#c7a47c','#dbb993'][i%4]);line(world,[0,y,.005],[9.2,y,.005],'#c1ab87',.5);for(let x=(i%3)*.7+1;x<9.2;x+=2.25)line(world,[x,y,.006],[x,yy,.006],'#c4ae8d',.5)}
box(world,0,0,0,9.2,.14,2.35,['#ece1c8','#9a8d78','#bbb09a']);box(world,0,.14,0,.14,8.66,2.35,['#f3e6cc','#dac09d','#ac9981']);
box(world,.25,.15,.03,8.85,.06,.13,oak);box(world,.15,.28,.03,.06,8.45,.13,oak);
box(world,3.25,.15,1.28,2.42,.07,.79,coal);box(world,3.34,.225,1.35,2.23,.008,.64,['#667b54','#6a8057','#637649']);const [x,y]=p(4.45,.24,1.69);add(world,'text',{x,y,fill:'#f1f1df','font-size':13,'font-family':'system-ui','font-weight':800,'text-anchor':'middle'}).textContent='HOT · AI';
box(world,.16,3.6,.98,.055,1.93,.78,wood);box(world,.22,3.7,1.06,.012,1.71,.62,cream);for(let i=0;i<4;i++)line(world,[.242,3.85,1.18+i*.12],[.242,5.25,1.18+i*.12],'#b5ae94',.7);}
function plant(x,y){let g=add(world,'g',{});box(g,x,y,0,.37,.37,.3,cream);box(g,x+.16,y+.16,.27,.055,.055,.48,wood);const a=[x+.19,y+.18,1.12];poly(g,[[x-.11,y+.20,.52],[x+.25,y+.49,.56],a],'#729565');poly(g,[[x+.25,y+.49,.56],[x+.48,y+.13,.55],a],'#4c6e4a');}
function station(o){const x=o.x,y=o.y;const g=on(add(world,'g',{class:'station'}),o.id,o.name+', '+o.role);
poly(g,[[x-.16,y-.14,.012],[x+1.43,y-.14,.012],[x+1.43,y+1.31,.012],[x-.16,y+1.31,.012]],'#393a2b',{opacity:.13});
for(const [dx,dy] of [[.08,.08],[1.15,.08],[.08,.64],[1.15,.64]])box(g,x+dx,y+dy,0,.055,.055,.7,coal);
box(g,x,y,.69,1.28,.8,.09,oak);
if(o.prop==='blocks'){box(g,x+.34,y+.19,.78,.48,.34,.07,cream);box(g,x+.44,y+.22,.85,.26,.21,.17,wood);box(g,x+.78,y+.3,.78,.18,.26,.26,cream)}
else if(o.prop==='plan'){box(g,x+.35,y+.19,.78,.62,.40,.018,cream);for(let i=0;i<4;i++)line(g,[x+.42,y+.26+i*.06,.804],[x+.86,y+.26+i*.06,.804],'#77848d',.8);box(g,x+.16,y+.14,.78,.095,.4,.037,coal)}
else if(o.prop==='shelf'){for(let i=0;i<5;i++)box(g,x+.24+i*.14,y+.16,.78,.115,.25,.31+(i%3)*.05,[['#849478','#536850','#657a5e'],cream,wood][i%3]);}
else{const n=o.prop==='screens'?2:1;for(let i=0;i<n;i++){let dx=.27+i*.52;box(g,x+dx+.18,y+.15,.78,.09,.17,.10,coal);box(g,x+dx,y+.12,.88,.46,.065,.29,screen);line(g,[x+dx+.07,y+.19,.98],[x+dx+.38,y+.19,.98],o.c,2.4);}box(g,x+.38,y+.45,.783,.31,.13,.02,cream);}
const [mx,my]=p(x+.86,y+1.14,.015);
add(g,'ellipse',{cx:mx,cy:my-2,rx:19,ry:7,fill:'#231d1c',opacity:.34});
add(g,'image',{x:mx-30,y:my-73,width:60,height:75,href:asset(o.id),class:'mascot'});
const t=eff(o.id);if(t.state==='wait'){add(g,'circle',{cx:mx+20,cy:my-70,r:7,fill:'#efb682',stroke:'#2b2420','stroke-width':1.5});add(g,'text',{x:mx+20,y:my-66,'text-anchor':'middle','font-size':11,'font-weight':900,fill:'#2b2420'}).textContent='!';}
const namePos={fri:[30,-70],tung:[-33,-68],teo:[-34,-60],ti:[-31,-64],na:[32,-65],bap:[31,-65],kien:[34,-62],xoai:[-33,-68],mit:[-34,-60],oi:[-31,-64],man:[31,-65],khe:[32,-65]}[o.id];
labelAt(o.id,o.name,mx+namePos[0],my+namePos[1]);}
function cabin(){const g=on(add(world,'g',{}),'proj','Mô hình '+cur.name),x=3.76,y=3.82;
poly(g,[[x-.26,y-.28,.01],[x+2.01,y-.28,.01],[x+2.01,y+1.84,.01],[x-.26,y+1.84,.01]],'#4f4939',{opacity:.19});
box(g,x,y,0,1.68,1.62,.65,wood);box(g,x-.05,y-.03,.65,1.78,1.67,.12,oak);
box(g,x+.14,y+.2,.77,1.38,1.2,.055,['#849776','#68795f','#71876a']);
const X=x+.38,Y=y+.44,Z=.84,w=.98,d=.64,h=.42,roof=.28;
box(g,X,Y,Z,w,d,h,wood);box(g,X+.26,Y+d+.004,Z+.038,.42,.014,.31,['#53686a','#455655','#4c6669']);for(let i=0;i<3;i++)line(g,[X+.29+i*.15,Y+d+.019,Z+.045],[X+.29+i*.15,Y+d+.019,Z+.33],'#dec690',1.6);
const bottom=Z+h;poly(g,[[X-.07,Y-.07,bottom],[X+w/2,Y-.07,bottom+roof],[X+w/2,Y+d+.07,bottom+roof],[X-.07,Y+d+.07,bottom]],'#65715c');
poly(g,[[X+w/2,Y-.07,bottom+roof],[X+w+.07,Y-.07,bottom],[X+w+.07,Y+d+.07,bottom],[X+w/2,Y+d+.07,bottom+roof]],'#434f42');
poly(g,[[X,Y+d+.02,bottom],[X+w,Y+d+.02,bottom],[X+w/2,Y+d+.02,bottom+roof-.02]],'#957554');
box(g,X+.06,Y+d+.06,.83,.87,.19,.041,oak);box(g,x+.18,y+.29,.83,.12,.12,.13,cream);
label('proj',cur.id+' · CABIN',x+1.06,y+1.22,.37);}
function block(){const g=on(add(world,'g',{}),'proj','Mô hình '+cur.name+', chưa có mô hình'),x=3.76,y=3.82;
poly(g,[[x-.26,y-.28,.01],[x+2.01,y-.28,.01],[x+2.01,y+1.84,.01],[x-.26,y+1.84,.01]],'#4f4939',{opacity:.19});
box(g,x,y,0,1.68,1.62,.65,wood);box(g,x-.05,y-.03,.65,1.78,1.67,.12,oak);
box(g,x+.4,y+.4,.77,.9,.8,.55,neutral);
label('proj',cur.id+' · CHƯA CÓ MÔ HÌNH',x+1.06,y+1.22,.37);}
function label(id,name,x,y,z){const [a,b]=p(x,y,z);return labelAt(id,name,a,b);}
function labelAt(id,name,a,b){const w=name.length*7.6+14;const g=add(labels,'g',{class:'label',transform:'translate('+a+' '+b+')'});g.dataset.id=id;g.addEventListener('click',()=>pick(id));add(g,'rect',{x:-w/2,y:-11,width:w,height:22,rx:7});const t=add(g,'text',{x:0,y:4.5,'text-anchor':'middle'});t.textContent=name;}
function drawScene(){world.replaceChildren();labels.replaceChildren();plankRoom();plant(.55,.51);plant(8.63,.43);plant(.48,7.93);
const things=[...people,{id:'proj',x:4.58,y:4.65}].sort((a,b)=>(a.x+a.y)-(b.x+b.y));for(const o of things)o.id==='proj'?(cur.model==='cabin'?cabin():block()):station(o);plant(8.89,6.6);}

// ---------- cột trái, chi tiết ----------
let pq='',pOther=false;
function pBtn(pr){const b=document.createElement('button');b.type='button';b.className='project';b.setAttribute('aria-pressed',String(pr===cur));const mini=document.createElement('span');mini.className='mini';mini.textContent=pr.id.slice(0,4);if(pr.room!==room)mini.title=ROOMS[pr.room];const s=document.createElement('span');const st=document.createElement('strong');st.textContent=pr.name;const m=document.createElement('span');m.className='muted';m.textContent=pr.phase;const ps=prjStatus(pr);const ln=document.createElement('span');ln.className='pst pst-'+ps.tone;ln.textContent=ps.text;s.append(st,m,ln);b.append(mini,s);b.addEventListener('click',()=>{cur=pr;if(pr.room!==room)setRoom(pr.room,true);render('proj');});return b;}
function pRank(pr){const t=prjStatus(pr).tone;return t==='wait'?0:t==='run'?1:t==='idle'?2:3;}
function pTime(pr){const d=duan[pr.id];let t=d&&d.cap_nhat_luc||'';for(const k of tickets)if(k.du_an===pr.id&&(k.tao_luc||'')>t)t=k.tao_luc;return t;}
function drawProjects(){const q=pq.trim().toLowerCase();const groups=[['Cần anh',[]],['Đang làm',[]],['Đã theo dõi',[]],['Dự án khác',[]]];
 for(const pr of projects){if(!q&&pr.room!==room)continue;if(q&&!(pr.id+' '+pr.name+' '+pr.phase).toLowerCase().includes(q))continue;groups[pRank(pr)][1].push(pr);}
 for(const g of groups)g[1].sort((a,b)=>pTime(b).localeCompare(pTime(a))||a.id.localeCompare(b.id));
 const out=[];for(const [i,[name,list]] of groups.entries()){if(!list.length)continue;const isOther=i===3,open=!isOther||q||pOther||list.includes(cur);
  const h=document.createElement(isOther?'button':'p');h.className='pgrp'+(isOther?' pgrp-btn':'');h.textContent=name+' ('+list.length+')'+(isOther?(open?' ▴':' ▾'):'');
  if(isOther){h.type='button';h.setAttribute('aria-expanded',String(open));h.addEventListener('click',()=>{pOther=!open;drawProjects();});}
  out.push(h);if(open)out.push(...list.map(pBtn));}
 if(!out.length){const p=document.createElement('p');p.className='pst pst-none';p.textContent='Không thấy dự án "'+pq+'"';out.push(p);}
 plist.replaceChildren(...out);}
(()=>{const f=document.createElement('input');f.type='search';f.className='pfind';f.placeholder='Tìm dự án…';f.setAttribute('aria-label','Tìm dự án');f.addEventListener('input',()=>{pq=f.value;drawProjects();});plist.before(f);})();
function drawCrew(){crew.replaceChildren(...people.map(o=>{const t=eff(o.id);const b=document.createElement('button');b.type='button';b.dataset.member=o.id;b.setAttribute('aria-pressed','false');const img=document.createElement('img');img.className='avatar';img.alt='';img.src=asset(o.id);const d=document.createElement('span');d.className='dot '+t.state;const n=document.createElement('strong');n.textContent=o.name;const sm=document.createElement('small');sm.textContent=o.short;b.append(img,d,n,sm);b.addEventListener('click',()=>pick(o.id));return b;}));}
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let sel='proj';
function pick(id){sel=id;document.querySelectorAll('[data-member]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.member===id)));document.querySelectorAll('.label').forEach(el=>el.classList.toggle('selected',el.dataset.id===id));document.querySelectorAll('.station').forEach(el=>el.classList.toggle('active',el.dataset.id===id));
const badge=cur.real?'<span class="real">Dữ liệu thật · 16/12</span>':'<span class="sample">Dữ liệu minh họa</span>';
const o=people.find(x=>x.id===id);
if(!o){projDetail();return;}
const t=eff(o.id);
detail.innerHTML='<img class="hero" alt="" src="'+asset(o.id)+'"><p class="eyebrow">'+esc(o.role)+' · '+esc(cur.id)+'</p><h2>'+esc(o.name)+'</h2><p class="muted">'+badge+'</p><span class="badge"><span class="dot '+t.state+'"></span>'+esc(t.status)+'</span><h3>'+esc(t.job)+'</h3><p class="copy">'+esc(t.desc)+'</p><div class="spec"><div><strong>Đầu ra</strong>'+esc(t.out)+'</div><div><strong>Bước tiếp theo</strong>'+esc(t.next)+'</div></div><button type="button" class="back">Về dự án '+esc(cur.id)+'</button>';
detail.querySelector('.back').addEventListener('click',()=>pick('proj'));liveDetail(o);}
function render(sel){if(cur.room!==room)setRoom(cur.room,true);drawRooms();drawProjects();drawCrew();drawScene();document.querySelector('#scene-title').textContent=ROOMS[room]+' · '+cur.name;document.querySelector('#source').textContent=cur.real?'Theo phiếu trong repo, cập nhật tay':'Dữ liệu minh họa';document.querySelector('#foot').textContent=cur.real?'LTH: trạng thái lấy từ phiếu giao việc thật ngày 16/12/2026, chưa tự cập nhật. Các dự án khác là dữ liệu minh họa.':'Dự án này đang dùng dữ liệu minh họa, chưa nối phiếu giao việc thật.';pick(sel);}

// ---------- giao việc qua văn phòng ảo (lưu chung, trưởng phòng AI đọc) ----------
let db=null,tickets=[],dbState='wait';
const ACTIVE=k=>!['Xong','Huỷ'].includes(k.trang_thai);
const STATE_OF={'Chờ nhận':'wait','Vướng':'wait','Chờ sếp duyệt':'wait','Đang làm':'','Chờ kiểm tra':'','Sếp đã duyệt':'idle','Sếp trả lại':'wait'};
function mine(id){return tickets.filter(k=>k.nguoi_lam===id&&(id!=='fri'||k.du_an===cur.id)).sort((a,b)=>(ACTIVE(b)-ACTIVE(a))||(b.tao_luc||'').localeCompare(a.tao_luc||''));}
function eff(id){const base=cur.tasks[id];const k=mine(id).find(ACTIVE);if(!k)return id==='fri'?(cur.real?T('idle','Không có phiếu mở','Không có phiếu đang mở ở '+cur.id,'Mọi phiếu của dự án đã xong. Giao việc mới ở ô bên dưới.','—','Chờ sếp giao việc'):base):T('idle','Rảnh','Chưa có việc','Friday chưa chia việc nào cho '+(ALL.find(p=>p.id===id)||{}).name+'.','—','Chờ Friday chia việc');
 const st=k.cau_hoi&&!k.tra_loi?'Vướng':k.trang_thai;
 return T(STATE_OF[st]??'',st,(id==='fri'?'':k.du_an+' · ')+k.job,k.mo_ta||(id==='fri'?'Phiếu sếp giao trên văn phòng ảo.':'Việc Friday chia.'),k.dau_ra||'—',k.cau_hoi&&!k.tra_loi?'Chờ sếp trả lời câu hỏi':st==='Chờ nhận'?'Friday nhận phiếu ở lần chạy kế tiếp':(id==='fri'?'Báo sếp khi xong':'Báo Friday khi xong'));}
const fmt=t=>{try{const d=new Date(t);if(!t||isNaN(d))return '—';return d.toLocaleString('vi-VN',{day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'});}catch{return ''}};
const el=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text!=null)e.textContent=text;return e;};
function liveDetail(o){
 const box=el('div','live');
 box.append(el('h3',null,'Phiếu giao việc'));
 const list=el('div','tk-list');list.id='tk-list';box.append(list);fillList(o,list);
 if(!db){box.append(el('p','hint',dbState==='off'?'Đăng nhập Claude để giao việc từ đây.':'Đang kết nối kho phiếu…'));detail.append(box);return;}
 if(o.id!=='fri'){box.append(el('p','hint',o.name+' chỉ làm từng việc do Friday chia, ở bất kỳ dự án nào. Muốn giao việc, bấm Friday.'));detail.append(box);return;}
 const rq=reqFor(cur.id);if(rq.length){const rb=el('div','tk-list');rb.append(el('p','eyebrow','Yêu cầu gửi Friday ('+rq.length+')'));for(const r of rq){const it=el('div','tk');const h=el('div','tk-h');h.append(el('strong',null,r.job),el('span','tk-st st-'+(r.phieu?'idle':'wait'),r.phieu?'Đã thành phiếu':'Chờ Friday nhận'));const who=el('span');who.textContent='…';setName(who,r.by);const m=el('p','tk-m');m.append(document.createTextNode('Từ '),who,document.createTextNode(' · '+fmt(r.tao_luc)+(r.han?' · hạn '+r.han:'')));it.append(h,m);rb.append(it);}box.append(rb);}
 const f=el('form','tk-form');
 const lab=el('label',null,(isOwner?'Giao việc cho Friday':'Gửi yêu cầu cho Friday')+' · dự án '+cur.id);
 const ta=el('textarea');ta.required=true;ta.rows=3;ta.placeholder='Ví dụ: ra xong phần mặt đứng '+cur.id+' trong tuần';lab.append(ta);
 const lab2=el('label',null,'Hạn');const due=el('input');due.type='date';lab2.append(due);
 const btn=el('button','go',isOwner?'Giao việc':'Gửi yêu cầu');btn.type='submit';
 const msg=el('p','hint');
 f.append(lab,lab2,btn,msg);
 f.addEventListener('submit',async e=>{e.preventDefault();const job=ta.value.trim();if(!job)return;btn.disabled=true;msg.textContent='Đang lưu…';
  const id='VP-'+Date.now().toString(36).toUpperCase();
  try{if(isOwner){await db.doc('phieu/'+id).set({du_an:cur.id,nguoi_lam:o.id,job,han:due.value||'',trang_thai:'Chờ nhận',nguon:'văn phòng ảo',tao_luc:new Date().toISOString()});msg.textContent='Đã giao. Friday nhận ở lần chạy kế tiếp, hoặc nhắn "Friday, nhận việc mới" trong chat.';}
   else{if(!meId)throw 0;const ref=db.doc('yeu_cau/'+meId);let ds=[];try{const sn=await ref.get();if(sn.exists)ds=[...(sn.data().ds||[])];}catch{}
    ds.push({id,du_an:cur.id,job,han:due.value||'',tao_luc:new Date().toISOString()});await ref.set({ds});msg.textContent='Đã gửi yêu cầu cho Friday. Sếp và Friday sẽ thấy yêu cầu này.';}
   ta.value='';due.value='';}
  catch{msg.textContent='Chưa gửi được. Anh/chị cần được mời với quyền dùng (không chỉ xem) trang này.';}
  btn.disabled=false;});
 box.append(f);detail.append(box);}
function fillList(o,list){list.replaceChildren();const ks=mine(o.id);
 if(!ks.length){list.append(el('p','hint',o.id==='fri'?'Chưa có phiếu nào ở '+cur.id+'.':'Đang rảnh, chưa có việc Friday giao.'));return;}
 for(const k of ks.slice(0,6)){const it=el('div','tk');
  const head=el('div','tk-h');head.append(el('strong',null,k.job),el('span','tk-st st-'+(STATE_OF[k.trang_thai]??'idle'),k.trang_thai));
  const meta=el('p','tk-m',(o.id==='fri'?'':k.du_an+' · ')+(k.ma_phieu||k.id)+' · '+fmt(k.tao_luc)+(k.han?' · hạn '+k.han:''));
  it.append(head,meta);
  if(k.mo_ta)it.append(el('p','tk-m',k.mo_ta));
  {const u=(chatLink(k.link_chat)||chatLink((chatsOf(duan[k.du_an]).find(c=>c.ten===k.chat)||chatsOf(duan[k.du_an]).find(c=>chatLink(c.link))||{}).link));if(u)it.append(chatA(u,'Mở đoạn chat ↗'));}
  if(k.cau_hoi&&!k.tra_loi&&db){const q=el('div','tk-q');q.append(el('p',null,'Hỏi: '+k.cau_hoi));const inp=el('input');inp.placeholder='Trả lời của anh';const b=el('button','go','Gửi');b.type='button';b.onclick=async()=>{if(!inp.value.trim())return;b.disabled=true;try{await db.doc('phieu/'+k.id).update({tra_loi:inp.value.trim(),tra_loi_luc:new Date().toISOString()});}catch{b.disabled=false;}};q.append(inp,b);it.append(q);}
  else if(k.cau_hoi)it.append(el('p','tk-m','Hỏi: '+k.cau_hoi+' → '+k.tra_loi));
  if(k.trang_thai==='Chờ sếp duyệt'&&db){const r=el('div','tk-a');const ok=el('button','go','Duyệt');ok.type='button';const no=el('button','back','Trả lại');no.type='button';
   ok.onclick=async()=>{ok.disabled=no.disabled=true;try{await db.doc('phieu/'+k.id).update({trang_thai:'Sếp đã duyệt',duyet_luc:new Date().toISOString()});}catch{ok.disabled=no.disabled=false;}};
   no.onclick=async()=>{ok.disabled=no.disabled=true;try{await db.doc('phieu/'+k.id).update({trang_thai:'Sếp trả lại',duyet_luc:new Date().toISOString()});}catch{ok.disabled=no.disabled=false;}};
   r.append(ok,no);it.append(r);}
  list.append(it);}}
function refreshLive(){drawRooms();drawProjects();drawCrew();drawScene();document.querySelectorAll('[data-member]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.member===sel)));document.querySelectorAll('.label').forEach(x=>x.classList.toggle('selected',x.dataset.id===sel));
 const n=tickets.filter(k=>k.trang_thai==='Chờ nhận').length,w=tickets.filter(k=>k.trang_thai==='Chờ sếp duyệt'||(k.cau_hoi&&!k.tra_loi)).length;
 document.querySelector('#inbox').textContent=n||w?('Chờ nhận '+n+' · Chờ anh '+w):'Không có việc chờ';
 const o=people.find(x=>x.id===sel);const list=document.querySelector('#tk-list');
 if(o&&list&&!detail.contains(document.activeElement))pick(sel);else if(o&&list)fillList(o,list);}
render('proj');
(async()=>{try{db=window.claude?.use?await window.claude.use('db'):null;}catch{db=null;}
 if(!db){dbState='off';if(sel!=='proj')pick(sel);return;}
 dbState='on';document.querySelector('#inbox').textContent='Đang tải phiếu…';
 db.collection('phieu').onSnapshot(s=>{tickets=s.docs.map(d=>({id:d.id,...d.data()}));refreshLive();},()=>{document.querySelector('#inbox').textContent='Không tải được phiếu';});})();

(()=>{const ib=document.querySelector('#inbox');ib.setAttribute('role','button');ib.setAttribute('tabindex','0');ib.style.cursor='pointer';ib.title='Mở việc đang chờ';
 const go=()=>{const k=tickets.find(k=>(k.cau_hoi&&!k.tra_loi)||k.trang_thai==='Chờ sếp duyệt')||tickets.find(k=>k.trang_thai==='Chờ nhận');if(!k)return;
  const pr=projects.find(p=>p.id===k.du_an);if(pr)cur=pr;render(k.nguoi_lam);setTimeout(()=>{const t=document.querySelector('.tk-q input, .tk-a .go')||document.querySelector('#tk-list');if(t){t.scrollIntoView({behavior:'smooth',block:'center'});if(t.focus)t.focus();}},50);};
 ib.addEventListener('click',go);ib.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go();}});})();

// ---------- tiến độ dự án ----------
function openOf(pid){return tickets.filter(k=>k.du_an===pid&&ACTIVE(k));}
function prjStatus(pr){const d=duan[pr.id],op=openOf(pr.id),wait=op.filter(k=>k.trang_thai==='Chờ sếp duyệt'||(k.cau_hoi&&!k.tra_loi)).length;
 if(wait)return{tone:'wait',text:'Chờ anh '+wait+' · '+op.length+' phiếu mở'};
 if(op.length)return{tone:'run',text:'Đang làm · '+op.length+' phiếu mở'};
 if(d)return{tone:'idle',text:(d.tien_do!=null?d.tien_do+'% · ':'')+'cập nhật '+fmt(d.cap_nhat_luc)};
 return{tone:'none',text:'Chưa có phiếu'};}
function projDetail(){const d=duan[cur.id];detail.replaceChildren();
 detail.append(el('p','eyebrow','Dự án đang xem'),el('h2',null,cur.name),el('p','muted',cur.phase));
 const lk=d&&typeof d.link_drive==='string'&&d.link_drive.startsWith('https://')?d.link_drive:null;if(lk){const A=el('a','drive','Mở thư mục Google Drive ↗');A.href=lk;A.target='_blank';A.rel='noopener';detail.append(A);}else detail.append(el('p','tk-m','Chưa có link Google Drive'));
 const chats=chatsOf(d);const cbox=el('div','tk-list');cbox.append(el('p','eyebrow','Đoạn chat của dự án ('+chats.length+')'));
 if(!chats.length)cbox.append(el('p','tk-m','Chưa gắn đoạn chat nào.'));
 chats.forEach((c,i)=>{const it=el('div','tk');const h=el('div','tk-h');h.append(el('strong',null,c.ten||('Chat '+(i+1))));if(c.may)h.append(el('span','tk-st',c.may));it.append(h);
  const u=chatLink(c.link);if(u)it.append(chatA(u,'Mở ↗'));else if(c.session)it.append(el('p','tk-m','Phiên Claude Code · session ID: '+c.session+' (mở trong app Claude Desktop trên '+(c.may||'máy làm việc')+')'));
  if(db&&isOwner&&!c.cu){const x=el('button','back','Gỡ');x.type='button';x.onclick=async()=>{const ds=(d.chats||[]).filter((_,j)=>j!==i-(chatsOf(d).length-(d.chats||[]).length));try{await db.doc('du_an/'+cur.id).set({...d,chats:ds,cap_nhat_luc:new Date().toISOString()});}catch{}};it.append(x);}
  cbox.append(it);});
 detail.append(cbox);
 if(db&&isOwner){const f=el('form','tk-form');const nm=el('input');nm.type='text';nm.placeholder='Tên đoạn chat (vd: Bản vẽ P2, Render, Sửa góp ý Thông)';const inp=el('input');inp.type='text';inp.placeholder='Link https://claude.ai/... hoặc session ID';const mc=el('select');for(const m of ['PC HOT','PC Bình','Khác']){const o=el('option',null,m);o.value=m;mc.append(o);}mc.style.cssText='background:#17181b;border:1px solid var(--line);border-radius:8px;color:var(--ink);padding:8px;font-size:16px';
  const bt=el('button','go','Thêm đoạn chat');bt.type='submit';const ms=el('p','hint');f.append(nm,inp,mc,bt,ms);
  f.addEventListener('submit',async e=>{e.preventDefault();const v=inp.value.trim();const isId=/^[A-Za-z0-9_-]{8,80}$/.test(v);if(!chatLink(v)&&!isId){ms.textContent='Dán link https://claude.ai/... hoặc session ID';return;}bt.disabled=true;
   const base=duan[cur.id]||{ten:cur.name,giai_doan:cur.phase};const ds=[...(base.chats||[]),{ten:nm.value.trim()||('Chat '+(chatsOf(base).length+1)),link:chatLink(v)?v:'',session:isId?v:'',may:mc.value,tao_luc:new Date().toISOString()}];
   try{await db.doc('du_an/'+cur.id).set({...base,chats:ds,cap_nhat_luc:new Date().toISOString()});ms.textContent='Đã thêm.';}catch{ms.textContent='Chưa lưu được.';}bt.disabled=false;});
  detail.append(f);}
 const ps=prjStatus(cur);const b=el('span','badge');const dt=el('span','dot '+(ps.tone==='wait'?'wait':ps.tone==='run'?'':'idle'));b.append(dt,document.createTextNode(ps.text));detail.append(b);
 if(d){detail.append(el('h3',null,'Đang tới đâu'),el('p','copy',d.buoc_hien_tai||''));
  if(d.tien_do!=null){const bar=el('div','pbar');const f=el('span');f.style.width=Math.max(0,Math.min(100,+d.tien_do))+'%';bar.append(f);detail.append(bar,el('p','tk-m',d.tien_do+'%'+(d.tien_do_mo_ta?' · '+d.tien_do_mo_ta:'')));}
  const sp=el('div','spec');const a1=el('div');a1.append(el('strong',null,'Việc tiếp theo'),document.createTextNode(d.viec_tiep||'—'));const a2=el('div');a2.append(el('strong',null,'Cần anh'),document.createTextNode(d.can_sep||'Không có'));const a3=el('div');a3.append(el('strong',null,'Cập nhật'),document.createTextNode(fmt(d.cap_nhat_luc)+(d.may?' · '+d.may:'')));sp.append(a1,a2,a3);detail.append(sp);}
 else detail.append(el('p','copy','Friday chưa ghi tiến độ cho dự án này. Giao việc cho Friday ở dự án này để bắt đầu theo dõi.'));
 const op=openOf(cur.id);const box=el('div','live');box.append(el('h3',null,'Phiếu đang mở ('+op.length+')'));
 if(!op.length)box.append(el('p','hint','Không có phiếu đang mở.'));
 for(const k of op){const it=el('div','tk');const h=el('div','tk-h');const who=(ALL.find(p=>p.id===k.nguoi_lam)||{}).name||k.nguoi_lam;h.append(el('strong',null,k.job),el('span','tk-st st-'+(STATE_OF[k.trang_thai]??'idle'),k.trang_thai));it.append(h,el('p','tk-m',who+' · '+(k.ma_phieu||k.id)+(k.han?' · hạn '+k.han:'')));{const u=(chatLink(k.link_chat)||chatLink((chatsOf(duan[k.du_an]).find(c=>c.ten===k.chat)||chatsOf(duan[k.du_an]).find(c=>chatLink(c.link))||{}).link));if(u){const A=chatA(u,'Mở đoạn chat ↗');A.onclick=e=>e.stopPropagation();it.append(A);}}it.style.cursor='pointer';it.onclick=()=>pick(k.nguoi_lam);box.append(it);}
 detail.append(box);}
(async()=>{for(let i=0;i<40&&!db;i++)await new Promise(r=>setTimeout(r,250));if(!db)return;
 db.collection('du_an').onSnapshot(s=>{duan={};s.docs.forEach(d=>duan[d.id]=d.data());syncProjects();drawProjects();if(sel==='proj'&&!detail.contains(document.activeElement))projDetail();},()=>{});})();

function syncProjects(){for(const [id,d] of Object.entries(duan)){if(!/^[A-Z0-9_-]{2,12}$/.test(id))continue;let p=projects.find(x=>x.id===id);
 if(!p){const idle=T('idle','Rảnh','Chưa có việc','Friday chưa chia việc.','—','Chờ Friday');p={id,name:d.ten||id,phase:d.giai_doan||'',real:true,goal:'',copy:'',out:'—',decide:'—',tasks:Object.fromEntries([...ORDER,...QH].map(r=>[r,idle])),room:'kt'};projects.push(p);}
 if(d.phong==='qh'||d.phong==='kt')p.room=d.phong;
 else{if(d.ten)p.name=d.ten;if(d.giai_doan)p.phase=d.giai_doan;}}}

// ---------- yêu cầu từ người được mời ----------
function reqFor(pid){const out=[];for(const [uid,d] of Object.entries(reqs))for(const r of (d.ds||[]))if(r.du_an===pid)out.push({...r,by:uid});return out.sort((a,b)=>(b.tao_luc||'').localeCompare(a.tao_luc||''));}
async function setName(span,uid){try{const ps=await userNs.profiles([uid]);span.textContent=(ps[uid]&&ps[uid].name)||'người được mời';}catch{span.textContent='người được mời';}}
(async()=>{try{userNs=window.claude?.use?await window.claude.use('user'):null;}catch{userNs=null;}
 if(userNs){try{isOwner=(await userNs.isOwner())??true;}catch{}try{meId=await userNs.id();}catch{}}
 for(let i=0;i<40&&!db;i++)await new Promise(r=>setTimeout(r,250));if(!db)return;
 if(sel!=='proj')pick(sel);
 db.collection('yeu_cau').onSnapshot(s=>{reqs={};s.docs.forEach(d=>reqs[d.id]=d.data());const n=Object.values(reqs).reduce((a,d)=>a+(d.ds||[]).filter(r=>!r.phieu).length,0);
  const ib=document.querySelector('#inbox');if(n&&isOwner)ib.textContent=ib.textContent.replace(/ · Yêu cầu mới \d+$/,'')+' · Yêu cầu mới '+n;
  if(sel==='fri'&&!detail.contains(document.activeElement))pick('fri');},()=>{});})();

// ---------- phòng ----------
function roomCount(r){return projects.filter(p=>p.room===r&&prjStatus(p).tone!=='none').length;}
function drawRooms(){let t=document.querySelector('#rooms');if(!t){const h=document.querySelector('.scene-head');t=document.createElement('div');t.id='rooms';t.className='rooms';t.setAttribute('role','group');t.setAttribute('aria-label','Chọn phòng');h.after(t);}t.replaceChildren(...Object.entries(ROOMS).map(([k,v])=>{const b=document.createElement('button');b.type='button';b.className='room';b.setAttribute('aria-pressed',String(k===room));const n=roomCount(k);b.textContent=v+(n?' · '+n:'');b.onclick=()=>{if(k!==room){setRoom(k);render('proj');}};return b;}));}
function setRoom(r,keep){room=r;people=ALL.filter(o=>o.room==='all'||o.room===room);if(!keep&&cur.room!==room){const l=projects.filter(p=>p.room===room).sort((a,b)=>pRank(a)-pRank(b)||pTime(b).localeCompare(pTime(a)));if(l.length)cur=l[0];}}
