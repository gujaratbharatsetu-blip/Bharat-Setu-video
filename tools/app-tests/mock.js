const fs=require('fs');let cell;const R={analytics:[]};
global.PropertiesService={getScriptProperties:()=>({getProperty:()=>'X'})};global.ScriptApp={getProjectTriggers:()=>[],newTrigger:()=>({timeBased:()=>({everyMinutes:()=>({create(){}})})})};
global.SpreadsheetApp={openById:()=>({getSheetByName:()=>null,insertSheet:()=>({getRange:()=>({setValue:v=>cell=v})})})};
const v=x=>({value:String(x)});
global.AnalyticsData={Properties:{runRealtimeReport:q=>({rows:[{metricValues:[v(q.dimensionFilter?2:5)]}]}),runReport:q=>{const d=(q.dimensions||[]).map(x=>x.name)[0];if(d==='city')return{rows:[{dimensionValues:[v('Surat')],metricValues:[v(9)]},{dimensionValues:[v('(not set)')],metricValues:[v(3)]}]};if(d==='eventName')return{rows:[{dimensionValues:[v('app_button'),v('d')],metricValues:[v(4)]},{dimensionValues:[v('app_button'),v('m')],metricValues:[v(14)]}]};return{rows:[{dimensionValues:[v('d')],metricValues:[v(7),v(12)]},{dimensionValues:[v('m')],metricValues:[v(70),v(1200)]}]}}}};
(0,eval)(fs.readFileSync('/tmp/s.js','utf8')+';setup()');fs.writeFileSync('/tmp/web.json',cell);
