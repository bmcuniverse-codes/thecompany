import fs from 'node:fs/promises';
import {seed} from '../lib/seed.mjs';
import {site,updateSite} from '../lib/store.mjs';
try{process.loadEnvFile('.env.local')}catch(e){if(e.code!=='ENOENT')throw e}
const state=await site();
if(state.draft.designVersion===2){console.log('Draft already uses v2. No changes made.');process.exit(0)}
const backup=`bmc-site-backup-${Date.now()}.json`;await fs.writeFile(backup,JSON.stringify(state,null,2),{flag:'wx',mode:0o600});
const d=state.draft;
for(const key of ['accent','background','text','surface','radius','spacing','logo','lightLogo'])d.settings[key]=seed.settings[key];
for(const key of ['faqs','team'])for(const item of seed[key])if(!d[key].some(x=>x.slug===item.slug))d[key].push(structuredClone(item));
for(const member of d.team)member.socials??=[];
const home=d.pages.find(p=>p.slug==='home'),fresh=seed.pages.find(p=>p.slug==='home');
if(home){for(const type of ['logos','faq'])if(!home.sections.some(x=>x.type===type)){const item=structuredClone(fresh.sections.find(x=>x.type===type));home.sections.splice(type==='logos'?1:Math.max(1,home.sections.length-1),0,item);}const team=home.sections.find(x=>x.type==='team');if(team?.heading==='The person behind the direction.')Object.assign(team,{heading:'The people behind BMC.',body:'The team bringing strategy, technology and creative thinking together.'});}
for(const form of d.forms)for(const f of form.fields)f.label=f.label.replace('Phone / WhatsApp','Phone or WhatsApp').replace('Company / business name','Company or business name');
d.designVersion=2;await updateSite(state);console.log(`Saved upgraded draft. Backup: ${backup}. Review in Studio, then publish. CRM and media were not changed. Keep backup private.`);
