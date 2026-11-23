// Static one-dimensional two-slot Moreau receiving-relaxation diagnostic.
// This is numerical evidence only, not a native law or complete current proof.
// The stable measure convention is |w|^(-1-sigma) dw; paired integration is over w>0.
// Gaussian and mark quadratures, the analytic small-mark curvature and limiting tail are explicit.
// Run by importing probe from this module; it uses only standard JavaScript Math.

function probe(par){
const {p,k,sigma}=par, epsW=par.weight??1/k, d=par.distance??1, D=d/Math.sqrt(p), m=2/p, K=k/2,b=1-p;
const weights=[epsW,1-epsW], centers=[-D/2,D/2], logOdds=Math.log(weights[1]/weights[0]);
const normal=x=>Math.exp(-x*x/2)/Math.sqrt(2*Math.PI);
const soft=x=>x>35?x+Math.log1p(Math.exp(-x)):x< -35?Math.exp(x):Math.log1p(Math.exp(x));
const logadd=(x,y)=>Math.max(x,y)+Math.log1p(Math.exp(-Math.abs(x-y)));
function gl(n){let x=[],w=[];for(let j=1;j<=n;j++){let z=Math.cos(Math.PI*(j-.25)/(n+.5));let pp=0;for(let it=0;it<20;it++){let p0=1,p1=z;for(let a=2;a<=n;a++){let q=((2*a-1)*z*p1-(a-1)*p0)/a;p0=p1;p1=q;}pp=n*(z*p1-p0)/(z*z-1);let zn=z-p1/pp;if(Math.abs(zn-z)<1e-15){z=zn;break;}z=zn;}x.push(z);w.push(2/((1-z*z)*pp*pp));}return{x,w};}
const rule=gl(par.gaussN??12), markRule=gl(par.markN??8);
function gaussian(a,fn){let knots=[-11,-8,-6,-4,-2,-1,0,1,2,4,6,8,11], mid=-a/D;
for(const off of [-12,-6,-3,-1,0,1,3,6,12]){let q=mid+off/D;if(q>-11&&q<11)knots.push(q);}
knots.sort((a,b)=>a-b);let ans=0;
for(let j=1;j<knots.length;j++){let l=knots[j-1],r=knots[j];if(r-l<1e-13)continue;let c=(l+r)/2,h=(r-l)/2;
for(let n=0;n<rule.x.length;n++){let xi=c+h*rule.x[n];ans+=h*rule.w[n]*normal(xi)*fn(xi,a+D*xi);}}return ans;}
function rem(x){if(x>=0){let z=b*Math.log1p(Math.exp(-x));let le=z<1e-9?Math.log(b)-x:Math.log(Math.expm1(z));return Math.max(0,1-Math.exp(b*x+le));}
return Math.max(0,Math.exp(b*x)-Math.expm1(b*Math.log1p(Math.exp(x))));}
function stats(a,need=false){let L=b*a+.5*b*b*D*D;let er=gaussian(a,(_,x)=>rem(x));let lb=L>35?L+Math.log1p((1-er)*Math.exp(-L)):Math.log(1-er+Math.exp(L));if(!need)return{lb};
let eL=Math.exp(L),den=Math.exp(lb);
let dr=(eL*b*D-gaussian(a,(xi,x)=>xi*rem(x)))/den;
let d2=(eL*b*b*D*D-gaussian(a,(xi,x)=>(xi*xi-1)*rem(x)))/den;
return{lb,dr,d2};}
const own=centers.map((z,i)=>stats(i===0?logOdds+D*z:-logOdds-D*z,true));
const chi=own.map(o=>Math.exp(o.lb));
const s=chi.map(c=>k/(k+c));
function jTotal(z,deriv=false){let a=logOdds+D*z;return gaussian(a,(xi,x)=>{let f=s[0]*s[0]*Math.exp(-p*soft(x))+s[1]*s[1]*Math.exp(-p*soft(-x));return deriv?(xi*xi-1)*f:f;});}
const jOwn=centers.map(z=>jTotal(z));
const curvature=centers.map((z,i)=>(1-p)*jTotal(z,true)+s[i]*s[i]*(p*chi[i]*own[i].d2-2*chi[i]*chi[i]*own[i].dr*own[i].dr/((m-1)*chi[i]+K)));
function phi(i,lb){let rhs=Math.log(chi[i]+K), lc=Math.log(chi[i]), lk=Math.log(K),lo=Math.min(-1,(rhs-lc-lb)/(m-1)-1),hi=Math.log1p(chi[i]/K);
for(let q=0;q<65;q++){let z=(lo+hi)/2;let f=logadd(lc+lb+(m-1)*z,lk+z);if(f>rhs)hi=z;else lo=z;}let delta=Math.expm1((lo+hi)/2);return -((2-p)*chi[i]+p*K)*delta+(1-p)*K*delta*delta;}
function pair(i,w){let z=centers[i],ap=i===0?logOdds+D*(z+w):-logOdds-D*(z+w),am=i===0?logOdds+D*(z-w):-logOdds-D*(z-w);
return (1-p)*(jTotal(z+w)+jTotal(z-w)-2*jOwn[i])+s[i]*s[i]*(phi(i,stats(ap).lb-own[i].lb)+phi(i,stats(am).lb-own[i].lb));}
const wmin=(par.core??.02)/Math.max(1,D), wmax=(par.tail??100)*Math.max(1,D);
let knots=[wmin,wmax];for(let x=wmin;x<wmax;x*=par.markFactor??1.18)knots.push(x);
for(let i=0;i<2;i++){let a=i===0?logOdds+D*centers[i]:-logOdds-D*centers[i],L=b*a+.5*b*b*D*D;
for(let mid of [Math.abs(L)/(b*D),Math.abs(a)/D])for(let off of [-12,-6,-3,-1,0,1,3,6,12]){let x=mid+off/D;if(x>wmin&&x<wmax)knots.push(x);}}
knots.sort((a,b)=>a-b);knots=knots.filter((x,i)=>i===0||Math.abs(x-knots[i-1])>1e-12);
let current=[0,0], adverse=[0,0];const upper=par.upper??4;
for(let i=0;i<2;i++){current[i]=curvature[i]*Math.pow(wmin,2-sigma)/(2-sigma);adverse[i]=(curvature[i]<0?upper:1)*current[i];}
for(let j=1;j<knots.length;j++){let l=Math.log(knots[j-1]),r=Math.log(knots[j]),cc=(l+r)/2,hh=(r-l)/2;
for(let n=0;n<markRule.x.length;n++){let t=cc+hh*markRule.x[n],w=Math.exp(t),fac=hh*markRule.w[n]*Math.exp(-sigma*t);
for(let i=0;i<2;i++){let val=pair(i,w);current[i]+=fac*val;adverse[i]+=fac*(val<0?upper:1)*val;}}}
const tailPair=centers.map((z,i)=>(1-p)*(s[0]*s[0]+s[1]*s[1]-2*jOwn[i])+s[i]*s[i]*((2-p)*chi[i]+K+phi(i,-own[i].lb)));
for(let i=0;i<2;i++){let tail=tailPair[i]*Math.pow(wmax,-sigma)/sigma;current[i]+=tail;adverse[i]+=(tailPair[i]<0?upper:1)*tail;}
let V=0;for(let i=0;i<2;i++){let a=logOdds+D*centers[i];V+=weights[i]*gaussian(a,(_,x)=>p*(1-p)*D*D*(s[0]*s[0]*Math.exp(-p*soft(x)-2*soft(-x))+s[1]*s[1]*Math.exp(-p*soft(-x)-2*soft(x))));}
const total=weights[0]*current[0]+weights[1]*current[1],adv=weights[0]*adverse[0]+weights[1]*adverse[1];
return{p,k,sigma,weight:epsW,D,chi,s,curvature,perSource:current,weighted:current.map((v,i)=>v*weights[i]),total,adverse:adv,V,normalizedReserve:total/(Math.pow(p*k,sigma/2)*V),normalizedAdverse:adv/(Math.pow(p*k,sigma/2)*V),knots:knots.length,wmin,wmax};
}

export { probe };
