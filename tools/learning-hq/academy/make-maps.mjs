import fs from 'fs';import * as tc from 'topojson-client';import * as ts from 'topojson-simplify';import {geoPath,geoEquirectangular} from 'd3-geo';
const J=f=>JSON.parse(fs.readFileSync(f));let us=J('node_modules/us-atlas/states-albers-10m.json');us=ts.presimplify(us);us=ts.simplify(us,3);
const P=geoPath().digits(0),st={};const skip=new Set(['District of Columbia','Puerto Rico','American Samoa','Guam','Commonwealth of the Northern Mariana Islands','United States Virgin Islands']);
for(const f of tc.feature(us,us.objects.states).features)if(!skip.has(f.properties.name)){const d=P(f);if(!d)throw f.properties.name;const c=P.centroid(f);st[f.properties.name]=[d,Math.round(c[0]),Math.round(c[1])]}
const w=J('node_modules/world-atlas/land-110m.json'),pr=geoEquirectangular().scale(960/(2*Math.PI)).translate([480,240]),W=geoPath(pr).digits(0);
const land=W(tc.feature(w,w.objects.land));const at=(lon,lat)=>pr([lon,lat]).map(Math.round);
const places={'Africa':at(20,5),'Antarctica':at(60,-78),'Asia':at(95,45),'Australia':at(134,-25),'Europe':at(18,50),'North America':at(-100,45),'South America':at(-60,-12),'Arctic Ocean':at(-160,82),'Atlantic Ocean':at(-38,25),'Indian Ocean':at(78,-25),'Pacific Ocean':at(-140,5),'Southern Ocean':at(-20,-63)};
const o={usStates:st,land,places};fs.writeFileSync(process.argv[2],JSON.stringify(o)+'\n');console.log(Object.keys(st).length,'states',JSON.stringify(o).length);
