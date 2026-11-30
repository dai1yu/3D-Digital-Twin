import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime

st.set_page_config(
    page_title="智能工厂数字孪生平台",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 隐藏 Streamlit 默认边距和工具栏，让页面更接近工业数字孪生大屏
st.markdown("""
<style>
    #MainMenu, footer, header, [data-testid="stToolbar"] {visibility: hidden;}
    .stApp {background: #06121b;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    iframe {border: 0;}
</style>
""", unsafe_allow_html=True)

html = r"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>智能工厂数字孪生平台</title>
<style>
*{box-sizing:border-box}
html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#06121b;color:#d8fbff;
font-family:"Microsoft YaHei",Arial,sans-serif}
:root{--cyan:#16d9df;--blue:#168ba8;--line:rgba(26,220,230,.48);--panel:rgba(3,24,34,.82)}
#app{position:relative;width:100vw;height:100vh;min-height:680px;overflow:hidden;background:
radial-gradient(ellipse at 50% 48%,rgba(0,111,132,.23),transparent 55%),
linear-gradient(180deg,#061724 0%,#06121b 100%)}
#scene{position:absolute;inset:0;width:100%;height:100%;z-index:0}
.topbar{position:absolute;z-index:5;left:0;right:0;top:0;height:66px;
background:linear-gradient(180deg,rgba(3,19,29,.97),rgba(3,19,29,.48));
border-bottom:1px solid rgba(31,214,224,.35);display:flex;align-items:center;justify-content:space-between;padding:0 24px}
.brand{font-size:23px;font-weight:700;letter-spacing:5px;color:#dffcff;text-shadow:0 0 15px #00d9e9}
.brand small{display:block;font-size:9px;letter-spacing:3px;color:#56b8c4;margin-top:3px;font-weight:400}
.top-actions{display:flex;align-items:center;gap:10px}
.top-btn{border:1px solid rgba(31,219,226,.55);background:rgba(0,128,145,.18);color:#9ffaff;
padding:9px 16px;cursor:pointer;letter-spacing:1px;clip-path:polygon(8px 0,100% 0,100% calc(100% - 8px),calc(100% - 8px) 100%,0 100%,0 8px)}
.top-btn.active,.top-btn:hover{background:rgba(0,205,210,.35);box-shadow:0 0 14px rgba(0,224,230,.28)}
.clock{font-size:12px;color:#83cbd2;margin-left:12px;min-width:145px;text-align:right}
.panel{position:absolute;z-index:3;width:265px;background:linear-gradient(135deg,rgba(3,26,37,.92),rgba(3,18,29,.77));
border:1px solid var(--line);box-shadow:0 0 20px rgba(0,207,222,.10),inset 0 0 22px rgba(0,150,170,.08);
padding:14px 14px 12px;backdrop-filter:blur(8px)}
.panel:before,.panel:after{content:"";position:absolute;width:35px;height:2px;background:var(--cyan);box-shadow:0 0 8px var(--cyan)}
.panel:before{left:-1px;top:-1px}.panel:after{right:-1px;bottom:-1px}
.left{left:18px;top:88px;bottom:128px}
.right{right:18px;top:88px;bottom:128px}
.panel-title{font-size:14px;letter-spacing:2px;color:#b8faff;border-bottom:1px solid rgba(38,211,221,.32);
padding:0 0 11px;margin-bottom:12px;display:flex;justify-content:space-between;align-items:center}
.panel-title span{font-size:10px;color:#5bcbd3;letter-spacing:1px}
.section-label{font-size:11px;color:#57c8d1;margin:13px 0 8px;display:flex;align-items:center;gap:8px}
.section-label:before{content:"";width:5px;height:5px;background:#19dce2;box-shadow:0 0 8px #19dce2}
.device{display:flex;justify-content:space-between;align-items:center;padding:9px 8px;margin:5px 0;
border:1px solid rgba(27,170,185,.18);background:rgba(12,73,86,.18);font-size:11px;color:#b8dfe3;cursor:pointer}
.device:hover,.device.selected{border-color:#14dce3;background:rgba(0,175,190,.22);color:#e1ffff}
.dot{width:7px;height:7px;border-radius:50%;display:inline-block;margin-right:7px;background:#23e7a5;box-shadow:0 0 8px #23e7a5}
.dot.warn{background:#ffba45;box-shadow:0 0 8px #ffba45}
.dot.off{background:#768a91;box-shadow:none}
.status{color:#39e9bd;font-size:10px}
.status.warn{color:#ffc15b}
.metric-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.metric{padding:10px 8px;background:rgba(10,72,86,.28);border:1px solid rgba(27,184,195,.23);min-height:67px}
.metric label{display:block;color:#6dbbc4;font-size:10px;margin-bottom:7px}
.metric strong{font-size:19px;color:#d7ffff;font-weight:500}
.metric em{font-size:9px;color:#4de0d9;font-style:normal;margin-left:3px}
.bar-row{margin:11px 0;font-size:10px;color:#8ecbd0;display:grid;grid-template-columns:58px 1fr 34px;gap:7px;align-items:center}
.bar{height:6px;background:rgba(125,190,197,.18);overflow:hidden}
.bar i{display:block;height:100%;background:linear-gradient(90deg,#087c9b,#22e6d9);box-shadow:0 0 8px #14cfd9}
.ring-wrap{display:flex;align-items:center;gap:13px;padding:8px 2px}
.ring{width:86px;height:86px;border-radius:50%;display:grid;place-items:center;background:conic-gradient(#14d9db 0 76%,#16667a 76% 100%);position:relative}
.ring:after{content:"";position:absolute;inset:8px;background:#09202a;border-radius:50%}
.ring b{z-index:1;font-size:19px;color:#e1ffff;font-weight:500}
.ring-info{font-size:10px;color:#7fc4cb;line-height:2}
.ring-info strong{font-size:17px;color:#dfffff}
.bottom{position:absolute;z-index:4;left:18px;right:18px;bottom:16px;height:98px;display:grid;grid-template-columns:1.2fr 1fr 1fr 1fr 1.2fr;gap:10px}
.bottom-card{border:1px solid rgba(27,208,218,.4);background:linear-gradient(135deg,rgba(3,28,39,.93),rgba(3,17,28,.78));
padding:12px 15px;position:relative;overflow:hidden}
.bottom-card:after{content:"";position:absolute;left:0;bottom:0;height:2px;width:100%;background:linear-gradient(90deg,transparent,#13dce2,transparent)}
.bottom-card label{display:block;color:#68b9c1;font-size:10px;margin-bottom:9px}
.bottom-card strong{font-size:23px;color:#d9ffff;font-weight:500}
.bottom-card small{font-size:10px;color:#44d8c9;margin-left:5px}
.bottom-card .spark{float:right;color:#1cd8d8;font-size:23px;opacity:.8}
.corner{position:absolute;z-index:2;color:rgba(52,203,214,.7);font-size:10px;letter-spacing:2px}
.c1{top:76px;left:50%;transform:translateX(-50%)}
.c2{bottom:126px;left:50%;transform:translateX(-50%)}
.modal-mask{display:none;position:absolute;z-index:10;inset:0;background:rgba(0,8,15,.68);align-items:center;justify-content:center}
.modal-mask.show{display:flex}.modal{width:min(520px,90vw);border:1px solid #16d9df;background:linear-gradient(145deg,#082b38,#061722);box-shadow:0 0 35px #087b8a;padding:18px}
.modal-head{display:flex;justify-content:space-between;align-items:center;color:#cfffff;border-bottom:1px solid rgba(22,217,223,.35);padding-bottom:12px}
.close-btn{background:transparent;color:#8ffaff;border:1px solid #168ba8;padding:5px 10px;cursor:pointer}
.modal-body{font-size:13px;line-height:2;color:#a9dce1;padding-top:12px}.modal-body button{margin:6px 8px 0 0}
.modal-body .action{border:1px solid #16d9df;background:rgba(0,160,175,.18);color:#cfffff;padding:8px 12px;cursor:pointer}
.tooltip{position:absolute;z-index:11;left:50%;top:50%;transform:translate(-50%,-50%);padding:16px 24px;
background:rgba(3,35,44,.94);border:1px solid #16d9df;box-shadow:0 0 20px #087b8a;display:none;font-size:13px}
.tooltip.show{display:block}
@media(max-width:900px){
 .panel{width:220px}.left{left:8px}.right{right:8px}
 .bottom{left:8px;right:8px;gap:5px}.bottom-card{padding:9px 7px}
 .bottom-card strong{font-size:17px}.brand{font-size:17px}
}
</style>
</head>
<body>
<div id="app">
<canvas id="scene"></canvas>
<div class="topbar">
  <div class="brand">智能工厂数字孪生平台<small>INTELLIGENT FACTORY DIGITAL TWIN PLATFORM</small></div>
  <div class="top-actions">
    <button class="top-btn" id="autoBtn" onclick="toggleAuto()">缺陷检测</button>
    <button class="top-btn" id="feedBtn" onclick="toggleFeed()">零件检测</button>
    <button class="top-btn" onclick="openPanel('monitor')">数据监测</button>
    <button class="top-btn" id="patrolBtn" onclick="togglePatrol()">设备巡检</button>
    <button class="top-btn" onclick="resetCameraView()">视角复位</button>
    <div class="clock" id="clock"></div>
  </div>
</div>

<div class="corner c1">FACTORY 3D VISUALIZATION　/　数字工厂场景</div>
<div class="panel left">
  <div class="panel-title">设备运行监控 <span>DEVICE MONITOR</span></div>
  <div class="section-label">生产线设备列表</div>
  <div class="device selected" onclick="selectDevice(this,'数控加工中心 A01')"><span><i class="dot"></i>数控加工中心 A01</span><b class="status">运行中</b></div>
  <div class="device" onclick="selectDevice(this,'数控车床 B02')"><span><i class="dot"></i>数控车床 B02</span><b class="status">运行中</b></div>
  <div class="device" onclick="selectDevice(this,'智能机械臂 C03')"><span><i class="dot warn"></i>智能机械臂 C03</span><b class="status warn">待机</b></div>
  <div class="device" onclick="selectDevice(this,'自动传送线 D04')"><span><i class="dot"></i>自动传送线 D04</span><b class="status">运行中</b></div>
  <div class="device" onclick="selectDevice(this,'检测工作站 E05')"><span><i class="dot off"></i>检测工作站 E05</span><b class="status">离线</b></div>
  <div class="device" onclick="selectDevice(this,'立式加工中心 F06')"><span><i class="dot"></i>立式加工中心 F06</span><b class="status">运行中</b></div>
  <div class="device" onclick="selectDevice(this,'高速钻攻中心 G07')"><span><i class="dot"></i>高速钻攻中心 G07</span><b class="status">运行中</b></div>
  <div class="device" onclick="selectDevice(this,'精密铣削中心 H08')"><span><i class="dot warn"></i>精密铣削中心 H08</span><b class="status warn">待机</b></div>
  <div class="section-label">设备实时参数</div>
  <div class="metric-grid">
    <div class="metric"><label>主轴转速</label><strong id="rpm">3200</strong><em>rpm</em></div>
    <div class="metric"><label>主轴负载</label><strong id="load">68</strong><em>%</em></div>
    <div class="metric"><label>设备温度</label><strong id="temp">36.5</strong><em>℃</em></div>
    <div class="metric"><label>运行时长</label><strong>08:26</strong><em>h</em></div>
  </div>
  <div class="section-label">设备运行状态</div>
  <div class="bar-row"><span>运行时间</span><div class="bar"><i style="width:86%"></i></div><b>86%</b></div>
  <div class="bar-row"><span>加工进度</span><div class="bar"><i style="width:72%"></i></div><b>72%</b></div>
  <div class="bar-row"><span>健康指数</span><div class="bar"><i style="width:96%"></i></div><b>96%</b></div>
  <div class="section-label">机械臂 / 工人协同状态</div><div class="device"><span><i class="dot warn" id="robotDot"></i>机械臂 C03</span><b class="status warn" id="robotState">待机</b></div><div class="device"><span><i class="dot"></i>现场工人 W01</span><b class="status" id="workerState">待命</b></div><div class="section-label">视觉检测摄像头</div>
  <div class="device" id="cameraStatus"><span><i class="dot"></i>传送带工业相机 CAM-01</span><b class="status" id="camState">在线</b></div>
  <div class="metric-grid">
    <div class="metric"><label>检测状态</label><strong id="detectState" style="font-size:15px">待检测</strong></div>
    <div class="metric"><label>当前识别数</label><strong id="detectCount">0</strong><em>件</em></div>
  </div>
</div>

<div class="panel right">
  <div class="panel-title">生产数据分析 <span>DATA ANALYSIS</span></div>
  <div class="section-label">生产运行总览</div>
  <div class="ring-wrap"><div class="ring"><b>93.8%</b></div><div class="ring-info">设备综合运行率<br><strong>正常运行</strong><br>生产线状态良好</div></div>
  <div class="section-label">关键生产指标</div>
  <div class="metric-grid">
    <div class="metric"><label>今日产量</label><strong id="output">1,286</strong><em>件</em></div>
    <div class="metric"><label>合格数量</label><strong id="goodCount">1,264</strong><em>件</em></div>
    <div class="metric"><label>不良品数</label><strong id="badCount">22</strong><em>件</em></div>
    <div class="metric"><label>合格率</label><strong id="yieldRate">98.3</strong><em>%</em></div>
  </div>
  <div class="section-label">产线汇总（模块化）</div><div class="metric-grid"><div class="metric"><label>并行产线</label><strong id="lineCount">2</strong><em>条</em></div><div class="metric"><label>综合在制品</label><strong id="wipCount">8</strong><em>件</em></div></div><div class="section-label">缺陷分拣统计</div><div class="metric-grid"><div class="metric"><label>缺件数量</label><strong id="missingCount">8</strong><em>件</em></div><div class="metric"><label>废品暂存区</label><strong id="rejectBinCount">0</strong><em>件</em></div></div><div class="section-label">能源消耗监测</div>
  <div class="bar-row"><span>电力</span><div class="bar"><i style="width:72%"></i></div><b>72%</b></div>
  <div class="bar-row"><span>压缩空气</span><div class="bar"><i style="width:48%"></i></div><b>48%</b></div>
  <div class="bar-row"><span>冷却液</span><div class="bar"><i style="width:35%"></i></div><b>35%</b></div>
  <div class="section-label">实时分拣记录</div><div id="sortLog" style="font-size:10px;color:#8ecbd0;line-height:2.1">等待首件进入视觉检测区…</div>
</div>

<div class="bottom">
 <div class="bottom-card"><label>当前生产任务</label><strong>加工任务 #0826</strong><span class="spark">▰</span></div>
 <div class="bottom-card"><label>设备总数 / 在线设备</label><strong>30 / 28</strong><small>台</small></div>
 <div class="bottom-card"><label>今日生产数量</label><strong id="bottomOutput">1,286</strong><small>件</small></div>
 <div class="bottom-card"><label>平均加工效率</label><strong>96.8</strong><small>%</small></div>
 <div class="bottom-card"><label>系统运行状态</label><strong id="systemState" style="color:#39e8b6">正常</strong><small>双线协同运行</small></div>
</div>
<div class="modal-mask" id="modalMask" onclick="closePanel(event)">
 <div class="modal" onclick="event.stopPropagation()">
  <div class="modal-head"><b id="modalTitle">模块详情</b><button class="close-btn" onclick="closePanel()">✕</button></div>
  <div id="modalBody" class="modal-body"></div>
 </div>
</div>
<div class="tooltip" id="toast"></div>
</div>

<script type="importmap">
{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js"}}
</script>
<script type="module">
import * as THREE from 'three';
import { OrbitControls } from 'https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/controls/OrbitControls.js';

const canvas=document.querySelector('#scene');
const renderer=new THREE.WebGLRenderer({canvas,antialias:true,alpha:true});
renderer.setPixelRatio(Math.min(devicePixelRatio,1.65));
renderer.setSize(innerWidth,innerHeight);
renderer.shadowMap.enabled=true;
renderer.shadowMap.type=THREE.PCFSoftShadowMap;
renderer.toneMapping=THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.15;

const scene=new THREE.Scene();
scene.background=new THREE.Color(0x061722);
scene.fog=new THREE.Fog(0x061722,24,65);
const camera=new THREE.PerspectiveCamera(43,innerWidth/innerHeight,.1,150);
camera.position.set(27,20,34);
const controls=new OrbitControls(camera,renderer.domElement);
controls.target.set(1.5,1.1,1.0);
controls.enableDamping=true;
controls.enablePan=true;
controls.minDistance=10;controls.maxDistance=68;
controls.maxPolarAngle=Math.PI*.48;
const defaultCameraPosition=new THREE.Vector3(27,20,34);
window.addEventListener('reset-twin-camera',()=>{
 camera.position.copy(defaultCameraPosition);controls.target.set(6,1,0);controls.update();
});

scene.add(new THREE.HemisphereLight(0x9eefff,0x14252d,2.0));
const key=new THREE.DirectionalLight(0xffffff,2.3);
key.position.set(10,22,12);key.castShadow=true;scene.add(key);
const cyanLight=new THREE.PointLight(0x00d9e8,32,35);cyanLight.position.set(-8,7,0);scene.add(cyanLight);
const blueLight=new THREE.PointLight(0x087bff,22,30);blueLight.position.set(8,5,-8);scene.add(blueLight);

const mat=(color,metalness=.25,roughness=.55,emissive=0x000000)=>new THREE.MeshStandardMaterial({color,metalness,roughness,emissive});
const floorMat=new THREE.MeshStandardMaterial({color:0x555b5c,metalness:.04,roughness:.96});
const floor=new THREE.Mesh(new THREE.PlaneGeometry(80,44),floorMat);
floor.rotation.x=-Math.PI/2;floor.position.y=-.08;floor.receiveShadow=true;scene.add(floor);
const grid=new THREE.GridHelper(72,72,0x536365,0x414c4e);grid.position.y=-.045;scene.add(grid);
// 水泥地面接缝、磨损污渍与黄色安全通道线
const floorDetail=mat(0x777b78,.02,.98), stainMat=new THREE.MeshBasicMaterial({color:0x303638,transparent:true,opacity:.20});
for(let z=-16;z<=16;z+=4) box(scene,0,-.025,z,76,.012,.025,floorDetail,false);
for(let x=-30;x<=30;x+=6) box(scene,x,-.024,0,.025,.012,40,floorDetail,false);
const safetyYellow=new THREE.MeshStandardMaterial({color:0xe6b52b,roughness:.88});
for(const z of [-14.8,12.9]) box(scene,0,-.012,z,65,.018,.12,safetyYellow,false);
for(const x of [-15.2,15.2]) box(scene,x,-.01,-1,.12,.018,31,safetyYellow,false);
for(let i=0;i<28;i++){const stain=new THREE.Mesh(new THREE.CircleGeometry(.18+(i%4)*.08,18),stainMat);stain.rotation.x=-Math.PI/2;stain.position.set(-29+(i*11%58),-.008,-17+(i*7%34));stain.scale.y=.55;scene.add(stain);}

function box(parent,x,y,z,w,h,d,material,cast=true){
 const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),material);
 m.position.set(x,y,z);m.castShadow=cast;m.receiveShadow=true;parent.add(m);return m;
}
const dark=mat(0x182d37,.7,.35),steel=mat(0x819aa2,.75,.28),white=mat(0xc4d4d5,.35,.38);
const green=mat(0x087e69,.45,.4),glass=new THREE.MeshStandardMaterial({color:0x0a7180,metalness:.25,roughness:.16,transparent:true,opacity:.55});
const yellow=mat(0xf0aa24,.45,.4),glow=mat(0x00cbd8,.3,.25,0x006b77);

const rubberMachine=mat(0x111a20,.15,.78),machineWhite=mat(0xb9c7cb,.62,.3),
      trimMachine=mat(0x657a82,.82,.22),screenMat=mat(0x061923,.3,.18),
      screenGlow=mat(0x087b8b,.25,.18,0x075e70);
const machineDynamics=[];
function makeMachine(x,z,label){
  const g=new THREE.Group();g.position.set(x,0,z);scene.add(g);
  box(g,0,.38,0,3.9,.72,2.95,dark);
  box(g,0,.78,0,3.65,.16,2.72,steel);
  for(const a of [-1.48,1.48])for(const b of [-1.05,1.05]){
    box(g,a,.12,b,.48,.24,.48,dark);
    const foot=new THREE.Mesh(new THREE.CylinderGeometry(.16,.19,.12,20),rubberMachine);
    foot.position.set(a,.04,b);g.add(foot);
  }
  box(g,0,2.02,0,3.48,2.35,2.48,machineWhite);
  box(g,0,3.23,0,3.58,.16,2.58,steel);
  box(g,0,.93,0,3.55,.16,2.58,dark);
  // 正面观察门与金属门框
  const doorGlass=box(g,0,2.02,1.265,2.72,1.68,.055,glass,false);
  box(g,-1.39,2.02,1.31,.13,1.88,.13,steel);
  box(g,1.39,2.02,1.31,.13,1.88,.13,steel);
  box(g,0,2.91,1.31,2.86,.12,.13,steel);
  box(g,0,1.12,1.31,2.86,.12,.13,steel);
  box(g,0,2.02,1.35,.055,1.68,.08,dark);
  for(const a of [-.13,.13]){
    box(g,a,1.98,1.43,.045,.42,.08,trimMachine);
    const latch=new THREE.Mesh(new THREE.CylinderGeometry(.055,.055,.07,16),dark);
    latch.rotation.x=Math.PI/2;latch.position.set(a,2.02,1.48);g.add(latch);
  }
  // 加工舱内部的工作台、主轴和刀柄
  box(g,0,1.22,.42,1.95,.18,1.12,dark);
  box(g,0,1.34,.28,1.45,.10,.72,steel);
  const spindle=new THREE.Mesh(new THREE.CylinderGeometry(.22,.28,.68,28),trimMachine);
  spindle.position.set(0,2.38,-.18);g.add(spindle);
  const spindleNose=new THREE.Mesh(new THREE.CylinderGeometry(.11,.15,.26,24),dark);
  spindleNose.position.set(0,1.91,-.18);g.add(spindleNose);
  // 左侧散热格栅
  box(g,-1.79,2.0,-.28,.06,1.25,1.25,dark);
  for(let i=0;i<8;i++)box(g,-1.835,1.48+i*.145,-.28,.035,.045,1.0,steel,false);
  // 右侧电控柜、触摸屏和实体按钮
  box(g,1.92,1.95,.05,.48,2.05,2.42,dark);
  box(g,1.92,2.08,1.29,.40,.78,.055,steel);
  box(g,1.92,2.08,1.325,.32,.60,.025,screenMat,false);
  box(g,1.92,2.08,1.344,.26,.48,.012,screenGlow,false);
  for(let i=0;i<3;i++){
    const led=new THREE.Mesh(new THREE.CircleGeometry(.035,12),new THREE.MeshBasicMaterial({color:[0x19e5c0,0xffc34d,0xff5965][i]}));
    led.position.set(1.80+i*.12,1.58,1.34);g.add(led);
  }
  box(g,1.92,1.18,1.30,.32,.38,.08,dark);
  // 顶部警示灯、设备铭牌、检修格栅
  box(g,0,3.36,-.82,.58,.12,.42,dark);
  const beaconBase=new THREE.Mesh(new THREE.CylinderGeometry(.09,.09,.18,18),steel);
  beaconBase.position.set(1.25,3.43,-.75);g.add(beaconBase);
  const beacon=new THREE.Mesh(new THREE.SphereGeometry(.11,16,12),new THREE.MeshStandardMaterial({color:0x27e5a0,emissive:0x087c45}));
  beacon.position.set(1.25,3.58,-.75);g.add(beacon);
  box(g,-.95,.84,1.34,.68,.30,.045,steel,false);
  box(g,-.95,.84,1.37,.54,.12,.018,glow,false);

  // ===== 机床外观精细化：门框紧固件、分区玻璃、密封条 =====
  const boltMat=mat(0xd2dcde,.92,.2), gasket=mat(0x10191d,.12,.78);
  for(const xx of [-1.34,1.34]){
    for(const yy of [1.20,1.48,2.55,2.82]){
      const bolt=new THREE.Mesh(new THREE.CylinderGeometry(.035,.035,.018,12),boltMat);
      bolt.rotation.x=Math.PI/2;bolt.position.set(xx,yy,1.405);g.add(bolt);
      box(g,xx,yy,1.418,.035,.006,.006,gasket,false);
    }
  }
  // 观察窗横向加强筋与内部防护网格
  for(const yy of [1.55,2.05,2.55])box(g,0,yy,1.305,2.62,.025,.018,trimMachine,false);
  for(const xx of [-.86,-.43,.43,.86])box(g,2.02,xx+1.70,1.357,.012,.012,.008,gasket,false);
  // 双门把手底座、弧形拉手与锁扣
  for(const xx of [-.17,.17]){
    const handle=new THREE.Mesh(new THREE.TorusGeometry(.105,.025,8,20,Math.PI),trimMachine);
    handle.rotation.z=Math.PI/2;handle.position.set(xx,2.02,1.47);g.add(handle);
    const lock=new THREE.Mesh(new THREE.CylinderGeometry(.045,.045,.025,16),boltMat);
    lock.rotation.x=Math.PI/2;lock.position.set(xx,1.72,1.43);g.add(lock);
  }
  // 加工舱内虎钳、压板、定位销及刀具夹头
  box(g,-.48,1.47,.38,.16,.20,.72,dark);
  box(g,.48,1.47,.38,.16,.20,.72,dark);
  box(g,0,1.48,.38,.92,.07,.78,trimMachine);
  for(const xx of [-.55,.55]){
    const pin=new THREE.Mesh(new THREE.CylinderGeometry(.045,.045,.16,16),steel);
    pin.position.set(xx,1.60,.38);g.add(pin);
  }
  const collet=new THREE.Mesh(new THREE.CylinderGeometry(.075,.10,.18,20),steel);
  collet.position.set(0,1.75,-.18);g.add(collet);
  const cutter=new THREE.Mesh(new THREE.CylinderGeometry(.025,.018,.22,12),boltMat);
  cutter.position.set(0,1.55,-.18);g.add(cutter);
  // 冷却液喷嘴与软管（细金属弯管）
  const hoseCurve=new THREE.CatmullRomCurve3([
    new THREE.Vector3(-.72,2.45,-.05),new THREE.Vector3(-.88,2.28,.12),
    new THREE.Vector3(-.72,2.05,.28),new THREE.Vector3(-.48,1.92,.36)
  ]);
  const hose=new THREE.Mesh(new THREE.TubeGeometry(hoseCurve,24,.025,8,false),trimMachine);g.add(hose);
  const nozzle=new THREE.Mesh(new THREE.CylinderGeometry(.035,.018,.13,12),dark);
  nozzle.position.set(-.48,1.90,.36);nozzle.rotation.z=-.45;g.add(nozzle);
  // 左侧散热风扇罩、圆形风扇与竖向百叶
  const fan=new THREE.Mesh(new THREE.CylinderGeometry(.34,.34,.08,32),dark);
  fan.rotation.z=Math.PI/2;fan.position.set(-1.84,2.15,-.98);g.add(fan);
  const fanRing=new THREE.Mesh(new THREE.TorusGeometry(.29,.025,8,32),steel);
  fanRing.rotation.y=Math.PI/2;fanRing.position.set(-1.90,2.15,-.98);g.add(fanRing);
  for(let k=0;k<7;k++)box(g,-1.89,1.91+k*.08,-.98,.025,.025,.48,trimMachine,false);
  // 电控柜增加真实按键矩阵、急停旋钮、模式选择开关
  for(let row=0;row<3;row++)for(let col=0;col<4;col++){
    const keycap=box(g,1.77+col*.095,1.82-row*.105,1.375,.065,.065,.025,
      (row===0&&col===0)?glow:trimMachine,false);
  }
  const emergency=new THREE.Mesh(new THREE.CylinderGeometry(.095,.095,.055,20),new THREE.MeshStandardMaterial({color:0xe23a35,metalness:.2,roughness:.3}));
  emergency.rotation.x=Math.PI/2;emergency.position.set(2.08,1.48,1.39);g.add(emergency);
  const selector=new THREE.Mesh(new THREE.CylinderGeometry(.055,.055,.05,16),yellow);
  selector.rotation.x=Math.PI/2;selector.position.set(1.83,1.28,1.39);g.add(selector);
  // 机身侧面检修门缝、铭牌与底部排屑槽
  box(g,-1.755,2.85,.55,.025,.42,.72,trimMachine,false);
  box(g,-1.775,2.85,.55,.012,.30,.56,dark,false);
  box(g,.45,.98,1.36,.72,.12,.035,dark,false);
  box(g,.45,.98,1.385,.52,.045,.012,yellow,false);
  box(g,0,.96,1.43,2.55,.10,.16,dark);
  for(let i=0;i<5;i++)box(g,-1.55+i*.16,.83,-1.30,.09,.22,.025,steel,false);
  // ===== 高精细真实CNC外观：只增强这五台机床 =====
  const doorDark=mat(0x26333a,.78,.30),doorEdge=mat(0x111b20,.72,.34);
  const pane=new THREE.MeshStandardMaterial({color:0x52717a,metalness:.42,roughness:.20,transparent:true,opacity:.72,side:THREE.DoubleSide});
  const brushed=mat(0x9aa9ab,.88,.24),rubber=mat(0x080f13,.08,.9),panelWhite=mat(0xb8c3c4,.48,.42);
  const amber=mat(0xf0ad32,.28,.26,0x382000),red=mat(0xe43c36,.2,.26,0x3a0805);
  const B=(x,y,z,w,h,d,m,cast=false)=>box(g,x,y,z,w,h,d,m,cast);
  const C=(x,y,z,r,h,m,rx=Math.PI/2)=>{const o=new THREE.Mesh(new THREE.CylinderGeometry(r,r,h,20),m);o.rotation.x=rx;o.position.set(x,y,z);o.castShadow=true;g.add(o);return o;};
  // 深色双扇滑门及厚重门板
  B(0,2.02,1.365,2.78,1.82,.12,doorEdge);
  for(const cx of [-.685,.685]){
    B(cx,2.02,1.438,1.30,1.68,.055,doorDark);
    B(cx,2.02,1.474,1.13,1.43,.025,rubber);
    B(cx,2.02,1.492,1.075,1.365,.018,pane);
    for(const xx of [cx-.575,cx+.575])B(xx,2.02,1.505,.055,1.55,.055,trimMachine);
    for(const yy of [1.245,2.795])B(cx,yy,1.505,1.20,.055,.055,trimMachine);
    // 4列×5行分格玻璃，独立压条形成真实观察窗网格
    for(let c=1;c<4;c++)B(cx-.575+c*.2875,2.02,1.516,.027,1.39,.035,doorEdge);
    for(let r=1;r<5;r++)B(cx,1.34+r*.272,1.516,1.12,.028,.035,doorEdge);
    for(const xx of [cx-.55,cx+.55])for(const yy of [1.30,2.74])C(xx,yy,1.535,.026,.018,boltMat);
  }
  B(0,2.02,1.535,.075,1.72,.10,doorEdge);
  B(-1.31,2.02,1.49,.075,1.74,.10,trimMachine);B(1.31,2.02,1.49,.075,1.74,.10,trimMachine);
  B(0,1.145,1.49,2.72,.075,.13,doorEdge);B(0,2.895,1.49,2.72,.075,.13,trimMachine);
  // 上下滑轨、门底导向滚轮和防屑挡板
  B(0,1.075,1.57,2.90,.075,.20,steel);B(0,2.965,1.48,2.90,.065,.18,dark);
  for(const xx of [-1.12,-.72,.72,1.12]){C(xx,1.075,1.66,.075,.10,dark);B(xx,1.13,1.58,.16,.035,.18,brushed);}
  // 两根弧形金属拉手、安装座和锁芯
  for(const xx of [-.18,.18]){
    const cv=new THREE.CatmullRomCurve3([new THREE.Vector3(xx,2.34,1.60),new THREE.Vector3(xx-.045,2.29,1.67),new THREE.Vector3(xx-.075,2.16,1.69),new THREE.Vector3(xx-.075,1.91,1.69),new THREE.Vector3(xx-.025,1.79,1.67)]);
    const grip=new THREE.Mesh(new THREE.TubeGeometry(cv,28,.035,12,false),brushed);grip.castShadow=true;g.add(grip);
    for(const yy of [1.80,2.32]){C(xx,yy,1.585,.085,.055,doorEdge);C(xx,yy,1.622,.045,.018,brushed);}
    C(xx,1.69,1.60,.052,.045,dark);C(xx,1.69,1.632,.025,.012,boltMat);
  }
  // 独立电控柜与折边柜门
  B(1.94,1.98,1.35,.62,2.22,.18,doorEdge);B(1.94,1.98,1.455,.55,2.12,.055,dark);
  B(1.94,3.12,1.43,.58,.10,.24,trimMachine);B(1.94,.88,1.43,.58,.10,.24,trimMachine);
  // 液晶屏：金属边框、状态栏、界面分区
  B(1.94,2.52,1.535,.48,.66,.075,brushed);B(1.94,2.52,1.578,.415,.575,.018,screenMat);
  B(1.94,2.73,1.592,.37,.035,.008,glow);
  for(let j=0;j<5;j++)B(1.83+(j%2)*.15,2.62-Math.floor(j/2)*.075,1.594,.12,.012,.006,screenGlow);
  for(let j=0;j<4;j++)B(1.82+j*.075,2.29,1.594,.052,.035,.008,trimMachine);
  // 独立实体数字键、功能键与软键
  for(let r=0;r<4;r++)for(let c=0;c<4;c++)B(1.79+c*.095,2.10-r*.095,1.585,.068,.065,.035,(r===0&&c===0)?glow:trimMachine);
  for(let r=0;r<3;r++)for(let c=0;c<3;c++)B(2.00+c*.075,1.78-r*.075,1.585,.052,.052,.03,brushed);
  // 急停蘑菇头、复位按钮、模式旋钮和三色状态灯
  C(2.12,1.50,1.60,.105,.075,red);const cap=new THREE.Mesh(new THREE.SphereGeometry(.105,20,12),red);cap.scale.set(1,.48,1);cap.position.set(2.12,1.54,1.64);g.add(cap);
  C(1.79,1.50,1.59,.072,.06,amber);C(1.94,1.31,1.59,.09,.055,dark);C(1.94,1.31,1.625,.052,.025,brushed);
  for(let i=0;i<3;i++){const l=new THREE.Mesh(new THREE.CircleGeometry(.027,16),new THREE.MeshBasicMaterial({color:[0x22e8b4,0xffc34d,0xff5555][i]}));l.position.set(1.78+i*.13,1.17,1.62);g.add(l);}
  // 柜体底部电缆接头与柔性电缆
  for(let i=0;i<2;i++){C(1.78+i*.20,.83,1.53,.055,.10,dark,0);const cc=new THREE.CatmullRomCurve3([new THREE.Vector3(1.78+i*.20,.80,1.54),new THREE.Vector3(1.82+i*.20,.55,1.62),new THREE.Vector3(1.65+i*.22,.35,1.58),new THREE.Vector3(1.42+i*.25,.30,1.52)]);g.add(new THREE.Mesh(new THREE.TubeGeometry(cc,20,.018,8,false),yellow));}
  // 左侧维护舱、检修门缝、通风百叶和铰链
  B(-1.79,2.10,-.25,.085,1.45,1.45,doorEdge);B(-1.845,2.10,-.25,.025,1.30,1.30,panelWhite);B(-1.865,2.10,-.25,.018,1.18,1.18,trimMachine);
  for(let i=0;i<9;i++)B(-1.88,1.64+i*.115,-.25,.025,.035,.88,dark);
  for(const yy of [1.48,2.72])for(const zz of [-.78,.28])B(-1.89,yy,zz,.03,.07,.07,brushed);
  // 顶部排风罩、风道格栅、吊装耳
  B(0,3.37,-.72,1.18,.12,.82,dark);B(0,3.44,-.72,1.02,.045,.68,trimMachine);
  for(let i=0;i<8;i++)B(-.40+i*.115,3.47,-.72,.035,.018,.48,doorEdge);
  for(const xx of [-1.45,1.45]){B(xx,3.31,-.86,.20,.12,.28,steel);C(xx,3.39,-.86,.055,.06,dark,0);}
  // 两侧检修盖板、螺栓阵列和底部排屑口
  for(const side of [-1,1]){B(side*1.77,1.48,-.90,.035,.52,.68,trimMachine);B(side*1.795,1.48,-.90,.018,.40,.55,dark);for(let r=0;r<3;r++)for(let c=0;c<3;c++)C(side*1.82,1.31+r*.16,-1.13+c*.18,.018,.018,boltMat);B(side*1.78,2.90,-.45,.035,.30,.70,dark);}
  B(0,.91,1.53,2.55,.13,.20,doorEdge);B(0,.84,1.60,2.35,.035,.07,steel);
  for(let i=0;i<12;i++)B(-.92+i*.167,.82,1.645,.075,.025,.025,dark);
  // 型号铭牌、警示标识、机脚调平螺杆与减震垫
  B(-1.22,3.02,1.37,.72,.24,.055,dark);B(-1.22,3.02,1.405,.62,.15,.018,brushed);B(-1.22,3.02,1.418,.50,.035,.008,doorEdge);
  B(0,.99,1.70,.68,.16,.035,dark);B(0,.99,1.723,.52,.075,.012,amber);
  for(const xx of [-1.48,1.48])for(const zz of [-1.05,1.05]){C(xx,.12,zz,.10,.22,brushed,0);C(xx,.045,zz,.23,.07,rubber,0);}

  g.userData.label=label;machineDynamics.push({spindle,beacon});return g;
}
// 参考用户提供的 CONPROFE 风格立式 CNC：白色钣金外壳、黑色双开门、斜纹通风窗、独立控制柜
// 仅替换其余四台机床；A01 保留原模型与位置，所有机床占地中心不变。
function makeReferenceCNC(x,z,label,parent=scene){
 const g=new THREE.Group();g.position.set(x,0,z);(parent||scene).add(g);
 const shell=mat(0xdce2e1,.42,.42),shellSide=mat(0xbfc9ca,.48,.48),baseMat=mat(0x20282c,.72,.34),
       doorMat=mat(0x20282d,.72,.28),doorInset=mat(0x10191e,.62,.34),frame=mat(0x69777b,.82,.24),
       brightSteel=mat(0xb5c0c1,.88,.22),rubber=mat(0x11171a,.12,.82),glassPanel=new THREE.MeshStandardMaterial({color:0x24434a,metalness:.3,roughness:.22,transparent:true,opacity:.58});
 // 下部重型黑色底座、踢脚线和机身主体
 box(g,0,.34,0,3.92,.66,3.18,baseMat);
 box(g,0,.69,0,3.78,.12,3.02,frame);
 box(g,0,2.12,-.02,3.62,2.92,2.78,shell);
 // 右侧机身侧板和后部外壳分层，形成真实钣金折边
 box(g,1.835,2.10,-.02,.075,2.76,2.62,shellSide);
 box(g,-1.835,2.10,-.02,.075,2.76,2.62,shellSide);
 box(g,0,3.61,-.02,3.78,.16,2.92,shellSide);
 box(g,0,.88,0,3.68,.18,2.84,baseMat);
 // 正面门区：深色双开门、内嵌观察窗和粗细两层门框
 box(g,-.70,2.18,1.405,1.38,2.30,.075,doorMat);
 box(g,.70,2.18,1.405,1.38,2.30,.075,doorMat);
 for(const sx of [-.70,.70]){
  box(g,sx,2.25,1.452,1.18,1.88,.028,doorInset,false);
  box(g,sx,2.25,1.475,1.08,1.76,.018,glassPanel,false);
  // 对角斜纹通风/防护格栅：多条独立金属斜片，不用贴图假纹理
  for(let row=0;row<5;row++)for(let col=0;col<3;col++){
   const xx=sx-.43+col*.43+(row%2)*.12, yy=1.64+row*.29;
   const slat=box(g,xx,yy,1.493,.105,.31,.028,brightSteel,false);slat.rotation.z=-.58;
  }
  // 观察窗四边压条、角部固定螺栓
  box(g,sx-.59,2.25,1.50,.045,1.91,.035,frame,false);
  box(g,sx+.59,2.25,1.50,.045,1.91,.035,frame,false);
  for(const yy of [1.34,3.16])for(const dx of [-.53,.53]){
   const bolt=new THREE.Mesh(new THREE.CylinderGeometry(.027,.027,.018,12),brightSteel);bolt.rotation.x=Math.PI/2;bolt.position.set(sx+dx,yy,1.525);g.add(bolt);
  }
 }
 box(g,0,2.18,1.51,.075,2.35,.10,baseMat);
 box(g,0,3.36,1.46,2.94,.10,.13,frame);
 box(g,0,1.00,1.46,2.94,.12,.13,frame);
 // 两根竖向拉手、安装座、锁舌和门缝密封胶条
 for(const hx of [-.12,.12]){
  box(g,hx,2.22,1.565,.075,.70,.075,brightSteel);
  for(const hy of [1.91,2.53]){
   const mount=new THREE.Mesh(new THREE.CylinderGeometry(.075,.075,.07,20),frame);mount.rotation.x=Math.PI/2;mount.position.set(hx,hy,1.57);g.add(mount);
  }
  const grip=new THREE.Mesh(new THREE.TorusGeometry(.105,.027,10,24,Math.PI),brightSteel);grip.rotation.z=Math.PI/2;grip.position.set(hx,2.22,1.62);g.add(grip);
 }
 box(g,0,2.20,1.565,.025,2.12,.035,rubber,false);
 // 左侧保留纯金属铭牌底板：不出现任何字母、数字、型号或文字
 box(g,-1.36,3.08,1.45,.92,.38,.045,baseMat,false);
 box(g,-1.36,3.08,1.478,.82,.29,.018,brightSteel,false);
 box(g,-1.36,3.08,1.491,.74,.22,.012,doorMat,false);
 for(const px of [-1.70,-1.02])for(const py of [2.99,3.17]){
  const rivet=new THREE.Mesh(new THREE.CylinderGeometry(.018,.018,.018,12),brightSteel);
  rivet.rotation.x=Math.PI/2;rivet.position.set(px,py,1.505);g.add(rivet);
 }
 // 右前方独立控制柜，黑色面板带厚边框与斜面遮雨檐
 box(g,1.48,2.12,1.38,.92,2.38,.30,shellSide);
 box(g,1.48,2.25,1.555,.78,2.02,.075,baseMat);
 box(g,1.48,2.91,1.61,.68,.72,.045,doorMat);
 // CNC 彩色图形状态界面：只显示坐标网格、曲线、进度条和状态色块，不绘制任何字母数字
 const ui=document.createElement('canvas');ui.width=512;ui.height=360;const c=ui.getContext('2d');
 c.fillStyle='#071923';c.fillRect(0,0,512,360);
 const grad=c.createLinearGradient(0,0,512,360);grad.addColorStop(0,'#174b59');grad.addColorStop(1,'#09232e');c.fillStyle=grad;c.fillRect(9,9,494,342);
 c.strokeStyle='rgba(105,216,223,.22)';c.lineWidth=1;
 for(let xx=24;xx<320;xx+=25){c.beginPath();c.moveTo(xx,64);c.lineTo(xx,270);c.stroke();}
 for(let yy=64;yy<270;yy+=25){c.beginPath();c.moveTo(24,yy);c.lineTo(320,yy);c.stroke();}
 c.strokeStyle='#62e0dc';c.lineWidth=4;c.beginPath();c.moveTo(32,220);c.lineTo(82,193);c.lineTo(125,205);c.lineTo(170,143);c.lineTo(215,158);c.lineTo(265,98);c.lineTo(309,116);c.stroke();
 c.fillStyle='rgba(36,216,173,.18)';c.fillRect(338,66,145,68);c.strokeStyle='#32d9b1';c.strokeRect(338,66,145,68);
 c.fillStyle='#35dcb4';c.fillRect(352,83,116,9);c.fillStyle='#b5e9e5';c.fillRect(352,105,78,7);
 c.fillStyle='rgba(237,184,75,.16)';c.fillRect(338,151,145,116);c.strokeStyle='#d9ad51';c.strokeRect(338,151,145,116);
 for(let i=0;i<5;i++){c.fillStyle=i<4?'#35dcb4':'#d8ad52';c.fillRect(352,170+i*17,104-(i%2)*22,7);}
 c.fillStyle='#071923';c.fillRect(22,286,462,44);c.fillStyle='#18b9c4';c.fillRect(31,296,442,5);c.fillStyle='#35dcb4';c.fillRect(31,296,326,5);
 const display=new THREE.Mesh(new THREE.PlaneGeometry(.58,.43),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(ui)}));display.position.set(1.48,2.91,1.638);g.add(display);
 // 屏幕下方软键、数字键盘和功能键矩阵
 for(let r=0;r<4;r++)for(let col=0;col<5;col++){
  const key=box(g,1.24+col*.12,2.52-r*.105,1.625,.082,.065,.035,mat((r===0&&col===4)?0x239d8d:0x829295,.45,.32),false);
 }
 for(let r=0;r<3;r++)for(let col=0;col<4;col++)box(g,1.26+col*.13,1.88-r*.12,1.625,.09,.075,.035,mat(0x89989a,.48,.32),false);
 // 急停按钮、模式旋钮、启动停止按钮和指示灯
 const stop=new THREE.Mesh(new THREE.CylinderGeometry(.13,.15,.085,24),mat(0xe33b35,.25,.3));stop.position.set(1.76,1.48,1.64);g.add(stop);
 const stopCap=new THREE.Mesh(new THREE.CylinderGeometry(.12,.12,.045,24),mat(0xff5148,.12,.25));stopCap.position.set(1.76,1.54,1.64);g.add(stopCap);
 for(let i=0;i<3;i++){const lamp=new THREE.Mesh(new THREE.SphereGeometry(.045,14,10),new THREE.MeshStandardMaterial({color:[0x22d9a5,0xf2c34a,0x3dbce8][i],emissive:[0x087c55,0x77520a,0x07536b][i]}));lamp.position.set(1.22+i*.16,1.43,1.63);g.add(lamp);}
 const knob=new THREE.Mesh(new THREE.CylinderGeometry(.09,.10,.07,24),brightSteel);knob.position.set(1.30,1.25,1.63);g.add(knob);
 // 五轴加工舱内部：A/C 双摆角转台、支承耳轴、T 型槽、工件夹具与定位块
 const trunnion=new THREE.Group();trunnion.position.set(0,1.18,.28);g.add(trunnion);
 box(trunnion,0,.10,0,1.88,.20,1.28,baseMat);
 for(const side of [-1,1]){
  const bearing=new THREE.Mesh(new THREE.CylinderGeometry(.30,.30,.28,32),brightSteel);
  bearing.rotation.z=Math.PI/2;bearing.position.set(side*.92,.40,0);trunnion.add(bearing);
  const bearingCap=new THREE.Mesh(new THREE.CylinderGeometry(.19,.19,.06,32),doorMat);
  bearingCap.rotation.z=Math.PI/2;bearingCap.position.set(side*1.075,.40,0);trunnion.add(bearingCap);
 }
 const rotaryBase=new THREE.Mesh(new THREE.CylinderGeometry(.66,.70,.18,48),frame);
 rotaryBase.position.set(0,.40,0);trunnion.add(rotaryBase);
 const rotaryTop=new THREE.Mesh(new THREE.CylinderGeometry(.58,.62,.10,48),brightSteel);
 rotaryTop.position.set(0,.54,0);trunnion.add(rotaryTop);
 for(let k=0;k<8;k++){
  const a=k*Math.PI/4;
  const slot=box(trunnion,Math.cos(a)*.34,.598,Math.sin(a)*.34,.035,.012,.42,doorMat,false);
  slot.rotation.y=-a;
 }
 // 虎钳底座、固定钳口、活动钳口和被加工工件
 box(trunnion,0,.66,0,.76,.13,.48,baseMat);
 box(trunnion,-.25,.77,0,.12,.16,.58,brightSteel);
 box(trunnion,.25,.77,0,.12,.16,.58,brightSteel);
 box(trunnion,0,.86,0,.34,.12,.30,mat(0x9da9aa,.82,.24));
 const trunnionAnim=trunnion;
 fiveAxisDynamics.push({spindle:null,trunnion:trunnionAnim,mag:null});
 // 机身侧面观察窗、散热百叶、风扇罩和检修门铰链
 box(g,1.89,2.22,-.25,.045,1.35,1.25,doorMat);
 box(g,1.92,2.22,-.25,.035,1.10,.98,glassPanel,false);
 for(let i=0;i<8;i++)box(g,1.95,1.42+i*.14,-1.05,.035,.045,.58,frame,false);
 box(g,-1.89,2.15,-.55,.04,1.28,1.0,doorMat);
 for(let i=0;i<7;i++)box(g,-1.92,1.62+i*.15,-.55,.03,.045,.78,brightSteel,false);
 // 追加真实钣金与机电细节：顶部拼缝、门轨、侧面风扇、检修铰链和冷却管
 // 顶盖分块接缝与折边，避免机身像单一大方盒
 box(g,-.88,3.705,-.05,1.88,.035,2.54,brightSteel,false);
 box(g,.92,3.705,-.05,1.72,.035,2.54,shellSide,false);
 box(g,0,3.73,1.28,3.48,.055,.12,frame,false);
 // 双开门上、下滑轨及导向滚轮
 box(g,0,3.405,1.535,2.82,.055,.12,brightSteel,false);
 box(g,0,1.015,1.535,2.82,.055,.12,brightSteel,false);
 for(const dx of [-1.22,-.62,.62,1.22]){
  const roller=new THREE.Mesh(new THREE.CylinderGeometry(.045,.045,.045,16),rubber);
  roller.rotation.x=Math.PI/2;roller.position.set(dx,3.405,1.57);g.add(roller);
 }
 // 门边橡胶密封条、下沿防屑挡板和细小固定螺钉
 for(const dx of [-1.39,1.39]){
  box(g,dx,2.20,1.535,.035,2.12,.045,rubber,false);
  for(const yy of [1.28,1.58,2.83,3.12]){
   const screw=new THREE.Mesh(new THREE.CylinderGeometry(.018,.018,.018,12),brightSteel);
   screw.rotation.x=Math.PI/2;screw.position.set(dx,yy,1.565);g.add(screw);
  }
 }
 box(g,0,1.015,1.55,2.62,.12,.10,doorMat,false);
 // 侧面圆形散热风扇罩与同心防护网
 const fanCenter=new THREE.Vector3(1.96,2.42,-.42);
 const fanRing=new THREE.Mesh(new THREE.TorusGeometry(.38,.045,10,36),brightSteel);fanRing.position.copy(fanCenter);fanRing.rotation.y=Math.PI/2;g.add(fanRing);
 const fanHub=new THREE.Mesh(new THREE.CylinderGeometry(.12,.12,.08,24),frame);fanHub.rotation.z=Math.PI/2;fanHub.position.set(1.98,2.42,-.42);g.add(fanHub);
 for(let a=0;a<12;a++){
  const ang=a*Math.PI/6;
  const spoke=box(g,1.985,2.42+Math.sin(ang)*.19,-.42+Math.cos(ang)*.19,.025,.36,.025,brightSteel,false);
  spoke.rotation.x=-ang;
 }
 // 侧面独立检修盖板、四角螺钉和通风百叶
 box(g,1.94,1.38,-.20,.045,.62,.82,shellSide,false);
 for(const xx of [1.92,1.92])for(const yy of [1.13,1.63]){
  const hinge=new THREE.Mesh(new THREE.CylinderGeometry(.035,.035,.18,14),brightSteel);hinge.rotation.z=Math.PI/2;hinge.position.set(xx,yy,.28);g.add(hinge);
 }
 for(let k=0;k<9;k++){
  const louver=box(g,1.965,1.58+k*.075,-1.02,.045,.026,.64,doorMat,false);louver.rotation.z=-.12;
 }
 // 冷却液软管、金属接头与可调喷嘴（位于观察窗内侧）
 const hoseMat=mat(0x17252b,.25,.62),hoseCurve=new THREE.CatmullRomCurve3([
  new THREE.Vector3(-.78,2.82,.72),new THREE.Vector3(-.88,2.65,.54),new THREE.Vector3(-.72,2.42,.42),new THREE.Vector3(-.48,2.36,.38)
 ]);
 const hose=new THREE.Mesh(new THREE.TubeGeometry(hoseCurve,24,.035,10,false),hoseMat);g.add(hose);
 const nozzle=new THREE.Mesh(new THREE.CylinderGeometry(.035,.065,.18,14),brightSteel);nozzle.rotation.z=Math.PI/2;nozzle.position.set(-.40,2.36,.38);g.add(nozzle);
 // 后侧电缆拖链：分节黑色护套与接线端头
 for(let k=0;k<10;k++){
  const seg=box(g,1.72,1.08+k*.105,-1.18,.12,.075,.12,rubber,false);seg.rotation.x=.15;
 }
 box(g,1.72,1.04,-1.18,.20,.14,.18,frame,false);
 // 机身底部排屑口和可见导流槽
 box(g,-.42,.91,1.62,1.28,.12,.20,doorMat,false);
 for(let k=0;k<7;k++)box(g,-.94+k*.17,.91,1.735,.07,.025,.025,brightSteel,false);
 // 顶部检修盖紧固件与侧面铰链
 for(const xx of [-1.55,-.95,.95,1.55])for(const zz of [-1.18,1.18]){
  const capBolt=new THREE.Mesh(new THREE.CylinderGeometry(.022,.022,.018,12),brightSteel);
  capBolt.position.set(xx,3.735,zz);g.add(capBolt);
 }
 // 顶部排气罩、三色灯塔、后侧线缆与防护波纹管
 box(g,0,3.76,-.55,1.05,.20,.82,baseMat);
 box(g,.25,3.91,-.55,.62,.12,.45,frame);
 const beaconPole=new THREE.Mesh(new THREE.CylinderGeometry(.035,.035,.22,12),brightSteel);beaconPole.position.set(1.38,3.77,-.85);g.add(beaconPole);
 const beacon=new THREE.Mesh(new THREE.CylinderGeometry(.085,.085,.17,18),mat(0x24dca5,.15,.22,0x087b4e));beacon.position.set(1.38,3.96,-.85);g.add(beacon);
 const beaconRed=new THREE.Mesh(new THREE.CylinderGeometry(.085,.085,.12,18),mat(0xe4473f,.12,.25,0x64100d));beaconRed.position.set(1.38,4.10,-.85);g.add(beaconRed);
 // 门框、底座和侧板上的可见紧固件
 for(const xx of [-1.72,1.72])for(const yy of [1.02,1.55,2.75,3.25]){
  const screw=new THREE.Mesh(new THREE.CylinderGeometry(.025,.025,.025,12),brightSteel);screw.rotation.z=Math.PI/2;screw.position.set(xx,yy,1.51);g.add(screw);
 }
 // 排屑槽、前部防护裙板与机脚
 box(g,0,.82,1.62,2.55,.18,.22,baseMat);
 for(const xx of [-1.48,1.48])for(const zz of [-1.15,1.15]){
  box(g,xx,.12,zz,.40,.20,.42,rubber);
  const lev=new THREE.Mesh(new THREE.CylinderGeometry(.13,.13,.08,18),brightSteel);lev.position.set(xx,.055,zz);g.add(lev);
 }
 const spindle=new THREE.Mesh(new THREE.CylinderGeometry(.16,.20,.60,24),brightSteel);spindle.position.set(0,2.60,-.48);g.add(spindle);
 const beaconAnim=beacon;
 g.userData.label=label;machineDynamics.push({spindle,beacon:beaconAnim});return g;
}
// 正对的主产线五台机床：全部恢复原始模型，保持外观、位置与结构不变。
const machines=[
 makeMachine(-7,4,'数控加工中心 A01'),
 makeMachine(7,4,'精密检测工作站 E05'),
 makeMachine(-7,-5,'立式加工中心 F06'),
 makeMachine(0,-5,'高速钻攻中心 G07'),
 makeMachine(7,-5,'精密铣削中心 H08')
];

// 加长并前移的传送带：机床模型、位置、尺寸和朝向保持不变
// 原长度12.2，现长度24.4；整体向厂房前侧(+Z方向)移动2.2
const BELT_X=-1.1;
const BELT_Z=7.55;
const BELT_LENGTH=24.4;
const BELT_LEFT=BELT_X-BELT_LENGTH/2;
const BELT_RIGHT=BELT_X+BELT_LENGTH/2;
const beltMat=mat(0x253f49,.65,.4);
box(scene,BELT_X,.43,BELT_Z,BELT_LENGTH,.52,1.65,beltMat);
box(scene,BELT_X,.72,BELT_Z,BELT_LENGTH-.3,.08,1.35,mat(0x0a5963,.5,.3));
const beltRollers=[];
for(let i=0;i<25;i++){
 const roller=new THREE.Mesh(new THREE.CylinderGeometry(.12,.12,1.42,16),steel);
 roller.rotation.z=Math.PI/2;
 roller.position.set(BELT_LEFT+.30+i*.99,.42,BELT_Z);
 scene.add(roller);
 beltRollers.push(roller);
}
// 两侧导轨和入口导向段与传送带同步加长、前移
box(scene,BELT_X,.92,BELT_Z-.80,BELT_LENGTH-.2,.12,.10,steel);
box(scene,BELT_X,.92,BELT_Z+.80,BELT_LENGTH-.2,.12,.10,steel);
box(scene,BELT_RIGHT-.25,.78,BELT_Z,.45,.18,1.55,yellow);

// =====================================================
// 传送带最左端收纳盒：开放式工业金属周转料箱
// +X侧朝向传送带，方便工件从导料板滑入
// =====================================================
const storageBox = new THREE.Group();
storageBox.position.set(BELT_LEFT - 2.05, 0, BELT_Z);
scene.add(storageBox);

const binOuterMat = new THREE.MeshStandardMaterial({
 color:0x344b55, metalness:.84, roughness:.32
});
const binInnerMat = new THREE.MeshStandardMaterial({
 color:0x111e24, metalness:.55, roughness:.48
});
const binRimMat = new THREE.MeshStandardMaterial({
 color:0x9aa9ad, metalness:.94, roughness:.22
});
const binAccentMat = new THREE.MeshStandardMaterial({
 color:0x13a8b7, metalness:.72, roughness:.28,
 emissive:0x06343a
});

// 箱底与防滑内衬
box(storageBox,0,.28,0,3.25,.34,2.35,binOuterMat);
box(storageBox,0,.465,0,2.94,.035,2.04,binInnerMat);

// 后挡板及两侧挡板，朝向传送带的一端保持敞开
box(storageBox,-1.53,.91,0,.19,1.12,2.35,binOuterMat);
box(storageBox,0,.88,-1.08,3.12,1.02,.19,binOuterMat);
box(storageBox,0,.88,1.08,3.12,1.02,.19,binOuterMat);

// 箱口金属包边
box(storageBox,-1.53,1.49,0,.25,.085,2.34,binRimMat);
box(storageBox,0,1.49,-1.08,3.18,.085,.25,binRimMat);
box(storageBox,0,1.49,1.08,3.18,.085,.25,binRimMat);

// 外侧加强筋
for(const x of [-1.05,-.35,.35,1.05]){
 box(storageBox,x,.82,-1.19,.10,.72,.075,binRimMat);
 box(storageBox,x,.82,1.19,.10,.72,.075,binRimMat);
}

// 底部支撑脚
for(const x of [-1.20,1.20]){
 for(const z of [-.82,.82]){
  box(storageBox,x,.09,z,.32,.18,.32,binOuterMat);
 }
}

// 正面铭牌及状态色条
box(storageBox,-.20,.78,1.185,1.08,.28,.035,binInnerMat);
box(storageBox,-.20,.91,1.207,.78,.035,.018,binAccentMat);

// 传送带与收纳盒之间的金属导料滑槽
const feedChute = new THREE.Mesh(
 new THREE.BoxGeometry(1.35,.12,1.48),
 new THREE.MeshStandardMaterial({
  color:0x71858b, metalness:.90, roughness:.26
 })
);
feedChute.position.set(BELT_LEFT-.55,.60,BELT_Z);
feedChute.rotation.z=-.08;
feedChute.castShadow=true;
feedChute.receiveShadow=true;
scene.add(feedChute);


// 透明树脂/亚克力精密异形工件：参考用户图片的中央圆形凸台、双侧圆柱、
// 三角形安装翼、立式加强片与圆孔结构
const workpieces=[];
const acrylic=new THREE.MeshPhysicalMaterial({
 color:0xdce8e7,metalness:.18,roughness:.19,transmission:.42,
 transparent:true,opacity:.78,thickness:.32,ior:1.46,
 clearcoat:1,clearcoatRoughness:.12
});
const acrylicEdge=new THREE.MeshStandardMaterial({
 color:0xe9f1ef,metalness:.38,roughness:.22,transparent:true,opacity:.86
});
const innerMetal=mat(0x8b9da0,.78,.2),darkHole=mat(0x101a20,.25,.5);
function makeReferencePart(){
 const part=new THREE.Group();

 // 精密加工铝合金方形零件：银色金属表面、中心圆形沉孔、
 // 六角定位孔、四角安装凸台及环形加工槽
 const bodyMat=new THREE.MeshStandardMaterial({
  color:0x9ca5a8, metalness:.94, roughness:.24
 });
 const topMat=new THREE.MeshStandardMaterial({
  color:0xc5cbcd, metalness:.96, roughness:.19
 });
 const edgeMat=new THREE.MeshStandardMaterial({
  color:0x687277, metalness:.92, roughness:.29
 });
 const grooveMat=new THREE.MeshStandardMaterial({
  color:0x252d31, metalness:.82, roughness:.32
 });
 const brightMat=new THREE.MeshStandardMaterial({
  color:0xe1e5e6, metalness:.98, roughness:.16
 });

 function add(geo,material,x,y,z,rx=0,ry=0,rz=0){
  const mesh=new THREE.Mesh(geo,material);
  mesh.position.set(x,y,z);
  mesh.rotation.set(rx,ry,rz);
  mesh.castShadow=true;
  mesh.receiveShadow=true;
  part.add(mesh);
  return mesh;
 }

 // 方形主体底板，圆角倒边
 const shape=new THREE.Shape();
 const w=1.02, r=.16;
 shape.moveTo(-w+r,-w);
 shape.lineTo(w-r,-w);
 shape.quadraticCurveTo(w,-w,w,-w+r);
 shape.lineTo(w,w-r);
 shape.quadraticCurveTo(w,w,w-r,w);
 shape.lineTo(-w+r,w);
 shape.quadraticCurveTo(-w,w,-w,w-r);
 shape.lineTo(-w,-w+r);
 shape.quadraticCurveTo(-w,-w,-w+r,-w);
 const plateGeo=new THREE.ExtrudeGeometry(shape,{
  depth:.18, bevelEnabled:true, bevelSegments:3,
  steps:1, bevelSize:.045, bevelThickness:.035, curveSegments:12
 });
 add(plateGeo,bodyMat,0,-.09,0,-Math.PI/2,0,0);

 // 上表面薄金属盖板
 add(new THREE.BoxGeometry(1.88,.035,1.88),topMat,0,.115,0);

 // 四角阶梯形安装台和螺栓孔
 for(const x of [-.73,.73]){
  for(const z of [-.73,.73]){
   add(new THREE.BoxGeometry(.42,.09,.42),edgeMat,x,.16,z);
   add(new THREE.CylinderGeometry(.145,.16,.045,32),brightMat,x,.225,z);
   add(new THREE.CylinderGeometry(.092,.092,.012,32),grooveMat,x,.252,z);
   add(new THREE.CylinderGeometry(.052,.052,.014,6),edgeMat,x,.261,z);
  }
 }

 // 中央圆形加工台阶与深色沉孔
 add(new THREE.CylinderGeometry(.66,.70,.12,64),edgeMat,0,.19,0);
 add(new THREE.CylinderGeometry(.59,.62,.075,64),topMat,0,.275,0);

 add(new THREE.CylinderGeometry(.445,.46,.035,64),grooveMat,0,.315,0);
 add(new THREE.CylinderGeometry(.385,.40,.045,64),bodyMat,0,.342,0);


 // 中心六角凹槽及内孔
 add(new THREE.CylinderGeometry(.255,.255,.025,6),edgeMat,0,.375,0);
 add(new THREE.CylinderGeometry(.205,.205,.018,6),grooveMat,0,.391,0);
 add(new THREE.CylinderGeometry(.105,.105,.02,32),edgeMat,0,.402,0);
 add(new THREE.CylinderGeometry(.062,.062,.012,32),grooveMat,0,.414,0);

 // 四个方向的弧形加工槽，形成参考图的环绕式纹路
 for(let a=0;a<4;a++){
  const angle=a*Math.PI/2;
  const points=[];
  for(let j=0;j<=18;j++){
   const t=(-.72+j/18*1.44);
   const rr=.77;
   points.push(new THREE.Vector3(
    Math.cos(angle)*rr + Math.cos(angle+Math.PI/2)*t*.42,
    .151,
    Math.sin(angle)*rr + Math.sin(angle+Math.PI/2)*t*.42
   ));
  }
  const curve=new THREE.CatmullRomCurve3(points);
  add(new THREE.TubeGeometry(curve,32,.025,8,false),edgeMat,0,0,0);
  const highlightPoints=points.map(p=>new THREE.Vector3(p.x,.178,p.z));
  const highlightCurve=new THREE.CatmullRomCurve3(highlightPoints);
  add(new THREE.TubeGeometry(highlightCurve,32,.012,8,false),brightMat,0,0,0);
 }

 // 四周短槽及端部定位凸台
 for(let a=0;a<4;a++){
  const angle=a*Math.PI/2;
  const x=Math.cos(angle)*.82;
  const z=Math.sin(angle)*.82;
  const slot=add(new THREE.BoxGeometry(.48,.018,.13),grooveMat,x,.145,z,0,-angle,0);
  add(new THREE.BoxGeometry(.32,.012,.045),brightMat,x,.158,z,0,-angle,0);
 }

 // 边缘小型定位孔
 for(const x of [-.48,.48]){
  for(const z of [-.48,.48]){
   add(new THREE.CylinderGeometry(.055,.055,.018,24),edgeMat,x,.16,z);
   add(new THREE.CylinderGeometry(.027,.027,.02,24),grooveMat,x,.172,z);
  }
 }

 return part;
}
// 预制工件池初始全部隐藏；只有点击“零件检测”才逐件上料
for(let i=0;i<8;i++){
 const group=makeReferencePart();
 group.position.set(10.0,1.00,BELT_Z);
 group.scale.set(.58,.58,.58);
 group.visible=false;
 scene.add(group);
 group.userData={index:i,state:'waitingSpawn',bad:i===4||i===7,missing:i===4,classified:false,spawned:false};
 workpieces.push(group);
}
let materialFeedEnabled=false,autoDetectionEnabled=false,feedSpawnTimer=0,spawnCursor=0;
// 零件检测由离传送带上料端最近的巡检人员负责；抵达站位后才允许开始上料。
let feedAttendantAgent=null,feedAttendantReady=false;
const FEED_INTERVAL=3.0;
function spawnNextPart(){
 if(!materialFeedEnabled)return false;
 let part=null;
 // 优先按工件编号顺序取可用件，确保每次只从入口放入一件
 for(let k=0;k<workpieces.length;k++){
  const idx=(spawnCursor+k)%workpieces.length, candidate=workpieces[idx];
  if(!candidate.visible && candidate.userData.state==='waitingSpawn'){part=candidate;spawnCursor=(idx+1)%workpieces.length;break;}
 }
 if(!part)return false;
 part.position.set(10.0,1.00,BELT_Z);part.visible=true;
 part.userData.state='moving';part.userData.classified=false;part.userData.pickT=0;part.userData.storedT=0;
 part.userData.spawned=true;
 logSort('<span style="color:#48e8ed">上料：工件 #'+(part.userData.index+1)+' 已进入传送带</span>');
 return true;
}
window.addEventListener('twin-feed-toggle',e=>{
 materialFeedEnabled=!!e.detail.enabled;
 feedSpawnTimer=0;
 feedAttendantReady=false;
 if(materialFeedEnabled){
  if(feedAttendantAgent)beginFeedAttendant(feedAttendantAgent);
 }else if(feedAttendantAgent){
  beginFeedAttendantReturn(feedAttendantAgent);
 }
});
window.addEventListener('twin-auto-toggle',e=>{
 autoDetectionEnabled=!!e.detail.enabled;
 detectBeam.intensity=autoDetectionEnabled?5:0;
 lensGlass.material.emissive?.setHex(autoDetectionEnabled?0x087c9a:0x000000);
});
// 工业相机改为传送带侧装：位于传送带前侧，镜头水平朝向检测区域
// 这样不会挡住工件和机械臂，也能清楚看到相机与检测区域的对应关系
const cameraRig=new THREE.Group();cameraRig.position.set(-1.2,2.65,5.75);scene.add(cameraRig);
box(cameraRig,0,0,0,.82,.48,.62,dark);
const camLens=new THREE.Mesh(new THREE.CylinderGeometry(.17,.17,.34,24),mat(0x07131b,.7,.18));
camLens.rotation.x=Math.PI/2;camLens.position.set(0,0,.43);cameraRig.add(camLens);
const lensGlass=new THREE.Mesh(new THREE.CircleGeometry(.12,24),mat(0x12d8e8,.3,.15,0x087c9a));
lensGlass.position.set(0,0,.61);cameraRig.add(lensGlass);
// 侧装立柱与横向支架
box(scene,-1.2,1.25,5.75,.16,2.5,.16,steel);
box(scene,-1.2,2.25,6.15,.16,.14,.92,steel);
box(scene,-1.2,1.95,5.75,.72,.14,.72,dark);
const detectFrame=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(3.2,.05,1.55)),new THREE.LineBasicMaterial({color:0x14e8ee}));
detectFrame.position.set(-1.2,1.20,BELT_Z);scene.add(detectFrame);
const detectBeam=new THREE.SpotLight(0x00d9e8,0,5,Math.PI/5,.45,1.2);detectBeam.position.set(-1.2,2.55,6.32);detectBeam.target.position.set(-1.2,1.05,BELT_Z);scene.add(detectBeam);scene.add(detectBeam.target);
// 旁侧废品暂存箱：改为一眼可识别的工业不良品/金属废料收集箱，不再是红色方块
const rejectBin=new THREE.Group();rejectBin.position.set(-1.1,0,11.75);scene.add(rejectBin);
const rbBody=mat(0x303b40,.72,.38),rbPanel=mat(0x202a2e,.62,.44),rbRim=mat(0xb2bdbe,.88,.24),rbRed=mat(0xc52b32,.48,.36),rbYellow=mat(0xf0bd32,.42,.48);
// 深红色厚钢板箱体、底部承重框架和四角立柱
box(rejectBin,0,.76,0,2.55,1.34,2.05,rbBody);
box(rejectBin,0,.16,0,2.68,.22,2.18,rbBody);
for(const xx of [-1.20,1.20])for(const zz of [-.96,.96]){
 box(rejectBin,xx,.78,zz,.12,1.42,.12,rbRim);
 const wheel=new THREE.Mesh(new THREE.CylinderGeometry(.16,.16,.12,20),rubberMachine);wheel.rotation.z=Math.PI/2;wheel.position.set(xx,.15,zz);rejectBin.add(wheel);
 const axle=new THREE.Mesh(new THREE.CylinderGeometry(.055,.055,.20,16),rbRim);axle.rotation.z=Math.PI/2;axle.position.set(xx,.15,zz);rejectBin.add(axle);
}
// 箱口开口与内壁：顶面留出真实投料口，内侧为深色耐磨衬板
box(rejectBin,0,1.43,-.98,2.52,.12,.12,rbRim);
box(rejectBin,-1.22,1.43,0,.12,.12,2.02,rbRim);
box(rejectBin,1.22,1.43,0,.12,.12,2.02,rbRim);
box(rejectBin,0,1.43,.98,2.52,.12,.12,rbRim);
box(rejectBin,0,1.42,0,2.24,.035,1.72,mat(0x111a1e,.35,.72),false);
// 前侧大面积识别面板与红色斜纹危险边框
box(rejectBin,0,.88,1.045,1.72,.72,.055,rbPanel);
box(rejectBin,0,1.29,1.082,1.80,.075,.035,rbRed,false);
box(rejectBin,0,.47,1.082,1.80,.075,.035,rbRed,false);
// 中文“废品/不良品”铭牌，使用画布纹理保证文字清楚可读
const rejectLabelCanvas=document.createElement('canvas');rejectLabelCanvas.width=640;rejectLabelCanvas.height=300;const rctx=rejectLabelCanvas.getContext('2d');
rctx.fillStyle='#202a2e';rctx.fillRect(0,0,640,300);rctx.strokeStyle='#f0bd32';rctx.lineWidth=14;rctx.strokeRect(8,8,624,284);
rctx.fillStyle='#f4c43b';rctx.font='bold 74px Microsoft YaHei';rctx.textAlign='center';rctx.fillText('不良品 / 废料',320,116);
rctx.fillStyle='#f5f7f5';rctx.font='bold 46px Microsoft YaHei';rctx.fillText('REJECT BIN',320,190);
rctx.fillStyle='#ff6565';rctx.font='30px Microsoft YaHei';rctx.fillText('禁止混入合格品',320,250);
const rejectLabel=new THREE.Mesh(new THREE.PlaneGeometry(1.58,.68),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(rejectLabelCanvas)}));rejectLabel.position.set(0,.88,1.082);rejectBin.add(rejectLabel);
// 顶部投料口护边、铰链和提手
for(const xx of [-.78,.78]){
 const hinge=new THREE.Mesh(new THREE.CylinderGeometry(.055,.055,.28,16),rbRim);hinge.rotation.z=Math.PI/2;hinge.position.set(xx,1.51,-.98);rejectBin.add(hinge);
 box(rejectBin,xx,1.55,-.91,.18,.08,.20,rbRed);
}
box(rejectBin,0,1.53,-1.06,.72,.08,.12,rbRim);
// 两侧黄色黑色警示斜纹与搬运叉车插槽
for(const side of [-1,1]){
 box(rejectBin,side*1.285,.78,0,.035,.68,1.42,rbYellow,false);
 for(let k=0;k<5;k++){const stripe=box(rejectBin,side*1.31,.54+k*.13,0,.025,.055,1.38,rbPanel,false);stripe.rotation.x=.55;}
 box(rejectBin,side*.70,.25,0,.52,.20,.24,rbPanel);
}
// 正面两道加强筋、箱体铭牌螺栓和容量标识
for(const xx of [-.98,-.65,.65,.98])box(rejectBin,xx,.78,1.055,.055,1.05,.06,rbRim);
for(const xx of [-.82,.82])for(const yy of [.58,1.18]){
 const bolt=new THREE.Mesh(new THREE.CylinderGeometry(.035,.035,.025,12),rbRim);bolt.rotation.x=Math.PI/2;bolt.position.set(xx,yy,1.095);rejectBin.add(bolt);
}
const capacity=box(rejectBin,0,.28,1.10,.80,.12,.045,rbRed,false);
// 机器人投放点保持在箱口内部，避免工件落到箱体外侧

// 三关节机械臂和夹爪
function makeRobot(x,z){
 const root=new THREE.Group();root.position.set(x,0,z);scene.add(root);
 // 参考协作机器人外观：银白色圆柱连杆、黑色关节外壳、紧凑平行夹爪
 const armMat=mat(0xdce4e6,.78,.23), jointMat=mat(0x202a30,.82,.25),
       trimMat=mat(0x8d9ba0,.8,.2),rubberMat=mat(0x11191e,.25,.65);
 function cyl(parent,rt,rb,h,material,y){
   const m=new THREE.Mesh(new THREE.CylinderGeometry(rt,rb,h,28),material);
   m.position.y=y;m.castShadow=true;m.receiveShadow=true;parent.add(m);return m;
 }
 function joint(parent,r,y){
   const g=new THREE.Group();g.position.y=y;parent.add(g);
   const ball=new THREE.Mesh(new THREE.SphereGeometry(r,28,20),jointMat);
   ball.castShadow=true;ball.receiveShadow=true;g.add(ball);
   const cap=new THREE.Mesh(new THREE.CylinderGeometry(r*.82,r*.82,r*.34,28),trimMat);
   cap.rotation.z=Math.PI/2;cap.castShadow=true;g.add(cap);
   return g;
 }
 // 固定立柱与底座
 const base=new THREE.Mesh(new THREE.CylinderGeometry(.66,.78,.34,32),dark);
 base.position.y=.18;base.castShadow=true;root.add(base);
 cyl(root,.29,.34,1.02,armMat,.82);
 cyl(root,.33,.33,.13,jointMat,1.34);
 const shoulder=new THREE.Group();shoulder.position.set(0,1.38,0);root.add(shoulder);
 // 肩部旋转关节 + 上臂圆柱
 joint(shoulder,.39,.02);
 cyl(shoulder,.235,.27,1.28,armMat,.70);
 cyl(shoulder,.275,.275,.12,trimMat,.70);
 const elbow=new THREE.Group();elbow.position.set(0,1.38,0);shoulder.add(elbow);
 // 肘关节采用横向圆盘外壳，形成参考图中的明显弯折结构
 joint(elbow,.34,.02);
 cyl(elbow,.205,.23,1.02,armMat,.52);
 cyl(elbow,.245,.245,.10,trimMat,.52);
 const wrist=new THREE.Group();wrist.position.set(0,1.02,0);elbow.add(wrist);
 // 腕部旋转壳体与末端法兰
 const wristJoint=new THREE.Mesh(new THREE.SphereGeometry(.25,24,18),jointMat);
 wristJoint.castShadow=true;wrist.add(wristJoint);
 const wristRing=new THREE.Mesh(new THREE.CylinderGeometry(.23,.23,.16,28),trimMat);
 wristRing.rotation.z=Math.PI/2;wrist.add(wristRing);
 box(wrist,0,-.19,.12,.34,.22,.34,armMat);
 // 银色平行夹爪：两指相向开合，指尖使用深色防滑块
 const fingerL=box(wrist,-.17,-.43,.20,.075,.34,.12,armMat);
 const fingerR=box(wrist,.17,-.43,.20,.075,.34,.12,armMat);
 box(wrist,-.17,-.59,.20,.095,.08,.15,rubberMat);
 box(wrist,.17,-.59,.20,.095,.08,.15,rubberMat);
 // 关节装饰环，让各段更接近工业协作机械臂的金属外观
 cyl(shoulder,.255,.255,.07,jointMat,.23);
 cyl(elbow,.225,.225,.07,jointMat,.20);
 return {root,shoulder,elbow,wrist,fingerL,fingerR};
}
const robot=makeRobot(-1.1,9.75);
// 第二条并行产线：四台真实结构风格的五轴联动加工中心（A/C双转台）
const secondaryLine=new THREE.Group();secondaryLine.position.set(23,0,-1);scene.add(secondaryLine);
const moduleBelt=mat(0x263438,.18,.88);box(secondaryLine,0,.42,0,23,.48,1.45,moduleBelt);box(secondaryLine,0,.70,0,22.7,.08,1.20,mat(0x42575a,.4,.72));
const fiveAxisDynamics=[];
function makeFiveAxisMachine(parent,x,label){
 const g=new THREE.Group();g.position.set(x,0,-3.15);parent.add(g);
 const shell=mat(0xc5d0d1,.42,.48), darkShell=mat(0x26343a,.62,.38), windowMat=new THREE.MeshStandardMaterial({color:0x15313a,metalness:.35,roughness:.18,transparent:true,opacity:.72}), trim=mat(0x71848a,.78,.28), rubber=mat(0x171f23,.15,.82);
 // 重型底座、封闭钣金机身与底部调平脚
 box(g,0,.32,0,3.65,.62,3.0,darkShell);for(const xx of [-1.45,1.45])for(const zz of [-1.15,1.15]){box(g,xx,.08,zz,.38,.16,.38,rubber);box(g,xx,.18,zz,.28,.12,.28,trim);}
 box(g,0,2.05,0,3.55,3.05,2.85,shell);box(g,0,3.63,0,3.62,.16,2.94,trim);
 // 正面双开门、观察玻璃和门把手
 box(g,-.78,2.10,1.445,1.42,2.35,.055,darkShell);box(g,.78,2.10,1.445,1.42,2.35,.055,darkShell);
 box(g,-.78,2.20,1.482,1.18,1.82,.035,windowMat,false);box(g,.78,2.20,1.482,1.18,1.82,.035,windowMat,false);
 box(g,0,2.20,1.515,.055,2.18,.07,trim);for(const xx of [-1.42,1.42])box(g,xx,2.12,1.55,.07,.42,.09,trim);
 // 主轴箱与竖直电主轴
 box(g,-.05,3.08,-.48,1.10,.86,1.18,darkShell);box(g,-.05,2.62,-.48,.72,.20,.78,trim);
 const spindle=new THREE.Mesh(new THREE.CylinderGeometry(.16,.13,.72,28),trim);spindle.position.set(-.05,2.20,-.48);g.add(spindle);
 const nose=new THREE.Mesh(new THREE.CylinderGeometry(.10,.14,.18,24),darkShell);nose.position.set(-.05,1.76,-.48);g.add(nose);
 const tool=new THREE.Mesh(new THREE.CylinderGeometry(.035,.012,.36,12),steel);tool.position.set(-.05,1.49,-.48);g.add(tool);
 // A轴摇篮：两侧耳轴支承 + 倾斜摆台
 const trunnion=new THREE.Group();trunnion.position.set(0,1.02,-.18);g.add(trunnion);
 for(const xx of [-1.12,1.12]){const bearing=new THREE.Mesh(new THREE.CylinderGeometry(.34,.34,.30,32),darkShell);bearing.rotation.z=Math.PI/2;bearing.position.set(xx,.20,0);trunnion.add(bearing);const ring=new THREE.Mesh(new THREE.CylinderGeometry(.25,.25,.08,32),trim);ring.rotation.z=Math.PI/2;ring.position.set(xx*1.10,.20,0);trunnion.add(ring);}
 const cradle=box(trunnion,0,.18,0,1.92,.42,1.72,darkShell);const table=new THREE.Mesh(new THREE.CylinderGeometry(.72,.72,.20,48),trim);table.position.set(0,.48,0);trunnion.add(table);
 const tableTop=new THREE.Mesh(new THREE.CylinderGeometry(.62,.62,.10,48),darkShell);tableTop.position.set(0,.63,0);trunnion.add(tableTop);
 for(let k=0;k<8;k++){const a=k*Math.PI/4;const slot=box(trunnion,Math.cos(a)*.36,.688,Math.sin(a)*.36,.045,.012,.42,steel,false);slot.rotation.y=-a;}
 const workpiece=new THREE.Mesh(new THREE.CylinderGeometry(.24,.24,.32,32),mat(0xb5c1c5,.8,.25));workpiece.position.set(0,.88,0);trunnion.add(workpiece);
 // 右侧伺服刀库：圆盘、刀套与刀具
 const mag=new THREE.Group();mag.position.set(1.48,2.82,-.48);g.add(mag);
 const drum=new THREE.Mesh(new THREE.CylinderGeometry(.62,.62,.30,40),darkShell);drum.rotation.z=Math.PI/2;mag.add(drum);
 const hub=new THREE.Mesh(new THREE.CylinderGeometry(.23,.23,.34,32),trim);hub.rotation.z=Math.PI/2;mag.add(hub);
 for(let k=0;k<12;k++){const a=k*Math.PI/6;const pocket=new THREE.Mesh(new THREE.CylinderGeometry(.085,.085,.32,12),steel);pocket.rotation.z=Math.PI/2;pocket.position.set(0,Math.cos(a)*.48,Math.sin(a)*.48);mag.add(pocket);}
 // 左侧电柜与右侧数控操作面板
 box(g,-1.72,1.85,-.25,.32,2.55,2.45,darkShell);box(g,1.95,1.55,.45,.42,2.45,.58,darkShell);
 box(g,1.95,2.18,.77,.34,.72,.045,trim);box(g,1.95,2.18,.805,.28,.58,.025,mat(0x09232b,.2,.2),false);
 for(let k=0;k<4;k++){const led=new THREE.Mesh(new THREE.CircleGeometry(.035,14),new THREE.MeshBasicMaterial({color:[0x27e5a0,0xffbd45,0x24c9e8,0xff5965][k]}));led.position.set(1.82+k*.085,1.58,.78);g.add(led);}
 box(g,0,.78,1.52,1.2,.08,.12,trim); // 门槛与排屑槽
 box(g,0,.43,-1.52,2.8,.18,.22,darkShell);
 const plate=box(g,0,3.30,1.51,1.25,.22,.035,darkShell,false);
 fiveAxisDynamics.push({spindle,trunnion,mag});return g;
}
// 产线02专属四台：采用参考图白色封闭式立式 CNC 外观；不修改正对的主产线五台。
for(let i=0;i<4;i++)makeReferenceCNC(-8+i*5.3,-3.15,'产线02立式加工中心',secondaryLine);
// 按用户最新要求移除产线02这处黄色小立方体，保留其他设备与防护结构
// 产线02操作工位：替代原红色方块，制作完整 CNC 数控电脑桌
const line2Console=new THREE.Group();line2Console.position.set(0,0,2.3);secondaryLine.add(line2Console);
const consoleBody=mat(0x263840,.62,.38),consoleEdge=mat(0x71858b,.72,.28),consoleTop=mat(0x354a50,.62,.32),consoleScreen=mat(0x061923,.25,.16);
box(line2Console,0,1.12,0,2.65,.16,1.55,consoleTop); // 桌面
box(line2Console,0,1.00,-.58,2.42,.12,.12,consoleEdge); // 前沿加强梁
for(const xx of [-1.12,1.12]){box(line2Console,xx,.55,-.48,.20,1.02,.20,consoleBody);box(line2Console,xx,.08,-.48,.48,.12,.48,dark);}
box(line2Console,0,.72,-.45,2.20,.58,.18,consoleBody); // 前部主机/抽屉柜
// 后置大屏控制台倾斜面板
const panelFrame=box(line2Console,0,2.02,-.48,2.12,1.55,.22,consoleBody);panelFrame.rotation.x=-.16;
const cncCanvas=document.createElement('canvas');cncCanvas.width=640;cncCanvas.height=420;const cncCtx=cncCanvas.getContext('2d');
cncCtx.fillStyle='#061923';cncCtx.fillRect(0,0,640,420);cncCtx.strokeStyle='#22dce4';cncCtx.lineWidth=8;cncCtx.strokeRect(8,8,624,404);
cncCtx.fillStyle='#aafaff';cncCtx.font='bold 34px Microsoft YaHei';cncCtx.fillText('FIVE-AXIS CNC  /  产线02',28,54);
cncCtx.fillStyle='#26e0d9';cncCtx.fillRect(28,76,584,3);cncCtx.fillStyle='#b9dfe3';cncCtx.font='25px Microsoft YaHei';
cncCtx.fillText('主轴转速  3200 rpm',28,126);cncCtx.fillText('进给倍率  100%    刀具 T08',28,174);cncCtx.fillText('X +012.450   Y -008.210',28,222);cncCtx.fillText('Z +105.600   A +000.000',28,270);
cncCtx.fillStyle='#21d9a8';cncCtx.fillRect(28,306,270,12);cncCtx.fillStyle='#f3bd42';cncCtx.fillRect(310,306,150,12);cncCtx.fillStyle='#aafaff';cncCtx.font='22px Microsoft YaHei';cncCtx.fillText('加工状态：待机 / READY',28,366);
const cncTexture=new THREE.CanvasTexture(cncCanvas);const cncDisplay=new THREE.Mesh(new THREE.PlaneGeometry(1.78,1.17),new THREE.MeshBasicMaterial({map:cncTexture}));cncDisplay.position.set(-.30,2.03,-.345);cncDisplay.rotation.x=-.16;line2Console.add(cncDisplay);
// 右侧实体操作键区：方向键、功能键、数字键和急停按钮
for(let r=0;r<4;r++)for(let c=0;c<4;c++){const key=box(line2Console,.66+c*.19,1.86-r*.20,-.355,.125,.105,.045,mat((r===0&&c===0)?0x19a98b:((r===3&&c===3)?0xb83238:0x71848a),.35,.34));key.rotation.x=-.16;}
for(let i=0;i<5;i++){const k=box(line2Console,-.72+i*.25,1.35,-.37,.17,.075,.045,mat([0x1d9c9a,0x71848a,0x71848a,0xd39b32,0x1d9c9a][i],.3,.38));k.rotation.x=-.16;}
const emergency=new THREE.Mesh(new THREE.CylinderGeometry(.13,.15,.10,24),mat(0xe13b36,.25,.3));emergency.position.set(1.08,1.43,-.36);line2Console.add(emergency);
const emergencyCap=new THREE.Mesh(new THREE.CylinderGeometry(.105,.105,.045,24),mat(0xff5148,.15,.25));emergencyCap.position.set(1.08,1.50,-.36);line2Console.add(emergencyCap);
// 桌面键盘与鼠标
box(line2Console,-.40,1.235,.40,.92,.045,.34,mat(0x17252c,.25,.55));
for(let r=0;r<3;r++)for(let c=0;c<12;c++)box(line2Console,-.82+c*.075,1.263,.29+r*.075,.055,.012,.045,consoleEdge,false);
const mouse=new THREE.Mesh(new THREE.SphereGeometry(.095,16,12),mat(0x18252b,.3,.45));mouse.scale.set(.72,.28,1.15);mouse.position.set(.35,1.27,.40);line2Console.add(mouse);
// 产线02工位不设置凳子：此处仅保留电脑桌与操作终端。
for(let i=0;i<10;i++)box(secondaryLine,-10+i*2.15,.93,0,.10,.10,1.65,steel,false);
const moduleSignCanvas=document.createElement('canvas');moduleSignCanvas.width=512;moduleSignCanvas.height=128;const moduleSignCtx=moduleSignCanvas.getContext('2d');moduleSignCtx.fillStyle='#09232b';moduleSignCtx.fillRect(0,0,512,128);moduleSignCtx.strokeStyle='#21d8df';moduleSignCtx.lineWidth=5;moduleSignCtx.strokeRect(4,4,504,120);moduleSignCtx.fillStyle='#c9ffff';moduleSignCtx.font='bold 38px Microsoft YaHei';moduleSignCtx.textAlign='center';moduleSignCtx.fillText('产线 02 · 五轴联动加工模块',256,78);const moduleSign=new THREE.Mesh(new THREE.PlaneGeometry(5.8,1.1),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(moduleSignCanvas),transparent:true,side:THREE.DoubleSide}));moduleSign.position.set(0,4.15,-4.8);secondaryLine.add(moduleSign);
// 两名车间巡检工人：白色安全帽、藏青工装、银灰反光条与完整四肢
function makeWorker(x=0,z=0){
 const g=new THREE.Group();g.position.set(x,0,z);scene.add(g);
 const suit=mat(0x142d48,.18,.72),pants=mat(0x172d43,.16,.78),helmet=mat(0xf1f4f2,.12,.34),skin=mat(0xc58e70,.04,.82),boot=mat(0x111b23,.28,.7),reflect=mat(0xc5d3d1,.45,.32),yellowTrim=mat(0xe0b64b,.28,.52);
 const torso=box(g,0,1.23,0,.56,.72,.34,suit);
 // 胸前拉链、口袋和肩部反光带
 box(g,0,1.25,.176,.035,.52,.012,reflect,false);
 box(g,-.17,1.38,.181,.17,.16,.018,mat(0x203d59,.2,.7),false);
 box(g,.17,1.38,.181,.17,.16,.018,mat(0x203d59,.2,.7),false);
 for(const y of [1.02,1.58]){
  box(g,0,y,.177,.59,.055,.018,reflect,false);
 }
 // 头颈与白色安全帽（帽檐、帽壳、顶部加强筋）
 const neck=new THREE.Mesh(new THREE.CylinderGeometry(.075,.085,.13,16),skin);neck.position.set(0,1.66,0);g.add(neck);
 const head=new THREE.Mesh(new THREE.SphereGeometry(.17,22,16),skin);head.position.set(0,1.86,-.015);g.add(head);
 // 面部细节：小尺寸眼白、深色瞳孔与高光，朝向人物正前方（+Z），避免远景显得像无脸模型。
 const eyeWhite=mat(0xf1eee7,.02,.42),eyeIris=mat(0x26343b,.08,.3),eyeGlint=new THREE.MeshBasicMaterial({color:0xffffff});
 for(const ex of [-.060,.060]){
  const eye=new THREE.Mesh(new THREE.SphereGeometry(.030,14,10),eyeWhite);eye.position.set(ex,1.875,.133);g.add(eye);
  const pupil=new THREE.Mesh(new THREE.SphereGeometry(.018,12,9),eyeIris);pupil.position.set(ex,1.875,.158);g.add(pupil);
  const glint=new THREE.Mesh(new THREE.SphereGeometry(.006,8,6),eyeGlint);glint.position.set(ex-.005,1.884,.173);g.add(glint);
 }
 const nose=new THREE.Mesh(new THREE.SphereGeometry(.018,10,8),skin);nose.position.set(0,1.835,.151);g.add(nose);
 const hat=new THREE.Mesh(new THREE.SphereGeometry(.205,24,14,0,Math.PI*2,0,Math.PI/2),helmet);hat.position.set(0,2.00,-.015);g.add(hat);
 const brim=new THREE.Mesh(new THREE.CylinderGeometry(.235,.235,.035,32),helmet);brim.position.set(0,1.99,-.015);g.add(brim);
 box(g,0,2.10,-.015,.045,.045,.26,reflect,false);
 // 双臂采用独立上臂、前臂和手掌，行走时自然摆动
 const armL=new THREE.Group();armL.position.set(-.34,1.48,0);g.add(armL);
 const armR=new THREE.Group();armR.position.set(.34,1.48,0);g.add(armR);
 for(const [arm,side] of [[armL,-1],[armR,1]]){
  box(arm,0,-.19,0,.16,.40,.17,suit);
  box(arm,0,-.44,.015,.135,.34,.14,suit);
  box(arm,0,-.31,.088,.145,.045,.018,reflect,false);
  const hand=new THREE.Mesh(new THREE.SphereGeometry(.075,14,10),skin);hand.position.set(0,-.62,.015);arm.add(hand);
 }
 // 腰部与分腿结构、裤腿膝部反光条、工装鞋
 box(g,0,.80,0,.48,.22,.30,pants);
 const legL=new THREE.Group();legL.position.set(-.15,.75,0);g.add(legL);
 const legR=new THREE.Group();legR.position.set(.15,.75,0);g.add(legR);
 for(const leg of [legL,legR]){
  box(leg,0,-.25,0,.19,.48,.22,pants);
  box(leg,0,-.48,.015,.17,.40,.19,pants);
  box(leg,0,-.34,.12,.18,.045,.018,reflect,false);
  box(leg,0,-.68,.09,.25,.14,.38,boot);
 }
 // 简洁工牌与腰间工具袋
 box(g,-.22,1.18,.19,.12,.16,.025,reflect,false);
 box(g,.29,.86,.02,.16,.19,.20,mat(0x263d50,.2,.7));
 return {root:g,head,armL,armR,legL,legR,torso};
}
// 三名巡检人员分别在主产线两台电脑、产线02电脑前待命；巡检路线只走设备外围通道。
const worker=makeWorker(-11.2,4.0),worker2=makeWorker(11.2,4.0);
worker.root.rotation.y=Math.PI;worker2.root.rotation.y=Math.PI;
let workerMode='station',workerTimer=0,screenRefresh=-1,patrolEnabled=false,worker3=null;
// 主产线左右分区巡检：两名工人分别沿各自机床组外围通道及两排机床之间的横向通道行走。
// 路径点避开机床实体（机床中心约 x=-7/0/7，前后排 z=4/-5），不再走穿设备的中央折线。
const leftPatrolRoute=[
 // 传送带南侧安全通道（z=6.10），沿左侧机床前方巡视
 new THREE.Vector3(-10.2,0,6.10), new THREE.Vector3(-2.8,0,6.10),
 // 左侧机床内侧纵向通道、后侧通道及两排机床之间的横向通道
 new THREE.Vector3(-2.8,0,-7.15), new THREE.Vector3(-10.2,0,-7.15),
 new THREE.Vector3(-10.2,0,-1.50), new THREE.Vector3(-2.8,0,-1.50),
 new THREE.Vector3(-2.8,0,6.10)
];
const rightPatrolRoute=[
 // 中间小人改为主传送带巡检：从工位向南进入传送带南侧安全通道，
 // 沿传送带长度方向巡检至另一端，再严格沿原路线返回起点。
 // 传送带实体及护栏的安全边界约 z=8.77，巡检通道设在 z=9.25，避免穿越传送带。
 new THREE.Vector3(12.0,0,6.35),   // 从工位接入通道
 new THREE.Vector3(12.2,0,9.25),   // 向南到达传送带南侧
 new THREE.Vector3(-12.5,0,9.25),  // 沿传送带长度方向巡检至另一端
 new THREE.Vector3(12.2,0,9.25)    // 沿去程路线原路返回
];
// 产线02巡检路线：按用户俯视手绘图采用折线巡回，沿机床外侧通道进入中部横向通道，
// 再绕开机床端部回到外侧通道；路线点均落在设备间通道，不穿过机床实体。
const line2PatrolRoute=[
 // 产线02：按第一张图红线沿整排五轴机床外侧绕行，四角采用短斜线过渡。
 // 路线保持在设备岛外围通道，不穿越机床、中央输送带或电脑操作台。
 new THREE.Vector3(9.65,0,5.3), new THREE.Vector3(34.5,0,5.3),
 new THREE.Vector3(35.5,0,4.3), new THREE.Vector3(35.5,0,-6.4),
 new THREE.Vector3(34.5,0,-7.4), new THREE.Vector3(10.65,0,-7.4),
 new THREE.Vector3(9.65,0,-6.4)
];
function routeMetrics(route){const lengths=[];let total=0;for(let i=0;i<route.length;i++){const n=route[(i+1)%route.length];const len=route[i].distanceTo(n);lengths.push(len);total+=len;}return {lengths,total};}
function routePoint(route,metrics,distance){let d=((distance%metrics.total)+metrics.total)%metrics.total;for(let i=0;i<route.length;i++){const len=metrics.lengths[i];if(d<=len){const k=len?d/len:0;return {point:route[i].clone().lerp(route[(i+1)%route.length],k),segment:i};}d-=len;}return {point:route[0].clone(),segment:0};}
function routeDistanceToSide(route,metrics,side,z){let best=0,bestDist=Infinity,cum=0;for(let i=0;i<route.length;i++){const a=route[i],b=route[(i+1)%route.length],dx=b.x-a.x,dz=b.z-a.z;let t=0;if(Math.abs(dx)<.001)t=Math.max(0,Math.min(1,(z-a.z)/(dz||1)));else t=Math.max(0,Math.min(1,(side-a.x)/(dx||1)));const q=a.clone().lerp(b,t),err=Math.hypot(q.x-side,q.z-z);if(err<bestDist){bestDist=err;best=cum+metrics.lengths[i]*t;}cum+=metrics.lengths[i];}return best;}
function projectPositionToRoute(route,metrics,position){
 let best={distance:0,point:route[0].clone(),error:Infinity},cum=0;
 for(let i=0;i<route.length;i++){
  const a=route[i],b=route[(i+1)%route.length],ab=b.clone().sub(a);
  const denom=ab.lengthSq(),t=denom>1e-8?Math.max(0,Math.min(1,position.clone().sub(a).dot(ab)/denom)):0;
  const q=a.clone().addScaledVector(ab,t),err=q.distanceTo(position);
  if(err<best.error)best={distance:cum+metrics.lengths[i]*t,point:q,error:err};
  cum+=metrics.lengths[i];
 }
 return best;
}
function shortestRouteDirection(from,to,total){
 const forward=(to-from+total)%total,backward=(from-to+total)%total;
 return forward<=backward?1:-1;
}

function setWalkPose(person,dir,phase=0){person.root.rotation.y=Math.atan2(dir.x,dir.z);const swing=Math.sin(performance.now()*.008+phase)*.34;person.armL.rotation.x=swing;person.armR.rotation.x=-swing;person.legL.rotation.x=-swing*.78;person.legR.rotation.x=swing*.78;}
function patrolSegmentIsClear(a,b){
 const distance=a.distanceTo(b),samples=Math.max(1,Math.ceil(distance/.12));
 for(let i=0;i<=samples;i++){
  const t=i/samples,x=a.x+(b.x-a.x)*t,z=a.z+(b.z-a.z)*t;
  for(const o of patrolObstacleBoxes){if(x>=o.minX&&x<=o.maxX&&z>=o.minZ&&z<=o.maxZ)return false;}
 }
 return true;
}
function advanceAgent(agent,dt){const p=agent.person,speed=agent.speed||1.05;let remaining=speed*dt;while(remaining>0.0001&&agent.path&&agent.index<agent.path.length){const target=agent.path[agent.index],delta=target.clone().sub(p.root.position);const dist=delta.length();if(dist<.025){p.root.position.copy(target);agent.index++;continue;}const step=Math.min(remaining,dist);delta.normalize();const candidate=p.root.position.clone().addScaledVector(delta,step);if(!patrolSegmentIsClear(p.root.position,candidate)){p.armL.rotation.x=p.armR.rotation.x=0;return false;}p.root.position.copy(candidate);setWalkPose(p,delta,agent.phase||0);remaining-=step;}return !!(agent.path&&agent.index>=agent.path.length);}
function makePatrolAgent(person,route,home,side,phase,homeDistance=null,entryZ=4.0){const metrics=routeMetrics(route);return {person,route,metrics,home:new THREE.Vector3(home.x,0,home.z),side,phase,homeDistance,entryZ,mode:'station',distance:0,direction:1,speed:1.05,path:null,index:0,timer:0};}
const patrolAgents=[makePatrolAgent(worker,leftPatrolRoute,{x:-11.2,z:4.0},-10.2,0),makePatrolAgent(worker2,rightPatrolRoute,{x:11.2,z:4.0},12.0,Math.PI,null,6.35),null];
function beginPatrol(agent){const entryZ=agent.entryZ??4.0;const entry=new THREE.Vector3(agent.side,0,entryZ);agent.path=[entry];agent.index=0;agent.distance=routeDistanceToSide(agent.route,agent.metrics,agent.side,entryZ);agent.mode='outbound';}
function beginReturn(agent){if(agent.mode==='outbound'){agent.path=[agent.home];agent.index=0;agent.mode='homeward';return;}const targetDist=agent.homeDistance!==null?agent.homeDistance:routeDistanceToSide(agent.route,agent.metrics,agent.side,agent.entryZ??4.0);const forward=(targetDist-agent.distance+agent.metrics.total)%agent.metrics.total;const backward=(agent.distance-targetDist+agent.metrics.total)%agent.metrics.total;agent.direction=forward<=backward?1:-1;agent.returnTarget=targetDist;agent.mode='returnLoop';agent.path=null;agent.index=0;}
function pClone(v){return new THREE.Vector3(v.x,0,v.z);}
function updatePatrolAgent(agent,dt){
 const p=agent.person;
 if(agent.mode==='feedJoinRoute'){
  if(advanceAgent(agent,dt)){
   agent.distance=agent.feedResumeDistance;
   agent.direction=shortestRouteDirection(agent.distance,agent.feedRouteTargetDistance,agent.metrics.total);
   agent.mode='feedRouteOutbound';
  }
 }else if(agent.mode==='feedRouteOutbound'){
  const diff=agent.direction>0?(agent.feedRouteTargetDistance-agent.distance+agent.metrics.total)%agent.metrics.total:(agent.distance-agent.feedRouteTargetDistance+agent.metrics.total)%agent.metrics.total;
  const step=Math.min(diff,agent.speed*dt);
  const nextDistance=(agent.distance+agent.direction*step+agent.metrics.total)%agent.metrics.total;
  const next=routePoint(agent.route,agent.metrics,nextDistance);
  if(patrolSegmentIsClear(p.root.position,next.point)){
   agent.distance=nextDistance;
   const look=routePoint(agent.route,agent.metrics,agent.distance+agent.direction*.12).point,dir=look.sub(next.point);
   p.root.position.copy(next.point);setWalkPose(p,dir,agent.phase);
   if(diff<=step+.001){
    p.root.position.copy(agent.feedRouteTargetPoint);
    agent.distance=agent.feedRouteTargetDistance;
    agent.mode='feedStation';p.armL.rotation.x=p.armR.rotation.x=p.legL.rotation.x=p.legR.rotation.x=0;
    feedAttendantReady=true;feedSpawnTimer=FEED_INTERVAL;
    const ws=document.getElementById('workerState');if(ws)ws.textContent='上料端值守';
   }
  }else{p.armL.rotation.x=p.armR.rotation.x=0;}
 }else if(agent.mode==='feedReturnJoin'){
  if(advanceAgent(agent,dt)){
   const current=projectPositionToRoute(agent.route,agent.metrics,p.root.position);
   agent.distance=current.distance;
   agent.direction=shortestRouteDirection(agent.distance,agent.feedReturnTargetDistance,agent.metrics.total);
   agent.mode='feedRouteReturn';
  }
 }else if(agent.mode==='feedRouteReturn'){
  const diff=agent.direction>0?(agent.feedReturnTargetDistance-agent.distance+agent.metrics.total)%agent.metrics.total:(agent.distance-agent.feedReturnTargetDistance+agent.metrics.total)%agent.metrics.total;
  const step=Math.min(diff,agent.speed*dt);
  const nextDistance=(agent.distance+agent.direction*step+agent.metrics.total)%agent.metrics.total;
  const next=routePoint(agent.route,agent.metrics,nextDistance);
  if(patrolSegmentIsClear(p.root.position,next.point)){
   agent.distance=nextDistance;
   const look=routePoint(agent.route,agent.metrics,agent.distance+agent.direction*.12).point,dir=look.sub(next.point);
   p.root.position.copy(next.point);setWalkPose(p,dir,agent.phase);
   if(diff<=step+.001){
    agent.distance=agent.feedReturnTargetDistance;
    agent.direction=agent.feedResumeDirection||1;
    agent.mode='patrol';agent.feedWasPatrolling=false;
   }
  }else{p.armL.rotation.x=p.armR.rotation.x=0;}
 }else if(agent.mode==='feedOutbound'){
  if(advanceAgent(agent,dt)){agent.mode='feedStation';p.root.rotation.y=-Math.PI/2;p.armL.rotation.x=p.armR.rotation.x=p.legL.rotation.x=p.legR.rotation.x=0;feedAttendantReady=true;feedSpawnTimer=FEED_INTERVAL;const ws=document.getElementById('workerState');if(ws)ws.textContent='上料端值守';}
 }else if(agent.mode==='feedStation'){
  p.armL.rotation.x=p.armR.rotation.x=p.legL.rotation.x=p.legR.rotation.x=0;
 }else if(agent.mode==='feedReturn'){
  if(advanceAgent(agent,dt)){agent.mode='station';p.root.rotation.y=Math.PI;p.armL.rotation.x=p.armR.rotation.x=p.legL.rotation.x=p.legR.rotation.x=0;const ws=document.getElementById('workerState');if(ws)ws.textContent='电脑前待命';}
 }else if(agent.mode==='outbound'){
  if(advanceAgent(agent,dt)){agent.mode='patrol';agent.distance=routeDistanceToSide(agent.route,agent.metrics,agent.side,agent.entryZ??4.0);}
 }else if(agent.mode==='patrol'){
  const nextDistance=(agent.distance+agent.speed*dt)%agent.metrics.total;
  const here=routePoint(agent.route,agent.metrics,agent.distance),next=routePoint(agent.route,agent.metrics,nextDistance);
  if(patrolSegmentIsClear(p.root.position,next.point)){
   agent.distance=nextDistance;
   const look=routePoint(agent.route,agent.metrics,agent.distance+.12).point,dir=look.sub(next.point);
   p.root.position.copy(next.point);setWalkPose(p,dir,agent.phase);
  }else{p.armL.rotation.x=p.armR.rotation.x=0;}
 }else if(agent.mode==='returnLoop'){
  const diff=agent.direction>0?(agent.returnTarget-agent.distance+agent.metrics.total)%agent.metrics.total:(agent.distance-agent.returnTarget+agent.metrics.total)%agent.metrics.total;
  const step=Math.min(diff,agent.speed*dt),nextDistance=(agent.distance+agent.direction*step+agent.metrics.total)%agent.metrics.total;
  const here=routePoint(agent.route,agent.metrics,agent.distance),next=routePoint(agent.route,agent.metrics,nextDistance);
  if(patrolSegmentIsClear(p.root.position,next.point)){
   agent.distance=nextDistance;
   const look=routePoint(agent.route,agent.metrics,agent.distance+agent.direction*.12).point,dir=look.sub(next.point);
   p.root.position.copy(next.point);setWalkPose(p,dir,agent.phase);
   if(diff<=step+.001){agent.path=[agent.home];agent.index=0;agent.mode='homeward';}
  }else{p.armL.rotation.x=p.armR.rotation.x=0;}
 }else if(agent.mode==='homeward'){
  if(advanceAgent(agent,dt)){agent.mode='station';p.root.rotation.y=Math.PI;p.armL.rotation.x=p.armR.rotation.x=p.legL.rotation.x=p.legR.rotation.x=0;}
 }
}
window.addEventListener('twin-patrol-toggle',e=>{patrolEnabled=!!e.detail.enabled;for(const agent of patrolAgents){if(!agent)continue;if(patrolEnabled)beginPatrol(agent);else if(agent.mode!=='station')beginReturn(agent);}if(worker3){if(patrolEnabled)beginPatrol(patrolAgents[2]);else if(patrolAgents[2].mode!=='station')beginReturn(patrolAgents[2]);}document.getElementById('workerState').textContent=patrolEnabled?'三人设备巡检':'巡检人员返回工位';});
const sparkCount=90,sparkPositions=new Float32Array(sparkCount*3),sparkGeo=new THREE.BufferGeometry();sparkGeo.setAttribute('position',new THREE.BufferAttribute(sparkPositions,3));const sparks=new THREE.Points(sparkGeo,new THREE.PointsMaterial({color:0xffb34d,size:.075,transparent:true,opacity:.9}));scene.add(sparks);
function burstSparks(){for(let i=0;i<sparkCount;i++){sparkPositions[i*3]=7+(Math.random()-.5)*.8;sparkPositions[i*3+1]=1.5+Math.random()*.5;sparkPositions[i*3+2]=4+(Math.random()-.5)*.8;}sparkGeo.attributes.position.needsUpdate=true;}

let totalDetected=0,goodDetected=0,badDetected=0,missingDetected=0,rejectStored=0,activePick=null;
window.twinTelemetry={rpm:3200,temp:36.5,load:68};
function updateProductionBoard(){
 const el=id=>document.getElementById(id);
 el('output').textContent=(1286+totalDetected).toLocaleString('en-US');el('bottomOutput').textContent=(1286+totalDetected).toLocaleString('en-US');
 el('goodCount').textContent=1264+goodDetected;el('badCount').textContent=22+badDetected;el('missingCount').textContent=8+missingDetected;
 el('rejectBinCount').textContent=rejectStored;el('yieldRate').textContent=((1264+goodDetected)/(1286+totalDetected)*100).toFixed(1);
}
function logSort(message){const el=document.getElementById('sortLog');if(el)el.innerHTML=message+'<br>'+el.innerHTML.split('<br>').slice(0,2).join('<br>');}

// 工件补料安全检查：入口有足够空位才重新出现，避免重生时与其他工件重叠
function tryRespawnPart(part){
 part.visible=false;
 part.userData.state='waitingSpawn';
 part.userData.classified=false;
 part.userData.storedT=0;
 return true;
}

function classifyPart(part){
 if(part.userData.classified)return;
 part.userData.classified=true;totalDetected++;document.getElementById('detectCount').textContent=totalDetected;
 document.getElementById('detectState').textContent=part.userData.bad?'发现缺陷':'合格';
 if(part.userData.bad){
  badDetected++;if(part.userData.missing)missingDetected++;
   if(badDetected%3===0){const ss=document.getElementById('systemState');if(ss){ss.textContent='连续缺陷告警';ss.style.color='#ff6b70';}logSort('<span style="color:#ff6b70">异常：连续检测到 3 件缺陷，请复核上游工序</span>');setTimeout(()=>{const e=document.getElementById('systemState');if(e){e.textContent='正常';e.style.color='#39e8b6';}},5000);}
  // 工件停在机械臂正前方的固定抓取点，避免机械臂追逐移动工件
  part.position.set(-1.1,1.12,BELT_Z);
  part.userData.state='rejecting';part.userData.pickT=0;
  part.userData.pickStart=new THREE.Vector3(-1.1,1.12,BELT_Z);
  activePick=part;workerMode='inspectReject';workerTimer=0;const ws=document.getElementById('workerState');if(ws)ws.textContent='查看废品区';const rs=document.getElementById('robotState');if(rs)rs.textContent='抓取中';const rd=document.getElementById('robotDot');if(rd)rd.className='dot warn';burstSparks();
  logSort('<span style="color:#ff6b70">缺陷报警：工件 #'+(part.userData.index+1)+'，机械臂准备抓取</span>');
 }
 else{goodDetected++;part.userData.state='passed';logSort('<span style="color:#42e6bd">工件 #'+(part.userData.index+1)+' 检测合格，继续输送</span>');}
 updateProductionBoard();
}
// 厂房支撑架整体向后移动，六台机床本身的位置、尺寸和朝向不变
// 相比原位置，前后两排支撑架均向-Z方向移动2.5
const FRAME_BACK_Z=-17.0;
const FRAME_FRONT_Z=10.5;
const FRAME_CENTER_Z=(FRAME_BACK_Z+FRAME_FRONT_Z)/2;
const FRAME_DEPTH=FRAME_FRONT_Z-FRAME_BACK_Z;

for(let x=-13;x<=13;x+=6.5){
 for(let z of [FRAME_BACK_Z,FRAME_FRONT_Z]){
  box(scene,x,5,z,.25,10,.25,steel);
 }
 // 顶部纵向连接梁随立柱跨度同步调整
 box(scene,x,9.9,FRAME_CENTER_Z,.22,.22,FRAME_DEPTH,steel);
}
// 前后顶部横梁
for(let z of [FRAME_BACK_Z,FRAME_FRONT_Z]){
 box(scene,0,9.8,z,27,.25,.25,steel);
}

// 厂房屋顶、屋面檩条、通风管道、消防管线与工业顶灯
const roofMat=new THREE.MeshStandardMaterial({color:0x26363d,metalness:.35,roughness:.78,transparent:true,opacity:.18,depthWrite:false}), pipeMat=mat(0xb34b3d,.55,.42), ductMat=mat(0x7e8d90,.72,.38);
box(scene,0,10.35,-3,58,.22,36,roofMat,false);
for(let z=-19;z<=13;z+=4) box(scene,0,10.18,z,58,.16,.16,steel,false);
for(let x=-27;x<=27;x+=9){const duct=new THREE.Mesh(new THREE.CylinderGeometry(.28,.28,52,16),ductMat);duct.rotation.z=Math.PI/2;duct.position.set(x,9.55,-2);scene.add(duct);const firePipe=new THREE.Mesh(new THREE.CylinderGeometry(.075,.075,52,12),pipeMat);firePipe.rotation.z=Math.PI/2;firePipe.position.set(x,9.15,7);scene.add(firePipe);for(let z=-18;z<=12;z+=6){box(scene,x,9.82,z,1.65,.12,.48,mat(0xd8e4d8,.2,.25,0x566b55),false);const pl=new THREE.PointLight(0xffe8bd,3.1,9);pl.position.set(x,8.9,z);scene.add(pl);}}
for(let x=-24;x<=24;x+=8){box(scene,x,8.95,-2,.10,.10,28,pipeMat,false);for(let z=-14;z<=10;z+=6){const nozzle=new THREE.Mesh(new THREE.CylinderGeometry(.045,.08,.22,10),pipeMat);nozzle.position.set(x,8.78,z);scene.add(nozzle);}}
function warningSign(x,y,z,textLabel){
 const g=new THREE.Group();
 // 标识牌下移至正常视线高度，并增加落地立柱和底座，避免牌子悬空
 g.position.set(x,1.78,z);scene.add(g);
 box(g,0,0,0,1.25,.78,.09,yellow,false);
 box(g,0,0,.055,1.08,.60,.025,dark,false);
 const c=document.createElement('canvas');c.width=256;c.height=128;
 const ctx=c.getContext('2d');ctx.fillStyle='#f2b72c';
 ctx.font='bold 25px sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';
 ctx.fillText(textLabel,128,64);
 const face=new THREE.Mesh(new THREE.PlaneGeometry(1.02,.52),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c),transparent:true}));
 face.position.z=.075;g.add(face);
 // 立柱从牌子背后延伸至地面，底部用加宽底板固定
 box(g,0,-.88,-.035,.13,1.76,.13,steel);
 box(g,0,-1.72,-.035,.52,.12,.42,dark);
 box(g,0,-1.64,-.035,.38,.08,.30,steel);
}
warningSign(-13,2.2,5.5,'安全通道');
// 工位工作台、实时数据屏、工位椅、工具箱与线槽
const workstationScreens=[];
function makeWorkstation(x,z,label){const g=new THREE.Group();g.position.set(x,0,z);scene.add(g);box(g,0,.92,0,2.0,.12,1.05,mat(0x59666a,.65,.65));box(g,0,.48,-.36,1.45,.78,.12,steel);box(g,0,1.55,-.22,.92,.62,.10,dark);const sc=document.createElement('canvas');sc.width=512;sc.height=300;const sx=sc.getContext('2d');sx.fillStyle='#061923';sx.fillRect(0,0,512,300);sx.fillStyle='#35e4df';sx.font='bold 30px sans-serif';sx.fillText(label,22,42);sx.fillStyle='#9de8e5';sx.font='22px sans-serif';sx.fillText('CAM-01  ONLINE',22,95);sx.fillText('检测记录  /  分拣日志',22,142);sx.fillStyle='#16d9df';sx.fillRect(22,168,460,3);sx.fillStyle='#b7d9dc';sx.font='20px sans-serif';sx.fillText('等待实时数据...',22,214);const screenTexture=new THREE.CanvasTexture(sc);const screenMaterial=new THREE.MeshBasicMaterial({map:screenTexture});const screen=box(g,0,1.56,-.145,.82,.48,.018,screenMaterial,false);workstationScreens.push({screen,label,canvas:sc,ctx:sx,texture:screenTexture});// 工位椅：座面下增加四条落地椅腿，靠背与座面连接，消除悬空感
 box(g,0,.55,1.05,.68,.14,.68,dark);
 for(const sx0 of [-.24,.24])for(const sz0 of [.82,1.28]){
  box(g,sx0,.275,sz0,.075,.55,.075,steel);
  box(g,sx0,.045,sz0,.14,.07,.14,rubberMachine,false);
 }
 // 靠背支架连接座面，靠背下沿贴近座面
 box(g,0,.82,1.34,.075,.58,.075,steel);
 box(g,0,1.02,1.37,.62,.48,.12,mat(0x263b42,.45,.7));box(g,-.78,.36,-.1,.72,.48,.55,mat(0x29363b,.7,.55));for(let i=0;i<3;i++)box(g,-.78,.65+i*.08,-.1,.48,.025,.42,steel,false);return g;}
makeWorkstation(11.2,2.0,'A01 操作台');makeWorkstation(-11.2,1.9,'视觉检测操作台');
// 产线02操作员初始站立在电脑桌旁；启动巡检后沿产线外围路线巡检。
const line2DeskX=23,line2DeskZ=1.3;
// 产线02电脑与对应工人一起移至产线中段；工人站在电脑桌前方的安全通道。
const line2WorkerHomeX=23;
const line2WorkerStandZ=2.75; // 向电脑方向再前移0.30，巡检返回目标同步使用此站位
worker3=makeWorker(line2WorkerHomeX,line2WorkerStandZ);worker3.root.rotation.y=Math.PI;
// 返回目标为电脑工位旁的站立点；巡检关闭后沿通道返回并保持站立。
patrolAgents[2]=makePatrolAgent(worker3,line2PatrolRoute,{x:line2WorkerHomeX,z:line2WorkerStandZ},23,Math.PI*.5,null);
// 02产线从电脑前方新站位沿直线走到外围路线接入点，避免路线起步时跳位。
patrolAgents[2].entryZ=5.3;
// 工人碰撞安全区：所有障碍物在实际外形尺寸上增加安全余量，按人物中心点进行连续线段采样。
// 机床、传送带、电脑桌均作为不可穿越区域；巡检路线与返回路线都经过同一套检查。
const patrolObstacleBoxes=[];
function addPatrolObstacle(cx,cz,hx,hz,margin=.34){patrolObstacleBoxes.push({minX:cx-hx-margin,maxX:cx+hx+margin,minZ:cz-hz-margin,maxZ:cz+hz+margin});}
// 主产线五台机床（保留设备自身真实占地尺寸）
for(const m of machines)addPatrolObstacle(m.position.x,m.position.z,2.18,1.62,.34);
// 主传送带及两侧护栏
addPatrolObstacle(BELT_X,BELT_Z,BELT_LENGTH/2,.90,.32);
// 两台主产线电脑工作台
addPatrolObstacle(11.2,2.0,1.05,.62,.34);
addPatrolObstacle(-11.2,1.9,1.05,.62,.34);
// 产线02四台五轴机床：父组坐标(23,-1) + 子机床局部坐标
for(const localX of [-8,-2.7,2.6,7.9])addPatrolObstacle(23+localX,-1-3.15,1.92,1.58,.36);
// 产线02中央传送带与大型 CNC 操作台
addPatrolObstacle(23,-1,11.5,.78,.38);
addPatrolObstacle(line2DeskX,line2DeskZ,1.40,.90,.38);
// 计算离传送带上料端最近的巡检人员。当前场景中会选中主产线右侧工人 W02。
const feedHeadPoint=new THREE.Vector3(BELT_RIGHT-.8,0,BELT_Z);
feedAttendantAgent=patrolAgents.filter(Boolean).reduce((best,agent)=>{
 const d=agent.person.root.position.distanceToSquared(feedHeadPoint);
 return !best||d<best.distance?{agent,distance:d}:best;
},null)?.agent||null;
function beginFeedAttendant(agent){
 if(!agent)return;
 // 如果工人正在设备巡检，先接入其当前巡检路线，再沿路线前往传送带上料端，
 // 不从当前位置直接切直线穿越设备；记录原巡检位置，供零件检测结束后接回路线。
 if(agent.mode==='patrol'){
  const current=projectPositionToRoute(agent.route,agent.metrics,agent.person.root.position);
  const feedTarget=projectPositionToRoute(agent.route,agent.metrics,new THREE.Vector3(12.2,0,BELT_Z));
  agent.feedWasPatrolling=true;
  agent.feedResumeDistance=current.distance;
  agent.feedResumeDirection=agent.direction||1;
  agent.feedResumePoint=current.point.clone();
  agent.feedRouteTargetDistance=feedTarget.distance;
  agent.feedRouteTargetPoint=feedTarget.point.clone();
  agent.path=[current.point.clone()];agent.index=0;agent.mode='feedJoinRoute';
  return;
 }
 const staging=new THREE.Vector3(12.2,0,4.0);
 const feedStand=new THREE.Vector3(12.2,0,BELT_Z);
 agent.feedWasPatrolling=false;
 agent.path=[staging,feedStand];agent.index=0;agent.mode='feedOutbound';
}
function beginFeedAttendantReturn(agent){
 if(!agent)return;
 feedAttendantReady=false;
 if(agent.feedWasPatrolling){
  const current=projectPositionToRoute(agent.route,agent.metrics,agent.person.root.position);
  agent.distance=current.distance;
  agent.feedReturnTargetDistance=agent.feedResumeDistance;
  agent.direction=shortestRouteDirection(agent.distance,agent.feedReturnTargetDistance,agent.metrics.total);
  if(current.error>.04){
   agent.path=[current.point.clone()];agent.index=0;agent.mode='feedReturnJoin';
  }else{
   agent.mode='feedRouteReturn';
  }
  return;
 }
 agent.path=[new THREE.Vector3(12.2,0,4.0),agent.home.clone()];agent.index=0;agent.mode='feedReturn';
}
box(scene,0,.35,-8.1,29,.22,.38,ductMat);for(let x=-14;x<=14;x+=2)box(scene,x,.48,-8.1,.045,.08,.42,steel,false);
// 设备状态灯
const lamps=[];
machines.forEach((m,i)=>{
 const l=new THREE.Mesh(new THREE.SphereGeometry(.12,12,12),new THREE.MeshBasicMaterial({color:i===2?0xffb52e:0x13f2c1}));
 l.position.set(m.position.x,m.position.y+3.3,m.position.z);scene.add(l);lamps.push(l);
});

function animate(){
 requestAnimationFrame(animate);
 const t=performance.now()*.001;
 if(Math.floor(t)!==screenRefresh){screenRefresh=Math.floor(t);workstationScreens.forEach(item=>{const c=item.ctx;c.fillStyle='#061923';c.fillRect(0,0,512,300);c.fillStyle='#35e4df';c.font='bold 30px sans-serif';c.fillText(item.label,22,42);c.fillStyle='#9de8e5';c.font='22px sans-serif';c.fillText('主轴 '+(window.twinTelemetry?.rpm||3200)+' rpm',22,95);c.fillText('温度 '+(window.twinTelemetry?.temp||36.5)+' ℃',22,137);c.fillText('合格 '+goodDetected+' / 不良 '+badDetected,22,179);c.fillStyle='#16d9df';c.fillRect(22,205,460,3);c.fillStyle='#b7d9dc';c.font='18px sans-serif';c.fillText(activePick?'机械臂抓取缺陷件中':'CAM-01 在线 · '+totalDetected+' 件已检测',22,248);item.texture.needsUpdate=true;});}
 if(activePick){
  const p=activePick;p.userData.pickT+=.012;const q=Math.min(p.userData.pickT,1);
  const p0=p.userData.pickStart;
  const grip=new THREE.Vector3(-1.1,1.34,BELT_Z);       // 夹爪抬离传送带
  const lifted=new THREE.Vector3(-1.1,2.0,7.95);
  const carry=new THREE.Vector3(-1.1,1.95,10.75);     // 抬高后绕过传送带侧边
  const drop=new THREE.Vector3(-1.1,1.62,11.65);      // 废品箱顶部开口中心
  if(q<.22){
   const k=q/.22;robot.shoulder.rotation.x=-1.05*k;robot.elbow.rotation.x=.62*k;
   robot.fingerL.position.x=-.19+.10*k;robot.fingerR.position.x=.19-.10*k;
   p.position.lerpVectors(p0,grip,k);
  }else if(q<.42){
   const k=(q-.22)/.20;robot.shoulder.rotation.x=-1.05-.10*k;robot.elbow.rotation.x=.62-.12*k;
   p.position.lerpVectors(grip,lifted,k);
  }else if(q<.72){
   const k=(q-.42)/.30;robot.shoulder.rotation.x=-1.15+2.05*k;robot.elbow.rotation.x=.50-.85*k;
   p.position.lerpVectors(lifted,carry,k);
  }else if(q<.90){
   const k=(q-.72)/.18;robot.shoulder.rotation.x=.90-.08*k;robot.elbow.rotation.x=-.35+.07*k;
   p.position.lerpVectors(carry,drop,k);
  }else{
   const k=(q-.90)/.10;robot.shoulder.rotation.x=.82*(1-k);robot.elbow.rotation.x=-.28*(1-k);
   p.position.lerpVectors(drop,new THREE.Vector3(-1.1,1.05,11.75),k);
   robot.fingerL.position.x=-.09-.10*k;robot.fingerR.position.x=.09+.10*k;
  }
  robot.wrist.rotation.x=-.10;
  if(q>=1){p.visible=false;p.userData.state='stored';p.userData.storedT=0;rejectStored++;activePick=null;robot.shoulder.rotation.x=0;robot.elbow.rotation.x=0;robot.wrist.rotation.x=0;robot.fingerL.position.x=-.19;robot.fingerR.position.x=.19;logSort('<span style="color:#ff7777">缺陷件已投入旁侧废品箱</span>');const rs=document.getElementById('robotState');if(rs)rs.textContent='复位中';setTimeout(()=>{if(rs)rs.textContent='待机';},650);const rd=document.getElementById('robotDot');if(rd)rd.className='dot';updateProductionBoard();}
 }else if(autoDetectionEnabled){robot.shoulder.rotation.x=Math.sin(t*1.2)*.035;robot.elbow.rotation.x=.10+Math.sin(t*1.2+1)*.025;robot.wrist.rotation.x=Math.sin(t*.9)*.025;}else{robot.shoulder.rotation.x=0;robot.elbow.rotation.x=0;robot.wrist.rotation.x=0;}
 // 主轴旋转及告警灯与实时转速/温度联动；机床观察门保持固定关闭
 const tele=window.twinTelemetry||{rpm:3200,temp:36.5};
 machineDynamics.forEach(d=>{d.spindle.rotation.y+=Math.max(.008,(tele.rpm||3200)/3200*.045);const hot=(tele.temp||36.5)>36.9;d.beacon.material.color.setHex(hot?0xff5a35:0x27e5a0);d.beacon.material.emissive.setHex(hot?0x8a1808:0x087c45);});
 fiveAxisDynamics.forEach((d,i)=>{if(d.spindle)d.spindle.rotation.y+=Math.max(.008,(tele.rpm||3200)/3200*.04);if(d.trunnion)d.trunnion.rotation.x=Math.sin(t*.42+i*.7)*.045;if(d.mag)d.mag.rotation.x+=.0015;});
 // 双人巡检沿机床外围持续行走；缺陷分拣时第一名工人短暂转头关注
 if(workerMode==='inspectReject'){worker.head.rotation.y=.48;worker.armR.rotation.x=-.25+Math.sin(t*5)*.045;workerTimer+=.016;if(workerTimer>2.8){workerMode=patrolEnabled?'patrol':'station';workerTimer=0;worker.head.rotation.y=0;}}
 patrolAgents.forEach(agent=>{if(agent)updatePatrolAgent(agent,1/60);});if(!patrolEnabled&&patrolAgents.every(agent=>agent&&agent.mode==='station')){const ws=document.getElementById('workerState');if(ws)ws.textContent='电脑前待命';}
 if(Math.floor(t*2)%7===0&&Math.random()<.035)burstSparks();
 // 远距离自动降低第二模块细节负载（LOD）
 secondaryLine.visible=camera.position.distanceTo(secondaryLine.position)<58;
 // 零件检测开启后，先等待值守工人抵达上料端，再按间隔逐件生成新零件。
 if(materialFeedEnabled&&feedAttendantReady){
  feedSpawnTimer+=1/60;
  if(feedSpawnTimer>=FEED_INTERVAL){feedSpawnTimer=0;spawnNextPart();}
 }
 // 只要传送带上还有零件，就持续运行；关闭零件检测只停止新增，不停止已有零件输送。
 if(workpieces.some(part=>part.visible&&(part.userData.state==='moving'||part.userData.state==='passed'||part.userData.state==='queued'))){
  beltRollers.forEach(roller=>{roller.rotation.x-=.045;});
 }
 workpieces.forEach(part=>{
  if(!part.visible)return;
  if(part.userData.state==='rejecting')return;
  if(part.userData.state==='queued'){
   if(!activePick&&autoDetectionEnabled){part.userData.state='moving';classifyPart(part);}
   return;
  }
  if(part.userData.state==='moving'||part.userData.state==='passed'){
   let blockedByPart=false;
   for(const other of workpieces){
    if(other===part||!other.visible)continue;
    const gap=part.position.x-other.position.x;
    if(gap>0&&gap<2.7&&Math.abs(part.position.z-other.position.z)<.45){blockedByPart=true;break;}
   }
   // 已经生成的零件始终沿传送带运行；关闭上料功能不影响在途零件。
   if(!blockedByPart)part.position.x-=.018;
   if(autoDetectionEnabled&&!part.userData.classified&&part.position.x<=-1.1){
    if(activePick&&part.userData.bad){part.position.x=-1.1;part.userData.state='queued';}
    else classifyPart(part);
   }
   if(part.position.x<BELT_LEFT+.25)tryRespawnPart(part);
  }
 });
 detectFrame.material.opacity=autoDetectionEnabled?(.55+.45*Math.sin(t*3)):.10;detectFrame.material.transparent=true;detectBeam.intensity=autoDetectionEnabled?(4+1.5*Math.sin(t*4)):0;
 controls.update();renderer.render(scene,camera);
}
animate();
addEventListener('resize',()=>{
 camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();
 renderer.setSize(innerWidth,innerHeight);
});
</script>

<script>
let auto=false,feedOn=false,patrolOn=false;
function updateClock(){
 const d=new Date();
 document.getElementById('clock').textContent=d.toLocaleDateString('zh-CN')+' '+d.toLocaleTimeString('zh-CN',{hour12:false});
}
updateClock();setInterval(updateClock,1000);window.twinTelemetry={rpm:3200,temp:36.5,load:68};
function toggleAuto(){
 auto=!auto;
 const b=document.getElementById('autoBtn');
 b.classList.toggle('active',auto);b.textContent='缺陷检测';
 window.dispatchEvent(new CustomEvent('twin-auto-toggle',{detail:{enabled:auto}}));
 showToast(auto?'缺陷检测已启动：相机开始识别传送带零件':'缺陷检测已关闭：相机停止识别');
}
function toggleFeed(){
 feedOn=!feedOn;const b=document.getElementById('feedBtn');
 b.classList.toggle('active',feedOn);b.textContent=feedOn?'停止零件检测':'零件检测';
 window.dispatchEvent(new CustomEvent('twin-feed-toggle',{detail:{enabled:feedOn}}));
 showToast(feedOn?'零件检测已启动：最近的工人前往上料端，抵达后逐件生成零件':'已停止生成新零件；传送带上的零件继续运行，工人返回工位');
}
function togglePatrol(){
 patrolOn=!patrolOn;const b=document.getElementById('patrolBtn');
 b.classList.toggle('active',patrolOn);
 window.dispatchEvent(new CustomEvent('twin-patrol-toggle',{detail:{enabled:patrolOn}}));
 showToast(patrolOn?'三名巡检人员已启动，沿设备外围通道巡检':'巡检已关闭，人员正沿安全通道返回电脑工位');
}
function selectDevice(el,name){
 document.querySelectorAll('.device').forEach(x=>x.classList.remove('selected'));
 el.classList.add('selected');
 document.getElementById('modalTitle').textContent=name;
 document.getElementById('modalBody').innerHTML='<p>设备状态：运行中</p><p>所属产线：智能加工生产线 01</p><p>当前工序：工件输送 / 自动加工</p><p>提示：当前参数为界面演示数据，接入真实设备后可显示现场数据。</p><button class="action" onclick="showToast(\'已发送设备状态刷新请求\')">刷新设备数据</button><button class="action" onclick="toggleDeviceState(this)">切换启停状态</button>';
 openPanel('device');
}
function toggleDeviceState(btn){
 const running=btn.textContent.includes('切换启停');
 btn.textContent=running?'设备已暂停（点击恢复）':'切换启停状态';
 showToast(running?'演示设备已暂停':'演示设备已恢复运行');
}
function openPanel(type){
 const mask=document.getElementById('modalMask'),title=document.getElementById('modalTitle'),body=document.getElementById('modalBody');
 if(type==='monitor'){
  title.textContent='生产线数据监测';
  body.innerHTML='<p>主轴转速：'+document.getElementById('rpm').textContent+' rpm</p><p>主轴负载：'+document.getElementById('load').textContent+'%</p><p>设备温度：'+document.getElementById('temp').textContent+' ℃</p><p>视觉相机：CAM-01 在线</p><p>检测结果为演示数据；接入 ONNX 模型后显示真实识别类别与置信度。</p>';
 }else if(type==='inspect'){
  title.textContent='设备巡检任务';
  body.innerHTML='<p>巡检对象：A01 数控加工中心、CAM-01 工业相机、传送带 D04、机械臂 C03、工人 W01</p><p>巡检项目：设备在线状态、温度、运行负载、相机画面、输送线运行情况、废品箱容量。</p><p>检测画面：CAM-01 当前工件帧（演示数据）</p><p>分拣日志：'+document.getElementById('sortLog').innerText+'</p><p id="inspectResult">巡检人员：2 名工人待命。点击开始巡检后，两名巡检工人将沿机床外围路线行走。</p><button class="action" onclick="togglePatrol()">开始 / 停止双人巡检</button>';
 }else if(type==='device'){
  // 设备详情内容已由 selectDevice 填充
 }
 mask.classList.add('show');
}
function runInspection(){
 togglePatrol();const result=document.getElementById('inspectResult');if(result)result.textContent=patrolOn?'两名巡检工人正在沿机床外围巡检。':'巡检已暂停，两名工人返回待命状态。';
}
function closePanel(e){if(!e||e.target.id==='modalMask')document.getElementById('modalMask').classList.remove('show');}
function resetCameraView(){window.dispatchEvent(new Event('reset-twin-camera'));showToast('3D视角已复位');}
function showToast(msg){
 const t=document.getElementById('toast');t.textContent=msg;t.classList.add('show');
 clearTimeout(window.toastTimer);window.toastTimer=setTimeout(()=>t.classList.remove('show'),1800);
}
setInterval(()=>{
 if(!auto)return;
 document.getElementById('rpm').textContent=3200+Math.floor(Math.random()*45-22);
 document.getElementById('load').textContent=66+Math.floor(Math.random()*6);
 document.getElementById('temp').textContent=(36.3+Math.random()*.6).toFixed(1);window.twinTelemetry={rpm:Number(document.getElementById('rpm').textContent),temp:Number(document.getElementById('temp').textContent),load:Number(document.getElementById('load').textContent)};
},1800);
</script>
</body>
</html>
"""

components.html(html, height=980, scrolling=False)
