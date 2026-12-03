import fs from 'node:fs';
import {value} from './model.mjs';
const [path,scenario='base']=process.argv.slice(2);
if(!path) throw Error('Provide an input JSON path');
const input=JSON.parse(fs.readFileSync(path,'utf8'));
const v=value(input,scenario);
console.log(JSON.stringify({scenario,per_share:v.per_share,wacc:v.wacc,terminal_share:v.terminal_share,bridge:v.bridge,shares:v.shares}));
