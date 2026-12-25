// Visitor counting (Google Analytics, property "Bharat Setu Website"). Only counts are sent: never names, numbers or anything typed in a form.
// The automatic "enhanced measurement" is switched off in Analytics on purpose, because it would send the WhatsApp links with the form text in them.
{const ID='G-T1T1T72VWJ',LIVE=location.hostname==='gujaratbharatsetu-blip.github.io';
const APP=matchMedia('(display-mode:standalone)').matches||navigator.standalone===true;
window.dataLayer=window.dataLayer||[];const g=function(){dataLayer.push(arguments)};
window.stat=(n,o)=>{if(LIVE)g('event',n,o||{})};
// The first page is counted by Google's own "config" call; only later pages are sent as page_view, so nothing is counted twice.
let last=null;window.statPage=(p,t)=>{if(!LIVE||p===last)return;const at={page_title:t||document.title,page_location:location.origin+'/Bharat-Setu-video/'+p};
 if(last===null){g('js',new Date());g('config',ID,{...at,allow_google_signals:false,allow_ad_personalization_signals:false,user_properties:{opened_as:APP?'app':'website'}});
  const s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ID;document.head.append(s);if(APP)stat('app_open')}
 else{g('set',at);g('event','page_view',at)}
 last=p};
addEventListener('appinstalled',()=>stat('app_install'));
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href]');if(!a)return;const y=a.href.match(/youtube\.com\/(?:watch\?v=|shorts\/)([\w-]{11})/);
 if(y)stat('youtube_video',{content_type:'video',content_id:((a.querySelector('b')||a).textContent||y[1]).trim().slice(0,95)});else if(/sub_confirmation/.test(a.href))stat('subscribe_click');else if(a.href.startsWith('https://wa.me/?'))stat('share_whatsapp');else if(a.href==='tel:1962')stat('call_1962')},true)}
