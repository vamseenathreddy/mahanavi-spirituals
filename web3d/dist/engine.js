(()=>{var Wh=0,Ic=1,Xh=2;var Pc=1,Da=2,jn=3,vi=0,Je=1,on=2,wi=0,$i=1,an=2,Dc=3,to=4,qh=5,Bi=100,Yh=101,Zh=102,$h=103,Jh=104,Kh=200,Qh=201,jh=202,tu=203,na=204,ia=205,eu=206,nu=207,iu=208,su=209,ru=210,ou=211,au=212,lu=213,cu=214,La=0,Ua=1,Na=2,Ji=3,Fa=4,Oa=5,Ba=6,za=7,Lc=0,hu=1,uu=2,kn=0,fu=1,du=2,pu=3,mu=4,gu=5,vu=6,xu=7;var Uc=300,ss=301,rs=302,Gs=303,ka=304,eo=306,sn=1e3,Jn=1001,sa=1002,dn=1003,_u=1004;var no=1005;var Le=1006,Ha=1007;var Hn=1008;var Mn=1009,Nc=1010,Fc=1011,Ws=1012,Va=1013,ti=1014,ln=1015,mn=1016,Ga=1017,Wa=1018,Xs=1020,Oc=35902,Bc=35899,zc=1021,kc=1022,Be=1023,Is=1026,qs=1027,bi=1028,Xa=1029,Ti=1030,qa=1031;var Ya=1033,io=33776,so=33777,ro=33778,oo=33779,Za=35840,$a=35841,Ja=35842,Ka=35843,Qa=36196,ja=37492,tl=37496,el=37808,nl=37809,il=37810,sl=37811,rl=37812,ol=37813,al=37814,ll=37815,cl=37816,hl=37817,ul=37818,fl=37819,dl=37820,pl=37821,ml=36492,gl=36494,vl=36495,xl=36283,_l=36284,yl=36285,Ml=36286;var _r=2300,ra=2301,ea=2302,vc=2400,xc=2401,_c=2402;var yu=3200,Mu=3201;var Hc=0,Su=1,Vn="",De="srgb",Ze="srgb-linear",yr="linear",ye="srgb";var Zi=7680;var yc=519,Eu=512,wu=513,bu=514,Vc=515,Tu=516,Au=517,Ru=518,Cu=519,Mc=35044;var ao="300 es",Fn=2e3,Mr=2001;var xi=class{addEventListener(t,e){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[t]===void 0&&(n[t]=[]),n[t].indexOf(e)===-1&&n[t].push(e)}hasEventListener(t,e){let n=this._listeners;return n===void 0?!1:n[t]!==void 0&&n[t].indexOf(e)!==-1}removeEventListener(t,e){let n=this._listeners;if(n===void 0)return;let i=n[t];if(i!==void 0){let r=i.indexOf(e);r!==-1&&i.splice(r,1)}}dispatchEvent(t){let e=this._listeners;if(e===void 0)return;let n=e[t.type];if(n!==void 0){t.target=this;let i=n.slice(0);for(let r=0,o=i.length;r<o;r++)i[r].call(this,t);t.target=null}}},je=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"];var Gl=Math.PI/180,Sr=180/Math.PI;function Ys(){let s=Math.random()*4294967295|0,t=Math.random()*4294967295|0,e=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(je[s&255]+je[s>>8&255]+je[s>>16&255]+je[s>>24&255]+"-"+je[t&255]+je[t>>8&255]+"-"+je[t>>16&15|64]+je[t>>24&255]+"-"+je[e&63|128]+je[e>>8&255]+"-"+je[e>>16&255]+je[e>>24&255]+je[n&255]+je[n>>8&255]+je[n>>16&255]+je[n>>24&255]).toLowerCase()}function oe(s,t,e){return Math.max(t,Math.min(e,s))}function Cf(s,t){return(s%t+t)%t}function Wl(s,t,e){return(1-e)*s+e*t}function lr(s,t){switch(t.constructor){case Float32Array:return s;case Uint32Array:return s/4294967295;case Uint16Array:return s/65535;case Uint8Array:return s/255;case Int32Array:return Math.max(s/2147483647,-1);case Int16Array:return Math.max(s/32767,-1);case Int8Array:return Math.max(s/127,-1);default:throw new Error("Invalid component type.")}}function fn(s,t){switch(t.constructor){case Float32Array:return s;case Uint32Array:return Math.round(s*4294967295);case Uint16Array:return Math.round(s*65535);case Uint8Array:return Math.round(s*255);case Int32Array:return Math.round(s*2147483647);case Int16Array:return Math.round(s*32767);case Int8Array:return Math.round(s*127);default:throw new Error("Invalid component type.")}}var pt=class s{constructor(t=0,e=0){s.prototype.isVector2=!0,this.x=t,this.y=e}get width(){return this.x}set width(t){this.x=t}get height(){return this.y}set height(t){this.y=t}set(t,e){return this.x=t,this.y=e,this}setScalar(t){return this.x=t,this.y=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y)}copy(t){return this.x=t.x,this.y=t.y,this}add(t){return this.x+=t.x,this.y+=t.y,this}addScalar(t){return this.x+=t,this.y+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this}subScalar(t){return this.x-=t,this.y-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this}multiply(t){return this.x*=t.x,this.y*=t.y,this}multiplyScalar(t){return this.x*=t,this.y*=t,this}divide(t){return this.x/=t.x,this.y/=t.y,this}divideScalar(t){return this.multiplyScalar(1/t)}applyMatrix3(t){let e=this.x,n=this.y,i=t.elements;return this.x=i[0]*e+i[3]*n+i[6],this.y=i[1]*e+i[4]*n+i[7],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this}clamp(t,e){return this.x=oe(this.x,t.x,e.x),this.y=oe(this.y,t.y,e.y),this}clampScalar(t,e){return this.x=oe(this.x,t,e),this.y=oe(this.y,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(oe(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(t){return this.x*t.x+this.y*t.y}cross(t){return this.x*t.y-this.y*t.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(oe(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y;return e*e+n*n}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this}equals(t){return t.x===this.x&&t.y===this.y}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this}rotateAround(t,e){let n=Math.cos(e),i=Math.sin(e),r=this.x-t.x,o=this.y-t.y;return this.x=r*n-o*i+t.x,this.y=r*i+o*n+t.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},On=class{constructor(t=0,e=0,n=0,i=1){this.isQuaternion=!0,this._x=t,this._y=e,this._z=n,this._w=i}static slerpFlat(t,e,n,i,r,o,a){let l=n[i+0],c=n[i+1],h=n[i+2],u=n[i+3],d=r[o+0],f=r[o+1],v=r[o+2],y=r[o+3];if(a===0){t[e+0]=l,t[e+1]=c,t[e+2]=h,t[e+3]=u;return}if(a===1){t[e+0]=d,t[e+1]=f,t[e+2]=v,t[e+3]=y;return}if(u!==y||l!==d||c!==f||h!==v){let g=1-a,m=l*d+c*f+h*v+u*y,S=m>=0?1:-1,E=1-m*m;if(E>Number.EPSILON){let R=Math.sqrt(E),C=Math.atan2(R,m*S);g=Math.sin(g*C)/R,a=Math.sin(a*C)/R}let _=a*S;if(l=l*g+d*_,c=c*g+f*_,h=h*g+v*_,u=u*g+y*_,g===1-a){let R=1/Math.sqrt(l*l+c*c+h*h+u*u);l*=R,c*=R,h*=R,u*=R}}t[e]=l,t[e+1]=c,t[e+2]=h,t[e+3]=u}static multiplyQuaternionsFlat(t,e,n,i,r,o){let a=n[i],l=n[i+1],c=n[i+2],h=n[i+3],u=r[o],d=r[o+1],f=r[o+2],v=r[o+3];return t[e]=a*v+h*u+l*f-c*d,t[e+1]=l*v+h*d+c*u-a*f,t[e+2]=c*v+h*f+a*d-l*u,t[e+3]=h*v-a*u-l*d-c*f,t}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get w(){return this._w}set w(t){this._w=t,this._onChangeCallback()}set(t,e,n,i){return this._x=t,this._y=e,this._z=n,this._w=i,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(t){return this._x=t.x,this._y=t.y,this._z=t.z,this._w=t.w,this._onChangeCallback(),this}setFromEuler(t,e=!0){let n=t._x,i=t._y,r=t._z,o=t._order,a=Math.cos,l=Math.sin,c=a(n/2),h=a(i/2),u=a(r/2),d=l(n/2),f=l(i/2),v=l(r/2);switch(o){case"XYZ":this._x=d*h*u+c*f*v,this._y=c*f*u-d*h*v,this._z=c*h*v+d*f*u,this._w=c*h*u-d*f*v;break;case"YXZ":this._x=d*h*u+c*f*v,this._y=c*f*u-d*h*v,this._z=c*h*v-d*f*u,this._w=c*h*u+d*f*v;break;case"ZXY":this._x=d*h*u-c*f*v,this._y=c*f*u+d*h*v,this._z=c*h*v+d*f*u,this._w=c*h*u-d*f*v;break;case"ZYX":this._x=d*h*u-c*f*v,this._y=c*f*u+d*h*v,this._z=c*h*v-d*f*u,this._w=c*h*u+d*f*v;break;case"YZX":this._x=d*h*u+c*f*v,this._y=c*f*u+d*h*v,this._z=c*h*v-d*f*u,this._w=c*h*u-d*f*v;break;case"XZY":this._x=d*h*u-c*f*v,this._y=c*f*u-d*h*v,this._z=c*h*v+d*f*u,this._w=c*h*u+d*f*v;break;default:console.warn("THREE.Quaternion: .setFromEuler() encountered an unknown order: "+o)}return e===!0&&this._onChangeCallback(),this}setFromAxisAngle(t,e){let n=e/2,i=Math.sin(n);return this._x=t.x*i,this._y=t.y*i,this._z=t.z*i,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(t){let e=t.elements,n=e[0],i=e[4],r=e[8],o=e[1],a=e[5],l=e[9],c=e[2],h=e[6],u=e[10],d=n+a+u;if(d>0){let f=.5/Math.sqrt(d+1);this._w=.25/f,this._x=(h-l)*f,this._y=(r-c)*f,this._z=(o-i)*f}else if(n>a&&n>u){let f=2*Math.sqrt(1+n-a-u);this._w=(h-l)/f,this._x=.25*f,this._y=(i+o)/f,this._z=(r+c)/f}else if(a>u){let f=2*Math.sqrt(1+a-n-u);this._w=(r-c)/f,this._x=(i+o)/f,this._y=.25*f,this._z=(l+h)/f}else{let f=2*Math.sqrt(1+u-n-a);this._w=(o-i)/f,this._x=(r+c)/f,this._y=(l+h)/f,this._z=.25*f}return this._onChangeCallback(),this}setFromUnitVectors(t,e){let n=t.dot(e)+1;return n<1e-8?(n=0,Math.abs(t.x)>Math.abs(t.z)?(this._x=-t.y,this._y=t.x,this._z=0,this._w=n):(this._x=0,this._y=-t.z,this._z=t.y,this._w=n)):(this._x=t.y*e.z-t.z*e.y,this._y=t.z*e.x-t.x*e.z,this._z=t.x*e.y-t.y*e.x,this._w=n),this.normalize()}angleTo(t){return 2*Math.acos(Math.abs(oe(this.dot(t),-1,1)))}rotateTowards(t,e){let n=this.angleTo(t);if(n===0)return this;let i=Math.min(1,e/n);return this.slerp(t,i),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(t){return this._x*t._x+this._y*t._y+this._z*t._z+this._w*t._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let t=this.length();return t===0?(this._x=0,this._y=0,this._z=0,this._w=1):(t=1/t,this._x=this._x*t,this._y=this._y*t,this._z=this._z*t,this._w=this._w*t),this._onChangeCallback(),this}multiply(t){return this.multiplyQuaternions(this,t)}premultiply(t){return this.multiplyQuaternions(t,this)}multiplyQuaternions(t,e){let n=t._x,i=t._y,r=t._z,o=t._w,a=e._x,l=e._y,c=e._z,h=e._w;return this._x=n*h+o*a+i*c-r*l,this._y=i*h+o*l+r*a-n*c,this._z=r*h+o*c+n*l-i*a,this._w=o*h-n*a-i*l-r*c,this._onChangeCallback(),this}slerp(t,e){if(e===0)return this;if(e===1)return this.copy(t);let n=this._x,i=this._y,r=this._z,o=this._w,a=o*t._w+n*t._x+i*t._y+r*t._z;if(a<0?(this._w=-t._w,this._x=-t._x,this._y=-t._y,this._z=-t._z,a=-a):this.copy(t),a>=1)return this._w=o,this._x=n,this._y=i,this._z=r,this;let l=1-a*a;if(l<=Number.EPSILON){let f=1-e;return this._w=f*o+e*this._w,this._x=f*n+e*this._x,this._y=f*i+e*this._y,this._z=f*r+e*this._z,this.normalize(),this}let c=Math.sqrt(l),h=Math.atan2(c,a),u=Math.sin((1-e)*h)/c,d=Math.sin(e*h)/c;return this._w=o*u+this._w*d,this._x=n*u+this._x*d,this._y=i*u+this._y*d,this._z=r*u+this._z*d,this._onChangeCallback(),this}slerpQuaternions(t,e,n){return this.copy(t).slerp(e,n)}random(){let t=2*Math.PI*Math.random(),e=2*Math.PI*Math.random(),n=Math.random(),i=Math.sqrt(1-n),r=Math.sqrt(n);return this.set(i*Math.sin(t),i*Math.cos(t),r*Math.sin(e),r*Math.cos(e))}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._w===this._w}fromArray(t,e=0){return this._x=t[e],this._y=t[e+1],this._z=t[e+2],this._w=t[e+3],this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._w,t}fromBufferAttribute(t,e){return this._x=t.getX(e),this._y=t.getY(e),this._z=t.getZ(e),this._w=t.getW(e),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},B=class s{constructor(t=0,e=0,n=0){s.prototype.isVector3=!0,this.x=t,this.y=e,this.z=n}set(t,e,n){return n===void 0&&(n=this.z),this.x=t,this.y=e,this.z=n,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this}multiplyVectors(t,e){return this.x=t.x*e.x,this.y=t.y*e.y,this.z=t.z*e.z,this}applyEuler(t){return this.applyQuaternion(gh.setFromEuler(t))}applyAxisAngle(t,e){return this.applyQuaternion(gh.setFromAxisAngle(t,e))}applyMatrix3(t){let e=this.x,n=this.y,i=this.z,r=t.elements;return this.x=r[0]*e+r[3]*n+r[6]*i,this.y=r[1]*e+r[4]*n+r[7]*i,this.z=r[2]*e+r[5]*n+r[8]*i,this}applyNormalMatrix(t){return this.applyMatrix3(t).normalize()}applyMatrix4(t){let e=this.x,n=this.y,i=this.z,r=t.elements,o=1/(r[3]*e+r[7]*n+r[11]*i+r[15]);return this.x=(r[0]*e+r[4]*n+r[8]*i+r[12])*o,this.y=(r[1]*e+r[5]*n+r[9]*i+r[13])*o,this.z=(r[2]*e+r[6]*n+r[10]*i+r[14])*o,this}applyQuaternion(t){let e=this.x,n=this.y,i=this.z,r=t.x,o=t.y,a=t.z,l=t.w,c=2*(o*i-a*n),h=2*(a*e-r*i),u=2*(r*n-o*e);return this.x=e+l*c+o*u-a*h,this.y=n+l*h+a*c-r*u,this.z=i+l*u+r*h-o*c,this}project(t){return this.applyMatrix4(t.matrixWorldInverse).applyMatrix4(t.projectionMatrix)}unproject(t){return this.applyMatrix4(t.projectionMatrixInverse).applyMatrix4(t.matrixWorld)}transformDirection(t){let e=this.x,n=this.y,i=this.z,r=t.elements;return this.x=r[0]*e+r[4]*n+r[8]*i,this.y=r[1]*e+r[5]*n+r[9]*i,this.z=r[2]*e+r[6]*n+r[10]*i,this.normalize()}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this}divideScalar(t){return this.multiplyScalar(1/t)}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this}clamp(t,e){return this.x=oe(this.x,t.x,e.x),this.y=oe(this.y,t.y,e.y),this.z=oe(this.z,t.z,e.z),this}clampScalar(t,e){return this.x=oe(this.x,t,e),this.y=oe(this.y,t,e),this.z=oe(this.z,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(oe(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this}cross(t){return this.crossVectors(this,t)}crossVectors(t,e){let n=t.x,i=t.y,r=t.z,o=e.x,a=e.y,l=e.z;return this.x=i*l-r*a,this.y=r*o-n*l,this.z=n*a-i*o,this}projectOnVector(t){let e=t.lengthSq();if(e===0)return this.set(0,0,0);let n=t.dot(this)/e;return this.copy(t).multiplyScalar(n)}projectOnPlane(t){return Xl.copy(this).projectOnVector(t),this.sub(Xl)}reflect(t){return this.sub(Xl.copy(t).multiplyScalar(2*this.dot(t)))}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(oe(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y,i=this.z-t.z;return e*e+n*n+i*i}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)+Math.abs(this.z-t.z)}setFromSpherical(t){return this.setFromSphericalCoords(t.radius,t.phi,t.theta)}setFromSphericalCoords(t,e,n){let i=Math.sin(e)*t;return this.x=i*Math.sin(n),this.y=Math.cos(e)*t,this.z=i*Math.cos(n),this}setFromCylindrical(t){return this.setFromCylindricalCoords(t.radius,t.theta,t.y)}setFromCylindricalCoords(t,e,n){return this.x=t*Math.sin(e),this.y=n,this.z=t*Math.cos(e),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this}setFromMatrixScale(t){let e=this.setFromMatrixColumn(t,0).length(),n=this.setFromMatrixColumn(t,1).length(),i=this.setFromMatrixColumn(t,2).length();return this.x=e,this.y=n,this.z=i,this}setFromMatrixColumn(t,e){return this.fromArray(t.elements,e*4)}setFromMatrix3Column(t,e){return this.fromArray(t.elements,e*3)}setFromEuler(t){return this.x=t._x,this.y=t._y,this.z=t._z,this}setFromColor(t){return this.x=t.r,this.y=t.g,this.z=t.b,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let t=Math.random()*Math.PI*2,e=Math.random()*2-1,n=Math.sqrt(1-e*e);return this.x=n*Math.cos(t),this.y=e,this.z=n*Math.sin(t),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},Xl=new B,gh=new On,ae=class s{constructor(t,e,n,i,r,o,a,l,c){s.prototype.isMatrix3=!0,this.elements=[1,0,0,0,1,0,0,0,1],t!==void 0&&this.set(t,e,n,i,r,o,a,l,c)}set(t,e,n,i,r,o,a,l,c){let h=this.elements;return h[0]=t,h[1]=i,h[2]=a,h[3]=e,h[4]=r,h[5]=l,h[6]=n,h[7]=o,h[8]=c,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],this}extractBasis(t,e,n){return t.setFromMatrix3Column(this,0),e.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(t){let e=t.elements;return this.set(e[0],e[4],e[8],e[1],e[5],e[9],e[2],e[6],e[10]),this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,i=e.elements,r=this.elements,o=n[0],a=n[3],l=n[6],c=n[1],h=n[4],u=n[7],d=n[2],f=n[5],v=n[8],y=i[0],g=i[3],m=i[6],S=i[1],E=i[4],_=i[7],R=i[2],C=i[5],D=i[8];return r[0]=o*y+a*S+l*R,r[3]=o*g+a*E+l*C,r[6]=o*m+a*_+l*D,r[1]=c*y+h*S+u*R,r[4]=c*g+h*E+u*C,r[7]=c*m+h*_+u*D,r[2]=d*y+f*S+v*R,r[5]=d*g+f*E+v*C,r[8]=d*m+f*_+v*D,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[3]*=t,e[6]*=t,e[1]*=t,e[4]*=t,e[7]*=t,e[2]*=t,e[5]*=t,e[8]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[1],i=t[2],r=t[3],o=t[4],a=t[5],l=t[6],c=t[7],h=t[8];return e*o*h-e*a*c-n*r*h+n*a*l+i*r*c-i*o*l}invert(){let t=this.elements,e=t[0],n=t[1],i=t[2],r=t[3],o=t[4],a=t[5],l=t[6],c=t[7],h=t[8],u=h*o-a*c,d=a*l-h*r,f=c*r-o*l,v=e*u+n*d+i*f;if(v===0)return this.set(0,0,0,0,0,0,0,0,0);let y=1/v;return t[0]=u*y,t[1]=(i*c-h*n)*y,t[2]=(a*n-i*o)*y,t[3]=d*y,t[4]=(h*e-i*l)*y,t[5]=(i*r-a*e)*y,t[6]=f*y,t[7]=(n*l-c*e)*y,t[8]=(o*e-n*r)*y,this}transpose(){let t,e=this.elements;return t=e[1],e[1]=e[3],e[3]=t,t=e[2],e[2]=e[6],e[6]=t,t=e[5],e[5]=e[7],e[7]=t,this}getNormalMatrix(t){return this.setFromMatrix4(t).invert().transpose()}transposeIntoArray(t){let e=this.elements;return t[0]=e[0],t[1]=e[3],t[2]=e[6],t[3]=e[1],t[4]=e[4],t[5]=e[7],t[6]=e[2],t[7]=e[5],t[8]=e[8],this}setUvTransform(t,e,n,i,r,o,a){let l=Math.cos(r),c=Math.sin(r);return this.set(n*l,n*c,-n*(l*o+c*a)+o+t,-i*c,i*l,-i*(-c*o+l*a)+a+e,0,0,1),this}scale(t,e){return this.premultiply(ql.makeScale(t,e)),this}rotate(t){return this.premultiply(ql.makeRotation(-t)),this}translate(t,e){return this.premultiply(ql.makeTranslation(t,e)),this}makeTranslation(t,e){return t.isVector2?this.set(1,0,t.x,0,1,t.y,0,0,1):this.set(1,0,t,0,1,e,0,0,1),this}makeRotation(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,n,e,0,0,0,1),this}makeScale(t,e){return this.set(t,0,0,0,e,0,0,0,1),this}equals(t){let e=this.elements,n=t.elements;for(let i=0;i<9;i++)if(e[i]!==n[i])return!1;return!0}fromArray(t,e=0){for(let n=0;n<9;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t}clone(){return new this.constructor().fromArray(this.elements)}},ql=new ae;function Gc(s){for(let t=s.length-1;t>=0;--t)if(s[t]>=65535)return!0;return!1}function Ps(s){return document.createElementNS("http://www.w3.org/1999/xhtml",s)}function Iu(){let s=Ps("canvas");return s.style.display="block",s}var vh={};function Ds(s){s in vh||(vh[s]=!0,console.warn(s))}function Pu(s,t,e){return new Promise(function(n,i){function r(){switch(s.clientWaitSync(t,s.SYNC_FLUSH_COMMANDS_BIT,0)){case s.WAIT_FAILED:i();break;case s.TIMEOUT_EXPIRED:setTimeout(r,e);break;default:n()}}setTimeout(r,e)})}var xh=new ae().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),_h=new ae().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function If(){let s={enabled:!0,workingColorSpace:Ze,spaces:{},convert:function(i,r,o){return this.enabled===!1||r===o||!r||!o||(this.spaces[r].transfer===ye&&(i.r=gi(i.r),i.g=gi(i.g),i.b=gi(i.b)),this.spaces[r].primaries!==this.spaces[o].primaries&&(i.applyMatrix3(this.spaces[r].toXYZ),i.applyMatrix3(this.spaces[o].fromXYZ)),this.spaces[o].transfer===ye&&(i.r=Rs(i.r),i.g=Rs(i.g),i.b=Rs(i.b))),i},workingToColorSpace:function(i,r){return this.convert(i,this.workingColorSpace,r)},colorSpaceToWorking:function(i,r){return this.convert(i,r,this.workingColorSpace)},getPrimaries:function(i){return this.spaces[i].primaries},getTransfer:function(i){return i===Vn?yr:this.spaces[i].transfer},getToneMappingMode:function(i){return this.spaces[i].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(i,r=this.workingColorSpace){return i.fromArray(this.spaces[r].luminanceCoefficients)},define:function(i){Object.assign(this.spaces,i)},_getMatrix:function(i,r,o){return i.copy(this.spaces[r].toXYZ).multiply(this.spaces[o].fromXYZ)},_getDrawingBufferColorSpace:function(i){return this.spaces[i].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(i=this.workingColorSpace){return this.spaces[i].workingColorSpaceConfig.unpackColorSpace},fromWorkingColorSpace:function(i,r){return Ds("THREE.ColorManagement: .fromWorkingColorSpace() has been renamed to .workingToColorSpace()."),s.workingToColorSpace(i,r)},toWorkingColorSpace:function(i,r){return Ds("THREE.ColorManagement: .toWorkingColorSpace() has been renamed to .colorSpaceToWorking()."),s.colorSpaceToWorking(i,r)}},t=[.64,.33,.3,.6,.15,.06],e=[.2126,.7152,.0722],n=[.3127,.329];return s.define({[Ze]:{primaries:t,whitePoint:n,transfer:yr,toXYZ:xh,fromXYZ:_h,luminanceCoefficients:e,workingColorSpaceConfig:{unpackColorSpace:De},outputColorSpaceConfig:{drawingBufferColorSpace:De}},[De]:{primaries:t,whitePoint:n,transfer:ye,toXYZ:xh,fromXYZ:_h,luminanceCoefficients:e,outputColorSpaceConfig:{drawingBufferColorSpace:De}}}),s}var de=If();function gi(s){return s<.04045?s*.0773993808:Math.pow(s*.9478672986+.0521327014,2.4)}function Rs(s){return s<.0031308?s*12.92:1.055*Math.pow(s,.41666)-.055}var ps,oa=class{static getDataURL(t,e="image/png"){if(/^data:/i.test(t.src)||typeof HTMLCanvasElement>"u")return t.src;let n;if(t instanceof HTMLCanvasElement)n=t;else{ps===void 0&&(ps=Ps("canvas")),ps.width=t.width,ps.height=t.height;let i=ps.getContext("2d");t instanceof ImageData?i.putImageData(t,0,0):i.drawImage(t,0,0,t.width,t.height),n=ps}return n.toDataURL(e)}static sRGBToLinear(t){if(typeof HTMLImageElement<"u"&&t instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&t instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&t instanceof ImageBitmap){let e=Ps("canvas");e.width=t.width,e.height=t.height;let n=e.getContext("2d");n.drawImage(t,0,0,t.width,t.height);let i=n.getImageData(0,0,t.width,t.height),r=i.data;for(let o=0;o<r.length;o++)r[o]=gi(r[o]/255)*255;return n.putImageData(i,0,0),e}else if(t.data){let e=t.data.slice(0);for(let n=0;n<e.length;n++)e instanceof Uint8Array||e instanceof Uint8ClampedArray?e[n]=Math.floor(gi(e[n]/255)*255):e[n]=gi(e[n]);return{data:e,width:t.width,height:t.height}}else return console.warn("THREE.ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),t}},Pf=0,Ls=class{constructor(t=null){this.isSource=!0,Object.defineProperty(this,"id",{value:Pf++}),this.uuid=Ys(),this.data=t,this.dataReady=!0,this.version=0}getSize(t){let e=this.data;return typeof HTMLVideoElement<"u"&&e instanceof HTMLVideoElement?t.set(e.videoWidth,e.videoHeight,0):e instanceof VideoFrame?t.set(e.displayHeight,e.displayWidth,0):e!==null?t.set(e.width,e.height,e.depth||0):t.set(0,0,0),t}set needsUpdate(t){t===!0&&this.version++}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.images[this.uuid]!==void 0)return t.images[this.uuid];let n={uuid:this.uuid,url:""},i=this.data;if(i!==null){let r;if(Array.isArray(i)){r=[];for(let o=0,a=i.length;o<a;o++)i[o].isDataTexture?r.push(Yl(i[o].image)):r.push(Yl(i[o]))}else r=Yl(i);n.url=r}return e||(t.images[this.uuid]=n),n}};function Yl(s){return typeof HTMLImageElement<"u"&&s instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&s instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&s instanceof ImageBitmap?oa.getDataURL(s):s.data?{data:Array.from(s.data),width:s.width,height:s.height,type:s.data.constructor.name}:(console.warn("THREE.Texture: Unable to serialize Texture."),{})}var Df=0,Zl=new B,Ne=class s extends xi{constructor(t=s.DEFAULT_IMAGE,e=s.DEFAULT_MAPPING,n=Jn,i=Jn,r=Le,o=Hn,a=Be,l=Mn,c=s.DEFAULT_ANISOTROPY,h=Vn){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:Df++}),this.uuid=Ys(),this.name="",this.source=new Ls(t),this.mipmaps=[],this.mapping=e,this.channel=0,this.wrapS=n,this.wrapT=i,this.magFilter=r,this.minFilter=o,this.anisotropy=c,this.format=a,this.internalFormat=null,this.type=l,this.offset=new pt(0,0),this.repeat=new pt(1,1),this.center=new pt(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new ae,this.generateMipmaps=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=h,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(t&&t.depth&&t.depth>1),this.pmremVersion=0}get width(){return this.source.getSize(Zl).x}get height(){return this.source.getSize(Zl).y}get depth(){return this.source.getSize(Zl).z}get image(){return this.source.data}set image(t=null){this.source.data=t}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(t){return this.name=t.name,this.source=t.source,this.mipmaps=t.mipmaps.slice(0),this.mapping=t.mapping,this.channel=t.channel,this.wrapS=t.wrapS,this.wrapT=t.wrapT,this.magFilter=t.magFilter,this.minFilter=t.minFilter,this.anisotropy=t.anisotropy,this.format=t.format,this.internalFormat=t.internalFormat,this.type=t.type,this.offset.copy(t.offset),this.repeat.copy(t.repeat),this.center.copy(t.center),this.rotation=t.rotation,this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrix.copy(t.matrix),this.generateMipmaps=t.generateMipmaps,this.premultiplyAlpha=t.premultiplyAlpha,this.flipY=t.flipY,this.unpackAlignment=t.unpackAlignment,this.colorSpace=t.colorSpace,this.renderTarget=t.renderTarget,this.isRenderTargetTexture=t.isRenderTargetTexture,this.isArrayTexture=t.isArrayTexture,this.userData=JSON.parse(JSON.stringify(t.userData)),this.needsUpdate=!0,this}setValues(t){for(let e in t){let n=t[e];if(n===void 0){console.warn(`THREE.Texture.setValues(): parameter '${e}' has value of undefined.`);continue}let i=this[e];if(i===void 0){console.warn(`THREE.Texture.setValues(): property '${e}' does not exist.`);continue}i&&n&&i.isVector2&&n.isVector2||i&&n&&i.isVector3&&n.isVector3||i&&n&&i.isMatrix3&&n.isMatrix3?i.copy(n):this[e]=n}}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.textures[this.uuid]!==void 0)return t.textures[this.uuid];let n={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(t).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),e||(t.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(t){if(this.mapping!==Uc)return t;if(t.applyMatrix3(this.matrix),t.x<0||t.x>1)switch(this.wrapS){case sn:t.x=t.x-Math.floor(t.x);break;case Jn:t.x=t.x<0?0:1;break;case sa:Math.abs(Math.floor(t.x)%2)===1?t.x=Math.ceil(t.x)-t.x:t.x=t.x-Math.floor(t.x);break}if(t.y<0||t.y>1)switch(this.wrapT){case sn:t.y=t.y-Math.floor(t.y);break;case Jn:t.y=t.y<0?0:1;break;case sa:Math.abs(Math.floor(t.y)%2)===1?t.y=Math.ceil(t.y)-t.y:t.y=t.y-Math.floor(t.y);break}return this.flipY&&(t.y=1-t.y),t}set needsUpdate(t){t===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(t){t===!0&&this.pmremVersion++}};Ne.DEFAULT_IMAGE=null;Ne.DEFAULT_MAPPING=Uc;Ne.DEFAULT_ANISOTROPY=1;var _e=class s{constructor(t=0,e=0,n=0,i=1){s.prototype.isVector4=!0,this.x=t,this.y=e,this.z=n,this.w=i}get width(){return this.z}set width(t){this.z=t}get height(){return this.w}set height(t){this.w=t}set(t,e,n,i){return this.x=t,this.y=e,this.z=n,this.w=i,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this.w=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setW(t){return this.w=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;case 3:this.w=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this.w=t.w!==void 0?t.w:1,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this.w+=t.w,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this.w+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this.w=t.w+e.w,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this.w+=t.w*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this.w-=t.w,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this.w-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this.w=t.w-e.w,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this.w*=t.w,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this.w*=t,this}applyMatrix4(t){let e=this.x,n=this.y,i=this.z,r=this.w,o=t.elements;return this.x=o[0]*e+o[4]*n+o[8]*i+o[12]*r,this.y=o[1]*e+o[5]*n+o[9]*i+o[13]*r,this.z=o[2]*e+o[6]*n+o[10]*i+o[14]*r,this.w=o[3]*e+o[7]*n+o[11]*i+o[15]*r,this}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this.w/=t.w,this}divideScalar(t){return this.multiplyScalar(1/t)}setAxisAngleFromQuaternion(t){this.w=2*Math.acos(t.w);let e=Math.sqrt(1-t.w*t.w);return e<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=t.x/e,this.y=t.y/e,this.z=t.z/e),this}setAxisAngleFromRotationMatrix(t){let e,n,i,r,l=t.elements,c=l[0],h=l[4],u=l[8],d=l[1],f=l[5],v=l[9],y=l[2],g=l[6],m=l[10];if(Math.abs(h-d)<.01&&Math.abs(u-y)<.01&&Math.abs(v-g)<.01){if(Math.abs(h+d)<.1&&Math.abs(u+y)<.1&&Math.abs(v+g)<.1&&Math.abs(c+f+m-3)<.1)return this.set(1,0,0,0),this;e=Math.PI;let E=(c+1)/2,_=(f+1)/2,R=(m+1)/2,C=(h+d)/4,D=(u+y)/4,F=(v+g)/4;return E>_&&E>R?E<.01?(n=0,i=.707106781,r=.707106781):(n=Math.sqrt(E),i=C/n,r=D/n):_>R?_<.01?(n=.707106781,i=0,r=.707106781):(i=Math.sqrt(_),n=C/i,r=F/i):R<.01?(n=.707106781,i=.707106781,r=0):(r=Math.sqrt(R),n=D/r,i=F/r),this.set(n,i,r,e),this}let S=Math.sqrt((g-v)*(g-v)+(u-y)*(u-y)+(d-h)*(d-h));return Math.abs(S)<.001&&(S=1),this.x=(g-v)/S,this.y=(u-y)/S,this.z=(d-h)/S,this.w=Math.acos((c+f+m-1)/2),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this.w=e[15],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this.w=Math.min(this.w,t.w),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this.w=Math.max(this.w,t.w),this}clamp(t,e){return this.x=oe(this.x,t.x,e.x),this.y=oe(this.y,t.y,e.y),this.z=oe(this.z,t.z,e.z),this.w=oe(this.w,t.w,e.w),this}clampScalar(t,e){return this.x=oe(this.x,t,e),this.y=oe(this.y,t,e),this.z=oe(this.z,t,e),this.w=oe(this.w,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(oe(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z+this.w*t.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this.w+=(t.w-this.w)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this.w=t.w+(e.w-t.w)*n,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z&&t.w===this.w}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this.w=t[e+3],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t[e+3]=this.w,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this.w=t.getW(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},aa=class extends xi{constructor(t=1,e=1,n={}){super(),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:Le,depthBuffer:!0,stencilBuffer:!1,resolveDepthBuffer:!0,resolveStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1},n),this.isRenderTarget=!0,this.width=t,this.height=e,this.depth=n.depth,this.scissor=new _e(0,0,t,e),this.scissorTest=!1,this.viewport=new _e(0,0,t,e);let i={width:t,height:e,depth:n.depth},r=new Ne(i);this.textures=[];let o=n.count;for(let a=0;a<o;a++)this.textures[a]=r.clone(),this.textures[a].isRenderTargetTexture=!0,this.textures[a].renderTarget=this;this._setTextureOptions(n),this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this._depthTexture=null,this.depthTexture=n.depthTexture,this.samples=n.samples,this.multiview=n.multiview}_setTextureOptions(t={}){let e={minFilter:Le,generateMipmaps:!1,flipY:!1,internalFormat:null};t.mapping!==void 0&&(e.mapping=t.mapping),t.wrapS!==void 0&&(e.wrapS=t.wrapS),t.wrapT!==void 0&&(e.wrapT=t.wrapT),t.wrapR!==void 0&&(e.wrapR=t.wrapR),t.magFilter!==void 0&&(e.magFilter=t.magFilter),t.minFilter!==void 0&&(e.minFilter=t.minFilter),t.format!==void 0&&(e.format=t.format),t.type!==void 0&&(e.type=t.type),t.anisotropy!==void 0&&(e.anisotropy=t.anisotropy),t.colorSpace!==void 0&&(e.colorSpace=t.colorSpace),t.flipY!==void 0&&(e.flipY=t.flipY),t.generateMipmaps!==void 0&&(e.generateMipmaps=t.generateMipmaps),t.internalFormat!==void 0&&(e.internalFormat=t.internalFormat);for(let n=0;n<this.textures.length;n++)this.textures[n].setValues(e)}get texture(){return this.textures[0]}set texture(t){this.textures[0]=t}set depthTexture(t){this._depthTexture!==null&&(this._depthTexture.renderTarget=null),t!==null&&(t.renderTarget=this),this._depthTexture=t}get depthTexture(){return this._depthTexture}setSize(t,e,n=1){if(this.width!==t||this.height!==e||this.depth!==n){this.width=t,this.height=e,this.depth=n;for(let i=0,r=this.textures.length;i<r;i++)this.textures[i].image.width=t,this.textures[i].image.height=e,this.textures[i].image.depth=n,this.textures[i].isArrayTexture=this.textures[i].image.depth>1;this.dispose()}this.viewport.set(0,0,t,e),this.scissor.set(0,0,t,e)}clone(){return new this.constructor().copy(this)}copy(t){this.width=t.width,this.height=t.height,this.depth=t.depth,this.scissor.copy(t.scissor),this.scissorTest=t.scissorTest,this.viewport.copy(t.viewport),this.textures.length=0;for(let e=0,n=t.textures.length;e<n;e++){this.textures[e]=t.textures[e].clone(),this.textures[e].isRenderTargetTexture=!0,this.textures[e].renderTarget=this;let i=Object.assign({},t.textures[e].image);this.textures[e].source=new Ls(i)}return this.depthBuffer=t.depthBuffer,this.stencilBuffer=t.stencilBuffer,this.resolveDepthBuffer=t.resolveDepthBuffer,this.resolveStencilBuffer=t.resolveStencilBuffer,t.depthTexture!==null&&(this.depthTexture=t.depthTexture.clone()),this.samples=t.samples,this}dispose(){this.dispatchEvent({type:"dispose"})}},We=class extends aa{constructor(t=1,e=1,n={}){super(t,e,n),this.isWebGLRenderTarget=!0}},Er=class extends Ne{constructor(t=null,e=1,n=1,i=1){super(null),this.isDataArrayTexture=!0,this.image={data:t,width:e,height:n,depth:i},this.magFilter=dn,this.minFilter=dn,this.wrapR=Jn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}addLayerUpdate(t){this.layerUpdates.add(t)}clearLayerUpdates(){this.layerUpdates.clear()}};var la=class extends Ne{constructor(t=null,e=1,n=1,i=1){super(null),this.isData3DTexture=!0,this.image={data:t,width:e,height:n,depth:i},this.magFilter=dn,this.minFilter=dn,this.wrapR=Jn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var Qn=class{constructor(t=new B(1/0,1/0,1/0),e=new B(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=t,this.max=e}set(t,e){return this.min.copy(t),this.max.copy(e),this}setFromArray(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e+=3)this.expandByPoint(Ln.fromArray(t,e));return this}setFromBufferAttribute(t){this.makeEmpty();for(let e=0,n=t.count;e<n;e++)this.expandByPoint(Ln.fromBufferAttribute(t,e));return this}setFromPoints(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e++)this.expandByPoint(t[e]);return this}setFromCenterAndSize(t,e){let n=Ln.copy(e).multiplyScalar(.5);return this.min.copy(t).sub(n),this.max.copy(t).add(n),this}setFromObject(t,e=!1){return this.makeEmpty(),this.expandByObject(t,e)}clone(){return new this.constructor().copy(this)}copy(t){return this.min.copy(t.min),this.max.copy(t.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(t){return this.isEmpty()?t.set(0,0,0):t.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(t){return this.isEmpty()?t.set(0,0,0):t.subVectors(this.max,this.min)}expandByPoint(t){return this.min.min(t),this.max.max(t),this}expandByVector(t){return this.min.sub(t),this.max.add(t),this}expandByScalar(t){return this.min.addScalar(-t),this.max.addScalar(t),this}expandByObject(t,e=!1){t.updateWorldMatrix(!1,!1);let n=t.geometry;if(n!==void 0){let r=n.getAttribute("position");if(e===!0&&r!==void 0&&t.isInstancedMesh!==!0)for(let o=0,a=r.count;o<a;o++)t.isMesh===!0?t.getVertexPosition(o,Ln):Ln.fromBufferAttribute(r,o),Ln.applyMatrix4(t.matrixWorld),this.expandByPoint(Ln);else t.boundingBox!==void 0?(t.boundingBox===null&&t.computeBoundingBox(),Po.copy(t.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),Po.copy(n.boundingBox)),Po.applyMatrix4(t.matrixWorld),this.union(Po)}let i=t.children;for(let r=0,o=i.length;r<o;r++)this.expandByObject(i[r],e);return this}containsPoint(t){return t.x>=this.min.x&&t.x<=this.max.x&&t.y>=this.min.y&&t.y<=this.max.y&&t.z>=this.min.z&&t.z<=this.max.z}containsBox(t){return this.min.x<=t.min.x&&t.max.x<=this.max.x&&this.min.y<=t.min.y&&t.max.y<=this.max.y&&this.min.z<=t.min.z&&t.max.z<=this.max.z}getParameter(t,e){return e.set((t.x-this.min.x)/(this.max.x-this.min.x),(t.y-this.min.y)/(this.max.y-this.min.y),(t.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(t){return t.max.x>=this.min.x&&t.min.x<=this.max.x&&t.max.y>=this.min.y&&t.min.y<=this.max.y&&t.max.z>=this.min.z&&t.min.z<=this.max.z}intersectsSphere(t){return this.clampPoint(t.center,Ln),Ln.distanceToSquared(t.center)<=t.radius*t.radius}intersectsPlane(t){let e,n;return t.normal.x>0?(e=t.normal.x*this.min.x,n=t.normal.x*this.max.x):(e=t.normal.x*this.max.x,n=t.normal.x*this.min.x),t.normal.y>0?(e+=t.normal.y*this.min.y,n+=t.normal.y*this.max.y):(e+=t.normal.y*this.max.y,n+=t.normal.y*this.min.y),t.normal.z>0?(e+=t.normal.z*this.min.z,n+=t.normal.z*this.max.z):(e+=t.normal.z*this.max.z,n+=t.normal.z*this.min.z),e<=-t.constant&&n>=-t.constant}intersectsTriangle(t){if(this.isEmpty())return!1;this.getCenter(cr),Do.subVectors(this.max,cr),ms.subVectors(t.a,cr),gs.subVectors(t.b,cr),vs.subVectors(t.c,cr),Pi.subVectors(gs,ms),Di.subVectors(vs,gs),Wi.subVectors(ms,vs);let e=[0,-Pi.z,Pi.y,0,-Di.z,Di.y,0,-Wi.z,Wi.y,Pi.z,0,-Pi.x,Di.z,0,-Di.x,Wi.z,0,-Wi.x,-Pi.y,Pi.x,0,-Di.y,Di.x,0,-Wi.y,Wi.x,0];return!$l(e,ms,gs,vs,Do)||(e=[1,0,0,0,1,0,0,0,1],!$l(e,ms,gs,vs,Do))?!1:(Lo.crossVectors(Pi,Di),e=[Lo.x,Lo.y,Lo.z],$l(e,ms,gs,vs,Do))}clampPoint(t,e){return e.copy(t).clamp(this.min,this.max)}distanceToPoint(t){return this.clampPoint(t,Ln).distanceTo(t)}getBoundingSphere(t){return this.isEmpty()?t.makeEmpty():(this.getCenter(t.center),t.radius=this.getSize(Ln).length()*.5),t}intersect(t){return this.min.max(t.min),this.max.min(t.max),this.isEmpty()&&this.makeEmpty(),this}union(t){return this.min.min(t.min),this.max.max(t.max),this}applyMatrix4(t){return this.isEmpty()?this:(ci[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(t),ci[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(t),ci[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(t),ci[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(t),ci[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(t),ci[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(t),ci[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(t),ci[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(t),this.setFromPoints(ci),this)}translate(t){return this.min.add(t),this.max.add(t),this}equals(t){return t.min.equals(this.min)&&t.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(t){return this.min.fromArray(t.min),this.max.fromArray(t.max),this}},ci=[new B,new B,new B,new B,new B,new B,new B,new B],Ln=new B,Po=new Qn,ms=new B,gs=new B,vs=new B,Pi=new B,Di=new B,Wi=new B,cr=new B,Do=new B,Lo=new B,Xi=new B;function $l(s,t,e,n,i){for(let r=0,o=s.length-3;r<=o;r+=3){Xi.fromArray(s,r);let a=i.x*Math.abs(Xi.x)+i.y*Math.abs(Xi.y)+i.z*Math.abs(Xi.z),l=t.dot(Xi),c=e.dot(Xi),h=n.dot(Xi);if(Math.max(-Math.max(l,c,h),Math.min(l,c,h))>a)return!1}return!0}var Lf=new Qn,hr=new B,Jl=new B,_i=class{constructor(t=new B,e=-1){this.isSphere=!0,this.center=t,this.radius=e}set(t,e){return this.center.copy(t),this.radius=e,this}setFromPoints(t,e){let n=this.center;e!==void 0?n.copy(e):Lf.setFromPoints(t).getCenter(n);let i=0;for(let r=0,o=t.length;r<o;r++)i=Math.max(i,n.distanceToSquared(t[r]));return this.radius=Math.sqrt(i),this}copy(t){return this.center.copy(t.center),this.radius=t.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(t){return t.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(t){return t.distanceTo(this.center)-this.radius}intersectsSphere(t){let e=this.radius+t.radius;return t.center.distanceToSquared(this.center)<=e*e}intersectsBox(t){return t.intersectsSphere(this)}intersectsPlane(t){return Math.abs(t.distanceToPoint(this.center))<=this.radius}clampPoint(t,e){let n=this.center.distanceToSquared(t);return e.copy(t),n>this.radius*this.radius&&(e.sub(this.center).normalize(),e.multiplyScalar(this.radius).add(this.center)),e}getBoundingBox(t){return this.isEmpty()?(t.makeEmpty(),t):(t.set(this.center,this.center),t.expandByScalar(this.radius),t)}applyMatrix4(t){return this.center.applyMatrix4(t),this.radius=this.radius*t.getMaxScaleOnAxis(),this}translate(t){return this.center.add(t),this}expandByPoint(t){if(this.isEmpty())return this.center.copy(t),this.radius=0,this;hr.subVectors(t,this.center);let e=hr.lengthSq();if(e>this.radius*this.radius){let n=Math.sqrt(e),i=(n-this.radius)*.5;this.center.addScaledVector(hr,i/n),this.radius+=i}return this}union(t){return t.isEmpty()?this:this.isEmpty()?(this.copy(t),this):(this.center.equals(t.center)===!0?this.radius=Math.max(this.radius,t.radius):(Jl.subVectors(t.center,this.center).setLength(t.radius),this.expandByPoint(hr.copy(t.center).add(Jl)),this.expandByPoint(hr.copy(t.center).sub(Jl))),this)}equals(t){return t.center.equals(this.center)&&t.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(t){return this.radius=t.radius,this.center.fromArray(t.center),this}},hi=new B,Kl=new B,Uo=new B,Li=new B,Ql=new B,No=new B,jl=new B,wr=class{constructor(t=new B,e=new B(0,0,-1)){this.origin=t,this.direction=e}set(t,e){return this.origin.copy(t),this.direction.copy(e),this}copy(t){return this.origin.copy(t.origin),this.direction.copy(t.direction),this}at(t,e){return e.copy(this.origin).addScaledVector(this.direction,t)}lookAt(t){return this.direction.copy(t).sub(this.origin).normalize(),this}recast(t){return this.origin.copy(this.at(t,hi)),this}closestPointToPoint(t,e){e.subVectors(t,this.origin);let n=e.dot(this.direction);return n<0?e.copy(this.origin):e.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(t){return Math.sqrt(this.distanceSqToPoint(t))}distanceSqToPoint(t){let e=hi.subVectors(t,this.origin).dot(this.direction);return e<0?this.origin.distanceToSquared(t):(hi.copy(this.origin).addScaledVector(this.direction,e),hi.distanceToSquared(t))}distanceSqToSegment(t,e,n,i){Kl.copy(t).add(e).multiplyScalar(.5),Uo.copy(e).sub(t).normalize(),Li.copy(this.origin).sub(Kl);let r=t.distanceTo(e)*.5,o=-this.direction.dot(Uo),a=Li.dot(this.direction),l=-Li.dot(Uo),c=Li.lengthSq(),h=Math.abs(1-o*o),u,d,f,v;if(h>0)if(u=o*l-a,d=o*a-l,v=r*h,u>=0)if(d>=-v)if(d<=v){let y=1/h;u*=y,d*=y,f=u*(u+o*d+2*a)+d*(o*u+d+2*l)+c}else d=r,u=Math.max(0,-(o*d+a)),f=-u*u+d*(d+2*l)+c;else d=-r,u=Math.max(0,-(o*d+a)),f=-u*u+d*(d+2*l)+c;else d<=-v?(u=Math.max(0,-(-o*r+a)),d=u>0?-r:Math.min(Math.max(-r,-l),r),f=-u*u+d*(d+2*l)+c):d<=v?(u=0,d=Math.min(Math.max(-r,-l),r),f=d*(d+2*l)+c):(u=Math.max(0,-(o*r+a)),d=u>0?r:Math.min(Math.max(-r,-l),r),f=-u*u+d*(d+2*l)+c);else d=o>0?-r:r,u=Math.max(0,-(o*d+a)),f=-u*u+d*(d+2*l)+c;return n&&n.copy(this.origin).addScaledVector(this.direction,u),i&&i.copy(Kl).addScaledVector(Uo,d),f}intersectSphere(t,e){hi.subVectors(t.center,this.origin);let n=hi.dot(this.direction),i=hi.dot(hi)-n*n,r=t.radius*t.radius;if(i>r)return null;let o=Math.sqrt(r-i),a=n-o,l=n+o;return l<0?null:a<0?this.at(l,e):this.at(a,e)}intersectsSphere(t){return t.radius<0?!1:this.distanceSqToPoint(t.center)<=t.radius*t.radius}distanceToPlane(t){let e=t.normal.dot(this.direction);if(e===0)return t.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(t.normal)+t.constant)/e;return n>=0?n:null}intersectPlane(t,e){let n=this.distanceToPlane(t);return n===null?null:this.at(n,e)}intersectsPlane(t){let e=t.distanceToPoint(this.origin);return e===0||t.normal.dot(this.direction)*e<0}intersectBox(t,e){let n,i,r,o,a,l,c=1/this.direction.x,h=1/this.direction.y,u=1/this.direction.z,d=this.origin;return c>=0?(n=(t.min.x-d.x)*c,i=(t.max.x-d.x)*c):(n=(t.max.x-d.x)*c,i=(t.min.x-d.x)*c),h>=0?(r=(t.min.y-d.y)*h,o=(t.max.y-d.y)*h):(r=(t.max.y-d.y)*h,o=(t.min.y-d.y)*h),n>o||r>i||((r>n||isNaN(n))&&(n=r),(o<i||isNaN(i))&&(i=o),u>=0?(a=(t.min.z-d.z)*u,l=(t.max.z-d.z)*u):(a=(t.max.z-d.z)*u,l=(t.min.z-d.z)*u),n>l||a>i)||((a>n||n!==n)&&(n=a),(l<i||i!==i)&&(i=l),i<0)?null:this.at(n>=0?n:i,e)}intersectsBox(t){return this.intersectBox(t,hi)!==null}intersectTriangle(t,e,n,i,r){Ql.subVectors(e,t),No.subVectors(n,t),jl.crossVectors(Ql,No);let o=this.direction.dot(jl),a;if(o>0){if(i)return null;a=1}else if(o<0)a=-1,o=-o;else return null;Li.subVectors(this.origin,t);let l=a*this.direction.dot(No.crossVectors(Li,No));if(l<0)return null;let c=a*this.direction.dot(Ql.cross(Li));if(c<0||l+c>o)return null;let h=-a*Li.dot(jl);return h<0?null:this.at(h/o,r)}applyMatrix4(t){return this.origin.applyMatrix4(t),this.direction.transformDirection(t),this}equals(t){return t.origin.equals(this.origin)&&t.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},ge=class s{constructor(t,e,n,i,r,o,a,l,c,h,u,d,f,v,y,g){s.prototype.isMatrix4=!0,this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],t!==void 0&&this.set(t,e,n,i,r,o,a,l,c,h,u,d,f,v,y,g)}set(t,e,n,i,r,o,a,l,c,h,u,d,f,v,y,g){let m=this.elements;return m[0]=t,m[4]=e,m[8]=n,m[12]=i,m[1]=r,m[5]=o,m[9]=a,m[13]=l,m[2]=c,m[6]=h,m[10]=u,m[14]=d,m[3]=f,m[7]=v,m[11]=y,m[15]=g,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new s().fromArray(this.elements)}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],e[9]=n[9],e[10]=n[10],e[11]=n[11],e[12]=n[12],e[13]=n[13],e[14]=n[14],e[15]=n[15],this}copyPosition(t){let e=this.elements,n=t.elements;return e[12]=n[12],e[13]=n[13],e[14]=n[14],this}setFromMatrix3(t){let e=t.elements;return this.set(e[0],e[3],e[6],0,e[1],e[4],e[7],0,e[2],e[5],e[8],0,0,0,0,1),this}extractBasis(t,e,n){return t.setFromMatrixColumn(this,0),e.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this}makeBasis(t,e,n){return this.set(t.x,e.x,n.x,0,t.y,e.y,n.y,0,t.z,e.z,n.z,0,0,0,0,1),this}extractRotation(t){let e=this.elements,n=t.elements,i=1/xs.setFromMatrixColumn(t,0).length(),r=1/xs.setFromMatrixColumn(t,1).length(),o=1/xs.setFromMatrixColumn(t,2).length();return e[0]=n[0]*i,e[1]=n[1]*i,e[2]=n[2]*i,e[3]=0,e[4]=n[4]*r,e[5]=n[5]*r,e[6]=n[6]*r,e[7]=0,e[8]=n[8]*o,e[9]=n[9]*o,e[10]=n[10]*o,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromEuler(t){let e=this.elements,n=t.x,i=t.y,r=t.z,o=Math.cos(n),a=Math.sin(n),l=Math.cos(i),c=Math.sin(i),h=Math.cos(r),u=Math.sin(r);if(t.order==="XYZ"){let d=o*h,f=o*u,v=a*h,y=a*u;e[0]=l*h,e[4]=-l*u,e[8]=c,e[1]=f+v*c,e[5]=d-y*c,e[9]=-a*l,e[2]=y-d*c,e[6]=v+f*c,e[10]=o*l}else if(t.order==="YXZ"){let d=l*h,f=l*u,v=c*h,y=c*u;e[0]=d+y*a,e[4]=v*a-f,e[8]=o*c,e[1]=o*u,e[5]=o*h,e[9]=-a,e[2]=f*a-v,e[6]=y+d*a,e[10]=o*l}else if(t.order==="ZXY"){let d=l*h,f=l*u,v=c*h,y=c*u;e[0]=d-y*a,e[4]=-o*u,e[8]=v+f*a,e[1]=f+v*a,e[5]=o*h,e[9]=y-d*a,e[2]=-o*c,e[6]=a,e[10]=o*l}else if(t.order==="ZYX"){let d=o*h,f=o*u,v=a*h,y=a*u;e[0]=l*h,e[4]=v*c-f,e[8]=d*c+y,e[1]=l*u,e[5]=y*c+d,e[9]=f*c-v,e[2]=-c,e[6]=a*l,e[10]=o*l}else if(t.order==="YZX"){let d=o*l,f=o*c,v=a*l,y=a*c;e[0]=l*h,e[4]=y-d*u,e[8]=v*u+f,e[1]=u,e[5]=o*h,e[9]=-a*h,e[2]=-c*h,e[6]=f*u+v,e[10]=d-y*u}else if(t.order==="XZY"){let d=o*l,f=o*c,v=a*l,y=a*c;e[0]=l*h,e[4]=-u,e[8]=c*h,e[1]=d*u+y,e[5]=o*h,e[9]=f*u-v,e[2]=v*u-f,e[6]=a*h,e[10]=y*u+d}return e[3]=0,e[7]=0,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromQuaternion(t){return this.compose(Uf,t,Nf)}lookAt(t,e,n){let i=this.elements;return gn.subVectors(t,e),gn.lengthSq()===0&&(gn.z=1),gn.normalize(),Ui.crossVectors(n,gn),Ui.lengthSq()===0&&(Math.abs(n.z)===1?gn.x+=1e-4:gn.z+=1e-4,gn.normalize(),Ui.crossVectors(n,gn)),Ui.normalize(),Fo.crossVectors(gn,Ui),i[0]=Ui.x,i[4]=Fo.x,i[8]=gn.x,i[1]=Ui.y,i[5]=Fo.y,i[9]=gn.y,i[2]=Ui.z,i[6]=Fo.z,i[10]=gn.z,this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,i=e.elements,r=this.elements,o=n[0],a=n[4],l=n[8],c=n[12],h=n[1],u=n[5],d=n[9],f=n[13],v=n[2],y=n[6],g=n[10],m=n[14],S=n[3],E=n[7],_=n[11],R=n[15],C=i[0],D=i[4],F=i[8],T=i[12],b=i[1],N=i[5],k=i[9],Y=i[13],$=i[2],Q=i[6],Z=i[10],st=i[14],W=i[3],dt=i[7],_t=i[11],Dt=i[15];return r[0]=o*C+a*b+l*$+c*W,r[4]=o*D+a*N+l*Q+c*dt,r[8]=o*F+a*k+l*Z+c*_t,r[12]=o*T+a*Y+l*st+c*Dt,r[1]=h*C+u*b+d*$+f*W,r[5]=h*D+u*N+d*Q+f*dt,r[9]=h*F+u*k+d*Z+f*_t,r[13]=h*T+u*Y+d*st+f*Dt,r[2]=v*C+y*b+g*$+m*W,r[6]=v*D+y*N+g*Q+m*dt,r[10]=v*F+y*k+g*Z+m*_t,r[14]=v*T+y*Y+g*st+m*Dt,r[3]=S*C+E*b+_*$+R*W,r[7]=S*D+E*N+_*Q+R*dt,r[11]=S*F+E*k+_*Z+R*_t,r[15]=S*T+E*Y+_*st+R*Dt,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[4]*=t,e[8]*=t,e[12]*=t,e[1]*=t,e[5]*=t,e[9]*=t,e[13]*=t,e[2]*=t,e[6]*=t,e[10]*=t,e[14]*=t,e[3]*=t,e[7]*=t,e[11]*=t,e[15]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[4],i=t[8],r=t[12],o=t[1],a=t[5],l=t[9],c=t[13],h=t[2],u=t[6],d=t[10],f=t[14],v=t[3],y=t[7],g=t[11],m=t[15];return v*(+r*l*u-i*c*u-r*a*d+n*c*d+i*a*f-n*l*f)+y*(+e*l*f-e*c*d+r*o*d-i*o*f+i*c*h-r*l*h)+g*(+e*c*u-e*a*f-r*o*u+n*o*f+r*a*h-n*c*h)+m*(-i*a*h-e*l*u+e*a*d+i*o*u-n*o*d+n*l*h)}transpose(){let t=this.elements,e;return e=t[1],t[1]=t[4],t[4]=e,e=t[2],t[2]=t[8],t[8]=e,e=t[6],t[6]=t[9],t[9]=e,e=t[3],t[3]=t[12],t[12]=e,e=t[7],t[7]=t[13],t[13]=e,e=t[11],t[11]=t[14],t[14]=e,this}setPosition(t,e,n){let i=this.elements;return t.isVector3?(i[12]=t.x,i[13]=t.y,i[14]=t.z):(i[12]=t,i[13]=e,i[14]=n),this}invert(){let t=this.elements,e=t[0],n=t[1],i=t[2],r=t[3],o=t[4],a=t[5],l=t[6],c=t[7],h=t[8],u=t[9],d=t[10],f=t[11],v=t[12],y=t[13],g=t[14],m=t[15],S=u*g*c-y*d*c+y*l*f-a*g*f-u*l*m+a*d*m,E=v*d*c-h*g*c-v*l*f+o*g*f+h*l*m-o*d*m,_=h*y*c-v*u*c+v*a*f-o*y*f-h*a*m+o*u*m,R=v*u*l-h*y*l-v*a*d+o*y*d+h*a*g-o*u*g,C=e*S+n*E+i*_+r*R;if(C===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let D=1/C;return t[0]=S*D,t[1]=(y*d*r-u*g*r-y*i*f+n*g*f+u*i*m-n*d*m)*D,t[2]=(a*g*r-y*l*r+y*i*c-n*g*c-a*i*m+n*l*m)*D,t[3]=(u*l*r-a*d*r-u*i*c+n*d*c+a*i*f-n*l*f)*D,t[4]=E*D,t[5]=(h*g*r-v*d*r+v*i*f-e*g*f-h*i*m+e*d*m)*D,t[6]=(v*l*r-o*g*r-v*i*c+e*g*c+o*i*m-e*l*m)*D,t[7]=(o*d*r-h*l*r+h*i*c-e*d*c-o*i*f+e*l*f)*D,t[8]=_*D,t[9]=(v*u*r-h*y*r-v*n*f+e*y*f+h*n*m-e*u*m)*D,t[10]=(o*y*r-v*a*r+v*n*c-e*y*c-o*n*m+e*a*m)*D,t[11]=(h*a*r-o*u*r-h*n*c+e*u*c+o*n*f-e*a*f)*D,t[12]=R*D,t[13]=(h*y*i-v*u*i+v*n*d-e*y*d-h*n*g+e*u*g)*D,t[14]=(v*a*i-o*y*i-v*n*l+e*y*l+o*n*g-e*a*g)*D,t[15]=(o*u*i-h*a*i+h*n*l-e*u*l-o*n*d+e*a*d)*D,this}scale(t){let e=this.elements,n=t.x,i=t.y,r=t.z;return e[0]*=n,e[4]*=i,e[8]*=r,e[1]*=n,e[5]*=i,e[9]*=r,e[2]*=n,e[6]*=i,e[10]*=r,e[3]*=n,e[7]*=i,e[11]*=r,this}getMaxScaleOnAxis(){let t=this.elements,e=t[0]*t[0]+t[1]*t[1]+t[2]*t[2],n=t[4]*t[4]+t[5]*t[5]+t[6]*t[6],i=t[8]*t[8]+t[9]*t[9]+t[10]*t[10];return Math.sqrt(Math.max(e,n,i))}makeTranslation(t,e,n){return t.isVector3?this.set(1,0,0,t.x,0,1,0,t.y,0,0,1,t.z,0,0,0,1):this.set(1,0,0,t,0,1,0,e,0,0,1,n,0,0,0,1),this}makeRotationX(t){let e=Math.cos(t),n=Math.sin(t);return this.set(1,0,0,0,0,e,-n,0,0,n,e,0,0,0,0,1),this}makeRotationY(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,0,n,0,0,1,0,0,-n,0,e,0,0,0,0,1),this}makeRotationZ(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,0,n,e,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(t,e){let n=Math.cos(e),i=Math.sin(e),r=1-n,o=t.x,a=t.y,l=t.z,c=r*o,h=r*a;return this.set(c*o+n,c*a-i*l,c*l+i*a,0,c*a+i*l,h*a+n,h*l-i*o,0,c*l-i*a,h*l+i*o,r*l*l+n,0,0,0,0,1),this}makeScale(t,e,n){return this.set(t,0,0,0,0,e,0,0,0,0,n,0,0,0,0,1),this}makeShear(t,e,n,i,r,o){return this.set(1,n,r,0,t,1,o,0,e,i,1,0,0,0,0,1),this}compose(t,e,n){let i=this.elements,r=e._x,o=e._y,a=e._z,l=e._w,c=r+r,h=o+o,u=a+a,d=r*c,f=r*h,v=r*u,y=o*h,g=o*u,m=a*u,S=l*c,E=l*h,_=l*u,R=n.x,C=n.y,D=n.z;return i[0]=(1-(y+m))*R,i[1]=(f+_)*R,i[2]=(v-E)*R,i[3]=0,i[4]=(f-_)*C,i[5]=(1-(d+m))*C,i[6]=(g+S)*C,i[7]=0,i[8]=(v+E)*D,i[9]=(g-S)*D,i[10]=(1-(d+y))*D,i[11]=0,i[12]=t.x,i[13]=t.y,i[14]=t.z,i[15]=1,this}decompose(t,e,n){let i=this.elements,r=xs.set(i[0],i[1],i[2]).length(),o=xs.set(i[4],i[5],i[6]).length(),a=xs.set(i[8],i[9],i[10]).length();this.determinant()<0&&(r=-r),t.x=i[12],t.y=i[13],t.z=i[14],Un.copy(this);let c=1/r,h=1/o,u=1/a;return Un.elements[0]*=c,Un.elements[1]*=c,Un.elements[2]*=c,Un.elements[4]*=h,Un.elements[5]*=h,Un.elements[6]*=h,Un.elements[8]*=u,Un.elements[9]*=u,Un.elements[10]*=u,e.setFromRotationMatrix(Un),n.x=r,n.y=o,n.z=a,this}makePerspective(t,e,n,i,r,o,a=Fn,l=!1){let c=this.elements,h=2*r/(e-t),u=2*r/(n-i),d=(e+t)/(e-t),f=(n+i)/(n-i),v,y;if(l)v=r/(o-r),y=o*r/(o-r);else if(a===Fn)v=-(o+r)/(o-r),y=-2*o*r/(o-r);else if(a===Mr)v=-o/(o-r),y=-o*r/(o-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+a);return c[0]=h,c[4]=0,c[8]=d,c[12]=0,c[1]=0,c[5]=u,c[9]=f,c[13]=0,c[2]=0,c[6]=0,c[10]=v,c[14]=y,c[3]=0,c[7]=0,c[11]=-1,c[15]=0,this}makeOrthographic(t,e,n,i,r,o,a=Fn,l=!1){let c=this.elements,h=2/(e-t),u=2/(n-i),d=-(e+t)/(e-t),f=-(n+i)/(n-i),v,y;if(l)v=1/(o-r),y=o/(o-r);else if(a===Fn)v=-2/(o-r),y=-(o+r)/(o-r);else if(a===Mr)v=-1/(o-r),y=-r/(o-r);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+a);return c[0]=h,c[4]=0,c[8]=0,c[12]=d,c[1]=0,c[5]=u,c[9]=0,c[13]=f,c[2]=0,c[6]=0,c[10]=v,c[14]=y,c[3]=0,c[7]=0,c[11]=0,c[15]=1,this}equals(t){let e=this.elements,n=t.elements;for(let i=0;i<16;i++)if(e[i]!==n[i])return!1;return!0}fromArray(t,e=0){for(let n=0;n<16;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t[e+9]=n[9],t[e+10]=n[10],t[e+11]=n[11],t[e+12]=n[12],t[e+13]=n[13],t[e+14]=n[14],t[e+15]=n[15],t}},xs=new B,Un=new ge,Uf=new B(0,0,0),Nf=new B(1,1,1),Ui=new B,Fo=new B,gn=new B,yh=new ge,Mh=new On,Bn=class s{constructor(t=0,e=0,n=0,i=s.DEFAULT_ORDER){this.isEuler=!0,this._x=t,this._y=e,this._z=n,this._order=i}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get order(){return this._order}set order(t){this._order=t,this._onChangeCallback()}set(t,e,n,i=this._order){return this._x=t,this._y=e,this._z=n,this._order=i,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(t){return this._x=t._x,this._y=t._y,this._z=t._z,this._order=t._order,this._onChangeCallback(),this}setFromRotationMatrix(t,e=this._order,n=!0){let i=t.elements,r=i[0],o=i[4],a=i[8],l=i[1],c=i[5],h=i[9],u=i[2],d=i[6],f=i[10];switch(e){case"XYZ":this._y=Math.asin(oe(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(-h,f),this._z=Math.atan2(-o,r)):(this._x=Math.atan2(d,c),this._z=0);break;case"YXZ":this._x=Math.asin(-oe(h,-1,1)),Math.abs(h)<.9999999?(this._y=Math.atan2(a,f),this._z=Math.atan2(l,c)):(this._y=Math.atan2(-u,r),this._z=0);break;case"ZXY":this._x=Math.asin(oe(d,-1,1)),Math.abs(d)<.9999999?(this._y=Math.atan2(-u,f),this._z=Math.atan2(-o,c)):(this._y=0,this._z=Math.atan2(l,r));break;case"ZYX":this._y=Math.asin(-oe(u,-1,1)),Math.abs(u)<.9999999?(this._x=Math.atan2(d,f),this._z=Math.atan2(l,r)):(this._x=0,this._z=Math.atan2(-o,c));break;case"YZX":this._z=Math.asin(oe(l,-1,1)),Math.abs(l)<.9999999?(this._x=Math.atan2(-h,c),this._y=Math.atan2(-u,r)):(this._x=0,this._y=Math.atan2(a,f));break;case"XZY":this._z=Math.asin(-oe(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(d,c),this._y=Math.atan2(a,r)):(this._x=Math.atan2(-h,f),this._y=0);break;default:console.warn("THREE.Euler: .setFromRotationMatrix() encountered an unknown order: "+e)}return this._order=e,n===!0&&this._onChangeCallback(),this}setFromQuaternion(t,e,n){return yh.makeRotationFromQuaternion(t),this.setFromRotationMatrix(yh,e,n)}setFromVector3(t,e=this._order){return this.set(t.x,t.y,t.z,e)}reorder(t){return Mh.setFromEuler(this),this.setFromQuaternion(Mh,t)}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._order===this._order}fromArray(t){return this._x=t[0],this._y=t[1],this._z=t[2],t[3]!==void 0&&(this._order=t[3]),this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._order,t}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};Bn.DEFAULT_ORDER="XYZ";var br=class{constructor(){this.mask=1}set(t){this.mask=(1<<t|0)>>>0}enable(t){this.mask|=1<<t|0}enableAll(){this.mask=-1}toggle(t){this.mask^=1<<t|0}disable(t){this.mask&=~(1<<t|0)}disableAll(){this.mask=0}test(t){return(this.mask&t.mask)!==0}isEnabled(t){return(this.mask&(1<<t|0))!==0}},Ff=0,Sh=new B,_s=new On,ui=new ge,Oo=new B,ur=new B,Of=new B,Bf=new On,Eh=new B(1,0,0),wh=new B(0,1,0),bh=new B(0,0,1),Th={type:"added"},zf={type:"removed"},ys={type:"childadded",child:null},tc={type:"childremoved",child:null},$e=class s extends xi{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:Ff++}),this.uuid=Ys(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=s.DEFAULT_UP.clone();let t=new B,e=new Bn,n=new On,i=new B(1,1,1);function r(){n.setFromEuler(e,!1)}function o(){e.setFromQuaternion(n,void 0,!1)}e._onChange(r),n._onChange(o),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:t},rotation:{configurable:!0,enumerable:!0,value:e},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:i},modelViewMatrix:{value:new ge},normalMatrix:{value:new ae}}),this.matrix=new ge,this.matrixWorld=new ge,this.matrixAutoUpdate=s.DEFAULT_MATRIX_AUTO_UPDATE,this.matrixWorldAutoUpdate=s.DEFAULT_MATRIX_WORLD_AUTO_UPDATE,this.matrixWorldNeedsUpdate=!1,this.layers=new br,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.userData={}}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(t){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(t),this.matrix.decompose(this.position,this.quaternion,this.scale)}applyQuaternion(t){return this.quaternion.premultiply(t),this}setRotationFromAxisAngle(t,e){this.quaternion.setFromAxisAngle(t,e)}setRotationFromEuler(t){this.quaternion.setFromEuler(t,!0)}setRotationFromMatrix(t){this.quaternion.setFromRotationMatrix(t)}setRotationFromQuaternion(t){this.quaternion.copy(t)}rotateOnAxis(t,e){return _s.setFromAxisAngle(t,e),this.quaternion.multiply(_s),this}rotateOnWorldAxis(t,e){return _s.setFromAxisAngle(t,e),this.quaternion.premultiply(_s),this}rotateX(t){return this.rotateOnAxis(Eh,t)}rotateY(t){return this.rotateOnAxis(wh,t)}rotateZ(t){return this.rotateOnAxis(bh,t)}translateOnAxis(t,e){return Sh.copy(t).applyQuaternion(this.quaternion),this.position.add(Sh.multiplyScalar(e)),this}translateX(t){return this.translateOnAxis(Eh,t)}translateY(t){return this.translateOnAxis(wh,t)}translateZ(t){return this.translateOnAxis(bh,t)}localToWorld(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(this.matrixWorld)}worldToLocal(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(ui.copy(this.matrixWorld).invert())}lookAt(t,e,n){t.isVector3?Oo.copy(t):Oo.set(t,e,n);let i=this.parent;this.updateWorldMatrix(!0,!1),ur.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?ui.lookAt(ur,Oo,this.up):ui.lookAt(Oo,ur,this.up),this.quaternion.setFromRotationMatrix(ui),i&&(ui.extractRotation(i.matrixWorld),_s.setFromRotationMatrix(ui),this.quaternion.premultiply(_s.invert()))}add(t){if(arguments.length>1){for(let e=0;e<arguments.length;e++)this.add(arguments[e]);return this}return t===this?(console.error("THREE.Object3D.add: object can't be added as a child of itself.",t),this):(t&&t.isObject3D?(t.removeFromParent(),t.parent=this,this.children.push(t),t.dispatchEvent(Th),ys.child=t,this.dispatchEvent(ys),ys.child=null):console.error("THREE.Object3D.add: object not an instance of THREE.Object3D.",t),this)}remove(t){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let e=this.children.indexOf(t);return e!==-1&&(t.parent=null,this.children.splice(e,1),t.dispatchEvent(zf),tc.child=t,this.dispatchEvent(tc),tc.child=null),this}removeFromParent(){let t=this.parent;return t!==null&&t.remove(this),this}clear(){return this.remove(...this.children)}attach(t){return this.updateWorldMatrix(!0,!1),ui.copy(this.matrixWorld).invert(),t.parent!==null&&(t.parent.updateWorldMatrix(!0,!1),ui.multiply(t.parent.matrixWorld)),t.applyMatrix4(ui),t.removeFromParent(),t.parent=this,this.children.push(t),t.updateWorldMatrix(!1,!0),t.dispatchEvent(Th),ys.child=t,this.dispatchEvent(ys),ys.child=null,this}getObjectById(t){return this.getObjectByProperty("id",t)}getObjectByName(t){return this.getObjectByProperty("name",t)}getObjectByProperty(t,e){if(this[t]===e)return this;for(let n=0,i=this.children.length;n<i;n++){let o=this.children[n].getObjectByProperty(t,e);if(o!==void 0)return o}}getObjectsByProperty(t,e,n=[]){this[t]===e&&n.push(this);let i=this.children;for(let r=0,o=i.length;r<o;r++)i[r].getObjectsByProperty(t,e,n);return n}getWorldPosition(t){return this.updateWorldMatrix(!0,!1),t.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(ur,t,Of),t}getWorldScale(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(ur,Bf,t),t}getWorldDirection(t){this.updateWorldMatrix(!0,!1);let e=this.matrixWorld.elements;return t.set(e[8],e[9],e[10]).normalize()}raycast(){}traverse(t){t(this);let e=this.children;for(let n=0,i=e.length;n<i;n++)e[n].traverse(t)}traverseVisible(t){if(this.visible===!1)return;t(this);let e=this.children;for(let n=0,i=e.length;n<i;n++)e[n].traverseVisible(t)}traverseAncestors(t){let e=this.parent;e!==null&&(t(e),e.traverseAncestors(t))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale),this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(t){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||t)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,t=!0);let e=this.children;for(let n=0,i=e.length;n<i;n++)e[n].updateMatrixWorld(t)}updateWorldMatrix(t,e){let n=this.parent;if(t===!0&&n!==null&&n.updateWorldMatrix(!0,!1),this.matrixAutoUpdate&&this.updateMatrix(),this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),e===!0){let i=this.children;for(let r=0,o=i.length;r<o;r++)i[r].updateWorldMatrix(!1,!0)}}toJSON(t){let e=t===void 0||typeof t=="string",n={};e&&(t={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let i={};i.uuid=this.uuid,i.type=this.type,this.name!==""&&(i.name=this.name),this.castShadow===!0&&(i.castShadow=!0),this.receiveShadow===!0&&(i.receiveShadow=!0),this.visible===!1&&(i.visible=!1),this.frustumCulled===!1&&(i.frustumCulled=!1),this.renderOrder!==0&&(i.renderOrder=this.renderOrder),Object.keys(this.userData).length>0&&(i.userData=this.userData),i.layers=this.layers.mask,i.matrix=this.matrix.toArray(),i.up=this.up.toArray(),this.matrixAutoUpdate===!1&&(i.matrixAutoUpdate=!1),this.isInstancedMesh&&(i.type="InstancedMesh",i.count=this.count,i.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(i.instanceColor=this.instanceColor.toJSON())),this.isBatchedMesh&&(i.type="BatchedMesh",i.perObjectFrustumCulled=this.perObjectFrustumCulled,i.sortObjects=this.sortObjects,i.drawRanges=this._drawRanges,i.reservedRanges=this._reservedRanges,i.geometryInfo=this._geometryInfo.map(a=>({...a,boundingBox:a.boundingBox?a.boundingBox.toJSON():void 0,boundingSphere:a.boundingSphere?a.boundingSphere.toJSON():void 0})),i.instanceInfo=this._instanceInfo.map(a=>({...a})),i.availableInstanceIds=this._availableInstanceIds.slice(),i.availableGeometryIds=this._availableGeometryIds.slice(),i.nextIndexStart=this._nextIndexStart,i.nextVertexStart=this._nextVertexStart,i.geometryCount=this._geometryCount,i.maxInstanceCount=this._maxInstanceCount,i.maxVertexCount=this._maxVertexCount,i.maxIndexCount=this._maxIndexCount,i.geometryInitialized=this._geometryInitialized,i.matricesTexture=this._matricesTexture.toJSON(t),i.indirectTexture=this._indirectTexture.toJSON(t),this._colorsTexture!==null&&(i.colorsTexture=this._colorsTexture.toJSON(t)),this.boundingSphere!==null&&(i.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(i.boundingBox=this.boundingBox.toJSON()));function r(a,l){return a[l.uuid]===void 0&&(a[l.uuid]=l.toJSON(t)),l.uuid}if(this.isScene)this.background&&(this.background.isColor?i.background=this.background.toJSON():this.background.isTexture&&(i.background=this.background.toJSON(t).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(i.environment=this.environment.toJSON(t).uuid);else if(this.isMesh||this.isLine||this.isPoints){i.geometry=r(t.geometries,this.geometry);let a=this.geometry.parameters;if(a!==void 0&&a.shapes!==void 0){let l=a.shapes;if(Array.isArray(l))for(let c=0,h=l.length;c<h;c++){let u=l[c];r(t.shapes,u)}else r(t.shapes,l)}}if(this.isSkinnedMesh&&(i.bindMode=this.bindMode,i.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(t.skeletons,this.skeleton),i.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let a=[];for(let l=0,c=this.material.length;l<c;l++)a.push(r(t.materials,this.material[l]));i.material=a}else i.material=r(t.materials,this.material);if(this.children.length>0){i.children=[];for(let a=0;a<this.children.length;a++)i.children.push(this.children[a].toJSON(t).object)}if(this.animations.length>0){i.animations=[];for(let a=0;a<this.animations.length;a++){let l=this.animations[a];i.animations.push(r(t.animations,l))}}if(e){let a=o(t.geometries),l=o(t.materials),c=o(t.textures),h=o(t.images),u=o(t.shapes),d=o(t.skeletons),f=o(t.animations),v=o(t.nodes);a.length>0&&(n.geometries=a),l.length>0&&(n.materials=l),c.length>0&&(n.textures=c),h.length>0&&(n.images=h),u.length>0&&(n.shapes=u),d.length>0&&(n.skeletons=d),f.length>0&&(n.animations=f),v.length>0&&(n.nodes=v)}return n.object=i,n;function o(a){let l=[];for(let c in a){let h=a[c];delete h.metadata,l.push(h)}return l}}clone(t){return new this.constructor().copy(this,t)}copy(t,e=!0){if(this.name=t.name,this.up.copy(t.up),this.position.copy(t.position),this.rotation.order=t.rotation.order,this.quaternion.copy(t.quaternion),this.scale.copy(t.scale),this.matrix.copy(t.matrix),this.matrixWorld.copy(t.matrixWorld),this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrixWorldAutoUpdate=t.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=t.matrixWorldNeedsUpdate,this.layers.mask=t.layers.mask,this.visible=t.visible,this.castShadow=t.castShadow,this.receiveShadow=t.receiveShadow,this.frustumCulled=t.frustumCulled,this.renderOrder=t.renderOrder,this.animations=t.animations.slice(),this.userData=JSON.parse(JSON.stringify(t.userData)),e===!0)for(let n=0;n<t.children.length;n++){let i=t.children[n];this.add(i.clone())}return this}};$e.DEFAULT_UP=new B(0,1,0);$e.DEFAULT_MATRIX_AUTO_UPDATE=!0;$e.DEFAULT_MATRIX_WORLD_AUTO_UPDATE=!0;var Nn=new B,fi=new B,ec=new B,di=new B,Ms=new B,Ss=new B,Ah=new B,nc=new B,ic=new B,sc=new B,rc=new _e,oc=new _e,ac=new _e,Oi=class s{constructor(t=new B,e=new B,n=new B){this.a=t,this.b=e,this.c=n}static getNormal(t,e,n,i){i.subVectors(n,e),Nn.subVectors(t,e),i.cross(Nn);let r=i.lengthSq();return r>0?i.multiplyScalar(1/Math.sqrt(r)):i.set(0,0,0)}static getBarycoord(t,e,n,i,r){Nn.subVectors(i,e),fi.subVectors(n,e),ec.subVectors(t,e);let o=Nn.dot(Nn),a=Nn.dot(fi),l=Nn.dot(ec),c=fi.dot(fi),h=fi.dot(ec),u=o*c-a*a;if(u===0)return r.set(0,0,0),null;let d=1/u,f=(c*l-a*h)*d,v=(o*h-a*l)*d;return r.set(1-f-v,v,f)}static containsPoint(t,e,n,i){return this.getBarycoord(t,e,n,i,di)===null?!1:di.x>=0&&di.y>=0&&di.x+di.y<=1}static getInterpolation(t,e,n,i,r,o,a,l){return this.getBarycoord(t,e,n,i,di)===null?(l.x=0,l.y=0,"z"in l&&(l.z=0),"w"in l&&(l.w=0),null):(l.setScalar(0),l.addScaledVector(r,di.x),l.addScaledVector(o,di.y),l.addScaledVector(a,di.z),l)}static getInterpolatedAttribute(t,e,n,i,r,o){return rc.setScalar(0),oc.setScalar(0),ac.setScalar(0),rc.fromBufferAttribute(t,e),oc.fromBufferAttribute(t,n),ac.fromBufferAttribute(t,i),o.setScalar(0),o.addScaledVector(rc,r.x),o.addScaledVector(oc,r.y),o.addScaledVector(ac,r.z),o}static isFrontFacing(t,e,n,i){return Nn.subVectors(n,e),fi.subVectors(t,e),Nn.cross(fi).dot(i)<0}set(t,e,n){return this.a.copy(t),this.b.copy(e),this.c.copy(n),this}setFromPointsAndIndices(t,e,n,i){return this.a.copy(t[e]),this.b.copy(t[n]),this.c.copy(t[i]),this}setFromAttributeAndIndices(t,e,n,i){return this.a.fromBufferAttribute(t,e),this.b.fromBufferAttribute(t,n),this.c.fromBufferAttribute(t,i),this}clone(){return new this.constructor().copy(this)}copy(t){return this.a.copy(t.a),this.b.copy(t.b),this.c.copy(t.c),this}getArea(){return Nn.subVectors(this.c,this.b),fi.subVectors(this.a,this.b),Nn.cross(fi).length()*.5}getMidpoint(t){return t.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(t){return s.getNormal(this.a,this.b,this.c,t)}getPlane(t){return t.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(t,e){return s.getBarycoord(t,this.a,this.b,this.c,e)}getInterpolation(t,e,n,i,r){return s.getInterpolation(t,this.a,this.b,this.c,e,n,i,r)}containsPoint(t){return s.containsPoint(t,this.a,this.b,this.c)}isFrontFacing(t){return s.isFrontFacing(this.a,this.b,this.c,t)}intersectsBox(t){return t.intersectsTriangle(this)}closestPointToPoint(t,e){let n=this.a,i=this.b,r=this.c,o,a;Ms.subVectors(i,n),Ss.subVectors(r,n),nc.subVectors(t,n);let l=Ms.dot(nc),c=Ss.dot(nc);if(l<=0&&c<=0)return e.copy(n);ic.subVectors(t,i);let h=Ms.dot(ic),u=Ss.dot(ic);if(h>=0&&u<=h)return e.copy(i);let d=l*u-h*c;if(d<=0&&l>=0&&h<=0)return o=l/(l-h),e.copy(n).addScaledVector(Ms,o);sc.subVectors(t,r);let f=Ms.dot(sc),v=Ss.dot(sc);if(v>=0&&f<=v)return e.copy(r);let y=f*c-l*v;if(y<=0&&c>=0&&v<=0)return a=c/(c-v),e.copy(n).addScaledVector(Ss,a);let g=h*v-f*u;if(g<=0&&u-h>=0&&f-v>=0)return Ah.subVectors(r,i),a=(u-h)/(u-h+(f-v)),e.copy(i).addScaledVector(Ah,a);let m=1/(g+y+d);return o=y*m,a=d*m,e.copy(n).addScaledVector(Ms,o).addScaledVector(Ss,a)}equals(t){return t.a.equals(this.a)&&t.b.equals(this.b)&&t.c.equals(this.c)}},Du={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},Ni={h:0,s:0,l:0},Bo={h:0,s:0,l:0};function lc(s,t,e){return e<0&&(e+=1),e>1&&(e-=1),e<1/6?s+(t-s)*6*e:e<1/2?t:e<2/3?s+(t-s)*6*(2/3-e):s}var Bt=class{constructor(t,e,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(t,e,n)}set(t,e,n){if(e===void 0&&n===void 0){let i=t;i&&i.isColor?this.copy(i):typeof i=="number"?this.setHex(i):typeof i=="string"&&this.setStyle(i)}else this.setRGB(t,e,n);return this}setScalar(t){return this.r=t,this.g=t,this.b=t,this}setHex(t,e=De){return t=Math.floor(t),this.r=(t>>16&255)/255,this.g=(t>>8&255)/255,this.b=(t&255)/255,de.colorSpaceToWorking(this,e),this}setRGB(t,e,n,i=de.workingColorSpace){return this.r=t,this.g=e,this.b=n,de.colorSpaceToWorking(this,i),this}setHSL(t,e,n,i=de.workingColorSpace){if(t=Cf(t,1),e=oe(e,0,1),n=oe(n,0,1),e===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+e):n+e-n*e,o=2*n-r;this.r=lc(o,r,t+1/3),this.g=lc(o,r,t),this.b=lc(o,r,t-1/3)}return de.colorSpaceToWorking(this,i),this}setStyle(t,e=De){function n(r){r!==void 0&&parseFloat(r)<1&&console.warn("THREE.Color: Alpha component of "+t+" will be ignored.")}let i;if(i=/^(\w+)\(([^\)]*)\)/.exec(t)){let r,o=i[1],a=i[2];switch(o){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(a))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,e);if(r=/^\s*(\d+)\%\s*,\s*(\d+)\%\s*,\s*(\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(a))return n(r[4]),this.setRGB(Math.min(100,parseInt(r[1],10))/100,Math.min(100,parseInt(r[2],10))/100,Math.min(100,parseInt(r[3],10))/100,e);break;case"hsl":case"hsla":if(r=/^\s*(\d*\.?\d+)\s*,\s*(\d*\.?\d+)\%\s*,\s*(\d*\.?\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(a))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,e);break;default:console.warn("THREE.Color: Unknown color model "+t)}}else if(i=/^\#([A-Fa-f\d]+)$/.exec(t)){let r=i[1],o=r.length;if(o===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,e);if(o===6)return this.setHex(parseInt(r,16),e);console.warn("THREE.Color: Invalid hex color "+t)}else if(t&&t.length>0)return this.setColorName(t,e);return this}setColorName(t,e=De){let n=Du[t.toLowerCase()];return n!==void 0?this.setHex(n,e):console.warn("THREE.Color: Unknown color "+t),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(t){return this.r=t.r,this.g=t.g,this.b=t.b,this}copySRGBToLinear(t){return this.r=gi(t.r),this.g=gi(t.g),this.b=gi(t.b),this}copyLinearToSRGB(t){return this.r=Rs(t.r),this.g=Rs(t.g),this.b=Rs(t.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(t=De){return de.workingToColorSpace(tn.copy(this),t),Math.round(oe(tn.r*255,0,255))*65536+Math.round(oe(tn.g*255,0,255))*256+Math.round(oe(tn.b*255,0,255))}getHexString(t=De){return("000000"+this.getHex(t).toString(16)).slice(-6)}getHSL(t,e=de.workingColorSpace){de.workingToColorSpace(tn.copy(this),e);let n=tn.r,i=tn.g,r=tn.b,o=Math.max(n,i,r),a=Math.min(n,i,r),l,c,h=(a+o)/2;if(a===o)l=0,c=0;else{let u=o-a;switch(c=h<=.5?u/(o+a):u/(2-o-a),o){case n:l=(i-r)/u+(i<r?6:0);break;case i:l=(r-n)/u+2;break;case r:l=(n-i)/u+4;break}l/=6}return t.h=l,t.s=c,t.l=h,t}getRGB(t,e=de.workingColorSpace){return de.workingToColorSpace(tn.copy(this),e),t.r=tn.r,t.g=tn.g,t.b=tn.b,t}getStyle(t=De){de.workingToColorSpace(tn.copy(this),t);let e=tn.r,n=tn.g,i=tn.b;return t!==De?`color(${t} ${e.toFixed(3)} ${n.toFixed(3)} ${i.toFixed(3)})`:`rgb(${Math.round(e*255)},${Math.round(n*255)},${Math.round(i*255)})`}offsetHSL(t,e,n){return this.getHSL(Ni),this.setHSL(Ni.h+t,Ni.s+e,Ni.l+n)}add(t){return this.r+=t.r,this.g+=t.g,this.b+=t.b,this}addColors(t,e){return this.r=t.r+e.r,this.g=t.g+e.g,this.b=t.b+e.b,this}addScalar(t){return this.r+=t,this.g+=t,this.b+=t,this}sub(t){return this.r=Math.max(0,this.r-t.r),this.g=Math.max(0,this.g-t.g),this.b=Math.max(0,this.b-t.b),this}multiply(t){return this.r*=t.r,this.g*=t.g,this.b*=t.b,this}multiplyScalar(t){return this.r*=t,this.g*=t,this.b*=t,this}lerp(t,e){return this.r+=(t.r-this.r)*e,this.g+=(t.g-this.g)*e,this.b+=(t.b-this.b)*e,this}lerpColors(t,e,n){return this.r=t.r+(e.r-t.r)*n,this.g=t.g+(e.g-t.g)*n,this.b=t.b+(e.b-t.b)*n,this}lerpHSL(t,e){this.getHSL(Ni),t.getHSL(Bo);let n=Wl(Ni.h,Bo.h,e),i=Wl(Ni.s,Bo.s,e),r=Wl(Ni.l,Bo.l,e);return this.setHSL(n,i,r),this}setFromVector3(t){return this.r=t.x,this.g=t.y,this.b=t.z,this}applyMatrix3(t){let e=this.r,n=this.g,i=this.b,r=t.elements;return this.r=r[0]*e+r[3]*n+r[6]*i,this.g=r[1]*e+r[4]*n+r[7]*i,this.b=r[2]*e+r[5]*n+r[8]*i,this}equals(t){return t.r===this.r&&t.g===this.g&&t.b===this.b}fromArray(t,e=0){return this.r=t[e],this.g=t[e+1],this.b=t[e+2],this}toArray(t=[],e=0){return t[e]=this.r,t[e+1]=this.g,t[e+2]=this.b,t}fromBufferAttribute(t,e){return this.r=t.getX(e),this.g=t.getY(e),this.b=t.getZ(e),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},tn=new Bt;Bt.NAMES=Du;var kf=0,yi=class extends xi{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:kf++}),this.uuid=Ys(),this.name="",this.type="Material",this.blending=$i,this.side=vi,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=na,this.blendDst=ia,this.blendEquation=Bi,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new Bt(0,0,0),this.blendAlpha=0,this.depthFunc=Ji,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=yc,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=Zi,this.stencilZFail=Zi,this.stencilZPass=Zi,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(t){this._alphaTest>0!=t>0&&this.version++,this._alphaTest=t}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(t){if(t!==void 0)for(let e in t){let n=t[e];if(n===void 0){console.warn(`THREE.Material: parameter '${e}' has value of undefined.`);continue}let i=this[e];if(i===void 0){console.warn(`THREE.Material: '${e}' is not a property of THREE.${this.type}.`);continue}i&&i.isColor?i.set(n):i&&i.isVector3&&n&&n.isVector3?i.copy(n):this[e]=n}}toJSON(t){let e=t===void 0||typeof t=="string";e&&(t={textures:{},images:{}});let n={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,this.name!==""&&(n.name=this.name),this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&this.emissiveIntensity!==1&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(t).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(t).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(t).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(n.sheenColorMap=this.sheenColorMap.toJSON(t).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(n.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(t).uuid),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessRange!==void 0&&(n.iridescenceThicknessRange=this.iridescenceThicknessRange),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(t).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(t).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(t).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(t).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(t).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(t).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(t).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(t).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(t).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(t).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(t).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(t).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(t).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(t).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(t).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(t).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(t).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(t).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(t).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(t).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(t).uuid),this.attenuationDistance!==void 0&&this.attenuationDistance!==1/0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.shadowSide!==null&&(n.shadowSide=this.shadowSide),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),this.blending!==$i&&(n.blending=this.blending),this.side!==vi&&(n.side=this.side),this.vertexColors===!0&&(n.vertexColors=!0),this.opacity<1&&(n.opacity=this.opacity),this.transparent===!0&&(n.transparent=!0),this.blendSrc!==na&&(n.blendSrc=this.blendSrc),this.blendDst!==ia&&(n.blendDst=this.blendDst),this.blendEquation!==Bi&&(n.blendEquation=this.blendEquation),this.blendSrcAlpha!==null&&(n.blendSrcAlpha=this.blendSrcAlpha),this.blendDstAlpha!==null&&(n.blendDstAlpha=this.blendDstAlpha),this.blendEquationAlpha!==null&&(n.blendEquationAlpha=this.blendEquationAlpha),this.blendColor&&this.blendColor.isColor&&(n.blendColor=this.blendColor.getHex()),this.blendAlpha!==0&&(n.blendAlpha=this.blendAlpha),this.depthFunc!==Ji&&(n.depthFunc=this.depthFunc),this.depthTest===!1&&(n.depthTest=this.depthTest),this.depthWrite===!1&&(n.depthWrite=this.depthWrite),this.colorWrite===!1&&(n.colorWrite=this.colorWrite),this.stencilWriteMask!==255&&(n.stencilWriteMask=this.stencilWriteMask),this.stencilFunc!==yc&&(n.stencilFunc=this.stencilFunc),this.stencilRef!==0&&(n.stencilRef=this.stencilRef),this.stencilFuncMask!==255&&(n.stencilFuncMask=this.stencilFuncMask),this.stencilFail!==Zi&&(n.stencilFail=this.stencilFail),this.stencilZFail!==Zi&&(n.stencilZFail=this.stencilZFail),this.stencilZPass!==Zi&&(n.stencilZPass=this.stencilZPass),this.stencilWrite===!0&&(n.stencilWrite=this.stencilWrite),this.rotation!==void 0&&this.rotation!==0&&(n.rotation=this.rotation),this.polygonOffset===!0&&(n.polygonOffset=!0),this.polygonOffsetFactor!==0&&(n.polygonOffsetFactor=this.polygonOffsetFactor),this.polygonOffsetUnits!==0&&(n.polygonOffsetUnits=this.polygonOffsetUnits),this.linewidth!==void 0&&this.linewidth!==1&&(n.linewidth=this.linewidth),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.dithering===!0&&(n.dithering=!0),this.alphaTest>0&&(n.alphaTest=this.alphaTest),this.alphaHash===!0&&(n.alphaHash=!0),this.alphaToCoverage===!0&&(n.alphaToCoverage=!0),this.premultipliedAlpha===!0&&(n.premultipliedAlpha=!0),this.forceSinglePass===!0&&(n.forceSinglePass=!0),this.wireframe===!0&&(n.wireframe=!0),this.wireframeLinewidth>1&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!=="round"&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!=="round"&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading===!0&&(n.flatShading=!0),this.visible===!1&&(n.visible=!1),this.toneMapped===!1&&(n.toneMapped=!1),this.fog===!1&&(n.fog=!1),Object.keys(this.userData).length>0&&(n.userData=this.userData);function i(r){let o=[];for(let a in r){let l=r[a];delete l.metadata,o.push(l)}return o}if(e){let r=i(t.textures),o=i(t.images);r.length>0&&(n.textures=r),o.length>0&&(n.images=o)}return n}clone(){return new this.constructor().copy(this)}copy(t){this.name=t.name,this.blending=t.blending,this.side=t.side,this.vertexColors=t.vertexColors,this.opacity=t.opacity,this.transparent=t.transparent,this.blendSrc=t.blendSrc,this.blendDst=t.blendDst,this.blendEquation=t.blendEquation,this.blendSrcAlpha=t.blendSrcAlpha,this.blendDstAlpha=t.blendDstAlpha,this.blendEquationAlpha=t.blendEquationAlpha,this.blendColor.copy(t.blendColor),this.blendAlpha=t.blendAlpha,this.depthFunc=t.depthFunc,this.depthTest=t.depthTest,this.depthWrite=t.depthWrite,this.stencilWriteMask=t.stencilWriteMask,this.stencilFunc=t.stencilFunc,this.stencilRef=t.stencilRef,this.stencilFuncMask=t.stencilFuncMask,this.stencilFail=t.stencilFail,this.stencilZFail=t.stencilZFail,this.stencilZPass=t.stencilZPass,this.stencilWrite=t.stencilWrite;let e=t.clippingPlanes,n=null;if(e!==null){let i=e.length;n=new Array(i);for(let r=0;r!==i;++r)n[r]=e[r].clone()}return this.clippingPlanes=n,this.clipIntersection=t.clipIntersection,this.clipShadows=t.clipShadows,this.shadowSide=t.shadowSide,this.colorWrite=t.colorWrite,this.precision=t.precision,this.polygonOffset=t.polygonOffset,this.polygonOffsetFactor=t.polygonOffsetFactor,this.polygonOffsetUnits=t.polygonOffsetUnits,this.dithering=t.dithering,this.alphaTest=t.alphaTest,this.alphaHash=t.alphaHash,this.alphaToCoverage=t.alphaToCoverage,this.premultipliedAlpha=t.premultipliedAlpha,this.forceSinglePass=t.forceSinglePass,this.visible=t.visible,this.toneMapped=t.toneMapped,this.userData=JSON.parse(JSON.stringify(t.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(t){t===!0&&this.version++}},Xe=class extends yi{constructor(t){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new Bt(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Bn,this.combine=Lc,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.specularMap=t.specularMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.combine=t.combine,this.reflectivity=t.reflectivity,this.refractionRatio=t.refractionRatio,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.fog=t.fog,this}},mi=Hf();function Hf(){let s=new ArrayBuffer(4),t=new Float32Array(s),e=new Uint32Array(s),n=new Uint32Array(512),i=new Uint32Array(512);for(let l=0;l<256;++l){let c=l-127;c<-27?(n[l]=0,n[l|256]=32768,i[l]=24,i[l|256]=24):c<-14?(n[l]=1024>>-c-14,n[l|256]=1024>>-c-14|32768,i[l]=-c-1,i[l|256]=-c-1):c<=15?(n[l]=c+15<<10,n[l|256]=c+15<<10|32768,i[l]=13,i[l|256]=13):c<128?(n[l]=31744,n[l|256]=64512,i[l]=24,i[l|256]=24):(n[l]=31744,n[l|256]=64512,i[l]=13,i[l|256]=13)}let r=new Uint32Array(2048),o=new Uint32Array(64),a=new Uint32Array(64);for(let l=1;l<1024;++l){let c=l<<13,h=0;for(;(c&8388608)===0;)c<<=1,h-=8388608;c&=-8388609,h+=947912704,r[l]=c|h}for(let l=1024;l<2048;++l)r[l]=939524096+(l-1024<<13);for(let l=1;l<31;++l)o[l]=l<<23;o[31]=1199570944,o[32]=2147483648;for(let l=33;l<63;++l)o[l]=2147483648+(l-32<<23);o[63]=3347054592;for(let l=1;l<64;++l)l!==32&&(a[l]=1024);return{floatView:t,uint32View:e,baseTable:n,shiftTable:i,mantissaTable:r,exponentTable:o,offsetTable:a}}function Vf(s){Math.abs(s)>65504&&console.warn("THREE.DataUtils.toHalfFloat(): Value out of range."),s=oe(s,-65504,65504),mi.floatView[0]=s;let t=mi.uint32View[0],e=t>>23&511;return mi.baseTable[e]+((t&8388607)>>mi.shiftTable[e])}function Gf(s){let t=s>>10;return mi.uint32View[0]=mi.mantissaTable[mi.offsetTable[t]+(s&1023)]+mi.exponentTable[t],mi.floatView[0]}var Us=class{static toHalfFloat(t){return Vf(t)}static fromHalfFloat(t){return Gf(t)}},Pe=new B,zo=new pt,Wf=0,Ue=class{constructor(t,e,n=!1){if(Array.isArray(t))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:Wf++}),this.name="",this.array=t,this.itemSize=e,this.count=t!==void 0?t.length/e:0,this.normalized=n,this.usage=Mc,this.updateRanges=[],this.gpuType=ln,this.version=0}onUploadCallback(){}set needsUpdate(t){t===!0&&this.version++}setUsage(t){return this.usage=t,this}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}copy(t){return this.name=t.name,this.array=new t.array.constructor(t.array),this.itemSize=t.itemSize,this.count=t.count,this.normalized=t.normalized,this.usage=t.usage,this.gpuType=t.gpuType,this}copyAt(t,e,n){t*=this.itemSize,n*=e.itemSize;for(let i=0,r=this.itemSize;i<r;i++)this.array[t+i]=e.array[n+i];return this}copyArray(t){return this.array.set(t),this}applyMatrix3(t){if(this.itemSize===2)for(let e=0,n=this.count;e<n;e++)zo.fromBufferAttribute(this,e),zo.applyMatrix3(t),this.setXY(e,zo.x,zo.y);else if(this.itemSize===3)for(let e=0,n=this.count;e<n;e++)Pe.fromBufferAttribute(this,e),Pe.applyMatrix3(t),this.setXYZ(e,Pe.x,Pe.y,Pe.z);return this}applyMatrix4(t){for(let e=0,n=this.count;e<n;e++)Pe.fromBufferAttribute(this,e),Pe.applyMatrix4(t),this.setXYZ(e,Pe.x,Pe.y,Pe.z);return this}applyNormalMatrix(t){for(let e=0,n=this.count;e<n;e++)Pe.fromBufferAttribute(this,e),Pe.applyNormalMatrix(t),this.setXYZ(e,Pe.x,Pe.y,Pe.z);return this}transformDirection(t){for(let e=0,n=this.count;e<n;e++)Pe.fromBufferAttribute(this,e),Pe.transformDirection(t),this.setXYZ(e,Pe.x,Pe.y,Pe.z);return this}set(t,e=0){return this.array.set(t,e),this}getComponent(t,e){let n=this.array[t*this.itemSize+e];return this.normalized&&(n=lr(n,this.array)),n}setComponent(t,e,n){return this.normalized&&(n=fn(n,this.array)),this.array[t*this.itemSize+e]=n,this}getX(t){let e=this.array[t*this.itemSize];return this.normalized&&(e=lr(e,this.array)),e}setX(t,e){return this.normalized&&(e=fn(e,this.array)),this.array[t*this.itemSize]=e,this}getY(t){let e=this.array[t*this.itemSize+1];return this.normalized&&(e=lr(e,this.array)),e}setY(t,e){return this.normalized&&(e=fn(e,this.array)),this.array[t*this.itemSize+1]=e,this}getZ(t){let e=this.array[t*this.itemSize+2];return this.normalized&&(e=lr(e,this.array)),e}setZ(t,e){return this.normalized&&(e=fn(e,this.array)),this.array[t*this.itemSize+2]=e,this}getW(t){let e=this.array[t*this.itemSize+3];return this.normalized&&(e=lr(e,this.array)),e}setW(t,e){return this.normalized&&(e=fn(e,this.array)),this.array[t*this.itemSize+3]=e,this}setXY(t,e,n){return t*=this.itemSize,this.normalized&&(e=fn(e,this.array),n=fn(n,this.array)),this.array[t+0]=e,this.array[t+1]=n,this}setXYZ(t,e,n,i){return t*=this.itemSize,this.normalized&&(e=fn(e,this.array),n=fn(n,this.array),i=fn(i,this.array)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=i,this}setXYZW(t,e,n,i,r){return t*=this.itemSize,this.normalized&&(e=fn(e,this.array),n=fn(n,this.array),i=fn(i,this.array),r=fn(r,this.array)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=i,this.array[t+3]=r,this}onUpload(t){return this.onUploadCallback=t,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let t={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return this.name!==""&&(t.name=this.name),this.usage!==Mc&&(t.usage=this.usage),t}};var Tr=class extends Ue{constructor(t,e,n){super(new Uint16Array(t),e,n)}};var Ar=class extends Ue{constructor(t,e,n){super(new Uint32Array(t),e,n)}};var pe=class extends Ue{constructor(t,e,n){super(new Float32Array(t),e,n)}},Xf=0,bn=new ge,cc=new $e,Es=new B,vn=new Qn,fr=new Qn,Ve=new B,Ae=class s extends xi{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:Xf++}),this.uuid=Ys(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={}}getIndex(){return this.index}setIndex(t){return Array.isArray(t)?this.index=new(Gc(t)?Ar:Tr)(t,1):this.index=t,this}setIndirect(t){return this.indirect=t,this}getIndirect(){return this.indirect}getAttribute(t){return this.attributes[t]}setAttribute(t,e){return this.attributes[t]=e,this}deleteAttribute(t){return delete this.attributes[t],this}hasAttribute(t){return this.attributes[t]!==void 0}addGroup(t,e,n=0){this.groups.push({start:t,count:e,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(t,e){this.drawRange.start=t,this.drawRange.count=e}applyMatrix4(t){let e=this.attributes.position;e!==void 0&&(e.applyMatrix4(t),e.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new ae().getNormalMatrix(t);n.applyNormalMatrix(r),n.needsUpdate=!0}let i=this.attributes.tangent;return i!==void 0&&(i.transformDirection(t),i.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this}applyQuaternion(t){return bn.makeRotationFromQuaternion(t),this.applyMatrix4(bn),this}rotateX(t){return bn.makeRotationX(t),this.applyMatrix4(bn),this}rotateY(t){return bn.makeRotationY(t),this.applyMatrix4(bn),this}rotateZ(t){return bn.makeRotationZ(t),this.applyMatrix4(bn),this}translate(t,e,n){return bn.makeTranslation(t,e,n),this.applyMatrix4(bn),this}scale(t,e,n){return bn.makeScale(t,e,n),this.applyMatrix4(bn),this}lookAt(t){return cc.lookAt(t),cc.updateMatrix(),this.applyMatrix4(cc.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(Es).negate(),this.translate(Es.x,Es.y,Es.z),this}setFromPoints(t){let e=this.getAttribute("position");if(e===void 0){let n=[];for(let i=0,r=t.length;i<r;i++){let o=t[i];n.push(o.x,o.y,o.z||0)}this.setAttribute("position",new pe(n,3))}else{let n=Math.min(t.length,e.count);for(let i=0;i<n;i++){let r=t[i];e.setXYZ(i,r.x,r.y,r.z||0)}t.length>e.count&&console.warn("THREE.BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),e.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new Qn);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){console.error("THREE.BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new B(-1/0,-1/0,-1/0),new B(1/0,1/0,1/0));return}if(t!==void 0){if(this.boundingBox.setFromBufferAttribute(t),e)for(let n=0,i=e.length;n<i;n++){let r=e[n];vn.setFromBufferAttribute(r),this.morphTargetsRelative?(Ve.addVectors(this.boundingBox.min,vn.min),this.boundingBox.expandByPoint(Ve),Ve.addVectors(this.boundingBox.max,vn.max),this.boundingBox.expandByPoint(Ve)):(this.boundingBox.expandByPoint(vn.min),this.boundingBox.expandByPoint(vn.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&console.error('THREE.BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new _i);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){console.error("THREE.BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new B,1/0);return}if(t){let n=this.boundingSphere.center;if(vn.setFromBufferAttribute(t),e)for(let r=0,o=e.length;r<o;r++){let a=e[r];fr.setFromBufferAttribute(a),this.morphTargetsRelative?(Ve.addVectors(vn.min,fr.min),vn.expandByPoint(Ve),Ve.addVectors(vn.max,fr.max),vn.expandByPoint(Ve)):(vn.expandByPoint(fr.min),vn.expandByPoint(fr.max))}vn.getCenter(n);let i=0;for(let r=0,o=t.count;r<o;r++)Ve.fromBufferAttribute(t,r),i=Math.max(i,n.distanceToSquared(Ve));if(e)for(let r=0,o=e.length;r<o;r++){let a=e[r],l=this.morphTargetsRelative;for(let c=0,h=a.count;c<h;c++)Ve.fromBufferAttribute(a,c),l&&(Es.fromBufferAttribute(t,c),Ve.add(Es)),i=Math.max(i,n.distanceToSquared(Ve))}this.boundingSphere.radius=Math.sqrt(i),isNaN(this.boundingSphere.radius)&&console.error('THREE.BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let t=this.index,e=this.attributes;if(t===null||e.position===void 0||e.normal===void 0||e.uv===void 0){console.error("THREE.BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=e.position,i=e.normal,r=e.uv;this.hasAttribute("tangent")===!1&&this.setAttribute("tangent",new Ue(new Float32Array(4*n.count),4));let o=this.getAttribute("tangent"),a=[],l=[];for(let F=0;F<n.count;F++)a[F]=new B,l[F]=new B;let c=new B,h=new B,u=new B,d=new pt,f=new pt,v=new pt,y=new B,g=new B;function m(F,T,b){c.fromBufferAttribute(n,F),h.fromBufferAttribute(n,T),u.fromBufferAttribute(n,b),d.fromBufferAttribute(r,F),f.fromBufferAttribute(r,T),v.fromBufferAttribute(r,b),h.sub(c),u.sub(c),f.sub(d),v.sub(d);let N=1/(f.x*v.y-v.x*f.y);isFinite(N)&&(y.copy(h).multiplyScalar(v.y).addScaledVector(u,-f.y).multiplyScalar(N),g.copy(u).multiplyScalar(f.x).addScaledVector(h,-v.x).multiplyScalar(N),a[F].add(y),a[T].add(y),a[b].add(y),l[F].add(g),l[T].add(g),l[b].add(g))}let S=this.groups;S.length===0&&(S=[{start:0,count:t.count}]);for(let F=0,T=S.length;F<T;++F){let b=S[F],N=b.start,k=b.count;for(let Y=N,$=N+k;Y<$;Y+=3)m(t.getX(Y+0),t.getX(Y+1),t.getX(Y+2))}let E=new B,_=new B,R=new B,C=new B;function D(F){R.fromBufferAttribute(i,F),C.copy(R);let T=a[F];E.copy(T),E.sub(R.multiplyScalar(R.dot(T))).normalize(),_.crossVectors(C,T);let N=_.dot(l[F])<0?-1:1;o.setXYZW(F,E.x,E.y,E.z,N)}for(let F=0,T=S.length;F<T;++F){let b=S[F],N=b.start,k=b.count;for(let Y=N,$=N+k;Y<$;Y+=3)D(t.getX(Y+0)),D(t.getX(Y+1)),D(t.getX(Y+2))}}computeVertexNormals(){let t=this.index,e=this.getAttribute("position");if(e!==void 0){let n=this.getAttribute("normal");if(n===void 0)n=new Ue(new Float32Array(e.count*3),3),this.setAttribute("normal",n);else for(let d=0,f=n.count;d<f;d++)n.setXYZ(d,0,0,0);let i=new B,r=new B,o=new B,a=new B,l=new B,c=new B,h=new B,u=new B;if(t)for(let d=0,f=t.count;d<f;d+=3){let v=t.getX(d+0),y=t.getX(d+1),g=t.getX(d+2);i.fromBufferAttribute(e,v),r.fromBufferAttribute(e,y),o.fromBufferAttribute(e,g),h.subVectors(o,r),u.subVectors(i,r),h.cross(u),a.fromBufferAttribute(n,v),l.fromBufferAttribute(n,y),c.fromBufferAttribute(n,g),a.add(h),l.add(h),c.add(h),n.setXYZ(v,a.x,a.y,a.z),n.setXYZ(y,l.x,l.y,l.z),n.setXYZ(g,c.x,c.y,c.z)}else for(let d=0,f=e.count;d<f;d+=3)i.fromBufferAttribute(e,d+0),r.fromBufferAttribute(e,d+1),o.fromBufferAttribute(e,d+2),h.subVectors(o,r),u.subVectors(i,r),h.cross(u),n.setXYZ(d+0,h.x,h.y,h.z),n.setXYZ(d+1,h.x,h.y,h.z),n.setXYZ(d+2,h.x,h.y,h.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let t=this.attributes.normal;for(let e=0,n=t.count;e<n;e++)Ve.fromBufferAttribute(t,e),Ve.normalize(),t.setXYZ(e,Ve.x,Ve.y,Ve.z)}toNonIndexed(){function t(a,l){let c=a.array,h=a.itemSize,u=a.normalized,d=new c.constructor(l.length*h),f=0,v=0;for(let y=0,g=l.length;y<g;y++){a.isInterleavedBufferAttribute?f=l[y]*a.data.stride+a.offset:f=l[y]*h;for(let m=0;m<h;m++)d[v++]=c[f++]}return new Ue(d,h,u)}if(this.index===null)return console.warn("THREE.BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let e=new s,n=this.index.array,i=this.attributes;for(let a in i){let l=i[a],c=t(l,n);e.setAttribute(a,c)}let r=this.morphAttributes;for(let a in r){let l=[],c=r[a];for(let h=0,u=c.length;h<u;h++){let d=c[h],f=t(d,n);l.push(f)}e.morphAttributes[a]=l}e.morphTargetsRelative=this.morphTargetsRelative;let o=this.groups;for(let a=0,l=o.length;a<l;a++){let c=o[a];e.addGroup(c.start,c.count,c.materialIndex)}return e}toJSON(){let t={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(t.uuid=this.uuid,t.type=this.type,this.name!==""&&(t.name=this.name),Object.keys(this.userData).length>0&&(t.userData=this.userData),this.parameters!==void 0){let l=this.parameters;for(let c in l)l[c]!==void 0&&(t[c]=l[c]);return t}t.data={attributes:{}};let e=this.index;e!==null&&(t.data.index={type:e.array.constructor.name,array:Array.prototype.slice.call(e.array)});let n=this.attributes;for(let l in n){let c=n[l];t.data.attributes[l]=c.toJSON(t.data)}let i={},r=!1;for(let l in this.morphAttributes){let c=this.morphAttributes[l],h=[];for(let u=0,d=c.length;u<d;u++){let f=c[u];h.push(f.toJSON(t.data))}h.length>0&&(i[l]=h,r=!0)}r&&(t.data.morphAttributes=i,t.data.morphTargetsRelative=this.morphTargetsRelative);let o=this.groups;o.length>0&&(t.data.groups=JSON.parse(JSON.stringify(o)));let a=this.boundingSphere;return a!==null&&(t.data.boundingSphere=a.toJSON()),t}clone(){return new this.constructor().copy(this)}copy(t){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let e={};this.name=t.name;let n=t.index;n!==null&&this.setIndex(n.clone());let i=t.attributes;for(let c in i){let h=i[c];this.setAttribute(c,h.clone(e))}let r=t.morphAttributes;for(let c in r){let h=[],u=r[c];for(let d=0,f=u.length;d<f;d++)h.push(u[d].clone(e));this.morphAttributes[c]=h}this.morphTargetsRelative=t.morphTargetsRelative;let o=t.groups;for(let c=0,h=o.length;c<h;c++){let u=o[c];this.addGroup(u.start,u.count,u.materialIndex)}let a=t.boundingBox;a!==null&&(this.boundingBox=a.clone());let l=t.boundingSphere;return l!==null&&(this.boundingSphere=l.clone()),this.drawRange.start=t.drawRange.start,this.drawRange.count=t.drawRange.count,this.userData=t.userData,this}dispose(){this.dispatchEvent({type:"dispose"})}},Rh=new ge,qi=new wr,ko=new _i,Ch=new B,Ho=new B,Vo=new B,Go=new B,hc=new B,Wo=new B,Ih=new B,Xo=new B,At=class extends $e{constructor(t=new Ae,e=new Xe){super(),this.isMesh=!0,this.type="Mesh",this.geometry=t,this.material=e,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),t.morphTargetInfluences!==void 0&&(this.morphTargetInfluences=t.morphTargetInfluences.slice()),t.morphTargetDictionary!==void 0&&(this.morphTargetDictionary=Object.assign({},t.morphTargetDictionary)),this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let i=e[n[0]];if(i!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,o=i.length;r<o;r++){let a=i[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[a]=r}}}}getVertexPosition(t,e){let n=this.geometry,i=n.attributes.position,r=n.morphAttributes.position,o=n.morphTargetsRelative;e.fromBufferAttribute(i,t);let a=this.morphTargetInfluences;if(r&&a){Wo.set(0,0,0);for(let l=0,c=r.length;l<c;l++){let h=a[l],u=r[l];h!==0&&(hc.fromBufferAttribute(u,t),o?Wo.addScaledVector(hc,h):Wo.addScaledVector(hc.sub(e),h))}e.add(Wo)}return e}raycast(t,e){let n=this.geometry,i=this.material,r=this.matrixWorld;i!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),ko.copy(n.boundingSphere),ko.applyMatrix4(r),qi.copy(t.ray).recast(t.near),!(ko.containsPoint(qi.origin)===!1&&(qi.intersectSphere(ko,Ch)===null||qi.origin.distanceToSquared(Ch)>(t.far-t.near)**2))&&(Rh.copy(r).invert(),qi.copy(t.ray).applyMatrix4(Rh),!(n.boundingBox!==null&&qi.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(t,e,qi)))}_computeIntersections(t,e,n){let i,r=this.geometry,o=this.material,a=r.index,l=r.attributes.position,c=r.attributes.uv,h=r.attributes.uv1,u=r.attributes.normal,d=r.groups,f=r.drawRange;if(a!==null)if(Array.isArray(o))for(let v=0,y=d.length;v<y;v++){let g=d[v],m=o[g.materialIndex],S=Math.max(g.start,f.start),E=Math.min(a.count,Math.min(g.start+g.count,f.start+f.count));for(let _=S,R=E;_<R;_+=3){let C=a.getX(_),D=a.getX(_+1),F=a.getX(_+2);i=qo(this,m,t,n,c,h,u,C,D,F),i&&(i.faceIndex=Math.floor(_/3),i.face.materialIndex=g.materialIndex,e.push(i))}}else{let v=Math.max(0,f.start),y=Math.min(a.count,f.start+f.count);for(let g=v,m=y;g<m;g+=3){let S=a.getX(g),E=a.getX(g+1),_=a.getX(g+2);i=qo(this,o,t,n,c,h,u,S,E,_),i&&(i.faceIndex=Math.floor(g/3),e.push(i))}}else if(l!==void 0)if(Array.isArray(o))for(let v=0,y=d.length;v<y;v++){let g=d[v],m=o[g.materialIndex],S=Math.max(g.start,f.start),E=Math.min(l.count,Math.min(g.start+g.count,f.start+f.count));for(let _=S,R=E;_<R;_+=3){let C=_,D=_+1,F=_+2;i=qo(this,m,t,n,c,h,u,C,D,F),i&&(i.faceIndex=Math.floor(_/3),i.face.materialIndex=g.materialIndex,e.push(i))}}else{let v=Math.max(0,f.start),y=Math.min(l.count,f.start+f.count);for(let g=v,m=y;g<m;g+=3){let S=g,E=g+1,_=g+2;i=qo(this,o,t,n,c,h,u,S,E,_),i&&(i.faceIndex=Math.floor(g/3),e.push(i))}}}};function qf(s,t,e,n,i,r,o,a){let l;if(t.side===Je?l=n.intersectTriangle(o,r,i,!0,a):l=n.intersectTriangle(i,r,o,t.side===vi,a),l===null)return null;Xo.copy(a),Xo.applyMatrix4(s.matrixWorld);let c=e.ray.origin.distanceTo(Xo);return c<e.near||c>e.far?null:{distance:c,point:Xo.clone(),object:s}}function qo(s,t,e,n,i,r,o,a,l,c){s.getVertexPosition(a,Ho),s.getVertexPosition(l,Vo),s.getVertexPosition(c,Go);let h=qf(s,t,e,n,Ho,Vo,Go,Ih);if(h){let u=new B;Oi.getBarycoord(Ih,Ho,Vo,Go,u),i&&(h.uv=Oi.getInterpolatedAttribute(i,a,l,c,u,new pt)),r&&(h.uv1=Oi.getInterpolatedAttribute(r,a,l,c,u,new pt)),o&&(h.normal=Oi.getInterpolatedAttribute(o,a,l,c,u,new B),h.normal.dot(n.direction)>0&&h.normal.multiplyScalar(-1));let d={a,b:l,c,normal:new B,materialIndex:0};Oi.getNormal(Ho,Vo,Go,d.normal),h.face=d,h.barycoord=u}return h}var Re=class s extends Ae{constructor(t=1,e=1,n=1,i=1,r=1,o=1){super(),this.type="BoxGeometry",this.parameters={width:t,height:e,depth:n,widthSegments:i,heightSegments:r,depthSegments:o};let a=this;i=Math.floor(i),r=Math.floor(r),o=Math.floor(o);let l=[],c=[],h=[],u=[],d=0,f=0;v("z","y","x",-1,-1,n,e,t,o,r,0),v("z","y","x",1,-1,n,e,-t,o,r,1),v("x","z","y",1,1,t,n,e,i,o,2),v("x","z","y",1,-1,t,n,-e,i,o,3),v("x","y","z",1,-1,t,e,n,i,r,4),v("x","y","z",-1,-1,t,e,-n,i,r,5),this.setIndex(l),this.setAttribute("position",new pe(c,3)),this.setAttribute("normal",new pe(h,3)),this.setAttribute("uv",new pe(u,2));function v(y,g,m,S,E,_,R,C,D,F,T){let b=_/D,N=R/F,k=_/2,Y=R/2,$=C/2,Q=D+1,Z=F+1,st=0,W=0,dt=new B;for(let _t=0;_t<Z;_t++){let Dt=_t*N-Y;for(let kt=0;kt<Q;kt++){let ht=kt*b-k;dt[y]=ht*S,dt[g]=Dt*E,dt[m]=$,c.push(dt.x,dt.y,dt.z),dt[y]=0,dt[g]=0,dt[m]=C>0?1:-1,h.push(dt.x,dt.y,dt.z),u.push(kt/D),u.push(1-_t/F),st+=1}}for(let _t=0;_t<F;_t++)for(let Dt=0;Dt<D;Dt++){let kt=d+Dt+Q*_t,ht=d+Dt+Q*(_t+1),Ft=d+(Dt+1)+Q*(_t+1),zt=d+(Dt+1)+Q*_t;l.push(kt,ht,zt),l.push(ht,Ft,zt),W+=6}a.addGroup(f,W,T),f+=W,d+=st}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.width,t.height,t.depth,t.widthSegments,t.heightSegments,t.depthSegments)}};function os(s){let t={};for(let e in s){t[e]={};for(let n in s[e]){let i=s[e][n];i&&(i.isColor||i.isMatrix3||i.isMatrix4||i.isVector2||i.isVector3||i.isVector4||i.isTexture||i.isQuaternion)?i.isRenderTargetTexture?(console.warn("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),t[e][n]=null):t[e][n]=i.clone():Array.isArray(i)?t[e][n]=i.slice():t[e][n]=i}}return t}function en(s){let t={};for(let e=0;e<s.length;e++){let n=os(s[e]);for(let i in n)t[i]=n[i]}return t}function Yf(s){let t=[];for(let e=0;e<s.length;e++)t.push(s[e].clone());return t}function Wc(s){let t=s.getRenderTarget();return t===null?s.outputColorSpace:t.isXRRenderTarget===!0?t.texture.colorSpace:de.workingColorSpace}var Lu={clone:os,merge:en},Zf=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,$f=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,we=class extends yi{constructor(t){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=Zf,this.fragmentShader=$f,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,t!==void 0&&this.setValues(t)}copy(t){return super.copy(t),this.fragmentShader=t.fragmentShader,this.vertexShader=t.vertexShader,this.uniforms=os(t.uniforms),this.uniformsGroups=Yf(t.uniformsGroups),this.defines=Object.assign({},t.defines),this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.fog=t.fog,this.lights=t.lights,this.clipping=t.clipping,this.extensions=Object.assign({},t.extensions),this.glslVersion=t.glslVersion,this}toJSON(t){let e=super.toJSON(t);e.glslVersion=this.glslVersion,e.uniforms={};for(let i in this.uniforms){let o=this.uniforms[i].value;o&&o.isTexture?e.uniforms[i]={type:"t",value:o.toJSON(t).uuid}:o&&o.isColor?e.uniforms[i]={type:"c",value:o.getHex()}:o&&o.isVector2?e.uniforms[i]={type:"v2",value:o.toArray()}:o&&o.isVector3?e.uniforms[i]={type:"v3",value:o.toArray()}:o&&o.isVector4?e.uniforms[i]={type:"v4",value:o.toArray()}:o&&o.isMatrix3?e.uniforms[i]={type:"m3",value:o.toArray()}:o&&o.isMatrix4?e.uniforms[i]={type:"m4",value:o.toArray()}:e.uniforms[i]={value:o}}Object.keys(this.defines).length>0&&(e.defines=this.defines),e.vertexShader=this.vertexShader,e.fragmentShader=this.fragmentShader,e.lights=this.lights,e.clipping=this.clipping;let n={};for(let i in this.extensions)this.extensions[i]===!0&&(n[i]=!0);return Object.keys(n).length>0&&(e.extensions=n),e}},Ki=class extends $e{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new ge,this.projectionMatrix=new ge,this.projectionMatrixInverse=new ge,this.coordinateSystem=Fn,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(t,e){return super.copy(t,e),this.matrixWorldInverse.copy(t.matrixWorldInverse),this.projectionMatrix.copy(t.projectionMatrix),this.projectionMatrixInverse.copy(t.projectionMatrixInverse),this.coordinateSystem=t.coordinateSystem,this}getWorldDirection(t){return super.getWorldDirection(t).negate()}updateMatrixWorld(t){super.updateMatrixWorld(t),this.matrixWorldInverse.copy(this.matrixWorld).invert()}updateWorldMatrix(t,e){super.updateWorldMatrix(t,e),this.matrixWorldInverse.copy(this.matrixWorld).invert()}clone(){return new this.constructor().copy(this)}},Fi=new B,Ph=new pt,Dh=new pt,Ge=class extends Ki{constructor(t=50,e=1,n=.1,i=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=t,this.zoom=1,this.near=n,this.far=i,this.focus=10,this.aspect=e,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.fov=t.fov,this.zoom=t.zoom,this.near=t.near,this.far=t.far,this.focus=t.focus,this.aspect=t.aspect,this.view=t.view===null?null:Object.assign({},t.view),this.filmGauge=t.filmGauge,this.filmOffset=t.filmOffset,this}setFocalLength(t){let e=.5*this.getFilmHeight()/t;this.fov=Sr*2*Math.atan(e),this.updateProjectionMatrix()}getFocalLength(){let t=Math.tan(Gl*.5*this.fov);return .5*this.getFilmHeight()/t}getEffectiveFOV(){return Sr*2*Math.atan(Math.tan(Gl*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(t,e,n){Fi.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),e.set(Fi.x,Fi.y).multiplyScalar(-t/Fi.z),Fi.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set(Fi.x,Fi.y).multiplyScalar(-t/Fi.z)}getViewSize(t,e){return this.getViewBounds(t,Ph,Dh),e.subVectors(Dh,Ph)}setViewOffset(t,e,n,i,r,o){this.aspect=t/e,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=i,this.view.width=r,this.view.height=o,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=this.near,e=t*Math.tan(Gl*.5*this.fov)/this.zoom,n=2*e,i=this.aspect*n,r=-.5*i,o=this.view;if(this.view!==null&&this.view.enabled){let l=o.fullWidth,c=o.fullHeight;r+=o.offsetX*i/l,e-=o.offsetY*n/c,i*=o.width/l,n*=o.height/c}let a=this.filmOffset;a!==0&&(r+=t*a/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+i,e,e-n,t,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.fov=this.fov,e.object.zoom=this.zoom,e.object.near=this.near,e.object.far=this.far,e.object.focus=this.focus,e.object.aspect=this.aspect,this.view!==null&&(e.object.view=Object.assign({},this.view)),e.object.filmGauge=this.filmGauge,e.object.filmOffset=this.filmOffset,e}},ws=-90,bs=1,ca=class extends $e{constructor(t,e,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let i=new Ge(ws,bs,t,e);i.layers=this.layers,this.add(i);let r=new Ge(ws,bs,t,e);r.layers=this.layers,this.add(r);let o=new Ge(ws,bs,t,e);o.layers=this.layers,this.add(o);let a=new Ge(ws,bs,t,e);a.layers=this.layers,this.add(a);let l=new Ge(ws,bs,t,e);l.layers=this.layers,this.add(l);let c=new Ge(ws,bs,t,e);c.layers=this.layers,this.add(c)}updateCoordinateSystem(){let t=this.coordinateSystem,e=this.children.concat(),[n,i,r,o,a,l]=e;for(let c of e)this.remove(c);if(t===Fn)n.up.set(0,1,0),n.lookAt(1,0,0),i.up.set(0,1,0),i.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),o.up.set(0,0,1),o.lookAt(0,-1,0),a.up.set(0,1,0),a.lookAt(0,0,1),l.up.set(0,1,0),l.lookAt(0,0,-1);else if(t===Mr)n.up.set(0,-1,0),n.lookAt(-1,0,0),i.up.set(0,-1,0),i.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),o.up.set(0,0,-1),o.lookAt(0,-1,0),a.up.set(0,-1,0),a.lookAt(0,0,1),l.up.set(0,-1,0),l.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+t);for(let c of e)this.add(c),c.updateMatrixWorld()}update(t,e){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:i}=this;this.coordinateSystem!==t.coordinateSystem&&(this.coordinateSystem=t.coordinateSystem,this.updateCoordinateSystem());let[r,o,a,l,c,h]=this.children,u=t.getRenderTarget(),d=t.getActiveCubeFace(),f=t.getActiveMipmapLevel(),v=t.xr.enabled;t.xr.enabled=!1;let y=n.texture.generateMipmaps;n.texture.generateMipmaps=!1,t.setRenderTarget(n,0,i),t.render(e,r),t.setRenderTarget(n,1,i),t.render(e,o),t.setRenderTarget(n,2,i),t.render(e,a),t.setRenderTarget(n,3,i),t.render(e,l),t.setRenderTarget(n,4,i),t.render(e,c),n.texture.generateMipmaps=y,t.setRenderTarget(n,5,i),t.render(e,h),t.setRenderTarget(u,d,f),t.xr.enabled=v,n.texture.needsPMREMUpdate=!0}},Rr=class extends Ne{constructor(t=[],e=ss,n,i,r,o,a,l,c,h){super(t,e,n,i,r,o,a,l,c,h),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(t){this.image=t}},ha=class extends We{constructor(t=1,e={}){super(t,t,e),this.isWebGLCubeRenderTarget=!0;let n={width:t,height:t,depth:1},i=[n,n,n,n,n,n];this.texture=new Rr(i),this._setTextureOptions(e),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(t,e){this.texture.type=e.type,this.texture.colorSpace=e.colorSpace,this.texture.generateMipmaps=e.generateMipmaps,this.texture.minFilter=e.minFilter,this.texture.magFilter=e.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},i=new Re(5,5,5),r=new we({name:"CubemapFromEquirect",uniforms:os(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:Je,blending:wi});r.uniforms.tEquirect.value=e;let o=new At(i,r),a=e.minFilter;return e.minFilter===Hn&&(e.minFilter=Le),new ca(1,10,this).update(t,o),e.minFilter=a,o.geometry.dispose(),o.material.dispose(),this}clear(t,e=!0,n=!0,i=!0){let r=t.getRenderTarget();for(let o=0;o<6;o++)t.setRenderTarget(this,o),t.clear(e,n,i);t.setRenderTarget(r)}},Ye=class extends $e{constructor(){super(),this.isGroup=!0,this.type="Group"}},Jf={type:"move"},Ns=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new Ye,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new Ye,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new B,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new B),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new Ye,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new B,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new B),this._grip}dispatchEvent(t){return this._targetRay!==null&&this._targetRay.dispatchEvent(t),this._grip!==null&&this._grip.dispatchEvent(t),this._hand!==null&&this._hand.dispatchEvent(t),this}connect(t){if(t&&t.hand){let e=this._hand;if(e)for(let n of t.hand.values())this._getHandJoint(e,n)}return this.dispatchEvent({type:"connected",data:t}),this}disconnect(t){return this.dispatchEvent({type:"disconnected",data:t}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(t,e,n){let i=null,r=null,o=null,a=this._targetRay,l=this._grip,c=this._hand;if(t&&e.session.visibilityState!=="visible-blurred"){if(c&&t.hand){o=!0;for(let y of t.hand.values()){let g=e.getJointPose(y,n),m=this._getHandJoint(c,y);g!==null&&(m.matrix.fromArray(g.transform.matrix),m.matrix.decompose(m.position,m.rotation,m.scale),m.matrixWorldNeedsUpdate=!0,m.jointRadius=g.radius),m.visible=g!==null}let h=c.joints["index-finger-tip"],u=c.joints["thumb-tip"],d=h.position.distanceTo(u.position),f=.02,v=.005;c.inputState.pinching&&d>f+v?(c.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:t.handedness,target:this})):!c.inputState.pinching&&d<=f-v&&(c.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:t.handedness,target:this}))}else l!==null&&t.gripSpace&&(r=e.getPose(t.gripSpace,n),r!==null&&(l.matrix.fromArray(r.transform.matrix),l.matrix.decompose(l.position,l.rotation,l.scale),l.matrixWorldNeedsUpdate=!0,r.linearVelocity?(l.hasLinearVelocity=!0,l.linearVelocity.copy(r.linearVelocity)):l.hasLinearVelocity=!1,r.angularVelocity?(l.hasAngularVelocity=!0,l.angularVelocity.copy(r.angularVelocity)):l.hasAngularVelocity=!1));a!==null&&(i=e.getPose(t.targetRaySpace,n),i===null&&r!==null&&(i=r),i!==null&&(a.matrix.fromArray(i.transform.matrix),a.matrix.decompose(a.position,a.rotation,a.scale),a.matrixWorldNeedsUpdate=!0,i.linearVelocity?(a.hasLinearVelocity=!0,a.linearVelocity.copy(i.linearVelocity)):a.hasLinearVelocity=!1,i.angularVelocity?(a.hasAngularVelocity=!0,a.angularVelocity.copy(i.angularVelocity)):a.hasAngularVelocity=!1,this.dispatchEvent(Jf)))}return a!==null&&(a.visible=i!==null),l!==null&&(l.visible=r!==null),c!==null&&(c.visible=o!==null),this}_getHandJoint(t,e){if(t.joints[e.jointName]===void 0){let n=new Ye;n.matrixAutoUpdate=!1,n.visible=!1,t.joints[e.jointName]=n,t.add(n)}return t.joints[e.jointName]}},Cr=class s{constructor(t,e=25e-5){this.isFogExp2=!0,this.name="",this.color=new Bt(t),this.density=e}clone(){return new s(this.color,this.density)}toJSON(){return{type:"FogExp2",name:this.name,color:this.color.getHex(),density:this.density}}},Ir=class s{constructor(t,e=1,n=1e3){this.isFog=!0,this.name="",this.color=new Bt(t),this.near=e,this.far=n}clone(){return new s(this.color,this.near,this.far)}toJSON(){return{type:"Fog",name:this.name,color:this.color.getHex(),near:this.near,far:this.far}}},rn=class extends $e{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new Bn,this.environmentIntensity=1,this.environmentRotation=new Bn,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(t,e){return super.copy(t,e),t.background!==null&&(this.background=t.background.clone()),t.environment!==null&&(this.environment=t.environment.clone()),t.fog!==null&&(this.fog=t.fog.clone()),this.backgroundBlurriness=t.backgroundBlurriness,this.backgroundIntensity=t.backgroundIntensity,this.backgroundRotation.copy(t.backgroundRotation),this.environmentIntensity=t.environmentIntensity,this.environmentRotation.copy(t.environmentRotation),t.overrideMaterial!==null&&(this.overrideMaterial=t.overrideMaterial.clone()),this.matrixAutoUpdate=t.matrixAutoUpdate,this}toJSON(t){let e=super.toJSON(t);return this.fog!==null&&(e.object.fog=this.fog.toJSON()),this.backgroundBlurriness>0&&(e.object.backgroundBlurriness=this.backgroundBlurriness),this.backgroundIntensity!==1&&(e.object.backgroundIntensity=this.backgroundIntensity),e.object.backgroundRotation=this.backgroundRotation.toArray(),this.environmentIntensity!==1&&(e.object.environmentIntensity=this.environmentIntensity),e.object.environmentRotation=this.environmentRotation.toArray(),e}};var Pr=class extends Ne{constructor(t=null,e=1,n=1,i,r,o,a,l,c=dn,h=dn,u,d){super(null,o,a,l,c,h,i,r,u,d),this.isDataTexture=!0,this.image={data:t,width:e,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var Mi=class extends Ue{constructor(t,e,n,i=1){super(t,e,n),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=i}copy(t){return super.copy(t),this.meshPerAttribute=t.meshPerAttribute,this}toJSON(){let t=super.toJSON();return t.meshPerAttribute=this.meshPerAttribute,t.isInstancedBufferAttribute=!0,t}},Ts=new ge,Lh=new ge,Yo=[],Uh=new Qn,Kf=new ge,dr=new At,pr=new _i,zn=class extends At{constructor(t,e,n){super(t,e),this.isInstancedMesh=!0,this.instanceMatrix=new Mi(new Float32Array(n*16),16),this.instanceColor=null,this.morphTexture=null,this.count=n,this.boundingBox=null,this.boundingSphere=null;for(let i=0;i<n;i++)this.setMatrixAt(i,Kf)}computeBoundingBox(){let t=this.geometry,e=this.count;this.boundingBox===null&&(this.boundingBox=new Qn),t.boundingBox===null&&t.computeBoundingBox(),this.boundingBox.makeEmpty();for(let n=0;n<e;n++)this.getMatrixAt(n,Ts),Uh.copy(t.boundingBox).applyMatrix4(Ts),this.boundingBox.union(Uh)}computeBoundingSphere(){let t=this.geometry,e=this.count;this.boundingSphere===null&&(this.boundingSphere=new _i),t.boundingSphere===null&&t.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let n=0;n<e;n++)this.getMatrixAt(n,Ts),pr.copy(t.boundingSphere).applyMatrix4(Ts),this.boundingSphere.union(pr)}copy(t,e){return super.copy(t,e),this.instanceMatrix.copy(t.instanceMatrix),t.morphTexture!==null&&(this.morphTexture=t.morphTexture.clone()),t.instanceColor!==null&&(this.instanceColor=t.instanceColor.clone()),this.count=t.count,t.boundingBox!==null&&(this.boundingBox=t.boundingBox.clone()),t.boundingSphere!==null&&(this.boundingSphere=t.boundingSphere.clone()),this}getColorAt(t,e){e.fromArray(this.instanceColor.array,t*3)}getMatrixAt(t,e){e.fromArray(this.instanceMatrix.array,t*16)}getMorphAt(t,e){let n=e.morphTargetInfluences,i=this.morphTexture.source.data.data,r=n.length+1,o=t*r+1;for(let a=0;a<n.length;a++)n[a]=i[o+a]}raycast(t,e){let n=this.matrixWorld,i=this.count;if(dr.geometry=this.geometry,dr.material=this.material,dr.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),pr.copy(this.boundingSphere),pr.applyMatrix4(n),t.ray.intersectsSphere(pr)!==!1))for(let r=0;r<i;r++){this.getMatrixAt(r,Ts),Lh.multiplyMatrices(n,Ts),dr.matrixWorld=Lh,dr.raycast(t,Yo);for(let o=0,a=Yo.length;o<a;o++){let l=Yo[o];l.instanceId=r,l.object=this,e.push(l)}Yo.length=0}}setColorAt(t,e){this.instanceColor===null&&(this.instanceColor=new Mi(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),e.toArray(this.instanceColor.array,t*3)}setMatrixAt(t,e){e.toArray(this.instanceMatrix.array,t*16)}setMorphAt(t,e){let n=e.morphTargetInfluences,i=n.length+1;this.morphTexture===null&&(this.morphTexture=new Pr(new Float32Array(i*this.count),i,this.count,bi,ln));let r=this.morphTexture.source.data.data,o=0;for(let c=0;c<n.length;c++)o+=n[c];let a=this.geometry.morphTargetsRelative?1:1-o,l=i*t;r[l]=a,r.set(n,l+1)}updateMorphTargets(){}dispose(){this.dispatchEvent({type:"dispose"}),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null)}},uc=new B,Qf=new B,jf=new ae,$n=class{constructor(t=new B(1,0,0),e=0){this.isPlane=!0,this.normal=t,this.constant=e}set(t,e){return this.normal.copy(t),this.constant=e,this}setComponents(t,e,n,i){return this.normal.set(t,e,n),this.constant=i,this}setFromNormalAndCoplanarPoint(t,e){return this.normal.copy(t),this.constant=-e.dot(this.normal),this}setFromCoplanarPoints(t,e,n){let i=uc.subVectors(n,e).cross(Qf.subVectors(t,e)).normalize();return this.setFromNormalAndCoplanarPoint(i,t),this}copy(t){return this.normal.copy(t.normal),this.constant=t.constant,this}normalize(){let t=1/this.normal.length();return this.normal.multiplyScalar(t),this.constant*=t,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(t){return this.normal.dot(t)+this.constant}distanceToSphere(t){return this.distanceToPoint(t.center)-t.radius}projectPoint(t,e){return e.copy(t).addScaledVector(this.normal,-this.distanceToPoint(t))}intersectLine(t,e){let n=t.delta(uc),i=this.normal.dot(n);if(i===0)return this.distanceToPoint(t.start)===0?e.copy(t.start):null;let r=-(t.start.dot(this.normal)+this.constant)/i;return r<0||r>1?null:e.copy(t.start).addScaledVector(n,r)}intersectsLine(t){let e=this.distanceToPoint(t.start),n=this.distanceToPoint(t.end);return e<0&&n>0||n<0&&e>0}intersectsBox(t){return t.intersectsPlane(this)}intersectsSphere(t){return t.intersectsPlane(this)}coplanarPoint(t){return t.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(t,e){let n=e||jf.getNormalMatrix(t),i=this.coplanarPoint(uc).applyMatrix4(t),r=this.normal.applyMatrix3(n).normalize();return this.constant=-i.dot(r),this}translate(t){return this.constant-=t.dot(this.normal),this}equals(t){return t.normal.equals(this.normal)&&t.constant===this.constant}clone(){return new this.constructor().copy(this)}},Yi=new _i,td=new pt(.5,.5),Zo=new B,Fs=class{constructor(t=new $n,e=new $n,n=new $n,i=new $n,r=new $n,o=new $n){this.planes=[t,e,n,i,r,o]}set(t,e,n,i,r,o){let a=this.planes;return a[0].copy(t),a[1].copy(e),a[2].copy(n),a[3].copy(i),a[4].copy(r),a[5].copy(o),this}copy(t){let e=this.planes;for(let n=0;n<6;n++)e[n].copy(t.planes[n]);return this}setFromProjectionMatrix(t,e=Fn,n=!1){let i=this.planes,r=t.elements,o=r[0],a=r[1],l=r[2],c=r[3],h=r[4],u=r[5],d=r[6],f=r[7],v=r[8],y=r[9],g=r[10],m=r[11],S=r[12],E=r[13],_=r[14],R=r[15];if(i[0].setComponents(c-o,f-h,m-v,R-S).normalize(),i[1].setComponents(c+o,f+h,m+v,R+S).normalize(),i[2].setComponents(c+a,f+u,m+y,R+E).normalize(),i[3].setComponents(c-a,f-u,m-y,R-E).normalize(),n)i[4].setComponents(l,d,g,_).normalize(),i[5].setComponents(c-l,f-d,m-g,R-_).normalize();else if(i[4].setComponents(c-l,f-d,m-g,R-_).normalize(),e===Fn)i[5].setComponents(c+l,f+d,m+g,R+_).normalize();else if(e===Mr)i[5].setComponents(l,d,g,_).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+e);return this}intersectsObject(t){if(t.boundingSphere!==void 0)t.boundingSphere===null&&t.computeBoundingSphere(),Yi.copy(t.boundingSphere).applyMatrix4(t.matrixWorld);else{let e=t.geometry;e.boundingSphere===null&&e.computeBoundingSphere(),Yi.copy(e.boundingSphere).applyMatrix4(t.matrixWorld)}return this.intersectsSphere(Yi)}intersectsSprite(t){Yi.center.set(0,0,0);let e=td.distanceTo(t.center);return Yi.radius=.7071067811865476+e,Yi.applyMatrix4(t.matrixWorld),this.intersectsSphere(Yi)}intersectsSphere(t){let e=this.planes,n=t.center,i=-t.radius;for(let r=0;r<6;r++)if(e[r].distanceToPoint(n)<i)return!1;return!0}intersectsBox(t){let e=this.planes;for(let n=0;n<6;n++){let i=e[n];if(Zo.x=i.normal.x>0?t.max.x:t.min.x,Zo.y=i.normal.y>0?t.max.y:t.min.y,Zo.z=i.normal.z>0?t.max.z:t.min.z,i.distanceToPoint(Zo)<0)return!1}return!0}containsPoint(t){let e=this.planes;for(let n=0;n<6;n++)if(e[n].distanceToPoint(t)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}};var ua=class extends yi{constructor(t){super(),this.isPointsMaterial=!0,this.type="PointsMaterial",this.color=new Bt(16777215),this.map=null,this.alphaMap=null,this.size=1,this.sizeAttenuation=!0,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.alphaMap=t.alphaMap,this.size=t.size,this.sizeAttenuation=t.sizeAttenuation,this.fog=t.fog,this}},Nh=new ge,Sc=new wr,$o=new _i,Jo=new B,Dr=class extends $e{constructor(t=new Ae,e=new ua){super(),this.isPoints=!0,this.type="Points",this.geometry=t,this.material=e,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this}raycast(t,e){let n=this.geometry,i=this.matrixWorld,r=t.params.Points.threshold,o=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),$o.copy(n.boundingSphere),$o.applyMatrix4(i),$o.radius+=r,t.ray.intersectsSphere($o)===!1)return;Nh.copy(i).invert(),Sc.copy(t.ray).applyMatrix4(Nh);let a=r/((this.scale.x+this.scale.y+this.scale.z)/3),l=a*a,c=n.index,u=n.attributes.position;if(c!==null){let d=Math.max(0,o.start),f=Math.min(c.count,o.start+o.count);for(let v=d,y=f;v<y;v++){let g=c.getX(v);Jo.fromBufferAttribute(u,g),Fh(Jo,g,l,i,t,e,this)}}else{let d=Math.max(0,o.start),f=Math.min(u.count,o.start+o.count);for(let v=d,y=f;v<y;v++)Jo.fromBufferAttribute(u,v),Fh(Jo,v,l,i,t,e,this)}}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let i=e[n[0]];if(i!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,o=i.length;r<o;r++){let a=i[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[a]=r}}}}};function Fh(s,t,e,n,i,r,o){let a=Sc.distanceSqToPoint(s);if(a<e){let l=new B;Sc.closestPointToPoint(s,l),l.applyMatrix4(n);let c=i.ray.origin.distanceTo(l);if(c<i.near||c>i.far)return;r.push({distance:c,distanceToRay:Math.sqrt(a),point:l,index:t,face:null,faceIndex:null,barycoord:null,object:o})}}var Os=class extends Ne{constructor(t,e,n,i,r,o,a,l,c){super(t,e,n,i,r,o,a,l,c),this.isCanvasTexture=!0,this.needsUpdate=!0}},Qi=class extends Ne{constructor(t,e,n=ti,i,r,o,a=dn,l=dn,c,h=Is,u=1){if(h!==Is&&h!==qs)throw new Error("DepthTexture format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let d={width:t,height:e,depth:u};super(d,i,r,o,a,l,h,n,c),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(t){return super.copy(t),this.source=new Ls(Object.assign({},t.image)),this.compareFunction=t.compareFunction,this}toJSON(t){let e=super.toJSON(t);return this.compareFunction!==null&&(e.compareFunction=this.compareFunction),e}},Lr=class extends Ne{constructor(t=null){super(),this.sourceTexture=t,this.isExternalTexture=!0}copy(t){return super.copy(t),this.sourceTexture=t.sourceTexture,this}};var Ur=class s extends Ae{constructor(t=1,e=32,n=0,i=Math.PI*2){super(),this.type="CircleGeometry",this.parameters={radius:t,segments:e,thetaStart:n,thetaLength:i},e=Math.max(3,e);let r=[],o=[],a=[],l=[],c=new B,h=new pt;o.push(0,0,0),a.push(0,0,1),l.push(.5,.5);for(let u=0,d=3;u<=e;u++,d+=3){let f=n+u/e*i;c.x=t*Math.cos(f),c.y=t*Math.sin(f),o.push(c.x,c.y,c.z),a.push(0,0,1),h.x=(o[d]/t+1)/2,h.y=(o[d+1]/t+1)/2,l.push(h.x,h.y)}for(let u=1;u<=e;u++)r.push(u,u+1,0);this.setIndex(r),this.setAttribute("position",new pe(o,3)),this.setAttribute("normal",new pe(a,3)),this.setAttribute("uv",new pe(l,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.radius,t.segments,t.thetaStart,t.thetaLength)}},Si=class s extends Ae{constructor(t=1,e=1,n=1,i=32,r=1,o=!1,a=0,l=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:t,radiusBottom:e,height:n,radialSegments:i,heightSegments:r,openEnded:o,thetaStart:a,thetaLength:l};let c=this;i=Math.floor(i),r=Math.floor(r);let h=[],u=[],d=[],f=[],v=0,y=[],g=n/2,m=0;S(),o===!1&&(t>0&&E(!0),e>0&&E(!1)),this.setIndex(h),this.setAttribute("position",new pe(u,3)),this.setAttribute("normal",new pe(d,3)),this.setAttribute("uv",new pe(f,2));function S(){let _=new B,R=new B,C=0,D=(e-t)/n;for(let F=0;F<=r;F++){let T=[],b=F/r,N=b*(e-t)+t;for(let k=0;k<=i;k++){let Y=k/i,$=Y*l+a,Q=Math.sin($),Z=Math.cos($);R.x=N*Q,R.y=-b*n+g,R.z=N*Z,u.push(R.x,R.y,R.z),_.set(Q,D,Z).normalize(),d.push(_.x,_.y,_.z),f.push(Y,1-b),T.push(v++)}y.push(T)}for(let F=0;F<i;F++)for(let T=0;T<r;T++){let b=y[T][F],N=y[T+1][F],k=y[T+1][F+1],Y=y[T][F+1];(t>0||T!==0)&&(h.push(b,N,Y),C+=3),(e>0||T!==r-1)&&(h.push(N,k,Y),C+=3)}c.addGroup(m,C,0),m+=C}function E(_){let R=v,C=new pt,D=new B,F=0,T=_===!0?t:e,b=_===!0?1:-1;for(let k=1;k<=i;k++)u.push(0,g*b,0),d.push(0,b,0),f.push(.5,.5),v++;let N=v;for(let k=0;k<=i;k++){let $=k/i*l+a,Q=Math.cos($),Z=Math.sin($);D.x=T*Z,D.y=g*b,D.z=T*Q,u.push(D.x,D.y,D.z),d.push(0,b,0),C.x=Q*.5+.5,C.y=Z*.5*b+.5,f.push(C.x,C.y),v++}for(let k=0;k<i;k++){let Y=R+k,$=N+k;_===!0?h.push($,$+1,Y):h.push($+1,$,Y),F+=3}c.addGroup(m,F,_===!0?1:2),m+=F}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.radiusTop,t.radiusBottom,t.height,t.radialSegments,t.heightSegments,t.openEnded,t.thetaStart,t.thetaLength)}},Bs=class s extends Si{constructor(t=1,e=1,n=32,i=1,r=!1,o=0,a=Math.PI*2){super(0,t,e,n,i,r,o,a),this.type="ConeGeometry",this.parameters={radius:t,height:e,radialSegments:n,heightSegments:i,openEnded:r,thetaStart:o,thetaLength:a}}static fromJSON(t){return new s(t.radius,t.height,t.radialSegments,t.heightSegments,t.openEnded,t.thetaStart,t.thetaLength)}};var xn=class{constructor(){this.type="Curve",this.arcLengthDivisions=200,this.needsUpdate=!1,this.cacheArcLengths=null}getPoint(){console.warn("THREE.Curve: .getPoint() not implemented.")}getPointAt(t,e){let n=this.getUtoTmapping(t);return this.getPoint(n,e)}getPoints(t=5){let e=[];for(let n=0;n<=t;n++)e.push(this.getPoint(n/t));return e}getSpacedPoints(t=5){let e=[];for(let n=0;n<=t;n++)e.push(this.getPointAt(n/t));return e}getLength(){let t=this.getLengths();return t[t.length-1]}getLengths(t=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===t+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let e=[],n,i=this.getPoint(0),r=0;e.push(0);for(let o=1;o<=t;o++)n=this.getPoint(o/t),r+=n.distanceTo(i),e.push(r),i=n;return this.cacheArcLengths=e,e}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(t,e=null){let n=this.getLengths(),i=0,r=n.length,o;e?o=e:o=t*n[r-1];let a=0,l=r-1,c;for(;a<=l;)if(i=Math.floor(a+(l-a)/2),c=n[i]-o,c<0)a=i+1;else if(c>0)l=i-1;else{l=i;break}if(i=l,n[i]===o)return i/(r-1);let h=n[i],d=n[i+1]-h,f=(o-h)/d;return(i+f)/(r-1)}getTangent(t,e){let i=t-1e-4,r=t+1e-4;i<0&&(i=0),r>1&&(r=1);let o=this.getPoint(i),a=this.getPoint(r),l=e||(o.isVector2?new pt:new B);return l.copy(a).sub(o).normalize(),l}getTangentAt(t,e){let n=this.getUtoTmapping(t);return this.getTangent(n,e)}computeFrenetFrames(t,e=!1){let n=new B,i=[],r=[],o=[],a=new B,l=new ge;for(let f=0;f<=t;f++){let v=f/t;i[f]=this.getTangentAt(v,new B)}r[0]=new B,o[0]=new B;let c=Number.MAX_VALUE,h=Math.abs(i[0].x),u=Math.abs(i[0].y),d=Math.abs(i[0].z);h<=c&&(c=h,n.set(1,0,0)),u<=c&&(c=u,n.set(0,1,0)),d<=c&&n.set(0,0,1),a.crossVectors(i[0],n).normalize(),r[0].crossVectors(i[0],a),o[0].crossVectors(i[0],r[0]);for(let f=1;f<=t;f++){if(r[f]=r[f-1].clone(),o[f]=o[f-1].clone(),a.crossVectors(i[f-1],i[f]),a.length()>Number.EPSILON){a.normalize();let v=Math.acos(oe(i[f-1].dot(i[f]),-1,1));r[f].applyMatrix4(l.makeRotationAxis(a,v))}o[f].crossVectors(i[f],r[f])}if(e===!0){let f=Math.acos(oe(r[0].dot(r[t]),-1,1));f/=t,i[0].dot(a.crossVectors(r[0],r[t]))>0&&(f=-f);for(let v=1;v<=t;v++)r[v].applyMatrix4(l.makeRotationAxis(i[v],f*v)),o[v].crossVectors(i[v],r[v])}return{tangents:i,normals:r,binormals:o}}clone(){return new this.constructor().copy(this)}copy(t){return this.arcLengthDivisions=t.arcLengthDivisions,this}toJSON(){let t={metadata:{version:4.7,type:"Curve",generator:"Curve.toJSON"}};return t.arcLengthDivisions=this.arcLengthDivisions,t.type=this.type,t}fromJSON(t){return this.arcLengthDivisions=t.arcLengthDivisions,this}},zs=class extends xn{constructor(t=0,e=0,n=1,i=1,r=0,o=Math.PI*2,a=!1,l=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=t,this.aY=e,this.xRadius=n,this.yRadius=i,this.aStartAngle=r,this.aEndAngle=o,this.aClockwise=a,this.aRotation=l}getPoint(t,e=new pt){let n=e,i=Math.PI*2,r=this.aEndAngle-this.aStartAngle,o=Math.abs(r)<Number.EPSILON;for(;r<0;)r+=i;for(;r>i;)r-=i;r<Number.EPSILON&&(o?r=0:r=i),this.aClockwise===!0&&!o&&(r===i?r=-i:r=r-i);let a=this.aStartAngle+t*r,l=this.aX+this.xRadius*Math.cos(a),c=this.aY+this.yRadius*Math.sin(a);if(this.aRotation!==0){let h=Math.cos(this.aRotation),u=Math.sin(this.aRotation),d=l-this.aX,f=c-this.aY;l=d*h-f*u+this.aX,c=d*u+f*h+this.aY}return n.set(l,c)}copy(t){return super.copy(t),this.aX=t.aX,this.aY=t.aY,this.xRadius=t.xRadius,this.yRadius=t.yRadius,this.aStartAngle=t.aStartAngle,this.aEndAngle=t.aEndAngle,this.aClockwise=t.aClockwise,this.aRotation=t.aRotation,this}toJSON(){let t=super.toJSON();return t.aX=this.aX,t.aY=this.aY,t.xRadius=this.xRadius,t.yRadius=this.yRadius,t.aStartAngle=this.aStartAngle,t.aEndAngle=this.aEndAngle,t.aClockwise=this.aClockwise,t.aRotation=this.aRotation,t}fromJSON(t){return super.fromJSON(t),this.aX=t.aX,this.aY=t.aY,this.xRadius=t.xRadius,this.yRadius=t.yRadius,this.aStartAngle=t.aStartAngle,this.aEndAngle=t.aEndAngle,this.aClockwise=t.aClockwise,this.aRotation=t.aRotation,this}},fa=class extends zs{constructor(t,e,n,i,r,o){super(t,e,n,n,i,r,o),this.isArcCurve=!0,this.type="ArcCurve"}};function Xc(){let s=0,t=0,e=0,n=0;function i(r,o,a,l){s=r,t=a,e=-3*r+3*o-2*a-l,n=2*r-2*o+a+l}return{initCatmullRom:function(r,o,a,l,c){i(o,a,c*(a-r),c*(l-o))},initNonuniformCatmullRom:function(r,o,a,l,c,h,u){let d=(o-r)/c-(a-r)/(c+h)+(a-o)/h,f=(a-o)/h-(l-o)/(h+u)+(l-a)/u;d*=h,f*=h,i(o,a,d,f)},calc:function(r){let o=r*r,a=o*r;return s+t*r+e*o+n*a}}}var Ko=new B,fc=new Xc,dc=new Xc,pc=new Xc,Ei=class extends xn{constructor(t=[],e=!1,n="centripetal",i=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=t,this.closed=e,this.curveType=n,this.tension=i}getPoint(t,e=new B){let n=e,i=this.points,r=i.length,o=(r-(this.closed?0:1))*t,a=Math.floor(o),l=o-a;this.closed?a+=a>0?0:(Math.floor(Math.abs(a)/r)+1)*r:l===0&&a===r-1&&(a=r-2,l=1);let c,h;this.closed||a>0?c=i[(a-1)%r]:(Ko.subVectors(i[0],i[1]).add(i[0]),c=Ko);let u=i[a%r],d=i[(a+1)%r];if(this.closed||a+2<r?h=i[(a+2)%r]:(Ko.subVectors(i[r-1],i[r-2]).add(i[r-1]),h=Ko),this.curveType==="centripetal"||this.curveType==="chordal"){let f=this.curveType==="chordal"?.5:.25,v=Math.pow(c.distanceToSquared(u),f),y=Math.pow(u.distanceToSquared(d),f),g=Math.pow(d.distanceToSquared(h),f);y<1e-4&&(y=1),v<1e-4&&(v=y),g<1e-4&&(g=y),fc.initNonuniformCatmullRom(c.x,u.x,d.x,h.x,v,y,g),dc.initNonuniformCatmullRom(c.y,u.y,d.y,h.y,v,y,g),pc.initNonuniformCatmullRom(c.z,u.z,d.z,h.z,v,y,g)}else this.curveType==="catmullrom"&&(fc.initCatmullRom(c.x,u.x,d.x,h.x,this.tension),dc.initCatmullRom(c.y,u.y,d.y,h.y,this.tension),pc.initCatmullRom(c.z,u.z,d.z,h.z,this.tension));return n.set(fc.calc(l),dc.calc(l),pc.calc(l)),n}copy(t){super.copy(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let i=t.points[e];this.points.push(i.clone())}return this.closed=t.closed,this.curveType=t.curveType,this.tension=t.tension,this}toJSON(){let t=super.toJSON();t.points=[];for(let e=0,n=this.points.length;e<n;e++){let i=this.points[e];t.points.push(i.toArray())}return t.closed=this.closed,t.curveType=this.curveType,t.tension=this.tension,t}fromJSON(t){super.fromJSON(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let i=t.points[e];this.points.push(new B().fromArray(i))}return this.closed=t.closed,this.curveType=t.curveType,this.tension=t.tension,this}};function Oh(s,t,e,n,i){let r=(n-t)*.5,o=(i-e)*.5,a=s*s,l=s*a;return(2*e-2*n+r+o)*l+(-3*e+3*n-2*r-o)*a+r*s+e}function ed(s,t){let e=1-s;return e*e*t}function nd(s,t){return 2*(1-s)*s*t}function id(s,t){return s*s*t}function vr(s,t,e,n){return ed(s,t)+nd(s,e)+id(s,n)}function sd(s,t){let e=1-s;return e*e*e*t}function rd(s,t){let e=1-s;return 3*e*e*s*t}function od(s,t){return 3*(1-s)*s*s*t}function ad(s,t){return s*s*s*t}function xr(s,t,e,n,i){return sd(s,t)+rd(s,e)+od(s,n)+ad(s,i)}var Nr=class extends xn{constructor(t=new pt,e=new pt,n=new pt,i=new pt){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=t,this.v1=e,this.v2=n,this.v3=i}getPoint(t,e=new pt){let n=e,i=this.v0,r=this.v1,o=this.v2,a=this.v3;return n.set(xr(t,i.x,r.x,o.x,a.x),xr(t,i.y,r.y,o.y,a.y)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this.v3.copy(t.v3),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t.v3=this.v3.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this.v3.fromArray(t.v3),this}},da=class extends xn{constructor(t=new B,e=new B,n=new B,i=new B){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=t,this.v1=e,this.v2=n,this.v3=i}getPoint(t,e=new B){let n=e,i=this.v0,r=this.v1,o=this.v2,a=this.v3;return n.set(xr(t,i.x,r.x,o.x,a.x),xr(t,i.y,r.y,o.y,a.y),xr(t,i.z,r.z,o.z,a.z)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this.v3.copy(t.v3),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t.v3=this.v3.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this.v3.fromArray(t.v3),this}},Fr=class extends xn{constructor(t=new pt,e=new pt){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=t,this.v2=e}getPoint(t,e=new pt){let n=e;return t===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(t).add(this.v1)),n}getPointAt(t,e){return this.getPoint(t,e)}getTangent(t,e=new pt){return e.subVectors(this.v2,this.v1).normalize()}getTangentAt(t,e){return this.getTangent(t,e)}copy(t){return super.copy(t),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},pa=class extends xn{constructor(t=new B,e=new B){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=t,this.v2=e}getPoint(t,e=new B){let n=e;return t===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(t).add(this.v1)),n}getPointAt(t,e){return this.getPoint(t,e)}getTangent(t,e=new B){return e.subVectors(this.v2,this.v1).normalize()}getTangentAt(t,e){return this.getTangent(t,e)}copy(t){return super.copy(t),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},Or=class extends xn{constructor(t=new pt,e=new pt,n=new pt){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=t,this.v1=e,this.v2=n}getPoint(t,e=new pt){let n=e,i=this.v0,r=this.v1,o=this.v2;return n.set(vr(t,i.x,r.x,o.x),vr(t,i.y,r.y,o.y)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},Br=class extends xn{constructor(t=new B,e=new B,n=new B){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=t,this.v1=e,this.v2=n}getPoint(t,e=new B){let n=e,i=this.v0,r=this.v1,o=this.v2;return n.set(vr(t,i.x,r.x,o.x),vr(t,i.y,r.y,o.y),vr(t,i.z,r.z,o.z)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},zr=class extends xn{constructor(t=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=t}getPoint(t,e=new pt){let n=e,i=this.points,r=(i.length-1)*t,o=Math.floor(r),a=r-o,l=i[o===0?o:o-1],c=i[o],h=i[o>i.length-2?i.length-1:o+1],u=i[o>i.length-3?i.length-1:o+2];return n.set(Oh(a,l.x,c.x,h.x,u.x),Oh(a,l.y,c.y,h.y,u.y)),n}copy(t){super.copy(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let i=t.points[e];this.points.push(i.clone())}return this}toJSON(){let t=super.toJSON();t.points=[];for(let e=0,n=this.points.length;e<n;e++){let i=this.points[e];t.points.push(i.toArray())}return t}fromJSON(t){super.fromJSON(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let i=t.points[e];this.points.push(new pt().fromArray(i))}return this}},ma=Object.freeze({__proto__:null,ArcCurve:fa,CatmullRomCurve3:Ei,CubicBezierCurve:Nr,CubicBezierCurve3:da,EllipseCurve:zs,LineCurve:Fr,LineCurve3:pa,QuadraticBezierCurve:Or,QuadraticBezierCurve3:Br,SplineCurve:zr}),ga=class extends xn{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1}add(t){this.curves.push(t)}closePath(){let t=this.curves[0].getPoint(0),e=this.curves[this.curves.length-1].getPoint(1);if(!t.equals(e)){let n=t.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new ma[n](e,t))}return this}getPoint(t,e){let n=t*this.getLength(),i=this.getCurveLengths(),r=0;for(;r<i.length;){if(i[r]>=n){let o=i[r]-n,a=this.curves[r],l=a.getLength(),c=l===0?0:1-o/l;return a.getPointAt(c,e)}r++}return null}getLength(){let t=this.getCurveLengths();return t[t.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let t=[],e=0;for(let n=0,i=this.curves.length;n<i;n++)e+=this.curves[n].getLength(),t.push(e);return this.cacheLengths=t,t}getSpacedPoints(t=40){let e=[];for(let n=0;n<=t;n++)e.push(this.getPoint(n/t));return this.autoClose&&e.push(e[0]),e}getPoints(t=12){let e=[],n;for(let i=0,r=this.curves;i<r.length;i++){let o=r[i],a=o.isEllipseCurve?t*2:o.isLineCurve||o.isLineCurve3?1:o.isSplineCurve?t*o.points.length:t,l=o.getPoints(a);for(let c=0;c<l.length;c++){let h=l[c];n&&n.equals(h)||(e.push(h),n=h)}}return this.autoClose&&e.length>1&&!e[e.length-1].equals(e[0])&&e.push(e[0]),e}copy(t){super.copy(t),this.curves=[];for(let e=0,n=t.curves.length;e<n;e++){let i=t.curves[e];this.curves.push(i.clone())}return this.autoClose=t.autoClose,this}toJSON(){let t=super.toJSON();t.autoClose=this.autoClose,t.curves=[];for(let e=0,n=this.curves.length;e<n;e++){let i=this.curves[e];t.curves.push(i.toJSON())}return t}fromJSON(t){super.fromJSON(t),this.autoClose=t.autoClose,this.curves=[];for(let e=0,n=t.curves.length;e<n;e++){let i=t.curves[e];this.curves.push(new ma[i.type]().fromJSON(i))}return this}},kr=class extends ga{constructor(t){super(),this.type="Path",this.currentPoint=new pt,t&&this.setFromPoints(t)}setFromPoints(t){this.moveTo(t[0].x,t[0].y);for(let e=1,n=t.length;e<n;e++)this.lineTo(t[e].x,t[e].y);return this}moveTo(t,e){return this.currentPoint.set(t,e),this}lineTo(t,e){let n=new Fr(this.currentPoint.clone(),new pt(t,e));return this.curves.push(n),this.currentPoint.set(t,e),this}quadraticCurveTo(t,e,n,i){let r=new Or(this.currentPoint.clone(),new pt(t,e),new pt(n,i));return this.curves.push(r),this.currentPoint.set(n,i),this}bezierCurveTo(t,e,n,i,r,o){let a=new Nr(this.currentPoint.clone(),new pt(t,e),new pt(n,i),new pt(r,o));return this.curves.push(a),this.currentPoint.set(r,o),this}splineThru(t){let e=[this.currentPoint.clone()].concat(t),n=new zr(e);return this.curves.push(n),this.currentPoint.copy(t[t.length-1]),this}arc(t,e,n,i,r,o){let a=this.currentPoint.x,l=this.currentPoint.y;return this.absarc(t+a,e+l,n,i,r,o),this}absarc(t,e,n,i,r,o){return this.absellipse(t,e,n,n,i,r,o),this}ellipse(t,e,n,i,r,o,a,l){let c=this.currentPoint.x,h=this.currentPoint.y;return this.absellipse(t+c,e+h,n,i,r,o,a,l),this}absellipse(t,e,n,i,r,o,a,l){let c=new zs(t,e,n,i,r,o,a,l);if(this.curves.length>0){let u=c.getPoint(0);u.equals(this.currentPoint)||this.lineTo(u.x,u.y)}this.curves.push(c);let h=c.getPoint(1);return this.currentPoint.copy(h),this}copy(t){return super.copy(t),this.currentPoint.copy(t.currentPoint),this}toJSON(){let t=super.toJSON();return t.currentPoint=this.currentPoint.toArray(),t}fromJSON(t){return super.fromJSON(t),this.currentPoint.fromArray(t.currentPoint),this}},ji=class extends kr{constructor(t){super(t),this.uuid=Ys(),this.type="Shape",this.holes=[]}getPointsHoles(t){let e=[];for(let n=0,i=this.holes.length;n<i;n++)e[n]=this.holes[n].getPoints(t);return e}extractPoints(t){return{shape:this.getPoints(t),holes:this.getPointsHoles(t)}}copy(t){super.copy(t),this.holes=[];for(let e=0,n=t.holes.length;e<n;e++){let i=t.holes[e];this.holes.push(i.clone())}return this}toJSON(){let t=super.toJSON();t.uuid=this.uuid,t.holes=[];for(let e=0,n=this.holes.length;e<n;e++){let i=this.holes[e];t.holes.push(i.toJSON())}return t}fromJSON(t){super.fromJSON(t),this.uuid=t.uuid,this.holes=[];for(let e=0,n=t.holes.length;e<n;e++){let i=t.holes[e];this.holes.push(new kr().fromJSON(i))}return this}};function ld(s,t,e=2){let n=t&&t.length,i=n?t[0]*e:s.length,r=Uu(s,0,i,e,!0),o=[];if(!r||r.next===r.prev)return o;let a,l,c;if(n&&(r=dd(s,t,r,e)),s.length>80*e){a=1/0,l=1/0;let h=-1/0,u=-1/0;for(let d=e;d<i;d+=e){let f=s[d],v=s[d+1];f<a&&(a=f),v<l&&(l=v),f>h&&(h=f),v>u&&(u=v)}c=Math.max(h-a,u-l),c=c!==0?32767/c:0}return Hr(r,o,e,a,l,c,0),o}function Uu(s,t,e,n,i){let r;if(i===wd(s,t,e,n)>0)for(let o=t;o<e;o+=n)r=Bh(o/n|0,s[o],s[o+1],r);else for(let o=e-n;o>=t;o-=n)r=Bh(o/n|0,s[o],s[o+1],r);return r&&ks(r,r.next)&&(Gr(r),r=r.next),r}function ts(s,t){if(!s)return s;t||(t=s);let e=s,n;do if(n=!1,!e.steiner&&(ks(e,e.next)||Te(e.prev,e,e.next)===0)){if(Gr(e),e=t=e.prev,e===e.next)break;n=!0}else e=e.next;while(n||e!==t);return t}function Hr(s,t,e,n,i,r,o){if(!s)return;!o&&r&&xd(s,n,i,r);let a=s;for(;s.prev!==s.next;){let l=s.prev,c=s.next;if(r?hd(s,n,i,r):cd(s)){t.push(l.i,s.i,c.i),Gr(s),s=c.next,a=c.next;continue}if(s=c,s===a){o?o===1?(s=ud(ts(s),t),Hr(s,t,e,n,i,r,2)):o===2&&fd(s,t,e,n,i,r):Hr(ts(s),t,e,n,i,r,1);break}}}function cd(s){let t=s.prev,e=s,n=s.next;if(Te(t,e,n)>=0)return!1;let i=t.x,r=e.x,o=n.x,a=t.y,l=e.y,c=n.y,h=Math.min(i,r,o),u=Math.min(a,l,c),d=Math.max(i,r,o),f=Math.max(a,l,c),v=n.next;for(;v!==t;){if(v.x>=h&&v.x<=d&&v.y>=u&&v.y<=f&&gr(i,a,r,l,o,c,v.x,v.y)&&Te(v.prev,v,v.next)>=0)return!1;v=v.next}return!0}function hd(s,t,e,n){let i=s.prev,r=s,o=s.next;if(Te(i,r,o)>=0)return!1;let a=i.x,l=r.x,c=o.x,h=i.y,u=r.y,d=o.y,f=Math.min(a,l,c),v=Math.min(h,u,d),y=Math.max(a,l,c),g=Math.max(h,u,d),m=Ec(f,v,t,e,n),S=Ec(y,g,t,e,n),E=s.prevZ,_=s.nextZ;for(;E&&E.z>=m&&_&&_.z<=S;){if(E.x>=f&&E.x<=y&&E.y>=v&&E.y<=g&&E!==i&&E!==o&&gr(a,h,l,u,c,d,E.x,E.y)&&Te(E.prev,E,E.next)>=0||(E=E.prevZ,_.x>=f&&_.x<=y&&_.y>=v&&_.y<=g&&_!==i&&_!==o&&gr(a,h,l,u,c,d,_.x,_.y)&&Te(_.prev,_,_.next)>=0))return!1;_=_.nextZ}for(;E&&E.z>=m;){if(E.x>=f&&E.x<=y&&E.y>=v&&E.y<=g&&E!==i&&E!==o&&gr(a,h,l,u,c,d,E.x,E.y)&&Te(E.prev,E,E.next)>=0)return!1;E=E.prevZ}for(;_&&_.z<=S;){if(_.x>=f&&_.x<=y&&_.y>=v&&_.y<=g&&_!==i&&_!==o&&gr(a,h,l,u,c,d,_.x,_.y)&&Te(_.prev,_,_.next)>=0)return!1;_=_.nextZ}return!0}function ud(s,t){let e=s;do{let n=e.prev,i=e.next.next;!ks(n,i)&&Fu(n,e,e.next,i)&&Vr(n,i)&&Vr(i,n)&&(t.push(n.i,e.i,i.i),Gr(e),Gr(e.next),e=s=i),e=e.next}while(e!==s);return ts(e)}function fd(s,t,e,n,i,r){let o=s;do{let a=o.next.next;for(;a!==o.prev;){if(o.i!==a.i&&Md(o,a)){let l=Ou(o,a);o=ts(o,o.next),l=ts(l,l.next),Hr(o,t,e,n,i,r,0),Hr(l,t,e,n,i,r,0);return}a=a.next}o=o.next}while(o!==s)}function dd(s,t,e,n){let i=[];for(let r=0,o=t.length;r<o;r++){let a=t[r]*n,l=r<o-1?t[r+1]*n:s.length,c=Uu(s,a,l,n,!1);c===c.next&&(c.steiner=!0),i.push(yd(c))}i.sort(pd);for(let r=0;r<i.length;r++)e=md(i[r],e);return e}function pd(s,t){let e=s.x-t.x;if(e===0&&(e=s.y-t.y,e===0)){let n=(s.next.y-s.y)/(s.next.x-s.x),i=(t.next.y-t.y)/(t.next.x-t.x);e=n-i}return e}function md(s,t){let e=gd(s,t);if(!e)return t;let n=Ou(e,s);return ts(n,n.next),ts(e,e.next)}function gd(s,t){let e=t,n=s.x,i=s.y,r=-1/0,o;if(ks(s,e))return e;do{if(ks(s,e.next))return e.next;if(i<=e.y&&i>=e.next.y&&e.next.y!==e.y){let u=e.x+(i-e.y)*(e.next.x-e.x)/(e.next.y-e.y);if(u<=n&&u>r&&(r=u,o=e.x<e.next.x?e:e.next,u===n))return o}e=e.next}while(e!==t);if(!o)return null;let a=o,l=o.x,c=o.y,h=1/0;e=o;do{if(n>=e.x&&e.x>=l&&n!==e.x&&Nu(i<c?n:r,i,l,c,i<c?r:n,i,e.x,e.y)){let u=Math.abs(i-e.y)/(n-e.x);Vr(e,s)&&(u<h||u===h&&(e.x>o.x||e.x===o.x&&vd(o,e)))&&(o=e,h=u)}e=e.next}while(e!==a);return o}function vd(s,t){return Te(s.prev,s,t.prev)<0&&Te(t.next,s,s.next)<0}function xd(s,t,e,n){let i=s;do i.z===0&&(i.z=Ec(i.x,i.y,t,e,n)),i.prevZ=i.prev,i.nextZ=i.next,i=i.next;while(i!==s);i.prevZ.nextZ=null,i.prevZ=null,_d(i)}function _d(s){let t,e=1;do{let n=s,i;s=null;let r=null;for(t=0;n;){t++;let o=n,a=0;for(let c=0;c<e&&(a++,o=o.nextZ,!!o);c++);let l=e;for(;a>0||l>0&&o;)a!==0&&(l===0||!o||n.z<=o.z)?(i=n,n=n.nextZ,a--):(i=o,o=o.nextZ,l--),r?r.nextZ=i:s=i,i.prevZ=r,r=i;n=o}r.nextZ=null,e*=2}while(t>1);return s}function Ec(s,t,e,n,i){return s=(s-e)*i|0,t=(t-n)*i|0,s=(s|s<<8)&16711935,s=(s|s<<4)&252645135,s=(s|s<<2)&858993459,s=(s|s<<1)&1431655765,t=(t|t<<8)&16711935,t=(t|t<<4)&252645135,t=(t|t<<2)&858993459,t=(t|t<<1)&1431655765,s|t<<1}function yd(s){let t=s,e=s;do(t.x<e.x||t.x===e.x&&t.y<e.y)&&(e=t),t=t.next;while(t!==s);return e}function Nu(s,t,e,n,i,r,o,a){return(i-o)*(t-a)>=(s-o)*(r-a)&&(s-o)*(n-a)>=(e-o)*(t-a)&&(e-o)*(r-a)>=(i-o)*(n-a)}function gr(s,t,e,n,i,r,o,a){return!(s===o&&t===a)&&Nu(s,t,e,n,i,r,o,a)}function Md(s,t){return s.next.i!==t.i&&s.prev.i!==t.i&&!Sd(s,t)&&(Vr(s,t)&&Vr(t,s)&&Ed(s,t)&&(Te(s.prev,s,t.prev)||Te(s,t.prev,t))||ks(s,t)&&Te(s.prev,s,s.next)>0&&Te(t.prev,t,t.next)>0)}function Te(s,t,e){return(t.y-s.y)*(e.x-t.x)-(t.x-s.x)*(e.y-t.y)}function ks(s,t){return s.x===t.x&&s.y===t.y}function Fu(s,t,e,n){let i=jo(Te(s,t,e)),r=jo(Te(s,t,n)),o=jo(Te(e,n,s)),a=jo(Te(e,n,t));return!!(i!==r&&o!==a||i===0&&Qo(s,e,t)||r===0&&Qo(s,n,t)||o===0&&Qo(e,s,n)||a===0&&Qo(e,t,n))}function Qo(s,t,e){return t.x<=Math.max(s.x,e.x)&&t.x>=Math.min(s.x,e.x)&&t.y<=Math.max(s.y,e.y)&&t.y>=Math.min(s.y,e.y)}function jo(s){return s>0?1:s<0?-1:0}function Sd(s,t){let e=s;do{if(e.i!==s.i&&e.next.i!==s.i&&e.i!==t.i&&e.next.i!==t.i&&Fu(e,e.next,s,t))return!0;e=e.next}while(e!==s);return!1}function Vr(s,t){return Te(s.prev,s,s.next)<0?Te(s,t,s.next)>=0&&Te(s,s.prev,t)>=0:Te(s,t,s.prev)<0||Te(s,s.next,t)<0}function Ed(s,t){let e=s,n=!1,i=(s.x+t.x)/2,r=(s.y+t.y)/2;do e.y>r!=e.next.y>r&&e.next.y!==e.y&&i<(e.next.x-e.x)*(r-e.y)/(e.next.y-e.y)+e.x&&(n=!n),e=e.next;while(e!==s);return n}function Ou(s,t){let e=wc(s.i,s.x,s.y),n=wc(t.i,t.x,t.y),i=s.next,r=t.prev;return s.next=t,t.prev=s,e.next=i,i.prev=e,n.next=e,e.prev=n,r.next=n,n.prev=r,n}function Bh(s,t,e,n){let i=wc(s,t,e);return n?(i.next=n.next,i.prev=n,n.next.prev=i,n.next=i):(i.prev=i,i.next=i),i}function Gr(s){s.next.prev=s.prev,s.prev.next=s.next,s.prevZ&&(s.prevZ.nextZ=s.nextZ),s.nextZ&&(s.nextZ.prevZ=s.prevZ)}function wc(s,t,e){return{i:s,x:t,y:e,prev:null,next:null,z:0,prevZ:null,nextZ:null,steiner:!1}}function wd(s,t,e,n){let i=0;for(let r=t,o=e-n;r<e;r+=n)i+=(s[o]-s[r])*(s[r+1]+s[o+1]),o=r;return i}var bc=class{static triangulate(t,e,n=2){return ld(t,e,n)}},Kn=class s{static area(t){let e=t.length,n=0;for(let i=e-1,r=0;r<e;i=r++)n+=t[i].x*t[r].y-t[r].x*t[i].y;return n*.5}static isClockWise(t){return s.area(t)<0}static triangulateShape(t,e){let n=[],i=[],r=[];zh(t),kh(n,t);let o=t.length;e.forEach(zh);for(let l=0;l<e.length;l++)i.push(o),o+=e[l].length,kh(n,e[l]);let a=bc.triangulate(n,i);for(let l=0;l<a.length;l+=3)r.push(a.slice(l,l+3));return r}};function zh(s){let t=s.length;t>2&&s[t-1].equals(s[0])&&s.pop()}function kh(s,t){for(let e=0;e<t.length;e++)s.push(t[e].x),s.push(t[e].y)}var Wr=class s extends Ae{constructor(t=new ji([new pt(.5,.5),new pt(-.5,.5),new pt(-.5,-.5),new pt(.5,-.5)]),e={}){super(),this.type="ExtrudeGeometry",this.parameters={shapes:t,options:e},t=Array.isArray(t)?t:[t];let n=this,i=[],r=[];for(let a=0,l=t.length;a<l;a++){let c=t[a];o(c)}this.setAttribute("position",new pe(i,3)),this.setAttribute("uv",new pe(r,2)),this.computeVertexNormals();function o(a){let l=[],c=e.curveSegments!==void 0?e.curveSegments:12,h=e.steps!==void 0?e.steps:1,u=e.depth!==void 0?e.depth:1,d=e.bevelEnabled!==void 0?e.bevelEnabled:!0,f=e.bevelThickness!==void 0?e.bevelThickness:.2,v=e.bevelSize!==void 0?e.bevelSize:f-.1,y=e.bevelOffset!==void 0?e.bevelOffset:0,g=e.bevelSegments!==void 0?e.bevelSegments:3,m=e.extrudePath,S=e.UVGenerator!==void 0?e.UVGenerator:bd,E,_=!1,R,C,D,F;m&&(E=m.getSpacedPoints(h),_=!0,d=!1,R=m.computeFrenetFrames(h,!1),C=new B,D=new B,F=new B),d||(g=0,f=0,v=0,y=0);let T=a.extractPoints(c),b=T.shape,N=T.holes;if(!Kn.isClockWise(b)){b=b.reverse();for(let ut=0,at=N.length;ut<at;ut++){let ot=N[ut];Kn.isClockWise(ot)&&(N[ut]=ot.reverse())}}function Y(ut){let ot=10000000000000001e-36,rt=ut[0];for(let Rt=1;Rt<=ut.length;Rt++){let mt=Rt%ut.length,Ct=ut[mt],ne=Ct.x-rt.x,te=Ct.y-rt.y,I=ne*ne+te*te,w=Math.max(Math.abs(Ct.x),Math.abs(Ct.y),Math.abs(rt.x),Math.abs(rt.y)),X=ot*w*w;if(I<=X){ut.splice(mt,1),Rt--;continue}rt=Ct}}Y(b),N.forEach(Y);let $=N.length,Q=b;for(let ut=0;ut<$;ut++){let at=N[ut];b=b.concat(at)}function Z(ut,at,ot){return at||console.error("THREE.ExtrudeGeometry: vec does not exist"),ut.clone().addScaledVector(at,ot)}let st=b.length;function W(ut,at,ot){let rt,Rt,mt,Ct=ut.x-at.x,ne=ut.y-at.y,te=ot.x-ut.x,I=ot.y-ut.y,w=Ct*Ct+ne*ne,X=Ct*I-ne*te;if(Math.abs(X)>Number.EPSILON){let tt=Math.sqrt(w),ft=Math.sqrt(te*te+I*I),et=at.x-ne/tt,Ht=at.y+Ct/tt,St=ot.x-I/ft,Vt=ot.y+te/ft,Gt=((St-et)*I-(Vt-Ht)*te)/(Ct*I-ne*te);rt=et+Ct*Gt-ut.x,Rt=Ht+ne*Gt-ut.y;let vt=rt*rt+Rt*Rt;if(vt<=2)return new pt(rt,Rt);mt=Math.sqrt(vt/2)}else{let tt=!1;Ct>Number.EPSILON?te>Number.EPSILON&&(tt=!0):Ct<-Number.EPSILON?te<-Number.EPSILON&&(tt=!0):Math.sign(ne)===Math.sign(I)&&(tt=!0),tt?(rt=-ne,Rt=Ct,mt=Math.sqrt(w)):(rt=Ct,Rt=ne,mt=Math.sqrt(w/2))}return new pt(rt/mt,Rt/mt)}let dt=[];for(let ut=0,at=Q.length,ot=at-1,rt=ut+1;ut<at;ut++,ot++,rt++)ot===at&&(ot=0),rt===at&&(rt=0),dt[ut]=W(Q[ut],Q[ot],Q[rt]);let _t=[],Dt,kt=dt.concat();for(let ut=0,at=$;ut<at;ut++){let ot=N[ut];Dt=[];for(let rt=0,Rt=ot.length,mt=Rt-1,Ct=rt+1;rt<Rt;rt++,mt++,Ct++)mt===Rt&&(mt=0),Ct===Rt&&(Ct=0),Dt[rt]=W(ot[rt],ot[mt],ot[Ct]);_t.push(Dt),kt=kt.concat(Dt)}let ht;if(g===0)ht=Kn.triangulateShape(Q,N);else{let ut=[],at=[];for(let ot=0;ot<g;ot++){let rt=ot/g,Rt=f*Math.cos(rt*Math.PI/2),mt=v*Math.sin(rt*Math.PI/2)+y;for(let Ct=0,ne=Q.length;Ct<ne;Ct++){let te=Z(Q[Ct],dt[Ct],mt);Ut(te.x,te.y,-Rt),rt===0&&ut.push(te)}for(let Ct=0,ne=$;Ct<ne;Ct++){let te=N[Ct];Dt=_t[Ct];let I=[];for(let w=0,X=te.length;w<X;w++){let tt=Z(te[w],Dt[w],mt);Ut(tt.x,tt.y,-Rt),rt===0&&I.push(tt)}rt===0&&at.push(I)}}ht=Kn.triangulateShape(ut,at)}let Ft=ht.length,zt=v+y;for(let ut=0;ut<st;ut++){let at=d?Z(b[ut],kt[ut],zt):b[ut];_?(D.copy(R.normals[0]).multiplyScalar(at.x),C.copy(R.binormals[0]).multiplyScalar(at.y),F.copy(E[0]).add(D).add(C),Ut(F.x,F.y,F.z)):Ut(at.x,at.y,0)}for(let ut=1;ut<=h;ut++)for(let at=0;at<st;at++){let ot=d?Z(b[at],kt[at],zt):b[at];_?(D.copy(R.normals[ut]).multiplyScalar(ot.x),C.copy(R.binormals[ut]).multiplyScalar(ot.y),F.copy(E[ut]).add(D).add(C),Ut(F.x,F.y,F.z)):Ut(ot.x,ot.y,u/h*ut)}for(let ut=g-1;ut>=0;ut--){let at=ut/g,ot=f*Math.cos(at*Math.PI/2),rt=v*Math.sin(at*Math.PI/2)+y;for(let Rt=0,mt=Q.length;Rt<mt;Rt++){let Ct=Z(Q[Rt],dt[Rt],rt);Ut(Ct.x,Ct.y,u+ot)}for(let Rt=0,mt=N.length;Rt<mt;Rt++){let Ct=N[Rt];Dt=_t[Rt];for(let ne=0,te=Ct.length;ne<te;ne++){let I=Z(Ct[ne],Dt[ne],rt);_?Ut(I.x,I.y+E[h-1].y,E[h-1].x+ot):Ut(I.x,I.y,u+ot)}}}V(),nt();function V(){let ut=i.length/3;if(d){let at=0,ot=st*at;for(let rt=0;rt<Ft;rt++){let Rt=ht[rt];Nt(Rt[2]+ot,Rt[1]+ot,Rt[0]+ot)}at=h+g*2,ot=st*at;for(let rt=0;rt<Ft;rt++){let Rt=ht[rt];Nt(Rt[0]+ot,Rt[1]+ot,Rt[2]+ot)}}else{for(let at=0;at<Ft;at++){let ot=ht[at];Nt(ot[2],ot[1],ot[0])}for(let at=0;at<Ft;at++){let ot=ht[at];Nt(ot[0]+st*h,ot[1]+st*h,ot[2]+st*h)}}n.addGroup(ut,i.length/3-ut,0)}function nt(){let ut=i.length/3,at=0;bt(Q,at),at+=Q.length;for(let ot=0,rt=N.length;ot<rt;ot++){let Rt=N[ot];bt(Rt,at),at+=Rt.length}n.addGroup(ut,i.length/3-ut,1)}function bt(ut,at){let ot=ut.length;for(;--ot>=0;){let rt=ot,Rt=ot-1;Rt<0&&(Rt=ut.length-1);for(let mt=0,Ct=h+g*2;mt<Ct;mt++){let ne=st*mt,te=st*(mt+1),I=at+rt+ne,w=at+Rt+ne,X=at+Rt+te,tt=at+rt+te;jt(I,w,X,tt)}}}function Ut(ut,at,ot){l.push(ut),l.push(at),l.push(ot)}function Nt(ut,at,ot){fe(ut),fe(at),fe(ot);let rt=i.length/3,Rt=S.generateTopUV(n,i,rt-3,rt-2,rt-1);O(Rt[0]),O(Rt[1]),O(Rt[2])}function jt(ut,at,ot,rt){fe(ut),fe(at),fe(rt),fe(at),fe(ot),fe(rt);let Rt=i.length/3,mt=S.generateSideWallUV(n,i,Rt-6,Rt-3,Rt-2,Rt-1);O(mt[0]),O(mt[1]),O(mt[3]),O(mt[1]),O(mt[2]),O(mt[3])}function fe(ut){i.push(l[ut*3+0]),i.push(l[ut*3+1]),i.push(l[ut*3+2])}function O(ut){r.push(ut.x),r.push(ut.y)}}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}toJSON(){let t=super.toJSON(),e=this.parameters.shapes,n=this.parameters.options;return Td(e,n,t)}static fromJSON(t,e){let n=[];for(let r=0,o=t.shapes.length;r<o;r++){let a=e[t.shapes[r]];n.push(a)}let i=t.options.extrudePath;return i!==void 0&&(t.options.extrudePath=new ma[i.type]().fromJSON(i)),new s(n,t.options)}},bd={generateTopUV:function(s,t,e,n,i){let r=t[e*3],o=t[e*3+1],a=t[n*3],l=t[n*3+1],c=t[i*3],h=t[i*3+1];return[new pt(r,o),new pt(a,l),new pt(c,h)]},generateSideWallUV:function(s,t,e,n,i,r){let o=t[e*3],a=t[e*3+1],l=t[e*3+2],c=t[n*3],h=t[n*3+1],u=t[n*3+2],d=t[i*3],f=t[i*3+1],v=t[i*3+2],y=t[r*3],g=t[r*3+1],m=t[r*3+2];return Math.abs(a-h)<Math.abs(o-c)?[new pt(o,1-l),new pt(c,1-u),new pt(d,1-v),new pt(y,1-m)]:[new pt(a,1-l),new pt(h,1-u),new pt(f,1-v),new pt(g,1-m)]}};function Td(s,t,e){if(e.shapes=[],Array.isArray(s))for(let n=0,i=s.length;n<i;n++){let r=s[n];e.shapes.push(r.uuid)}else e.shapes.push(s.uuid);return e.options=Object.assign({},t),t.extrudePath!==void 0&&(e.options.extrudePath=t.extrudePath.toJSON()),e}var Xr=class s extends Ae{constructor(t=[new pt(0,-.5),new pt(.5,0),new pt(0,.5)],e=12,n=0,i=Math.PI*2){super(),this.type="LatheGeometry",this.parameters={points:t,segments:e,phiStart:n,phiLength:i},e=Math.floor(e),i=oe(i,0,Math.PI*2);let r=[],o=[],a=[],l=[],c=[],h=1/e,u=new B,d=new pt,f=new B,v=new B,y=new B,g=0,m=0;for(let S=0;S<=t.length-1;S++)switch(S){case 0:g=t[S+1].x-t[S].x,m=t[S+1].y-t[S].y,f.x=m*1,f.y=-g,f.z=m*0,y.copy(f),f.normalize(),l.push(f.x,f.y,f.z);break;case t.length-1:l.push(y.x,y.y,y.z);break;default:g=t[S+1].x-t[S].x,m=t[S+1].y-t[S].y,f.x=m*1,f.y=-g,f.z=m*0,v.copy(f),f.x+=y.x,f.y+=y.y,f.z+=y.z,f.normalize(),l.push(f.x,f.y,f.z),y.copy(v)}for(let S=0;S<=e;S++){let E=n+S*h*i,_=Math.sin(E),R=Math.cos(E);for(let C=0;C<=t.length-1;C++){u.x=t[C].x*_,u.y=t[C].y,u.z=t[C].x*R,o.push(u.x,u.y,u.z),d.x=S/e,d.y=C/(t.length-1),a.push(d.x,d.y);let D=l[3*C+0]*_,F=l[3*C+1],T=l[3*C+0]*R;c.push(D,F,T)}}for(let S=0;S<e;S++)for(let E=0;E<t.length-1;E++){let _=E+S*t.length,R=_,C=_+t.length,D=_+t.length+1,F=_+1;r.push(R,C,F),r.push(D,F,C)}this.setIndex(r),this.setAttribute("position",new pe(o,3)),this.setAttribute("uv",new pe(a,2)),this.setAttribute("normal",new pe(c,3))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.points,t.segments,t.phiStart,t.phiLength)}};var xe=class s extends Ae{constructor(t=1,e=1,n=1,i=1){super(),this.type="PlaneGeometry",this.parameters={width:t,height:e,widthSegments:n,heightSegments:i};let r=t/2,o=e/2,a=Math.floor(n),l=Math.floor(i),c=a+1,h=l+1,u=t/a,d=e/l,f=[],v=[],y=[],g=[];for(let m=0;m<h;m++){let S=m*d-o;for(let E=0;E<c;E++){let _=E*u-r;v.push(_,-S,0),y.push(0,0,1),g.push(E/a),g.push(1-m/l)}}for(let m=0;m<l;m++)for(let S=0;S<a;S++){let E=S+c*m,_=S+c*(m+1),R=S+1+c*(m+1),C=S+1+c*m;f.push(E,_,C),f.push(_,R,C)}this.setIndex(f),this.setAttribute("position",new pe(v,3)),this.setAttribute("normal",new pe(y,3)),this.setAttribute("uv",new pe(g,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.width,t.height,t.widthSegments,t.heightSegments)}};var qr=class s extends Ae{constructor(t=new ji([new pt(0,.5),new pt(-.5,-.5),new pt(.5,-.5)]),e=12){super(),this.type="ShapeGeometry",this.parameters={shapes:t,curveSegments:e};let n=[],i=[],r=[],o=[],a=0,l=0;if(Array.isArray(t)===!1)c(t);else for(let h=0;h<t.length;h++)c(t[h]),this.addGroup(a,l,h),a+=l,l=0;this.setIndex(n),this.setAttribute("position",new pe(i,3)),this.setAttribute("normal",new pe(r,3)),this.setAttribute("uv",new pe(o,2));function c(h){let u=i.length/3,d=h.extractPoints(e),f=d.shape,v=d.holes;Kn.isClockWise(f)===!1&&(f=f.reverse());for(let g=0,m=v.length;g<m;g++){let S=v[g];Kn.isClockWise(S)===!0&&(v[g]=S.reverse())}let y=Kn.triangulateShape(f,v);for(let g=0,m=v.length;g<m;g++){let S=v[g];f=f.concat(S)}for(let g=0,m=f.length;g<m;g++){let S=f[g];i.push(S.x,S.y,0),r.push(0,0,1),o.push(S.x,S.y)}for(let g=0,m=y.length;g<m;g++){let S=y[g],E=S[0]+u,_=S[1]+u,R=S[2]+u;n.push(E,_,R),l+=3}}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}toJSON(){let t=super.toJSON(),e=this.parameters.shapes;return Ad(e,t)}static fromJSON(t,e){let n=[];for(let i=0,r=t.shapes.length;i<r;i++){let o=e[t.shapes[i]];n.push(o)}return new s(n,t.curveSegments)}};function Ad(s,t){if(t.shapes=[],Array.isArray(s))for(let e=0,n=s.length;e<n;e++){let i=s[e];t.shapes.push(i.uuid)}else t.shapes.push(s.uuid);return t}var Hs=class s extends Ae{constructor(t=1,e=32,n=16,i=0,r=Math.PI*2,o=0,a=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:t,widthSegments:e,heightSegments:n,phiStart:i,phiLength:r,thetaStart:o,thetaLength:a},e=Math.max(3,Math.floor(e)),n=Math.max(2,Math.floor(n));let l=Math.min(o+a,Math.PI),c=0,h=[],u=new B,d=new B,f=[],v=[],y=[],g=[];for(let m=0;m<=n;m++){let S=[],E=m/n,_=0;m===0&&o===0?_=.5/e:m===n&&l===Math.PI&&(_=-.5/e);for(let R=0;R<=e;R++){let C=R/e;u.x=-t*Math.cos(i+C*r)*Math.sin(o+E*a),u.y=t*Math.cos(o+E*a),u.z=t*Math.sin(i+C*r)*Math.sin(o+E*a),v.push(u.x,u.y,u.z),d.copy(u).normalize(),y.push(d.x,d.y,d.z),g.push(C+_,1-E),S.push(c++)}h.push(S)}for(let m=0;m<n;m++)for(let S=0;S<e;S++){let E=h[m][S+1],_=h[m][S],R=h[m+1][S],C=h[m+1][S+1];(m!==0||o>0)&&f.push(E,_,C),(m!==n-1||l<Math.PI)&&f.push(_,R,C)}this.setIndex(f),this.setAttribute("position",new pe(v,3)),this.setAttribute("normal",new pe(y,3)),this.setAttribute("uv",new pe(g,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.radius,t.widthSegments,t.heightSegments,t.phiStart,t.phiLength,t.thetaStart,t.thetaLength)}};var Yr=class s extends Ae{constructor(t=1,e=.4,n=12,i=48,r=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:t,tube:e,radialSegments:n,tubularSegments:i,arc:r},n=Math.floor(n),i=Math.floor(i);let o=[],a=[],l=[],c=[],h=new B,u=new B,d=new B;for(let f=0;f<=n;f++)for(let v=0;v<=i;v++){let y=v/i*r,g=f/n*Math.PI*2;u.x=(t+e*Math.cos(g))*Math.cos(y),u.y=(t+e*Math.cos(g))*Math.sin(y),u.z=e*Math.sin(g),a.push(u.x,u.y,u.z),h.x=t*Math.cos(y),h.y=t*Math.sin(y),d.subVectors(u,h).normalize(),l.push(d.x,d.y,d.z),c.push(v/i),c.push(f/n)}for(let f=1;f<=n;f++)for(let v=1;v<=i;v++){let y=(i+1)*f+v-1,g=(i+1)*(f-1)+v-1,m=(i+1)*(f-1)+v,S=(i+1)*f+v;o.push(y,g,S),o.push(g,m,S)}this.setIndex(o),this.setAttribute("position",new pe(a,3)),this.setAttribute("normal",new pe(l,3)),this.setAttribute("uv",new pe(c,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.radius,t.tube,t.radialSegments,t.tubularSegments,t.arc)}};var zi=class s extends Ae{constructor(t=new Br(new B(-1,-1,0),new B(-1,1,0),new B(1,1,0)),e=64,n=1,i=8,r=!1){super(),this.type="TubeGeometry",this.parameters={path:t,tubularSegments:e,radius:n,radialSegments:i,closed:r};let o=t.computeFrenetFrames(e,r);this.tangents=o.tangents,this.normals=o.normals,this.binormals=o.binormals;let a=new B,l=new B,c=new pt,h=new B,u=[],d=[],f=[],v=[];y(),this.setIndex(v),this.setAttribute("position",new pe(u,3)),this.setAttribute("normal",new pe(d,3)),this.setAttribute("uv",new pe(f,2));function y(){for(let E=0;E<e;E++)g(E);g(r===!1?e:0),S(),m()}function g(E){h=t.getPointAt(E/e,h);let _=o.normals[E],R=o.binormals[E];for(let C=0;C<=i;C++){let D=C/i*Math.PI*2,F=Math.sin(D),T=-Math.cos(D);l.x=T*_.x+F*R.x,l.y=T*_.y+F*R.y,l.z=T*_.z+F*R.z,l.normalize(),d.push(l.x,l.y,l.z),a.x=h.x+n*l.x,a.y=h.y+n*l.y,a.z=h.z+n*l.z,u.push(a.x,a.y,a.z)}}function m(){for(let E=1;E<=e;E++)for(let _=1;_<=i;_++){let R=(i+1)*(E-1)+(_-1),C=(i+1)*E+(_-1),D=(i+1)*E+_,F=(i+1)*(E-1)+_;v.push(R,C,F),v.push(C,D,F)}}function S(){for(let E=0;E<=e;E++)for(let _=0;_<=i;_++)c.x=E/e,c.y=_/i,f.push(c.x,c.y)}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}toJSON(){let t=super.toJSON();return t.path=this.parameters.path.toJSON(),t}static fromJSON(t){return new s(new ma[t.path.type]().fromJSON(t.path),t.tubularSegments,t.radius,t.radialSegments,t.closed)}};var Zr=class extends we{constructor(t){super(t),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},he=class extends yi{constructor(t){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new Bt(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new Bt(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=Hc,this.normalScale=new pt(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Bn,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.defines={STANDARD:""},this.color.copy(t.color),this.roughness=t.roughness,this.metalness=t.metalness,this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.emissive.copy(t.emissive),this.emissiveMap=t.emissiveMap,this.emissiveIntensity=t.emissiveIntensity,this.bumpMap=t.bumpMap,this.bumpScale=t.bumpScale,this.normalMap=t.normalMap,this.normalMapType=t.normalMapType,this.normalScale.copy(t.normalScale),this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.roughnessMap=t.roughnessMap,this.metalnessMap=t.metalnessMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.envMapIntensity=t.envMapIntensity,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.flatShading=t.flatShading,this.fog=t.fog,this}},_n=class extends he{constructor(t){super(),this.isMeshPhysicalMaterial=!0,this.defines={STANDARD:"",PHYSICAL:""},this.type="MeshPhysicalMaterial",this.anisotropyRotation=0,this.anisotropyMap=null,this.clearcoatMap=null,this.clearcoatRoughness=0,this.clearcoatRoughnessMap=null,this.clearcoatNormalScale=new pt(1,1),this.clearcoatNormalMap=null,this.ior=1.5,Object.defineProperty(this,"reflectivity",{get:function(){return oe(2.5*(this.ior-1)/(this.ior+1),0,1)},set:function(e){this.ior=(1+.4*e)/(1-.4*e)}}),this.iridescenceMap=null,this.iridescenceIOR=1.3,this.iridescenceThicknessRange=[100,400],this.iridescenceThicknessMap=null,this.sheenColor=new Bt(0),this.sheenColorMap=null,this.sheenRoughness=1,this.sheenRoughnessMap=null,this.transmissionMap=null,this.thickness=0,this.thicknessMap=null,this.attenuationDistance=1/0,this.attenuationColor=new Bt(1,1,1),this.specularIntensity=1,this.specularIntensityMap=null,this.specularColor=new Bt(1,1,1),this.specularColorMap=null,this._anisotropy=0,this._clearcoat=0,this._dispersion=0,this._iridescence=0,this._sheen=0,this._transmission=0,this.setValues(t)}get anisotropy(){return this._anisotropy}set anisotropy(t){this._anisotropy>0!=t>0&&this.version++,this._anisotropy=t}get clearcoat(){return this._clearcoat}set clearcoat(t){this._clearcoat>0!=t>0&&this.version++,this._clearcoat=t}get iridescence(){return this._iridescence}set iridescence(t){this._iridescence>0!=t>0&&this.version++,this._iridescence=t}get dispersion(){return this._dispersion}set dispersion(t){this._dispersion>0!=t>0&&this.version++,this._dispersion=t}get sheen(){return this._sheen}set sheen(t){this._sheen>0!=t>0&&this.version++,this._sheen=t}get transmission(){return this._transmission}set transmission(t){this._transmission>0!=t>0&&this.version++,this._transmission=t}copy(t){return super.copy(t),this.defines={STANDARD:"",PHYSICAL:""},this.anisotropy=t.anisotropy,this.anisotropyRotation=t.anisotropyRotation,this.anisotropyMap=t.anisotropyMap,this.clearcoat=t.clearcoat,this.clearcoatMap=t.clearcoatMap,this.clearcoatRoughness=t.clearcoatRoughness,this.clearcoatRoughnessMap=t.clearcoatRoughnessMap,this.clearcoatNormalMap=t.clearcoatNormalMap,this.clearcoatNormalScale.copy(t.clearcoatNormalScale),this.dispersion=t.dispersion,this.ior=t.ior,this.iridescence=t.iridescence,this.iridescenceMap=t.iridescenceMap,this.iridescenceIOR=t.iridescenceIOR,this.iridescenceThicknessRange=[...t.iridescenceThicknessRange],this.iridescenceThicknessMap=t.iridescenceThicknessMap,this.sheen=t.sheen,this.sheenColor.copy(t.sheenColor),this.sheenColorMap=t.sheenColorMap,this.sheenRoughness=t.sheenRoughness,this.sheenRoughnessMap=t.sheenRoughnessMap,this.transmission=t.transmission,this.transmissionMap=t.transmissionMap,this.thickness=t.thickness,this.thicknessMap=t.thicknessMap,this.attenuationDistance=t.attenuationDistance,this.attenuationColor.copy(t.attenuationColor),this.specularIntensity=t.specularIntensity,this.specularIntensityMap=t.specularIntensityMap,this.specularColor.copy(t.specularColor),this.specularColorMap=t.specularColorMap,this}};var va=class extends yi{constructor(t){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=yu,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(t)}copy(t){return super.copy(t),this.depthPacking=t.depthPacking,this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this}},xa=class extends yi{constructor(t){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(t)}copy(t){return super.copy(t),this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this}};function ta(s,t){return!s||s.constructor===t?s:typeof t.BYTES_PER_ELEMENT=="number"?new t(s):Array.prototype.slice.call(s)}function Rd(s){return ArrayBuffer.isView(s)&&!(s instanceof DataView)}var es=class{constructor(t,e,n,i){this.parameterPositions=t,this._cachedIndex=0,this.resultBuffer=i!==void 0?i:new e.constructor(n),this.sampleValues=e,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(t){let e=this.parameterPositions,n=this._cachedIndex,i=e[n],r=e[n-1];n:{t:{let o;e:{i:if(!(t<i)){for(let a=n+2;;){if(i===void 0){if(t<r)break i;return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===a)break;if(r=i,i=e[++n],t<i)break t}o=e.length;break e}if(!(t>=r)){let a=e[1];t<a&&(n=2,r=a);for(let l=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===l)break;if(i=r,r=e[--n-1],t>=r)break t}o=n,n=0;break e}break n}for(;n<o;){let a=n+o>>>1;t<e[a]?o=a:n=a+1}if(i=e[n],r=e[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(i===void 0)return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,i)}return this.interpolate_(n,r,t,i)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(t){let e=this.resultBuffer,n=this.sampleValues,i=this.valueSize,r=t*i;for(let o=0;o!==i;++o)e[o]=n[r+o];return e}interpolate_(){throw new Error("call to abstract method")}intervalChanged_(){}},_a=class extends es{constructor(t,e,n,i){super(t,e,n,i),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:vc,endingEnd:vc}}intervalChanged_(t,e,n){let i=this.parameterPositions,r=t-2,o=t+1,a=i[r],l=i[o];if(a===void 0)switch(this.getSettings_().endingStart){case xc:r=t,a=2*e-n;break;case _c:r=i.length-2,a=e+i[r]-i[r+1];break;default:r=t,a=n}if(l===void 0)switch(this.getSettings_().endingEnd){case xc:o=t,l=2*n-e;break;case _c:o=1,l=n+i[1]-i[0];break;default:o=t-1,l=e}let c=(n-e)*.5,h=this.valueSize;this._weightPrev=c/(e-a),this._weightNext=c/(l-n),this._offsetPrev=r*h,this._offsetNext=o*h}interpolate_(t,e,n,i){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,l=t*a,c=l-a,h=this._offsetPrev,u=this._offsetNext,d=this._weightPrev,f=this._weightNext,v=(n-e)/(i-e),y=v*v,g=y*v,m=-d*g+2*d*y-d*v,S=(1+d)*g+(-1.5-2*d)*y+(-.5+d)*v+1,E=(-1-f)*g+(1.5+f)*y+.5*v,_=f*g-f*y;for(let R=0;R!==a;++R)r[R]=m*o[h+R]+S*o[c+R]+E*o[l+R]+_*o[u+R];return r}},ya=class extends es{constructor(t,e,n,i){super(t,e,n,i)}interpolate_(t,e,n,i){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,l=t*a,c=l-a,h=(n-e)/(i-e),u=1-h;for(let d=0;d!==a;++d)r[d]=o[c+d]*u+o[l+d]*h;return r}},Ma=class extends es{constructor(t,e,n,i){super(t,e,n,i)}interpolate_(t){return this.copySampleValue_(t-1)}},yn=class{constructor(t,e,n,i){if(t===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(e===void 0||e.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+t);this.name=t,this.times=ta(e,this.TimeBufferType),this.values=ta(n,this.ValueBufferType),this.setInterpolation(i||this.DefaultInterpolation)}static toJSON(t){let e=t.constructor,n;if(e.toJSON!==this.toJSON)n=e.toJSON(t);else{n={name:t.name,times:ta(t.times,Array),values:ta(t.values,Array)};let i=t.getInterpolation();i!==t.DefaultInterpolation&&(n.interpolation=i)}return n.type=t.ValueTypeName,n}InterpolantFactoryMethodDiscrete(t){return new Ma(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodLinear(t){return new ya(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodSmooth(t){return new _a(this.times,this.values,this.getValueSize(),t)}setInterpolation(t){let e;switch(t){case _r:e=this.InterpolantFactoryMethodDiscrete;break;case ra:e=this.InterpolantFactoryMethodLinear;break;case ea:e=this.InterpolantFactoryMethodSmooth;break}if(e===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(t!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return console.warn("THREE.KeyframeTrack:",n),this}return this.createInterpolant=e,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return _r;case this.InterpolantFactoryMethodLinear:return ra;case this.InterpolantFactoryMethodSmooth:return ea}}getValueSize(){return this.values.length/this.times.length}shift(t){if(t!==0){let e=this.times;for(let n=0,i=e.length;n!==i;++n)e[n]+=t}return this}scale(t){if(t!==1){let e=this.times;for(let n=0,i=e.length;n!==i;++n)e[n]*=t}return this}trim(t,e){let n=this.times,i=n.length,r=0,o=i-1;for(;r!==i&&n[r]<t;)++r;for(;o!==-1&&n[o]>e;)--o;if(++o,r!==0||o!==i){r>=o&&(o=Math.max(o,1),r=o-1);let a=this.getValueSize();this.times=n.slice(r,o),this.values=this.values.slice(r*a,o*a)}return this}validate(){let t=!0,e=this.getValueSize();e-Math.floor(e)!==0&&(console.error("THREE.KeyframeTrack: Invalid value size in track.",this),t=!1);let n=this.times,i=this.values,r=n.length;r===0&&(console.error("THREE.KeyframeTrack: Track is empty.",this),t=!1);let o=null;for(let a=0;a!==r;a++){let l=n[a];if(typeof l=="number"&&isNaN(l)){console.error("THREE.KeyframeTrack: Time is not a valid number.",this,a,l),t=!1;break}if(o!==null&&o>l){console.error("THREE.KeyframeTrack: Out of order keys.",this,a,l,o),t=!1;break}o=l}if(i!==void 0&&Rd(i))for(let a=0,l=i.length;a!==l;++a){let c=i[a];if(isNaN(c)){console.error("THREE.KeyframeTrack: Value is not a valid number.",this,a,c),t=!1;break}}return t}optimize(){let t=this.times.slice(),e=this.values.slice(),n=this.getValueSize(),i=this.getInterpolation()===ea,r=t.length-1,o=1;for(let a=1;a<r;++a){let l=!1,c=t[a],h=t[a+1];if(c!==h&&(a!==1||c!==t[0]))if(i)l=!0;else{let u=a*n,d=u-n,f=u+n;for(let v=0;v!==n;++v){let y=e[u+v];if(y!==e[d+v]||y!==e[f+v]){l=!0;break}}}if(l){if(a!==o){t[o]=t[a];let u=a*n,d=o*n;for(let f=0;f!==n;++f)e[d+f]=e[u+f]}++o}}if(r>0){t[o]=t[r];for(let a=r*n,l=o*n,c=0;c!==n;++c)e[l+c]=e[a+c];++o}return o!==t.length?(this.times=t.slice(0,o),this.values=e.slice(0,o*n)):(this.times=t,this.values=e),this}clone(){let t=this.times.slice(),e=this.values.slice(),n=this.constructor,i=new n(this.name,t,e);return i.createInterpolant=this.createInterpolant,i}};yn.prototype.ValueTypeName="";yn.prototype.TimeBufferType=Float32Array;yn.prototype.ValueBufferType=Float32Array;yn.prototype.DefaultInterpolation=ra;var ki=class extends yn{constructor(t,e,n){super(t,e,n)}};ki.prototype.ValueTypeName="bool";ki.prototype.ValueBufferType=Array;ki.prototype.DefaultInterpolation=_r;ki.prototype.InterpolantFactoryMethodLinear=void 0;ki.prototype.InterpolantFactoryMethodSmooth=void 0;var Sa=class extends yn{constructor(t,e,n,i){super(t,e,n,i)}};Sa.prototype.ValueTypeName="color";var Ea=class extends yn{constructor(t,e,n,i){super(t,e,n,i)}};Ea.prototype.ValueTypeName="number";var wa=class extends es{constructor(t,e,n,i){super(t,e,n,i)}interpolate_(t,e,n,i){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,l=(n-e)/(i-e),c=t*a;for(let h=c+a;c!==h;c+=4)On.slerpFlat(r,0,o,c-a,o,c,l);return r}},$r=class extends yn{constructor(t,e,n,i){super(t,e,n,i)}InterpolantFactoryMethodLinear(t){return new wa(this.times,this.values,this.getValueSize(),t)}};$r.prototype.ValueTypeName="quaternion";$r.prototype.InterpolantFactoryMethodSmooth=void 0;var Hi=class extends yn{constructor(t,e,n){super(t,e,n)}};Hi.prototype.ValueTypeName="string";Hi.prototype.ValueBufferType=Array;Hi.prototype.DefaultInterpolation=_r;Hi.prototype.InterpolantFactoryMethodLinear=void 0;Hi.prototype.InterpolantFactoryMethodSmooth=void 0;var ba=class extends yn{constructor(t,e,n,i){super(t,e,n,i)}};ba.prototype.ValueTypeName="vector";var Cs={enabled:!1,files:{},add:function(s,t){this.enabled!==!1&&(this.files[s]=t)},get:function(s){if(this.enabled!==!1)return this.files[s]},remove:function(s){delete this.files[s]},clear:function(){this.files={}}},Ta=class{constructor(t,e,n){let i=this,r=!1,o=0,a=0,l,c=[];this.onStart=void 0,this.onLoad=t,this.onProgress=e,this.onError=n,this.abortController=new AbortController,this.itemStart=function(h){a++,r===!1&&i.onStart!==void 0&&i.onStart(h,o,a),r=!0},this.itemEnd=function(h){o++,i.onProgress!==void 0&&i.onProgress(h,o,a),o===a&&(r=!1,i.onLoad!==void 0&&i.onLoad())},this.itemError=function(h){i.onError!==void 0&&i.onError(h)},this.resolveURL=function(h){return l?l(h):h},this.setURLModifier=function(h){return l=h,this},this.addHandler=function(h,u){return c.push(h,u),this},this.removeHandler=function(h){let u=c.indexOf(h);return u!==-1&&c.splice(u,2),this},this.getHandler=function(h){for(let u=0,d=c.length;u<d;u+=2){let f=c[u],v=c[u+1];if(f.global&&(f.lastIndex=0),f.test(h))return v}return null},this.abort=function(){return this.abortController.abort(),this.abortController=new AbortController,this}}},Bu=new Ta,Vi=class{constructor(t){this.manager=t!==void 0?t:Bu,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={}}load(){}loadAsync(t,e){let n=this;return new Promise(function(i,r){n.load(t,i,e,r)})}parse(){}setCrossOrigin(t){return this.crossOrigin=t,this}setWithCredentials(t){return this.withCredentials=t,this}setPath(t){return this.path=t,this}setResourcePath(t){return this.resourcePath=t,this}setRequestHeader(t){return this.requestHeader=t,this}abort(){return this}};Vi.DEFAULT_MATERIAL_NAME="__DEFAULT";var pi={},Tc=class extends Error{constructor(t,e){super(t),this.response=e}},Aa=class extends Vi{constructor(t){super(t),this.mimeType="",this.responseType="",this._abortController=new AbortController}load(t,e,n,i){t===void 0&&(t=""),this.path!==void 0&&(t=this.path+t),t=this.manager.resolveURL(t);let r=Cs.get(`file:${t}`);if(r!==void 0)return this.manager.itemStart(t),setTimeout(()=>{e&&e(r),this.manager.itemEnd(t)},0),r;if(pi[t]!==void 0){pi[t].push({onLoad:e,onProgress:n,onError:i});return}pi[t]=[],pi[t].push({onLoad:e,onProgress:n,onError:i});let o=new Request(t,{headers:new Headers(this.requestHeader),credentials:this.withCredentials?"include":"same-origin",signal:typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal}),a=this.mimeType,l=this.responseType;fetch(o).then(c=>{if(c.status===200||c.status===0){if(c.status===0&&console.warn("THREE.FileLoader: HTTP Status 0 received."),typeof ReadableStream>"u"||c.body===void 0||c.body.getReader===void 0)return c;let h=pi[t],u=c.body.getReader(),d=c.headers.get("X-File-Size")||c.headers.get("Content-Length"),f=d?parseInt(d):0,v=f!==0,y=0,g=new ReadableStream({start(m){S();function S(){u.read().then(({done:E,value:_})=>{if(E)m.close();else{y+=_.byteLength;let R=new ProgressEvent("progress",{lengthComputable:v,loaded:y,total:f});for(let C=0,D=h.length;C<D;C++){let F=h[C];F.onProgress&&F.onProgress(R)}m.enqueue(_),S()}},E=>{m.error(E)})}}});return new Response(g)}else throw new Tc(`fetch for "${c.url}" responded with ${c.status}: ${c.statusText}`,c)}).then(c=>{switch(l){case"arraybuffer":return c.arrayBuffer();case"blob":return c.blob();case"document":return c.text().then(h=>new DOMParser().parseFromString(h,a));case"json":return c.json();default:if(a==="")return c.text();{let u=/charset="?([^;"\s]*)"?/i.exec(a),d=u&&u[1]?u[1].toLowerCase():void 0,f=new TextDecoder(d);return c.arrayBuffer().then(v=>f.decode(v))}}}).then(c=>{Cs.add(`file:${t}`,c);let h=pi[t];delete pi[t];for(let u=0,d=h.length;u<d;u++){let f=h[u];f.onLoad&&f.onLoad(c)}}).catch(c=>{let h=pi[t];if(h===void 0)throw this.manager.itemError(t),c;delete pi[t];for(let u=0,d=h.length;u<d;u++){let f=h[u];f.onError&&f.onError(c)}this.manager.itemError(t)}).finally(()=>{this.manager.itemEnd(t)}),this.manager.itemStart(t)}setResponseType(t){return this.responseType=t,this}setMimeType(t){return this.mimeType=t,this}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var As=new WeakMap,Ra=class extends Vi{constructor(t){super(t)}load(t,e,n,i){this.path!==void 0&&(t=this.path+t),t=this.manager.resolveURL(t);let r=this,o=Cs.get(`image:${t}`);if(o!==void 0){if(o.complete===!0)r.manager.itemStart(t),setTimeout(function(){e&&e(o),r.manager.itemEnd(t)},0);else{let u=As.get(o);u===void 0&&(u=[],As.set(o,u)),u.push({onLoad:e,onError:i})}return o}let a=Ps("img");function l(){h(),e&&e(this);let u=As.get(this)||[];for(let d=0;d<u.length;d++){let f=u[d];f.onLoad&&f.onLoad(this)}As.delete(this),r.manager.itemEnd(t)}function c(u){h(),i&&i(u),Cs.remove(`image:${t}`);let d=As.get(this)||[];for(let f=0;f<d.length;f++){let v=d[f];v.onError&&v.onError(u)}As.delete(this),r.manager.itemError(t),r.manager.itemEnd(t)}function h(){a.removeEventListener("load",l,!1),a.removeEventListener("error",c,!1)}return a.addEventListener("load",l,!1),a.addEventListener("error",c,!1),t.slice(0,5)!=="data:"&&this.crossOrigin!==void 0&&(a.crossOrigin=this.crossOrigin),Cs.add(`image:${t}`,a),r.manager.itemStart(t),a.src=t,a}};var Jr=class extends Vi{constructor(t){super(t)}load(t,e,n,i){let r=this,o=new Pr,a=new Aa(this.manager);return a.setResponseType("arraybuffer"),a.setRequestHeader(this.requestHeader),a.setPath(this.path),a.setWithCredentials(r.withCredentials),a.load(t,function(l){let c;try{c=r.parse(l)}catch(h){if(i!==void 0)i(h);else{console.error(h);return}}c.image!==void 0?o.image=c.image:c.data!==void 0&&(o.image.width=c.width,o.image.height=c.height,o.image.data=c.data),o.wrapS=c.wrapS!==void 0?c.wrapS:Jn,o.wrapT=c.wrapT!==void 0?c.wrapT:Jn,o.magFilter=c.magFilter!==void 0?c.magFilter:Le,o.minFilter=c.minFilter!==void 0?c.minFilter:Le,o.anisotropy=c.anisotropy!==void 0?c.anisotropy:1,c.colorSpace!==void 0&&(o.colorSpace=c.colorSpace),c.flipY!==void 0&&(o.flipY=c.flipY),c.format!==void 0&&(o.format=c.format),c.type!==void 0&&(o.type=c.type),c.mipmaps!==void 0&&(o.mipmaps=c.mipmaps,o.minFilter=Hn),c.mipmapCount===1&&(o.minFilter=Le),c.generateMipmaps!==void 0&&(o.generateMipmaps=c.generateMipmaps),o.needsUpdate=!0,e&&e(o,c)},n,i),o}},Kr=class extends Vi{constructor(t){super(t)}load(t,e,n,i){let r=new Ne,o=new Ra(this.manager);return o.setCrossOrigin(this.crossOrigin),o.setPath(this.path),o.load(t,function(a){r.image=a,r.needsUpdate=!0,e!==void 0&&e(r)},n,i),r}},Vs=class extends $e{constructor(t,e=1){super(),this.isLight=!0,this.type="Light",this.color=new Bt(t),this.intensity=e}dispose(){}copy(t,e){return super.copy(t,e),this.color.copy(t.color),this.intensity=t.intensity,this}toJSON(t){let e=super.toJSON(t);return e.object.color=this.color.getHex(),e.object.intensity=this.intensity,this.groundColor!==void 0&&(e.object.groundColor=this.groundColor.getHex()),this.distance!==void 0&&(e.object.distance=this.distance),this.angle!==void 0&&(e.object.angle=this.angle),this.decay!==void 0&&(e.object.decay=this.decay),this.penumbra!==void 0&&(e.object.penumbra=this.penumbra),this.shadow!==void 0&&(e.object.shadow=this.shadow.toJSON()),this.target!==void 0&&(e.object.target=this.target.uuid),e}},Qr=class extends Vs{constructor(t,e,n){super(t,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy($e.DEFAULT_UP),this.updateMatrix(),this.groundColor=new Bt(e)}copy(t,e){return super.copy(t,e),this.groundColor.copy(t.groundColor),this}},mc=new ge,Hh=new B,Vh=new B,Ca=class{constructor(t){this.camera=t,this.intensity=1,this.bias=0,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new pt(512,512),this.mapType=Mn,this.map=null,this.mapPass=null,this.matrix=new ge,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Fs,this._frameExtents=new pt(1,1),this._viewportCount=1,this._viewports=[new _e(0,0,1,1)]}getViewportCount(){return this._viewportCount}getFrustum(){return this._frustum}updateMatrices(t){let e=this.camera,n=this.matrix;Hh.setFromMatrixPosition(t.matrixWorld),e.position.copy(Hh),Vh.setFromMatrixPosition(t.target.matrixWorld),e.lookAt(Vh),e.updateMatrixWorld(),mc.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),this._frustum.setFromProjectionMatrix(mc,e.coordinateSystem,e.reversedDepth),e.reversedDepth?n.set(.5,0,0,.5,0,.5,0,.5,0,0,1,0,0,0,0,1):n.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1),n.multiply(mc)}getViewport(t){return this._viewports[t]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(t){return this.camera=t.camera.clone(),this.intensity=t.intensity,this.bias=t.bias,this.radius=t.radius,this.autoUpdate=t.autoUpdate,this.needsUpdate=t.needsUpdate,this.normalBias=t.normalBias,this.blurSamples=t.blurSamples,this.mapSize.copy(t.mapSize),this}clone(){return new this.constructor().copy(this)}toJSON(){let t={};return this.intensity!==1&&(t.intensity=this.intensity),this.bias!==0&&(t.bias=this.bias),this.normalBias!==0&&(t.normalBias=this.normalBias),this.radius!==1&&(t.radius=this.radius),(this.mapSize.x!==512||this.mapSize.y!==512)&&(t.mapSize=this.mapSize.toArray()),t.camera=this.camera.toJSON(!1).object,delete t.camera.matrix,t}},Ac=class extends Ca{constructor(){super(new Ge(50,1,.5,500)),this.isSpotLightShadow=!0,this.focus=1,this.aspect=1}updateMatrices(t){let e=this.camera,n=Sr*2*t.angle*this.focus,i=this.mapSize.width/this.mapSize.height*this.aspect,r=t.distance||e.far;(n!==e.fov||i!==e.aspect||r!==e.far)&&(e.fov=n,e.aspect=i,e.far=r,e.updateProjectionMatrix()),super.updateMatrices(t)}copy(t){return super.copy(t),this.focus=t.focus,this}},pn=class extends Vs{constructor(t,e,n=0,i=Math.PI/3,r=0,o=2){super(t,e),this.isSpotLight=!0,this.type="SpotLight",this.position.copy($e.DEFAULT_UP),this.updateMatrix(),this.target=new $e,this.distance=n,this.angle=i,this.penumbra=r,this.decay=o,this.map=null,this.shadow=new Ac}get power(){return this.intensity*Math.PI}set power(t){this.intensity=t/Math.PI}dispose(){this.shadow.dispose()}copy(t,e){return super.copy(t,e),this.distance=t.distance,this.angle=t.angle,this.penumbra=t.penumbra,this.decay=t.decay,this.target=t.target.clone(),this.shadow=t.shadow.clone(),this}},Gh=new ge,mr=new B,gc=new B,Rc=class extends Ca{constructor(){super(new Ge(90,1,.5,500)),this.isPointLightShadow=!0,this._frameExtents=new pt(4,2),this._viewportCount=6,this._viewports=[new _e(2,1,1,1),new _e(0,1,1,1),new _e(3,1,1,1),new _e(1,1,1,1),new _e(3,0,1,1),new _e(1,0,1,1)],this._cubeDirections=[new B(1,0,0),new B(-1,0,0),new B(0,0,1),new B(0,0,-1),new B(0,1,0),new B(0,-1,0)],this._cubeUps=[new B(0,1,0),new B(0,1,0),new B(0,1,0),new B(0,1,0),new B(0,0,1),new B(0,0,-1)]}updateMatrices(t,e=0){let n=this.camera,i=this.matrix,r=t.distance||n.far;r!==n.far&&(n.far=r,n.updateProjectionMatrix()),mr.setFromMatrixPosition(t.matrixWorld),n.position.copy(mr),gc.copy(n.position),gc.add(this._cubeDirections[e]),n.up.copy(this._cubeUps[e]),n.lookAt(gc),n.updateMatrixWorld(),i.makeTranslation(-mr.x,-mr.y,-mr.z),Gh.multiplyMatrices(n.projectionMatrix,n.matrixWorldInverse),this._frustum.setFromProjectionMatrix(Gh,n.coordinateSystem,n.reversedDepth)}},ns=class extends Vs{constructor(t,e,n=0,i=2){super(t,e),this.isPointLight=!0,this.type="PointLight",this.distance=n,this.decay=i,this.shadow=new Rc}get power(){return this.intensity*4*Math.PI}set power(t){this.intensity=t/(4*Math.PI)}dispose(){this.shadow.dispose()}copy(t,e){return super.copy(t,e),this.distance=t.distance,this.decay=t.decay,this.shadow=t.shadow.clone(),this}},Ia=class extends Ki{constructor(t=-1,e=1,n=1,i=-1,r=.1,o=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=t,this.right=e,this.top=n,this.bottom=i,this.near=r,this.far=o,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.left=t.left,this.right=t.right,this.top=t.top,this.bottom=t.bottom,this.near=t.near,this.far=t.far,this.zoom=t.zoom,this.view=t.view===null?null:Object.assign({},t.view),this}setViewOffset(t,e,n,i,r,o){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=i,this.view.width=r,this.view.height=o,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=(this.right-this.left)/(2*this.zoom),e=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,i=(this.top+this.bottom)/2,r=n-t,o=n+t,a=i+e,l=i-e;if(this.view!==null&&this.view.enabled){let c=(this.right-this.left)/this.view.fullWidth/this.zoom,h=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=c*this.view.offsetX,o=r+c*this.view.width,a-=h*this.view.offsetY,l=a-h*this.view.height}this.projectionMatrix.makeOrthographic(r,o,a,l,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.zoom=this.zoom,e.object.left=this.left,e.object.right=this.right,e.object.top=this.top,e.object.bottom=this.bottom,e.object.near=this.near,e.object.far=this.far,this.view!==null&&(e.object.view=Object.assign({},this.view)),e}};var jr=class extends Ae{constructor(){super(),this.isInstancedBufferGeometry=!0,this.type="InstancedBufferGeometry",this.instanceCount=1/0}copy(t){return super.copy(t),this.instanceCount=t.instanceCount,this}toJSON(){let t=super.toJSON();return t.instanceCount=this.instanceCount,t.isInstancedBufferGeometry=!0,t}};var Pa=class extends Ge{constructor(t=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=t}};var qc="\\[\\]\\.:\\/",Cd=new RegExp("["+qc+"]","g"),Yc="[^"+qc+"]",Id="[^"+qc.replace("\\.","")+"]",Pd=/((?:WC+[\/:])*)/.source.replace("WC",Yc),Dd=/(WCOD+)?/.source.replace("WCOD",Id),Ld=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Yc),Ud=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Yc),Nd=new RegExp("^"+Pd+Dd+Ld+Ud+"$"),Fd=["material","materials","bones","map"],Cc=class{constructor(t,e,n){let i=n||Ee.parseTrackName(e);this._targetGroup=t,this._bindings=t.subscribe_(e,i)}getValue(t,e){this.bind();let n=this._targetGroup.nCachedObjects_,i=this._bindings[n];i!==void 0&&i.getValue(t,e)}setValue(t,e){let n=this._bindings;for(let i=this._targetGroup.nCachedObjects_,r=n.length;i!==r;++i)n[i].setValue(t,e)}bind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].bind()}unbind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].unbind()}},Ee=class s{constructor(t,e,n){this.path=e,this.parsedPath=n||s.parseTrackName(e),this.node=s.findNode(t,this.parsedPath.nodeName),this.rootNode=t,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(t,e,n){return t&&t.isAnimationObjectGroup?new s.Composite(t,e,n):new s(t,e,n)}static sanitizeNodeName(t){return t.replace(/\s/g,"_").replace(Cd,"")}static parseTrackName(t){let e=Nd.exec(t);if(e===null)throw new Error("PropertyBinding: Cannot parse trackName: "+t);let n={nodeName:e[2],objectName:e[3],objectIndex:e[4],propertyName:e[5],propertyIndex:e[6]},i=n.nodeName&&n.nodeName.lastIndexOf(".");if(i!==void 0&&i!==-1){let r=n.nodeName.substring(i+1);Fd.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,i),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("PropertyBinding: can not parse propertyName from trackName: "+t);return n}static findNode(t,e){if(e===void 0||e===""||e==="."||e===-1||e===t.name||e===t.uuid)return t;if(t.skeleton){let n=t.skeleton.getBoneByName(e);if(n!==void 0)return n}if(t.children){let n=function(r){for(let o=0;o<r.length;o++){let a=r[o];if(a.name===e||a.uuid===e)return a;let l=n(a.children);if(l)return l}return null},i=n(t.children);if(i)return i}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(t,e){t[e]=this.targetObject[this.propertyName]}_getValue_array(t,e){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)t[e++]=n[i]}_getValue_arrayElement(t,e){t[e]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(t,e){this.resolvedProperty.toArray(t,e)}_setValue_direct(t,e){this.targetObject[this.propertyName]=t[e]}_setValue_direct_setNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(t,e){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=t[e++]}_setValue_array_setNeedsUpdate(t,e){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=t[e++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(t,e){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=t[e++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(t,e){this.resolvedProperty[this.propertyIndex]=t[e]}_setValue_arrayElement_setNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(t,e){this.resolvedProperty.fromArray(t,e)}_setValue_fromArray_setNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(t,e){this.bind(),this.getValue(t,e)}_setValue_unbound(t,e){this.bind(),this.setValue(t,e)}bind(){let t=this.node,e=this.parsedPath,n=e.objectName,i=e.propertyName,r=e.propertyIndex;if(t||(t=s.findNode(this.rootNode,e.nodeName),this.node=t),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!t){console.warn("THREE.PropertyBinding: No target node found for track: "+this.path+".");return}if(n){let c=e.objectIndex;switch(n){case"materials":if(!t.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.materials){console.error("THREE.PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}t=t.material.materials;break;case"bones":if(!t.skeleton){console.error("THREE.PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}t=t.skeleton.bones;for(let h=0;h<t.length;h++)if(t[h].name===c){c=h;break}break;case"map":if("map"in t){t=t.map;break}if(!t.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.map){console.error("THREE.PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}t=t.material.map;break;default:if(t[n]===void 0){console.error("THREE.PropertyBinding: Can not bind to objectName of node undefined.",this);return}t=t[n]}if(c!==void 0){if(t[c]===void 0){console.error("THREE.PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,t);return}t=t[c]}}let o=t[i];if(o===void 0){let c=e.nodeName;console.error("THREE.PropertyBinding: Trying to update property for track: "+c+"."+i+" but it wasn't found.",t);return}let a=this.Versioning.None;this.targetObject=t,t.isMaterial===!0?a=this.Versioning.NeedsUpdate:t.isObject3D===!0&&(a=this.Versioning.MatrixWorldNeedsUpdate);let l=this.BindingType.Direct;if(r!==void 0){if(i==="morphTargetInfluences"){if(!t.geometry){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!t.geometry.morphAttributes){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}t.morphTargetDictionary[r]!==void 0&&(r=t.morphTargetDictionary[r])}l=this.BindingType.ArrayElement,this.resolvedProperty=o,this.propertyIndex=r}else o.fromArray!==void 0&&o.toArray!==void 0?(l=this.BindingType.HasFromToArray,this.resolvedProperty=o):Array.isArray(o)?(l=this.BindingType.EntireArray,this.resolvedProperty=o):this.propertyName=i;this.getValue=this.GetterByBindingType[l],this.setValue=this.SetterByBindingTypeAndVersioning[l][a]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};Ee.Composite=Cc;Ee.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};Ee.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};Ee.prototype.GetterByBindingType=[Ee.prototype._getValue_direct,Ee.prototype._getValue_array,Ee.prototype._getValue_arrayElement,Ee.prototype._getValue_toArray];Ee.prototype.SetterByBindingTypeAndVersioning=[[Ee.prototype._setValue_direct,Ee.prototype._setValue_direct_setNeedsUpdate,Ee.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[Ee.prototype._setValue_array,Ee.prototype._setValue_array_setNeedsUpdate,Ee.prototype._setValue_array_setMatrixWorldNeedsUpdate],[Ee.prototype._setValue_arrayElement,Ee.prototype._setValue_arrayElement_setNeedsUpdate,Ee.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[Ee.prototype._setValue_fromArray,Ee.prototype._setValue_fromArray_setNeedsUpdate,Ee.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var kv=new Float32Array(1);var is=class{constructor(t=1,e=0,n=0){this.radius=t,this.phi=e,this.theta=n}set(t,e,n){return this.radius=t,this.phi=e,this.theta=n,this}copy(t){return this.radius=t.radius,this.phi=t.phi,this.theta=t.theta,this}makeSafe(){return this.phi=oe(this.phi,1e-6,Math.PI-1e-6),this}setFromVector3(t){return this.setFromCartesianCoords(t.x,t.y,t.z)}setFromCartesianCoords(t,e,n){return this.radius=Math.sqrt(t*t+e*e+n*n),this.radius===0?(this.theta=0,this.phi=0):(this.theta=Math.atan2(t,n),this.phi=Math.acos(oe(e/this.radius,-1,1))),this}clone(){return new this.constructor().copy(this)}};function Zc(s,t,e,n){let i=Od(n);switch(e){case zc:return s*t;case bi:return s*t/i.components*i.byteLength;case Xa:return s*t/i.components*i.byteLength;case Ti:return s*t*2/i.components*i.byteLength;case qa:return s*t*2/i.components*i.byteLength;case kc:return s*t*3/i.components*i.byteLength;case Be:return s*t*4/i.components*i.byteLength;case Ya:return s*t*4/i.components*i.byteLength;case io:case so:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*8;case ro:case oo:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*16;case $a:case Ka:return Math.max(s,16)*Math.max(t,8)/4;case Za:case Ja:return Math.max(s,8)*Math.max(t,8)/2;case Qa:case ja:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*8;case tl:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*16;case el:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*16;case nl:return Math.floor((s+4)/5)*Math.floor((t+3)/4)*16;case il:return Math.floor((s+4)/5)*Math.floor((t+4)/5)*16;case sl:return Math.floor((s+5)/6)*Math.floor((t+4)/5)*16;case rl:return Math.floor((s+5)/6)*Math.floor((t+5)/6)*16;case ol:return Math.floor((s+7)/8)*Math.floor((t+4)/5)*16;case al:return Math.floor((s+7)/8)*Math.floor((t+5)/6)*16;case ll:return Math.floor((s+7)/8)*Math.floor((t+7)/8)*16;case cl:return Math.floor((s+9)/10)*Math.floor((t+4)/5)*16;case hl:return Math.floor((s+9)/10)*Math.floor((t+5)/6)*16;case ul:return Math.floor((s+9)/10)*Math.floor((t+7)/8)*16;case fl:return Math.floor((s+9)/10)*Math.floor((t+9)/10)*16;case dl:return Math.floor((s+11)/12)*Math.floor((t+9)/10)*16;case pl:return Math.floor((s+11)/12)*Math.floor((t+11)/12)*16;case ml:case gl:case vl:return Math.ceil(s/4)*Math.ceil(t/4)*16;case xl:case _l:return Math.ceil(s/4)*Math.ceil(t/4)*8;case yl:case Ml:return Math.ceil(s/4)*Math.ceil(t/4)*16}throw new Error(`Unable to determine texture byte length for ${e} format.`)}function Od(s){switch(s){case Mn:case Nc:return{byteLength:1,components:1};case Ws:case Fc:case mn:return{byteLength:2,components:1};case Ga:case Wa:return{byteLength:2,components:4};case ti:case Va:case ln:return{byteLength:4,components:1};case Oc:case Bc:return{byteLength:4,components:3}}throw new Error(`Unknown texture type ${s}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"180"}}));typeof window<"u"&&(window.__THREE__?console.warn("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="180");function cf(){let s=null,t=!1,e=null,n=null;function i(r,o){e(r,o),n=s.requestAnimationFrame(i)}return{start:function(){t!==!0&&e!==null&&(n=s.requestAnimationFrame(i),t=!0)},stop:function(){s.cancelAnimationFrame(n),t=!1},setAnimationLoop:function(r){e=r},setContext:function(r){s=r}}}function zd(s){let t=new WeakMap;function e(a,l){let c=a.array,h=a.usage,u=c.byteLength,d=s.createBuffer();s.bindBuffer(l,d),s.bufferData(l,c,h),a.onUploadCallback();let f;if(c instanceof Float32Array)f=s.FLOAT;else if(typeof Float16Array<"u"&&c instanceof Float16Array)f=s.HALF_FLOAT;else if(c instanceof Uint16Array)a.isFloat16BufferAttribute?f=s.HALF_FLOAT:f=s.UNSIGNED_SHORT;else if(c instanceof Int16Array)f=s.SHORT;else if(c instanceof Uint32Array)f=s.UNSIGNED_INT;else if(c instanceof Int32Array)f=s.INT;else if(c instanceof Int8Array)f=s.BYTE;else if(c instanceof Uint8Array)f=s.UNSIGNED_BYTE;else if(c instanceof Uint8ClampedArray)f=s.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+c);return{buffer:d,type:f,bytesPerElement:c.BYTES_PER_ELEMENT,version:a.version,size:u}}function n(a,l,c){let h=l.array,u=l.updateRanges;if(s.bindBuffer(c,a),u.length===0)s.bufferSubData(c,0,h);else{u.sort((f,v)=>f.start-v.start);let d=0;for(let f=1;f<u.length;f++){let v=u[d],y=u[f];y.start<=v.start+v.count+1?v.count=Math.max(v.count,y.start+y.count-v.start):(++d,u[d]=y)}u.length=d+1;for(let f=0,v=u.length;f<v;f++){let y=u[f];s.bufferSubData(c,y.start*h.BYTES_PER_ELEMENT,h,y.start,y.count)}l.clearUpdateRanges()}l.onUploadCallback()}function i(a){return a.isInterleavedBufferAttribute&&(a=a.data),t.get(a)}function r(a){a.isInterleavedBufferAttribute&&(a=a.data);let l=t.get(a);l&&(s.deleteBuffer(l.buffer),t.delete(a))}function o(a,l){if(a.isInterleavedBufferAttribute&&(a=a.data),a.isGLBufferAttribute){let h=t.get(a);(!h||h.version<a.version)&&t.set(a,{buffer:a.buffer,type:a.type,bytesPerElement:a.elementSize,version:a.version});return}let c=t.get(a);if(c===void 0)t.set(a,e(a,l));else if(c.version<a.version){if(c.size!==a.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(c.buffer,a,l),c.version=a.version}}return{get:i,remove:r,update:o}}var kd=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,Hd=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,Vd=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,Gd=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Wd=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,Xd=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,qd=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	reflectedLight.indirectDiffuse *= ambientOcclusion;
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( USE_ENVMAP ) && defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		reflectedLight.indirectSpecular *= computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
	#endif
#endif`,Yd=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,Zd=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec3 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 ).rgb;
	}
#endif`,$d=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,Jd=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,Kd=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,Qd=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,jd=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,tp=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,ep=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,np=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,ip=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,sp=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,rp=`#if defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#elif defined( USE_COLOR )
	diffuseColor.rgb *= vColor;
#endif`,op=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR )
	varying vec3 vColor;
#endif`,ap=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec3 vColor;
#endif`,lp=`#if defined( USE_COLOR_ALPHA )
	vColor = vec4( 1.0 );
#elif defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec3( 1.0 );
#endif
#ifdef USE_COLOR
	vColor *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.xyz *= instanceColor.xyz;
#endif
#ifdef USE_BATCHING_COLOR
	vec3 batchingColor = getBatchingColor( getIndirectIndex( gl_DrawID ) );
	vColor.xyz *= batchingColor.xyz;
#endif`,cp=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
vec3 inverseTransformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( vec4( dir, 0.0 ) * matrix ).xyz );
}
mat3 transposeMat3( const in mat3 m ) {
	mat3 tmp;
	tmp[ 0 ] = vec3( m[ 0 ].x, m[ 1 ].x, m[ 2 ].x );
	tmp[ 1 ] = vec3( m[ 0 ].y, m[ 1 ].y, m[ 2 ].y );
	tmp[ 2 ] = vec3( m[ 0 ].z, m[ 1 ].z, m[ 2 ].z );
	return tmp;
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,hp=`#ifdef ENVMAP_TYPE_CUBE_UV
	#define cubeUV_minMipLevel 4.0
	#define cubeUV_minTileSize 16.0
	float getFace( vec3 direction ) {
		vec3 absDirection = abs( direction );
		float face = - 1.0;
		if ( absDirection.x > absDirection.z ) {
			if ( absDirection.x > absDirection.y )
				face = direction.x > 0.0 ? 0.0 : 3.0;
			else
				face = direction.y > 0.0 ? 1.0 : 4.0;
		} else {
			if ( absDirection.z > absDirection.y )
				face = direction.z > 0.0 ? 2.0 : 5.0;
			else
				face = direction.y > 0.0 ? 1.0 : 4.0;
		}
		return face;
	}
	vec2 getUV( vec3 direction, float face ) {
		vec2 uv;
		if ( face == 0.0 ) {
			uv = vec2( direction.z, direction.y ) / abs( direction.x );
		} else if ( face == 1.0 ) {
			uv = vec2( - direction.x, - direction.z ) / abs( direction.y );
		} else if ( face == 2.0 ) {
			uv = vec2( - direction.x, direction.y ) / abs( direction.z );
		} else if ( face == 3.0 ) {
			uv = vec2( - direction.z, direction.y ) / abs( direction.x );
		} else if ( face == 4.0 ) {
			uv = vec2( - direction.x, direction.z ) / abs( direction.y );
		} else {
			uv = vec2( direction.x, direction.y ) / abs( direction.z );
		}
		return 0.5 * ( uv + 1.0 );
	}
	vec3 bilinearCubeUV( sampler2D envMap, vec3 direction, float mipInt ) {
		float face = getFace( direction );
		float filterInt = max( cubeUV_minMipLevel - mipInt, 0.0 );
		mipInt = max( mipInt, cubeUV_minMipLevel );
		float faceSize = exp2( mipInt );
		highp vec2 uv = getUV( direction, face ) * ( faceSize - 2.0 ) + 1.0;
		if ( face > 2.0 ) {
			uv.y += faceSize;
			face -= 3.0;
		}
		uv.x += face * faceSize;
		uv.x += filterInt * 3.0 * cubeUV_minTileSize;
		uv.y += 4.0 * ( exp2( CUBEUV_MAX_MIP ) - faceSize );
		uv.x *= CUBEUV_TEXEL_WIDTH;
		uv.y *= CUBEUV_TEXEL_HEIGHT;
		#ifdef texture2DGradEXT
			return texture2DGradEXT( envMap, uv, vec2( 0.0 ), vec2( 0.0 ) ).rgb;
		#else
			return texture2D( envMap, uv ).rgb;
		#endif
	}
	#define cubeUV_r0 1.0
	#define cubeUV_m0 - 2.0
	#define cubeUV_r1 0.8
	#define cubeUV_m1 - 1.0
	#define cubeUV_r4 0.4
	#define cubeUV_m4 2.0
	#define cubeUV_r5 0.305
	#define cubeUV_m5 3.0
	#define cubeUV_r6 0.21
	#define cubeUV_m6 4.0
	float roughnessToMip( float roughness ) {
		float mip = 0.0;
		if ( roughness >= cubeUV_r1 ) {
			mip = ( cubeUV_r0 - roughness ) * ( cubeUV_m1 - cubeUV_m0 ) / ( cubeUV_r0 - cubeUV_r1 ) + cubeUV_m0;
		} else if ( roughness >= cubeUV_r4 ) {
			mip = ( cubeUV_r1 - roughness ) * ( cubeUV_m4 - cubeUV_m1 ) / ( cubeUV_r1 - cubeUV_r4 ) + cubeUV_m1;
		} else if ( roughness >= cubeUV_r5 ) {
			mip = ( cubeUV_r4 - roughness ) * ( cubeUV_m5 - cubeUV_m4 ) / ( cubeUV_r4 - cubeUV_r5 ) + cubeUV_m4;
		} else if ( roughness >= cubeUV_r6 ) {
			mip = ( cubeUV_r5 - roughness ) * ( cubeUV_m6 - cubeUV_m5 ) / ( cubeUV_r5 - cubeUV_r6 ) + cubeUV_m5;
		} else {
			mip = - 2.0 * log2( 1.16 * roughness );		}
		return mip;
	}
	vec4 textureCubeUV( sampler2D envMap, vec3 sampleDir, float roughness ) {
		float mip = clamp( roughnessToMip( roughness ), cubeUV_m0, CUBEUV_MAX_MIP );
		float mipF = fract( mip );
		float mipInt = floor( mip );
		vec3 color0 = bilinearCubeUV( envMap, sampleDir, mipInt );
		if ( mipF == 0.0 ) {
			return vec4( color0, 1.0 );
		} else {
			vec3 color1 = bilinearCubeUV( envMap, sampleDir, mipInt + 1.0 );
			return vec4( mix( color0, color1, mipF ), 1.0 );
		}
	}
#endif`,up=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
	#ifdef FLIP_SIDED
		transformedTangent = - transformedTangent;
	#endif
#endif`,fp=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,dp=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,pp=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,mp=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,gp="gl_FragColor = linearToOutputTexel( gl_FragColor );",vp=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,xp=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = inverseTransformDirection( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * vec3( flipEnvMap * reflectVec.x, reflectVec.yz ) );
	#else
		vec4 envColor = vec4( 0.0 );
	#endif
	#ifdef ENVMAP_BLENDING_MULTIPLY
		outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
	#elif defined( ENVMAP_BLENDING_MIX )
		outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
	#elif defined( ENVMAP_BLENDING_ADD )
		outgoingLight += envColor.xyz * specularStrength * reflectivity;
	#endif
#endif`,_p=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform float flipEnvMap;
	uniform mat3 envMapRotation;
	#ifdef ENVMAP_TYPE_CUBE
		uniform samplerCube envMap;
	#else
		uniform sampler2D envMap;
	#endif
	
#endif`,yp=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,Mp=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,Sp=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = inverseTransformDirection( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,Ep=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,wp=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,bp=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,Tp=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,Ap=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( texture2D( gradientMap, coord ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,Rp=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,Cp=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,Ip=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,Pp=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
#if defined( USE_LIGHT_PROBES )
	uniform vec3 lightProbe[ 9 ];
#endif
vec3 shGetIrradianceAt( in vec3 normal, in vec3 shCoefficients[ 9 ] ) {
	float x = normal.x, y = normal.y, z = normal.z;
	vec3 result = shCoefficients[ 0 ] * 0.886227;
	result += shCoefficients[ 1 ] * 2.0 * 0.511664 * y;
	result += shCoefficients[ 2 ] * 2.0 * 0.511664 * z;
	result += shCoefficients[ 3 ] * 2.0 * 0.511664 * x;
	result += shCoefficients[ 4 ] * 2.0 * 0.429043 * x * y;
	result += shCoefficients[ 5 ] * 2.0 * 0.429043 * y * z;
	result += shCoefficients[ 6 ] * ( 0.743125 * z * z - 0.247708 );
	result += shCoefficients[ 7 ] * 2.0 * 0.429043 * x * z;
	result += shCoefficients[ 8 ] * 0.429043 * ( x * x - y * y );
	return result;
}
vec3 getLightProbeIrradiance( const in vec3 lightProbe[ 9 ], const in vec3 normal ) {
	vec3 worldNormal = inverseTransformDirection( normal, viewMatrix );
	vec3 irradiance = shGetIrradianceAt( worldNormal, lightProbe );
	return irradiance;
}
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
#endif`,Dp=`#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_CUBE_UV
			vec3 worldNormal = inverseTransformDirection( normal, viewMatrix );
			vec4 envMapColor = textureCubeUV( envMap, envMapRotation * worldNormal, 1.0 );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_CUBE_UV
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, roughness * roughness) );
			reflectVec = inverseTransformDirection( reflectVec, viewMatrix );
			vec4 envMapColor = textureCubeUV( envMap, envMapRotation * reflectVec, roughness );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_CUBE_UV
				vec3 bentNormal = cross( bitangent, viewDir );
				bentNormal = normalize( cross( bentNormal, bitangent ) );
				bentNormal = normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
				return getIBLRadiance( viewDir, bentNormal, roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
#endif`,Lp=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,Up=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,Np=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,Fp=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,Op=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb * ( 1.0 - metalnessFactor );
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.0525 );material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = mix( min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = mix( vec3( 0.04 ), diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.0525 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.07, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,Bp=`struct PhysicalMaterial {
	vec3 diffuseColor;
	float roughness;
	vec3 specularColor;
	float specularF90;
	float dispersion;
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		float v = 0.5 / ( gv + gl );
		return saturate(v);
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = material.clearcoatRoughness;
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColor;
	float f90 = material.specularF90;
	float roughness = material.roughness;
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float V = V_GGX_SmithCorrelated_Anisotropic( material.alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( material.alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transposeMat3( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float a = roughness < 0.25 ? -339.2 * r2 + 161.4 * roughness - 25.9 : -8.48 * r2 + 14.3 * roughness - 9.95;
	float b = roughness < 0.25 ? 44.0 * r2 - 23.7 * roughness + 3.26 : 1.97 * r2 - 3.27 * roughness + 0.72;
	float DG = exp( a * dotNV + b ) + ( roughness < 0.25 ? 0.0 : 0.1 * ( roughness - 0.25 ) );
	return saturate( DG * RECIPROCAL_PI );
}
vec2 DFGApprox( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	const vec4 c0 = vec4( - 1, - 0.0275, - 0.572, 0.022 );
	const vec4 c1 = vec4( 1, 0.0425, 1.04, - 0.04 );
	vec4 r = roughness * c0 + c1;
	float a004 = min( r.x * r.x, exp2( - 9.28 * dotNV ) ) * r.x + r.y;
	vec2 fab = vec2( - 1.04, 1.04 ) * a004 + r.zw;
	return fab;
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	vec2 fab = DFGApprox( normal, viewDir, roughness );
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, const in float roughness, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	vec2 fab = DFGApprox( normal, viewDir, roughness );
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = texture2D( ltc_1, uv );
		vec4 t2 = texture2D( ltc_2, uv );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColor * t2.x + ( vec3( 1.0 ) - material.specularColor ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseColor * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
	#endif
	reflectedLight.directSpecular += irradiance * BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 irradiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	#ifdef USE_SHEEN
		sheenSpecularIndirect += irradiance * material.sheenColor * IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
	#endif
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	vec3 cosineWeightedIrradiance = irradiance * RECIPROCAL_PI;
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( geometryNormal, geometryViewDir, material.specularColor, material.specularF90, material.iridescence, material.iridescenceFresnel, material.roughness, singleScattering, multiScattering );
	#else
		computeMultiscattering( geometryNormal, geometryViewDir, material.specularColor, material.specularF90, material.roughness, singleScattering, multiScattering );
	#endif
	vec3 totalScattering = singleScattering + multiScattering;
	vec3 diffuse = material.diffuseColor * ( 1.0 - max( max( totalScattering.r, totalScattering.g ), totalScattering.b ) );
	reflectedLight.indirectSpecular += radiance * singleScattering;
	reflectedLight.indirectSpecular += multiScattering * cosineWeightedIrradiance;
	reflectedLight.indirectDiffuse += diffuse * cosineWeightedIrradiance;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}`,zp=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		material.iridescenceFresnel = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		material.iridescenceF0 = Schlick_to_F0( material.iridescenceFresnel, 1.0, dotNVi );
	}
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 iblIrradiance = vec3( 0.0 );
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if defined( USE_LIGHT_PROBES )
		irradiance += getLightProbeIrradiance( lightProbe, geometryNormal );
	#endif
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	vec3 radiance = vec3( 0.0 );
	vec3 clearcoatRadiance = vec3( 0.0 );
#endif`,kp=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( STANDARD ) && defined( ENVMAP_TYPE_CUBE_UV )
		iblIrradiance += getIBLIrradiance( geometryNormal );
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		radiance += getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,Hp=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, iblIrradiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,Vp=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,Gp=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Wp=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Xp=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,qp=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,Yp=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,Zp=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,$p=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Jp=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,Kp=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,Qp=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,jp=`#if defined( USE_MORPHCOLORS )
	vColor *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,tm=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,em=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,nm=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,im=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#if defined( DOUBLE_SIDED ) && ! defined( FLAT_SHADED )
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#if defined( DOUBLE_SIDED ) && ! defined( FLAT_SHADED )
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,sm=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,rm=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,om=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,am=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
	#endif
#endif`,lm=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,cm=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,hm=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,um=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,fm=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,dm=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,pm=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	return depth * ( near - far ) - near;
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	return ( near * far ) / ( ( far - near ) * depth - far );
}`,mm=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,gm=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,vm=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,xm=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,_m=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,ym=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,Mm=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform sampler2D pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	float texture2DCompare( sampler2D depths, vec2 uv, float compare ) {
		float depth = unpackRGBAToDepth( texture2D( depths, uv ) );
		#ifdef USE_REVERSED_DEPTH_BUFFER
			return step( depth, compare );
		#else
			return step( compare, depth );
		#endif
	}
	vec2 texture2DDistribution( sampler2D shadow, vec2 uv ) {
		return unpackRGBATo2Half( texture2D( shadow, uv ) );
	}
	float VSMShadow( sampler2D shadow, vec2 uv, float compare ) {
		float occlusion = 1.0;
		vec2 distribution = texture2DDistribution( shadow, uv );
		#ifdef USE_REVERSED_DEPTH_BUFFER
			float hard_shadow = step( distribution.x, compare );
		#else
			float hard_shadow = step( compare, distribution.x );
		#endif
		if ( hard_shadow != 1.0 ) {
			float distance = compare - distribution.x;
			float variance = max( 0.00000, distribution.y * distribution.y );
			float softness_probability = variance / (variance + distance * distance );			softness_probability = clamp( ( softness_probability - 0.3 ) / ( 0.95 - 0.3 ), 0.0, 1.0 );			occlusion = clamp( max( hard_shadow, softness_probability ), 0.0, 1.0 );
		}
		return occlusion;
	}
	float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
		float shadow = 1.0;
		shadowCoord.xyz /= shadowCoord.w;
		shadowCoord.z += shadowBias;
		bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
		bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
		if ( frustumTest ) {
		#if defined( SHADOWMAP_TYPE_PCF )
			vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
			float dx0 = - texelSize.x * shadowRadius;
			float dy0 = - texelSize.y * shadowRadius;
			float dx1 = + texelSize.x * shadowRadius;
			float dy1 = + texelSize.y * shadowRadius;
			float dx2 = dx0 / 2.0;
			float dy2 = dy0 / 2.0;
			float dx3 = dx1 / 2.0;
			float dy3 = dy1 / 2.0;
			shadow = (
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx0, dy0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx1, dy0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx2, dy2 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy2 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx3, dy2 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx0, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx2, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy, shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx3, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx1, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx2, dy3 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy3 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx3, dy3 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx0, dy1 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy1 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx1, dy1 ), shadowCoord.z )
			) * ( 1.0 / 17.0 );
		#elif defined( SHADOWMAP_TYPE_PCF_SOFT )
			vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
			float dx = texelSize.x;
			float dy = texelSize.y;
			vec2 uv = shadowCoord.xy;
			vec2 f = fract( uv * shadowMapSize + 0.5 );
			uv -= f * texelSize;
			shadow = (
				texture2DCompare( shadowMap, uv, shadowCoord.z ) +
				texture2DCompare( shadowMap, uv + vec2( dx, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, uv + vec2( 0.0, dy ), shadowCoord.z ) +
				texture2DCompare( shadowMap, uv + texelSize, shadowCoord.z ) +
				mix( texture2DCompare( shadowMap, uv + vec2( -dx, 0.0 ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, 0.0 ), shadowCoord.z ),
					 f.x ) +
				mix( texture2DCompare( shadowMap, uv + vec2( -dx, dy ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, dy ), shadowCoord.z ),
					 f.x ) +
				mix( texture2DCompare( shadowMap, uv + vec2( 0.0, -dy ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( 0.0, 2.0 * dy ), shadowCoord.z ),
					 f.y ) +
				mix( texture2DCompare( shadowMap, uv + vec2( dx, -dy ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( dx, 2.0 * dy ), shadowCoord.z ),
					 f.y ) +
				mix( mix( texture2DCompare( shadowMap, uv + vec2( -dx, -dy ), shadowCoord.z ),
						  texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, -dy ), shadowCoord.z ),
						  f.x ),
					 mix( texture2DCompare( shadowMap, uv + vec2( -dx, 2.0 * dy ), shadowCoord.z ),
						  texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, 2.0 * dy ), shadowCoord.z ),
						  f.x ),
					 f.y )
			) * ( 1.0 / 9.0 );
		#elif defined( SHADOWMAP_TYPE_VSM )
			shadow = VSMShadow( shadowMap, shadowCoord.xy, shadowCoord.z );
		#else
			shadow = texture2DCompare( shadowMap, shadowCoord.xy, shadowCoord.z );
		#endif
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	vec2 cubeToUV( vec3 v, float texelSizeY ) {
		vec3 absV = abs( v );
		float scaleToCube = 1.0 / max( absV.x, max( absV.y, absV.z ) );
		absV *= scaleToCube;
		v *= scaleToCube * ( 1.0 - 2.0 * texelSizeY );
		vec2 planar = v.xy;
		float almostATexel = 1.5 * texelSizeY;
		float almostOne = 1.0 - almostATexel;
		if ( absV.z >= almostOne ) {
			if ( v.z > 0.0 )
				planar.x = 4.0 - v.x;
		} else if ( absV.x >= almostOne ) {
			float signX = sign( v.x );
			planar.x = v.z * signX + 2.0 * signX;
		} else if ( absV.y >= almostOne ) {
			float signY = sign( v.y );
			planar.x = v.x + 2.0 * signY + 2.0;
			planar.y = v.z * signY - 2.0;
		}
		return vec2( 0.125, 0.25 ) * planar + vec2( 0.375, 0.75 );
	}
	float getPointShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		
		float lightToPositionLength = length( lightToPosition );
		if ( lightToPositionLength - shadowCameraFar <= 0.0 && lightToPositionLength - shadowCameraNear >= 0.0 ) {
			float dp = ( lightToPositionLength - shadowCameraNear ) / ( shadowCameraFar - shadowCameraNear );			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			vec2 texelSize = vec2( 1.0 ) / ( shadowMapSize * vec2( 4.0, 2.0 ) );
			#if defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_PCF_SOFT ) || defined( SHADOWMAP_TYPE_VSM )
				vec2 offset = vec2( - 1, 1 ) * shadowRadius * texelSize.y;
				shadow = (
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xyy, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yyy, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xyx, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yyx, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xxy, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yxy, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xxx, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yxx, texelSize.y ), dp )
				) * ( 1.0 / 9.0 );
			#else
				shadow = texture2DCompare( shadowMap, cubeToUV( bd3D, texelSize.y ), dp );
			#endif
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
#endif`,Sm=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,Em=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	vec3 shadowWorldNormal = inverseTransformDirection( transformedNormal, viewMatrix );
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,wm=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,bm=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,Tm=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,Am=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,Rm=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,Cm=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,Im=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,Pm=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,Dm=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,Lm=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = inverseTransformDirection( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseColor, material.specularColor, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,Um=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		#else
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,Nm=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Fm=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Om=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,Bm=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,zm=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,km=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Hm=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Vm=`#ifdef ENVMAP_TYPE_CUBE
	uniform samplerCube envMap;
#elif defined( ENVMAP_TYPE_CUBE_UV )
	uniform sampler2D envMap;
#endif
uniform float flipEnvMap;
uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <cube_uv_reflection_fragment>
void main() {
	#ifdef ENVMAP_TYPE_CUBE
		vec4 texColor = textureCube( envMap, backgroundRotation * vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ) );
	#elif defined( ENVMAP_TYPE_CUBE_UV )
		vec4 texColor = textureCubeUV( envMap, backgroundRotation * vWorldDirection, backgroundBlurriness );
	#else
		vec4 texColor = vec4( 0.0, 0.0, 0.0, 1.0 );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Gm=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Wm=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Xm=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,qm=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	#ifdef USE_REVERSED_DEPTH_BUFFER
		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];
	#else
		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;
	#endif
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,Ym=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,Zm=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main () {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = packDepthToRGBA( dist );
}`,$m=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,Jm=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Km=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,Qm=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,jm=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,tg=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,eg=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,ng=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,ig=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,sg=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,rg=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,og=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <packing>
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( packNormalToRGB( normal ), diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,ag=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,lg=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,cg=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,hg=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <cube_uv_reflection_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
		float sheenEnergyComp = 1.0 - 0.157 * max3( material.sheenColor );
		outgoingLight = outgoingLight * sheenEnergyComp + sheenSpecularDirect + sheenSpecularIndirect;
	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,ug=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,fg=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,dg=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,pg=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,mg=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,gg=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <packing>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,vg=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,xg=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,le={alphahash_fragment:kd,alphahash_pars_fragment:Hd,alphamap_fragment:Vd,alphamap_pars_fragment:Gd,alphatest_fragment:Wd,alphatest_pars_fragment:Xd,aomap_fragment:qd,aomap_pars_fragment:Yd,batching_pars_vertex:Zd,batching_vertex:$d,begin_vertex:Jd,beginnormal_vertex:Kd,bsdfs:Qd,iridescence_fragment:jd,bumpmap_pars_fragment:tp,clipping_planes_fragment:ep,clipping_planes_pars_fragment:np,clipping_planes_pars_vertex:ip,clipping_planes_vertex:sp,color_fragment:rp,color_pars_fragment:op,color_pars_vertex:ap,color_vertex:lp,common:cp,cube_uv_reflection_fragment:hp,defaultnormal_vertex:up,displacementmap_pars_vertex:fp,displacementmap_vertex:dp,emissivemap_fragment:pp,emissivemap_pars_fragment:mp,colorspace_fragment:gp,colorspace_pars_fragment:vp,envmap_fragment:xp,envmap_common_pars_fragment:_p,envmap_pars_fragment:yp,envmap_pars_vertex:Mp,envmap_physical_pars_fragment:Dp,envmap_vertex:Sp,fog_vertex:Ep,fog_pars_vertex:wp,fog_fragment:bp,fog_pars_fragment:Tp,gradientmap_pars_fragment:Ap,lightmap_pars_fragment:Rp,lights_lambert_fragment:Cp,lights_lambert_pars_fragment:Ip,lights_pars_begin:Pp,lights_toon_fragment:Lp,lights_toon_pars_fragment:Up,lights_phong_fragment:Np,lights_phong_pars_fragment:Fp,lights_physical_fragment:Op,lights_physical_pars_fragment:Bp,lights_fragment_begin:zp,lights_fragment_maps:kp,lights_fragment_end:Hp,logdepthbuf_fragment:Vp,logdepthbuf_pars_fragment:Gp,logdepthbuf_pars_vertex:Wp,logdepthbuf_vertex:Xp,map_fragment:qp,map_pars_fragment:Yp,map_particle_fragment:Zp,map_particle_pars_fragment:$p,metalnessmap_fragment:Jp,metalnessmap_pars_fragment:Kp,morphinstance_vertex:Qp,morphcolor_vertex:jp,morphnormal_vertex:tm,morphtarget_pars_vertex:em,morphtarget_vertex:nm,normal_fragment_begin:im,normal_fragment_maps:sm,normal_pars_fragment:rm,normal_pars_vertex:om,normal_vertex:am,normalmap_pars_fragment:lm,clearcoat_normal_fragment_begin:cm,clearcoat_normal_fragment_maps:hm,clearcoat_pars_fragment:um,iridescence_pars_fragment:fm,opaque_fragment:dm,packing:pm,premultiplied_alpha_fragment:mm,project_vertex:gm,dithering_fragment:vm,dithering_pars_fragment:xm,roughnessmap_fragment:_m,roughnessmap_pars_fragment:ym,shadowmap_pars_fragment:Mm,shadowmap_pars_vertex:Sm,shadowmap_vertex:Em,shadowmask_pars_fragment:wm,skinbase_vertex:bm,skinning_pars_vertex:Tm,skinning_vertex:Am,skinnormal_vertex:Rm,specularmap_fragment:Cm,specularmap_pars_fragment:Im,tonemapping_fragment:Pm,tonemapping_pars_fragment:Dm,transmission_fragment:Lm,transmission_pars_fragment:Um,uv_pars_fragment:Nm,uv_pars_vertex:Fm,uv_vertex:Om,worldpos_vertex:Bm,background_vert:zm,background_frag:km,backgroundCube_vert:Hm,backgroundCube_frag:Vm,cube_vert:Gm,cube_frag:Wm,depth_vert:Xm,depth_frag:qm,distanceRGBA_vert:Ym,distanceRGBA_frag:Zm,equirect_vert:$m,equirect_frag:Jm,linedashed_vert:Km,linedashed_frag:Qm,meshbasic_vert:jm,meshbasic_frag:tg,meshlambert_vert:eg,meshlambert_frag:ng,meshmatcap_vert:ig,meshmatcap_frag:sg,meshnormal_vert:rg,meshnormal_frag:og,meshphong_vert:ag,meshphong_frag:lg,meshphysical_vert:cg,meshphysical_frag:hg,meshtoon_vert:ug,meshtoon_frag:fg,points_vert:dg,points_frag:pg,shadow_vert:mg,shadow_frag:gg,sprite_vert:vg,sprite_frag:xg},Lt={common:{diffuse:{value:new Bt(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new ae},alphaMap:{value:null},alphaMapTransform:{value:new ae},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new ae}},envmap:{envMap:{value:null},envMapRotation:{value:new ae},flipEnvMap:{value:-1},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new ae}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new ae}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new ae},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new ae},normalScale:{value:new pt(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new ae},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new ae}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new ae}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new ae}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new Bt(16777215)}},lights:{ambientLightColor:{value:[]},lightProbe:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMap:{value:[]},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotShadowMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMap:{value:[]},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null}},points:{diffuse:{value:new Bt(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new ae},alphaTest:{value:0},uvTransform:{value:new ae}},sprite:{diffuse:{value:new Bt(16777215)},opacity:{value:1},center:{value:new pt(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new ae},alphaMap:{value:null},alphaMapTransform:{value:new ae},alphaTest:{value:0}}},ei={basic:{uniforms:en([Lt.common,Lt.specularmap,Lt.envmap,Lt.aomap,Lt.lightmap,Lt.fog]),vertexShader:le.meshbasic_vert,fragmentShader:le.meshbasic_frag},lambert:{uniforms:en([Lt.common,Lt.specularmap,Lt.envmap,Lt.aomap,Lt.lightmap,Lt.emissivemap,Lt.bumpmap,Lt.normalmap,Lt.displacementmap,Lt.fog,Lt.lights,{emissive:{value:new Bt(0)}}]),vertexShader:le.meshlambert_vert,fragmentShader:le.meshlambert_frag},phong:{uniforms:en([Lt.common,Lt.specularmap,Lt.envmap,Lt.aomap,Lt.lightmap,Lt.emissivemap,Lt.bumpmap,Lt.normalmap,Lt.displacementmap,Lt.fog,Lt.lights,{emissive:{value:new Bt(0)},specular:{value:new Bt(1118481)},shininess:{value:30}}]),vertexShader:le.meshphong_vert,fragmentShader:le.meshphong_frag},standard:{uniforms:en([Lt.common,Lt.envmap,Lt.aomap,Lt.lightmap,Lt.emissivemap,Lt.bumpmap,Lt.normalmap,Lt.displacementmap,Lt.roughnessmap,Lt.metalnessmap,Lt.fog,Lt.lights,{emissive:{value:new Bt(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:le.meshphysical_vert,fragmentShader:le.meshphysical_frag},toon:{uniforms:en([Lt.common,Lt.aomap,Lt.lightmap,Lt.emissivemap,Lt.bumpmap,Lt.normalmap,Lt.displacementmap,Lt.gradientmap,Lt.fog,Lt.lights,{emissive:{value:new Bt(0)}}]),vertexShader:le.meshtoon_vert,fragmentShader:le.meshtoon_frag},matcap:{uniforms:en([Lt.common,Lt.bumpmap,Lt.normalmap,Lt.displacementmap,Lt.fog,{matcap:{value:null}}]),vertexShader:le.meshmatcap_vert,fragmentShader:le.meshmatcap_frag},points:{uniforms:en([Lt.points,Lt.fog]),vertexShader:le.points_vert,fragmentShader:le.points_frag},dashed:{uniforms:en([Lt.common,Lt.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:le.linedashed_vert,fragmentShader:le.linedashed_frag},depth:{uniforms:en([Lt.common,Lt.displacementmap]),vertexShader:le.depth_vert,fragmentShader:le.depth_frag},normal:{uniforms:en([Lt.common,Lt.bumpmap,Lt.normalmap,Lt.displacementmap,{opacity:{value:1}}]),vertexShader:le.meshnormal_vert,fragmentShader:le.meshnormal_frag},sprite:{uniforms:en([Lt.sprite,Lt.fog]),vertexShader:le.sprite_vert,fragmentShader:le.sprite_frag},background:{uniforms:{uvTransform:{value:new ae},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:le.background_vert,fragmentShader:le.background_frag},backgroundCube:{uniforms:{envMap:{value:null},flipEnvMap:{value:-1},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new ae}},vertexShader:le.backgroundCube_vert,fragmentShader:le.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:le.cube_vert,fragmentShader:le.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:le.equirect_vert,fragmentShader:le.equirect_frag},distanceRGBA:{uniforms:en([Lt.common,Lt.displacementmap,{referencePosition:{value:new B},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:le.distanceRGBA_vert,fragmentShader:le.distanceRGBA_frag},shadow:{uniforms:en([Lt.lights,Lt.fog,{color:{value:new Bt(0)},opacity:{value:1}}]),vertexShader:le.shadow_vert,fragmentShader:le.shadow_frag}};ei.physical={uniforms:en([ei.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new ae},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new ae},clearcoatNormalScale:{value:new pt(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new ae},dispersion:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new ae},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new ae},sheen:{value:0},sheenColor:{value:new Bt(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new ae},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new ae},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new ae},transmissionSamplerSize:{value:new pt},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new ae},attenuationDistance:{value:0},attenuationColor:{value:new Bt(0)},specularColor:{value:new Bt(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new ae},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new ae},anisotropyVector:{value:new pt},anisotropyMap:{value:null},anisotropyMapTransform:{value:new ae}}]),vertexShader:le.meshphysical_vert,fragmentShader:le.meshphysical_frag};var Sl={r:0,b:0,g:0},as=new Bn,_g=new ge;function yg(s,t,e,n,i,r,o){let a=new Bt(0),l=r===!0?0:1,c,h,u=null,d=0,f=null;function v(E){let _=E.isScene===!0?E.background:null;return _&&_.isTexture&&(_=(E.backgroundBlurriness>0?e:t).get(_)),_}function y(E){let _=!1,R=v(E);R===null?m(a,l):R&&R.isColor&&(m(R,1),_=!0);let C=s.xr.getEnvironmentBlendMode();C==="additive"?n.buffers.color.setClear(0,0,0,1,o):C==="alpha-blend"&&n.buffers.color.setClear(0,0,0,0,o),(s.autoClear||_)&&(n.buffers.depth.setTest(!0),n.buffers.depth.setMask(!0),n.buffers.color.setMask(!0),s.clear(s.autoClearColor,s.autoClearDepth,s.autoClearStencil))}function g(E,_){let R=v(_);R&&(R.isCubeTexture||R.mapping===eo)?(h===void 0&&(h=new At(new Re(1,1,1),new we({name:"BackgroundCubeMaterial",uniforms:os(ei.backgroundCube.uniforms),vertexShader:ei.backgroundCube.vertexShader,fragmentShader:ei.backgroundCube.fragmentShader,side:Je,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),h.geometry.deleteAttribute("normal"),h.geometry.deleteAttribute("uv"),h.onBeforeRender=function(C,D,F){this.matrixWorld.copyPosition(F.matrixWorld)},Object.defineProperty(h.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),i.update(h)),as.copy(_.backgroundRotation),as.x*=-1,as.y*=-1,as.z*=-1,R.isCubeTexture&&R.isRenderTargetTexture===!1&&(as.y*=-1,as.z*=-1),h.material.uniforms.envMap.value=R,h.material.uniforms.flipEnvMap.value=R.isCubeTexture&&R.isRenderTargetTexture===!1?-1:1,h.material.uniforms.backgroundBlurriness.value=_.backgroundBlurriness,h.material.uniforms.backgroundIntensity.value=_.backgroundIntensity,h.material.uniforms.backgroundRotation.value.setFromMatrix4(_g.makeRotationFromEuler(as)),h.material.toneMapped=de.getTransfer(R.colorSpace)!==ye,(u!==R||d!==R.version||f!==s.toneMapping)&&(h.material.needsUpdate=!0,u=R,d=R.version,f=s.toneMapping),h.layers.enableAll(),E.unshift(h,h.geometry,h.material,0,0,null)):R&&R.isTexture&&(c===void 0&&(c=new At(new xe(2,2),new we({name:"BackgroundMaterial",uniforms:os(ei.background.uniforms),vertexShader:ei.background.vertexShader,fragmentShader:ei.background.fragmentShader,side:vi,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),Object.defineProperty(c.material,"map",{get:function(){return this.uniforms.t2D.value}}),i.update(c)),c.material.uniforms.t2D.value=R,c.material.uniforms.backgroundIntensity.value=_.backgroundIntensity,c.material.toneMapped=de.getTransfer(R.colorSpace)!==ye,R.matrixAutoUpdate===!0&&R.updateMatrix(),c.material.uniforms.uvTransform.value.copy(R.matrix),(u!==R||d!==R.version||f!==s.toneMapping)&&(c.material.needsUpdate=!0,u=R,d=R.version,f=s.toneMapping),c.layers.enableAll(),E.unshift(c,c.geometry,c.material,0,0,null))}function m(E,_){E.getRGB(Sl,Wc(s)),n.buffers.color.setClear(Sl.r,Sl.g,Sl.b,_,o)}function S(){h!==void 0&&(h.geometry.dispose(),h.material.dispose(),h=void 0),c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0)}return{getClearColor:function(){return a},setClearColor:function(E,_=1){a.set(E),l=_,m(a,l)},getClearAlpha:function(){return l},setClearAlpha:function(E){l=E,m(a,l)},render:y,addToRenderList:g,dispose:S}}function Mg(s,t){let e=s.getParameter(s.MAX_VERTEX_ATTRIBS),n={},i=d(null),r=i,o=!1;function a(b,N,k,Y,$){let Q=!1,Z=u(Y,k,N);r!==Z&&(r=Z,c(r.object)),Q=f(b,Y,k,$),Q&&v(b,Y,k,$),$!==null&&t.update($,s.ELEMENT_ARRAY_BUFFER),(Q||o)&&(o=!1,_(b,N,k,Y),$!==null&&s.bindBuffer(s.ELEMENT_ARRAY_BUFFER,t.get($).buffer))}function l(){return s.createVertexArray()}function c(b){return s.bindVertexArray(b)}function h(b){return s.deleteVertexArray(b)}function u(b,N,k){let Y=k.wireframe===!0,$=n[b.id];$===void 0&&($={},n[b.id]=$);let Q=$[N.id];Q===void 0&&(Q={},$[N.id]=Q);let Z=Q[Y];return Z===void 0&&(Z=d(l()),Q[Y]=Z),Z}function d(b){let N=[],k=[],Y=[];for(let $=0;$<e;$++)N[$]=0,k[$]=0,Y[$]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:N,enabledAttributes:k,attributeDivisors:Y,object:b,attributes:{},index:null}}function f(b,N,k,Y){let $=r.attributes,Q=N.attributes,Z=0,st=k.getAttributes();for(let W in st)if(st[W].location>=0){let _t=$[W],Dt=Q[W];if(Dt===void 0&&(W==="instanceMatrix"&&b.instanceMatrix&&(Dt=b.instanceMatrix),W==="instanceColor"&&b.instanceColor&&(Dt=b.instanceColor)),_t===void 0||_t.attribute!==Dt||Dt&&_t.data!==Dt.data)return!0;Z++}return r.attributesNum!==Z||r.index!==Y}function v(b,N,k,Y){let $={},Q=N.attributes,Z=0,st=k.getAttributes();for(let W in st)if(st[W].location>=0){let _t=Q[W];_t===void 0&&(W==="instanceMatrix"&&b.instanceMatrix&&(_t=b.instanceMatrix),W==="instanceColor"&&b.instanceColor&&(_t=b.instanceColor));let Dt={};Dt.attribute=_t,_t&&_t.data&&(Dt.data=_t.data),$[W]=Dt,Z++}r.attributes=$,r.attributesNum=Z,r.index=Y}function y(){let b=r.newAttributes;for(let N=0,k=b.length;N<k;N++)b[N]=0}function g(b){m(b,0)}function m(b,N){let k=r.newAttributes,Y=r.enabledAttributes,$=r.attributeDivisors;k[b]=1,Y[b]===0&&(s.enableVertexAttribArray(b),Y[b]=1),$[b]!==N&&(s.vertexAttribDivisor(b,N),$[b]=N)}function S(){let b=r.newAttributes,N=r.enabledAttributes;for(let k=0,Y=N.length;k<Y;k++)N[k]!==b[k]&&(s.disableVertexAttribArray(k),N[k]=0)}function E(b,N,k,Y,$,Q,Z){Z===!0?s.vertexAttribIPointer(b,N,k,$,Q):s.vertexAttribPointer(b,N,k,Y,$,Q)}function _(b,N,k,Y){y();let $=Y.attributes,Q=k.getAttributes(),Z=N.defaultAttributeValues;for(let st in Q){let W=Q[st];if(W.location>=0){let dt=$[st];if(dt===void 0&&(st==="instanceMatrix"&&b.instanceMatrix&&(dt=b.instanceMatrix),st==="instanceColor"&&b.instanceColor&&(dt=b.instanceColor)),dt!==void 0){let _t=dt.normalized,Dt=dt.itemSize,kt=t.get(dt);if(kt===void 0)continue;let ht=kt.buffer,Ft=kt.type,zt=kt.bytesPerElement,V=Ft===s.INT||Ft===s.UNSIGNED_INT||dt.gpuType===Va;if(dt.isInterleavedBufferAttribute){let nt=dt.data,bt=nt.stride,Ut=dt.offset;if(nt.isInstancedInterleavedBuffer){for(let Nt=0;Nt<W.locationSize;Nt++)m(W.location+Nt,nt.meshPerAttribute);b.isInstancedMesh!==!0&&Y._maxInstanceCount===void 0&&(Y._maxInstanceCount=nt.meshPerAttribute*nt.count)}else for(let Nt=0;Nt<W.locationSize;Nt++)g(W.location+Nt);s.bindBuffer(s.ARRAY_BUFFER,ht);for(let Nt=0;Nt<W.locationSize;Nt++)E(W.location+Nt,Dt/W.locationSize,Ft,_t,bt*zt,(Ut+Dt/W.locationSize*Nt)*zt,V)}else{if(dt.isInstancedBufferAttribute){for(let nt=0;nt<W.locationSize;nt++)m(W.location+nt,dt.meshPerAttribute);b.isInstancedMesh!==!0&&Y._maxInstanceCount===void 0&&(Y._maxInstanceCount=dt.meshPerAttribute*dt.count)}else for(let nt=0;nt<W.locationSize;nt++)g(W.location+nt);s.bindBuffer(s.ARRAY_BUFFER,ht);for(let nt=0;nt<W.locationSize;nt++)E(W.location+nt,Dt/W.locationSize,Ft,_t,Dt*zt,Dt/W.locationSize*nt*zt,V)}}else if(Z!==void 0){let _t=Z[st];if(_t!==void 0)switch(_t.length){case 2:s.vertexAttrib2fv(W.location,_t);break;case 3:s.vertexAttrib3fv(W.location,_t);break;case 4:s.vertexAttrib4fv(W.location,_t);break;default:s.vertexAttrib1fv(W.location,_t)}}}}S()}function R(){F();for(let b in n){let N=n[b];for(let k in N){let Y=N[k];for(let $ in Y)h(Y[$].object),delete Y[$];delete N[k]}delete n[b]}}function C(b){if(n[b.id]===void 0)return;let N=n[b.id];for(let k in N){let Y=N[k];for(let $ in Y)h(Y[$].object),delete Y[$];delete N[k]}delete n[b.id]}function D(b){for(let N in n){let k=n[N];if(k[b.id]===void 0)continue;let Y=k[b.id];for(let $ in Y)h(Y[$].object),delete Y[$];delete k[b.id]}}function F(){T(),o=!0,r!==i&&(r=i,c(r.object))}function T(){i.geometry=null,i.program=null,i.wireframe=!1}return{setup:a,reset:F,resetDefaultState:T,dispose:R,releaseStatesOfGeometry:C,releaseStatesOfProgram:D,initAttributes:y,enableAttribute:g,disableUnusedAttributes:S}}function Sg(s,t,e){let n;function i(c){n=c}function r(c,h){s.drawArrays(n,c,h),e.update(h,n,1)}function o(c,h,u){u!==0&&(s.drawArraysInstanced(n,c,h,u),e.update(h,n,u))}function a(c,h,u){if(u===0)return;t.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,c,0,h,0,u);let f=0;for(let v=0;v<u;v++)f+=h[v];e.update(f,n,1)}function l(c,h,u,d){if(u===0)return;let f=t.get("WEBGL_multi_draw");if(f===null)for(let v=0;v<c.length;v++)o(c[v],h[v],d[v]);else{f.multiDrawArraysInstancedWEBGL(n,c,0,h,0,d,0,u);let v=0;for(let y=0;y<u;y++)v+=h[y]*d[y];e.update(v,n,1)}}this.setMode=i,this.render=r,this.renderInstances=o,this.renderMultiDraw=a,this.renderMultiDrawInstances=l}function Eg(s,t,e,n){let i;function r(){if(i!==void 0)return i;if(t.has("EXT_texture_filter_anisotropic")===!0){let D=t.get("EXT_texture_filter_anisotropic");i=s.getParameter(D.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else i=0;return i}function o(D){return!(D!==Be&&n.convert(D)!==s.getParameter(s.IMPLEMENTATION_COLOR_READ_FORMAT))}function a(D){let F=D===mn&&(t.has("EXT_color_buffer_half_float")||t.has("EXT_color_buffer_float"));return!(D!==Mn&&n.convert(D)!==s.getParameter(s.IMPLEMENTATION_COLOR_READ_TYPE)&&D!==ln&&!F)}function l(D){if(D==="highp"){if(s.getShaderPrecisionFormat(s.VERTEX_SHADER,s.HIGH_FLOAT).precision>0&&s.getShaderPrecisionFormat(s.FRAGMENT_SHADER,s.HIGH_FLOAT).precision>0)return"highp";D="mediump"}return D==="mediump"&&s.getShaderPrecisionFormat(s.VERTEX_SHADER,s.MEDIUM_FLOAT).precision>0&&s.getShaderPrecisionFormat(s.FRAGMENT_SHADER,s.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let c=e.precision!==void 0?e.precision:"highp",h=l(c);h!==c&&(console.warn("THREE.WebGLRenderer:",c,"not supported, using",h,"instead."),c=h);let u=e.logarithmicDepthBuffer===!0,d=e.reversedDepthBuffer===!0&&t.has("EXT_clip_control"),f=s.getParameter(s.MAX_TEXTURE_IMAGE_UNITS),v=s.getParameter(s.MAX_VERTEX_TEXTURE_IMAGE_UNITS),y=s.getParameter(s.MAX_TEXTURE_SIZE),g=s.getParameter(s.MAX_CUBE_MAP_TEXTURE_SIZE),m=s.getParameter(s.MAX_VERTEX_ATTRIBS),S=s.getParameter(s.MAX_VERTEX_UNIFORM_VECTORS),E=s.getParameter(s.MAX_VARYING_VECTORS),_=s.getParameter(s.MAX_FRAGMENT_UNIFORM_VECTORS),R=v>0,C=s.getParameter(s.MAX_SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:r,getMaxPrecision:l,textureFormatReadable:o,textureTypeReadable:a,precision:c,logarithmicDepthBuffer:u,reversedDepthBuffer:d,maxTextures:f,maxVertexTextures:v,maxTextureSize:y,maxCubemapSize:g,maxAttributes:m,maxVertexUniforms:S,maxVaryings:E,maxFragmentUniforms:_,vertexTextures:R,maxSamples:C}}function wg(s){let t=this,e=null,n=0,i=!1,r=!1,o=new $n,a=new ae,l={value:null,needsUpdate:!1};this.uniform=l,this.numPlanes=0,this.numIntersection=0,this.init=function(u,d){let f=u.length!==0||d||n!==0||i;return i=d,n=u.length,f},this.beginShadows=function(){r=!0,h(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(u,d){e=h(u,d,0)},this.setState=function(u,d,f){let v=u.clippingPlanes,y=u.clipIntersection,g=u.clipShadows,m=s.get(u);if(!i||v===null||v.length===0||r&&!g)r?h(null):c();else{let S=r?0:n,E=S*4,_=m.clippingState||null;l.value=_,_=h(v,d,E,f);for(let R=0;R!==E;++R)_[R]=e[R];m.clippingState=_,this.numIntersection=y?this.numPlanes:0,this.numPlanes+=S}};function c(){l.value!==e&&(l.value=e,l.needsUpdate=n>0),t.numPlanes=n,t.numIntersection=0}function h(u,d,f,v){let y=u!==null?u.length:0,g=null;if(y!==0){if(g=l.value,v!==!0||g===null){let m=f+y*4,S=d.matrixWorldInverse;a.getNormalMatrix(S),(g===null||g.length<m)&&(g=new Float32Array(m));for(let E=0,_=f;E!==y;++E,_+=4)o.copy(u[E]).applyMatrix4(S,a),o.normal.toArray(g,_),g[_+3]=o.constant}l.value=g,l.needsUpdate=!0}return t.numPlanes=y,t.numIntersection=0,g}}function bg(s){let t=new WeakMap;function e(o,a){return a===Gs?o.mapping=ss:a===ka&&(o.mapping=rs),o}function n(o){if(o&&o.isTexture){let a=o.mapping;if(a===Gs||a===ka)if(t.has(o)){let l=t.get(o).texture;return e(l,o.mapping)}else{let l=o.image;if(l&&l.height>0){let c=new ha(l.height);return c.fromEquirectangularTexture(s,o),t.set(o,c),o.addEventListener("dispose",i),e(c.texture,o.mapping)}else return null}}return o}function i(o){let a=o.target;a.removeEventListener("dispose",i);let l=t.get(a);l!==void 0&&(t.delete(a),l.dispose())}function r(){t=new WeakMap}return{get:n,dispose:r}}var $s=4,zu=[.125,.215,.35,.446,.526,.582],hs=20,$c=new Ia,ku=new Bt,Jc=null,Kc=0,Qc=0,jc=!1,cs=(1+Math.sqrt(5))/2,Zs=1/cs,Hu=[new B(-cs,Zs,0),new B(cs,Zs,0),new B(-Zs,0,cs),new B(Zs,0,cs),new B(0,cs,-Zs),new B(0,cs,Zs),new B(-1,1,-1),new B(1,1,-1),new B(-1,1,1),new B(1,1,1)],Tg=new B,Ks=class{constructor(t){this._renderer=t,this._pingPongRenderTarget=null,this._lodMax=0,this._cubeSize=0,this._lodPlanes=[],this._sizeLods=[],this._sigmas=[],this._blurMaterial=null,this._cubemapMaterial=null,this._equirectMaterial=null,this._compileMaterial(this._blurMaterial)}fromScene(t,e=0,n=.1,i=100,r={}){let{size:o=256,position:a=Tg}=r;Jc=this._renderer.getRenderTarget(),Kc=this._renderer.getActiveCubeFace(),Qc=this._renderer.getActiveMipmapLevel(),jc=this._renderer.xr.enabled,this._renderer.xr.enabled=!1,this._setSize(o);let l=this._allocateTargets();return l.depthBuffer=!0,this._sceneToCubeUV(t,n,i,l,a),e>0&&this._blur(l,0,0,e),this._applyPMREM(l),this._cleanup(l),l}fromEquirectangular(t,e=null){return this._fromTexture(t,e)}fromCubemap(t,e=null){return this._fromTexture(t,e)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=Wu(),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=Gu(),this._compileMaterial(this._equirectMaterial))}dispose(){this._dispose(),this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose()}_setSize(t){this._lodMax=Math.floor(Math.log2(t)),this._cubeSize=Math.pow(2,this._lodMax)}_dispose(){this._blurMaterial!==null&&this._blurMaterial.dispose(),this._pingPongRenderTarget!==null&&this._pingPongRenderTarget.dispose();for(let t=0;t<this._lodPlanes.length;t++)this._lodPlanes[t].dispose()}_cleanup(t){this._renderer.setRenderTarget(Jc,Kc,Qc),this._renderer.xr.enabled=jc,t.scissorTest=!1,El(t,0,0,t.width,t.height)}_fromTexture(t,e){t.mapping===ss||t.mapping===rs?this._setSize(t.image.length===0?16:t.image[0].width||t.image[0].image.width):this._setSize(t.image.width/4),Jc=this._renderer.getRenderTarget(),Kc=this._renderer.getActiveCubeFace(),Qc=this._renderer.getActiveMipmapLevel(),jc=this._renderer.xr.enabled,this._renderer.xr.enabled=!1;let n=e||this._allocateTargets();return this._textureToCubeUV(t,n),this._applyPMREM(n),this._cleanup(n),n}_allocateTargets(){let t=3*Math.max(this._cubeSize,112),e=4*this._cubeSize,n={magFilter:Le,minFilter:Le,generateMipmaps:!1,type:mn,format:Be,colorSpace:Ze,depthBuffer:!1},i=Vu(t,e,n);if(this._pingPongRenderTarget===null||this._pingPongRenderTarget.width!==t||this._pingPongRenderTarget.height!==e){this._pingPongRenderTarget!==null&&this._dispose(),this._pingPongRenderTarget=Vu(t,e,n);let{_lodMax:r}=this;({sizeLods:this._sizeLods,lodPlanes:this._lodPlanes,sigmas:this._sigmas}=Ag(r)),this._blurMaterial=Rg(r,t,e)}return i}_compileMaterial(t){let e=new At(this._lodPlanes[0],t);this._renderer.compile(e,$c)}_sceneToCubeUV(t,e,n,i,r){let l=new Ge(90,1,e,n),c=[1,-1,1,1,1,1],h=[1,1,1,-1,-1,-1],u=this._renderer,d=u.autoClear,f=u.toneMapping;u.getClearColor(ku),u.toneMapping=kn,u.autoClear=!1,u.state.buffers.depth.getReversed()&&(u.setRenderTarget(i),u.clearDepth(),u.setRenderTarget(null));let y=new Xe({name:"PMREM.Background",side:Je,depthWrite:!1,depthTest:!1}),g=new At(new Re,y),m=!1,S=t.background;S?S.isColor&&(y.color.copy(S),t.background=null,m=!0):(y.color.copy(ku),m=!0);for(let E=0;E<6;E++){let _=E%3;_===0?(l.up.set(0,c[E],0),l.position.set(r.x,r.y,r.z),l.lookAt(r.x+h[E],r.y,r.z)):_===1?(l.up.set(0,0,c[E]),l.position.set(r.x,r.y,r.z),l.lookAt(r.x,r.y+h[E],r.z)):(l.up.set(0,c[E],0),l.position.set(r.x,r.y,r.z),l.lookAt(r.x,r.y,r.z+h[E]));let R=this._cubeSize;El(i,_*R,E>2?R:0,R,R),u.setRenderTarget(i),m&&u.render(g,l),u.render(t,l)}g.geometry.dispose(),g.material.dispose(),u.toneMapping=f,u.autoClear=d,t.background=S}_textureToCubeUV(t,e){let n=this._renderer,i=t.mapping===ss||t.mapping===rs;i?(this._cubemapMaterial===null&&(this._cubemapMaterial=Wu()),this._cubemapMaterial.uniforms.flipEnvMap.value=t.isRenderTargetTexture===!1?-1:1):this._equirectMaterial===null&&(this._equirectMaterial=Gu());let r=i?this._cubemapMaterial:this._equirectMaterial,o=new At(this._lodPlanes[0],r),a=r.uniforms;a.envMap.value=t;let l=this._cubeSize;El(e,0,0,3*l,2*l),n.setRenderTarget(e),n.render(o,$c)}_applyPMREM(t){let e=this._renderer,n=e.autoClear;e.autoClear=!1;let i=this._lodPlanes.length;for(let r=1;r<i;r++){let o=Math.sqrt(this._sigmas[r]*this._sigmas[r]-this._sigmas[r-1]*this._sigmas[r-1]),a=Hu[(i-r-1)%Hu.length];this._blur(t,r-1,r,o,a)}e.autoClear=n}_blur(t,e,n,i,r){let o=this._pingPongRenderTarget;this._halfBlur(t,o,e,n,i,"latitudinal",r),this._halfBlur(o,t,n,n,i,"longitudinal",r)}_halfBlur(t,e,n,i,r,o,a){let l=this._renderer,c=this._blurMaterial;o!=="latitudinal"&&o!=="longitudinal"&&console.error("blur direction must be either latitudinal or longitudinal!");let h=3,u=new At(this._lodPlanes[i],c),d=c.uniforms,f=this._sizeLods[n]-1,v=isFinite(r)?Math.PI/(2*f):2*Math.PI/(2*hs-1),y=r/v,g=isFinite(r)?1+Math.floor(h*y):hs;g>hs&&console.warn(`sigmaRadians, ${r}, is too large and will clip, as it requested ${g} samples when the maximum is set to ${hs}`);let m=[],S=0;for(let D=0;D<hs;++D){let F=D/y,T=Math.exp(-F*F/2);m.push(T),D===0?S+=T:D<g&&(S+=2*T)}for(let D=0;D<m.length;D++)m[D]=m[D]/S;d.envMap.value=t.texture,d.samples.value=g,d.weights.value=m,d.latitudinal.value=o==="latitudinal",a&&(d.poleAxis.value=a);let{_lodMax:E}=this;d.dTheta.value=v,d.mipInt.value=E-n;let _=this._sizeLods[i],R=3*_*(i>E-$s?i-E+$s:0),C=4*(this._cubeSize-_);El(e,R,C,3*_,2*_),l.setRenderTarget(e),l.render(u,$c)}};function Ag(s){let t=[],e=[],n=[],i=s,r=s-$s+1+zu.length;for(let o=0;o<r;o++){let a=Math.pow(2,i);e.push(a);let l=1/a;o>s-$s?l=zu[o-s+$s-1]:o===0&&(l=0),n.push(l);let c=1/(a-2),h=-c,u=1+c,d=[h,h,u,h,u,u,h,h,u,u,h,u],f=6,v=6,y=3,g=2,m=1,S=new Float32Array(y*v*f),E=new Float32Array(g*v*f),_=new Float32Array(m*v*f);for(let C=0;C<f;C++){let D=C%3*2/3-1,F=C>2?0:-1,T=[D,F,0,D+2/3,F,0,D+2/3,F+1,0,D,F,0,D+2/3,F+1,0,D,F+1,0];S.set(T,y*v*C),E.set(d,g*v*C);let b=[C,C,C,C,C,C];_.set(b,m*v*C)}let R=new Ae;R.setAttribute("position",new Ue(S,y)),R.setAttribute("uv",new Ue(E,g)),R.setAttribute("faceIndex",new Ue(_,m)),t.push(R),i>$s&&i--}return{lodPlanes:t,sizeLods:e,sigmas:n}}function Vu(s,t,e){let n=new We(s,t,e);return n.texture.mapping=eo,n.texture.name="PMREM.cubeUv",n.scissorTest=!0,n}function El(s,t,e,n,i){s.viewport.set(t,e,n,i),s.scissor.set(t,e,n,i)}function Rg(s,t,e){let n=new Float32Array(hs),i=new B(0,1,0);return new we({name:"SphericalGaussianBlur",defines:{n:hs,CUBEUV_TEXEL_WIDTH:1/t,CUBEUV_TEXEL_HEIGHT:1/e,CUBEUV_MAX_MIP:`${s}.0`},uniforms:{envMap:{value:null},samples:{value:1},weights:{value:n},latitudinal:{value:!1},dTheta:{value:0},mipInt:{value:0},poleAxis:{value:i}},vertexShader:ch(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			varying vec3 vOutputDirection;

			uniform sampler2D envMap;
			uniform int samples;
			uniform float weights[ n ];
			uniform bool latitudinal;
			uniform float dTheta;
			uniform float mipInt;
			uniform vec3 poleAxis;

			#define ENVMAP_TYPE_CUBE_UV
			#include <cube_uv_reflection_fragment>

			vec3 getSample( float theta, vec3 axis ) {

				float cosTheta = cos( theta );
				// Rodrigues' axis-angle rotation
				vec3 sampleDirection = vOutputDirection * cosTheta
					+ cross( axis, vOutputDirection ) * sin( theta )
					+ axis * dot( axis, vOutputDirection ) * ( 1.0 - cosTheta );

				return bilinearCubeUV( envMap, sampleDirection, mipInt );

			}

			void main() {

				vec3 axis = latitudinal ? poleAxis : cross( poleAxis, vOutputDirection );

				if ( all( equal( axis, vec3( 0.0 ) ) ) ) {

					axis = vec3( vOutputDirection.z, 0.0, - vOutputDirection.x );

				}

				axis = normalize( axis );

				gl_FragColor = vec4( 0.0, 0.0, 0.0, 1.0 );
				gl_FragColor.rgb += weights[ 0 ] * getSample( 0.0, axis );

				for ( int i = 1; i < n; i++ ) {

					if ( i >= samples ) {

						break;

					}

					float theta = dTheta * float( i );
					gl_FragColor.rgb += weights[ i ] * getSample( -1.0 * theta, axis );
					gl_FragColor.rgb += weights[ i ] * getSample( theta, axis );

				}

			}
		`,blending:wi,depthTest:!1,depthWrite:!1})}function Gu(){return new we({name:"EquirectangularToCubeUV",uniforms:{envMap:{value:null}},vertexShader:ch(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			varying vec3 vOutputDirection;

			uniform sampler2D envMap;

			#include <common>

			void main() {

				vec3 outputDirection = normalize( vOutputDirection );
				vec2 uv = equirectUv( outputDirection );

				gl_FragColor = vec4( texture2D ( envMap, uv ).rgb, 1.0 );

			}
		`,blending:wi,depthTest:!1,depthWrite:!1})}function Wu(){return new we({name:"CubemapToCubeUV",uniforms:{envMap:{value:null},flipEnvMap:{value:-1}},vertexShader:ch(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			uniform float flipEnvMap;

			varying vec3 vOutputDirection;

			uniform samplerCube envMap;

			void main() {

				gl_FragColor = textureCube( envMap, vec3( flipEnvMap * vOutputDirection.x, vOutputDirection.yz ) );

			}
		`,blending:wi,depthTest:!1,depthWrite:!1})}function ch(){return`

		precision mediump float;
		precision mediump int;

		attribute float faceIndex;

		varying vec3 vOutputDirection;

		// RH coordinate system; PMREM face-indexing convention
		vec3 getDirection( vec2 uv, float face ) {

			uv = 2.0 * uv - 1.0;

			vec3 direction = vec3( uv, 1.0 );

			if ( face == 0.0 ) {

				direction = direction.zyx; // ( 1, v, u ) pos x

			} else if ( face == 1.0 ) {

				direction = direction.xzy;
				direction.xz *= -1.0; // ( -u, 1, -v ) pos y

			} else if ( face == 2.0 ) {

				direction.x *= -1.0; // ( -u, v, 1 ) pos z

			} else if ( face == 3.0 ) {

				direction = direction.zyx;
				direction.xz *= -1.0; // ( -1, v, -u ) neg x

			} else if ( face == 4.0 ) {

				direction = direction.xzy;
				direction.xy *= -1.0; // ( -u, -1, v ) neg y

			} else if ( face == 5.0 ) {

				direction.z *= -1.0; // ( u, v, -1 ) neg z

			}

			return direction;

		}

		void main() {

			vOutputDirection = getDirection( uv, faceIndex );
			gl_Position = vec4( position, 1.0 );

		}
	`}function Cg(s){let t=new WeakMap,e=null;function n(a){if(a&&a.isTexture){let l=a.mapping,c=l===Gs||l===ka,h=l===ss||l===rs;if(c||h){let u=t.get(a),d=u!==void 0?u.texture.pmremVersion:0;if(a.isRenderTargetTexture&&a.pmremVersion!==d)return e===null&&(e=new Ks(s)),u=c?e.fromEquirectangular(a,u):e.fromCubemap(a,u),u.texture.pmremVersion=a.pmremVersion,t.set(a,u),u.texture;if(u!==void 0)return u.texture;{let f=a.image;return c&&f&&f.height>0||h&&f&&i(f)?(e===null&&(e=new Ks(s)),u=c?e.fromEquirectangular(a):e.fromCubemap(a),u.texture.pmremVersion=a.pmremVersion,t.set(a,u),a.addEventListener("dispose",r),u.texture):null}}}return a}function i(a){let l=0,c=6;for(let h=0;h<c;h++)a[h]!==void 0&&l++;return l===c}function r(a){let l=a.target;l.removeEventListener("dispose",r);let c=t.get(l);c!==void 0&&(t.delete(l),c.dispose())}function o(){t=new WeakMap,e!==null&&(e.dispose(),e=null)}return{get:n,dispose:o}}function Ig(s){let t={};function e(n){if(t[n]!==void 0)return t[n];let i;switch(n){case"WEBGL_depth_texture":i=s.getExtension("WEBGL_depth_texture")||s.getExtension("MOZ_WEBGL_depth_texture")||s.getExtension("WEBKIT_WEBGL_depth_texture");break;case"EXT_texture_filter_anisotropic":i=s.getExtension("EXT_texture_filter_anisotropic")||s.getExtension("MOZ_EXT_texture_filter_anisotropic")||s.getExtension("WEBKIT_EXT_texture_filter_anisotropic");break;case"WEBGL_compressed_texture_s3tc":i=s.getExtension("WEBGL_compressed_texture_s3tc")||s.getExtension("MOZ_WEBGL_compressed_texture_s3tc")||s.getExtension("WEBKIT_WEBGL_compressed_texture_s3tc");break;case"WEBGL_compressed_texture_pvrtc":i=s.getExtension("WEBGL_compressed_texture_pvrtc")||s.getExtension("WEBKIT_WEBGL_compressed_texture_pvrtc");break;default:i=s.getExtension(n)}return t[n]=i,i}return{has:function(n){return e(n)!==null},init:function(){e("EXT_color_buffer_float"),e("WEBGL_clip_cull_distance"),e("OES_texture_float_linear"),e("EXT_color_buffer_half_float"),e("WEBGL_multisampled_render_to_texture"),e("WEBGL_render_shared_exponent")},get:function(n){let i=e(n);return i===null&&Ds("THREE.WebGLRenderer: "+n+" extension not supported."),i}}}function Pg(s,t,e,n){let i={},r=new WeakMap;function o(u){let d=u.target;d.index!==null&&t.remove(d.index);for(let v in d.attributes)t.remove(d.attributes[v]);d.removeEventListener("dispose",o),delete i[d.id];let f=r.get(d);f&&(t.remove(f),r.delete(d)),n.releaseStatesOfGeometry(d),d.isInstancedBufferGeometry===!0&&delete d._maxInstanceCount,e.memory.geometries--}function a(u,d){return i[d.id]===!0||(d.addEventListener("dispose",o),i[d.id]=!0,e.memory.geometries++),d}function l(u){let d=u.attributes;for(let f in d)t.update(d[f],s.ARRAY_BUFFER)}function c(u){let d=[],f=u.index,v=u.attributes.position,y=0;if(f!==null){let S=f.array;y=f.version;for(let E=0,_=S.length;E<_;E+=3){let R=S[E+0],C=S[E+1],D=S[E+2];d.push(R,C,C,D,D,R)}}else if(v!==void 0){let S=v.array;y=v.version;for(let E=0,_=S.length/3-1;E<_;E+=3){let R=E+0,C=E+1,D=E+2;d.push(R,C,C,D,D,R)}}else return;let g=new(Gc(d)?Ar:Tr)(d,1);g.version=y;let m=r.get(u);m&&t.remove(m),r.set(u,g)}function h(u){let d=r.get(u);if(d){let f=u.index;f!==null&&d.version<f.version&&c(u)}else c(u);return r.get(u)}return{get:a,update:l,getWireframeAttribute:h}}function Dg(s,t,e){let n;function i(d){n=d}let r,o;function a(d){r=d.type,o=d.bytesPerElement}function l(d,f){s.drawElements(n,f,r,d*o),e.update(f,n,1)}function c(d,f,v){v!==0&&(s.drawElementsInstanced(n,f,r,d*o,v),e.update(f,n,v))}function h(d,f,v){if(v===0)return;t.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,f,0,r,d,0,v);let g=0;for(let m=0;m<v;m++)g+=f[m];e.update(g,n,1)}function u(d,f,v,y){if(v===0)return;let g=t.get("WEBGL_multi_draw");if(g===null)for(let m=0;m<d.length;m++)c(d[m]/o,f[m],y[m]);else{g.multiDrawElementsInstancedWEBGL(n,f,0,r,d,0,y,0,v);let m=0;for(let S=0;S<v;S++)m+=f[S]*y[S];e.update(m,n,1)}}this.setMode=i,this.setIndex=a,this.render=l,this.renderInstances=c,this.renderMultiDraw=h,this.renderMultiDrawInstances=u}function Lg(s){let t={geometries:0,textures:0},e={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,o,a){switch(e.calls++,o){case s.TRIANGLES:e.triangles+=a*(r/3);break;case s.LINES:e.lines+=a*(r/2);break;case s.LINE_STRIP:e.lines+=a*(r-1);break;case s.LINE_LOOP:e.lines+=a*r;break;case s.POINTS:e.points+=a*r;break;default:console.error("THREE.WebGLInfo: Unknown draw mode:",o);break}}function i(){e.calls=0,e.triangles=0,e.points=0,e.lines=0}return{memory:t,render:e,programs:null,autoReset:!0,reset:i,update:n}}function Ug(s,t,e){let n=new WeakMap,i=new _e;function r(o,a,l){let c=o.morphTargetInfluences,h=a.morphAttributes.position||a.morphAttributes.normal||a.morphAttributes.color,u=h!==void 0?h.length:0,d=n.get(a);if(d===void 0||d.count!==u){let T=function(){D.dispose(),n.delete(a),a.removeEventListener("dispose",T)};d!==void 0&&d.texture.dispose();let f=a.morphAttributes.position!==void 0,v=a.morphAttributes.normal!==void 0,y=a.morphAttributes.color!==void 0,g=a.morphAttributes.position||[],m=a.morphAttributes.normal||[],S=a.morphAttributes.color||[],E=0;f===!0&&(E=1),v===!0&&(E=2),y===!0&&(E=3);let _=a.attributes.position.count*E,R=1;_>t.maxTextureSize&&(R=Math.ceil(_/t.maxTextureSize),_=t.maxTextureSize);let C=new Float32Array(_*R*4*u),D=new Er(C,_,R,u);D.type=ln,D.needsUpdate=!0;let F=E*4;for(let b=0;b<u;b++){let N=g[b],k=m[b],Y=S[b],$=_*R*4*b;for(let Q=0;Q<N.count;Q++){let Z=Q*F;f===!0&&(i.fromBufferAttribute(N,Q),C[$+Z+0]=i.x,C[$+Z+1]=i.y,C[$+Z+2]=i.z,C[$+Z+3]=0),v===!0&&(i.fromBufferAttribute(k,Q),C[$+Z+4]=i.x,C[$+Z+5]=i.y,C[$+Z+6]=i.z,C[$+Z+7]=0),y===!0&&(i.fromBufferAttribute(Y,Q),C[$+Z+8]=i.x,C[$+Z+9]=i.y,C[$+Z+10]=i.z,C[$+Z+11]=Y.itemSize===4?i.w:1)}}d={count:u,texture:D,size:new pt(_,R)},n.set(a,d),a.addEventListener("dispose",T)}if(o.isInstancedMesh===!0&&o.morphTexture!==null)l.getUniforms().setValue(s,"morphTexture",o.morphTexture,e);else{let f=0;for(let y=0;y<c.length;y++)f+=c[y];let v=a.morphTargetsRelative?1:1-f;l.getUniforms().setValue(s,"morphTargetBaseInfluence",v),l.getUniforms().setValue(s,"morphTargetInfluences",c)}l.getUniforms().setValue(s,"morphTargetsTexture",d.texture,e),l.getUniforms().setValue(s,"morphTargetsTextureSize",d.size)}return{update:r}}function Ng(s,t,e,n){let i=new WeakMap;function r(l){let c=n.render.frame,h=l.geometry,u=t.get(l,h);if(i.get(u)!==c&&(t.update(u),i.set(u,c)),l.isInstancedMesh&&(l.hasEventListener("dispose",a)===!1&&l.addEventListener("dispose",a),i.get(l)!==c&&(e.update(l.instanceMatrix,s.ARRAY_BUFFER),l.instanceColor!==null&&e.update(l.instanceColor,s.ARRAY_BUFFER),i.set(l,c))),l.isSkinnedMesh){let d=l.skeleton;i.get(d)!==c&&(d.update(),i.set(d,c))}return u}function o(){i=new WeakMap}function a(l){let c=l.target;c.removeEventListener("dispose",a),e.remove(c.instanceMatrix),c.instanceColor!==null&&e.remove(c.instanceColor)}return{update:r,dispose:o}}var hf=new Ne,Xu=new Qi(1,1),uf=new Er,ff=new la,df=new Rr,qu=[],Yu=[],Zu=new Float32Array(16),$u=new Float32Array(9),Ju=new Float32Array(4);function Qs(s,t,e){let n=s[0];if(n<=0||n>0)return s;let i=t*e,r=qu[i];if(r===void 0&&(r=new Float32Array(i),qu[i]=r),t!==0){n.toArray(r,0);for(let o=1,a=0;o!==t;++o)a+=e,s[o].toArray(r,a)}return r}function ze(s,t){if(s.length!==t.length)return!1;for(let e=0,n=s.length;e<n;e++)if(s[e]!==t[e])return!1;return!0}function ke(s,t){for(let e=0,n=t.length;e<n;e++)s[e]=t[e]}function Tl(s,t){let e=Yu[t];e===void 0&&(e=new Int32Array(t),Yu[t]=e);for(let n=0;n!==t;++n)e[n]=s.allocateTextureUnit();return e}function Fg(s,t){let e=this.cache;e[0]!==t&&(s.uniform1f(this.addr,t),e[0]=t)}function Og(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(s.uniform2f(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(ze(e,t))return;s.uniform2fv(this.addr,t),ke(e,t)}}function Bg(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(s.uniform3f(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else if(t.r!==void 0)(e[0]!==t.r||e[1]!==t.g||e[2]!==t.b)&&(s.uniform3f(this.addr,t.r,t.g,t.b),e[0]=t.r,e[1]=t.g,e[2]=t.b);else{if(ze(e,t))return;s.uniform3fv(this.addr,t),ke(e,t)}}function zg(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(s.uniform4f(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(ze(e,t))return;s.uniform4fv(this.addr,t),ke(e,t)}}function kg(s,t){let e=this.cache,n=t.elements;if(n===void 0){if(ze(e,t))return;s.uniformMatrix2fv(this.addr,!1,t),ke(e,t)}else{if(ze(e,n))return;Ju.set(n),s.uniformMatrix2fv(this.addr,!1,Ju),ke(e,n)}}function Hg(s,t){let e=this.cache,n=t.elements;if(n===void 0){if(ze(e,t))return;s.uniformMatrix3fv(this.addr,!1,t),ke(e,t)}else{if(ze(e,n))return;$u.set(n),s.uniformMatrix3fv(this.addr,!1,$u),ke(e,n)}}function Vg(s,t){let e=this.cache,n=t.elements;if(n===void 0){if(ze(e,t))return;s.uniformMatrix4fv(this.addr,!1,t),ke(e,t)}else{if(ze(e,n))return;Zu.set(n),s.uniformMatrix4fv(this.addr,!1,Zu),ke(e,n)}}function Gg(s,t){let e=this.cache;e[0]!==t&&(s.uniform1i(this.addr,t),e[0]=t)}function Wg(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(s.uniform2i(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(ze(e,t))return;s.uniform2iv(this.addr,t),ke(e,t)}}function Xg(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(s.uniform3i(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(ze(e,t))return;s.uniform3iv(this.addr,t),ke(e,t)}}function qg(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(s.uniform4i(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(ze(e,t))return;s.uniform4iv(this.addr,t),ke(e,t)}}function Yg(s,t){let e=this.cache;e[0]!==t&&(s.uniform1ui(this.addr,t),e[0]=t)}function Zg(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(s.uniform2ui(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(ze(e,t))return;s.uniform2uiv(this.addr,t),ke(e,t)}}function $g(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(s.uniform3ui(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(ze(e,t))return;s.uniform3uiv(this.addr,t),ke(e,t)}}function Jg(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(s.uniform4ui(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(ze(e,t))return;s.uniform4uiv(this.addr,t),ke(e,t)}}function Kg(s,t,e){let n=this.cache,i=e.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i);let r;this.type===s.SAMPLER_2D_SHADOW?(Xu.compareFunction=Vc,r=Xu):r=hf,e.setTexture2D(t||r,i)}function Qg(s,t,e){let n=this.cache,i=e.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i),e.setTexture3D(t||ff,i)}function jg(s,t,e){let n=this.cache,i=e.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i),e.setTextureCube(t||df,i)}function t0(s,t,e){let n=this.cache,i=e.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i),e.setTexture2DArray(t||uf,i)}function e0(s){switch(s){case 5126:return Fg;case 35664:return Og;case 35665:return Bg;case 35666:return zg;case 35674:return kg;case 35675:return Hg;case 35676:return Vg;case 5124:case 35670:return Gg;case 35667:case 35671:return Wg;case 35668:case 35672:return Xg;case 35669:case 35673:return qg;case 5125:return Yg;case 36294:return Zg;case 36295:return $g;case 36296:return Jg;case 35678:case 36198:case 36298:case 36306:case 35682:return Kg;case 35679:case 36299:case 36307:return Qg;case 35680:case 36300:case 36308:case 36293:return jg;case 36289:case 36303:case 36311:case 36292:return t0}}function n0(s,t){s.uniform1fv(this.addr,t)}function i0(s,t){let e=Qs(t,this.size,2);s.uniform2fv(this.addr,e)}function s0(s,t){let e=Qs(t,this.size,3);s.uniform3fv(this.addr,e)}function r0(s,t){let e=Qs(t,this.size,4);s.uniform4fv(this.addr,e)}function o0(s,t){let e=Qs(t,this.size,4);s.uniformMatrix2fv(this.addr,!1,e)}function a0(s,t){let e=Qs(t,this.size,9);s.uniformMatrix3fv(this.addr,!1,e)}function l0(s,t){let e=Qs(t,this.size,16);s.uniformMatrix4fv(this.addr,!1,e)}function c0(s,t){s.uniform1iv(this.addr,t)}function h0(s,t){s.uniform2iv(this.addr,t)}function u0(s,t){s.uniform3iv(this.addr,t)}function f0(s,t){s.uniform4iv(this.addr,t)}function d0(s,t){s.uniform1uiv(this.addr,t)}function p0(s,t){s.uniform2uiv(this.addr,t)}function m0(s,t){s.uniform3uiv(this.addr,t)}function g0(s,t){s.uniform4uiv(this.addr,t)}function v0(s,t,e){let n=this.cache,i=t.length,r=Tl(e,i);ze(n,r)||(s.uniform1iv(this.addr,r),ke(n,r));for(let o=0;o!==i;++o)e.setTexture2D(t[o]||hf,r[o])}function x0(s,t,e){let n=this.cache,i=t.length,r=Tl(e,i);ze(n,r)||(s.uniform1iv(this.addr,r),ke(n,r));for(let o=0;o!==i;++o)e.setTexture3D(t[o]||ff,r[o])}function _0(s,t,e){let n=this.cache,i=t.length,r=Tl(e,i);ze(n,r)||(s.uniform1iv(this.addr,r),ke(n,r));for(let o=0;o!==i;++o)e.setTextureCube(t[o]||df,r[o])}function y0(s,t,e){let n=this.cache,i=t.length,r=Tl(e,i);ze(n,r)||(s.uniform1iv(this.addr,r),ke(n,r));for(let o=0;o!==i;++o)e.setTexture2DArray(t[o]||uf,r[o])}function M0(s){switch(s){case 5126:return n0;case 35664:return i0;case 35665:return s0;case 35666:return r0;case 35674:return o0;case 35675:return a0;case 35676:return l0;case 5124:case 35670:return c0;case 35667:case 35671:return h0;case 35668:case 35672:return u0;case 35669:case 35673:return f0;case 5125:return d0;case 36294:return p0;case 36295:return m0;case 36296:return g0;case 35678:case 36198:case 36298:case 36306:case 35682:return v0;case 35679:case 36299:case 36307:return x0;case 35680:case 36300:case 36308:case 36293:return _0;case 36289:case 36303:case 36311:case 36292:return y0}}var eh=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.setValue=e0(e.type)}},nh=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.size=e.size,this.setValue=M0(e.type)}},ih=class{constructor(t){this.id=t,this.seq=[],this.map={}}setValue(t,e,n){let i=this.seq;for(let r=0,o=i.length;r!==o;++r){let a=i[r];a.setValue(t,e[a.id],n)}}},th=/(\w+)(\])?(\[|\.)?/g;function Ku(s,t){s.seq.push(t),s.map[t.id]=t}function S0(s,t,e){let n=s.name,i=n.length;for(th.lastIndex=0;;){let r=th.exec(n),o=th.lastIndex,a=r[1],l=r[2]==="]",c=r[3];if(l&&(a=a|0),c===void 0||c==="["&&o+2===i){Ku(e,c===void 0?new eh(a,s,t):new nh(a,s,t));break}else{let u=e.map[a];u===void 0&&(u=new ih(a),Ku(e,u)),e=u}}}var Js=class{constructor(t,e){this.seq=[],this.map={};let n=t.getProgramParameter(e,t.ACTIVE_UNIFORMS);for(let i=0;i<n;++i){let r=t.getActiveUniform(e,i),o=t.getUniformLocation(e,r.name);S0(r,o,this)}}setValue(t,e,n,i){let r=this.map[e];r!==void 0&&r.setValue(t,n,i)}setOptional(t,e,n){let i=e[n];i!==void 0&&this.setValue(t,n,i)}static upload(t,e,n,i){for(let r=0,o=e.length;r!==o;++r){let a=e[r],l=n[a.id];l.needsUpdate!==!1&&a.setValue(t,l.value,i)}}static seqWithValue(t,e){let n=[];for(let i=0,r=t.length;i!==r;++i){let o=t[i];o.id in e&&n.push(o)}return n}};function Qu(s,t,e){let n=s.createShader(t);return s.shaderSource(n,e),s.compileShader(n),n}var E0=37297,w0=0;function b0(s,t){let e=s.split(`
`),n=[],i=Math.max(t-6,0),r=Math.min(t+6,e.length);for(let o=i;o<r;o++){let a=o+1;n.push(`${a===t?">":" "} ${a}: ${e[o]}`)}return n.join(`
`)}var ju=new ae;function T0(s){de._getMatrix(ju,de.workingColorSpace,s);let t=`mat3( ${ju.elements.map(e=>e.toFixed(4))} )`;switch(de.getTransfer(s)){case yr:return[t,"LinearTransferOETF"];case ye:return[t,"sRGBTransferOETF"];default:return console.warn("THREE.WebGLProgram: Unsupported color space: ",s),[t,"LinearTransferOETF"]}}function tf(s,t,e){let n=s.getShaderParameter(t,s.COMPILE_STATUS),r=(s.getShaderInfoLog(t)||"").trim();if(n&&r==="")return"";let o=/ERROR: 0:(\d+)/.exec(r);if(o){let a=parseInt(o[1]);return e.toUpperCase()+`

`+r+`

`+b0(s.getShaderSource(t),a)}else return r}function A0(s,t){let e=T0(t);return[`vec4 ${s}( vec4 value ) {`,`	return ${e[1]}( vec4( value.rgb * ${e[0]}, value.a ) );`,"}"].join(`
`)}function R0(s,t){let e;switch(t){case fu:e="Linear";break;case du:e="Reinhard";break;case pu:e="Cineon";break;case mu:e="ACESFilmic";break;case vu:e="AgX";break;case xu:e="Neutral";break;case gu:e="Custom";break;default:console.warn("THREE.WebGLProgram: Unsupported toneMapping:",t),e="Linear"}return"vec3 "+s+"( vec3 color ) { return "+e+"ToneMapping( color ); }"}var wl=new B;function C0(){de.getLuminanceCoefficients(wl);let s=wl.x.toFixed(4),t=wl.y.toFixed(4),e=wl.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${s}, ${t}, ${e} );`,"	return dot( weights, rgb );","}"].join(`
`)}function I0(s){return[s.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",s.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(lo).join(`
`)}function P0(s){let t=[];for(let e in s){let n=s[e];n!==!1&&t.push("#define "+e+" "+n)}return t.join(`
`)}function D0(s,t){let e={},n=s.getProgramParameter(t,s.ACTIVE_ATTRIBUTES);for(let i=0;i<n;i++){let r=s.getActiveAttrib(t,i),o=r.name,a=1;r.type===s.FLOAT_MAT2&&(a=2),r.type===s.FLOAT_MAT3&&(a=3),r.type===s.FLOAT_MAT4&&(a=4),e[o]={type:r.type,location:s.getAttribLocation(t,o),locationSize:a}}return e}function lo(s){return s!==""}function ef(s,t){let e=t.numSpotLightShadows+t.numSpotLightMaps-t.numSpotLightShadowsWithMaps;return s.replace(/NUM_DIR_LIGHTS/g,t.numDirLights).replace(/NUM_SPOT_LIGHTS/g,t.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,t.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,e).replace(/NUM_RECT_AREA_LIGHTS/g,t.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,t.numPointLights).replace(/NUM_HEMI_LIGHTS/g,t.numHemiLights).replace(/NUM_DIR_LIGHT_SHADOWS/g,t.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,t.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,t.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,t.numPointLightShadows)}function nf(s,t){return s.replace(/NUM_CLIPPING_PLANES/g,t.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,t.numClippingPlanes-t.numClipIntersection)}var L0=/^[ \t]*#include +<([\w\d./]+)>/gm;function sh(s){return s.replace(L0,N0)}var U0=new Map;function N0(s,t){let e=le[t];if(e===void 0){let n=U0.get(t);if(n!==void 0)e=le[n],console.warn('THREE.WebGLRenderer: Shader chunk "%s" has been deprecated. Use "%s" instead.',t,n);else throw new Error("Can not resolve #include <"+t+">")}return sh(e)}var F0=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function sf(s){return s.replace(F0,O0)}function O0(s,t,e,n){let i="";for(let r=parseInt(t);r<parseInt(e);r++)i+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return i}function rf(s){let t=`precision ${s.precision} float;
	precision ${s.precision} int;
	precision ${s.precision} sampler2D;
	precision ${s.precision} samplerCube;
	precision ${s.precision} sampler3D;
	precision ${s.precision} sampler2DArray;
	precision ${s.precision} sampler2DShadow;
	precision ${s.precision} samplerCubeShadow;
	precision ${s.precision} sampler2DArrayShadow;
	precision ${s.precision} isampler2D;
	precision ${s.precision} isampler3D;
	precision ${s.precision} isamplerCube;
	precision ${s.precision} isampler2DArray;
	precision ${s.precision} usampler2D;
	precision ${s.precision} usampler3D;
	precision ${s.precision} usamplerCube;
	precision ${s.precision} usampler2DArray;
	`;return s.precision==="highp"?t+=`
#define HIGH_PRECISION`:s.precision==="mediump"?t+=`
#define MEDIUM_PRECISION`:s.precision==="lowp"&&(t+=`
#define LOW_PRECISION`),t}function B0(s){let t="SHADOWMAP_TYPE_BASIC";return s.shadowMapType===Pc?t="SHADOWMAP_TYPE_PCF":s.shadowMapType===Da?t="SHADOWMAP_TYPE_PCF_SOFT":s.shadowMapType===jn&&(t="SHADOWMAP_TYPE_VSM"),t}function z0(s){let t="ENVMAP_TYPE_CUBE";if(s.envMap)switch(s.envMapMode){case ss:case rs:t="ENVMAP_TYPE_CUBE";break;case eo:t="ENVMAP_TYPE_CUBE_UV";break}return t}function k0(s){let t="ENVMAP_MODE_REFLECTION";return s.envMap&&s.envMapMode===rs&&(t="ENVMAP_MODE_REFRACTION"),t}function H0(s){let t="ENVMAP_BLENDING_NONE";if(s.envMap)switch(s.combine){case Lc:t="ENVMAP_BLENDING_MULTIPLY";break;case hu:t="ENVMAP_BLENDING_MIX";break;case uu:t="ENVMAP_BLENDING_ADD";break}return t}function V0(s){let t=s.envMapCubeUVHeight;if(t===null)return null;let e=Math.log2(t)-2,n=1/t;return{texelWidth:1/(3*Math.max(Math.pow(2,e),112)),texelHeight:n,maxMip:e}}function G0(s,t,e,n){let i=s.getContext(),r=e.defines,o=e.vertexShader,a=e.fragmentShader,l=B0(e),c=z0(e),h=k0(e),u=H0(e),d=V0(e),f=I0(e),v=P0(r),y=i.createProgram(),g,m,S=e.glslVersion?"#version "+e.glslVersion+`
`:"";e.isRawShaderMaterial?(g=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,v].filter(lo).join(`
`),g.length>0&&(g+=`
`),m=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,v].filter(lo).join(`
`),m.length>0&&(m+=`
`)):(g=[rf(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,v,e.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",e.batching?"#define USE_BATCHING":"",e.batchingColor?"#define USE_BATCHING_COLOR":"",e.instancing?"#define USE_INSTANCING":"",e.instancingColor?"#define USE_INSTANCING_COLOR":"",e.instancingMorph?"#define USE_INSTANCING_MORPH":"",e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.map?"#define USE_MAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+h:"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.displacementMap?"#define USE_DISPLACEMENTMAP":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.mapUv?"#define MAP_UV "+e.mapUv:"",e.alphaMapUv?"#define ALPHAMAP_UV "+e.alphaMapUv:"",e.lightMapUv?"#define LIGHTMAP_UV "+e.lightMapUv:"",e.aoMapUv?"#define AOMAP_UV "+e.aoMapUv:"",e.emissiveMapUv?"#define EMISSIVEMAP_UV "+e.emissiveMapUv:"",e.bumpMapUv?"#define BUMPMAP_UV "+e.bumpMapUv:"",e.normalMapUv?"#define NORMALMAP_UV "+e.normalMapUv:"",e.displacementMapUv?"#define DISPLACEMENTMAP_UV "+e.displacementMapUv:"",e.metalnessMapUv?"#define METALNESSMAP_UV "+e.metalnessMapUv:"",e.roughnessMapUv?"#define ROUGHNESSMAP_UV "+e.roughnessMapUv:"",e.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+e.anisotropyMapUv:"",e.clearcoatMapUv?"#define CLEARCOATMAP_UV "+e.clearcoatMapUv:"",e.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+e.clearcoatNormalMapUv:"",e.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+e.clearcoatRoughnessMapUv:"",e.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+e.iridescenceMapUv:"",e.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+e.iridescenceThicknessMapUv:"",e.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+e.sheenColorMapUv:"",e.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+e.sheenRoughnessMapUv:"",e.specularMapUv?"#define SPECULARMAP_UV "+e.specularMapUv:"",e.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+e.specularColorMapUv:"",e.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+e.specularIntensityMapUv:"",e.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+e.transmissionMapUv:"",e.thicknessMapUv?"#define THICKNESSMAP_UV "+e.thicknessMapUv:"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.flatShading?"#define FLAT_SHADED":"",e.skinning?"#define USE_SKINNING":"",e.morphTargets?"#define USE_MORPHTARGETS":"",e.morphNormals&&e.flatShading===!1?"#define USE_MORPHNORMALS":"",e.morphColors?"#define USE_MORPHCOLORS":"",e.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+e.morphTextureStride:"",e.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+e.morphTargetsCount:"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+l:"",e.sizeAttenuation?"#define USE_SIZEATTENUATION":"",e.numLightProbes>0?"#define USE_LIGHT_PROBES":"",e.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",e.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(lo).join(`
`),m=[rf(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,v,e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",e.map?"#define USE_MAP":"",e.matcap?"#define USE_MATCAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+c:"",e.envMap?"#define "+h:"",e.envMap?"#define "+u:"",d?"#define CUBEUV_TEXEL_WIDTH "+d.texelWidth:"",d?"#define CUBEUV_TEXEL_HEIGHT "+d.texelHeight:"",d?"#define CUBEUV_MAX_MIP "+d.maxMip+".0":"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoat?"#define USE_CLEARCOAT":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.dispersion?"#define USE_DISPERSION":"",e.iridescence?"#define USE_IRIDESCENCE":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaTest?"#define USE_ALPHATEST":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.sheen?"#define USE_SHEEN":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors||e.instancingColor||e.batchingColor?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.gradientMap?"#define USE_GRADIENTMAP":"",e.flatShading?"#define FLAT_SHADED":"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+l:"",e.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",e.numLightProbes>0?"#define USE_LIGHT_PROBES":"",e.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",e.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",e.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",e.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",e.toneMapping!==kn?"#define TONE_MAPPING":"",e.toneMapping!==kn?le.tonemapping_pars_fragment:"",e.toneMapping!==kn?R0("toneMapping",e.toneMapping):"",e.dithering?"#define DITHERING":"",e.opaque?"#define OPAQUE":"",le.colorspace_pars_fragment,A0("linearToOutputTexel",e.outputColorSpace),C0(),e.useDepthPacking?"#define DEPTH_PACKING "+e.depthPacking:"",`
`].filter(lo).join(`
`)),o=sh(o),o=ef(o,e),o=nf(o,e),a=sh(a),a=ef(a,e),a=nf(a,e),o=sf(o),a=sf(a),e.isRawShaderMaterial!==!0&&(S=`#version 300 es
`,g=[f,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+g,m=["#define varying in",e.glslVersion===ao?"":"layout(location = 0) out highp vec4 pc_fragColor;",e.glslVersion===ao?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+m);let E=S+g+o,_=S+m+a,R=Qu(i,i.VERTEX_SHADER,E),C=Qu(i,i.FRAGMENT_SHADER,_);i.attachShader(y,R),i.attachShader(y,C),e.index0AttributeName!==void 0?i.bindAttribLocation(y,0,e.index0AttributeName):e.morphTargets===!0&&i.bindAttribLocation(y,0,"position"),i.linkProgram(y);function D(N){if(s.debug.checkShaderErrors){let k=i.getProgramInfoLog(y)||"",Y=i.getShaderInfoLog(R)||"",$=i.getShaderInfoLog(C)||"",Q=k.trim(),Z=Y.trim(),st=$.trim(),W=!0,dt=!0;if(i.getProgramParameter(y,i.LINK_STATUS)===!1)if(W=!1,typeof s.debug.onShaderError=="function")s.debug.onShaderError(i,y,R,C);else{let _t=tf(i,R,"vertex"),Dt=tf(i,C,"fragment");console.error("THREE.WebGLProgram: Shader Error "+i.getError()+" - VALIDATE_STATUS "+i.getProgramParameter(y,i.VALIDATE_STATUS)+`

Material Name: `+N.name+`
Material Type: `+N.type+`

Program Info Log: `+Q+`
`+_t+`
`+Dt)}else Q!==""?console.warn("THREE.WebGLProgram: Program Info Log:",Q):(Z===""||st==="")&&(dt=!1);dt&&(N.diagnostics={runnable:W,programLog:Q,vertexShader:{log:Z,prefix:g},fragmentShader:{log:st,prefix:m}})}i.deleteShader(R),i.deleteShader(C),F=new Js(i,y),T=D0(i,y)}let F;this.getUniforms=function(){return F===void 0&&D(this),F};let T;this.getAttributes=function(){return T===void 0&&D(this),T};let b=e.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return b===!1&&(b=i.getProgramParameter(y,E0)),b},this.destroy=function(){n.releaseStatesOfProgram(this),i.deleteProgram(y),this.program=void 0},this.type=e.shaderType,this.name=e.shaderName,this.id=w0++,this.cacheKey=t,this.usedTimes=1,this.program=y,this.vertexShader=R,this.fragmentShader=C,this}var W0=0,rh=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(t){let e=t.vertexShader,n=t.fragmentShader,i=this._getShaderStage(e),r=this._getShaderStage(n),o=this._getShaderCacheForMaterial(t);return o.has(i)===!1&&(o.add(i),i.usedTimes++),o.has(r)===!1&&(o.add(r),r.usedTimes++),this}remove(t){let e=this.materialCache.get(t);for(let n of e)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(t),this}getVertexShaderID(t){return this._getShaderStage(t.vertexShader).id}getFragmentShaderID(t){return this._getShaderStage(t.fragmentShader).id}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(t){let e=this.materialCache,n=e.get(t);return n===void 0&&(n=new Set,e.set(t,n)),n}_getShaderStage(t){let e=this.shaderCache,n=e.get(t);return n===void 0&&(n=new oh(t),e.set(t,n)),n}},oh=class{constructor(t){this.id=W0++,this.code=t,this.usedTimes=0}};function X0(s,t,e,n,i,r,o){let a=new br,l=new rh,c=new Set,h=[],u=i.logarithmicDepthBuffer,d=i.vertexTextures,f=i.precision,v={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distanceRGBA",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function y(T){return c.add(T),T===0?"uv":`uv${T}`}function g(T,b,N,k,Y){let $=k.fog,Q=Y.geometry,Z=T.isMeshStandardMaterial?k.environment:null,st=(T.isMeshStandardMaterial?e:t).get(T.envMap||Z),W=st&&st.mapping===eo?st.image.height:null,dt=v[T.type];T.precision!==null&&(f=i.getMaxPrecision(T.precision),f!==T.precision&&console.warn("THREE.WebGLProgram.getParameters:",T.precision,"not supported, using",f,"instead."));let _t=Q.morphAttributes.position||Q.morphAttributes.normal||Q.morphAttributes.color,Dt=_t!==void 0?_t.length:0,kt=0;Q.morphAttributes.position!==void 0&&(kt=1),Q.morphAttributes.normal!==void 0&&(kt=2),Q.morphAttributes.color!==void 0&&(kt=3);let ht,Ft,zt,V;if(dt){let me=ei[dt];ht=me.vertexShader,Ft=me.fragmentShader}else ht=T.vertexShader,Ft=T.fragmentShader,l.update(T),zt=l.getVertexShaderID(T),V=l.getFragmentShaderID(T);let nt=s.getRenderTarget(),bt=s.state.buffers.depth.getReversed(),Ut=Y.isInstancedMesh===!0,Nt=Y.isBatchedMesh===!0,jt=!!T.map,fe=!!T.matcap,O=!!st,ut=!!T.aoMap,at=!!T.lightMap,ot=!!T.bumpMap,rt=!!T.normalMap,Rt=!!T.displacementMap,mt=!!T.emissiveMap,Ct=!!T.metalnessMap,ne=!!T.roughnessMap,te=T.anisotropy>0,I=T.clearcoat>0,w=T.dispersion>0,X=T.iridescence>0,tt=T.sheen>0,ft=T.transmission>0,et=te&&!!T.anisotropyMap,Ht=I&&!!T.clearcoatMap,St=I&&!!T.clearcoatNormalMap,Vt=I&&!!T.clearcoatRoughnessMap,Gt=X&&!!T.iridescenceMap,vt=X&&!!T.iridescenceThicknessMap,Tt=tt&&!!T.sheenColorMap,Xt=tt&&!!T.sheenRoughnessMap,qt=!!T.specularMap,It=!!T.specularColorMap,Yt=!!T.specularIntensityMap,z=ft&&!!T.transmissionMap,Mt=ft&&!!T.thicknessMap,K=!!T.gradientMap,Ot=!!T.alphaMap,xt=T.alphaTest>0,lt=!!T.alphaHash,Wt=!!T.extensions,ie=kn;T.toneMapped&&(nt===null||nt.isXRRenderTarget===!0)&&(ie=s.toneMapping);let Me={shaderID:dt,shaderType:T.type,shaderName:T.name,vertexShader:ht,fragmentShader:Ft,defines:T.defines,customVertexShaderID:zt,customFragmentShaderID:V,isRawShaderMaterial:T.isRawShaderMaterial===!0,glslVersion:T.glslVersion,precision:f,batching:Nt,batchingColor:Nt&&Y._colorsTexture!==null,instancing:Ut,instancingColor:Ut&&Y.instanceColor!==null,instancingMorph:Ut&&Y.morphTexture!==null,supportsVertexTextures:d,outputColorSpace:nt===null?s.outputColorSpace:nt.isXRRenderTarget===!0?nt.texture.colorSpace:Ze,alphaToCoverage:!!T.alphaToCoverage,map:jt,matcap:fe,envMap:O,envMapMode:O&&st.mapping,envMapCubeUVHeight:W,aoMap:ut,lightMap:at,bumpMap:ot,normalMap:rt,displacementMap:d&&Rt,emissiveMap:mt,normalMapObjectSpace:rt&&T.normalMapType===Su,normalMapTangentSpace:rt&&T.normalMapType===Hc,metalnessMap:Ct,roughnessMap:ne,anisotropy:te,anisotropyMap:et,clearcoat:I,clearcoatMap:Ht,clearcoatNormalMap:St,clearcoatRoughnessMap:Vt,dispersion:w,iridescence:X,iridescenceMap:Gt,iridescenceThicknessMap:vt,sheen:tt,sheenColorMap:Tt,sheenRoughnessMap:Xt,specularMap:qt,specularColorMap:It,specularIntensityMap:Yt,transmission:ft,transmissionMap:z,thicknessMap:Mt,gradientMap:K,opaque:T.transparent===!1&&T.blending===$i&&T.alphaToCoverage===!1,alphaMap:Ot,alphaTest:xt,alphaHash:lt,combine:T.combine,mapUv:jt&&y(T.map.channel),aoMapUv:ut&&y(T.aoMap.channel),lightMapUv:at&&y(T.lightMap.channel),bumpMapUv:ot&&y(T.bumpMap.channel),normalMapUv:rt&&y(T.normalMap.channel),displacementMapUv:Rt&&y(T.displacementMap.channel),emissiveMapUv:mt&&y(T.emissiveMap.channel),metalnessMapUv:Ct&&y(T.metalnessMap.channel),roughnessMapUv:ne&&y(T.roughnessMap.channel),anisotropyMapUv:et&&y(T.anisotropyMap.channel),clearcoatMapUv:Ht&&y(T.clearcoatMap.channel),clearcoatNormalMapUv:St&&y(T.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:Vt&&y(T.clearcoatRoughnessMap.channel),iridescenceMapUv:Gt&&y(T.iridescenceMap.channel),iridescenceThicknessMapUv:vt&&y(T.iridescenceThicknessMap.channel),sheenColorMapUv:Tt&&y(T.sheenColorMap.channel),sheenRoughnessMapUv:Xt&&y(T.sheenRoughnessMap.channel),specularMapUv:qt&&y(T.specularMap.channel),specularColorMapUv:It&&y(T.specularColorMap.channel),specularIntensityMapUv:Yt&&y(T.specularIntensityMap.channel),transmissionMapUv:z&&y(T.transmissionMap.channel),thicknessMapUv:Mt&&y(T.thicknessMap.channel),alphaMapUv:Ot&&y(T.alphaMap.channel),vertexTangents:!!Q.attributes.tangent&&(rt||te),vertexColors:T.vertexColors,vertexAlphas:T.vertexColors===!0&&!!Q.attributes.color&&Q.attributes.color.itemSize===4,pointsUvs:Y.isPoints===!0&&!!Q.attributes.uv&&(jt||Ot),fog:!!$,useFog:T.fog===!0,fogExp2:!!$&&$.isFogExp2,flatShading:T.flatShading===!0&&T.wireframe===!1,sizeAttenuation:T.sizeAttenuation===!0,logarithmicDepthBuffer:u,reversedDepthBuffer:bt,skinning:Y.isSkinnedMesh===!0,morphTargets:Q.morphAttributes.position!==void 0,morphNormals:Q.morphAttributes.normal!==void 0,morphColors:Q.morphAttributes.color!==void 0,morphTargetsCount:Dt,morphTextureStride:kt,numDirLights:b.directional.length,numPointLights:b.point.length,numSpotLights:b.spot.length,numSpotLightMaps:b.spotLightMap.length,numRectAreaLights:b.rectArea.length,numHemiLights:b.hemi.length,numDirLightShadows:b.directionalShadowMap.length,numPointLightShadows:b.pointShadowMap.length,numSpotLightShadows:b.spotShadowMap.length,numSpotLightShadowsWithMaps:b.numSpotLightShadowsWithMaps,numLightProbes:b.numLightProbes,numClippingPlanes:o.numPlanes,numClipIntersection:o.numIntersection,dithering:T.dithering,shadowMapEnabled:s.shadowMap.enabled&&N.length>0,shadowMapType:s.shadowMap.type,toneMapping:ie,decodeVideoTexture:jt&&T.map.isVideoTexture===!0&&de.getTransfer(T.map.colorSpace)===ye,decodeVideoTextureEmissive:mt&&T.emissiveMap.isVideoTexture===!0&&de.getTransfer(T.emissiveMap.colorSpace)===ye,premultipliedAlpha:T.premultipliedAlpha,doubleSided:T.side===on,flipSided:T.side===Je,useDepthPacking:T.depthPacking>=0,depthPacking:T.depthPacking||0,index0AttributeName:T.index0AttributeName,extensionClipCullDistance:Wt&&T.extensions.clipCullDistance===!0&&n.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(Wt&&T.extensions.multiDraw===!0||Nt)&&n.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:n.has("KHR_parallel_shader_compile"),customProgramCacheKey:T.customProgramCacheKey()};return Me.vertexUv1s=c.has(1),Me.vertexUv2s=c.has(2),Me.vertexUv3s=c.has(3),c.clear(),Me}function m(T){let b=[];if(T.shaderID?b.push(T.shaderID):(b.push(T.customVertexShaderID),b.push(T.customFragmentShaderID)),T.defines!==void 0)for(let N in T.defines)b.push(N),b.push(T.defines[N]);return T.isRawShaderMaterial===!1&&(S(b,T),E(b,T),b.push(s.outputColorSpace)),b.push(T.customProgramCacheKey),b.join()}function S(T,b){T.push(b.precision),T.push(b.outputColorSpace),T.push(b.envMapMode),T.push(b.envMapCubeUVHeight),T.push(b.mapUv),T.push(b.alphaMapUv),T.push(b.lightMapUv),T.push(b.aoMapUv),T.push(b.bumpMapUv),T.push(b.normalMapUv),T.push(b.displacementMapUv),T.push(b.emissiveMapUv),T.push(b.metalnessMapUv),T.push(b.roughnessMapUv),T.push(b.anisotropyMapUv),T.push(b.clearcoatMapUv),T.push(b.clearcoatNormalMapUv),T.push(b.clearcoatRoughnessMapUv),T.push(b.iridescenceMapUv),T.push(b.iridescenceThicknessMapUv),T.push(b.sheenColorMapUv),T.push(b.sheenRoughnessMapUv),T.push(b.specularMapUv),T.push(b.specularColorMapUv),T.push(b.specularIntensityMapUv),T.push(b.transmissionMapUv),T.push(b.thicknessMapUv),T.push(b.combine),T.push(b.fogExp2),T.push(b.sizeAttenuation),T.push(b.morphTargetsCount),T.push(b.morphAttributeCount),T.push(b.numDirLights),T.push(b.numPointLights),T.push(b.numSpotLights),T.push(b.numSpotLightMaps),T.push(b.numHemiLights),T.push(b.numRectAreaLights),T.push(b.numDirLightShadows),T.push(b.numPointLightShadows),T.push(b.numSpotLightShadows),T.push(b.numSpotLightShadowsWithMaps),T.push(b.numLightProbes),T.push(b.shadowMapType),T.push(b.toneMapping),T.push(b.numClippingPlanes),T.push(b.numClipIntersection),T.push(b.depthPacking)}function E(T,b){a.disableAll(),b.supportsVertexTextures&&a.enable(0),b.instancing&&a.enable(1),b.instancingColor&&a.enable(2),b.instancingMorph&&a.enable(3),b.matcap&&a.enable(4),b.envMap&&a.enable(5),b.normalMapObjectSpace&&a.enable(6),b.normalMapTangentSpace&&a.enable(7),b.clearcoat&&a.enable(8),b.iridescence&&a.enable(9),b.alphaTest&&a.enable(10),b.vertexColors&&a.enable(11),b.vertexAlphas&&a.enable(12),b.vertexUv1s&&a.enable(13),b.vertexUv2s&&a.enable(14),b.vertexUv3s&&a.enable(15),b.vertexTangents&&a.enable(16),b.anisotropy&&a.enable(17),b.alphaHash&&a.enable(18),b.batching&&a.enable(19),b.dispersion&&a.enable(20),b.batchingColor&&a.enable(21),b.gradientMap&&a.enable(22),T.push(a.mask),a.disableAll(),b.fog&&a.enable(0),b.useFog&&a.enable(1),b.flatShading&&a.enable(2),b.logarithmicDepthBuffer&&a.enable(3),b.reversedDepthBuffer&&a.enable(4),b.skinning&&a.enable(5),b.morphTargets&&a.enable(6),b.morphNormals&&a.enable(7),b.morphColors&&a.enable(8),b.premultipliedAlpha&&a.enable(9),b.shadowMapEnabled&&a.enable(10),b.doubleSided&&a.enable(11),b.flipSided&&a.enable(12),b.useDepthPacking&&a.enable(13),b.dithering&&a.enable(14),b.transmission&&a.enable(15),b.sheen&&a.enable(16),b.opaque&&a.enable(17),b.pointsUvs&&a.enable(18),b.decodeVideoTexture&&a.enable(19),b.decodeVideoTextureEmissive&&a.enable(20),b.alphaToCoverage&&a.enable(21),T.push(a.mask)}function _(T){let b=v[T.type],N;if(b){let k=ei[b];N=Lu.clone(k.uniforms)}else N=T.uniforms;return N}function R(T,b){let N;for(let k=0,Y=h.length;k<Y;k++){let $=h[k];if($.cacheKey===b){N=$,++N.usedTimes;break}}return N===void 0&&(N=new G0(s,b,T,r),h.push(N)),N}function C(T){if(--T.usedTimes===0){let b=h.indexOf(T);h[b]=h[h.length-1],h.pop(),T.destroy()}}function D(T){l.remove(T)}function F(){l.dispose()}return{getParameters:g,getProgramCacheKey:m,getUniforms:_,acquireProgram:R,releaseProgram:C,releaseShaderCache:D,programs:h,dispose:F}}function q0(){let s=new WeakMap;function t(o){return s.has(o)}function e(o){let a=s.get(o);return a===void 0&&(a={},s.set(o,a)),a}function n(o){s.delete(o)}function i(o,a,l){s.get(o)[a]=l}function r(){s=new WeakMap}return{has:t,get:e,remove:n,update:i,dispose:r}}function Y0(s,t){return s.groupOrder!==t.groupOrder?s.groupOrder-t.groupOrder:s.renderOrder!==t.renderOrder?s.renderOrder-t.renderOrder:s.material.id!==t.material.id?s.material.id-t.material.id:s.z!==t.z?s.z-t.z:s.id-t.id}function of(s,t){return s.groupOrder!==t.groupOrder?s.groupOrder-t.groupOrder:s.renderOrder!==t.renderOrder?s.renderOrder-t.renderOrder:s.z!==t.z?t.z-s.z:s.id-t.id}function af(){let s=[],t=0,e=[],n=[],i=[];function r(){t=0,e.length=0,n.length=0,i.length=0}function o(u,d,f,v,y,g){let m=s[t];return m===void 0?(m={id:u.id,object:u,geometry:d,material:f,groupOrder:v,renderOrder:u.renderOrder,z:y,group:g},s[t]=m):(m.id=u.id,m.object=u,m.geometry=d,m.material=f,m.groupOrder=v,m.renderOrder=u.renderOrder,m.z=y,m.group=g),t++,m}function a(u,d,f,v,y,g){let m=o(u,d,f,v,y,g);f.transmission>0?n.push(m):f.transparent===!0?i.push(m):e.push(m)}function l(u,d,f,v,y,g){let m=o(u,d,f,v,y,g);f.transmission>0?n.unshift(m):f.transparent===!0?i.unshift(m):e.unshift(m)}function c(u,d){e.length>1&&e.sort(u||Y0),n.length>1&&n.sort(d||of),i.length>1&&i.sort(d||of)}function h(){for(let u=t,d=s.length;u<d;u++){let f=s[u];if(f.id===null)break;f.id=null,f.object=null,f.geometry=null,f.material=null,f.group=null}}return{opaque:e,transmissive:n,transparent:i,init:r,push:a,unshift:l,finish:h,sort:c}}function Z0(){let s=new WeakMap;function t(n,i){let r=s.get(n),o;return r===void 0?(o=new af,s.set(n,[o])):i>=r.length?(o=new af,r.push(o)):o=r[i],o}function e(){s=new WeakMap}return{get:t,dispose:e}}function $0(){let s={};return{get:function(t){if(s[t.id]!==void 0)return s[t.id];let e;switch(t.type){case"DirectionalLight":e={direction:new B,color:new Bt};break;case"SpotLight":e={position:new B,direction:new B,color:new Bt,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":e={position:new B,color:new Bt,distance:0,decay:0};break;case"HemisphereLight":e={direction:new B,skyColor:new Bt,groundColor:new Bt};break;case"RectAreaLight":e={color:new Bt,position:new B,halfWidth:new B,halfHeight:new B};break}return s[t.id]=e,e}}}function J0(){let s={};return{get:function(t){if(s[t.id]!==void 0)return s[t.id];let e;switch(t.type){case"DirectionalLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new pt};break;case"SpotLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new pt};break;case"PointLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new pt,shadowCameraNear:1,shadowCameraFar:1e3};break}return s[t.id]=e,e}}}var K0=0;function Q0(s,t){return(t.castShadow?2:0)-(s.castShadow?2:0)+(t.map?1:0)-(s.map?1:0)}function j0(s){let t=new $0,e=J0(),n={version:0,hash:{directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1,numLightProbes:-1},ambient:[0,0,0],probe:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0,numLightProbes:0};for(let c=0;c<9;c++)n.probe.push(new B);let i=new B,r=new ge,o=new ge;function a(c){let h=0,u=0,d=0;for(let T=0;T<9;T++)n.probe[T].set(0,0,0);let f=0,v=0,y=0,g=0,m=0,S=0,E=0,_=0,R=0,C=0,D=0;c.sort(Q0);for(let T=0,b=c.length;T<b;T++){let N=c[T],k=N.color,Y=N.intensity,$=N.distance,Q=N.shadow&&N.shadow.map?N.shadow.map.texture:null;if(N.isAmbientLight)h+=k.r*Y,u+=k.g*Y,d+=k.b*Y;else if(N.isLightProbe){for(let Z=0;Z<9;Z++)n.probe[Z].addScaledVector(N.sh.coefficients[Z],Y);D++}else if(N.isDirectionalLight){let Z=t.get(N);if(Z.color.copy(N.color).multiplyScalar(N.intensity),N.castShadow){let st=N.shadow,W=e.get(N);W.shadowIntensity=st.intensity,W.shadowBias=st.bias,W.shadowNormalBias=st.normalBias,W.shadowRadius=st.radius,W.shadowMapSize=st.mapSize,n.directionalShadow[f]=W,n.directionalShadowMap[f]=Q,n.directionalShadowMatrix[f]=N.shadow.matrix,S++}n.directional[f]=Z,f++}else if(N.isSpotLight){let Z=t.get(N);Z.position.setFromMatrixPosition(N.matrixWorld),Z.color.copy(k).multiplyScalar(Y),Z.distance=$,Z.coneCos=Math.cos(N.angle),Z.penumbraCos=Math.cos(N.angle*(1-N.penumbra)),Z.decay=N.decay,n.spot[y]=Z;let st=N.shadow;if(N.map&&(n.spotLightMap[R]=N.map,R++,st.updateMatrices(N),N.castShadow&&C++),n.spotLightMatrix[y]=st.matrix,N.castShadow){let W=e.get(N);W.shadowIntensity=st.intensity,W.shadowBias=st.bias,W.shadowNormalBias=st.normalBias,W.shadowRadius=st.radius,W.shadowMapSize=st.mapSize,n.spotShadow[y]=W,n.spotShadowMap[y]=Q,_++}y++}else if(N.isRectAreaLight){let Z=t.get(N);Z.color.copy(k).multiplyScalar(Y),Z.halfWidth.set(N.width*.5,0,0),Z.halfHeight.set(0,N.height*.5,0),n.rectArea[g]=Z,g++}else if(N.isPointLight){let Z=t.get(N);if(Z.color.copy(N.color).multiplyScalar(N.intensity),Z.distance=N.distance,Z.decay=N.decay,N.castShadow){let st=N.shadow,W=e.get(N);W.shadowIntensity=st.intensity,W.shadowBias=st.bias,W.shadowNormalBias=st.normalBias,W.shadowRadius=st.radius,W.shadowMapSize=st.mapSize,W.shadowCameraNear=st.camera.near,W.shadowCameraFar=st.camera.far,n.pointShadow[v]=W,n.pointShadowMap[v]=Q,n.pointShadowMatrix[v]=N.shadow.matrix,E++}n.point[v]=Z,v++}else if(N.isHemisphereLight){let Z=t.get(N);Z.skyColor.copy(N.color).multiplyScalar(Y),Z.groundColor.copy(N.groundColor).multiplyScalar(Y),n.hemi[m]=Z,m++}}g>0&&(s.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=Lt.LTC_FLOAT_1,n.rectAreaLTC2=Lt.LTC_FLOAT_2):(n.rectAreaLTC1=Lt.LTC_HALF_1,n.rectAreaLTC2=Lt.LTC_HALF_2)),n.ambient[0]=h,n.ambient[1]=u,n.ambient[2]=d;let F=n.hash;(F.directionalLength!==f||F.pointLength!==v||F.spotLength!==y||F.rectAreaLength!==g||F.hemiLength!==m||F.numDirectionalShadows!==S||F.numPointShadows!==E||F.numSpotShadows!==_||F.numSpotMaps!==R||F.numLightProbes!==D)&&(n.directional.length=f,n.spot.length=y,n.rectArea.length=g,n.point.length=v,n.hemi.length=m,n.directionalShadow.length=S,n.directionalShadowMap.length=S,n.pointShadow.length=E,n.pointShadowMap.length=E,n.spotShadow.length=_,n.spotShadowMap.length=_,n.directionalShadowMatrix.length=S,n.pointShadowMatrix.length=E,n.spotLightMatrix.length=_+R-C,n.spotLightMap.length=R,n.numSpotLightShadowsWithMaps=C,n.numLightProbes=D,F.directionalLength=f,F.pointLength=v,F.spotLength=y,F.rectAreaLength=g,F.hemiLength=m,F.numDirectionalShadows=S,F.numPointShadows=E,F.numSpotShadows=_,F.numSpotMaps=R,F.numLightProbes=D,n.version=K0++)}function l(c,h){let u=0,d=0,f=0,v=0,y=0,g=h.matrixWorldInverse;for(let m=0,S=c.length;m<S;m++){let E=c[m];if(E.isDirectionalLight){let _=n.directional[u];_.direction.setFromMatrixPosition(E.matrixWorld),i.setFromMatrixPosition(E.target.matrixWorld),_.direction.sub(i),_.direction.transformDirection(g),u++}else if(E.isSpotLight){let _=n.spot[f];_.position.setFromMatrixPosition(E.matrixWorld),_.position.applyMatrix4(g),_.direction.setFromMatrixPosition(E.matrixWorld),i.setFromMatrixPosition(E.target.matrixWorld),_.direction.sub(i),_.direction.transformDirection(g),f++}else if(E.isRectAreaLight){let _=n.rectArea[v];_.position.setFromMatrixPosition(E.matrixWorld),_.position.applyMatrix4(g),o.identity(),r.copy(E.matrixWorld),r.premultiply(g),o.extractRotation(r),_.halfWidth.set(E.width*.5,0,0),_.halfHeight.set(0,E.height*.5,0),_.halfWidth.applyMatrix4(o),_.halfHeight.applyMatrix4(o),v++}else if(E.isPointLight){let _=n.point[d];_.position.setFromMatrixPosition(E.matrixWorld),_.position.applyMatrix4(g),d++}else if(E.isHemisphereLight){let _=n.hemi[y];_.direction.setFromMatrixPosition(E.matrixWorld),_.direction.transformDirection(g),y++}}}return{setup:a,setupView:l,state:n}}function lf(s){let t=new j0(s),e=[],n=[];function i(h){c.camera=h,e.length=0,n.length=0}function r(h){e.push(h)}function o(h){n.push(h)}function a(){t.setup(e)}function l(h){t.setupView(e,h)}let c={lightsArray:e,shadowsArray:n,camera:null,lights:t,transmissionRenderTarget:{}};return{init:i,state:c,setupLights:a,setupLightsView:l,pushLight:r,pushShadow:o}}function tv(s){let t=new WeakMap;function e(i,r=0){let o=t.get(i),a;return o===void 0?(a=new lf(s),t.set(i,[a])):r>=o.length?(a=new lf(s),o.push(a)):a=o[r],a}function n(){t=new WeakMap}return{get:e,dispose:n}}var ev=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,nv=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
#include <packing>
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = unpackRGBATo2Half( texture2D( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution ) );
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = unpackRGBAToDepth( texture2D( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution ) );
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( squared_mean - mean * mean );
	gl_FragColor = pack2HalfToRGBA( vec2( mean, std_dev ) );
}`;function iv(s,t,e){let n=new Fs,i=new pt,r=new pt,o=new _e,a=new va({depthPacking:Mu}),l=new xa,c={},h=e.maxTextureSize,u={[vi]:Je,[Je]:vi,[on]:on},d=new we({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new pt},radius:{value:4}},vertexShader:ev,fragmentShader:nv}),f=d.clone();f.defines.HORIZONTAL_PASS=1;let v=new Ae;v.setAttribute("position",new Ue(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let y=new At(v,d),g=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=Pc;let m=this.type;this.render=function(C,D,F){if(g.enabled===!1||g.autoUpdate===!1&&g.needsUpdate===!1||C.length===0)return;let T=s.getRenderTarget(),b=s.getActiveCubeFace(),N=s.getActiveMipmapLevel(),k=s.state;k.setBlending(wi),k.buffers.depth.getReversed()===!0?k.buffers.color.setClear(0,0,0,0):k.buffers.color.setClear(1,1,1,1),k.buffers.depth.setTest(!0),k.setScissorTest(!1);let Y=m!==jn&&this.type===jn,$=m===jn&&this.type!==jn;for(let Q=0,Z=C.length;Q<Z;Q++){let st=C[Q],W=st.shadow;if(W===void 0){console.warn("THREE.WebGLShadowMap:",st,"has no shadow.");continue}if(W.autoUpdate===!1&&W.needsUpdate===!1)continue;i.copy(W.mapSize);let dt=W.getFrameExtents();if(i.multiply(dt),r.copy(W.mapSize),(i.x>h||i.y>h)&&(i.x>h&&(r.x=Math.floor(h/dt.x),i.x=r.x*dt.x,W.mapSize.x=r.x),i.y>h&&(r.y=Math.floor(h/dt.y),i.y=r.y*dt.y,W.mapSize.y=r.y)),W.map===null||Y===!0||$===!0){let Dt=this.type!==jn?{minFilter:dn,magFilter:dn}:{};W.map!==null&&W.map.dispose(),W.map=new We(i.x,i.y,Dt),W.map.texture.name=st.name+".shadowMap",W.camera.updateProjectionMatrix()}s.setRenderTarget(W.map),s.clear();let _t=W.getViewportCount();for(let Dt=0;Dt<_t;Dt++){let kt=W.getViewport(Dt);o.set(r.x*kt.x,r.y*kt.y,r.x*kt.z,r.y*kt.w),k.viewport(o),W.updateMatrices(st,Dt),n=W.getFrustum(),_(D,F,W.camera,st,this.type)}W.isPointLightShadow!==!0&&this.type===jn&&S(W,F),W.needsUpdate=!1}m=this.type,g.needsUpdate=!1,s.setRenderTarget(T,b,N)};function S(C,D){let F=t.update(y);d.defines.VSM_SAMPLES!==C.blurSamples&&(d.defines.VSM_SAMPLES=C.blurSamples,f.defines.VSM_SAMPLES=C.blurSamples,d.needsUpdate=!0,f.needsUpdate=!0),C.mapPass===null&&(C.mapPass=new We(i.x,i.y)),d.uniforms.shadow_pass.value=C.map.texture,d.uniforms.resolution.value=C.mapSize,d.uniforms.radius.value=C.radius,s.setRenderTarget(C.mapPass),s.clear(),s.renderBufferDirect(D,null,F,d,y,null),f.uniforms.shadow_pass.value=C.mapPass.texture,f.uniforms.resolution.value=C.mapSize,f.uniforms.radius.value=C.radius,s.setRenderTarget(C.map),s.clear(),s.renderBufferDirect(D,null,F,f,y,null)}function E(C,D,F,T){let b=null,N=F.isPointLight===!0?C.customDistanceMaterial:C.customDepthMaterial;if(N!==void 0)b=N;else if(b=F.isPointLight===!0?l:a,s.localClippingEnabled&&D.clipShadows===!0&&Array.isArray(D.clippingPlanes)&&D.clippingPlanes.length!==0||D.displacementMap&&D.displacementScale!==0||D.alphaMap&&D.alphaTest>0||D.map&&D.alphaTest>0||D.alphaToCoverage===!0){let k=b.uuid,Y=D.uuid,$=c[k];$===void 0&&($={},c[k]=$);let Q=$[Y];Q===void 0&&(Q=b.clone(),$[Y]=Q,D.addEventListener("dispose",R)),b=Q}if(b.visible=D.visible,b.wireframe=D.wireframe,T===jn?b.side=D.shadowSide!==null?D.shadowSide:D.side:b.side=D.shadowSide!==null?D.shadowSide:u[D.side],b.alphaMap=D.alphaMap,b.alphaTest=D.alphaToCoverage===!0?.5:D.alphaTest,b.map=D.map,b.clipShadows=D.clipShadows,b.clippingPlanes=D.clippingPlanes,b.clipIntersection=D.clipIntersection,b.displacementMap=D.displacementMap,b.displacementScale=D.displacementScale,b.displacementBias=D.displacementBias,b.wireframeLinewidth=D.wireframeLinewidth,b.linewidth=D.linewidth,F.isPointLight===!0&&b.isMeshDistanceMaterial===!0){let k=s.properties.get(b);k.light=F}return b}function _(C,D,F,T,b){if(C.visible===!1)return;if(C.layers.test(D.layers)&&(C.isMesh||C.isLine||C.isPoints)&&(C.castShadow||C.receiveShadow&&b===jn)&&(!C.frustumCulled||n.intersectsObject(C))){C.modelViewMatrix.multiplyMatrices(F.matrixWorldInverse,C.matrixWorld);let Y=t.update(C),$=C.material;if(Array.isArray($)){let Q=Y.groups;for(let Z=0,st=Q.length;Z<st;Z++){let W=Q[Z],dt=$[W.materialIndex];if(dt&&dt.visible){let _t=E(C,dt,T,b);C.onBeforeShadow(s,C,D,F,Y,_t,W),s.renderBufferDirect(F,null,Y,_t,C,W),C.onAfterShadow(s,C,D,F,Y,_t,W)}}}else if($.visible){let Q=E(C,$,T,b);C.onBeforeShadow(s,C,D,F,Y,Q,null),s.renderBufferDirect(F,null,Y,Q,C,null),C.onAfterShadow(s,C,D,F,Y,Q,null)}}let k=C.children;for(let Y=0,$=k.length;Y<$;Y++)_(k[Y],D,F,T,b)}function R(C){C.target.removeEventListener("dispose",R);for(let F in c){let T=c[F],b=C.target.uuid;b in T&&(T[b].dispose(),delete T[b])}}}var sv={[La]:Ua,[Na]:Ba,[Fa]:za,[Ji]:Oa,[Ua]:La,[Ba]:Na,[za]:Fa,[Oa]:Ji};function rv(s,t){function e(){let z=!1,Mt=new _e,K=null,Ot=new _e(0,0,0,0);return{setMask:function(xt){K!==xt&&!z&&(s.colorMask(xt,xt,xt,xt),K=xt)},setLocked:function(xt){z=xt},setClear:function(xt,lt,Wt,ie,Me){Me===!0&&(xt*=ie,lt*=ie,Wt*=ie),Mt.set(xt,lt,Wt,ie),Ot.equals(Mt)===!1&&(s.clearColor(xt,lt,Wt,ie),Ot.copy(Mt))},reset:function(){z=!1,K=null,Ot.set(-1,0,0,0)}}}function n(){let z=!1,Mt=!1,K=null,Ot=null,xt=null;return{setReversed:function(lt){if(Mt!==lt){let Wt=t.get("EXT_clip_control");lt?Wt.clipControlEXT(Wt.LOWER_LEFT_EXT,Wt.ZERO_TO_ONE_EXT):Wt.clipControlEXT(Wt.LOWER_LEFT_EXT,Wt.NEGATIVE_ONE_TO_ONE_EXT),Mt=lt;let ie=xt;xt=null,this.setClear(ie)}},getReversed:function(){return Mt},setTest:function(lt){lt?nt(s.DEPTH_TEST):bt(s.DEPTH_TEST)},setMask:function(lt){K!==lt&&!z&&(s.depthMask(lt),K=lt)},setFunc:function(lt){if(Mt&&(lt=sv[lt]),Ot!==lt){switch(lt){case La:s.depthFunc(s.NEVER);break;case Ua:s.depthFunc(s.ALWAYS);break;case Na:s.depthFunc(s.LESS);break;case Ji:s.depthFunc(s.LEQUAL);break;case Fa:s.depthFunc(s.EQUAL);break;case Oa:s.depthFunc(s.GEQUAL);break;case Ba:s.depthFunc(s.GREATER);break;case za:s.depthFunc(s.NOTEQUAL);break;default:s.depthFunc(s.LEQUAL)}Ot=lt}},setLocked:function(lt){z=lt},setClear:function(lt){xt!==lt&&(Mt&&(lt=1-lt),s.clearDepth(lt),xt=lt)},reset:function(){z=!1,K=null,Ot=null,xt=null,Mt=!1}}}function i(){let z=!1,Mt=null,K=null,Ot=null,xt=null,lt=null,Wt=null,ie=null,Me=null;return{setTest:function(me){z||(me?nt(s.STENCIL_TEST):bt(s.STENCIL_TEST))},setMask:function(me){Mt!==me&&!z&&(s.stencilMask(me),Mt=me)},setFunc:function(me,Dn,En){(K!==me||Ot!==Dn||xt!==En)&&(s.stencilFunc(me,Dn,En),K=me,Ot=Dn,xt=En)},setOp:function(me,Dn,En){(lt!==me||Wt!==Dn||ie!==En)&&(s.stencilOp(me,Dn,En),lt=me,Wt=Dn,ie=En)},setLocked:function(me){z=me},setClear:function(me){Me!==me&&(s.clearStencil(me),Me=me)},reset:function(){z=!1,Mt=null,K=null,Ot=null,xt=null,lt=null,Wt=null,ie=null,Me=null}}}let r=new e,o=new n,a=new i,l=new WeakMap,c=new WeakMap,h={},u={},d=new WeakMap,f=[],v=null,y=!1,g=null,m=null,S=null,E=null,_=null,R=null,C=null,D=new Bt(0,0,0),F=0,T=!1,b=null,N=null,k=null,Y=null,$=null,Q=s.getParameter(s.MAX_COMBINED_TEXTURE_IMAGE_UNITS),Z=!1,st=0,W=s.getParameter(s.VERSION);W.indexOf("WebGL")!==-1?(st=parseFloat(/^WebGL (\d)/.exec(W)[1]),Z=st>=1):W.indexOf("OpenGL ES")!==-1&&(st=parseFloat(/^OpenGL ES (\d)/.exec(W)[1]),Z=st>=2);let dt=null,_t={},Dt=s.getParameter(s.SCISSOR_BOX),kt=s.getParameter(s.VIEWPORT),ht=new _e().fromArray(Dt),Ft=new _e().fromArray(kt);function zt(z,Mt,K,Ot){let xt=new Uint8Array(4),lt=s.createTexture();s.bindTexture(z,lt),s.texParameteri(z,s.TEXTURE_MIN_FILTER,s.NEAREST),s.texParameteri(z,s.TEXTURE_MAG_FILTER,s.NEAREST);for(let Wt=0;Wt<K;Wt++)z===s.TEXTURE_3D||z===s.TEXTURE_2D_ARRAY?s.texImage3D(Mt,0,s.RGBA,1,1,Ot,0,s.RGBA,s.UNSIGNED_BYTE,xt):s.texImage2D(Mt+Wt,0,s.RGBA,1,1,0,s.RGBA,s.UNSIGNED_BYTE,xt);return lt}let V={};V[s.TEXTURE_2D]=zt(s.TEXTURE_2D,s.TEXTURE_2D,1),V[s.TEXTURE_CUBE_MAP]=zt(s.TEXTURE_CUBE_MAP,s.TEXTURE_CUBE_MAP_POSITIVE_X,6),V[s.TEXTURE_2D_ARRAY]=zt(s.TEXTURE_2D_ARRAY,s.TEXTURE_2D_ARRAY,1,1),V[s.TEXTURE_3D]=zt(s.TEXTURE_3D,s.TEXTURE_3D,1,1),r.setClear(0,0,0,1),o.setClear(1),a.setClear(0),nt(s.DEPTH_TEST),o.setFunc(Ji),ot(!1),rt(Ic),nt(s.CULL_FACE),ut(wi);function nt(z){h[z]!==!0&&(s.enable(z),h[z]=!0)}function bt(z){h[z]!==!1&&(s.disable(z),h[z]=!1)}function Ut(z,Mt){return u[z]!==Mt?(s.bindFramebuffer(z,Mt),u[z]=Mt,z===s.DRAW_FRAMEBUFFER&&(u[s.FRAMEBUFFER]=Mt),z===s.FRAMEBUFFER&&(u[s.DRAW_FRAMEBUFFER]=Mt),!0):!1}function Nt(z,Mt){let K=f,Ot=!1;if(z){K=d.get(Mt),K===void 0&&(K=[],d.set(Mt,K));let xt=z.textures;if(K.length!==xt.length||K[0]!==s.COLOR_ATTACHMENT0){for(let lt=0,Wt=xt.length;lt<Wt;lt++)K[lt]=s.COLOR_ATTACHMENT0+lt;K.length=xt.length,Ot=!0}}else K[0]!==s.BACK&&(K[0]=s.BACK,Ot=!0);Ot&&s.drawBuffers(K)}function jt(z){return v!==z?(s.useProgram(z),v=z,!0):!1}let fe={[Bi]:s.FUNC_ADD,[Yh]:s.FUNC_SUBTRACT,[Zh]:s.FUNC_REVERSE_SUBTRACT};fe[$h]=s.MIN,fe[Jh]=s.MAX;let O={[Kh]:s.ZERO,[Qh]:s.ONE,[jh]:s.SRC_COLOR,[na]:s.SRC_ALPHA,[ru]:s.SRC_ALPHA_SATURATE,[iu]:s.DST_COLOR,[eu]:s.DST_ALPHA,[tu]:s.ONE_MINUS_SRC_COLOR,[ia]:s.ONE_MINUS_SRC_ALPHA,[su]:s.ONE_MINUS_DST_COLOR,[nu]:s.ONE_MINUS_DST_ALPHA,[ou]:s.CONSTANT_COLOR,[au]:s.ONE_MINUS_CONSTANT_COLOR,[lu]:s.CONSTANT_ALPHA,[cu]:s.ONE_MINUS_CONSTANT_ALPHA};function ut(z,Mt,K,Ot,xt,lt,Wt,ie,Me,me){if(z===wi){y===!0&&(bt(s.BLEND),y=!1);return}if(y===!1&&(nt(s.BLEND),y=!0),z!==qh){if(z!==g||me!==T){if((m!==Bi||_!==Bi)&&(s.blendEquation(s.FUNC_ADD),m=Bi,_=Bi),me)switch(z){case $i:s.blendFuncSeparate(s.ONE,s.ONE_MINUS_SRC_ALPHA,s.ONE,s.ONE_MINUS_SRC_ALPHA);break;case an:s.blendFunc(s.ONE,s.ONE);break;case Dc:s.blendFuncSeparate(s.ZERO,s.ONE_MINUS_SRC_COLOR,s.ZERO,s.ONE);break;case to:s.blendFuncSeparate(s.DST_COLOR,s.ONE_MINUS_SRC_ALPHA,s.ZERO,s.ONE);break;default:console.error("THREE.WebGLState: Invalid blending: ",z);break}else switch(z){case $i:s.blendFuncSeparate(s.SRC_ALPHA,s.ONE_MINUS_SRC_ALPHA,s.ONE,s.ONE_MINUS_SRC_ALPHA);break;case an:s.blendFuncSeparate(s.SRC_ALPHA,s.ONE,s.ONE,s.ONE);break;case Dc:console.error("THREE.WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case to:console.error("THREE.WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:console.error("THREE.WebGLState: Invalid blending: ",z);break}S=null,E=null,R=null,C=null,D.set(0,0,0),F=0,g=z,T=me}return}xt=xt||Mt,lt=lt||K,Wt=Wt||Ot,(Mt!==m||xt!==_)&&(s.blendEquationSeparate(fe[Mt],fe[xt]),m=Mt,_=xt),(K!==S||Ot!==E||lt!==R||Wt!==C)&&(s.blendFuncSeparate(O[K],O[Ot],O[lt],O[Wt]),S=K,E=Ot,R=lt,C=Wt),(ie.equals(D)===!1||Me!==F)&&(s.blendColor(ie.r,ie.g,ie.b,Me),D.copy(ie),F=Me),g=z,T=!1}function at(z,Mt){z.side===on?bt(s.CULL_FACE):nt(s.CULL_FACE);let K=z.side===Je;Mt&&(K=!K),ot(K),z.blending===$i&&z.transparent===!1?ut(wi):ut(z.blending,z.blendEquation,z.blendSrc,z.blendDst,z.blendEquationAlpha,z.blendSrcAlpha,z.blendDstAlpha,z.blendColor,z.blendAlpha,z.premultipliedAlpha),o.setFunc(z.depthFunc),o.setTest(z.depthTest),o.setMask(z.depthWrite),r.setMask(z.colorWrite);let Ot=z.stencilWrite;a.setTest(Ot),Ot&&(a.setMask(z.stencilWriteMask),a.setFunc(z.stencilFunc,z.stencilRef,z.stencilFuncMask),a.setOp(z.stencilFail,z.stencilZFail,z.stencilZPass)),mt(z.polygonOffset,z.polygonOffsetFactor,z.polygonOffsetUnits),z.alphaToCoverage===!0?nt(s.SAMPLE_ALPHA_TO_COVERAGE):bt(s.SAMPLE_ALPHA_TO_COVERAGE)}function ot(z){b!==z&&(z?s.frontFace(s.CW):s.frontFace(s.CCW),b=z)}function rt(z){z!==Wh?(nt(s.CULL_FACE),z!==N&&(z===Ic?s.cullFace(s.BACK):z===Xh?s.cullFace(s.FRONT):s.cullFace(s.FRONT_AND_BACK))):bt(s.CULL_FACE),N=z}function Rt(z){z!==k&&(Z&&s.lineWidth(z),k=z)}function mt(z,Mt,K){z?(nt(s.POLYGON_OFFSET_FILL),(Y!==Mt||$!==K)&&(s.polygonOffset(Mt,K),Y=Mt,$=K)):bt(s.POLYGON_OFFSET_FILL)}function Ct(z){z?nt(s.SCISSOR_TEST):bt(s.SCISSOR_TEST)}function ne(z){z===void 0&&(z=s.TEXTURE0+Q-1),dt!==z&&(s.activeTexture(z),dt=z)}function te(z,Mt,K){K===void 0&&(dt===null?K=s.TEXTURE0+Q-1:K=dt);let Ot=_t[K];Ot===void 0&&(Ot={type:void 0,texture:void 0},_t[K]=Ot),(Ot.type!==z||Ot.texture!==Mt)&&(dt!==K&&(s.activeTexture(K),dt=K),s.bindTexture(z,Mt||V[z]),Ot.type=z,Ot.texture=Mt)}function I(){let z=_t[dt];z!==void 0&&z.type!==void 0&&(s.bindTexture(z.type,null),z.type=void 0,z.texture=void 0)}function w(){try{s.compressedTexImage2D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function X(){try{s.compressedTexImage3D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function tt(){try{s.texSubImage2D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function ft(){try{s.texSubImage3D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function et(){try{s.compressedTexSubImage2D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function Ht(){try{s.compressedTexSubImage3D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function St(){try{s.texStorage2D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function Vt(){try{s.texStorage3D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function Gt(){try{s.texImage2D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function vt(){try{s.texImage3D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function Tt(z){ht.equals(z)===!1&&(s.scissor(z.x,z.y,z.z,z.w),ht.copy(z))}function Xt(z){Ft.equals(z)===!1&&(s.viewport(z.x,z.y,z.z,z.w),Ft.copy(z))}function qt(z,Mt){let K=c.get(Mt);K===void 0&&(K=new WeakMap,c.set(Mt,K));let Ot=K.get(z);Ot===void 0&&(Ot=s.getUniformBlockIndex(Mt,z.name),K.set(z,Ot))}function It(z,Mt){let Ot=c.get(Mt).get(z);l.get(Mt)!==Ot&&(s.uniformBlockBinding(Mt,Ot,z.__bindingPointIndex),l.set(Mt,Ot))}function Yt(){s.disable(s.BLEND),s.disable(s.CULL_FACE),s.disable(s.DEPTH_TEST),s.disable(s.POLYGON_OFFSET_FILL),s.disable(s.SCISSOR_TEST),s.disable(s.STENCIL_TEST),s.disable(s.SAMPLE_ALPHA_TO_COVERAGE),s.blendEquation(s.FUNC_ADD),s.blendFunc(s.ONE,s.ZERO),s.blendFuncSeparate(s.ONE,s.ZERO,s.ONE,s.ZERO),s.blendColor(0,0,0,0),s.colorMask(!0,!0,!0,!0),s.clearColor(0,0,0,0),s.depthMask(!0),s.depthFunc(s.LESS),o.setReversed(!1),s.clearDepth(1),s.stencilMask(4294967295),s.stencilFunc(s.ALWAYS,0,4294967295),s.stencilOp(s.KEEP,s.KEEP,s.KEEP),s.clearStencil(0),s.cullFace(s.BACK),s.frontFace(s.CCW),s.polygonOffset(0,0),s.activeTexture(s.TEXTURE0),s.bindFramebuffer(s.FRAMEBUFFER,null),s.bindFramebuffer(s.DRAW_FRAMEBUFFER,null),s.bindFramebuffer(s.READ_FRAMEBUFFER,null),s.useProgram(null),s.lineWidth(1),s.scissor(0,0,s.canvas.width,s.canvas.height),s.viewport(0,0,s.canvas.width,s.canvas.height),h={},dt=null,_t={},u={},d=new WeakMap,f=[],v=null,y=!1,g=null,m=null,S=null,E=null,_=null,R=null,C=null,D=new Bt(0,0,0),F=0,T=!1,b=null,N=null,k=null,Y=null,$=null,ht.set(0,0,s.canvas.width,s.canvas.height),Ft.set(0,0,s.canvas.width,s.canvas.height),r.reset(),o.reset(),a.reset()}return{buffers:{color:r,depth:o,stencil:a},enable:nt,disable:bt,bindFramebuffer:Ut,drawBuffers:Nt,useProgram:jt,setBlending:ut,setMaterial:at,setFlipSided:ot,setCullFace:rt,setLineWidth:Rt,setPolygonOffset:mt,setScissorTest:Ct,activeTexture:ne,bindTexture:te,unbindTexture:I,compressedTexImage2D:w,compressedTexImage3D:X,texImage2D:Gt,texImage3D:vt,updateUBOMapping:qt,uniformBlockBinding:It,texStorage2D:St,texStorage3D:Vt,texSubImage2D:tt,texSubImage3D:ft,compressedTexSubImage2D:et,compressedTexSubImage3D:Ht,scissor:Tt,viewport:Xt,reset:Yt}}function ov(s,t,e,n,i,r,o){let a=t.has("WEBGL_multisampled_render_to_texture")?t.get("WEBGL_multisampled_render_to_texture"):null,l=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),c=new pt,h=new WeakMap,u,d=new WeakMap,f=!1;try{f=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function v(I,w){return f?new OffscreenCanvas(I,w):Ps("canvas")}function y(I,w,X){let tt=1,ft=te(I);if((ft.width>X||ft.height>X)&&(tt=X/Math.max(ft.width,ft.height)),tt<1)if(typeof HTMLImageElement<"u"&&I instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&I instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&I instanceof ImageBitmap||typeof VideoFrame<"u"&&I instanceof VideoFrame){let et=Math.floor(tt*ft.width),Ht=Math.floor(tt*ft.height);u===void 0&&(u=v(et,Ht));let St=w?v(et,Ht):u;return St.width=et,St.height=Ht,St.getContext("2d").drawImage(I,0,0,et,Ht),console.warn("THREE.WebGLRenderer: Texture has been resized from ("+ft.width+"x"+ft.height+") to ("+et+"x"+Ht+")."),St}else return"data"in I&&console.warn("THREE.WebGLRenderer: Image in DataTexture is too big ("+ft.width+"x"+ft.height+")."),I;return I}function g(I){return I.generateMipmaps}function m(I){s.generateMipmap(I)}function S(I){return I.isWebGLCubeRenderTarget?s.TEXTURE_CUBE_MAP:I.isWebGL3DRenderTarget?s.TEXTURE_3D:I.isWebGLArrayRenderTarget||I.isCompressedArrayTexture?s.TEXTURE_2D_ARRAY:s.TEXTURE_2D}function E(I,w,X,tt,ft=!1){if(I!==null){if(s[I]!==void 0)return s[I];console.warn("THREE.WebGLRenderer: Attempt to use non-existing WebGL internal format '"+I+"'")}let et=w;if(w===s.RED&&(X===s.FLOAT&&(et=s.R32F),X===s.HALF_FLOAT&&(et=s.R16F),X===s.UNSIGNED_BYTE&&(et=s.R8)),w===s.RED_INTEGER&&(X===s.UNSIGNED_BYTE&&(et=s.R8UI),X===s.UNSIGNED_SHORT&&(et=s.R16UI),X===s.UNSIGNED_INT&&(et=s.R32UI),X===s.BYTE&&(et=s.R8I),X===s.SHORT&&(et=s.R16I),X===s.INT&&(et=s.R32I)),w===s.RG&&(X===s.FLOAT&&(et=s.RG32F),X===s.HALF_FLOAT&&(et=s.RG16F),X===s.UNSIGNED_BYTE&&(et=s.RG8)),w===s.RG_INTEGER&&(X===s.UNSIGNED_BYTE&&(et=s.RG8UI),X===s.UNSIGNED_SHORT&&(et=s.RG16UI),X===s.UNSIGNED_INT&&(et=s.RG32UI),X===s.BYTE&&(et=s.RG8I),X===s.SHORT&&(et=s.RG16I),X===s.INT&&(et=s.RG32I)),w===s.RGB_INTEGER&&(X===s.UNSIGNED_BYTE&&(et=s.RGB8UI),X===s.UNSIGNED_SHORT&&(et=s.RGB16UI),X===s.UNSIGNED_INT&&(et=s.RGB32UI),X===s.BYTE&&(et=s.RGB8I),X===s.SHORT&&(et=s.RGB16I),X===s.INT&&(et=s.RGB32I)),w===s.RGBA_INTEGER&&(X===s.UNSIGNED_BYTE&&(et=s.RGBA8UI),X===s.UNSIGNED_SHORT&&(et=s.RGBA16UI),X===s.UNSIGNED_INT&&(et=s.RGBA32UI),X===s.BYTE&&(et=s.RGBA8I),X===s.SHORT&&(et=s.RGBA16I),X===s.INT&&(et=s.RGBA32I)),w===s.RGB&&(X===s.UNSIGNED_INT_5_9_9_9_REV&&(et=s.RGB9_E5),X===s.UNSIGNED_INT_10F_11F_11F_REV&&(et=s.R11F_G11F_B10F)),w===s.RGBA){let Ht=ft?yr:de.getTransfer(tt);X===s.FLOAT&&(et=s.RGBA32F),X===s.HALF_FLOAT&&(et=s.RGBA16F),X===s.UNSIGNED_BYTE&&(et=Ht===ye?s.SRGB8_ALPHA8:s.RGBA8),X===s.UNSIGNED_SHORT_4_4_4_4&&(et=s.RGBA4),X===s.UNSIGNED_SHORT_5_5_5_1&&(et=s.RGB5_A1)}return(et===s.R16F||et===s.R32F||et===s.RG16F||et===s.RG32F||et===s.RGBA16F||et===s.RGBA32F)&&t.get("EXT_color_buffer_float"),et}function _(I,w){let X;return I?w===null||w===ti||w===Xs?X=s.DEPTH24_STENCIL8:w===ln?X=s.DEPTH32F_STENCIL8:w===Ws&&(X=s.DEPTH24_STENCIL8,console.warn("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):w===null||w===ti||w===Xs?X=s.DEPTH_COMPONENT24:w===ln?X=s.DEPTH_COMPONENT32F:w===Ws&&(X=s.DEPTH_COMPONENT16),X}function R(I,w){return g(I)===!0||I.isFramebufferTexture&&I.minFilter!==dn&&I.minFilter!==Le?Math.log2(Math.max(w.width,w.height))+1:I.mipmaps!==void 0&&I.mipmaps.length>0?I.mipmaps.length:I.isCompressedTexture&&Array.isArray(I.image)?w.mipmaps.length:1}function C(I){let w=I.target;w.removeEventListener("dispose",C),F(w),w.isVideoTexture&&h.delete(w)}function D(I){let w=I.target;w.removeEventListener("dispose",D),b(w)}function F(I){let w=n.get(I);if(w.__webglInit===void 0)return;let X=I.source,tt=d.get(X);if(tt){let ft=tt[w.__cacheKey];ft.usedTimes--,ft.usedTimes===0&&T(I),Object.keys(tt).length===0&&d.delete(X)}n.remove(I)}function T(I){let w=n.get(I);s.deleteTexture(w.__webglTexture);let X=I.source,tt=d.get(X);delete tt[w.__cacheKey],o.memory.textures--}function b(I){let w=n.get(I);if(I.depthTexture&&(I.depthTexture.dispose(),n.remove(I.depthTexture)),I.isWebGLCubeRenderTarget)for(let tt=0;tt<6;tt++){if(Array.isArray(w.__webglFramebuffer[tt]))for(let ft=0;ft<w.__webglFramebuffer[tt].length;ft++)s.deleteFramebuffer(w.__webglFramebuffer[tt][ft]);else s.deleteFramebuffer(w.__webglFramebuffer[tt]);w.__webglDepthbuffer&&s.deleteRenderbuffer(w.__webglDepthbuffer[tt])}else{if(Array.isArray(w.__webglFramebuffer))for(let tt=0;tt<w.__webglFramebuffer.length;tt++)s.deleteFramebuffer(w.__webglFramebuffer[tt]);else s.deleteFramebuffer(w.__webglFramebuffer);if(w.__webglDepthbuffer&&s.deleteRenderbuffer(w.__webglDepthbuffer),w.__webglMultisampledFramebuffer&&s.deleteFramebuffer(w.__webglMultisampledFramebuffer),w.__webglColorRenderbuffer)for(let tt=0;tt<w.__webglColorRenderbuffer.length;tt++)w.__webglColorRenderbuffer[tt]&&s.deleteRenderbuffer(w.__webglColorRenderbuffer[tt]);w.__webglDepthRenderbuffer&&s.deleteRenderbuffer(w.__webglDepthRenderbuffer)}let X=I.textures;for(let tt=0,ft=X.length;tt<ft;tt++){let et=n.get(X[tt]);et.__webglTexture&&(s.deleteTexture(et.__webglTexture),o.memory.textures--),n.remove(X[tt])}n.remove(I)}let N=0;function k(){N=0}function Y(){let I=N;return I>=i.maxTextures&&console.warn("THREE.WebGLTextures: Trying to use "+I+" texture units while this GPU supports only "+i.maxTextures),N+=1,I}function $(I){let w=[];return w.push(I.wrapS),w.push(I.wrapT),w.push(I.wrapR||0),w.push(I.magFilter),w.push(I.minFilter),w.push(I.anisotropy),w.push(I.internalFormat),w.push(I.format),w.push(I.type),w.push(I.generateMipmaps),w.push(I.premultiplyAlpha),w.push(I.flipY),w.push(I.unpackAlignment),w.push(I.colorSpace),w.join()}function Q(I,w){let X=n.get(I);if(I.isVideoTexture&&Ct(I),I.isRenderTargetTexture===!1&&I.isExternalTexture!==!0&&I.version>0&&X.__version!==I.version){let tt=I.image;if(tt===null)console.warn("THREE.WebGLRenderer: Texture marked for update but no image data found.");else if(tt.complete===!1)console.warn("THREE.WebGLRenderer: Texture marked for update but image is incomplete");else{V(X,I,w);return}}else I.isExternalTexture&&(X.__webglTexture=I.sourceTexture?I.sourceTexture:null);e.bindTexture(s.TEXTURE_2D,X.__webglTexture,s.TEXTURE0+w)}function Z(I,w){let X=n.get(I);if(I.isRenderTargetTexture===!1&&I.version>0&&X.__version!==I.version){V(X,I,w);return}e.bindTexture(s.TEXTURE_2D_ARRAY,X.__webglTexture,s.TEXTURE0+w)}function st(I,w){let X=n.get(I);if(I.isRenderTargetTexture===!1&&I.version>0&&X.__version!==I.version){V(X,I,w);return}e.bindTexture(s.TEXTURE_3D,X.__webglTexture,s.TEXTURE0+w)}function W(I,w){let X=n.get(I);if(I.version>0&&X.__version!==I.version){nt(X,I,w);return}e.bindTexture(s.TEXTURE_CUBE_MAP,X.__webglTexture,s.TEXTURE0+w)}let dt={[sn]:s.REPEAT,[Jn]:s.CLAMP_TO_EDGE,[sa]:s.MIRRORED_REPEAT},_t={[dn]:s.NEAREST,[_u]:s.NEAREST_MIPMAP_NEAREST,[no]:s.NEAREST_MIPMAP_LINEAR,[Le]:s.LINEAR,[Ha]:s.LINEAR_MIPMAP_NEAREST,[Hn]:s.LINEAR_MIPMAP_LINEAR},Dt={[Eu]:s.NEVER,[Cu]:s.ALWAYS,[wu]:s.LESS,[Vc]:s.LEQUAL,[bu]:s.EQUAL,[Ru]:s.GEQUAL,[Tu]:s.GREATER,[Au]:s.NOTEQUAL};function kt(I,w){if(w.type===ln&&t.has("OES_texture_float_linear")===!1&&(w.magFilter===Le||w.magFilter===Ha||w.magFilter===no||w.magFilter===Hn||w.minFilter===Le||w.minFilter===Ha||w.minFilter===no||w.minFilter===Hn)&&console.warn("THREE.WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device."),s.texParameteri(I,s.TEXTURE_WRAP_S,dt[w.wrapS]),s.texParameteri(I,s.TEXTURE_WRAP_T,dt[w.wrapT]),(I===s.TEXTURE_3D||I===s.TEXTURE_2D_ARRAY)&&s.texParameteri(I,s.TEXTURE_WRAP_R,dt[w.wrapR]),s.texParameteri(I,s.TEXTURE_MAG_FILTER,_t[w.magFilter]),s.texParameteri(I,s.TEXTURE_MIN_FILTER,_t[w.minFilter]),w.compareFunction&&(s.texParameteri(I,s.TEXTURE_COMPARE_MODE,s.COMPARE_REF_TO_TEXTURE),s.texParameteri(I,s.TEXTURE_COMPARE_FUNC,Dt[w.compareFunction])),t.has("EXT_texture_filter_anisotropic")===!0){if(w.magFilter===dn||w.minFilter!==no&&w.minFilter!==Hn||w.type===ln&&t.has("OES_texture_float_linear")===!1)return;if(w.anisotropy>1||n.get(w).__currentAnisotropy){let X=t.get("EXT_texture_filter_anisotropic");s.texParameterf(I,X.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(w.anisotropy,i.getMaxAnisotropy())),n.get(w).__currentAnisotropy=w.anisotropy}}}function ht(I,w){let X=!1;I.__webglInit===void 0&&(I.__webglInit=!0,w.addEventListener("dispose",C));let tt=w.source,ft=d.get(tt);ft===void 0&&(ft={},d.set(tt,ft));let et=$(w);if(et!==I.__cacheKey){ft[et]===void 0&&(ft[et]={texture:s.createTexture(),usedTimes:0},o.memory.textures++,X=!0),ft[et].usedTimes++;let Ht=ft[I.__cacheKey];Ht!==void 0&&(ft[I.__cacheKey].usedTimes--,Ht.usedTimes===0&&T(w)),I.__cacheKey=et,I.__webglTexture=ft[et].texture}return X}function Ft(I,w,X){return Math.floor(Math.floor(I/X)/w)}function zt(I,w,X,tt){let et=I.updateRanges;if(et.length===0)e.texSubImage2D(s.TEXTURE_2D,0,0,0,w.width,w.height,X,tt,w.data);else{et.sort((vt,Tt)=>vt.start-Tt.start);let Ht=0;for(let vt=1;vt<et.length;vt++){let Tt=et[Ht],Xt=et[vt],qt=Tt.start+Tt.count,It=Ft(Xt.start,w.width,4),Yt=Ft(Tt.start,w.width,4);Xt.start<=qt+1&&It===Yt&&Ft(Xt.start+Xt.count-1,w.width,4)===It?Tt.count=Math.max(Tt.count,Xt.start+Xt.count-Tt.start):(++Ht,et[Ht]=Xt)}et.length=Ht+1;let St=s.getParameter(s.UNPACK_ROW_LENGTH),Vt=s.getParameter(s.UNPACK_SKIP_PIXELS),Gt=s.getParameter(s.UNPACK_SKIP_ROWS);s.pixelStorei(s.UNPACK_ROW_LENGTH,w.width);for(let vt=0,Tt=et.length;vt<Tt;vt++){let Xt=et[vt],qt=Math.floor(Xt.start/4),It=Math.ceil(Xt.count/4),Yt=qt%w.width,z=Math.floor(qt/w.width),Mt=It,K=1;s.pixelStorei(s.UNPACK_SKIP_PIXELS,Yt),s.pixelStorei(s.UNPACK_SKIP_ROWS,z),e.texSubImage2D(s.TEXTURE_2D,0,Yt,z,Mt,K,X,tt,w.data)}I.clearUpdateRanges(),s.pixelStorei(s.UNPACK_ROW_LENGTH,St),s.pixelStorei(s.UNPACK_SKIP_PIXELS,Vt),s.pixelStorei(s.UNPACK_SKIP_ROWS,Gt)}}function V(I,w,X){let tt=s.TEXTURE_2D;(w.isDataArrayTexture||w.isCompressedArrayTexture)&&(tt=s.TEXTURE_2D_ARRAY),w.isData3DTexture&&(tt=s.TEXTURE_3D);let ft=ht(I,w),et=w.source;e.bindTexture(tt,I.__webglTexture,s.TEXTURE0+X);let Ht=n.get(et);if(et.version!==Ht.__version||ft===!0){e.activeTexture(s.TEXTURE0+X);let St=de.getPrimaries(de.workingColorSpace),Vt=w.colorSpace===Vn?null:de.getPrimaries(w.colorSpace),Gt=w.colorSpace===Vn||St===Vt?s.NONE:s.BROWSER_DEFAULT_WEBGL;s.pixelStorei(s.UNPACK_FLIP_Y_WEBGL,w.flipY),s.pixelStorei(s.UNPACK_PREMULTIPLY_ALPHA_WEBGL,w.premultiplyAlpha),s.pixelStorei(s.UNPACK_ALIGNMENT,w.unpackAlignment),s.pixelStorei(s.UNPACK_COLORSPACE_CONVERSION_WEBGL,Gt);let vt=y(w.image,!1,i.maxTextureSize);vt=ne(w,vt);let Tt=r.convert(w.format,w.colorSpace),Xt=r.convert(w.type),qt=E(w.internalFormat,Tt,Xt,w.colorSpace,w.isVideoTexture);kt(tt,w);let It,Yt=w.mipmaps,z=w.isVideoTexture!==!0,Mt=Ht.__version===void 0||ft===!0,K=et.dataReady,Ot=R(w,vt);if(w.isDepthTexture)qt=_(w.format===qs,w.type),Mt&&(z?e.texStorage2D(s.TEXTURE_2D,1,qt,vt.width,vt.height):e.texImage2D(s.TEXTURE_2D,0,qt,vt.width,vt.height,0,Tt,Xt,null));else if(w.isDataTexture)if(Yt.length>0){z&&Mt&&e.texStorage2D(s.TEXTURE_2D,Ot,qt,Yt[0].width,Yt[0].height);for(let xt=0,lt=Yt.length;xt<lt;xt++)It=Yt[xt],z?K&&e.texSubImage2D(s.TEXTURE_2D,xt,0,0,It.width,It.height,Tt,Xt,It.data):e.texImage2D(s.TEXTURE_2D,xt,qt,It.width,It.height,0,Tt,Xt,It.data);w.generateMipmaps=!1}else z?(Mt&&e.texStorage2D(s.TEXTURE_2D,Ot,qt,vt.width,vt.height),K&&zt(w,vt,Tt,Xt)):e.texImage2D(s.TEXTURE_2D,0,qt,vt.width,vt.height,0,Tt,Xt,vt.data);else if(w.isCompressedTexture)if(w.isCompressedArrayTexture){z&&Mt&&e.texStorage3D(s.TEXTURE_2D_ARRAY,Ot,qt,Yt[0].width,Yt[0].height,vt.depth);for(let xt=0,lt=Yt.length;xt<lt;xt++)if(It=Yt[xt],w.format!==Be)if(Tt!==null)if(z){if(K)if(w.layerUpdates.size>0){let Wt=Zc(It.width,It.height,w.format,w.type);for(let ie of w.layerUpdates){let Me=It.data.subarray(ie*Wt/It.data.BYTES_PER_ELEMENT,(ie+1)*Wt/It.data.BYTES_PER_ELEMENT);e.compressedTexSubImage3D(s.TEXTURE_2D_ARRAY,xt,0,0,ie,It.width,It.height,1,Tt,Me)}w.clearLayerUpdates()}else e.compressedTexSubImage3D(s.TEXTURE_2D_ARRAY,xt,0,0,0,It.width,It.height,vt.depth,Tt,It.data)}else e.compressedTexImage3D(s.TEXTURE_2D_ARRAY,xt,qt,It.width,It.height,vt.depth,0,It.data,0,0);else console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else z?K&&e.texSubImage3D(s.TEXTURE_2D_ARRAY,xt,0,0,0,It.width,It.height,vt.depth,Tt,Xt,It.data):e.texImage3D(s.TEXTURE_2D_ARRAY,xt,qt,It.width,It.height,vt.depth,0,Tt,Xt,It.data)}else{z&&Mt&&e.texStorage2D(s.TEXTURE_2D,Ot,qt,Yt[0].width,Yt[0].height);for(let xt=0,lt=Yt.length;xt<lt;xt++)It=Yt[xt],w.format!==Be?Tt!==null?z?K&&e.compressedTexSubImage2D(s.TEXTURE_2D,xt,0,0,It.width,It.height,Tt,It.data):e.compressedTexImage2D(s.TEXTURE_2D,xt,qt,It.width,It.height,0,It.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):z?K&&e.texSubImage2D(s.TEXTURE_2D,xt,0,0,It.width,It.height,Tt,Xt,It.data):e.texImage2D(s.TEXTURE_2D,xt,qt,It.width,It.height,0,Tt,Xt,It.data)}else if(w.isDataArrayTexture)if(z){if(Mt&&e.texStorage3D(s.TEXTURE_2D_ARRAY,Ot,qt,vt.width,vt.height,vt.depth),K)if(w.layerUpdates.size>0){let xt=Zc(vt.width,vt.height,w.format,w.type);for(let lt of w.layerUpdates){let Wt=vt.data.subarray(lt*xt/vt.data.BYTES_PER_ELEMENT,(lt+1)*xt/vt.data.BYTES_PER_ELEMENT);e.texSubImage3D(s.TEXTURE_2D_ARRAY,0,0,0,lt,vt.width,vt.height,1,Tt,Xt,Wt)}w.clearLayerUpdates()}else e.texSubImage3D(s.TEXTURE_2D_ARRAY,0,0,0,0,vt.width,vt.height,vt.depth,Tt,Xt,vt.data)}else e.texImage3D(s.TEXTURE_2D_ARRAY,0,qt,vt.width,vt.height,vt.depth,0,Tt,Xt,vt.data);else if(w.isData3DTexture)z?(Mt&&e.texStorage3D(s.TEXTURE_3D,Ot,qt,vt.width,vt.height,vt.depth),K&&e.texSubImage3D(s.TEXTURE_3D,0,0,0,0,vt.width,vt.height,vt.depth,Tt,Xt,vt.data)):e.texImage3D(s.TEXTURE_3D,0,qt,vt.width,vt.height,vt.depth,0,Tt,Xt,vt.data);else if(w.isFramebufferTexture){if(Mt)if(z)e.texStorage2D(s.TEXTURE_2D,Ot,qt,vt.width,vt.height);else{let xt=vt.width,lt=vt.height;for(let Wt=0;Wt<Ot;Wt++)e.texImage2D(s.TEXTURE_2D,Wt,qt,xt,lt,0,Tt,Xt,null),xt>>=1,lt>>=1}}else if(Yt.length>0){if(z&&Mt){let xt=te(Yt[0]);e.texStorage2D(s.TEXTURE_2D,Ot,qt,xt.width,xt.height)}for(let xt=0,lt=Yt.length;xt<lt;xt++)It=Yt[xt],z?K&&e.texSubImage2D(s.TEXTURE_2D,xt,0,0,Tt,Xt,It):e.texImage2D(s.TEXTURE_2D,xt,qt,Tt,Xt,It);w.generateMipmaps=!1}else if(z){if(Mt){let xt=te(vt);e.texStorage2D(s.TEXTURE_2D,Ot,qt,xt.width,xt.height)}K&&e.texSubImage2D(s.TEXTURE_2D,0,0,0,Tt,Xt,vt)}else e.texImage2D(s.TEXTURE_2D,0,qt,Tt,Xt,vt);g(w)&&m(tt),Ht.__version=et.version,w.onUpdate&&w.onUpdate(w)}I.__version=w.version}function nt(I,w,X){if(w.image.length!==6)return;let tt=ht(I,w),ft=w.source;e.bindTexture(s.TEXTURE_CUBE_MAP,I.__webglTexture,s.TEXTURE0+X);let et=n.get(ft);if(ft.version!==et.__version||tt===!0){e.activeTexture(s.TEXTURE0+X);let Ht=de.getPrimaries(de.workingColorSpace),St=w.colorSpace===Vn?null:de.getPrimaries(w.colorSpace),Vt=w.colorSpace===Vn||Ht===St?s.NONE:s.BROWSER_DEFAULT_WEBGL;s.pixelStorei(s.UNPACK_FLIP_Y_WEBGL,w.flipY),s.pixelStorei(s.UNPACK_PREMULTIPLY_ALPHA_WEBGL,w.premultiplyAlpha),s.pixelStorei(s.UNPACK_ALIGNMENT,w.unpackAlignment),s.pixelStorei(s.UNPACK_COLORSPACE_CONVERSION_WEBGL,Vt);let Gt=w.isCompressedTexture||w.image[0].isCompressedTexture,vt=w.image[0]&&w.image[0].isDataTexture,Tt=[];for(let lt=0;lt<6;lt++)!Gt&&!vt?Tt[lt]=y(w.image[lt],!0,i.maxCubemapSize):Tt[lt]=vt?w.image[lt].image:w.image[lt],Tt[lt]=ne(w,Tt[lt]);let Xt=Tt[0],qt=r.convert(w.format,w.colorSpace),It=r.convert(w.type),Yt=E(w.internalFormat,qt,It,w.colorSpace),z=w.isVideoTexture!==!0,Mt=et.__version===void 0||tt===!0,K=ft.dataReady,Ot=R(w,Xt);kt(s.TEXTURE_CUBE_MAP,w);let xt;if(Gt){z&&Mt&&e.texStorage2D(s.TEXTURE_CUBE_MAP,Ot,Yt,Xt.width,Xt.height);for(let lt=0;lt<6;lt++){xt=Tt[lt].mipmaps;for(let Wt=0;Wt<xt.length;Wt++){let ie=xt[Wt];w.format!==Be?qt!==null?z?K&&e.compressedTexSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+lt,Wt,0,0,ie.width,ie.height,qt,ie.data):e.compressedTexImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+lt,Wt,Yt,ie.width,ie.height,0,ie.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):z?K&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+lt,Wt,0,0,ie.width,ie.height,qt,It,ie.data):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+lt,Wt,Yt,ie.width,ie.height,0,qt,It,ie.data)}}}else{if(xt=w.mipmaps,z&&Mt){xt.length>0&&Ot++;let lt=te(Tt[0]);e.texStorage2D(s.TEXTURE_CUBE_MAP,Ot,Yt,lt.width,lt.height)}for(let lt=0;lt<6;lt++)if(vt){z?K&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+lt,0,0,0,Tt[lt].width,Tt[lt].height,qt,It,Tt[lt].data):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+lt,0,Yt,Tt[lt].width,Tt[lt].height,0,qt,It,Tt[lt].data);for(let Wt=0;Wt<xt.length;Wt++){let Me=xt[Wt].image[lt].image;z?K&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+lt,Wt+1,0,0,Me.width,Me.height,qt,It,Me.data):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+lt,Wt+1,Yt,Me.width,Me.height,0,qt,It,Me.data)}}else{z?K&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+lt,0,0,0,qt,It,Tt[lt]):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+lt,0,Yt,qt,It,Tt[lt]);for(let Wt=0;Wt<xt.length;Wt++){let ie=xt[Wt];z?K&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+lt,Wt+1,0,0,qt,It,ie.image[lt]):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+lt,Wt+1,Yt,qt,It,ie.image[lt])}}}g(w)&&m(s.TEXTURE_CUBE_MAP),et.__version=ft.version,w.onUpdate&&w.onUpdate(w)}I.__version=w.version}function bt(I,w,X,tt,ft,et){let Ht=r.convert(X.format,X.colorSpace),St=r.convert(X.type),Vt=E(X.internalFormat,Ht,St,X.colorSpace),Gt=n.get(w),vt=n.get(X);if(vt.__renderTarget=w,!Gt.__hasExternalTextures){let Tt=Math.max(1,w.width>>et),Xt=Math.max(1,w.height>>et);ft===s.TEXTURE_3D||ft===s.TEXTURE_2D_ARRAY?e.texImage3D(ft,et,Vt,Tt,Xt,w.depth,0,Ht,St,null):e.texImage2D(ft,et,Vt,Tt,Xt,0,Ht,St,null)}e.bindFramebuffer(s.FRAMEBUFFER,I),mt(w)?a.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,tt,ft,vt.__webglTexture,0,Rt(w)):(ft===s.TEXTURE_2D||ft>=s.TEXTURE_CUBE_MAP_POSITIVE_X&&ft<=s.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&s.framebufferTexture2D(s.FRAMEBUFFER,tt,ft,vt.__webglTexture,et),e.bindFramebuffer(s.FRAMEBUFFER,null)}function Ut(I,w,X){if(s.bindRenderbuffer(s.RENDERBUFFER,I),w.depthBuffer){let tt=w.depthTexture,ft=tt&&tt.isDepthTexture?tt.type:null,et=_(w.stencilBuffer,ft),Ht=w.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,St=Rt(w);mt(w)?a.renderbufferStorageMultisampleEXT(s.RENDERBUFFER,St,et,w.width,w.height):X?s.renderbufferStorageMultisample(s.RENDERBUFFER,St,et,w.width,w.height):s.renderbufferStorage(s.RENDERBUFFER,et,w.width,w.height),s.framebufferRenderbuffer(s.FRAMEBUFFER,Ht,s.RENDERBUFFER,I)}else{let tt=w.textures;for(let ft=0;ft<tt.length;ft++){let et=tt[ft],Ht=r.convert(et.format,et.colorSpace),St=r.convert(et.type),Vt=E(et.internalFormat,Ht,St,et.colorSpace),Gt=Rt(w);X&&mt(w)===!1?s.renderbufferStorageMultisample(s.RENDERBUFFER,Gt,Vt,w.width,w.height):mt(w)?a.renderbufferStorageMultisampleEXT(s.RENDERBUFFER,Gt,Vt,w.width,w.height):s.renderbufferStorage(s.RENDERBUFFER,Vt,w.width,w.height)}}s.bindRenderbuffer(s.RENDERBUFFER,null)}function Nt(I,w){if(w&&w.isWebGLCubeRenderTarget)throw new Error("Depth Texture with cube render targets is not supported");if(e.bindFramebuffer(s.FRAMEBUFFER,I),!(w.depthTexture&&w.depthTexture.isDepthTexture))throw new Error("renderTarget.depthTexture must be an instance of THREE.DepthTexture");let tt=n.get(w.depthTexture);tt.__renderTarget=w,(!tt.__webglTexture||w.depthTexture.image.width!==w.width||w.depthTexture.image.height!==w.height)&&(w.depthTexture.image.width=w.width,w.depthTexture.image.height=w.height,w.depthTexture.needsUpdate=!0),Q(w.depthTexture,0);let ft=tt.__webglTexture,et=Rt(w);if(w.depthTexture.format===Is)mt(w)?a.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,s.DEPTH_ATTACHMENT,s.TEXTURE_2D,ft,0,et):s.framebufferTexture2D(s.FRAMEBUFFER,s.DEPTH_ATTACHMENT,s.TEXTURE_2D,ft,0);else if(w.depthTexture.format===qs)mt(w)?a.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,s.DEPTH_STENCIL_ATTACHMENT,s.TEXTURE_2D,ft,0,et):s.framebufferTexture2D(s.FRAMEBUFFER,s.DEPTH_STENCIL_ATTACHMENT,s.TEXTURE_2D,ft,0);else throw new Error("Unknown depthTexture format")}function jt(I){let w=n.get(I),X=I.isWebGLCubeRenderTarget===!0;if(w.__boundDepthTexture!==I.depthTexture){let tt=I.depthTexture;if(w.__depthDisposeCallback&&w.__depthDisposeCallback(),tt){let ft=()=>{delete w.__boundDepthTexture,delete w.__depthDisposeCallback,tt.removeEventListener("dispose",ft)};tt.addEventListener("dispose",ft),w.__depthDisposeCallback=ft}w.__boundDepthTexture=tt}if(I.depthTexture&&!w.__autoAllocateDepthBuffer){if(X)throw new Error("target.depthTexture not supported in Cube render targets");let tt=I.texture.mipmaps;tt&&tt.length>0?Nt(w.__webglFramebuffer[0],I):Nt(w.__webglFramebuffer,I)}else if(X){w.__webglDepthbuffer=[];for(let tt=0;tt<6;tt++)if(e.bindFramebuffer(s.FRAMEBUFFER,w.__webglFramebuffer[tt]),w.__webglDepthbuffer[tt]===void 0)w.__webglDepthbuffer[tt]=s.createRenderbuffer(),Ut(w.__webglDepthbuffer[tt],I,!1);else{let ft=I.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,et=w.__webglDepthbuffer[tt];s.bindRenderbuffer(s.RENDERBUFFER,et),s.framebufferRenderbuffer(s.FRAMEBUFFER,ft,s.RENDERBUFFER,et)}}else{let tt=I.texture.mipmaps;if(tt&&tt.length>0?e.bindFramebuffer(s.FRAMEBUFFER,w.__webglFramebuffer[0]):e.bindFramebuffer(s.FRAMEBUFFER,w.__webglFramebuffer),w.__webglDepthbuffer===void 0)w.__webglDepthbuffer=s.createRenderbuffer(),Ut(w.__webglDepthbuffer,I,!1);else{let ft=I.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,et=w.__webglDepthbuffer;s.bindRenderbuffer(s.RENDERBUFFER,et),s.framebufferRenderbuffer(s.FRAMEBUFFER,ft,s.RENDERBUFFER,et)}}e.bindFramebuffer(s.FRAMEBUFFER,null)}function fe(I,w,X){let tt=n.get(I);w!==void 0&&bt(tt.__webglFramebuffer,I,I.texture,s.COLOR_ATTACHMENT0,s.TEXTURE_2D,0),X!==void 0&&jt(I)}function O(I){let w=I.texture,X=n.get(I),tt=n.get(w);I.addEventListener("dispose",D);let ft=I.textures,et=I.isWebGLCubeRenderTarget===!0,Ht=ft.length>1;if(Ht||(tt.__webglTexture===void 0&&(tt.__webglTexture=s.createTexture()),tt.__version=w.version,o.memory.textures++),et){X.__webglFramebuffer=[];for(let St=0;St<6;St++)if(w.mipmaps&&w.mipmaps.length>0){X.__webglFramebuffer[St]=[];for(let Vt=0;Vt<w.mipmaps.length;Vt++)X.__webglFramebuffer[St][Vt]=s.createFramebuffer()}else X.__webglFramebuffer[St]=s.createFramebuffer()}else{if(w.mipmaps&&w.mipmaps.length>0){X.__webglFramebuffer=[];for(let St=0;St<w.mipmaps.length;St++)X.__webglFramebuffer[St]=s.createFramebuffer()}else X.__webglFramebuffer=s.createFramebuffer();if(Ht)for(let St=0,Vt=ft.length;St<Vt;St++){let Gt=n.get(ft[St]);Gt.__webglTexture===void 0&&(Gt.__webglTexture=s.createTexture(),o.memory.textures++)}if(I.samples>0&&mt(I)===!1){X.__webglMultisampledFramebuffer=s.createFramebuffer(),X.__webglColorRenderbuffer=[],e.bindFramebuffer(s.FRAMEBUFFER,X.__webglMultisampledFramebuffer);for(let St=0;St<ft.length;St++){let Vt=ft[St];X.__webglColorRenderbuffer[St]=s.createRenderbuffer(),s.bindRenderbuffer(s.RENDERBUFFER,X.__webglColorRenderbuffer[St]);let Gt=r.convert(Vt.format,Vt.colorSpace),vt=r.convert(Vt.type),Tt=E(Vt.internalFormat,Gt,vt,Vt.colorSpace,I.isXRRenderTarget===!0),Xt=Rt(I);s.renderbufferStorageMultisample(s.RENDERBUFFER,Xt,Tt,I.width,I.height),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+St,s.RENDERBUFFER,X.__webglColorRenderbuffer[St])}s.bindRenderbuffer(s.RENDERBUFFER,null),I.depthBuffer&&(X.__webglDepthRenderbuffer=s.createRenderbuffer(),Ut(X.__webglDepthRenderbuffer,I,!0)),e.bindFramebuffer(s.FRAMEBUFFER,null)}}if(et){e.bindTexture(s.TEXTURE_CUBE_MAP,tt.__webglTexture),kt(s.TEXTURE_CUBE_MAP,w);for(let St=0;St<6;St++)if(w.mipmaps&&w.mipmaps.length>0)for(let Vt=0;Vt<w.mipmaps.length;Vt++)bt(X.__webglFramebuffer[St][Vt],I,w,s.COLOR_ATTACHMENT0,s.TEXTURE_CUBE_MAP_POSITIVE_X+St,Vt);else bt(X.__webglFramebuffer[St],I,w,s.COLOR_ATTACHMENT0,s.TEXTURE_CUBE_MAP_POSITIVE_X+St,0);g(w)&&m(s.TEXTURE_CUBE_MAP),e.unbindTexture()}else if(Ht){for(let St=0,Vt=ft.length;St<Vt;St++){let Gt=ft[St],vt=n.get(Gt),Tt=s.TEXTURE_2D;(I.isWebGL3DRenderTarget||I.isWebGLArrayRenderTarget)&&(Tt=I.isWebGL3DRenderTarget?s.TEXTURE_3D:s.TEXTURE_2D_ARRAY),e.bindTexture(Tt,vt.__webglTexture),kt(Tt,Gt),bt(X.__webglFramebuffer,I,Gt,s.COLOR_ATTACHMENT0+St,Tt,0),g(Gt)&&m(Tt)}e.unbindTexture()}else{let St=s.TEXTURE_2D;if((I.isWebGL3DRenderTarget||I.isWebGLArrayRenderTarget)&&(St=I.isWebGL3DRenderTarget?s.TEXTURE_3D:s.TEXTURE_2D_ARRAY),e.bindTexture(St,tt.__webglTexture),kt(St,w),w.mipmaps&&w.mipmaps.length>0)for(let Vt=0;Vt<w.mipmaps.length;Vt++)bt(X.__webglFramebuffer[Vt],I,w,s.COLOR_ATTACHMENT0,St,Vt);else bt(X.__webglFramebuffer,I,w,s.COLOR_ATTACHMENT0,St,0);g(w)&&m(St),e.unbindTexture()}I.depthBuffer&&jt(I)}function ut(I){let w=I.textures;for(let X=0,tt=w.length;X<tt;X++){let ft=w[X];if(g(ft)){let et=S(I),Ht=n.get(ft).__webglTexture;e.bindTexture(et,Ht),m(et),e.unbindTexture()}}}let at=[],ot=[];function rt(I){if(I.samples>0){if(mt(I)===!1){let w=I.textures,X=I.width,tt=I.height,ft=s.COLOR_BUFFER_BIT,et=I.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,Ht=n.get(I),St=w.length>1;if(St)for(let Gt=0;Gt<w.length;Gt++)e.bindFramebuffer(s.FRAMEBUFFER,Ht.__webglMultisampledFramebuffer),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+Gt,s.RENDERBUFFER,null),e.bindFramebuffer(s.FRAMEBUFFER,Ht.__webglFramebuffer),s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0+Gt,s.TEXTURE_2D,null,0);e.bindFramebuffer(s.READ_FRAMEBUFFER,Ht.__webglMultisampledFramebuffer);let Vt=I.texture.mipmaps;Vt&&Vt.length>0?e.bindFramebuffer(s.DRAW_FRAMEBUFFER,Ht.__webglFramebuffer[0]):e.bindFramebuffer(s.DRAW_FRAMEBUFFER,Ht.__webglFramebuffer);for(let Gt=0;Gt<w.length;Gt++){if(I.resolveDepthBuffer&&(I.depthBuffer&&(ft|=s.DEPTH_BUFFER_BIT),I.stencilBuffer&&I.resolveStencilBuffer&&(ft|=s.STENCIL_BUFFER_BIT)),St){s.framebufferRenderbuffer(s.READ_FRAMEBUFFER,s.COLOR_ATTACHMENT0,s.RENDERBUFFER,Ht.__webglColorRenderbuffer[Gt]);let vt=n.get(w[Gt]).__webglTexture;s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0,s.TEXTURE_2D,vt,0)}s.blitFramebuffer(0,0,X,tt,0,0,X,tt,ft,s.NEAREST),l===!0&&(at.length=0,ot.length=0,at.push(s.COLOR_ATTACHMENT0+Gt),I.depthBuffer&&I.resolveDepthBuffer===!1&&(at.push(et),ot.push(et),s.invalidateFramebuffer(s.DRAW_FRAMEBUFFER,ot)),s.invalidateFramebuffer(s.READ_FRAMEBUFFER,at))}if(e.bindFramebuffer(s.READ_FRAMEBUFFER,null),e.bindFramebuffer(s.DRAW_FRAMEBUFFER,null),St)for(let Gt=0;Gt<w.length;Gt++){e.bindFramebuffer(s.FRAMEBUFFER,Ht.__webglMultisampledFramebuffer),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+Gt,s.RENDERBUFFER,Ht.__webglColorRenderbuffer[Gt]);let vt=n.get(w[Gt]).__webglTexture;e.bindFramebuffer(s.FRAMEBUFFER,Ht.__webglFramebuffer),s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0+Gt,s.TEXTURE_2D,vt,0)}e.bindFramebuffer(s.DRAW_FRAMEBUFFER,Ht.__webglMultisampledFramebuffer)}else if(I.depthBuffer&&I.resolveDepthBuffer===!1&&l){let w=I.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT;s.invalidateFramebuffer(s.DRAW_FRAMEBUFFER,[w])}}}function Rt(I){return Math.min(i.maxSamples,I.samples)}function mt(I){let w=n.get(I);return I.samples>0&&t.has("WEBGL_multisampled_render_to_texture")===!0&&w.__useRenderToTexture!==!1}function Ct(I){let w=o.render.frame;h.get(I)!==w&&(h.set(I,w),I.update())}function ne(I,w){let X=I.colorSpace,tt=I.format,ft=I.type;return I.isCompressedTexture===!0||I.isVideoTexture===!0||X!==Ze&&X!==Vn&&(de.getTransfer(X)===ye?(tt!==Be||ft!==Mn)&&console.warn("THREE.WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):console.error("THREE.WebGLTextures: Unsupported texture color space:",X)),w}function te(I){return typeof HTMLImageElement<"u"&&I instanceof HTMLImageElement?(c.width=I.naturalWidth||I.width,c.height=I.naturalHeight||I.height):typeof VideoFrame<"u"&&I instanceof VideoFrame?(c.width=I.displayWidth,c.height=I.displayHeight):(c.width=I.width,c.height=I.height),c}this.allocateTextureUnit=Y,this.resetTextureUnits=k,this.setTexture2D=Q,this.setTexture2DArray=Z,this.setTexture3D=st,this.setTextureCube=W,this.rebindTextures=fe,this.setupRenderTarget=O,this.updateRenderTargetMipmap=ut,this.updateMultisampleRenderTarget=rt,this.setupDepthRenderbuffer=jt,this.setupFrameBufferTexture=bt,this.useMultisampledRTT=mt}function av(s,t){function e(n,i=Vn){let r,o=de.getTransfer(i);if(n===Mn)return s.UNSIGNED_BYTE;if(n===Ga)return s.UNSIGNED_SHORT_4_4_4_4;if(n===Wa)return s.UNSIGNED_SHORT_5_5_5_1;if(n===Oc)return s.UNSIGNED_INT_5_9_9_9_REV;if(n===Bc)return s.UNSIGNED_INT_10F_11F_11F_REV;if(n===Nc)return s.BYTE;if(n===Fc)return s.SHORT;if(n===Ws)return s.UNSIGNED_SHORT;if(n===Va)return s.INT;if(n===ti)return s.UNSIGNED_INT;if(n===ln)return s.FLOAT;if(n===mn)return s.HALF_FLOAT;if(n===zc)return s.ALPHA;if(n===kc)return s.RGB;if(n===Be)return s.RGBA;if(n===Is)return s.DEPTH_COMPONENT;if(n===qs)return s.DEPTH_STENCIL;if(n===bi)return s.RED;if(n===Xa)return s.RED_INTEGER;if(n===Ti)return s.RG;if(n===qa)return s.RG_INTEGER;if(n===Ya)return s.RGBA_INTEGER;if(n===io||n===so||n===ro||n===oo)if(o===ye)if(r=t.get("WEBGL_compressed_texture_s3tc_srgb"),r!==null){if(n===io)return r.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===so)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===ro)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===oo)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(r=t.get("WEBGL_compressed_texture_s3tc"),r!==null){if(n===io)return r.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===so)return r.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===ro)return r.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===oo)return r.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===Za||n===$a||n===Ja||n===Ka)if(r=t.get("WEBGL_compressed_texture_pvrtc"),r!==null){if(n===Za)return r.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===$a)return r.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===Ja)return r.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===Ka)return r.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===Qa||n===ja||n===tl)if(r=t.get("WEBGL_compressed_texture_etc"),r!==null){if(n===Qa||n===ja)return o===ye?r.COMPRESSED_SRGB8_ETC2:r.COMPRESSED_RGB8_ETC2;if(n===tl)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:r.COMPRESSED_RGBA8_ETC2_EAC}else return null;if(n===el||n===nl||n===il||n===sl||n===rl||n===ol||n===al||n===ll||n===cl||n===hl||n===ul||n===fl||n===dl||n===pl)if(r=t.get("WEBGL_compressed_texture_astc"),r!==null){if(n===el)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:r.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===nl)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:r.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===il)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:r.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===sl)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:r.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===rl)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:r.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===ol)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:r.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===al)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:r.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===ll)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:r.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===cl)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:r.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===hl)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:r.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===ul)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:r.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===fl)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:r.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===dl)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:r.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===pl)return o===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:r.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===ml||n===gl||n===vl)if(r=t.get("EXT_texture_compression_bptc"),r!==null){if(n===ml)return o===ye?r.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:r.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===gl)return r.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===vl)return r.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===xl||n===_l||n===yl||n===Ml)if(r=t.get("EXT_texture_compression_rgtc"),r!==null){if(n===xl)return r.COMPRESSED_RED_RGTC1_EXT;if(n===_l)return r.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===yl)return r.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===Ml)return r.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===Xs?s.UNSIGNED_INT_24_8:s[n]!==void 0?s[n]:null}return{convert:e}}var lv=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,cv=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,ah=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(t,e){if(this.texture===null){let n=new Lr(t.texture);(t.depthNear!==e.depthNear||t.depthFar!==e.depthFar)&&(this.depthNear=t.depthNear,this.depthFar=t.depthFar),this.texture=n}}getMesh(t){if(this.texture!==null&&this.mesh===null){let e=t.cameras[0].viewport,n=new we({vertexShader:lv,fragmentShader:cv,uniforms:{depthColor:{value:this.texture},depthWidth:{value:e.z},depthHeight:{value:e.w}}});this.mesh=new At(new xe(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},lh=class extends xi{constructor(t,e){super();let n=this,i=null,r=1,o=null,a="local-floor",l=1,c=null,h=null,u=null,d=null,f=null,v=null,y=typeof XRWebGLBinding<"u",g=new ah,m={},S=e.getContextAttributes(),E=null,_=null,R=[],C=[],D=new pt,F=null,T=new Ge;T.viewport=new _e;let b=new Ge;b.viewport=new _e;let N=[T,b],k=new Pa,Y=null,$=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(V){let nt=R[V];return nt===void 0&&(nt=new Ns,R[V]=nt),nt.getTargetRaySpace()},this.getControllerGrip=function(V){let nt=R[V];return nt===void 0&&(nt=new Ns,R[V]=nt),nt.getGripSpace()},this.getHand=function(V){let nt=R[V];return nt===void 0&&(nt=new Ns,R[V]=nt),nt.getHandSpace()};function Q(V){let nt=C.indexOf(V.inputSource);if(nt===-1)return;let bt=R[nt];bt!==void 0&&(bt.update(V.inputSource,V.frame,c||o),bt.dispatchEvent({type:V.type,data:V.inputSource}))}function Z(){i.removeEventListener("select",Q),i.removeEventListener("selectstart",Q),i.removeEventListener("selectend",Q),i.removeEventListener("squeeze",Q),i.removeEventListener("squeezestart",Q),i.removeEventListener("squeezeend",Q),i.removeEventListener("end",Z),i.removeEventListener("inputsourceschange",st);for(let V=0;V<R.length;V++){let nt=C[V];nt!==null&&(C[V]=null,R[V].disconnect(nt))}Y=null,$=null,g.reset();for(let V in m)delete m[V];t.setRenderTarget(E),f=null,d=null,u=null,i=null,_=null,zt.stop(),n.isPresenting=!1,t.setPixelRatio(F),t.setSize(D.width,D.height,!1),n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(V){r=V,n.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(V){a=V,n.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return c||o},this.setReferenceSpace=function(V){c=V},this.getBaseLayer=function(){return d!==null?d:f},this.getBinding=function(){return u===null&&y&&(u=new XRWebGLBinding(i,e)),u},this.getFrame=function(){return v},this.getSession=function(){return i},this.setSession=async function(V){if(i=V,i!==null){if(E=t.getRenderTarget(),i.addEventListener("select",Q),i.addEventListener("selectstart",Q),i.addEventListener("selectend",Q),i.addEventListener("squeeze",Q),i.addEventListener("squeezestart",Q),i.addEventListener("squeezeend",Q),i.addEventListener("end",Z),i.addEventListener("inputsourceschange",st),S.xrCompatible!==!0&&await e.makeXRCompatible(),F=t.getPixelRatio(),t.getSize(D),y&&"createProjectionLayer"in XRWebGLBinding.prototype){let bt=null,Ut=null,Nt=null;S.depth&&(Nt=S.stencil?e.DEPTH24_STENCIL8:e.DEPTH_COMPONENT24,bt=S.stencil?qs:Is,Ut=S.stencil?Xs:ti);let jt={colorFormat:e.RGBA8,depthFormat:Nt,scaleFactor:r};u=this.getBinding(),d=u.createProjectionLayer(jt),i.updateRenderState({layers:[d]}),t.setPixelRatio(1),t.setSize(d.textureWidth,d.textureHeight,!1),_=new We(d.textureWidth,d.textureHeight,{format:Be,type:Mn,depthTexture:new Qi(d.textureWidth,d.textureHeight,Ut,void 0,void 0,void 0,void 0,void 0,void 0,bt),stencilBuffer:S.stencil,colorSpace:t.outputColorSpace,samples:S.antialias?4:0,resolveDepthBuffer:d.ignoreDepthValues===!1,resolveStencilBuffer:d.ignoreDepthValues===!1})}else{let bt={antialias:S.antialias,alpha:!0,depth:S.depth,stencil:S.stencil,framebufferScaleFactor:r};f=new XRWebGLLayer(i,e,bt),i.updateRenderState({baseLayer:f}),t.setPixelRatio(1),t.setSize(f.framebufferWidth,f.framebufferHeight,!1),_=new We(f.framebufferWidth,f.framebufferHeight,{format:Be,type:Mn,colorSpace:t.outputColorSpace,stencilBuffer:S.stencil,resolveDepthBuffer:f.ignoreDepthValues===!1,resolveStencilBuffer:f.ignoreDepthValues===!1})}_.isXRRenderTarget=!0,this.setFoveation(l),c=null,o=await i.requestReferenceSpace(a),zt.setContext(i),zt.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(i!==null)return i.environmentBlendMode},this.getDepthTexture=function(){return g.getDepthTexture()};function st(V){for(let nt=0;nt<V.removed.length;nt++){let bt=V.removed[nt],Ut=C.indexOf(bt);Ut>=0&&(C[Ut]=null,R[Ut].disconnect(bt))}for(let nt=0;nt<V.added.length;nt++){let bt=V.added[nt],Ut=C.indexOf(bt);if(Ut===-1){for(let jt=0;jt<R.length;jt++)if(jt>=C.length){C.push(bt),Ut=jt;break}else if(C[jt]===null){C[jt]=bt,Ut=jt;break}if(Ut===-1)break}let Nt=R[Ut];Nt&&Nt.connect(bt)}}let W=new B,dt=new B;function _t(V,nt,bt){W.setFromMatrixPosition(nt.matrixWorld),dt.setFromMatrixPosition(bt.matrixWorld);let Ut=W.distanceTo(dt),Nt=nt.projectionMatrix.elements,jt=bt.projectionMatrix.elements,fe=Nt[14]/(Nt[10]-1),O=Nt[14]/(Nt[10]+1),ut=(Nt[9]+1)/Nt[5],at=(Nt[9]-1)/Nt[5],ot=(Nt[8]-1)/Nt[0],rt=(jt[8]+1)/jt[0],Rt=fe*ot,mt=fe*rt,Ct=Ut/(-ot+rt),ne=Ct*-ot;if(nt.matrixWorld.decompose(V.position,V.quaternion,V.scale),V.translateX(ne),V.translateZ(Ct),V.matrixWorld.compose(V.position,V.quaternion,V.scale),V.matrixWorldInverse.copy(V.matrixWorld).invert(),Nt[10]===-1)V.projectionMatrix.copy(nt.projectionMatrix),V.projectionMatrixInverse.copy(nt.projectionMatrixInverse);else{let te=fe+Ct,I=O+Ct,w=Rt-ne,X=mt+(Ut-ne),tt=ut*O/I*te,ft=at*O/I*te;V.projectionMatrix.makePerspective(w,X,tt,ft,te,I),V.projectionMatrixInverse.copy(V.projectionMatrix).invert()}}function Dt(V,nt){nt===null?V.matrixWorld.copy(V.matrix):V.matrixWorld.multiplyMatrices(nt.matrixWorld,V.matrix),V.matrixWorldInverse.copy(V.matrixWorld).invert()}this.updateCamera=function(V){if(i===null)return;let nt=V.near,bt=V.far;g.texture!==null&&(g.depthNear>0&&(nt=g.depthNear),g.depthFar>0&&(bt=g.depthFar)),k.near=b.near=T.near=nt,k.far=b.far=T.far=bt,(Y!==k.near||$!==k.far)&&(i.updateRenderState({depthNear:k.near,depthFar:k.far}),Y=k.near,$=k.far),k.layers.mask=V.layers.mask|6,T.layers.mask=k.layers.mask&3,b.layers.mask=k.layers.mask&5;let Ut=V.parent,Nt=k.cameras;Dt(k,Ut);for(let jt=0;jt<Nt.length;jt++)Dt(Nt[jt],Ut);Nt.length===2?_t(k,T,b):k.projectionMatrix.copy(T.projectionMatrix),kt(V,k,Ut)};function kt(V,nt,bt){bt===null?V.matrix.copy(nt.matrixWorld):(V.matrix.copy(bt.matrixWorld),V.matrix.invert(),V.matrix.multiply(nt.matrixWorld)),V.matrix.decompose(V.position,V.quaternion,V.scale),V.updateMatrixWorld(!0),V.projectionMatrix.copy(nt.projectionMatrix),V.projectionMatrixInverse.copy(nt.projectionMatrixInverse),V.isPerspectiveCamera&&(V.fov=Sr*2*Math.atan(1/V.projectionMatrix.elements[5]),V.zoom=1)}this.getCamera=function(){return k},this.getFoveation=function(){if(!(d===null&&f===null))return l},this.setFoveation=function(V){l=V,d!==null&&(d.fixedFoveation=V),f!==null&&f.fixedFoveation!==void 0&&(f.fixedFoveation=V)},this.hasDepthSensing=function(){return g.texture!==null},this.getDepthSensingMesh=function(){return g.getMesh(k)},this.getCameraTexture=function(V){return m[V]};let ht=null;function Ft(V,nt){if(h=nt.getViewerPose(c||o),v=nt,h!==null){let bt=h.views;f!==null&&(t.setRenderTargetFramebuffer(_,f.framebuffer),t.setRenderTarget(_));let Ut=!1;bt.length!==k.cameras.length&&(k.cameras.length=0,Ut=!0);for(let O=0;O<bt.length;O++){let ut=bt[O],at=null;if(f!==null)at=f.getViewport(ut);else{let rt=u.getViewSubImage(d,ut);at=rt.viewport,O===0&&(t.setRenderTargetTextures(_,rt.colorTexture,rt.depthStencilTexture),t.setRenderTarget(_))}let ot=N[O];ot===void 0&&(ot=new Ge,ot.layers.enable(O),ot.viewport=new _e,N[O]=ot),ot.matrix.fromArray(ut.transform.matrix),ot.matrix.decompose(ot.position,ot.quaternion,ot.scale),ot.projectionMatrix.fromArray(ut.projectionMatrix),ot.projectionMatrixInverse.copy(ot.projectionMatrix).invert(),ot.viewport.set(at.x,at.y,at.width,at.height),O===0&&(k.matrix.copy(ot.matrix),k.matrix.decompose(k.position,k.quaternion,k.scale)),Ut===!0&&k.cameras.push(ot)}let Nt=i.enabledFeatures;if(Nt&&Nt.includes("depth-sensing")&&i.depthUsage=="gpu-optimized"&&y){u=n.getBinding();let O=u.getDepthInformation(bt[0]);O&&O.isValid&&O.texture&&g.init(O,i.renderState)}if(Nt&&Nt.includes("camera-access")&&y){t.state.unbindTexture(),u=n.getBinding();for(let O=0;O<bt.length;O++){let ut=bt[O].camera;if(ut){let at=m[ut];at||(at=new Lr,m[ut]=at);let ot=u.getCameraImage(ut);at.sourceTexture=ot}}}}for(let bt=0;bt<R.length;bt++){let Ut=C[bt],Nt=R[bt];Ut!==null&&Nt!==void 0&&Nt.update(Ut,nt,c||o)}ht&&ht(V,nt),nt.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:nt}),v=null}let zt=new cf;zt.setAnimationLoop(Ft),this.setAnimationLoop=function(V){ht=V},this.dispose=function(){}}},ls=new Bn,hv=new ge;function uv(s,t){function e(g,m){g.matrixAutoUpdate===!0&&g.updateMatrix(),m.value.copy(g.matrix)}function n(g,m){m.color.getRGB(g.fogColor.value,Wc(s)),m.isFog?(g.fogNear.value=m.near,g.fogFar.value=m.far):m.isFogExp2&&(g.fogDensity.value=m.density)}function i(g,m,S,E,_){m.isMeshBasicMaterial||m.isMeshLambertMaterial?r(g,m):m.isMeshToonMaterial?(r(g,m),u(g,m)):m.isMeshPhongMaterial?(r(g,m),h(g,m)):m.isMeshStandardMaterial?(r(g,m),d(g,m),m.isMeshPhysicalMaterial&&f(g,m,_)):m.isMeshMatcapMaterial?(r(g,m),v(g,m)):m.isMeshDepthMaterial?r(g,m):m.isMeshDistanceMaterial?(r(g,m),y(g,m)):m.isMeshNormalMaterial?r(g,m):m.isLineBasicMaterial?(o(g,m),m.isLineDashedMaterial&&a(g,m)):m.isPointsMaterial?l(g,m,S,E):m.isSpriteMaterial?c(g,m):m.isShadowMaterial?(g.color.value.copy(m.color),g.opacity.value=m.opacity):m.isShaderMaterial&&(m.uniformsNeedUpdate=!1)}function r(g,m){g.opacity.value=m.opacity,m.color&&g.diffuse.value.copy(m.color),m.emissive&&g.emissive.value.copy(m.emissive).multiplyScalar(m.emissiveIntensity),m.map&&(g.map.value=m.map,e(m.map,g.mapTransform)),m.alphaMap&&(g.alphaMap.value=m.alphaMap,e(m.alphaMap,g.alphaMapTransform)),m.bumpMap&&(g.bumpMap.value=m.bumpMap,e(m.bumpMap,g.bumpMapTransform),g.bumpScale.value=m.bumpScale,m.side===Je&&(g.bumpScale.value*=-1)),m.normalMap&&(g.normalMap.value=m.normalMap,e(m.normalMap,g.normalMapTransform),g.normalScale.value.copy(m.normalScale),m.side===Je&&g.normalScale.value.negate()),m.displacementMap&&(g.displacementMap.value=m.displacementMap,e(m.displacementMap,g.displacementMapTransform),g.displacementScale.value=m.displacementScale,g.displacementBias.value=m.displacementBias),m.emissiveMap&&(g.emissiveMap.value=m.emissiveMap,e(m.emissiveMap,g.emissiveMapTransform)),m.specularMap&&(g.specularMap.value=m.specularMap,e(m.specularMap,g.specularMapTransform)),m.alphaTest>0&&(g.alphaTest.value=m.alphaTest);let S=t.get(m),E=S.envMap,_=S.envMapRotation;E&&(g.envMap.value=E,ls.copy(_),ls.x*=-1,ls.y*=-1,ls.z*=-1,E.isCubeTexture&&E.isRenderTargetTexture===!1&&(ls.y*=-1,ls.z*=-1),g.envMapRotation.value.setFromMatrix4(hv.makeRotationFromEuler(ls)),g.flipEnvMap.value=E.isCubeTexture&&E.isRenderTargetTexture===!1?-1:1,g.reflectivity.value=m.reflectivity,g.ior.value=m.ior,g.refractionRatio.value=m.refractionRatio),m.lightMap&&(g.lightMap.value=m.lightMap,g.lightMapIntensity.value=m.lightMapIntensity,e(m.lightMap,g.lightMapTransform)),m.aoMap&&(g.aoMap.value=m.aoMap,g.aoMapIntensity.value=m.aoMapIntensity,e(m.aoMap,g.aoMapTransform))}function o(g,m){g.diffuse.value.copy(m.color),g.opacity.value=m.opacity,m.map&&(g.map.value=m.map,e(m.map,g.mapTransform))}function a(g,m){g.dashSize.value=m.dashSize,g.totalSize.value=m.dashSize+m.gapSize,g.scale.value=m.scale}function l(g,m,S,E){g.diffuse.value.copy(m.color),g.opacity.value=m.opacity,g.size.value=m.size*S,g.scale.value=E*.5,m.map&&(g.map.value=m.map,e(m.map,g.uvTransform)),m.alphaMap&&(g.alphaMap.value=m.alphaMap,e(m.alphaMap,g.alphaMapTransform)),m.alphaTest>0&&(g.alphaTest.value=m.alphaTest)}function c(g,m){g.diffuse.value.copy(m.color),g.opacity.value=m.opacity,g.rotation.value=m.rotation,m.map&&(g.map.value=m.map,e(m.map,g.mapTransform)),m.alphaMap&&(g.alphaMap.value=m.alphaMap,e(m.alphaMap,g.alphaMapTransform)),m.alphaTest>0&&(g.alphaTest.value=m.alphaTest)}function h(g,m){g.specular.value.copy(m.specular),g.shininess.value=Math.max(m.shininess,1e-4)}function u(g,m){m.gradientMap&&(g.gradientMap.value=m.gradientMap)}function d(g,m){g.metalness.value=m.metalness,m.metalnessMap&&(g.metalnessMap.value=m.metalnessMap,e(m.metalnessMap,g.metalnessMapTransform)),g.roughness.value=m.roughness,m.roughnessMap&&(g.roughnessMap.value=m.roughnessMap,e(m.roughnessMap,g.roughnessMapTransform)),m.envMap&&(g.envMapIntensity.value=m.envMapIntensity)}function f(g,m,S){g.ior.value=m.ior,m.sheen>0&&(g.sheenColor.value.copy(m.sheenColor).multiplyScalar(m.sheen),g.sheenRoughness.value=m.sheenRoughness,m.sheenColorMap&&(g.sheenColorMap.value=m.sheenColorMap,e(m.sheenColorMap,g.sheenColorMapTransform)),m.sheenRoughnessMap&&(g.sheenRoughnessMap.value=m.sheenRoughnessMap,e(m.sheenRoughnessMap,g.sheenRoughnessMapTransform))),m.clearcoat>0&&(g.clearcoat.value=m.clearcoat,g.clearcoatRoughness.value=m.clearcoatRoughness,m.clearcoatMap&&(g.clearcoatMap.value=m.clearcoatMap,e(m.clearcoatMap,g.clearcoatMapTransform)),m.clearcoatRoughnessMap&&(g.clearcoatRoughnessMap.value=m.clearcoatRoughnessMap,e(m.clearcoatRoughnessMap,g.clearcoatRoughnessMapTransform)),m.clearcoatNormalMap&&(g.clearcoatNormalMap.value=m.clearcoatNormalMap,e(m.clearcoatNormalMap,g.clearcoatNormalMapTransform),g.clearcoatNormalScale.value.copy(m.clearcoatNormalScale),m.side===Je&&g.clearcoatNormalScale.value.negate())),m.dispersion>0&&(g.dispersion.value=m.dispersion),m.iridescence>0&&(g.iridescence.value=m.iridescence,g.iridescenceIOR.value=m.iridescenceIOR,g.iridescenceThicknessMinimum.value=m.iridescenceThicknessRange[0],g.iridescenceThicknessMaximum.value=m.iridescenceThicknessRange[1],m.iridescenceMap&&(g.iridescenceMap.value=m.iridescenceMap,e(m.iridescenceMap,g.iridescenceMapTransform)),m.iridescenceThicknessMap&&(g.iridescenceThicknessMap.value=m.iridescenceThicknessMap,e(m.iridescenceThicknessMap,g.iridescenceThicknessMapTransform))),m.transmission>0&&(g.transmission.value=m.transmission,g.transmissionSamplerMap.value=S.texture,g.transmissionSamplerSize.value.set(S.width,S.height),m.transmissionMap&&(g.transmissionMap.value=m.transmissionMap,e(m.transmissionMap,g.transmissionMapTransform)),g.thickness.value=m.thickness,m.thicknessMap&&(g.thicknessMap.value=m.thicknessMap,e(m.thicknessMap,g.thicknessMapTransform)),g.attenuationDistance.value=m.attenuationDistance,g.attenuationColor.value.copy(m.attenuationColor)),m.anisotropy>0&&(g.anisotropyVector.value.set(m.anisotropy*Math.cos(m.anisotropyRotation),m.anisotropy*Math.sin(m.anisotropyRotation)),m.anisotropyMap&&(g.anisotropyMap.value=m.anisotropyMap,e(m.anisotropyMap,g.anisotropyMapTransform))),g.specularIntensity.value=m.specularIntensity,g.specularColor.value.copy(m.specularColor),m.specularColorMap&&(g.specularColorMap.value=m.specularColorMap,e(m.specularColorMap,g.specularColorMapTransform)),m.specularIntensityMap&&(g.specularIntensityMap.value=m.specularIntensityMap,e(m.specularIntensityMap,g.specularIntensityMapTransform))}function v(g,m){m.matcap&&(g.matcap.value=m.matcap)}function y(g,m){let S=t.get(m).light;g.referencePosition.value.setFromMatrixPosition(S.matrixWorld),g.nearDistance.value=S.shadow.camera.near,g.farDistance.value=S.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:i}}function fv(s,t,e,n){let i={},r={},o=[],a=s.getParameter(s.MAX_UNIFORM_BUFFER_BINDINGS);function l(S,E){let _=E.program;n.uniformBlockBinding(S,_)}function c(S,E){let _=i[S.id];_===void 0&&(v(S),_=h(S),i[S.id]=_,S.addEventListener("dispose",g));let R=E.program;n.updateUBOMapping(S,R);let C=t.render.frame;r[S.id]!==C&&(d(S),r[S.id]=C)}function h(S){let E=u();S.__bindingPointIndex=E;let _=s.createBuffer(),R=S.__size,C=S.usage;return s.bindBuffer(s.UNIFORM_BUFFER,_),s.bufferData(s.UNIFORM_BUFFER,R,C),s.bindBuffer(s.UNIFORM_BUFFER,null),s.bindBufferBase(s.UNIFORM_BUFFER,E,_),_}function u(){for(let S=0;S<a;S++)if(o.indexOf(S)===-1)return o.push(S),S;return console.error("THREE.WebGLRenderer: Maximum number of simultaneously usable uniforms groups reached."),0}function d(S){let E=i[S.id],_=S.uniforms,R=S.__cache;s.bindBuffer(s.UNIFORM_BUFFER,E);for(let C=0,D=_.length;C<D;C++){let F=Array.isArray(_[C])?_[C]:[_[C]];for(let T=0,b=F.length;T<b;T++){let N=F[T];if(f(N,C,T,R)===!0){let k=N.__offset,Y=Array.isArray(N.value)?N.value:[N.value],$=0;for(let Q=0;Q<Y.length;Q++){let Z=Y[Q],st=y(Z);typeof Z=="number"||typeof Z=="boolean"?(N.__data[0]=Z,s.bufferSubData(s.UNIFORM_BUFFER,k+$,N.__data)):Z.isMatrix3?(N.__data[0]=Z.elements[0],N.__data[1]=Z.elements[1],N.__data[2]=Z.elements[2],N.__data[3]=0,N.__data[4]=Z.elements[3],N.__data[5]=Z.elements[4],N.__data[6]=Z.elements[5],N.__data[7]=0,N.__data[8]=Z.elements[6],N.__data[9]=Z.elements[7],N.__data[10]=Z.elements[8],N.__data[11]=0):(Z.toArray(N.__data,$),$+=st.storage/Float32Array.BYTES_PER_ELEMENT)}s.bufferSubData(s.UNIFORM_BUFFER,k,N.__data)}}}s.bindBuffer(s.UNIFORM_BUFFER,null)}function f(S,E,_,R){let C=S.value,D=E+"_"+_;if(R[D]===void 0)return typeof C=="number"||typeof C=="boolean"?R[D]=C:R[D]=C.clone(),!0;{let F=R[D];if(typeof C=="number"||typeof C=="boolean"){if(F!==C)return R[D]=C,!0}else if(F.equals(C)===!1)return F.copy(C),!0}return!1}function v(S){let E=S.uniforms,_=0,R=16;for(let D=0,F=E.length;D<F;D++){let T=Array.isArray(E[D])?E[D]:[E[D]];for(let b=0,N=T.length;b<N;b++){let k=T[b],Y=Array.isArray(k.value)?k.value:[k.value];for(let $=0,Q=Y.length;$<Q;$++){let Z=Y[$],st=y(Z),W=_%R,dt=W%st.boundary,_t=W+dt;_+=dt,_t!==0&&R-_t<st.storage&&(_+=R-_t),k.__data=new Float32Array(st.storage/Float32Array.BYTES_PER_ELEMENT),k.__offset=_,_+=st.storage}}}let C=_%R;return C>0&&(_+=R-C),S.__size=_,S.__cache={},this}function y(S){let E={boundary:0,storage:0};return typeof S=="number"||typeof S=="boolean"?(E.boundary=4,E.storage=4):S.isVector2?(E.boundary=8,E.storage=8):S.isVector3||S.isColor?(E.boundary=16,E.storage=12):S.isVector4?(E.boundary=16,E.storage=16):S.isMatrix3?(E.boundary=48,E.storage=48):S.isMatrix4?(E.boundary=64,E.storage=64):S.isTexture?console.warn("THREE.WebGLRenderer: Texture samplers can not be part of an uniforms group."):console.warn("THREE.WebGLRenderer: Unsupported uniform value type.",S),E}function g(S){let E=S.target;E.removeEventListener("dispose",g);let _=o.indexOf(E.__bindingPointIndex);o.splice(_,1),s.deleteBuffer(i[E.id]),delete i[E.id],delete r[E.id]}function m(){for(let S in i)s.deleteBuffer(i[S]);o=[],i={},r={}}return{bind:l,update:c,dispose:m}}var bl=class{constructor(t={}){let{canvas:e=Iu(),context:n=null,depth:i=!0,stencil:r=!1,alpha:o=!1,antialias:a=!1,premultipliedAlpha:l=!0,preserveDrawingBuffer:c=!1,powerPreference:h="default",failIfMajorPerformanceCaveat:u=!1,reversedDepthBuffer:d=!1}=t;this.isWebGLRenderer=!0;let f;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");f=n.getContextAttributes().alpha}else f=o;let v=new Uint32Array(4),y=new Int32Array(4),g=null,m=null,S=[],E=[];this.domElement=e,this.debug={checkShaderErrors:!0,onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=kn,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let _=this,R=!1;this._outputColorSpace=De;let C=0,D=0,F=null,T=-1,b=null,N=new _e,k=new _e,Y=null,$=new Bt(0),Q=0,Z=e.width,st=e.height,W=1,dt=null,_t=null,Dt=new _e(0,0,Z,st),kt=new _e(0,0,Z,st),ht=!1,Ft=new Fs,zt=!1,V=!1,nt=new ge,bt=new B,Ut=new _e,Nt={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},jt=!1;function fe(){return F===null?W:1}let O=n;function ut(p,M){return e.getContext(p,M)}try{let p={alpha:!0,depth:i,stencil:r,antialias:a,premultipliedAlpha:l,preserveDrawingBuffer:c,powerPreference:h,failIfMajorPerformanceCaveat:u};if("setAttribute"in e&&e.setAttribute("data-engine",`three.js r${"180"}`),e.addEventListener("webglcontextlost",K,!1),e.addEventListener("webglcontextrestored",Ot,!1),e.addEventListener("webglcontextcreationerror",xt,!1),O===null){let M="webgl2";if(O=ut(M,p),O===null)throw ut(M)?new Error("Error creating WebGL context with your selected attributes."):new Error("Error creating WebGL context.")}}catch(p){throw console.error("THREE.WebGLRenderer: "+p.message),p}let at,ot,rt,Rt,mt,Ct,ne,te,I,w,X,tt,ft,et,Ht,St,Vt,Gt,vt,Tt,Xt,qt,It,Yt;function z(){at=new Ig(O),at.init(),qt=new av(O,at),ot=new Eg(O,at,t,qt),rt=new rv(O,at),ot.reversedDepthBuffer&&d&&rt.buffers.depth.setReversed(!0),Rt=new Lg(O),mt=new q0,Ct=new ov(O,at,rt,mt,ot,qt,Rt),ne=new bg(_),te=new Cg(_),I=new zd(O),It=new Mg(O,I),w=new Pg(O,I,Rt,It),X=new Ng(O,w,I,Rt),vt=new Ug(O,ot,Ct),St=new wg(mt),tt=new X0(_,ne,te,at,ot,It,St),ft=new uv(_,mt),et=new Z0,Ht=new tv(at),Gt=new yg(_,ne,te,rt,X,f,l),Vt=new iv(_,X,ot),Yt=new fv(O,Rt,ot,rt),Tt=new Sg(O,at,Rt),Xt=new Dg(O,at,Rt),Rt.programs=tt.programs,_.capabilities=ot,_.extensions=at,_.properties=mt,_.renderLists=et,_.shadowMap=Vt,_.state=rt,_.info=Rt}z();let Mt=new lh(_,O);this.xr=Mt,this.getContext=function(){return O},this.getContextAttributes=function(){return O.getContextAttributes()},this.forceContextLoss=function(){let p=at.get("WEBGL_lose_context");p&&p.loseContext()},this.forceContextRestore=function(){let p=at.get("WEBGL_lose_context");p&&p.restoreContext()},this.getPixelRatio=function(){return W},this.setPixelRatio=function(p){p!==void 0&&(W=p,this.setSize(Z,st,!1))},this.getSize=function(p){return p.set(Z,st)},this.setSize=function(p,M,A=!0){if(Mt.isPresenting){console.warn("THREE.WebGLRenderer: Can't change size while VR device is presenting.");return}Z=p,st=M,e.width=Math.floor(p*W),e.height=Math.floor(M*W),A===!0&&(e.style.width=p+"px",e.style.height=M+"px"),this.setViewport(0,0,p,M)},this.getDrawingBufferSize=function(p){return p.set(Z*W,st*W).floor()},this.setDrawingBufferSize=function(p,M,A){Z=p,st=M,W=A,e.width=Math.floor(p*A),e.height=Math.floor(M*A),this.setViewport(0,0,p,M)},this.getCurrentViewport=function(p){return p.copy(N)},this.getViewport=function(p){return p.copy(Dt)},this.setViewport=function(p,M,A,L){p.isVector4?Dt.set(p.x,p.y,p.z,p.w):Dt.set(p,M,A,L),rt.viewport(N.copy(Dt).multiplyScalar(W).round())},this.getScissor=function(p){return p.copy(kt)},this.setScissor=function(p,M,A,L){p.isVector4?kt.set(p.x,p.y,p.z,p.w):kt.set(p,M,A,L),rt.scissor(k.copy(kt).multiplyScalar(W).round())},this.getScissorTest=function(){return ht},this.setScissorTest=function(p){rt.setScissorTest(ht=p)},this.setOpaqueSort=function(p){dt=p},this.setTransparentSort=function(p){_t=p},this.getClearColor=function(p){return p.copy(Gt.getClearColor())},this.setClearColor=function(){Gt.setClearColor(...arguments)},this.getClearAlpha=function(){return Gt.getClearAlpha()},this.setClearAlpha=function(){Gt.setClearAlpha(...arguments)},this.clear=function(p=!0,M=!0,A=!0){let L=0;if(p){let U=!1;if(F!==null){let P=F.texture.format;U=P===Ya||P===qa||P===Xa}if(U){let P=F.texture.type,q=P===Mn||P===ti||P===Ws||P===Xs||P===Ga||P===Wa,G=Gt.getClearColor(),H=Gt.getClearAlpha(),J=G.r,it=G.g,j=G.b;q?(v[0]=J,v[1]=it,v[2]=j,v[3]=H,O.clearBufferuiv(O.COLOR,0,v)):(y[0]=J,y[1]=it,y[2]=j,y[3]=H,O.clearBufferiv(O.COLOR,0,y))}else L|=O.COLOR_BUFFER_BIT}M&&(L|=O.DEPTH_BUFFER_BIT),A&&(L|=O.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),O.clear(L)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.dispose=function(){e.removeEventListener("webglcontextlost",K,!1),e.removeEventListener("webglcontextrestored",Ot,!1),e.removeEventListener("webglcontextcreationerror",xt,!1),Gt.dispose(),et.dispose(),Ht.dispose(),mt.dispose(),ne.dispose(),te.dispose(),X.dispose(),It.dispose(),Yt.dispose(),tt.dispose(),Mt.dispose(),Mt.removeEventListener("sessionstart",En),Mt.removeEventListener("sessionend",Eo),ai.stop()};function K(p){p.preventDefault(),console.log("THREE.WebGLRenderer: Context Lost."),R=!0}function Ot(){console.log("THREE.WebGLRenderer: Context Restored."),R=!1;let p=Rt.autoReset,M=Vt.enabled,A=Vt.autoUpdate,L=Vt.needsUpdate,U=Vt.type;z(),Rt.autoReset=p,Vt.enabled=M,Vt.autoUpdate=A,Vt.needsUpdate=L,Vt.type=U}function xt(p){console.error("THREE.WebGLRenderer: A WebGL context could not be created. Reason: ",p.statusMessage)}function lt(p){let M=p.target;M.removeEventListener("dispose",lt),Wt(M)}function Wt(p){ie(p),mt.remove(p)}function ie(p){let M=mt.get(p).programs;M!==void 0&&(M.forEach(function(A){tt.releaseProgram(A)}),p.isShaderMaterial&&tt.releaseShaderCache(p))}this.renderBufferDirect=function(p,M,A,L,U,P){M===null&&(M=Nt);let q=U.isMesh&&U.matrixWorld.determinant()<0,G=Co(p,M,A,L,U);rt.setMaterial(L,q);let H=A.index,J=1;if(L.wireframe===!0){if(H=w.getWireframeAttribute(A),H===void 0)return;J=2}let it=A.drawRange,j=A.attributes.position,ct=it.start*J,Et=(it.start+it.count)*J;P!==null&&(ct=Math.max(ct,P.start*J),Et=Math.min(Et,(P.start+P.count)*J)),H!==null?(ct=Math.max(ct,0),Et=Math.min(Et,H.count)):j!=null&&(ct=Math.max(ct,0),Et=Math.min(Et,j.count));let gt=Et-ct;if(gt<0||gt===1/0)return;It.setup(U,L,G,A,H);let yt,Pt=Tt;if(H!==null&&(yt=I.get(H),Pt=Xt,Pt.setIndex(yt)),U.isMesh)L.wireframe===!0?(rt.setLineWidth(L.wireframeLinewidth*fe()),Pt.setMode(O.LINES)):Pt.setMode(O.TRIANGLES);else if(U.isLine){let wt=L.linewidth;wt===void 0&&(wt=1),rt.setLineWidth(wt*fe()),U.isLineSegments?Pt.setMode(O.LINES):U.isLineLoop?Pt.setMode(O.LINE_LOOP):Pt.setMode(O.LINE_STRIP)}else U.isPoints?Pt.setMode(O.POINTS):U.isSprite&&Pt.setMode(O.TRIANGLES);if(U.isBatchedMesh)if(U._multiDrawInstances!==null)Ds("THREE.WebGLRenderer: renderMultiDrawInstances has been deprecated and will be removed in r184. Append to renderMultiDraw arguments and use indirection."),Pt.renderMultiDrawInstances(U._multiDrawStarts,U._multiDrawCounts,U._multiDrawCount,U._multiDrawInstances);else if(at.get("WEBGL_multi_draw"))Pt.renderMultiDraw(U._multiDrawStarts,U._multiDrawCounts,U._multiDrawCount);else{let wt=U._multiDrawStarts,Jt=U._multiDrawCounts,$t=U._multiDrawCount,re=H?I.get(H).bytesPerElement:1,Kt=mt.get(L).currentProgram.getUniforms();for(let ue=0;ue<$t;ue++)Kt.setValue(O,"_gl_DrawID",ue),Pt.render(wt[ue]/re,Jt[ue])}else if(U.isInstancedMesh)Pt.renderInstances(ct,gt,U.count);else if(A.isInstancedBufferGeometry){let wt=A._maxInstanceCount!==void 0?A._maxInstanceCount:1/0,Jt=Math.min(A.instanceCount,wt);Pt.renderInstances(ct,gt,Jt)}else Pt.render(ct,gt)};function Me(p,M,A){p.transparent===!0&&p.side===on&&p.forceSinglePass===!1?(p.side=Je,p.needsUpdate=!0,ds(p,M,A),p.side=vi,p.needsUpdate=!0,ds(p,M,A),p.side=on):ds(p,M,A)}this.compile=function(p,M,A=null){A===null&&(A=p),m=Ht.get(A),m.init(M),E.push(m),A.traverseVisible(function(U){U.isLight&&U.layers.test(M.layers)&&(m.pushLight(U),U.castShadow&&m.pushShadow(U))}),p!==A&&p.traverseVisible(function(U){U.isLight&&U.layers.test(M.layers)&&(m.pushLight(U),U.castShadow&&m.pushShadow(U))}),m.setupLights();let L=new Set;return p.traverse(function(U){if(!(U.isMesh||U.isPoints||U.isLine||U.isSprite))return;let P=U.material;if(P)if(Array.isArray(P))for(let q=0;q<P.length;q++){let G=P[q];Me(G,A,U),L.add(G)}else Me(P,A,U),L.add(P)}),m=E.pop(),L},this.compileAsync=function(p,M,A=null){let L=this.compile(p,M,A);return new Promise(U=>{function P(){if(L.forEach(function(q){mt.get(q).currentProgram.isReady()&&L.delete(q)}),L.size===0){U(p);return}setTimeout(P,10)}at.get("KHR_parallel_shader_compile")!==null?P():setTimeout(P,10)})};let me=null;function Dn(p){me&&me(p)}function En(){ai.stop()}function Eo(){ai.start()}let ai=new cf;ai.setAnimationLoop(Dn),typeof self<"u"&&ai.setContext(self),this.setAnimationLoop=function(p){me=p,Mt.setAnimationLoop(p),p===null?ai.stop():ai.start()},Mt.addEventListener("sessionstart",En),Mt.addEventListener("sessionend",Eo),this.render=function(p,M){if(M!==void 0&&M.isCamera!==!0){console.error("THREE.WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(R===!0)return;if(p.matrixWorldAutoUpdate===!0&&p.updateMatrixWorld(),M.parent===null&&M.matrixWorldAutoUpdate===!0&&M.updateMatrixWorld(),Mt.enabled===!0&&Mt.isPresenting===!0&&(Mt.cameraAutoUpdate===!0&&Mt.updateCamera(M),M=Mt.getCamera()),p.isScene===!0&&p.onBeforeRender(_,p,M,F),m=Ht.get(p,E.length),m.init(M),E.push(m),nt.multiplyMatrices(M.projectionMatrix,M.matrixWorldInverse),Ft.setFromProjectionMatrix(nt,Fn,M.reversedDepth),V=this.localClippingEnabled,zt=St.init(this.clippingPlanes,V),g=et.get(p,S.length),g.init(),S.push(g),Mt.enabled===!0&&Mt.isPresenting===!0){let P=_.xr.getDepthSensingMesh();P!==null&&ar(P,M,-1/0,_.sortObjects)}ar(p,M,0,_.sortObjects),g.finish(),_.sortObjects===!0&&g.sort(dt,_t),jt=Mt.enabled===!1||Mt.isPresenting===!1||Mt.hasDepthSensing()===!1,jt&&Gt.addToRenderList(g,p),this.info.render.frame++,zt===!0&&St.beginShadows();let A=m.state.shadowsArray;Vt.render(A,p,M),zt===!0&&St.endShadows(),this.info.autoReset===!0&&this.info.reset();let L=g.opaque,U=g.transmissive;if(m.setupLights(),M.isArrayCamera){let P=M.cameras;if(U.length>0)for(let q=0,G=P.length;q<G;q++){let H=P[q];bo(L,U,p,H)}jt&&Gt.render(p);for(let q=0,G=P.length;q<G;q++){let H=P[q];wo(g,p,H,H.viewport)}}else U.length>0&&bo(L,U,p,M),jt&&Gt.render(p),wo(g,p,M);F!==null&&D===0&&(Ct.updateMultisampleRenderTarget(F),Ct.updateRenderTargetMipmap(F)),p.isScene===!0&&p.onAfterRender(_,p,M),It.resetDefaultState(),T=-1,b=null,E.pop(),E.length>0?(m=E[E.length-1],zt===!0&&St.setGlobalState(_.clippingPlanes,m.state.camera)):m=null,S.pop(),S.length>0?g=S[S.length-1]:g=null};function ar(p,M,A,L){if(p.visible===!1)return;if(p.layers.test(M.layers)){if(p.isGroup)A=p.renderOrder;else if(p.isLOD)p.autoUpdate===!0&&p.update(M);else if(p.isLight)m.pushLight(p),p.castShadow&&m.pushShadow(p);else if(p.isSprite){if(!p.frustumCulled||Ft.intersectsSprite(p)){L&&Ut.setFromMatrixPosition(p.matrixWorld).applyMatrix4(nt);let q=X.update(p),G=p.material;G.visible&&g.push(p,q,G,A,Ut.z,null)}}else if((p.isMesh||p.isLine||p.isPoints)&&(!p.frustumCulled||Ft.intersectsObject(p))){let q=X.update(p),G=p.material;if(L&&(p.boundingSphere!==void 0?(p.boundingSphere===null&&p.computeBoundingSphere(),Ut.copy(p.boundingSphere.center)):(q.boundingSphere===null&&q.computeBoundingSphere(),Ut.copy(q.boundingSphere.center)),Ut.applyMatrix4(p.matrixWorld).applyMatrix4(nt)),Array.isArray(G)){let H=q.groups;for(let J=0,it=H.length;J<it;J++){let j=H[J],ct=G[j.materialIndex];ct&&ct.visible&&g.push(p,q,ct,A,Ut.z,j)}}else G.visible&&g.push(p,q,G,A,Ut.z,null)}}let P=p.children;for(let q=0,G=P.length;q<G;q++)ar(P[q],M,A,L)}function wo(p,M,A,L){let U=p.opaque,P=p.transmissive,q=p.transparent;m.setupLightsView(A),zt===!0&&St.setGlobalState(_.clippingPlanes,A),L&&rt.viewport(N.copy(L)),U.length>0&&Gi(U,M,A),P.length>0&&Gi(P,M,A),q.length>0&&Gi(q,M,A),rt.buffers.depth.setTest(!0),rt.buffers.depth.setMask(!0),rt.buffers.color.setMask(!0),rt.setPolygonOffset(!1)}function bo(p,M,A,L){if((A.isScene===!0?A.overrideMaterial:null)!==null)return;m.state.transmissionRenderTarget[L.id]===void 0&&(m.state.transmissionRenderTarget[L.id]=new We(1,1,{generateMipmaps:!0,type:at.has("EXT_color_buffer_half_float")||at.has("EXT_color_buffer_float")?mn:Mn,minFilter:Hn,samples:4,stencilBuffer:r,resolveDepthBuffer:!1,resolveStencilBuffer:!1,colorSpace:de.workingColorSpace}));let P=m.state.transmissionRenderTarget[L.id],q=L.viewport||N;P.setSize(q.z*_.transmissionResolutionScale,q.w*_.transmissionResolutionScale);let G=_.getRenderTarget(),H=_.getActiveCubeFace(),J=_.getActiveMipmapLevel();_.setRenderTarget(P),_.getClearColor($),Q=_.getClearAlpha(),Q<1&&_.setClearColor(16777215,.5),_.clear(),jt&&Gt.render(A);let it=_.toneMapping;_.toneMapping=kn;let j=L.viewport;if(L.viewport!==void 0&&(L.viewport=void 0),m.setupLightsView(L),zt===!0&&St.setGlobalState(_.clippingPlanes,L),Gi(p,A,L),Ct.updateMultisampleRenderTarget(P),Ct.updateRenderTargetMipmap(P),at.has("WEBGL_multisampled_render_to_texture")===!1){let ct=!1;for(let Et=0,gt=M.length;Et<gt;Et++){let yt=M[Et],Pt=yt.object,wt=yt.geometry,Jt=yt.material,$t=yt.group;if(Jt.side===on&&Pt.layers.test(L.layers)){let re=Jt.side;Jt.side=Je,Jt.needsUpdate=!0,To(Pt,A,L,wt,Jt,$t),Jt.side=re,Jt.needsUpdate=!0,ct=!0}}ct===!0&&(Ct.updateMultisampleRenderTarget(P),Ct.updateRenderTargetMipmap(P))}_.setRenderTarget(G,H,J),_.setClearColor($,Q),j!==void 0&&(L.viewport=j),_.toneMapping=it}function Gi(p,M,A){let L=M.isScene===!0?M.overrideMaterial:null;for(let U=0,P=p.length;U<P;U++){let q=p[U],G=q.object,H=q.geometry,J=q.group,it=q.material;it.allowOverride===!0&&L!==null&&(it=L),G.layers.test(A.layers)&&To(G,M,A,H,it,J)}}function To(p,M,A,L,U,P){p.onBeforeRender(_,M,A,L,U,P),p.modelViewMatrix.multiplyMatrices(A.matrixWorldInverse,p.matrixWorld),p.normalMatrix.getNormalMatrix(p.modelViewMatrix),U.onBeforeRender(_,M,A,L,p,P),U.transparent===!0&&U.side===on&&U.forceSinglePass===!1?(U.side=Je,U.needsUpdate=!0,_.renderBufferDirect(A,M,L,U,p,P),U.side=vi,U.needsUpdate=!0,_.renderBufferDirect(A,M,L,U,p,P),U.side=on):_.renderBufferDirect(A,M,L,U,p,P),p.onAfterRender(_,M,A,L,U,P)}function ds(p,M,A){M.isScene!==!0&&(M=Nt);let L=mt.get(p),U=m.state.lights,P=m.state.shadowsArray,q=U.state.version,G=tt.getParameters(p,U.state,P,M,A),H=tt.getProgramCacheKey(G),J=L.programs;L.environment=p.isMeshStandardMaterial?M.environment:null,L.fog=M.fog,L.envMap=(p.isMeshStandardMaterial?te:ne).get(p.envMap||L.environment),L.envMapRotation=L.environment!==null&&p.envMap===null?M.environmentRotation:p.envMapRotation,J===void 0&&(p.addEventListener("dispose",lt),J=new Map,L.programs=J);let it=J.get(H);if(it!==void 0){if(L.currentProgram===it&&L.lightsStateVersion===q)return Ro(p,G),it}else G.uniforms=tt.getUniforms(p),p.onBeforeCompile(G,_),it=tt.acquireProgram(G,H),J.set(H,it),L.uniforms=G.uniforms;let j=L.uniforms;return(!p.isShaderMaterial&&!p.isRawShaderMaterial||p.clipping===!0)&&(j.clippingPlanes=St.uniform),Ro(p,G),L.needsLights=Vl(p),L.lightsStateVersion=q,L.needsLights&&(j.ambientLightColor.value=U.state.ambient,j.lightProbe.value=U.state.probe,j.directionalLights.value=U.state.directional,j.directionalLightShadows.value=U.state.directionalShadow,j.spotLights.value=U.state.spot,j.spotLightShadows.value=U.state.spotShadow,j.rectAreaLights.value=U.state.rectArea,j.ltc_1.value=U.state.rectAreaLTC1,j.ltc_2.value=U.state.rectAreaLTC2,j.pointLights.value=U.state.point,j.pointLightShadows.value=U.state.pointShadow,j.hemisphereLights.value=U.state.hemi,j.directionalShadowMap.value=U.state.directionalShadowMap,j.directionalShadowMatrix.value=U.state.directionalShadowMatrix,j.spotShadowMap.value=U.state.spotShadowMap,j.spotLightMatrix.value=U.state.spotLightMatrix,j.spotLightMap.value=U.state.spotLightMap,j.pointShadowMap.value=U.state.pointShadowMap,j.pointShadowMatrix.value=U.state.pointShadowMatrix),L.currentProgram=it,L.uniformsList=null,it}function Ao(p){if(p.uniformsList===null){let M=p.currentProgram.getUniforms();p.uniformsList=Js.seqWithValue(M.seq,p.uniforms)}return p.uniformsList}function Ro(p,M){let A=mt.get(p);A.outputColorSpace=M.outputColorSpace,A.batching=M.batching,A.batchingColor=M.batchingColor,A.instancing=M.instancing,A.instancingColor=M.instancingColor,A.instancingMorph=M.instancingMorph,A.skinning=M.skinning,A.morphTargets=M.morphTargets,A.morphNormals=M.morphNormals,A.morphColors=M.morphColors,A.morphTargetsCount=M.morphTargetsCount,A.numClippingPlanes=M.numClippingPlanes,A.numIntersection=M.numClipIntersection,A.vertexAlphas=M.vertexAlphas,A.vertexTangents=M.vertexTangents,A.toneMapping=M.toneMapping}function Co(p,M,A,L,U){M.isScene!==!0&&(M=Nt),Ct.resetTextureUnits();let P=M.fog,q=L.isMeshStandardMaterial?M.environment:null,G=F===null?_.outputColorSpace:F.isXRRenderTarget===!0?F.texture.colorSpace:Ze,H=(L.isMeshStandardMaterial?te:ne).get(L.envMap||q),J=L.vertexColors===!0&&!!A.attributes.color&&A.attributes.color.itemSize===4,it=!!A.attributes.tangent&&(!!L.normalMap||L.anisotropy>0),j=!!A.morphAttributes.position,ct=!!A.morphAttributes.normal,Et=!!A.morphAttributes.color,gt=kn;L.toneMapped&&(F===null||F.isXRRenderTarget===!0)&&(gt=_.toneMapping);let yt=A.morphAttributes.position||A.morphAttributes.normal||A.morphAttributes.color,Pt=yt!==void 0?yt.length:0,wt=mt.get(L),Jt=m.state.lights;if(zt===!0&&(V===!0||p!==b)){let Se=p===b&&L.id===T;St.setState(L,p,Se)}let $t=!1;L.version===wt.__version?(wt.needsLights&&wt.lightsStateVersion!==Jt.state.version||wt.outputColorSpace!==G||U.isBatchedMesh&&wt.batching===!1||!U.isBatchedMesh&&wt.batching===!0||U.isBatchedMesh&&wt.batchingColor===!0&&U.colorTexture===null||U.isBatchedMesh&&wt.batchingColor===!1&&U.colorTexture!==null||U.isInstancedMesh&&wt.instancing===!1||!U.isInstancedMesh&&wt.instancing===!0||U.isSkinnedMesh&&wt.skinning===!1||!U.isSkinnedMesh&&wt.skinning===!0||U.isInstancedMesh&&wt.instancingColor===!0&&U.instanceColor===null||U.isInstancedMesh&&wt.instancingColor===!1&&U.instanceColor!==null||U.isInstancedMesh&&wt.instancingMorph===!0&&U.morphTexture===null||U.isInstancedMesh&&wt.instancingMorph===!1&&U.morphTexture!==null||wt.envMap!==H||L.fog===!0&&wt.fog!==P||wt.numClippingPlanes!==void 0&&(wt.numClippingPlanes!==St.numPlanes||wt.numIntersection!==St.numIntersection)||wt.vertexAlphas!==J||wt.vertexTangents!==it||wt.morphTargets!==j||wt.morphNormals!==ct||wt.morphColors!==Et||wt.toneMapping!==gt||wt.morphTargetsCount!==Pt)&&($t=!0):($t=!0,wt.__version=L.version);let re=wt.currentProgram;$t===!0&&(re=ds(L,M,U));let Kt=!1,ue=!1,be=!1,Qt=re.getUniforms(),ee=wt.uniforms;if(rt.useProgram(re.program)&&(Kt=!0,ue=!0,be=!0),L.id!==T&&(T=L.id,ue=!0),Kt||b!==p){rt.buffers.depth.getReversed()&&p.reversedDepth!==!0&&(p._reversedDepth=!0,p.updateProjectionMatrix()),Qt.setValue(O,"projectionMatrix",p.projectionMatrix),Qt.setValue(O,"viewMatrix",p.matrixWorldInverse);let Ie=Qt.map.cameraPosition;Ie!==void 0&&Ie.setValue(O,bt.setFromMatrixPosition(p.matrixWorld)),ot.logarithmicDepthBuffer&&Qt.setValue(O,"logDepthBufFC",2/(Math.log(p.far+1)/Math.LN2)),(L.isMeshPhongMaterial||L.isMeshToonMaterial||L.isMeshLambertMaterial||L.isMeshBasicMaterial||L.isMeshStandardMaterial||L.isShaderMaterial)&&Qt.setValue(O,"isOrthographic",p.isOrthographicCamera===!0),b!==p&&(b=p,ue=!0,be=!0)}if(U.isSkinnedMesh){Qt.setOptional(O,U,"bindMatrix"),Qt.setOptional(O,U,"bindMatrixInverse");let Se=U.skeleton;Se&&(Se.boneTexture===null&&Se.computeBoneTexture(),Qt.setValue(O,"boneTexture",Se.boneTexture,Ct))}U.isBatchedMesh&&(Qt.setOptional(O,U,"batchingTexture"),Qt.setValue(O,"batchingTexture",U._matricesTexture,Ct),Qt.setOptional(O,U,"batchingIdTexture"),Qt.setValue(O,"batchingIdTexture",U._indirectTexture,Ct),Qt.setOptional(O,U,"batchingColorTexture"),U._colorsTexture!==null&&Qt.setValue(O,"batchingColorTexture",U._colorsTexture,Ct));let ce=A.morphAttributes;if((ce.position!==void 0||ce.normal!==void 0||ce.color!==void 0)&&vt.update(U,A,re),(ue||wt.receiveShadow!==U.receiveShadow)&&(wt.receiveShadow=U.receiveShadow,Qt.setValue(O,"receiveShadow",U.receiveShadow)),L.isMeshGouraudMaterial&&L.envMap!==null&&(ee.envMap.value=H,ee.flipEnvMap.value=H.isCubeTexture&&H.isRenderTargetTexture===!1?-1:1),L.isMeshStandardMaterial&&L.envMap===null&&M.environment!==null&&(ee.envMapIntensity.value=M.environmentIntensity),ue&&(Qt.setValue(O,"toneMappingExposure",_.toneMappingExposure),wt.needsLights&&Io(ee,be),P&&L.fog===!0&&ft.refreshFogUniforms(ee,P),ft.refreshMaterialUniforms(ee,L,W,st,m.state.transmissionRenderTarget[p.id]),Js.upload(O,Ao(wt),ee,Ct)),L.isShaderMaterial&&L.uniformsNeedUpdate===!0&&(Js.upload(O,Ao(wt),ee,Ct),L.uniformsNeedUpdate=!1),L.isSpriteMaterial&&Qt.setValue(O,"center",U.center),Qt.setValue(O,"modelViewMatrix",U.modelViewMatrix),Qt.setValue(O,"normalMatrix",U.normalMatrix),Qt.setValue(O,"modelMatrix",U.matrixWorld),L.isShaderMaterial||L.isRawShaderMaterial){let Se=L.uniformsGroups;for(let Ie=0,un=Se.length;Ie<un;Ie++){let wn=Se[Ie];Yt.update(wn,re),Yt.bind(wn,re)}}return re}function Io(p,M){p.ambientLightColor.needsUpdate=M,p.lightProbe.needsUpdate=M,p.directionalLights.needsUpdate=M,p.directionalLightShadows.needsUpdate=M,p.pointLights.needsUpdate=M,p.pointLightShadows.needsUpdate=M,p.spotLights.needsUpdate=M,p.spotLightShadows.needsUpdate=M,p.rectAreaLights.needsUpdate=M,p.hemisphereLights.needsUpdate=M}function Vl(p){return p.isMeshLambertMaterial||p.isMeshToonMaterial||p.isMeshPhongMaterial||p.isMeshStandardMaterial||p.isShadowMaterial||p.isShaderMaterial&&p.lights===!0}this.getActiveCubeFace=function(){return C},this.getActiveMipmapLevel=function(){return D},this.getRenderTarget=function(){return F},this.setRenderTargetTextures=function(p,M,A){let L=mt.get(p);L.__autoAllocateDepthBuffer=p.resolveDepthBuffer===!1,L.__autoAllocateDepthBuffer===!1&&(L.__useRenderToTexture=!1),mt.get(p.texture).__webglTexture=M,mt.get(p.depthTexture).__webglTexture=L.__autoAllocateDepthBuffer?void 0:A,L.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(p,M){let A=mt.get(p);A.__webglFramebuffer=M,A.__useDefaultFramebuffer=M===void 0};let li=O.createFramebuffer();this.setRenderTarget=function(p,M=0,A=0){F=p,C=M,D=A;let L=!0,U=null,P=!1,q=!1;if(p){let H=mt.get(p);if(H.__useDefaultFramebuffer!==void 0)rt.bindFramebuffer(O.FRAMEBUFFER,null),L=!1;else if(H.__webglFramebuffer===void 0)Ct.setupRenderTarget(p);else if(H.__hasExternalTextures)Ct.rebindTextures(p,mt.get(p.texture).__webglTexture,mt.get(p.depthTexture).__webglTexture);else if(p.depthBuffer){let j=p.depthTexture;if(H.__boundDepthTexture!==j){if(j!==null&&mt.has(j)&&(p.width!==j.image.width||p.height!==j.image.height))throw new Error("WebGLRenderTarget: Attached DepthTexture is initialized to the incorrect size.");Ct.setupDepthRenderbuffer(p)}}let J=p.texture;(J.isData3DTexture||J.isDataArrayTexture||J.isCompressedArrayTexture)&&(q=!0);let it=mt.get(p).__webglFramebuffer;p.isWebGLCubeRenderTarget?(Array.isArray(it[M])?U=it[M][A]:U=it[M],P=!0):p.samples>0&&Ct.useMultisampledRTT(p)===!1?U=mt.get(p).__webglMultisampledFramebuffer:Array.isArray(it)?U=it[A]:U=it,N.copy(p.viewport),k.copy(p.scissor),Y=p.scissorTest}else N.copy(Dt).multiplyScalar(W).floor(),k.copy(kt).multiplyScalar(W).floor(),Y=ht;if(A!==0&&(U=li),rt.bindFramebuffer(O.FRAMEBUFFER,U)&&L&&rt.drawBuffers(p,U),rt.viewport(N),rt.scissor(k),rt.setScissorTest(Y),P){let H=mt.get(p.texture);O.framebufferTexture2D(O.FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_CUBE_MAP_POSITIVE_X+M,H.__webglTexture,A)}else if(q){let H=M;for(let J=0;J<p.textures.length;J++){let it=mt.get(p.textures[J]);O.framebufferTextureLayer(O.FRAMEBUFFER,O.COLOR_ATTACHMENT0+J,it.__webglTexture,A,H)}}else if(p!==null&&A!==0){let H=mt.get(p.texture);O.framebufferTexture2D(O.FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_2D,H.__webglTexture,A)}T=-1},this.readRenderTargetPixels=function(p,M,A,L,U,P,q,G=0){if(!(p&&p.isWebGLRenderTarget)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let H=mt.get(p).__webglFramebuffer;if(p.isWebGLCubeRenderTarget&&q!==void 0&&(H=H[q]),H){rt.bindFramebuffer(O.FRAMEBUFFER,H);try{let J=p.textures[G],it=J.format,j=J.type;if(!ot.textureFormatReadable(it)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(!ot.textureTypeReadable(j)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}M>=0&&M<=p.width-L&&A>=0&&A<=p.height-U&&(p.textures.length>1&&O.readBuffer(O.COLOR_ATTACHMENT0+G),O.readPixels(M,A,L,U,qt.convert(it),qt.convert(j),P))}finally{let J=F!==null?mt.get(F).__webglFramebuffer:null;rt.bindFramebuffer(O.FRAMEBUFFER,J)}}},this.readRenderTargetPixelsAsync=async function(p,M,A,L,U,P,q,G=0){if(!(p&&p.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let H=mt.get(p).__webglFramebuffer;if(p.isWebGLCubeRenderTarget&&q!==void 0&&(H=H[q]),H)if(M>=0&&M<=p.width-L&&A>=0&&A<=p.height-U){rt.bindFramebuffer(O.FRAMEBUFFER,H);let J=p.textures[G],it=J.format,j=J.type;if(!ot.textureFormatReadable(it))throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(!ot.textureTypeReadable(j))throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let ct=O.createBuffer();O.bindBuffer(O.PIXEL_PACK_BUFFER,ct),O.bufferData(O.PIXEL_PACK_BUFFER,P.byteLength,O.STREAM_READ),p.textures.length>1&&O.readBuffer(O.COLOR_ATTACHMENT0+G),O.readPixels(M,A,L,U,qt.convert(it),qt.convert(j),0);let Et=F!==null?mt.get(F).__webglFramebuffer:null;rt.bindFramebuffer(O.FRAMEBUFFER,Et);let gt=O.fenceSync(O.SYNC_GPU_COMMANDS_COMPLETE,0);return O.flush(),await Pu(O,gt,4),O.bindBuffer(O.PIXEL_PACK_BUFFER,ct),O.getBufferSubData(O.PIXEL_PACK_BUFFER,0,P),O.deleteBuffer(ct),O.deleteSync(gt),P}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(p,M=null,A=0){let L=Math.pow(2,-A),U=Math.floor(p.image.width*L),P=Math.floor(p.image.height*L),q=M!==null?M.x:0,G=M!==null?M.y:0;Ct.setTexture2D(p,0),O.copyTexSubImage2D(O.TEXTURE_2D,A,0,0,q,G,U,P),rt.unbindTexture()};let Zn=O.createFramebuffer(),x=O.createFramebuffer();this.copyTextureToTexture=function(p,M,A=null,L=null,U=0,P=null){P===null&&(U!==0?(Ds("WebGLRenderer: copyTextureToTexture function signature has changed to support src and dst mipmap levels."),P=U,U=0):P=0);let q,G,H,J,it,j,ct,Et,gt,yt=p.isCompressedTexture?p.mipmaps[P]:p.image;if(A!==null)q=A.max.x-A.min.x,G=A.max.y-A.min.y,H=A.isBox3?A.max.z-A.min.z:1,J=A.min.x,it=A.min.y,j=A.isBox3?A.min.z:0;else{let ce=Math.pow(2,-U);q=Math.floor(yt.width*ce),G=Math.floor(yt.height*ce),p.isDataArrayTexture?H=yt.depth:p.isData3DTexture?H=Math.floor(yt.depth*ce):H=1,J=0,it=0,j=0}L!==null?(ct=L.x,Et=L.y,gt=L.z):(ct=0,Et=0,gt=0);let Pt=qt.convert(M.format),wt=qt.convert(M.type),Jt;M.isData3DTexture?(Ct.setTexture3D(M,0),Jt=O.TEXTURE_3D):M.isDataArrayTexture||M.isCompressedArrayTexture?(Ct.setTexture2DArray(M,0),Jt=O.TEXTURE_2D_ARRAY):(Ct.setTexture2D(M,0),Jt=O.TEXTURE_2D),O.pixelStorei(O.UNPACK_FLIP_Y_WEBGL,M.flipY),O.pixelStorei(O.UNPACK_PREMULTIPLY_ALPHA_WEBGL,M.premultiplyAlpha),O.pixelStorei(O.UNPACK_ALIGNMENT,M.unpackAlignment);let $t=O.getParameter(O.UNPACK_ROW_LENGTH),re=O.getParameter(O.UNPACK_IMAGE_HEIGHT),Kt=O.getParameter(O.UNPACK_SKIP_PIXELS),ue=O.getParameter(O.UNPACK_SKIP_ROWS),be=O.getParameter(O.UNPACK_SKIP_IMAGES);O.pixelStorei(O.UNPACK_ROW_LENGTH,yt.width),O.pixelStorei(O.UNPACK_IMAGE_HEIGHT,yt.height),O.pixelStorei(O.UNPACK_SKIP_PIXELS,J),O.pixelStorei(O.UNPACK_SKIP_ROWS,it),O.pixelStorei(O.UNPACK_SKIP_IMAGES,j);let Qt=p.isDataArrayTexture||p.isData3DTexture,ee=M.isDataArrayTexture||M.isData3DTexture;if(p.isDepthTexture){let ce=mt.get(p),Se=mt.get(M),Ie=mt.get(ce.__renderTarget),un=mt.get(Se.__renderTarget);rt.bindFramebuffer(O.READ_FRAMEBUFFER,Ie.__webglFramebuffer),rt.bindFramebuffer(O.DRAW_FRAMEBUFFER,un.__webglFramebuffer);for(let wn=0;wn<H;wn++)Qt&&(O.framebufferTextureLayer(O.READ_FRAMEBUFFER,O.COLOR_ATTACHMENT0,mt.get(p).__webglTexture,U,j+wn),O.framebufferTextureLayer(O.DRAW_FRAMEBUFFER,O.COLOR_ATTACHMENT0,mt.get(M).__webglTexture,P,gt+wn)),O.blitFramebuffer(J,it,q,G,ct,Et,q,G,O.DEPTH_BUFFER_BIT,O.NEAREST);rt.bindFramebuffer(O.READ_FRAMEBUFFER,null),rt.bindFramebuffer(O.DRAW_FRAMEBUFFER,null)}else if(U!==0||p.isRenderTargetTexture||mt.has(p)){let ce=mt.get(p),Se=mt.get(M);rt.bindFramebuffer(O.READ_FRAMEBUFFER,Zn),rt.bindFramebuffer(O.DRAW_FRAMEBUFFER,x);for(let Ie=0;Ie<H;Ie++)Qt?O.framebufferTextureLayer(O.READ_FRAMEBUFFER,O.COLOR_ATTACHMENT0,ce.__webglTexture,U,j+Ie):O.framebufferTexture2D(O.READ_FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_2D,ce.__webglTexture,U),ee?O.framebufferTextureLayer(O.DRAW_FRAMEBUFFER,O.COLOR_ATTACHMENT0,Se.__webglTexture,P,gt+Ie):O.framebufferTexture2D(O.DRAW_FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_2D,Se.__webglTexture,P),U!==0?O.blitFramebuffer(J,it,q,G,ct,Et,q,G,O.COLOR_BUFFER_BIT,O.NEAREST):ee?O.copyTexSubImage3D(Jt,P,ct,Et,gt+Ie,J,it,q,G):O.copyTexSubImage2D(Jt,P,ct,Et,J,it,q,G);rt.bindFramebuffer(O.READ_FRAMEBUFFER,null),rt.bindFramebuffer(O.DRAW_FRAMEBUFFER,null)}else ee?p.isDataTexture||p.isData3DTexture?O.texSubImage3D(Jt,P,ct,Et,gt,q,G,H,Pt,wt,yt.data):M.isCompressedArrayTexture?O.compressedTexSubImage3D(Jt,P,ct,Et,gt,q,G,H,Pt,yt.data):O.texSubImage3D(Jt,P,ct,Et,gt,q,G,H,Pt,wt,yt):p.isDataTexture?O.texSubImage2D(O.TEXTURE_2D,P,ct,Et,q,G,Pt,wt,yt.data):p.isCompressedTexture?O.compressedTexSubImage2D(O.TEXTURE_2D,P,ct,Et,yt.width,yt.height,Pt,yt.data):O.texSubImage2D(O.TEXTURE_2D,P,ct,Et,q,G,Pt,wt,yt);O.pixelStorei(O.UNPACK_ROW_LENGTH,$t),O.pixelStorei(O.UNPACK_IMAGE_HEIGHT,re),O.pixelStorei(O.UNPACK_SKIP_PIXELS,Kt),O.pixelStorei(O.UNPACK_SKIP_ROWS,ue),O.pixelStorei(O.UNPACK_SKIP_IMAGES,be),P===0&&M.generateMipmaps&&O.generateMipmap(Jt),rt.unbindTexture()},this.initRenderTarget=function(p){mt.get(p).__webglFramebuffer===void 0&&Ct.setupRenderTarget(p)},this.initTexture=function(p){p.isCubeTexture?Ct.setTextureCube(p,0):p.isData3DTexture?Ct.setTexture3D(p,0):p.isDataArrayTexture||p.isCompressedArrayTexture?Ct.setTexture2DArray(p,0):Ct.setTexture2D(p,0),rt.unbindTexture()},this.resetState=function(){C=0,D=0,F=null,rt.reset(),It.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return Fn}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(t){this._outputColorSpace=t;let e=this.getContext();e.drawingBufferColorSpace=de._getDrawingBufferColorSpace(t),e.unpackColorSpace=de._getUnpackColorSpace()}};var Tn=Uint8Array,js=Uint16Array,dv=Int32Array,pf=new Tn([0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,0,0,0,0]),mf=new Tn([0,0,0,0,1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11,12,12,13,13,0,0]),pv=new Tn([16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15]),gf=function(s,t){for(var e=new js(31),n=0;n<31;++n)e[n]=t+=1<<s[n-1];for(var i=new dv(e[30]),n=1;n<30;++n)for(var r=e[n];r<e[n+1];++r)i[r]=r-e[n]<<5|n;return{b:e,r:i}},vf=gf(pf,2),xf=vf.b,mv=vf.r;xf[28]=258,mv[258]=28;var _f=gf(mf,0),gv=_f.b,Cy=_f.r,fh=new js(32768);for(ve=0;ve<32768;++ve)Ri=(ve&43690)>>1|(ve&21845)<<1,Ri=(Ri&52428)>>2|(Ri&13107)<<2,Ri=(Ri&61680)>>4|(Ri&3855)<<4,fh[ve]=((Ri&65280)>>8|(Ri&255)<<8)>>1;var Ri,ve,co=(function(s,t,e){for(var n=s.length,i=0,r=new js(t);i<n;++i)s[i]&&++r[s[i]-1];var o=new js(t);for(i=1;i<t;++i)o[i]=o[i-1]+r[i-1]<<1;var a;if(e){a=new js(1<<t);var l=15-t;for(i=0;i<n;++i)if(s[i])for(var c=i<<4|s[i],h=t-s[i],u=o[s[i]-1]++<<h,d=u|(1<<h)-1;u<=d;++u)a[fh[u]>>l]=c}else for(a=new js(n),i=0;i<n;++i)s[i]&&(a[i]=fh[o[s[i]-1]++]>>15-s[i]);return a}),ho=new Tn(288);for(ve=0;ve<144;++ve)ho[ve]=8;var ve;for(ve=144;ve<256;++ve)ho[ve]=9;var ve;for(ve=256;ve<280;++ve)ho[ve]=7;var ve;for(ve=280;ve<288;++ve)ho[ve]=8;var ve,yf=new Tn(32);for(ve=0;ve<32;++ve)yf[ve]=5;var ve;var vv=co(ho,9,1);var xv=co(yf,5,1),hh=function(s){for(var t=s[0],e=1;e<s.length;++e)s[e]>t&&(t=s[e]);return t},Gn=function(s,t,e){var n=t/8|0;return(s[n]|s[n+1]<<8)>>(t&7)&e},uh=function(s,t){var e=t/8|0;return(s[e]|s[e+1]<<8|s[e+2]<<16)>>(t&7)},_v=function(s){return(s+7)/8|0},yv=function(s,t,e){return(t==null||t<0)&&(t=0),(e==null||e>s.length)&&(e=s.length),new Tn(s.subarray(t,e))};var Mv=["unexpected EOF","invalid block type","invalid length/literal","invalid distance","stream finished","no stream handler",,"no callback","invalid UTF-8 data","extra field too long","date not in range 1980-2099","filename too long","stream finishing","invalid zip data"],Wn=function(s,t,e){var n=new Error(t||Mv[s]);if(n.code=s,Error.captureStackTrace&&Error.captureStackTrace(n,Wn),!e)throw n;return n},Sv=function(s,t,e,n){var i=s.length,r=n?n.length:0;if(!i||t.f&&!t.l)return e||new Tn(0);var o=!e,a=o||t.i!=2,l=t.i;o&&(e=new Tn(i*3));var c=function(jt){var fe=e.length;if(jt>fe){var O=new Tn(Math.max(fe*2,jt));O.set(e),e=O}},h=t.f||0,u=t.p||0,d=t.b||0,f=t.l,v=t.d,y=t.m,g=t.n,m=i*8;do{if(!f){h=Gn(s,u,1);var S=Gn(s,u+1,3);if(u+=3,S)if(S==1)f=vv,v=xv,y=9,g=5;else if(S==2){var C=Gn(s,u,31)+257,D=Gn(s,u+10,15)+4,F=C+Gn(s,u+5,31)+1;u+=14;for(var T=new Tn(F),b=new Tn(19),N=0;N<D;++N)b[pv[N]]=Gn(s,u+N*3,7);u+=D*3;for(var k=hh(b),Y=(1<<k)-1,$=co(b,k,1),N=0;N<F;){var Q=$[Gn(s,u,Y)];u+=Q&15;var E=Q>>4;if(E<16)T[N++]=E;else{var Z=0,st=0;for(E==16?(st=3+Gn(s,u,3),u+=2,Z=T[N-1]):E==17?(st=3+Gn(s,u,7),u+=3):E==18&&(st=11+Gn(s,u,127),u+=7);st--;)T[N++]=Z}}var W=T.subarray(0,C),dt=T.subarray(C);y=hh(W),g=hh(dt),f=co(W,y,1),v=co(dt,g,1)}else Wn(1);else{var E=_v(u)+4,_=s[E-4]|s[E-3]<<8,R=E+_;if(R>i){l&&Wn(0);break}a&&c(d+_),e.set(s.subarray(E,R),d),t.b=d+=_,t.p=u=R*8,t.f=h;continue}if(u>m){l&&Wn(0);break}}a&&c(d+131072);for(var _t=(1<<y)-1,Dt=(1<<g)-1,kt=u;;kt=u){var Z=f[uh(s,u)&_t],ht=Z>>4;if(u+=Z&15,u>m){l&&Wn(0);break}if(Z||Wn(2),ht<256)e[d++]=ht;else if(ht==256){kt=u,f=null;break}else{var Ft=ht-254;if(ht>264){var N=ht-257,zt=pf[N];Ft=Gn(s,u,(1<<zt)-1)+xf[N],u+=zt}var V=v[uh(s,u)&Dt],nt=V>>4;V||Wn(3),u+=V&15;var dt=gv[nt];if(nt>3){var zt=mf[nt];dt+=uh(s,u)&(1<<zt)-1,u+=zt}if(u>m){l&&Wn(0);break}a&&c(d+131072);var bt=d+Ft;if(d<dt){var Ut=r-dt,Nt=Math.min(dt,bt);for(Ut+d<0&&Wn(3);d<Nt;++d)e[d]=n[Ut+d]}for(;d<bt;++d)e[d]=e[d-dt]}}t.l=f,t.p=kt,t.b=d,t.f=h,f&&(h=1,t.m=y,t.d=v,t.n=g)}while(!h);return d!=e.length&&o?yv(e,0,d):e.subarray(0,d)};var Ev=new Tn(0);var wv=function(s,t){return((s[0]&15)!=8||s[0]>>4>7||(s[0]<<8|s[1])%31)&&Wn(6,"invalid zlib data"),(s[1]>>5&1)==+!t&&Wn(6,"invalid zlib data: "+(s[1]&32?"need":"unexpected")+" dictionary"),(s[1]>>3&4)+2};function uo(s,t){return Sv(s.subarray(wv(s,t&&t.dictionary),-4),{i:2},t&&t.out,t&&t.dictionary)}var bv=typeof TextDecoder<"u"&&new TextDecoder,Tv=0;try{bv.decode(Ev,{stream:!0}),Tv=1}catch{}var Al=class extends Jr{constructor(t){super(t),this.type=mn,this.outputFormat=Be}parse(t){let T=Math.pow(2.7182818,2.2);function b(x,p){let M=0;for(let L=0;L<65536;++L)(L==0||x[L>>3]&1<<(L&7))&&(p[M++]=L);let A=M-1;for(;M<65536;)p[M++]=0;return A}function N(x){for(let p=0;p<16384;p++)x[p]={},x[p].len=0,x[p].lit=0,x[p].p=null}let k={l:0,c:0,lc:0};function Y(x,p,M,A,L){for(;M<x;)p=p<<8|qt(A,L),M+=8;M-=x,k.l=p>>M&(1<<x)-1,k.c=p,k.lc=M}let $=new Array(59);function Q(x){for(let M=0;M<=58;++M)$[M]=0;for(let M=0;M<65537;++M)$[x[M]]+=1;let p=0;for(let M=58;M>0;--M){let A=p+$[M]>>1;$[M]=p,p=A}for(let M=0;M<65537;++M){let A=x[M];A>0&&(x[M]=A|$[A]++<<6)}}function Z(x,p,M,A,L,U){let P=p,q=0,G=0;for(;A<=L;A++){if(P.value-p.value>M)return!1;Y(6,q,G,x,P);let H=k.l;if(q=k.c,G=k.lc,U[A]=H,H==63){if(P.value-p.value>M)throw new Error("Something wrong with hufUnpackEncTable");Y(8,q,G,x,P);let J=k.l+6;if(q=k.c,G=k.lc,A+J>L+1)throw new Error("Something wrong with hufUnpackEncTable");for(;J--;)U[A++]=0;A--}else if(H>=59){let J=H-59+2;if(A+J>L+1)throw new Error("Something wrong with hufUnpackEncTable");for(;J--;)U[A++]=0;A--}}Q(U)}function st(x){return x&63}function W(x){return x>>6}function dt(x,p,M,A){for(;p<=M;p++){let L=W(x[p]),U=st(x[p]);if(L>>U)throw new Error("Invalid table entry");if(U>14){let P=A[L>>U-14];if(P.len)throw new Error("Invalid table entry");if(P.lit++,P.p){let q=P.p;P.p=new Array(P.lit);for(let G=0;G<P.lit-1;++G)P.p[G]=q[G]}else P.p=new Array(1);P.p[P.lit-1]=p}else if(U){let P=0;for(let q=1<<14-U;q>0;q--){let G=A[(L<<14-U)+P];if(G.len||G.p)throw new Error("Invalid table entry");G.len=U,G.lit=p,P++}}}return!0}let _t={c:0,lc:0};function Dt(x,p,M,A){x=x<<8|qt(M,A),p+=8,_t.c=x,_t.lc=p}let kt={c:0,lc:0};function ht(x,p,M,A,L,U,P,q,G){if(x==p){A<8&&(Dt(M,A,L,U),M=_t.c,A=_t.lc),A-=8;let H=M>>A;if(H=new Uint8Array([H])[0],q.value+H>G)return!1;let J=P[q.value-1];for(;H-- >0;)P[q.value++]=J}else if(q.value<G)P[q.value++]=x;else return!1;kt.c=M,kt.lc=A}function Ft(x){return x&65535}function zt(x){let p=Ft(x);return p>32767?p-65536:p}let V={a:0,b:0};function nt(x,p){let M=zt(x),L=zt(p),U=M+(L&1)+(L>>1),P=U,q=U-L;V.a=P,V.b=q}function bt(x,p){let M=Ft(x),A=Ft(p),L=M-(A>>1)&65535,U=A+L-32768&65535;V.a=U,V.b=L}function Ut(x,p,M,A,L,U,P){let q=P<16384,G=M>L?L:M,H=1,J,it;for(;H<=G;)H<<=1;for(H>>=1,J=H,H>>=1;H>=1;){it=0;let j=it+U*(L-J),ct=U*H,Et=U*J,gt=A*H,yt=A*J,Pt,wt,Jt,$t;for(;it<=j;it+=Et){let re=it,Kt=it+A*(M-J);for(;re<=Kt;re+=yt){let ue=re+gt,be=re+ct,Qt=be+gt;q?(nt(x[re+p],x[be+p]),Pt=V.a,Jt=V.b,nt(x[ue+p],x[Qt+p]),wt=V.a,$t=V.b,nt(Pt,wt),x[re+p]=V.a,x[ue+p]=V.b,nt(Jt,$t),x[be+p]=V.a,x[Qt+p]=V.b):(bt(x[re+p],x[be+p]),Pt=V.a,Jt=V.b,bt(x[ue+p],x[Qt+p]),wt=V.a,$t=V.b,bt(Pt,wt),x[re+p]=V.a,x[ue+p]=V.b,bt(Jt,$t),x[be+p]=V.a,x[Qt+p]=V.b)}if(M&H){let ue=re+ct;q?nt(x[re+p],x[ue+p]):bt(x[re+p],x[ue+p]),Pt=V.a,x[ue+p]=V.b,x[re+p]=Pt}}if(L&H){let re=it,Kt=it+A*(M-J);for(;re<=Kt;re+=yt){let ue=re+gt;q?nt(x[re+p],x[ue+p]):bt(x[re+p],x[ue+p]),Pt=V.a,x[ue+p]=V.b,x[re+p]=Pt}}J=H,H>>=1}return it}function Nt(x,p,M,A,L,U,P,q,G){let H=0,J=0,it=P,j=Math.trunc(A.value+(L+7)/8);for(;A.value<j;)for(Dt(H,J,M,A),H=_t.c,J=_t.lc;J>=14;){let Et=H>>J-14&16383,gt=p[Et];if(gt.len)J-=gt.len,ht(gt.lit,U,H,J,M,A,q,G,it),H=kt.c,J=kt.lc;else{if(!gt.p)throw new Error("hufDecode issues");let yt;for(yt=0;yt<gt.lit;yt++){let Pt=st(x[gt.p[yt]]);for(;J<Pt&&A.value<j;)Dt(H,J,M,A),H=_t.c,J=_t.lc;if(J>=Pt&&W(x[gt.p[yt]])==(H>>J-Pt&(1<<Pt)-1)){J-=Pt,ht(gt.p[yt],U,H,J,M,A,q,G,it),H=kt.c,J=kt.lc;break}}if(yt==gt.lit)throw new Error("hufDecode issues")}}let ct=8-L&7;for(H>>=ct,J-=ct;J>0;){let Et=p[H<<14-J&16383];if(Et.len)J-=Et.len,ht(Et.lit,U,H,J,M,A,q,G,it),H=kt.c,J=kt.lc;else throw new Error("hufDecode issues")}return!0}function jt(x,p,M,A,L,U){let P={value:0},q=M.value,G=Xt(p,M),H=Xt(p,M);M.value+=4;let J=Xt(p,M);if(M.value+=4,G<0||G>=65537||H<0||H>=65537)throw new Error("Something wrong with HUF_ENCSIZE");let it=new Array(65537),j=new Array(16384);N(j);let ct=A-(M.value-q);if(Z(x,M,ct,G,H,it),J>8*(A-(M.value-q)))throw new Error("Something wrong with hufUncompress");dt(it,G,H,j),Nt(it,j,x,M,J,H,U,L,P)}function fe(x,p,M){for(let A=0;A<M;++A)p[A]=x[p[A]]}function O(x){for(let p=1;p<x.length;p++){let M=x[p-1]+x[p]-128;x[p]=M}}function ut(x,p){let M=0,A=Math.floor((x.length+1)/2),L=0,U=x.length-1;for(;!(L>U||(p[L++]=x[M++],L>U));)p[L++]=x[A++]}function at(x){let p=x.byteLength,M=new Array,A=0,L=new DataView(x);for(;p>0;){let U=L.getInt8(A++);if(U<0){let P=-U;p-=P+1;for(let q=0;q<P;q++)M.push(L.getUint8(A++))}else{let P=U;p-=2;let q=L.getUint8(A++);for(let G=0;G<P+1;G++)M.push(q)}}return M}function ot(x,p,M,A,L,U){let P=new DataView(U.buffer),q=M[x.idx[0]].width,G=M[x.idx[0]].height,H=3,J=Math.floor(q/8),it=Math.ceil(q/8),j=Math.ceil(G/8),ct=q-(it-1)*8,Et=G-(j-1)*8,gt={value:0},yt=new Array(H),Pt=new Array(H),wt=new Array(H),Jt=new Array(H),$t=new Array(H);for(let Kt=0;Kt<H;++Kt)$t[Kt]=p[x.idx[Kt]],yt[Kt]=Kt<1?0:yt[Kt-1]+it*j,Pt[Kt]=new Float32Array(64),wt[Kt]=new Uint16Array(64),Jt[Kt]=new Uint16Array(it*64);for(let Kt=0;Kt<j;++Kt){let ue=8;Kt==j-1&&(ue=Et);let be=8;for(let ee=0;ee<it;++ee){ee==it-1&&(be=ct);for(let ce=0;ce<H;++ce)wt[ce].fill(0),wt[ce][0]=L[yt[ce]++],Rt(gt,A,wt[ce]),mt(wt[ce],Pt[ce]),Ct(Pt[ce]);H==3&&ne(Pt);for(let ce=0;ce<H;++ce)te(Pt[ce],Jt[ce],ee*64)}let Qt=0;for(let ee=0;ee<H;++ee){let ce=M[x.idx[ee]].type;for(let Se=8*Kt;Se<8*Kt+ue;++Se){Qt=$t[ee][Se];for(let Ie=0;Ie<J;++Ie){let un=Ie*64+(Se&7)*8;P.setUint16(Qt+0*ce,Jt[ee][un+0],!0),P.setUint16(Qt+2*ce,Jt[ee][un+1],!0),P.setUint16(Qt+4*ce,Jt[ee][un+2],!0),P.setUint16(Qt+6*ce,Jt[ee][un+3],!0),P.setUint16(Qt+8*ce,Jt[ee][un+4],!0),P.setUint16(Qt+10*ce,Jt[ee][un+5],!0),P.setUint16(Qt+12*ce,Jt[ee][un+6],!0),P.setUint16(Qt+14*ce,Jt[ee][un+7],!0),Qt+=16*ce}}if(J!=it)for(let Se=8*Kt;Se<8*Kt+ue;++Se){let Ie=$t[ee][Se]+8*J*2*ce,un=J*64+(Se&7)*8;for(let wn=0;wn<be;++wn)P.setUint16(Ie+wn*2*ce,Jt[ee][un+wn],!0)}}}let re=new Uint16Array(q);P=new DataView(U.buffer);for(let Kt=0;Kt<H;++Kt){M[x.idx[Kt]].decoded=!0;let ue=M[x.idx[Kt]].type;if(M[Kt].type==2)for(let be=0;be<G;++be){let Qt=$t[Kt][be];for(let ee=0;ee<q;++ee)re[ee]=P.getUint16(Qt+ee*2*ue,!0);for(let ee=0;ee<q;++ee)P.setFloat32(Qt+ee*2*ue,K(re[ee]),!0)}}}function rt(x,p,M,A,L,U){let P=new DataView(U.buffer),q=M[x],G=q.width,H=q.height,J=Math.ceil(G/8),it=Math.ceil(H/8),j=Math.floor(G/8),ct=G-(J-1)*8,Et=H-(it-1)*8,gt={value:0},yt=0,Pt=new Float32Array(64),wt=new Uint16Array(64),Jt=new Uint16Array(J*64);for(let $t=0;$t<it;++$t){let re=8;$t==it-1&&(re=Et);for(let Kt=0;Kt<J;++Kt)wt.fill(0),wt[0]=L[yt++],Rt(gt,A,wt),mt(wt,Pt),Ct(Pt),te(Pt,Jt,Kt*64);for(let Kt=8*$t;Kt<8*$t+re;++Kt){let ue=p[x][Kt];for(let be=0;be<j;++be){let Qt=be*64+(Kt&7)*8;for(let ee=0;ee<8;++ee)P.setUint16(ue+ee*2*q.type,Jt[Qt+ee],!0);ue+=16*q.type}if(J!=j){let be=j*64+(Kt&7)*8;for(let Qt=0;Qt<ct;++Qt)P.setUint16(ue+Qt*2*q.type,Jt[be+Qt],!0)}}}q.decoded=!0}function Rt(x,p,M){let A,L=1;for(;L<64;)A=p[x.value],A==65280?L=64:A>>8==255?L+=A&255:(M[L]=A,L++),x.value++}function mt(x,p){p[0]=K(x[0]),p[1]=K(x[1]),p[2]=K(x[5]),p[3]=K(x[6]),p[4]=K(x[14]),p[5]=K(x[15]),p[6]=K(x[27]),p[7]=K(x[28]),p[8]=K(x[2]),p[9]=K(x[4]),p[10]=K(x[7]),p[11]=K(x[13]),p[12]=K(x[16]),p[13]=K(x[26]),p[14]=K(x[29]),p[15]=K(x[42]),p[16]=K(x[3]),p[17]=K(x[8]),p[18]=K(x[12]),p[19]=K(x[17]),p[20]=K(x[25]),p[21]=K(x[30]),p[22]=K(x[41]),p[23]=K(x[43]),p[24]=K(x[9]),p[25]=K(x[11]),p[26]=K(x[18]),p[27]=K(x[24]),p[28]=K(x[31]),p[29]=K(x[40]),p[30]=K(x[44]),p[31]=K(x[53]),p[32]=K(x[10]),p[33]=K(x[19]),p[34]=K(x[23]),p[35]=K(x[32]),p[36]=K(x[39]),p[37]=K(x[45]),p[38]=K(x[52]),p[39]=K(x[54]),p[40]=K(x[20]),p[41]=K(x[22]),p[42]=K(x[33]),p[43]=K(x[38]),p[44]=K(x[46]),p[45]=K(x[51]),p[46]=K(x[55]),p[47]=K(x[60]),p[48]=K(x[21]),p[49]=K(x[34]),p[50]=K(x[37]),p[51]=K(x[47]),p[52]=K(x[50]),p[53]=K(x[56]),p[54]=K(x[59]),p[55]=K(x[61]),p[56]=K(x[35]),p[57]=K(x[36]),p[58]=K(x[48]),p[59]=K(x[49]),p[60]=K(x[57]),p[61]=K(x[58]),p[62]=K(x[62]),p[63]=K(x[63])}function Ct(x){let p=.5*Math.cos(.7853975),M=.5*Math.cos(3.14159/16),A=.5*Math.cos(3.14159/8),L=.5*Math.cos(3*3.14159/16),U=.5*Math.cos(5*3.14159/16),P=.5*Math.cos(3*3.14159/8),q=.5*Math.cos(7*3.14159/16),G=new Array(4),H=new Array(4),J=new Array(4),it=new Array(4);for(let j=0;j<8;++j){let ct=j*8;G[0]=A*x[ct+2],G[1]=P*x[ct+2],G[2]=A*x[ct+6],G[3]=P*x[ct+6],H[0]=M*x[ct+1]+L*x[ct+3]+U*x[ct+5]+q*x[ct+7],H[1]=L*x[ct+1]-q*x[ct+3]-M*x[ct+5]-U*x[ct+7],H[2]=U*x[ct+1]-M*x[ct+3]+q*x[ct+5]+L*x[ct+7],H[3]=q*x[ct+1]-U*x[ct+3]+L*x[ct+5]-M*x[ct+7],J[0]=p*(x[ct+0]+x[ct+4]),J[3]=p*(x[ct+0]-x[ct+4]),J[1]=G[0]+G[3],J[2]=G[1]-G[2],it[0]=J[0]+J[1],it[1]=J[3]+J[2],it[2]=J[3]-J[2],it[3]=J[0]-J[1],x[ct+0]=it[0]+H[0],x[ct+1]=it[1]+H[1],x[ct+2]=it[2]+H[2],x[ct+3]=it[3]+H[3],x[ct+4]=it[3]-H[3],x[ct+5]=it[2]-H[2],x[ct+6]=it[1]-H[1],x[ct+7]=it[0]-H[0]}for(let j=0;j<8;++j)G[0]=A*x[16+j],G[1]=P*x[16+j],G[2]=A*x[48+j],G[3]=P*x[48+j],H[0]=M*x[8+j]+L*x[24+j]+U*x[40+j]+q*x[56+j],H[1]=L*x[8+j]-q*x[24+j]-M*x[40+j]-U*x[56+j],H[2]=U*x[8+j]-M*x[24+j]+q*x[40+j]+L*x[56+j],H[3]=q*x[8+j]-U*x[24+j]+L*x[40+j]-M*x[56+j],J[0]=p*(x[j]+x[32+j]),J[3]=p*(x[j]-x[32+j]),J[1]=G[0]+G[3],J[2]=G[1]-G[2],it[0]=J[0]+J[1],it[1]=J[3]+J[2],it[2]=J[3]-J[2],it[3]=J[0]-J[1],x[0+j]=it[0]+H[0],x[8+j]=it[1]+H[1],x[16+j]=it[2]+H[2],x[24+j]=it[3]+H[3],x[32+j]=it[3]-H[3],x[40+j]=it[2]-H[2],x[48+j]=it[1]-H[1],x[56+j]=it[0]-H[0]}function ne(x){for(let p=0;p<64;++p){let M=x[0][p],A=x[1][p],L=x[2][p];x[0][p]=M+1.5747*L,x[1][p]=M-.1873*A-.4682*L,x[2][p]=M+1.8556*A}}function te(x,p,M){for(let A=0;A<64;++A)p[M+A]=Us.toHalfFloat(I(x[A]))}function I(x){return x<=1?Math.sign(x)*Math.pow(Math.abs(x),2.2):Math.sign(x)*Math.pow(T,Math.abs(x)-1)}function w(x){return new DataView(x.array.buffer,x.offset.value,x.size)}function X(x){let p=x.viewer.buffer.slice(x.offset.value,x.offset.value+x.size),M=new Uint8Array(at(p)),A=new Uint8Array(M.length);return O(M),ut(M,A),new DataView(A.buffer)}function tt(x){let p=x.array.slice(x.offset.value,x.offset.value+x.size),M=uo(p),A=new Uint8Array(M.length);return O(M),ut(M,A),new DataView(A.buffer)}function ft(x){let p=x.viewer,M={value:x.offset.value},A=new Uint16Array(x.columns*x.lines*(x.inputChannels.length*x.type)),L=new Uint8Array(8192),U=0,P=new Array(x.inputChannels.length);for(let Et=0,gt=x.inputChannels.length;Et<gt;Et++)P[Et]={},P[Et].start=U,P[Et].end=P[Et].start,P[Et].nx=x.columns,P[Et].ny=x.lines,P[Et].size=x.type,U+=P[Et].nx*P[Et].ny*P[Et].size;let q=Ot(p,M),G=Ot(p,M);if(G>=8192)throw new Error("Something is wrong with PIZ_COMPRESSION BITMAP_SIZE");if(q<=G)for(let Et=0;Et<G-q+1;Et++)L[Et+q]=It(p,M);let H=new Uint16Array(65536),J=b(L,H),it=Xt(p,M);jt(x.array,p,M,it,A,U);for(let Et=0;Et<x.inputChannels.length;++Et){let gt=P[Et];for(let yt=0;yt<P[Et].size;++yt)Ut(A,gt.start+yt,gt.nx,gt.size,gt.ny,gt.nx*gt.size,J)}fe(H,A,U);let j=0,ct=new Uint8Array(A.buffer.byteLength);for(let Et=0;Et<x.lines;Et++)for(let gt=0;gt<x.inputChannels.length;gt++){let yt=P[gt],Pt=yt.nx*yt.size,wt=new Uint8Array(A.buffer,yt.end*2,Pt*2);ct.set(wt,j),j+=Pt*2,yt.end+=Pt}return new DataView(ct.buffer)}function et(x){let p=x.array.slice(x.offset.value,x.offset.value+x.size),M=uo(p),A=x.inputChannels.length*x.lines*x.columns*x.totalBytes,L=new ArrayBuffer(A),U=new DataView(L),P=0,q=0,G=new Array(4);for(let H=0;H<x.lines;H++)for(let J=0;J<x.inputChannels.length;J++){let it=0;switch(x.inputChannels[J].pixelType){case 1:G[0]=P,G[1]=G[0]+x.columns,P=G[1]+x.columns;for(let ct=0;ct<x.columns;++ct){let Et=M[G[0]++]<<8|M[G[1]++];it+=Et,U.setUint16(q,it,!0),q+=2}break;case 2:G[0]=P,G[1]=G[0]+x.columns,G[2]=G[1]+x.columns,P=G[2]+x.columns;for(let ct=0;ct<x.columns;++ct){let Et=M[G[0]++]<<24|M[G[1]++]<<16|M[G[2]++]<<8;it+=Et,U.setUint32(q,it,!0),q+=4}break}}return U}function Ht(x){let p=x.viewer,M={value:x.offset.value},A=new Uint8Array(x.columns*x.lines*(x.inputChannels.length*x.type*2)),L={version:Yt(p,M),unknownUncompressedSize:Yt(p,M),unknownCompressedSize:Yt(p,M),acCompressedSize:Yt(p,M),dcCompressedSize:Yt(p,M),rleCompressedSize:Yt(p,M),rleUncompressedSize:Yt(p,M),rleRawSize:Yt(p,M),totalAcUncompressedCount:Yt(p,M),totalDcUncompressedCount:Yt(p,M),acCompression:Yt(p,M)};if(L.version<2)throw new Error("EXRLoader.parse: "+li.compression+" version "+L.version+" is unsupported");let U=new Array,P=Ot(p,M)-2;for(;P>0;){let gt=St(p.buffer,M),yt=It(p,M),Pt=yt>>2&3,wt=(yt>>4)-1,Jt=new Int8Array([wt])[0],$t=It(p,M);U.push({name:gt,index:Jt,type:$t,compression:Pt}),P-=gt.length+3}let q=li.channels,G=new Array(x.inputChannels.length);for(let gt=0;gt<x.inputChannels.length;++gt){let yt=G[gt]={},Pt=q[gt];yt.name=Pt.name,yt.compression=0,yt.decoded=!1,yt.type=Pt.pixelType,yt.pLinear=Pt.pLinear,yt.width=x.columns,yt.height=x.lines}let H={idx:new Array(3)};for(let gt=0;gt<x.inputChannels.length;++gt){let yt=G[gt];for(let Pt=0;Pt<U.length;++Pt){let wt=U[Pt];yt.name==wt.name&&(yt.compression=wt.compression,wt.index>=0&&(H.idx[wt.index]=gt),yt.offset=gt)}}let J,it,j;if(L.acCompressedSize>0)switch(L.acCompression){case 0:J=new Uint16Array(L.totalAcUncompressedCount),jt(x.array,p,M,L.acCompressedSize,J,L.totalAcUncompressedCount);break;case 1:let gt=x.array.slice(M.value,M.value+L.totalAcUncompressedCount),yt=uo(gt);J=new Uint16Array(yt.buffer),M.value+=L.totalAcUncompressedCount;break}if(L.dcCompressedSize>0){let gt={array:x.array,offset:M,size:L.dcCompressedSize};it=new Uint16Array(tt(gt).buffer),M.value+=L.dcCompressedSize}if(L.rleRawSize>0){let gt=x.array.slice(M.value,M.value+L.rleCompressedSize),yt=uo(gt);j=at(yt.buffer),M.value+=L.rleCompressedSize}let ct=0,Et=new Array(G.length);for(let gt=0;gt<Et.length;++gt)Et[gt]=new Array;for(let gt=0;gt<x.lines;++gt)for(let yt=0;yt<G.length;++yt)Et[yt].push(ct),ct+=G[yt].width*x.type*2;H.idx[0]!==void 0&&G[H.idx[0]]&&ot(H,Et,G,J,it,A);for(let gt=0;gt<G.length;++gt){let yt=G[gt];if(!yt.decoded)switch(yt.compression){case 2:let Pt=0,wt=0;for(let Jt=0;Jt<x.lines;++Jt){let $t=Et[gt][Pt];for(let re=0;re<yt.width;++re){for(let Kt=0;Kt<2*yt.type;++Kt)A[$t++]=j[wt+Kt*yt.width*yt.height];wt++}Pt++}break;case 1:rt(gt,Et,G,J,it,A);break;default:throw new Error("EXRLoader.parse: unsupported channel compression")}}return new DataView(A.buffer)}function St(x,p){let M=new Uint8Array(x),A=0;for(;M[p.value+A]!=0;)A+=1;let L=new TextDecoder().decode(M.slice(p.value,p.value+A));return p.value=p.value+A+1,L}function Vt(x,p,M){let A=new TextDecoder().decode(new Uint8Array(x).slice(p.value,p.value+M));return p.value=p.value+M,A}function Gt(x,p){let M=Tt(x,p),A=Xt(x,p);return[M,A]}function vt(x,p){let M=Xt(x,p),A=Xt(x,p);return[M,A]}function Tt(x,p){let M=x.getInt32(p.value,!0);return p.value=p.value+4,M}function Xt(x,p){let M=x.getUint32(p.value,!0);return p.value=p.value+4,M}function qt(x,p){let M=x[p.value];return p.value=p.value+1,M}function It(x,p){let M=x.getUint8(p.value);return p.value=p.value+1,M}let Yt=function(x,p){let M;return"getBigInt64"in DataView.prototype?M=Number(x.getBigInt64(p.value,!0)):M=x.getUint32(p.value+4,!0)+Number(x.getUint32(p.value,!0)<<32),p.value+=8,M};function z(x,p){let M=x.getFloat32(p.value,!0);return p.value+=4,M}function Mt(x,p){return Us.toHalfFloat(z(x,p))}function K(x){let p=(x&31744)>>10,M=x&1023;return(x>>15?-1:1)*(p?p===31?M?NaN:1/0:Math.pow(2,p-15)*(1+M/1024):6103515625e-14*(M/1024))}function Ot(x,p){let M=x.getUint16(p.value,!0);return p.value+=2,M}function xt(x,p){return K(Ot(x,p))}function lt(x,p,M,A){let L=M.value,U=[];for(;M.value<L+A-1;){let P=St(p,M),q=Tt(x,M),G=It(x,M);M.value+=3;let H=Tt(x,M),J=Tt(x,M);U.push({name:P,pixelType:q,pLinear:G,xSampling:H,ySampling:J})}return M.value+=1,U}function Wt(x,p){let M=z(x,p),A=z(x,p),L=z(x,p),U=z(x,p),P=z(x,p),q=z(x,p),G=z(x,p),H=z(x,p);return{redX:M,redY:A,greenX:L,greenY:U,blueX:P,blueY:q,whiteX:G,whiteY:H}}function ie(x,p){let M=["NO_COMPRESSION","RLE_COMPRESSION","ZIPS_COMPRESSION","ZIP_COMPRESSION","PIZ_COMPRESSION","PXR24_COMPRESSION","B44_COMPRESSION","B44A_COMPRESSION","DWAA_COMPRESSION","DWAB_COMPRESSION"],A=It(x,p);return M[A]}function Me(x,p){let M=Tt(x,p),A=Tt(x,p),L=Tt(x,p),U=Tt(x,p);return{xMin:M,yMin:A,xMax:L,yMax:U}}function me(x,p){let M=["INCREASING_Y","DECREASING_Y","RANDOM_Y"],A=It(x,p);return M[A]}function Dn(x,p){let M=["ENVMAP_LATLONG","ENVMAP_CUBE"],A=It(x,p);return M[A]}function En(x,p){let M=["ONE_LEVEL","MIPMAP_LEVELS","RIPMAP_LEVELS"],A=["ROUND_DOWN","ROUND_UP"],L=Xt(x,p),U=Xt(x,p),P=It(x,p);return{xSize:L,ySize:U,levelMode:M[P&15],roundingMode:A[P>>4]}}function Eo(x,p){let M=z(x,p),A=z(x,p);return[M,A]}function ai(x,p){let M=z(x,p),A=z(x,p),L=z(x,p);return[M,A,L]}function ar(x,p,M,A,L){if(A==="string"||A==="stringvector"||A==="iccProfile")return Vt(p,M,L);if(A==="chlist")return lt(x,p,M,L);if(A==="chromaticities")return Wt(x,M);if(A==="compression")return ie(x,M);if(A==="box2i")return Me(x,M);if(A==="envmap")return Dn(x,M);if(A==="tiledesc")return En(x,M);if(A==="lineOrder")return me(x,M);if(A==="float")return z(x,M);if(A==="v2f")return Eo(x,M);if(A==="v3f")return ai(x,M);if(A==="int")return Tt(x,M);if(A==="rational")return Gt(x,M);if(A==="timecode")return vt(x,M);if(A==="preview")return M.value+=L,"skipped";M.value+=L}function wo(x,p){let M=Math.log2(x);return p=="ROUND_DOWN"?Math.floor(M):Math.ceil(M)}function bo(x,p,M){let A=0;switch(x.levelMode){case"ONE_LEVEL":A=1;break;case"MIPMAP_LEVELS":A=wo(Math.max(p,M),x.roundingMode)+1;break;case"RIPMAP_LEVELS":throw new Error("THREE.EXRLoader: RIPMAP_LEVELS tiles currently unsupported.")}return A}function Gi(x,p,M,A){let L=new Array(x);for(let U=0;U<x;U++){let P=1<<U,q=p/P|0;A=="ROUND_UP"&&q*P<p&&(q+=1);let G=Math.max(q,1);L[U]=(G+M-1)/M|0}return L}function To(){let x=this,p=x.offset,M={value:0};for(let A=0;A<x.tileCount;A++){let L=Tt(x.viewer,p),U=Tt(x.viewer,p);p.value+=8,x.size=Xt(x.viewer,p);let P=L*x.blockWidth,q=U*x.blockHeight;x.columns=P+x.blockWidth>x.width?x.width-P:x.blockWidth,x.lines=q+x.blockHeight>x.height?x.height-q:x.blockHeight;let G=x.columns*x.totalBytes,J=x.size<x.lines*G?x.uncompress(x):w(x);p.value+=x.size;for(let it=0;it<x.lines;it++){let j=it*x.columns*x.totalBytes;for(let ct=0;ct<x.inputChannels.length;ct++){let Et=li.channels[ct].name,gt=x.channelByteOffsets[Et]*x.columns,yt=x.decodeChannels[Et];if(yt===void 0)continue;M.value=j+gt;let Pt=(x.height-(1+q+it))*x.outLineWidth;for(let wt=0;wt<x.columns;wt++){let Jt=Pt+(wt+P)*x.outputChannels+yt;x.byteArray[Jt]=x.getter(J,M)}}}}}function ds(){let x=this,p=x.offset,M={value:0};for(let A=0;A<x.height/x.blockHeight;A++){let L=Tt(x.viewer,p)-li.dataWindow.yMin;x.size=Xt(x.viewer,p),x.lines=L+x.blockHeight>x.height?x.height-L:x.blockHeight;let U=x.columns*x.totalBytes,q=x.size<x.lines*U?x.uncompress(x):w(x);p.value+=x.size;for(let G=0;G<x.blockHeight;G++){let H=A*x.blockHeight,J=G+x.scanOrder(H);if(J>=x.height)continue;let it=G*U,j=(x.height-1-J)*x.outLineWidth;for(let ct=0;ct<x.inputChannels.length;ct++){let Et=li.channels[ct].name,gt=x.channelByteOffsets[Et]*x.columns,yt=x.decodeChannels[Et];if(yt!==void 0){M.value=it+gt;for(let Pt=0;Pt<x.columns;Pt++){let wt=j+Pt*x.outputChannels+yt;x.byteArray[wt]=x.getter(q,M)}}}}}}function Ao(x,p,M){let A={};if(x.getUint32(0,!0)!=20000630)throw new Error("THREE.EXRLoader: Provided file doesn't appear to be in OpenEXR format.");A.version=x.getUint8(4);let L=x.getUint8(5);A.spec={singleTile:!!(L&2),longName:!!(L&4),deepFormat:!!(L&8),multiPart:!!(L&16)},M.value=8;let U=!0;for(;U;){let P=St(p,M);if(P==="")U=!1;else{let q=St(p,M),G=Xt(x,M),H=ar(x,p,M,q,G);H===void 0?console.warn(`THREE.EXRLoader: Skipped unknown header attribute type '${q}'.`):A[P]=H}}if((L&-7)!=0)throw console.error("THREE.EXRHeader:",A),new Error("THREE.EXRLoader: Provided file is currently unsupported.");return A}function Ro(x,p,M,A,L,U){let P={size:0,viewer:p,array:M,offset:A,width:x.dataWindow.xMax-x.dataWindow.xMin+1,height:x.dataWindow.yMax-x.dataWindow.yMin+1,inputChannels:x.channels,channelByteOffsets:{},shouldExpand:!1,scanOrder:null,totalBytes:null,columns:null,lines:null,type:null,uncompress:null,getter:null,format:null,colorSpace:Ze};switch(x.compression){case"NO_COMPRESSION":P.blockHeight=1,P.uncompress=w;break;case"RLE_COMPRESSION":P.blockHeight=1,P.uncompress=X;break;case"ZIPS_COMPRESSION":P.blockHeight=1,P.uncompress=tt;break;case"ZIP_COMPRESSION":P.blockHeight=16,P.uncompress=tt;break;case"PIZ_COMPRESSION":P.blockHeight=32,P.uncompress=ft;break;case"PXR24_COMPRESSION":P.blockHeight=16,P.uncompress=et;break;case"DWAA_COMPRESSION":P.blockHeight=32,P.uncompress=Ht;break;case"DWAB_COMPRESSION":P.blockHeight=256,P.uncompress=Ht;break;default:throw new Error("EXRLoader.parse: "+x.compression+" is unsupported")}let q={};for(let j of x.channels)switch(j.name){case"Y":case"R":case"G":case"B":case"A":q[j.name]=!0,P.type=j.pixelType}let G=!1,H=!1;if(q.R&&q.G&&q.B)P.outputChannels=4;else if(q.Y)P.outputChannels=1;else throw new Error("EXRLoader.parse: file contains unsupported data channels.");switch(P.outputChannels){case 4:U==Be?(G=!q.A,P.format=Be,P.colorSpace=Ze,P.outputChannels=4,P.decodeChannels={R:0,G:1,B:2,A:3}):U==Ti?(P.format=Ti,P.colorSpace=Ze,P.outputChannels=2,P.decodeChannels={R:0,G:1}):U==bi?(P.format=bi,P.colorSpace=Ze,P.outputChannels=1,P.decodeChannels={R:0}):H=!0;break;case 1:U==Be?(G=!0,P.format=Be,P.colorSpace=Ze,P.outputChannels=4,P.shouldExpand=!0,P.decodeChannels={Y:0}):U==Ti?(P.format=Ti,P.colorSpace=Ze,P.outputChannels=2,P.shouldExpand=!0,P.decodeChannels={Y:0}):U==bi?(P.format=bi,P.colorSpace=Ze,P.outputChannels=1,P.decodeChannels={Y:0}):H=!0;break;default:H=!0}if(H)throw new Error("EXRLoader.parse: invalid output format for specified file.");if(P.type==1)switch(L){case ln:P.getter=xt;break;case mn:P.getter=Ot;break}else if(P.type==2)switch(L){case ln:P.getter=z;break;case mn:P.getter=Mt}else throw new Error("EXRLoader.parse: unsupported pixelType "+P.type+" for "+x.compression+".");P.columns=P.width;let J=P.width*P.height*P.outputChannels;switch(L){case ln:P.byteArray=new Float32Array(J),G&&P.byteArray.fill(1,0,J);break;case mn:P.byteArray=new Uint16Array(J),G&&P.byteArray.fill(15360,0,J);break;default:console.error("THREE.EXRLoader: unsupported type: ",L);break}let it=0;for(let j of x.channels)P.decodeChannels[j.name]!==void 0&&(P.channelByteOffsets[j.name]=it),it+=j.pixelType*2;if(P.totalBytes=it,P.outLineWidth=P.width*P.outputChannels,x.lineOrder==="INCREASING_Y"?P.scanOrder=j=>j:P.scanOrder=j=>P.height-1-j,x.spec.singleTile){P.blockHeight=x.tiles.ySize,P.blockWidth=x.tiles.xSize;let j=bo(x.tiles,P.width,P.height),ct=Gi(j,P.width,x.tiles.xSize,x.tiles.roundingMode),Et=Gi(j,P.height,x.tiles.ySize,x.tiles.roundingMode);P.tileCount=ct[0]*Et[0];for(let gt=0;gt<j;gt++)for(let yt=0;yt<Et[gt];yt++)for(let Pt=0;Pt<ct[gt];Pt++)Yt(p,A);P.decode=To.bind(P)}else{P.blockWidth=P.width;let j=Math.ceil(P.height/P.blockHeight);for(let ct=0;ct<j;ct++)Yt(p,A);P.decode=ds.bind(P)}return P}let Co={value:0},Io=new DataView(t),Vl=new Uint8Array(t),li=Ao(Io,t,Co),Zn=Ro(li,Io,Vl,Co,this.type,this.outputFormat);if(Zn.decode(),Zn.shouldExpand){let x=Zn.byteArray;if(this.outputFormat==Be)for(let p=0;p<x.length;p+=4)x[p+2]=x[p+1]=x[p];else if(this.outputFormat==Ti)for(let p=0;p<x.length;p+=2)x[p+1]=x[p]}return{header:li,width:Zn.width,height:Zn.height,data:Zn.byteArray,format:Zn.format,colorSpace:Zn.colorSpace,type:this.type}}setDataType(t){return this.type=t,this}setOutputFormat(t){return this.outputFormat=t,this}load(t,e,n,i){function r(o,a){o.colorSpace=a.colorSpace,o.minFilter=Le,o.magFilter=Le,o.generateMipmaps=!1,o.flipY=!1,e&&e(o,a)}return super.load(t,r,n,i)}};var Sn=1920,An=1080,se=(s=0,t=0,e=0)=>new B(s,t,e),Fe=s=>Math.max(0,Math.min(1,s)),tr=(s,t,e)=>Math.max(t,Math.min(e,s)),He=(s,t,e)=>s+(t-s)*e,Oe=s=>(s=Fe(s),s*s*(3-2*s)),er=s=>(s=Fe(s),s*s*s*(s*(s*6-15)+10)),Ce=s=>1-Math.pow(1-Fe(s),3),Mf=s=>1-Math.pow(1-Fe(s),5);var Zt=(s,t,e,n=er)=>t==null?0:n((s-t)/Math.max(.001,e)),Rl=(s,t,e,n=.6,i=.45)=>Math.min(Zt(s,t,n,Ce),1-Zt(s,e-i,i,Oe));function Rn(s){let t=s>>>0;return()=>{t|=0,t=t+1831565813|0;let e=Math.imul(t^t>>>15,1|t);return e=e+Math.imul(e^e>>>7,61|e)^e,((e^e>>>14)>>>0)/4294967296}}function qe(s,t){let e=document.createElement("canvas");return e.width=s,e.height=t,[e,e.getContext("2d")]}function Ke(s,t=!0,e=8){let n=new Os(s);return t&&(n.colorSpace=De),n.anisotropy=e,n.generateMipmaps=!0,n.minFilter=Hn,n}function cn(s,t,e,n,i,r){s.beginPath(),s.roundRect(t,e,n,i,r)}function Sf(s,t,e){let n=[],i="";for(let r of String(t).split(/\s+/)){let o=i?i+" "+r:r;s.measureText(o).width>e&&i?(n.push(i),i=r):i=o}return i&&n.push(i),n}var Rv=new Kr,dh=new Map;function Xn(s,t=!0){let e=s+t;if(dh.has(e))return dh.get(e);let n=Rv.loadAsync(s).then(i=>(i.colorSpace=t?De:Vn,i.anisotropy=8,i));return dh.set(e,n),n}var us;function qn(){if(us)return us;let[s,t]=qe(512,512),e=Rn(11),n=t.createImageData(512,512);for(let i=0;i<512*512;i++){let r=170+e()*60;n.data[i*4]=n.data[i*4+1]=n.data[i*4+2]=r,n.data[i*4+3]=255}t.putImageData(n,0,0),t.globalAlpha=.25;for(let i=0;i<160;i++){t.strokeStyle=e()<.5?"#fff":"#555",t.lineWidth=e()*1.2,t.beginPath();let r=e()*512,o=e()*512;t.moveTo(r,o),t.lineTo(r+(e()-.5)*160,o+(e()-.5)*40),t.stroke()}return us=new Os(s),us.wrapS=us.wrapT=sn,us.anisotropy=8,us}function Ef(s,t,e){let n=new ji,i=-s/2,r=-t/2;return n.moveTo(i+e,r),n.lineTo(i+s-e,r),n.absarc(i+s-e,r+e,e,-Math.PI/2,0),n.lineTo(i+s,r+t-e),n.absarc(i+s-e,r+t-e,e,0,Math.PI/2),n.lineTo(i+e,r+t),n.absarc(i+e,r+t-e,e,Math.PI/2,Math.PI),n.lineTo(i,r+e),n.absarc(i+e,r+e,e,Math.PI,Math.PI*1.5),n}function ni(s,t,e,n=10){let i=new qr(Ef(s,t,e),n),r=i.attributes.position,o=i.attributes.uv;for(let a=0;a<r.count;a++)o.setXY(a,r.getX(a)/s+.5,r.getY(a)/t+.5);return i}function nr(s,t,e,n,i=.02,r=10){let o=new Wr(Ef(s-2*i,t-2*i,Math.max(.001,n-i)),{depth:Math.max(5e-4,e-2*i),bevelEnabled:!0,bevelSize:i,bevelThickness:i,bevelSegments:4,curveSegments:r});return o.translate(0,0,-(e-2*i)/2),o.computeVertexNormals(),o}var Cv="out vec2 uv; void main(){ uv=vec2((gl_VertexID<<1)&2, gl_VertexID&2); gl_Position=vec4(uv*2.-1.,0.,1.); }",Ci=(s,t,e={})=>new Zr({glslVersion:ao,vertexShader:`precision highp float; precision highp int;
`+Cv,fragmentShader:`precision highp float; precision highp int; precision highp sampler2D; in vec2 uv; out vec4 o;
`+s,uniforms:t,depthTest:!1,depthWrite:!1,...e}),Cl=class{constructor(t,e,n){this.r=t,this.w=e,this.h=n;let i=new Ae;i.setAttribute("position",new Ue(new Float32Array(9),3)),this.tri=new At(i,null),this.tri.frustumCulled=!1,this.sc=new rn,this.sc.add(this.tri),this.cam=new Ki;let r={type:mn,minFilter:Le,magFilter:Le,depthBuffer:!1};this.main=new We(e,n,{type:mn,samples:4,depthTexture:new Qi(e,n,ti)}),this.half=new We(e>>1,n>>1,r),this.q1=new We(Math.round(e/3.2),Math.round(n/3.2),r),this.q2=new We(this.q1.width,this.q1.height,r),this.mips=[];let o=e>>1,a=n>>1;for(let h=0;h<6;h++)this.mips.push([new We(o,a,r),new We(o,a,r)]),o=Math.max(2,o>>1),a=Math.max(2,a>>1);this.out=[0,1].map(()=>new We(e,n,{type:Mn,depthBuffer:!1}));let l=h=>({value:h});this.mPre=Ci(`uniform sampler2D t; uniform vec2 px; uniform float thr;
      vec3 f(vec2 d){ vec3 c=min(texture(t,uv+d*px).rgb,vec3(40.)); float l=max(c.r,max(c.g,c.b)); return c*max(0.,l-thr)/max(l,1e-4)/(1.+l*.12); }
      void main(){ o=vec4((f(vec2(-1,-1))+f(vec2(1,-1))+f(vec2(-1,1))+f(vec2(1,1)))*.25,1.); }`,{t:l(null),px:l(new pt),thr:l(1)}),this.mDown=Ci("uniform sampler2D t; uniform vec2 px; void main(){ vec3 c=texture(t,uv).rgb*4.; c+=texture(t,uv+px*vec2(1,1)).rgb+texture(t,uv+px*vec2(-1,1)).rgb+texture(t,uv+px*vec2(1,-1)).rgb+texture(t,uv+px*vec2(-1,-1)).rgb; o=vec4(c/8.,1.); }",{t:l(null),px:l(new pt)}),this.mUp=Ci(`uniform sampler2D t, b; uniform vec2 px; uniform float k; void main(){ vec3 c=texture(t,uv+px*vec2(-2,0)).rgb+texture(t,uv+px*vec2(2,0)).rgb+texture(t,uv+px*vec2(0,2)).rgb+texture(t,uv+px*vec2(0,-2)).rgb;
      c+=2.*(texture(t,uv+px*vec2(-1,1)).rgb+texture(t,uv+px*vec2(1,1)).rgb+texture(t,uv+px*vec2(1,-1)).rgb+texture(t,uv+px*vec2(-1,-1)).rgb); o=vec4(texture(b,uv).rgb+c/12.*k,1.); }`,{t:l(null),b:l(null),px:l(new pt),k:l(1)});let c=`uniform sampler2D d; uniform float near, far, focus, ap; float lin(vec2 u){ float z=texture(d,u).r*2.-1.; return 2.*near*far/(far+near-z*(far-near)); }
      float coc(float z){ return clamp((1./focus-1./z)*ap,-1.,1.); }`;this.mCoc=Ci(c+"uniform sampler2D t; uniform vec2 px; void main(){ vec3 c=vec3(0.); float w=0.; float k=coc(lin(uv)); for(int i=0;i<4;i++){ vec2 q=uv+px*(vec2(i&1,i>>1)-.5); vec3 s=min(texture(t,q).rgb,vec3(30.)); float l=1./(1.+max(s.r,max(s.g,s.b))*.25); c+=s*l; w+=l; } o=vec4(c/w,k); }",{t:l(null),d:l(null),px:l(new pt),near:l(.1),far:l(100),focus:l(5),ap:l(0)}),this.mQ=Ci("uniform sampler2D t; uniform vec2 px; void main(){ vec4 c=vec4(0.); for(int i=0;i<4;i++){ vec4 s=texture(t,uv+px*(vec2(i&1,i>>1)-.5)*1.5); c+=s; } o=c*.25; }",{t:l(null),px:l(new pt)}),this.mDof=Ci(`uniform sampler2D t; uniform vec2 px; uniform float R; void main(){ vec4 c=texture(t,uv); float ca=abs(c.a)*R; vec3 s=c.rgb; float n=1.; float mx=ca;
      for(int r=1;r<=4;r++){ float rad=float(r)*R*.25; int N=r*7; for(int i=0;i<N;i++){ float a=(float(i)+float(r)*.5)*6.2831853/float(N); vec4 k=texture(t,uv+vec2(cos(a),sin(a))*rad*px); float sz=abs(k.a)*R; if(k.a>c.a+.02) sz=min(sz,ca*1.6); float m=smoothstep(rad-R*.22,rad+R*.04,sz); s+=k.rgb*m; n+=m; mx=max(mx,sz*m); } } o=vec4(s/n,mx/R); }`,{t:l(null),px:l(new pt),R:l(8)}),this.mFin=Ci(c+`uniform sampler2D t, bl, df; uniform float flat_; uniform float bloom, expo, sat, con, vig, grain, seed, dim, warm; uniform bool dof; uniform vec3 lift, gain;
      vec3 rrt(vec3 v){ vec3 a=v*(v+.0245786)-.000090537; vec3 b=v*(.983729*v+.4329510)+.238081; return a/b; }
      vec3 aces(vec3 c){ const mat3 A=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777); const mat3 B=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602); return clamp(B*rrt(A*(c/.6)),0.,1.); }
      float h(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
      void main(){ vec3 c=texture(t,uv).rgb; if(dof){ vec2 e=.6/vec2(textureSize(df,0)); vec4 b=(texture(df,uv+e)+texture(df,uv-e)+texture(df,uv+vec2(e.x,-e.y))+texture(df,uv+vec2(-e.x,e.y)))*.25; float k=abs(coc(lin(uv))); c=mix(c,b.rgb,smoothstep(.05,.30,max(k,b.a*.85))); }
        c+=texture(bl,uv).rgb*bloom; c*=expo; c=c*gain+lift*.01; vec2 q=uv-.5; float v=1.-vig*smoothstep(.12,.72,dot(q,q)*1.6); c*=v; c=mix(aces(c),clamp(c/(1.+max(vec3(0.),c-.82)*.9),0.,1.),flat_);
        c=pow(c,vec3(1./2.2)); float l=dot(c,vec3(.2126,.7152,.0722)); c=mix(vec3(l),c,sat); c=(c-.5)*con+.5; c=mix(c,c*vec3(1.05,1.,.92),warm); c*=1.-dim;
        c+=(h(gl_FragCoord.xy+seed)-.5)*grain; o=vec4(clamp(c,0.,1.),1.); }`,{flat_:l(0),t:l(null),bl:l(null),df:l(null),d:l(null),near:l(.1),far:l(100),focus:l(5),ap:l(0),dof:l(!1),bloom:l(.6),expo:l(1),sat:l(1.06),con:l(1.04),vig:l(.75),grain:l(.028),seed:l(0),dim:l(0),warm:l(0),lift:l(new B),gain:l(new B(1,1,1))}),this.mMix=Ci("uniform sampler2D a, b; uniform float k; void main(){ vec3 A=texture(a,uv).rgb, B=texture(b,uv).rgb; o=vec4(mix(A,B,k),1.); }",{a:l(null),b:l(null),k:l(0)}),this.mCopy=Ci("uniform sampler2D t; void main(){ o=vec4(texture(t,uv).rgb,1.); }",{t:l(null)})}run(t,e){this.tri.material=t,this.r.setRenderTarget(e),this.r.render(this.sc,this.cam)}draw(t,e,n,i,r){let o=this.r;o.setRenderTarget(this.main),o.setClearColor(0,1),o.clear(),o.render(t,e);let a=this.mFin.uniforms,l=n.bloom??.6,c=this.mPre.uniforms;c.t.value=this.main.texture,c.px.value.set(.5/this.w,.5/this.h),c.thr.value=n.threshold??1,this.run(this.mPre,this.mips[0][0]);for(let d=1;d<this.mips.length;d++){let f=this.mips[d-1][0],v=this.mDown.uniforms;v.t.value=f.texture,v.px.value.set(.5/f.width*2,.5/f.height*2),this.run(this.mDown,this.mips[d][0])}let h=this.mips[this.mips.length-1][0];for(let d=this.mips.length-2;d>=0;d--){let f=this.mUp.uniforms;f.t.value=h.texture,f.b.value=this.mips[d][0].texture,f.px.value.set(.5/h.width,.5/h.height),f.k.value=n.spread??.92,this.run(this.mUp,this.mips[d][1]),h=this.mips[d][1]}let u=(n.aperture||0)>0;if(a.dof.value=u,u){let d=this.mCoc.uniforms;d.t.value=this.main.texture,d.d.value=this.main.depthTexture,d.px.value.set(1/this.w,1/this.h);for(let y of[d,a])y.near.value=e.near,y.far.value=e.far,y.focus.value=n.focus,y.ap.value=n.aperture;a.d.value=this.main.depthTexture,this.run(this.mCoc,this.half);let f=this.mQ.uniforms;f.t.value=this.half.texture,f.px.value.set(1/this.half.width,1/this.half.height),this.run(this.mQ,this.q1);let v=this.mDof.uniforms;v.t.value=this.q1.texture,v.px.value.set(1/this.q1.width,1/this.q1.height),v.R.value=8*this.h/1080,this.run(this.mDof,this.q2),a.df.value=this.q2.texture}a.flat_.value=n.flat??0,a.t.value=this.main.texture,a.bl.value=h.texture,a.bloom.value=l*.34,a.expo.value=n.exposure??1,a.sat.value=n.sat??1.06,a.con.value=n.contrast??1.05,a.vig.value=n.vignette??.75,a.grain.value=n.grain??.026,a.warm.value=n.warm??0,a.dim.value=n.dim??0,a.seed.value=r,a.lift.value.fromArray(n.lift||[0,0,0]),a.gain.value.fromArray(n.gain||[1,1,1]),this.run(this.mFin,this.out[i])}present(t=0){if(t<=0)this.mCopy.uniforms.t.value=this.out[0].texture,this.run(this.mCopy,null);else{let e=this.mMix.uniforms;e.a.value=this.out[0].texture,e.b.value=this.out[1].texture,e.k.value=t,this.run(this.mMix,null)}}};var Cn=(s,t,e=34,n={})=>({pos:s.clone?s.clone():se(...s),look:t.clone?t.clone():se(...t),fov:e,shift:n.shift||[0,0],dolly:n.dolly??.07,az:n.az??.05,el:n.el??0,move:n.move,cut:!!n.cut,focus:n.focus,aperture:n.aperture,track:n.track}),Ii=new is,fo=new is,Il=new is;function wf(s,t){let e=s.pos.clone().sub(s.look);Ii.setFromVector3(e),Ii.radius*=1-s.dolly*t,Ii.theta+=s.az*t,Ii.phi=Math.max(.05,Math.min(Math.PI-.05,Ii.phi-s.el*t));let n=s.look.clone();s.track&&n.addScaledVector(se(...s.track),t);let i=Ii.radius;return{pos:e.setFromSpherical(Ii).add(n),look:n,fov:s.fov,shift:s.shift,focus:s.focus??i,aperture:s.aperture}}function Iv(s,t,e){let n=s.look.clone().lerp(t.look,e);fo.setFromVector3(s.pos.clone().sub(s.look)),Il.setFromVector3(t.pos.clone().sub(t.look));let i=Il.theta-fo.theta;for(;i>Math.PI;)i-=2*Math.PI;for(;i<-Math.PI;)i+=2*Math.PI;Ii.set(He(fo.radius,Il.radius,e),He(fo.phi,Il.phi,e),fo.theta+i*e);let r=(o,a)=>o===void 0&&a===void 0?void 0:He(o??a,a??o,e);return{pos:se().setFromSpherical(Ii).add(n),look:n,fov:He(s.fov,t.fov,e),shift:[He(s.shift[0],t.shift[0],e),He(s.shift[1],t.shift[1],e)],focus:r(s.focus,t.focus),aperture:r(s.aperture,t.aperture)}}var po=class{constructor(t){this.k=t}at(t){let e=0;for(;e+1<this.k.length&&t>=this.k[e+1].t;)e++;let n=this.k[e],i=n.end-n.t,r=wf(n.pose,Oe(Fe((t-n.t)/i)));if(e===0||n.pose.cut)return r;let o=this.k[e-1],a=this.endOf(e-1),l=Math.min(n.pose.move??2,i*.75);return Iv(a,r,er((t-n.t)/l))}endOf(t){let e=this.k[t];return wf(e.pose,1)}};var nn=(s,t="",e=document.getElementById("ui"))=>{let n=document.createElement("div");return n.className=s,n.innerHTML=t,e.appendChild(n),n.style.opacity=0,n},Dl=s=>String(s??"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;"),fs=s=>Dl(s).replace(/\*\*(.+?)\*\*/g,"<b>$1</b>").replace(/\n/g,"<br>"),Pl=s=>fs(s).split("<br>").map(t=>`<span class="ln"><span class="li">${t}</span></span>`).join(""),bf="http://www.w3.org/2000/svg",Ll=class{constructor(t){this.s=t;let e=document.documentElement.style;if(e.setProperty("--acc",t.accentCss),e.setProperty("--warm",t.warmCss||"#ffc36b"),this.scrim=nn("scrim"),this.scrimL=nn("scrimL"),this.glow=nn("ahaglow"),this.svg=document.createElementNS(bf,"svg"),this.svg.setAttribute("class","wires"),this.svg.setAttribute("viewBox",`0 0 ${Sn} ${An}`),document.getElementById("ui").appendChild(this.svg),this.brand=nn("brand",`<i></i>${Dl(t.brand||"REDDY LINUX")}`),this.dock=nn("dock"),this.credit=nn("credit"),this.items=[],this.bar=nn("bar",t.scenes.map(()=>"<u><s></s></u>").join("")),this.fill=[...this.bar.querySelectorAll("s")],[...this.bar.querySelectorAll("u")].forEach((n,i)=>{n.style.flexGrow=Math.max(.02,t.scenes[i].end-t.scenes[i].start)}),t.headline){let n=nn("headline",Pl(t.headline.join(`
`))+(t.kicker?`<div class="kick">${fs(t.kicker)}</div>`:"")),i=t.scenes[0].start+(t.headlineAt??.5);this.items.push({k:"headline",e:n,t0:i,t1:i+(t.headlineFor??4.6),si:0})}t.scenes.forEach((n,i)=>{if(n.title&&!(i===0&&t.headline)){let r=nn("chapter",`<div class="no">${String(n.no).padStart(2,"0")}</div>${Pl(n.title)}`);this.items.push({k:"chapter",e:r,t0:n.start+.35,t1:n.start+3.1,si:i})}for(let r of n.acts){let o=r.until??r.end,a={a:r,t0:r.t,t1:o,si:i};if(r.act==="key"&&this.items.push({k:"key",e:nn("key"+(r.pos?" "+r.pos:""),`<div class="tick"></div>${Pl(r.text)}`),...a}),r.act==="aha"&&this.items.push({k:"aha",e:nn("aha",`<div class="lab"><i></i>${Dl(r.label||"NOW YOU KNOW")}<i></i></div>${Pl(r.text)}`),...a}),r.act==="num"&&this.items.push({k:"num",e:nn("num"+(r.pos?" "+r.pos:""),`<div class="v"></div><div class="l">${fs(r.label||"")}</div>`),...a}),r.act==="label"||r.act==="pin"&&r.label){let l=document.createElementNS(bf,"g");l.innerHTML='<path fill="none" stroke-width="2.5"/><circle r="6"/><circle class="hal" r="13" fill="none" stroke-width="2"/>',this.svg.appendChild(l),this.items.push({k:"label",e:nn("label",`<div class="t">${fs(r.label)}</div>${r.sub?`<div class="s">${fs(r.sub)}</div>`:""}`),g:l,...a})}r.act==="talk"&&this.items.push({k:"talk",e:nn("talk "+(r.who||"a"),`${r.name?`<div class="n">${Dl(r.name)}</div>`:""}<div class="t">${fs(r.text)}</div>`),...a}),r.act==="subscribe"&&this.items.push({k:"sub",e:nn("sub",'<div class="btn"><span class="a">Subscribe</span><span class="b">Subscribed</span></div><svg class="bell" viewBox="0 0 24 24"><path d="M12 22a2.2 2.2 0 0 0 2.2-2h-4.4A2.2 2.2 0 0 0 12 22zm7-6v-5a7 7 0 0 0-5.5-6.8V3.5a1.5 1.5 0 0 0-3 0v.7A7 7 0 0 0 5 11v5l-1.8 1.8a.7.7 0 0 0 .5 1.2h16.6a.7.7 0 0 0 .5-1.2z"/></svg><svg class="ptr" viewBox="0 0 24 24"><path d="M4 2l15 11.2-6.6.7 3.7 7.3-2.7 1.3-3.6-7.3L4 20z"/></svg>'),...a,t1:r.t+6}),r.act==="list"&&this.items.push({k:"list",e:nn("list",r.items.map(l=>`<div class="r"><i></i><span>${fs(l)}</span></div>`).join("")),...a})}})}show(t,e){let n=e>.002;return t.__v!==n&&(t.style.display=n?"":"none",t.__v=n),n&&(t.style.opacity=e.toFixed(3)),n}rise(t,e,n,i=.8,r=.09){t.querySelectorAll(".li").forEach((o,a)=>{let l=Mf((e-n-a*r)/i);o.style.transform=`translateY(${((1-l)*108).toFixed(2)}%)`})}draw(t,e){let n=this.s,i=n.scenes[e.si],r=0,o=0,a=0,l=1;this.show(this.brand,Zt(t,.2,.8,Ce)*.92);let c=[];for(let d of this.items){let{e:f,t0:v,t1:y,a:g}=d;if(t<v-.05||t>y+.6||d.si!==e.si){this.show(f,0),d.g&&(d.g.style.display="none");continue}let m=Rl(t,v,y);switch(d.k){case"headline":this.show(f,1-Zt(t,y-.5,.5)),this.rise(f,t,v,1.05,.16),o=Math.max(o,m);{let S=f.querySelector(".kick");S&&(S.style.opacity=Zt(t,v+.75,.7,Ce),S.style.transform=`translateY(${((1-Zt(t,v+.75,.7,Ce))*18).toFixed(1)}px)`)}break;case"chapter":this.show(f,1-Zt(t,y-.45,.45)),this.rise(f,t,v+.08,.95,.12);{let S=f.querySelector(".no"),E=Zt(t,v,.7,Ce);S.style.opacity=E,S.style.transform=`translateX(${((1-E)*-26).toFixed(1)}px)`}o=Math.max(o,m*.95),r=Math.max(r,m*.8);break;case"key":this.show(f,1-Zt(t,y-.4,.4)),this.rise(f,t,v,.85),f.querySelector(".tick").style.transform=`scaleX(${Zt(t,v,.7,Ce).toFixed(3)})`,g.pos==="left"?o=Math.max(o,m):r=Math.max(r,m);break;case"aha":this.show(f,1-Zt(t,y-.5,.5)),this.rise(f,t,v+.25,1,.14);{let S=f.querySelector(".lab"),E=Zt(t,v,.9,Ce);S.style.opacity=E,S.style.letterSpacing=He(.62,.34,E).toFixed(3)+"em",S.querySelectorAll("i").forEach(_=>_.style.transform=`scaleX(${E.toFixed(3)})`)}a=Math.max(a,Rl(t,v-.15,y,.9,.6));break;case"num":{this.show(f,1-Zt(t,y-.45,.45));let S=Zt(t,v,g.dur||1.5,R=>1-Math.pow(1-Fe(R),4)),E=He(g.from||0,g.value,S);if(f.querySelector(".v").textContent=(g.prefix||"")+E.toLocaleString("en-US",{minimumFractionDigits:g.dec||0,maximumFractionDigits:g.dec||0})+(g.suffix||""),!d.z){let R=f.querySelector(".v"),C=R.textContent;R.textContent=(g.prefix||"")+g.value.toLocaleString("en-US",{minimumFractionDigits:g.dec||0})+(g.suffix||""),d.z=Math.min(1,(g.width||900)/R.scrollWidth),R.style.fontSize=Math.round(250*d.z)+"px",R.textContent=C}let _=Zt(t,v,.8,Ce);f.style.transform=`translateY(${((1-_)*30).toFixed(1)}px)`,f.style.opacity=Math.min(_,1-Zt(t,y-.45,.45)),o=Math.max(o,m);break}case"label":{let S=e.anchor(g.on??g.at_id),E=Math.min(Zt(t,v,.75,Ce),1-Zt(t,y-.4,.4));if(!S||!S.ok){this.show(f,0),d.g.style.display="none";break}if(!this.show(f,E)){d.g.style.display="none";break}d.w||(d.w=f.offsetWidth,d.h=f.offsetHeight);let _=g.side||(S.x<Sn*.5?"l":"r"),R=g.dx??(_==="r"?120:-120),C=g.dy??-110,D=S.x+R-(_==="l"?d.w:0),F=S.y+C-d.h/2;D=tr(D,72,Sn-72-d.w),F=tr(F,118,An-190-d.h);for(let W of c)D<W.x+W.w+16&&D+d.w+16>W.x&&F<W.y+W.h+12&&F+d.h+12>W.y&&(F=S.y<W.py?W.y-d.h-14:W.y+W.h+14);c.push({x:D,y:F,w:d.w,h:d.h,py:S.y}),f.style.transform=`translate(${D.toFixed(1)}px,${F.toFixed(1)}px)`,f.classList.toggle("L",_==="l");let T=_==="r"?D-14:D+d.w+14,b=F+d.h/2,N=d.g;N.style.display="",N.style.opacity=Math.min(1,E*1.6);let[k,Y,$]=N.children,Q=_==="r"?T-34:T+34,Z=Math.hypot(Q-S.x,b-S.y)+34,st=`M${S.x.toFixed(1)} ${S.y.toFixed(1)} L${Q.toFixed(1)} ${b.toFixed(1)} L${T.toFixed(1)} ${b.toFixed(1)}`;k.setAttribute("d",st),k.style.strokeDasharray=Z,k.style.strokeDashoffset=Z*(1-Zt(t,v-.1,.6,Oe));for(let W of[Y,$])W.setAttribute("cx",S.x.toFixed(1)),W.setAttribute("cy",S.y.toFixed(1));break}case"talk":{let S=g.on?e.anchor(g.on):{x:Sn/2,y:An/2,ok:!0},E=Math.min(Zt(t,v,.55,Ce),1-Zt(t,y-.35,.35));if(!S||!this.show(f,E))break;d.w||(d.w=f.offsetWidth,d.h=f.offsetHeight);let _=g.tail,R=tr(_==="left"?S.x+(g.dx??70):_==="right"?S.x-d.w-(g.dx??70):S.x+(g.dx??0)-d.w*(g.ax??.5),72,Sn-72-d.w),C=tr(_?S.y-d.h/2+(g.dy??0):S.y+(g.dy??-40)-d.h,118,An-170-d.h);_&&f.classList.add("t"+_[0]),f.style.transform=`translate(${R.toFixed(1)}px,${(C+(1-E)*22).toFixed(1)}px)`,f.style.setProperty("--tx",tr(S.x-R,34,d.w-34).toFixed(0)+"px");break}case"list":this.show(f,1-Zt(t,y-.4,.4)),[...f.children].forEach((E,_)=>{let R=g.times?g.times[_]:v+_*.7,C=Zt(t,R,.75,Ce);E.style.opacity=C,E.style.transform=`translateX(${((1-C)*-34).toFixed(1)}px)`}),o=Math.max(o,m);break;case"sub":{let S=t-v;this.show(f,Math.min(Zt(S,0,.5,Ce),1-Zt(S,5.5,.5))),f.style.transform=`translate(-50%,${((1-Zt(S,0,.6,Ce))*60).toFixed(1)}px)`;let E=1.7,_=3.1;f.classList.toggle("done",S>=E);let R=f.querySelector(".btn"),C=f.querySelector(".bell"),D=f.querySelector(".ptr"),F=$=>S>=$&&S<$+.16?.94:1;R.style.transform=`scale(${F(E)})`;let T=S-_;C.style.transform=`scale(${F(_)}) rotate(${T>0?(Math.sin(T*22)*20*Math.exp(-T*2.2)).toFixed(2):0}deg)`,C.classList.toggle("on",S>=_);let b=er((S-.5)/1),N=er((S-2.2)/.8),k=He(He(560,170,b),366,N),Y=He(He(150,58,b),58,N);D.style.transform=`translate(${k.toFixed(1)}px,${Y.toFixed(1)}px) scale(${S>=E&&S<E+.16||S>=_&&S<_+.16?.86:1})`,D.style.opacity=Math.min(1,S*2,Math.max(0,(4.6-S)*2));break}}}this.show(this.scrim,r*.96),this.show(this.scrimL,o*.9*(e.scrim??1)),this.show(this.glow,a);let h=i&&i.title&&t>i.start+3?Zt(t,i.start+3,.7,Ce)*(1-Zt(t,i.end-.5,.4)):0;if(this.show(this.dock,h*.8)){let d=i.title.replace(/\n/g," ").replace(/\*\*/g,"");this.dock.textContent!==d&&(this.dock.textContent=d)}let u=e.credit;return this.show(this.credit,u?Rl(t,i.start+.4,i.end-.1,.8,.4)*.82:0)&&this.credit.textContent!==u&&(this.credit.textContent=u),this.show(this.bar,Zt(t,.6,1)),n.scenes.forEach((d,f)=>{this.fill[f].style.transform=`scaleX(${Fe((t-d.start)/(d.end-d.start)).toFixed(4)})`}),{aha:a}}};var Yn=5,ir=(s,t)=>{let e=s*Math.PI/180,n=t*Math.PI/180;return se(Math.cos(e)*Math.cos(n),Math.sin(e),-Math.cos(e)*Math.sin(n))},mo=class s{static async create(t,e){let n=new s;n.d=t,n.api=e;let i=n.scene=new rn;i.background=new Bt(66055);let[r,o,a,l,c]=await Promise.all([Xn("assets/earth/day.jpg"),Xn("assets/earth/night.jpg"),Xn("assets/earth/height.jpg",!1),Xn("assets/earth/water.jpg",!1),Xn("assets/earth/clouds.jpg",!1)]);for(let _ of[r,o,a,l,c])_.wrapS=sn,_.anisotropy=12;let h=ir(...t.sun||[12,20]).normalize();n.sun=h;let u=n.u={day:{value:r},night:{value:o},height:{value:a},water:{value:l},clouds:{value:c},sun:{value:h},shift:{value:0},lights:{value:t.lights??1},cloudK:{value:t.clouds??.85}},d=new we({uniforms:u,vertexShader:"varying vec2 vU; varying vec3 vN, vW, vT; void main(){ vU=uv; vN=normalize(mat3(modelMatrix)*normal); vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vT=normalize(cross(vec3(0.,1.,0.),vN)+vec3(1e-5)); gl_Position=projectionMatrix*viewMatrix*w; }",fragmentShader:`uniform sampler2D day,night,height,water,clouds; uniform vec3 sun; uniform float shift,lights,cloudK; varying vec2 vU; varying vec3 vN,vW,vT;
        void main(){ vec3 N=normalize(vN), T=normalize(vT), B=cross(N,T), E=normalize(cameraPosition-vW); vec2 px=vec2(1./2048.,1./1024.);
          float hx=texture2D(height,vU+vec2(px.x,0.)).r-texture2D(height,vU-vec2(px.x,0.)).r, hy=texture2D(height,vU+vec2(0.,px.y)).r-texture2D(height,vU-vec2(0.,px.y)).r;
          vec3 n=normalize(N-T*hx*1.7-B*hy*1.7); float w=texture2D(water,vU).r; n=normalize(mix(n,N,w));
          float raw=dot(N,sun), nl=dot(n,sun), lit=smoothstep(-.12,.22,raw);
          vec2 cu=vU+vec2(shift,0.); float cl=pow(texture2D(clouds,cu).r,1.15)*cloudK; float sh=pow(texture2D(clouds,cu+vec2(dot(sun,T),dot(sun,B))*.0022).r,1.2)*cloudK;
          vec3 dcol=texture2D(day,vU).rgb; dcol=mix(dcol,mix(vec3(dot(dcol,vec3(.3,.5,.2))),dcol,.62)*vec3(.72,.98,1.02)+vec3(.001,.006,.012),w); dcol=mix(vec3(dot(dcol,vec3(.3,.59,.11))),dcol,.9); vec3 c=dcol*(max(nl,0.)*1.75+.012)*(1.-sh*.55);
          vec3 hv=normalize(sun+E); float hd=max(dot(n,hv),0.); float sp=pow(hd,26.)*.10+pow(hd,120.)*.20; float fr=pow(1.-max(dot(n,E),0.),4.); c+=vec3(1.,.90,.74)*sp*w*(.7+2.*fr)*step(0.,raw)*(1.-cl*.8);
          vec3 cc=vec3(1.)*(max(raw,0.)*1.7+.01); cc=mix(cc,cc*vec3(1.25,.72,.5),smoothstep(.28,.0,raw)); c=mix(c,cc,cl*smoothstep(-.05,.1,raw+.05));
          vec3 g=texture2D(night,vU).rgb; float L=max(0.,g.r*1.35-g.g*.55-g.b*.32); vec3 city=vec3(1.,.66,.34)*(pow(L*2.6,1.35)*5.5)*lights; vec3 ng=g*vec3(.42,.52,.70)*.34+city*(1.-cl*.72);
          ng+=vec3(.10,.15,.26)*cl*.045; c+=ng*(1.-lit);
          float rim=pow(1.-max(dot(N,E),0.),3.1); vec3 atm=mix(vec3(.10,.28,.95),vec3(.36,.62,1.),smoothstep(-.1,.6,raw)); c+=atm*rim*(smoothstep(-.35,.45,raw)*1.25+.05);
          c+=vec3(1.,.38,.12)*rim*smoothstep(.22,.0,abs(raw-.02))*.35; gl_FragColor=vec4(c,1.); }`});n.globe=new At(new Hs(Yn,160,110),d),i.add(n.globe);let f=new At(new Hs(Yn*1.16,96,64),new we({side:Je,transparent:!0,depthWrite:!1,blending:an,uniforms:{sun:{value:h},R0:{value:Yn}},vertexShader:"varying vec3 vW; void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }",fragmentShader:"uniform vec3 sun; uniform float R0; varying vec3 vW; void main(){ vec3 D=normalize(vW-cameraPosition); float b=dot(-cameraPosition,D); vec3 P=cameraPosition+D*b; float r=length(P)/R0; float h=max(0.,r-1.)/.16; float a=exp(-h*7.5)*step(1.,r)+0.; float l=dot(normalize(P),sun); float k=smoothstep(-.45,.55,l); vec3 c=mix(vec3(.09,.25,.95),vec3(.40,.66,1.),k); c=mix(c,vec3(1.,.45,.2),smoothstep(.25,0.,abs(l+.02))*.35); gl_FragColor=vec4(c*a*(k*1.35+.05),1.); }"}));i.add(f);let v=Rn(5),y=5200,g=new Float32Array(y*3),m=new Float32Array(y*3),S=new Float32Array(y);for(let _=0;_<y;_++){let R=v()*2-1,C=v()*6.2832,D=Math.sqrt(1-R*R);g.set([D*Math.cos(C)*180,R*180,D*Math.sin(C)*180],_*3);let F=Math.pow(v(),5)*1.6+.1,T=v();m.set([F*(T<.3?1.1:.9),F*.95,F*(T<.3?.8:1.15)],_*3),S[_]=1.3+Math.pow(v(),8)*3.2}let E=new Ae;E.setAttribute("position",new Ue(g,3)),E.setAttribute("color",new Ue(m,3)),E.setAttribute("sz",new Ue(S,1)),i.add(new Dr(E,new we({transparent:!0,depthWrite:!1,blending:an,uniforms:{k:{value:e.pr}},vertexShader:"attribute float sz; attribute vec3 color; uniform float k; varying vec3 c; void main(){ c=color; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); gl_PointSize=sz*k*1.5; }",fragmentShader:"varying vec3 c; void main(){ float d=length(gl_PointCoord-.5); gl_FragColor=vec4(c*smoothstep(.5,.0,d),1.); }"}))),n.pts={},(t.points||[]).forEach(_=>{n.pts[_.id]={..._,dir:ir(_.lat,_.lon)}}),n.dots=[];for(let _ of e.acts.filter(R=>R.act==="dots"))n.addDots(_,typeof _.set=="string"?e.data[_.set]||t[_.set]||[]:_.set);return n.arcs=e.acts.filter(_=>_.act==="arc").map(_=>n.addArc(_)),n.pins=e.acts.filter(_=>_.act==="pin").map(_=>n.addPin(_)),n}addDots(t,e){if(!e.length)return;let n=e.length,i=new jr,r=new xe(1,1);i.index=r.index,i.attributes.position=r.attributes.position,i.attributes.uv=r.attributes.uv;let o=new Float32Array(n*3),a=new Float32Array(n),l=new Float32Array(n),c=ir(...t.from||[20,0]),h=Rn(9);e.forEach((f,v)=>{let y=ir(f[0],f[1]);o.set(y.toArray(),v*3),a[v]=Math.acos(Fe((y.dot(c)+1)/2)*2-1)/Math.PI+h()*.1,l[v]=Math.pow(f[2]||1,.36)}),i.setAttribute("iP",new Mi(o,3)),i.setAttribute("iD",new Mi(a,1)),i.setAttribute("iS",new Mi(l,1)),i.instanceCount=n;let u={t:{value:0},c:{value:new Bt(t.color||"#ffc36b")},sz:{value:(t.size||1)*.036},R:{value:Yn*1.006},o:{value:1}},d=new At(i,new we({uniforms:u,transparent:!0,depthWrite:!1,blending:an,vertexShader:"attribute vec3 iP; attribute float iD,iS; uniform float t,sz,R; varying vec2 q; varying float k; void main(){ q=uv-.5; float a=clamp((t-iD)*5.5,0.,1.); k=a; float pop=1.+1.6*(1.-a)*a*4.*.6; vec3 N=normalize(iP), T=normalize(cross(vec3(0.,1.,0.),N)), B=cross(N,T); vec3 w=N*R+(T*position.x+B*position.y)*sz*iS*4.2*pop*step(.001,a); gl_Position=projectionMatrix*viewMatrix*vec4(w,1.); }",fragmentShader:"uniform vec3 c; uniform float o; varying vec2 q; varying float k; void main(){ float d=length(q)*2.; float core=smoothstep(.27,.17,d), gl=pow(max(0.,1.-d),2.6)*.62; gl_FragColor=vec4((vec3(1.,.94,.84)*core*2.0+c*gl*.9)*k*o,1.); }"}));d.frustumCulled=!1,this.scene.add(d),this.dots.push({a:t,u})}addArc(t){let e=this.pts[t.from].dir,n=this.pts[t.to].dir,i=e.angleTo(n),r=120,o=[],a=Math.min(.42,.1+i*.2)*(t.height??1);for(let d=0;d<=r;d++){let f=d/r,v=Math.sin(i)<1e-4?e.clone():e.clone().multiplyScalar(Math.sin((1-f)*i)/Math.sin(i)).addScaledVector(n,Math.sin(f*i)/Math.sin(i));o.push(v.normalize().multiplyScalar(Yn*(1.004+a*Math.sin(Math.PI*f))))}let l=new Ei(o),c={h:{value:0},f:{value:1},c:{value:new Bt(t.color||this.api.accent)}},h=new At(new zi(l,140,.013*(t.width||1),6),new we({uniforms:c,transparent:!0,depthWrite:!1,blending:an,vertexShader:"varying float x; void main(){ x=uv.x; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",fragmentShader:"uniform float h,f; uniform vec3 c; varying float x; void main(){ if(x>h) discard; float hd=smoothstep(.10,0.,h-x)*step(h,.999); gl_FragColor=vec4((c*(1.15+.5*x)+vec3(1.)*hd*3.2)*f,1.); }"}));this.scene.add(h);let u=this.glow(.34,t.color||this.api.accent);return{a:t,u:c,cu:l,head:u,m:h}}glow(t,e){let n=new At(new xe(t,t),new we({transparent:!0,depthWrite:!1,blending:an,uniforms:{c:{value:new Bt(e)},k:{value:0}},vertexShader:"varying vec2 q; void main(){ q=uv-.5; vec4 p=modelViewMatrix*vec4(0.,0.,0.,1.); p.xy+=position.xy; gl_Position=projectionMatrix*p; }",fragmentShader:"uniform vec3 c; uniform float k; varying vec2 q; void main(){ float d=length(q)*2.; gl_FragColor=vec4((c*pow(max(0.,1.-d),2.4)*1.6+vec3(1.)*smoothstep(.2,.08,d)*2.)*k,1.); }"}));return this.scene.add(n),n}addPin(t){let e=this.pts[t.on],n=t.color||"#ffffff",i=new At(new xe(1,1),new we({transparent:!0,depthWrite:!1,side:on,blending:an,uniforms:{k:{value:0},c:{value:new Bt(n)}},vertexShader:"varying vec2 q; void main(){ q=uv-.5; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",fragmentShader:"uniform float k; uniform vec3 c; varying vec2 q; void main(){ float d=length(q)*2.; float w=.05, r=k*.92; float g=smoothstep(w,0.,abs(d-r))*(1.-k)*2.4; float dot_=smoothstep(.13,.09,d)*step(.0001,k)*2.6; gl_FragColor=vec4(c*(g+dot_),1.); }"}));return i.position.copy(e.dir).multiplyScalar(Yn*1.007),i.lookAt(e.dir.clone().multiplyScalar(Yn*2)),i.scale.setScalar(.62),this.scene.add(i),{a:t,ring:i}}shot(t){if(t=typeof t=="string"?{on:t}:t||{},t.fit){let c=se();t.fit.forEach(u=>c.add(this.pts[u].dir)),c.normalize();let h=0;t.fit.forEach(u=>h=Math.max(h,c.angleTo(this.pts[u].dir))),t={lat:Math.asin(c.y)*180/Math.PI+(t.tilt??0),lon:Math.atan2(-c.z,c.x)*180/Math.PI,dlat:0,alt:Math.max(.62,Math.sin(h)/Math.tan(.15)*.92+Math.cos(h)-1+(t.pad??.25)),...t}}let e=t.lat??18,n=t.lon??60;t.on&&this.pts[t.on]&&(e=this.pts[t.on].lat,n=this.pts[t.on].lon);let i=t.alt??2.1,r=ir(e,n),o=t.side??0,a=ir(e+(t.dlat??-8),n+(t.dlon??0)).multiplyScalar(Yn*(1+i)),l=t.look==="surface"?r.clone().multiplyScalar(Yn*(t.depth??.96)):se();return Cn(a,l,t.fov??30,{shift:t.shift??[o*.18,0],dolly:t.dolly??.05,az:t.az??.1,el:t.el??0,move:t.move??2.6,cut:t.cut})}anchor(t){let e=this.pts[t];return e?e.dir.clone().multiplyScalar(Yn*1.01):null}visible(t,e){let n=this.pts[t];if(!n)return!0;let i=n.dir.clone().multiplyScalar(Yn);return e.position.clone().sub(i).normalize().dot(n.dir)>.12}update(t){this.u.shift.value=-t*35e-5;for(let e of this.dots)e.u.t.value=Zt(t,e.a.t,e.a.dur||3.2,n=>Fe(n))*1.35,e.u.o.value=e.a.until?1-Zt(t,e.a.until,.8):1;for(let e of this.arcs){let n=Zt(t,e.a.t,e.a.dur||1.5,Oe);e.u.h.value=n,e.u.f.value=e.a.hold===!1?1-Zt(t,e.a.t+(e.a.dur||1.5)+.6,.9):1,e.m.visible=n>0&&e.u.f.value>0,e.head.visible=n>0&&n<1,e.head.material.uniforms.k.value=Math.min(1,n*8,(1-n)*8),e.head.visible&&e.head.position.copy(e.cu.getPointAt(n))}for(let e of this.pins)e.ring.material.uniforms.k.value=Math.max(0,Math.min(.9999,Zt(t,e.a.t,1.5,Ce)))}look(){return{bloom:.75,threshold:.85,exposure:this.d.exposure??1,vignette:.55,sat:1.1,contrast:1.06,grain:.022}}};var go=new B;function In(s,t,e,n,i,r){let o=2*Math.PI*i/4,a=Math.max(r-2*i,0),l=Math.PI/4;go.copy(t),go[n]=0,go.normalize();let c=.5*o/(o+a),h=1-go.angleTo(s)/l;return Math.sign(go[e])===1?h*c:a/(o+a)+c+c*(1-h)}var Qe=class s extends Re{constructor(t=1,e=1,n=1,i=2,r=.1){let o=i*2+1;if(r=Math.min(t/2,e/2,n/2,r),super(1,1,1,o,o,o),this.type="RoundedBoxGeometry",this.parameters={width:t,height:e,depth:n,segments:i,radius:r},o===1)return;let a=this.toNonIndexed();this.index=null,this.attributes.position=a.attributes.position,this.attributes.normal=a.attributes.normal,this.attributes.uv=a.attributes.uv;let l=new B,c=new B,h=new B(t,e,n).divideScalar(2).subScalar(r),u=this.attributes.position.array,d=this.attributes.normal.array,f=this.attributes.uv.array,v=u.length/6,y=new B,g=.5/o;for(let m=0,S=0;m<u.length;m+=3,S+=2)switch(l.fromArray(u,m),c.copy(l),c.x-=Math.sign(c.x)*g,c.y-=Math.sign(c.y)*g,c.z-=Math.sign(c.z)*g,c.normalize(),u[m+0]=h.x*Math.sign(l.x)+c.x*r,u[m+1]=h.y*Math.sign(l.y)+c.y*r,u[m+2]=h.z*Math.sign(l.z)+c.z*r,d[m+0]=c.x,d[m+1]=c.y,d[m+2]=c.z,Math.floor(m/v)){case 0:y.set(1,0,0),f[S+0]=In(y,c,"z","y",r,n),f[S+1]=1-In(y,c,"y","z",r,e);break;case 1:y.set(-1,0,0),f[S+0]=1-In(y,c,"z","y",r,n),f[S+1]=1-In(y,c,"y","z",r,e);break;case 2:y.set(0,1,0),f[S+0]=1-In(y,c,"x","z",r,t),f[S+1]=In(y,c,"z","x",r,n);break;case 3:y.set(0,-1,0),f[S+0]=1-In(y,c,"x","z",r,t),f[S+1]=1-In(y,c,"z","x",r,n);break;case 4:y.set(0,0,1),f[S+0]=1-In(y,c,"x","y",r,t),f[S+1]=1-In(y,c,"y","x",r,e);break;case 5:y.set(0,0,-1),f[S+0]=In(y,c,"x","y",r,t),f[S+1]=1-In(y,c,"y","x",r,e);break}}static fromJSON(t){return new s(t.width,t.height,t.depth,t.segments,t.radius)}};var hn=.92,ii=.64,si=2.12,vo=null;function Pv(){if(vo)return vo;vo=[];for(let s=0;s<4;s++){let i=Rn(40+s*7),[r,o]=qe(768,2688),[a,l]=qe(768,2688),[c,h]=qe(768,2688);o.fillStyle="#07080b",o.fillRect(0,0,768,2688),l.fillStyle="#000",l.fillRect(0,0,768,2688),h.fillStyle="#000",h.fillRect(0,0,768,2688);let u=(m,S,E,_,R,C)=>{l.fillStyle=R,l.fillRect(m,S,E,_),o.fillStyle=R,o.fillRect(m,S,E,_);let D=C?40+Math.floor(i()*215):0;h.fillStyle=`rgb(${D},${D},${D})`,h.fillRect(m-3,S-3,E+6,_+6)},d=0,f=["#46ff9c","#58b6ff","#58b6ff","#ffb54a"];for(;d<42;){let m=d*64,S=i(),E=S<.3?1:S<.72?2:S<.84?1:S<.92?4:1;d+E>42&&(E=1);let _=E*64-5,R=S<.3?"one":S<.72?"disk":S<.84?"switch":S<.92?"blade":"blank",C=o.createLinearGradient(0,m,0,m+_);C.addColorStop(0,"#5a616e"),C.addColorStop(.06,"#393f4a"),C.addColorStop(.9,"#2b3038"),C.addColorStop(1,"#101216"),o.fillStyle=C,cn(o,12,m+2,744,_,5),o.fill(),o.fillStyle="#3a404b",o.fillRect(14,m+8,30,_-12),o.fillRect(724,m+8,30,_-12),o.fillStyle="#0a0b0e";for(let D of[29,739])o.beginPath(),o.arc(D,m+18,5,0,7),o.arc(D,m+_-10,5,0,7),o.fill();if(R==="one"){o.fillStyle="#06070a";for(let D=60;D<558;D+=11)for(let F=0;F<4;F++)o.beginPath(),o.arc(D+F%2*5.5,m+16+F*10.5,3.7,0,7),o.fill();o.fillStyle="#242932",cn(o,572,m+12,140,_-22,4),o.fill();for(let D=0;D<5;D++)i()<.8&&u(584+D*22,m+_/2-5,11,8,f[Math.floor(i()*4)],i()<.8);u(694,m+_/2-6,10,10,"#39a7ff",!1)}if(R==="disk")for(let T=0;T<12;T++){let b=58+T*54,N=o.createLinearGradient(b,0,b+54,0);N.addColorStop(0,"#565e6b"),N.addColorStop(.5,"#363c46"),N.addColorStop(1,"#1a1d23"),o.fillStyle=N,cn(o,b+2,m+10,50,_-18,4),o.fill(),o.fillStyle="#050608";for(let k=0;k<7;k++)cn(o,b+10,m+24+k*9,34,4.6,2),o.fill();o.fillStyle="#4a515e",o.fillRect(b+8,m+_-34,38,5),i()<.93&&u(b+54/2-5,m+_-22,10,7,i()<.52?"#46ff9c":i()<.86?"#5cb8ff":"#ffb54a",i()<.75)}if(R==="switch"){o.fillStyle="#3b424e",o.fillRect(52,m+6,664,_-10);for(let D=0;D<24;D++)for(let F=0;F<2;F++){let T=62+D*24.2+Math.floor(D/6)*8,b=m+13+F*23;o.fillStyle="#020203",o.fillRect(T,b,18,16),o.fillStyle="#8b7a3a",o.fillRect(T+3,b+(F?1:12),12,2.4),i()<.72&&u(T+3,b+(F?17:-5),5,4,"#3dff91",i()<.9),i()<.3&&u(T+11,b+(F?17:-5),5,4,"#ffb02e",!0)}}if(R==="blade")for(let T=0;T<8;T++){let b=56+T*81.5;o.fillStyle="#3a404b",cn(o,b+2,m+10,81.5-5,_-18,6),o.fill(),o.fillStyle="#050608";for(let N=0;N<17;N++)for(let k=0;k<5;k++)o.beginPath(),o.arc(b+14+k*11.5+N%2*5,m+26+N*10,3.6,0,7),o.fill();o.fillStyle="#59616f",cn(o,b+14,m+_-56,81.5-30,9,4),o.fill();for(let N=0;N<3;N++)u(b+16+N*17,m+_-30,9,9,N===2?"#46ff9c":"#5cb8ff",i()<.7)}R==="blank"&&(o.fillStyle="#2a2f37",o.fillRect(52,m+6,664,_-10)),d+=E}let v=Ke(r),y=Ke(a),g=Ke(c,!1);[v,y,g].forEach(m=>{m.anisotropy=12}),vo.push({map:v,em:y,bl:g})}return vo}var Dv=(s,t,e="")=>(s.onBeforeCompile=n=>{n.uniforms.uT=t,n.uniforms.uBl={value:s.userData.bl},n.fragmentShader=n.fragmentShader.replace("#include <common>",`#include <common>
uniform float uT; uniform sampler2D uBl; float hs(float n){ return fract(sin(n)*43758.5453); }`).replace("#include <emissivemap_fragment>",`#include <emissivemap_fragment>
 float bk=texture2D(uBl,vEmissiveMapUv).r; if(bk>.02){ float id=floor(bk*255.+.5); float st=floor(uT*(2.2+4.*hs(id))+id*.37); totalEmissiveRadiance*=mix(.10,1.,step(.36,hs(st*1.37+id))); }${e}`)},s.customProgramCacheKey=()=>"blink"+e.length,s),xo=class s{static async create(t,e){let n=new s;n.d=t,n.api=e;let i=n.scene=new rn,r=new Bt(t.tint||"#0a1220");i.background=r.clone().multiplyScalar(.42),i.fog=new Cr(new Bt("#0b1524"),.075);let o=await e.env("warehouse");i.environment=o.map,i.environmentIntensity=t.ambient??.62,n.T={value:0},n.N=t.length||22;let a=Pv(),l=Rn(3),c=new Ye,h=new he({color:987413,metalness:.85,roughness:.42,roughnessMap:qn()}),u=new he({color:5660009,metalness:.95,roughness:.35}),d=a.map(ht=>{let Ft=new he({map:ht.map,emissiveMap:ht.em,emissive:16777215,emissiveIntensity:3.1,metalness:.55,roughness:.46,bumpMap:ht.map,bumpScale:1.6});return Ft.userData.bl=ht.bl,Dv(Ft,n.T)}),f=new Qe(.05,si,.05,2,.008),v=new Qe(1.02,.07,ii-.02,2,.012),y=new Re(1,si-.06,ii-.03),g=new xe(.54,si-.14),m=n.N*2,S=new zn(y,new he({color:658190,metalness:.6,roughness:.6}),m),E=new zn(f,h,m*2),_=new zn(v,h,m*2),R=new ge,C=0,D=0,F=0;n.racks={},n.slots=[];for(let ht of[-1,1])for(let Ft=0;Ft<n.N;Ft++){let zt=-Ft*ii;R.makeTranslation(ht*(hn+.53),si/2,zt),S.setMatrixAt(C++,R);for(let nt of[-1,1])R.makeTranslation(ht*hn,si/2,zt+nt*(ii/2-.032)),E.setMatrixAt(D++,R);R.makeTranslation(ht*(hn+.5),si+.01,zt),_.setMatrixAt(F++,R),R.makeTranslation(ht*(hn+.5),.035,zt),_.setMatrixAt(F++,R);let V=new At(g,d[Math.floor(l()*4)]);V.position.set(ht*(hn+.016),si/2,zt),V.rotation.y=-ht*Math.PI/2,V.receiveShadow=!0,c.add(V),n.slots.push({side:ht,q:Ft,z:zt})}S.castShadow=E.castShadow=!0,c.add(S,E,_);let T=n.N*ii+3,b=-n.N*ii/2+1,N=new he({color:7041664,metalness:.9,roughness:.45});for(let ht of[-.62,.62]){for(let V of[-.15,.15]){let nt=new At(new Re(.02,.07,T),N);nt.position.set(ht+V,2.46,b),c.add(nt)}let Ft=new zn(new Re(.3,.014,.02),N,60);for(let V=0;V<60;V++)R.makeTranslation(ht,2.43,1.6-V*.22),Ft.setMatrixAt(V,R);c.add(Ft);let zt=ht<0?["#1c4fae","#1c4fae","#17408c","#2563c9"]:["#c99a1c","#b98712","#d8a927","#8a8f98"];for(let V=0;V<16;V++){let nt=[],bt=ht+(l()-.5)*.24,Ut=2.455+l()*.055;for(let jt=2;jt>-T;jt-=.9)nt.push(se(bt+(l()-.5)*.03,Ut+(l()-.5)*.014,jt));let Nt=new At(new zi(new Ei(nt),70,.0095+l()*.004,6),new he({color:zt[V%4],roughness:.5}));c.add(Nt)}}let k=new Xe({color:new Bt(5.2,6.1,7.2)}),Y=new zn(new Re(.1,.025,1.15),k,9);for(let ht=0;ht<9;ht++)R.makeTranslation(0,2.86,1-ht*1.6),Y.setMatrixAt(ht,R);c.add(Y);let $=new At(new xe(5,T+4),new he({color:790035,roughness:.9}));$.rotation.x=Math.PI/2,$.position.set(0,2.9,b),c.add($);let Q=new At(new xe(4,3),new he({color:658707,roughness:.7}));Q.position.set(0,1.5,-n.N*ii-.1),c.add(Q);{let ht=-n.N*ii-.05,Ft=new he({color:9213347,metalness:.9,roughness:.35}),zt=new he({color:2109514,metalness:.4,roughness:.12,emissive:1716042,emissiveIntensity:.7});for(let bt of[-.44,.44]){let Ut=new At(new xe(.8,2.05),zt);Ut.position.set(bt,1.05,ht),c.add(Ut)}for(let bt of[-.88,0,.88]){let Ut=new At(new Re(.05,2.15,.05),Ft);Ut.position.set(bt,1.07,ht+.02),c.add(Ut)}let V=new At(new Re(1.81,.06,.05),Ft);V.position.set(0,2.14,ht+.02),c.add(V);let nt=new At(new Re(.34,.12,.03),new Xe({color:new Bt(.3,2.6,1.1)}));nt.position.set(0,2.36,ht+.04),c.add(nt)}i.add(c);let Z=c.clone(!0);Z.scale.y=-1,Z.traverse(ht=>{ht.castShadow=!1}),i.add(Z);let[st,W]=qe(1024,1024);W.fillStyle="#2a2f38",W.fillRect(0,0,1024,1024);let dt=Rn(8);for(let ht=0;ht<5200;ht++){let Ft=34+dt()*26;W.fillStyle=`rgba(${Ft},${Ft+3},${Ft+9},.5)`,W.fillRect(dt()*1024,dt()*1024,2+dt()*3,2+dt()*3)}W.strokeStyle="#090b0e",W.lineWidth=7,W.strokeRect(0,0,1024,1024),W.strokeStyle="#4a515d",W.lineWidth=2,W.strokeRect(7,7,1010,1010);let _t=Ke(st);_t.wrapS=_t.wrapT=sn,_t.repeat.set(5/.6,(T+6)/.6),_t.anisotropy=12;let Dt=new he({map:_t,metalness:.25,roughness:.34,transparent:!0});Dt.onBeforeCompile=ht=>{ht.fragmentShader=ht.fragmentShader.replace("#include <opaque_fragment>",`float fz=pow(1.-max(dot(normalize(vViewPosition),normal),0.),3.); diffuseColor.a=mix(.93,.52,fz);
#include <opaque_fragment>`)};let kt=new At(new xe(5,T+6),Dt);kt.rotation.x=-Math.PI/2,kt.position.z=b,kt.receiveShadow=!0,i.add(kt);for(let ht=0;ht<4;ht++){let Ft=new pn(14412031,40,8,1.25,.95,1.6);Ft.position.set(0,2.8,.4-ht*3.4),Ft.target.position.set(0,0,.2-ht*3.4),ht===0&&(Ft.castShadow=!0,Ft.shadow.mapSize.set(1024,1024),Ft.shadow.bias=-6e-4,Ft.shadow.radius=5),i.add(Ft,Ft.target)}i.add(new Qr(10468328,1712432,.85));for(let[ht,Ft,zt]of[[-.5,-1.2,4],[.5,-4.4,4],[-.3,-8,4.5],[.2,-12,5]]){let V=new ns(12572927,zt,5,1.6);V.position.set(ht,1.9,Ft),i.add(V)}return(t.racks||[]).forEach((ht,Ft)=>{let zt=ht.side==="l"?-1:1,V=-(ht.slot??3+Ft*3)*ii,nt=new Bt(ht.color||e.accent),bt=[];for(let jt of[-1,1]){let fe=new At(new Re(.009,si-.1,.009),new Xe({color:0}));fe.position.set(zt*(hn-.031),si/2,V+jt*(ii/2-.03)),i.add(fe),bt.push(fe);let O=fe.clone();O.position.y*=-1,i.add(O),bt.push(O)}let Ut=new ns(nt,0,2.6,1.6);Ut.position.set(zt*(hn-.42),1.25,V),i.add(Ut);let Nt=n.plate(ht.label||ht.id,nt);Nt.position.set(zt*(hn-.036),si+.012,V),Nt.rotation.y=-zt*Math.PI/2,i.add(Nt),n.racks[ht.id]={...ht,side:zt,z:V,col:nt,bars:bt,pl:Ut,plate:Nt,on:e.when("light",ht.id)}}),n.packets=e.acts.filter(ht=>ht.act==="packet").map(ht=>n.addPacket(ht)),n}plate(t,e){let[n,i]=qe(1024,128);i.fillStyle="#05070c",cn(i,0,0,1024,128,20),i.fill(),i.font="700 74px Inter",i.fillStyle="#eaf2ff",i.textAlign="center",i.textBaseline="middle";let r=74;for(;i.measureText(t).width>940&&r>24;)r-=2,i.font=`700 ${r}px Inter`;i.fillText(t,512,68);let o=Ke(n);return new At(new xe(.56,.07),new Xe({map:o,color:new Bt(.5,.5,.5)}))}addPacket(t){let e=this.racks[t.from],n=this.racks[t.to],i=new Bt(t.color||(t.kind==="answer"?"#4dffa6":"#6db8ff")),r=[se(e.side*(hn-.05),1.35,e.z),se(e.side*(hn-.1),2.05,e.z),se(e.side*.6,2.36,He(e.z,n.z,.1)),se(He(e.side,n.side,.5)*.58,2.38,He(e.z,n.z,.5)),se(n.side*.6,2.36,He(e.z,n.z,.9)),se(n.side*(hn-.1),2.05,n.z),se(n.side*(hn-.05),1.35,n.z)],o=new Ei(r,!1,"centripetal"),a={h:{value:0},c:{value:i},f:{value:1}},l=new At(new zi(o,200,.0048,8),new we({transparent:!0,depthWrite:!1,blending:an,uniforms:a,vertexShader:"varying float x; void main(){ x=uv.x; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",fragmentShader:"uniform float h,f; uniform vec3 c; varying float x; void main(){ float d=h-x; if(d<0.) discard; float a=exp(-d*5.5); gl_FragColor=vec4((c*(a*1.9+.10)+vec3(1.)*smoothstep(.018,0.,d)*1.6)*f,1.); }"}));this.scene.add(l);let c=new ns(i,0,2,1.6);this.scene.add(c);let h=new At(new xe(.2,.2),new we({transparent:!0,depthWrite:!1,blending:an,uniforms:{c:{value:i}},vertexShader:"varying vec2 q; void main(){ q=uv-.5; vec4 p=modelViewMatrix*vec4(0.,0.,0.,1.); p.xy+=position.xy; gl_Position=projectionMatrix*p; }",fragmentShader:"uniform vec3 c; varying vec2 q; void main(){ float d=length(q)*2.; gl_FragColor=vec4(c*pow(max(0.,1.-d),2.6)*1.5+vec3(1.)*smoothstep(.16,.05,d)*1.6,1.); }"}));return this.scene.add(h),{a:t,cu:o,u:a,m:l,l:c,hd:h}}shot(t){if(t=typeof t=="string"?{on:t}:t||{},t.on&&this.racks[t.on]){let n=this.racks[t.on],i=(t.angle??38)*Math.PI/180,r=t.dist??2.15,o=se(n.side*(hn-.02),t.y??1.42,n.z-.04),a=se(n.side*hn-n.side*Math.cos(i)*Math.min(r,1.72),t.h??1.56,n.z+Math.sin(i)*r);return Cn(a,o,t.fov??40,{shift:t.shift??[0,0],dolly:t.dolly??.1,az:t.az??-.05*n.side,move:t.move??2.4,cut:t.cut,aperture:t.aperture??1.5})}let e=t.z??1.6;return Cn(se(t.x??.05,t.h??1.5,e),se(t.lx??0,t.y??1.36,e-4),t.fov??46,{shift:t.shift??[0,0],dolly:0,az:0,track:[0,0,-(t.walk??1.3)],move:t.move??2.4,cut:t.cut,focus:t.focus??4,aperture:t.aperture??.9})}anchor(t){let e=this.racks[t];return e?se(e.side*(hn-.04),1.72,e.z):null}update(t){this.T.value=t;for(let e in this.racks){let n=this.racks[e],i=n.on===void 0?0:Zt(t,n.on,.9,Oe);n.bars.forEach(r=>r.material.color.copy(n.col).multiplyScalar(2.7*i+.02)),n.pl.intensity=3.4*i,n.plate.material.color.setScalar(.35+1.5*i)}for(let e of this.packets){let n=e.a.dur||1.6,i=Zt(t,e.a.t,n,Oe),r=1-Zt(t,e.a.t+n+.15,.7);e.u.h.value=i,e.u.f.value=r,e.m.visible=i>0&&r>0,e.l.intensity=i>0&&i<1?1.6*Math.min(1,i*8,(1-i)*8):0,e.hd.visible=e.l.intensity>0,e.hd.visible&&(e.l.position.copy(e.cu.getPointAt(i)),e.hd.position.copy(e.l.position))}}look(){return{bloom:.62,threshold:1,exposure:this.d.exposure??1.25,vignette:.55,sat:1.04,contrast:1.06,grain:.024}}};var Lv=["qwertyuiop","asdfghjkl","zxcvbnm"],Ul=class{constructor(t,e,n){this.d=t,this.api=e,this.p=n,[this.c,this.g]=qe(n?1080:2048,n?2340:1280),this.t=Ke(this.c),this.t.anisotropy=12,this.key=null,this.typ=e.acts.find(i=>i.act==="type"),this.go=e.when("go")??(t.waiting?e.T0-9:void 0),this.ld=e.when("load")}update(t){let e=this.g,n=this.c.width,i=this.c.height,r=this.p,o=this.typ,a=o?o.text:this.d.url||"",l=o?Math.floor(Fe((t-o.t)/(o.dur||1.6))*a.length+1e-6):a.length,c=this.go??1e9,h=this.ld??1e9,u=o&&t<Math.min(c,h),d=Math.floor(t*1.8)%2,f=t>c?Math.min(.92,.92*(1-Math.exp(-(t-c)*.9))):0,v=Zt(t,h,.55,Ce),y=[l,u,d,f.toFixed(3),v.toFixed(2),t>o?.t-.4].join();if(y===this.key)return;this.key=y,e.fillStyle="#f6f7fb",e.fillRect(0,0,n,i);let g=r?1:.62,m=r?128:0;if(r){e.fillStyle="#10131a",e.font="700 44px Inter",e.textBaseline="middle",e.textAlign="left",e.fillText("9:41",96,74),e.fillRect(n-176,60,62,30),e.fillStyle="#f6f7fb",e.fillRect(n-170,66,50,18),e.fillStyle="#10131a",e.fillRect(n-170,66,40,18);for(let k=0;k<4;k++)e.fillRect(n-262+k*17,88-k*8,11,6+k*8);e.beginPath(),e.fillStyle="#05060a",cn(e,n/2-150,42,300,66,33),e.fill()}let S=r?118:74,E=m+(r?26:20),_=r?40:210,R=r?n-80:n-420;e.fillStyle="#e3e6ee",cn(e,_,E,R,S,S/2),e.fill(),(u||t>(o?.t??1e9)-.4&&t<c)&&(e.strokeStyle="#2f7cf6",e.lineWidth=r?6:4,e.stroke()),e.textAlign="left",e.textBaseline="middle";let C=r?54:34;e.font=`500 ${C}px Inter`;let D=a.slice(0,l);e.fillStyle=D?"#10131a":"#8b93a5";let F=_+(r?104:66);e.fillText(D||"Search or type a web address",F,E+S/2+3),e.strokeStyle="#596175",e.lineWidth=r?6:4,e.beginPath(),e.arc(_+(r?54:36),E+S/2-(r?3:2),r?16:10,0,7),e.moveTo(_+(r?66:43),E+S/2+(r?9:6)),e.lineTo(_+(r?78:51),E+S/2+(r?21:13)),e.stroke(),(u&&d&&l>0||u&&l<a.length)&&(e.fillStyle="#2f7cf6",e.fillRect(F+e.measureText(D).width+6,E+S*.24,r?6:4,S*.52));let T=E+S+(r?30:22),b=i-T;f>0&&v<1&&(e.fillStyle="#d6dae4",e.fillRect(0,T-8,n,8),e.fillStyle="#2f7cf6",e.fillRect(0,T-8,n*f,8));let N=this.api.img&&this.api.img[this.d.page];if(v>0){if(e.save(),e.globalAlpha=v,e.beginPath(),e.rect(0,T,n,b),e.clip(),N){let k=N.width,Y=N.height,$=n*Y/k;e.drawImage(N,0,T,n,$)}else e.fillStyle="#fff",e.fillRect(0,T,n,b),e.fillStyle="#11151f",e.font=`800 ${r?92:78}px Inter`,e.fillText(this.d.title||"Welcome",r?60:120,T+150),e.fillStyle="#5a6375",e.font=`500 ${r?44:34}px Inter`,Sf(e,this.d.text||"The page you asked for.",n-(r?120:900)).forEach((k,Y)=>e.fillText(k,r?60:120,T+260+Y*(r?64:50)));e.restore()}else if(t>c){e.fillStyle="#e8ebf2";for(let k=0;k<7;k++)cn(e,r?60:160,T+90+k*(r?190:120),(n-(r?120:320))*(k%3===2?.6:1),r?120:70,20),e.fill()}if(r&&t<Math.min(c+.25,h)){let k=i-760,Y=1-Zt(t,c,.25);e.save(),e.translate(0,(1-Y)*760),e.fillStyle="#d3d7e0",e.fillRect(0,k,n,760);let $=u&&o&&t>o.t&&l<a.length?a[l-1]:null;Lv.forEach((Z,st)=>{let _t=(n-Z.length*106+14)/2;[...Z].forEach((Dt,kt)=>{let ht=_t+kt*106,Ft=k+46+st*158,zt=Dt===$;e.fillStyle=zt?"#2f7cf6":"#ffffff",e.shadowColor="rgba(0,0,0,.28)",e.shadowOffsetY=4,cn(e,ht,Ft,92,128,16),e.fill(),e.shadowColor="transparent",e.shadowOffsetY=0,e.fillStyle=zt?"#fff":"#12151d",e.font="500 56px Inter",e.textAlign="center",e.fillText(Dt,ht+92/2,Ft+66)})});let Q=k+46+474;e.textAlign="center";for(let[Z,st,W,dt,_t]of[[24,210,"123","#b3b9c7","#12151d"],[252,440,"space","#fff","#12151d"],[710,110,".",$==="."?"#2f7cf6":"#fff",$==="."?"#fff":"#12151d"],[838,218,"go","#2f7cf6","#fff"]])e.fillStyle=dt,cn(e,Z,Q,st,128,16),e.fill(),e.fillStyle=_t,e.font="500 48px Inter",e.fillText(W,Z+st/2,Q+66);e.textAlign="left",e.restore()}this.t.needsUpdate=!0}},sr=class{constructor(t,e){this.d=t,this.api=e,[this.c,this.g]=qe(2048,1280),this.t=Ke(this.c),this.t.anisotropy=12,this.key=null,this.fs=t.size||38,this.lh=Math.round(this.fs*1.5),this.ev=e.acts.filter(n=>n.act==="type"||n.act==="out"),this.marks=e.acts.filter(n=>n.act==="mark").map(n=>({...n,rx:n.find&&n.find.length>2&&n.find.startsWith("/")&&n.find.endsWith("/")?new RegExp(n.find.slice(1,-1)):null})),this.pos={}}hit(t,e){return e&&(t.rx?t.rx.test(e):e.includes(t.find))}update(t){let e=this.g,n=2048,i=1280,r=[],o=null;for(let f of this.ev){if(t<f.t)break;if(f.act==="type"){let v=Math.floor(Fe((t-f.t)/(f.dur||1.6))*f.text.length+1e-6);r.push({p:1,s:f.text.slice(0,v)}),o=r.length-1}else{let v=Math.min(f.lines.length,Math.floor((t-f.t)/(f.every||.11))+1);for(let y=0;y<v;y++)r.push({s:f.lines[y]});v===f.lines.length&&(r.push({p:1,s:""}),o=r.length-1)}}r.length||(r.push({p:1,s:""}),o=0);let a=this.marks.map(f=>Zt(t,f.t,.55,Oe).toFixed(2)+(t>(f.until??f.end)?"x":"")),l=r.length+"|"+(o!==null?r[o].s.length:0)+"|"+Math.floor(t*1.7)%2+a.join();if(l===this.key)return;this.key=l,e.fillStyle="#0b0f17",e.fillRect(0,0,n,i),e.fillStyle="#1a2130",e.fillRect(0,0,n,66),["#ff5f57","#febc2e","#28c840"].forEach((f,v)=>{e.fillStyle=f,e.beginPath(),e.arc(44+v*40,33,12,0,7),e.fill()}),e.fillStyle="#8fa0bd",e.font="500 26px Inter",e.textAlign="center",e.textBaseline="middle",e.fillText(this.d.title||"reddy@linux: ~",n/2,34),e.textAlign="left";let c=Math.floor((i-110)/this.lh),h=Math.max(0,r.length-c),u=f=>`${f?700:400} ${this.fs}px "JetBrains Mono"`,d=this.marks.filter(f=>t>=f.t&&t<=(f.until??f.end));this.pos={},r.slice(h).forEach((f,v)=>{let y=96+this.lh*(v+.5),g=44,m=d.find(S=>this.hit(S,f.s));if(m){let S=Zt(t,m.t,.55,Oe);e.fillStyle=m.good?"rgba(77,255,166,.20)":"rgba(255,195,107,.17)",e.fillRect(24,y-this.lh/2,(n-48)*S,this.lh),e.fillStyle=m.good?"#4dffa6":"#ffc36b",e.fillRect(24,y-this.lh/2,7,this.lh),this.pos[m.find]=[n*.5,y]}e.font=u(1),f.p&&(e.fillStyle="#4dffa6",e.fillText("reddy@linux",g,y),g+=e.measureText("reddy@linux").width,e.fillStyle="#8fa0bd",e.fillText(":",g,y),g+=e.measureText(":").width,e.fillStyle="#6db8ff",e.fillText("~",g,y),g+=e.measureText("~").width,e.fillStyle="#dfe8f7",e.fillText("$ ",g,y),g+=e.measureText("$ ").width),e.font=u(f.p||m),e.fillStyle=f.s.startsWith(";;")?"#7f90ad":m?m.good?"#c9ffe3":"#ffe9c4":"#dfe8f7",e.fillText(f.s,g,y),v+h===o&&Math.floor(t*1.7)%2===0&&(e.fillStyle="#dfe8f7",e.fillRect(g+e.measureText(f.s).width+3,y-this.fs*.56,this.fs*.56,this.fs*1.12))}),this.t.needsUpdate=!0}},_o=class{constructor(t,e){this.d=t,this.pg=e.assets.pages?.[t.page]||{};let n=e.img[t.page];[this.c,this.g]=qe(2560,1600);let i=this.g;i.fillStyle="#dfe3ea",i.fillRect(0,0,2560,1600),["#ff5f57","#febc2e","#28c840"].forEach((r,o)=>{i.fillStyle=r,i.beginPath(),i.arc(48+o*44,48,13,0,7),i.fill()}),i.fillStyle="#fff",cn(i,560,16,1440,64,32),i.fill(),i.fillStyle="#3c4556",i.font="500 32px Inter",i.textAlign="center",i.textBaseline="middle",i.fillText((t.show||this.pg.url||"").replace(/^https?:\/\//,"").replace(/\/$/,""),1280,50),this.top=96,n&&(this.k=2560/n.width,i.drawImage(n,0,this.top,2560,n.height*this.k)),this.t=Ke(this.c),this.t.anisotropy=16}rects(t){let e=(this.pg.marks||[])[t];return e?e.map(n=>[n[0]*2560/this.pg.w,this.top+n[1]*2560/this.pg.w,n[2]*2560/this.pg.w,n[3]*2560/this.pg.w]):[]}update(){}},Nl=class{constructor(t,e){let n=e.img[t.image];[this.c,this.g]=qe(2048,1280);let i=Math.max(2048/n.width,1280/n.height);this.g.drawImage(n,(2048-n.width*i)/2,(1280-n.height*i)/2,n.width*i,n.height*i),this.t=Ke(this.c)}update(){}};function Uv(s){let[t,e]=qe(2048,1024),n=Rn(21),i=s?[74,47,32]:[150,108,72];e.fillStyle=`rgb(${i})`,e.fillRect(0,0,2048,1024);for(let o=0;o<5;o++){let a=o*205,l=(n()-.5)*16;e.fillStyle=`rgba(${l>0?255:0},${l>0?220:0},${l>0?180:0},${Math.abs(l)/160})`,e.fillRect(0,a,2048,205);for(let c=0;c<150;c++){let h=a+n()*205,u=n()<.5;e.strokeStyle=u?`rgba(255,214,170,${.02+n()*.05})`:`rgba(12,6,3,${.05+n()*.14})`,e.lineWidth=.6+n()*2.2,e.beginPath(),e.moveTo(0,h);let d=.002+n()*.003,f=2+n()*9,v=n()*7;for(let y=0;y<=2048;y+=32)e.lineTo(y,h+Math.sin(y*d+v)*f+Math.sin(y*d*3.1+v)*f*.3);e.stroke()}e.fillStyle="rgba(0,0,0,.45)",e.fillRect(0,a,2048,2.5)}let r=Ke(t);return r.wrapS=r.wrapT=sn,r.anisotropy=12,r}var yo=class s{static async create(t,e){let n=new s;n.d=t,n.api=e,n.kind=t.device||"laptop";let i=n.scene=new rn,r=(t.time||"evening")!=="day",o=await e.env(t.room||(r?"lobby":"apartment"));i.environment=o.map,i.environmentIntensity=t.ambient??(r?.42:.8),i.background=o.sky,i.backgroundBlurriness=t.blur??.2,i.backgroundIntensity=t.bg??(r?.34:.7),i.backgroundRotation.y=i.environmentRotation.y=t.turn??2.2,e.img=await ph(e,t);let a=Uv(t.wood!=="light"),l=await Xn("assets/normals/wood.webp",!1);l.wrapS=l.wrapT=sn,l.repeat.set(3,3),a.repeat.set(1.3,1.3);let c=new At(new xe(26,16),new _n({map:a,normalMap:l,normalScale:new pt(.05,.05),roughness:.58,roughnessMap:qn(),metalness:0,clearcoat:.12,clearcoatRoughness:.45}));c.rotation.x=-Math.PI/2,c.receiveShadow=!0,i.add(c);let h=new pn(r?16767406:16773856,r?95:150,26,.62,.85,1.7);h.position.set(-5.2,6.4,3.6),h.target.position.set(0,.4,0),h.castShadow=!0,h.shadow.mapSize.set(2048,2048),h.shadow.bias=-4e-4,h.shadow.radius=7,h.shadow.camera.near=2,h.shadow.camera.far=18,i.add(h,h.target);let u=new pn(10273791,r?9:6,20,.8,1,1.7);return u.position.set(5,3.6,-4.2),u.target.position.set(0,.8,0),i.add(u,u.target),n.scr=n.kind==="paper"?{update(){}}:t.terminal?new sr(t.terminal===!0?t:t.terminal,e):t.page&&!t.url?new _o(t,e):t.image?new Nl(t,e):new Ul(t,e,n.kind==="phone"),n.dev=new Ye,i.add(n.dev),await n[n.kind](i,r),n.kind!=="paper"&&n.props(i),n.scr instanceof _o&&n.marks(),n.night=r,n}screenMat(){let t=this.d.glow??(this.scr instanceof sr?.95:1.22);return new Xe({map:this.scr.t,color:new Bt(t,t,t)})}sheen(t,e,n){let i=new At(ni(t,e,n,12),new we({transparent:!0,depthWrite:!1,blending:an,vertexShader:"varying vec2 q; varying vec3 n,e; void main(){ q=uv; vec4 p=modelViewMatrix*vec4(position,1.); e=-p.xyz; n=normalMatrix*normal; gl_Position=projectionMatrix*p; }",fragmentShader:"varying vec2 q; varying vec3 n,e; void main(){ float f=pow(1.-abs(dot(normalize(n),normalize(e))),2.4); float d=q.x*.72+q.y; float b=smoothstep(1.02,1.2,d)*smoothstep(1.52,1.32,d)+.5*smoothstep(.72,.8,d)*smoothstep(.94,.88,d); gl_FragColor=vec4(vec3(.82,.9,1.)*b*(.010+f*.24),1.); }"}));i.position.copy(this.surf.position),i.position.z+=.0016,this.surf.parent.add(i)}place(t,e){this.SW=t,this.SH=e,this.surf.updateWorldMatrix(!0,!1),this.o=se(0,0,0).applyMatrix4(this.surf.matrixWorld),this.nx=se(1,0,0).transformDirection(this.surf.matrixWorld),this.ny=se(0,1,0).transformDirection(this.surf.matrixWorld),this.nz=se(0,0,1).transformDirection(this.surf.matrixWorld)}pt(t,e,n=0){return this.o.clone().addScaledVector(this.nx,(t-.5)*this.SW).addScaledVector(this.ny,(.5-e)*this.SH).addScaledVector(this.nz,n)}phone(t){let o=this.dev,a=new he({color:9146264,metalness:1,roughness:.24,roughnessMap:qn()}),l=new At(nr(1.5,3.15,.165,.235,.034,16),a);l.castShadow=l.receiveShadow=!0,o.add(l);let c=new At(ni(1.5-.035,3.15-.035,.235-.018,16),new _n({color:131587,roughness:.1,clearcoat:.6,clearcoatRoughness:.05,envMapIntensity:.5}));c.position.z=.165/2+.0012,o.add(c),this.surf=new At(ni(1.5-.11,3.15-.11,.235-.05,16),this.screenMat()),this.surf.position.z=.165/2+.003,o.add(this.surf),this.sheen(1.5-.11,3.15-.11,.235-.05);for(let[d,f,v]of[[1.5/2,.55,.34],[-1.5/2,.72,.2],[-1.5/2,.42,.2]]){let y=new At(new Qe(.03,v,.07,2,.012),a);y.position.set(d,f,0),o.add(y)}let h=new At(new Qe(1,.14,.92,4,.05),new he({color:2303533,metalness:.7,roughness:.4}));h.position.set(0,.07,-.12),h.castShadow=h.receiveShadow=!0,t.add(h),o.position.set(0,3.15/2*Math.cos(.16)+.13,-.05),o.rotation.x=-.16,o.updateWorldMatrix(!0,!0),this.place(1.5-.11,3.15-.11);let u=new pn(13623551,6,6,1,1,1.6);u.position.set(0,1.9,.3),u.target.position.set(0,0,2.2),t.add(u,u.target),this.fit=3.15}laptop(t){let i=this.dev,r=new he({color:7172732,metalness:.95,roughness:.36,roughnessMap:qn()}),o=new At(nr(5.2,3.55,.13,.16,.03,12),r);o.rotation.x=-Math.PI/2,o.position.y=.085,o.castShadow=o.receiveShadow=!0,i.add(o);let a=new At(ni(4.62,1.72,.07),new he({color:723983,roughness:.8}));a.rotation.x=-Math.PI/2,a.position.set(0,.1515,-.62),i.add(a);let l=[[14,.2],[14,.29],[14,.29],[13,.29],[12,.29],[9,.29]],c=new he({color:1382171,roughness:.62,roughnessMap:qn()}),[h,u]=qe(2048,762);u.clearRect(0,0,2048,762),u.fillStyle="#e6eeff",u.textAlign="center",u.textBaseline="middle";let d=["esc F1 F2 F3 F4 F5 F6 F7 F8 F9 F10 F11 F12 \u23FB","` 1 2 3 4 5 6 7 8 9 0 - = \u232B","tab Q W E R T Y U I O P [ ] \\","caps A S D F G H J K L ; ' \u23CE","\u21E7 Z X C V B N M , . / \u21E7","ctrl fn alt \u2318 _ \u2318 alt \u25C2 \u25B8"].map(R=>R.split(" ")),f=-1.44;l.forEach(([R,C],D)=>{let b=Array(R).fill(1);D===1&&(b[13]=1.5),D===2&&(b[0]=1.5),D===3&&(b[0]=1.75,b[12]=1.8),D===4&&(b[0]=2.3,b[11]=2.3),D===5&&(b=[1,1,1,1.25,5,1.25,1,1,1]);let N=b.reduce(($,Q)=>$+Q,0),k=(4.54-.042*(R-1))/N,Y=-4.54/2;b.forEach(($,Q)=>{let Z=k*$,st=new At(new Qe(Z,.045,C-.035,2,.014),c);st.position.set(Y+Z/2,.172,f+C/2),st.castShadow=!0,i.add(st);let W=d[D][Q];W&&W!=="_"&&(u.font=`500 ${W.length>1?22:34}px Inter`,u.fillText(W,(Y+Z/2+2.31)/4.62*2048,(f+C/2+1.48)/1.72*762)),Y+=Z+.042}),f+=C});let v=Ke(h),y=new At(new xe(4.62,1.72),new Xe({map:v,transparent:!0,color:new Bt(.9,1,1.25),depthWrite:!1}));y.rotation.x=-Math.PI/2,y.position.set(0,.1955,-.62),i.add(y);let g=new At(ni(1.75,1.05,.07),new _n({color:6120044,metalness:.7,roughness:.22}));g.rotation.x=-Math.PI/2,g.position.set(0,.152,1.02),i.add(g);let m=new Ye;m.position.set(0,.16,-3.55/2+.03),m.rotation.x=-.3;let S=new At(nr(5.2,3.5,.075,.16,.025,12),r);S.position.set(0,1.75,0),S.castShadow=!0,m.add(S);let E=new At(ni(5.2-.05,3.45,.14,12),new _n({color:197380,roughness:.2,clearcoat:.4,envMapIntensity:.35}));E.position.set(0,1.75,.039),m.add(E),this.surf=new At(ni(4.96,3.1,.045,6),this.screenMat()),this.surf.position.set(0,1.79,.041),m.add(this.surf),this.sheen(4.96,3.1,.045),i.add(m),i.updateWorldMatrix(!0,!0),this.place(4.96,3.1);let _=new pn(11127039,26,7,1,1,1.5);_.position.set(0,2.2,-.9),_.target.position.set(0,0,1.2),t.add(_,_.target),this.fit=3.1}async paper(t){let e=this.api.img[this.d.image],n=e.width/e.height,i=n>1?5.2/n*1.12:5.2,r=i*n,o=new Ne(e);o.colorSpace=De,o.anisotropy=16,o.needsUpdate=!0;let a=await Xn("assets/normals/paper.webp",!1),l=new xe(r,i,60,60),c=l.attributes.position;for(let g=0;g<c.count;g++){let m=c.getX(g)/r*2,S=c.getY(g)/i*2,E=Math.pow(Math.max(0,m),5)*Math.pow(Math.max(0,-S),3)*.34+Math.pow(Math.max(0,-m),6)*Math.pow(Math.max(0,S),4)*.22+Math.pow(Math.abs(m),8)*.035;c.setZ(g,E)}l.computeVertexNormals(),this.surf=new At(l,new he({map:o,roughness:.92,normalMap:a,normalScale:new pt(.22,.22),side:on,envMapIntensity:.7})),this.surf.rotation.set(-Math.PI/2,0,this.d.tilt??.05),this.surf.position.set(0,.012,0),this.surf.castShadow=this.surf.receiveShadow=!0,this.dev.add(this.surf),this.dev.updateWorldMatrix(!0,!0),this.place(r,i),this.fit=i*1.02,this.wide_=r;let h=new Ye,u=new At(new Si(.075,.075,3,6),new he({color:14263572,roughness:.42})),d=new At(new Bs(.075,.3,6),new he({color:15124896,roughness:.8})),f=new At(new Bs(.022,.09,8),new he({color:2303275,roughness:.5})),v=new At(new Si(.079,.079,.2,16),new he({color:13225170,metalness:1,roughness:.3})),y=new At(new Si(.075,.075,.18,16),new he({color:14256774,roughness:.85}));d.position.y=1.65,f.position.y=1.77,v.position.y=-1.58,y.position.y=-1.76,h.add(u,d,f,v,y),h.rotation.set(Math.PI/2,0,-.42),h.position.set(r/2+.75,.078,.5),h.traverse(g=>{g.castShadow=!0}),t.add(h)}monitor(t){let i=this.dev,r=new he({color:1776930,metalness:.75,roughness:.38,roughnessMap:qn()}),o=new At(nr(7.2+.12,4.5+.12,.16,.09,.025,8),r);o.position.y=4.5/2+1.05,o.castShadow=!0,i.add(o);let a=new At(ni(7.2+.08,4.5+.08,.07),new _n({color:131587,roughness:.18,clearcoat:1}));a.position.set(0,4.5/2+1.05,.082),i.add(a),this.surf=new At(ni(7.2,4.5,.03,4),this.screenMat()),this.surf.position.set(0,4.5/2+1.05,.085),i.add(this.surf),this.sheen(7.2,4.5,.03);let l=new At(new Qe(.7,1.6,.12,3,.04),r);l.position.set(0,.8,-.32),l.castShadow=!0,i.add(l);let c=new At(new Qe(2.5,.08,1.7,3,.035),r);c.position.set(0,.04,-.2),c.castShadow=c.receiveShadow=!0,i.add(c);let h=new At(nr(3.6,1.15,.1,.08,.02),new he({color:2764084,metalness:.5,roughness:.5}));h.rotation.x=-Math.PI/2+.05,h.position.set(-.3,.09,2.25),h.castShadow=!0,i.add(h);let u=new zn(new Qe(.2,.05,.19,2,.018),new he({color:1382171,roughness:.6}),70),d=new ge;for(let v=0;v<70;v++)d.makeTranslation(-.3-1.56+v%14*.24,.155+(Math.floor(v/14)-2)*0,2.25-.43+Math.floor(v/14)*.215),u.setMatrixAt(v,d);u.castShadow=!0,i.add(u),i.updateWorldMatrix(!0,!0),this.place(7.2,4.5);let f=new pn(14674431,40,11,1.1,1,1.5);f.position.set(0,3.2,.4),f.target.position.set(0,0,3.2),t.add(f,f.target),this.fit=4.5}props(t){let e=this.kind==="phone"?.62:1;if(this.d.props===!1)return;let n=this.kind==="monitor"?4.7:this.kind==="laptop"?3.7:1.95,i=this.kind==="phone"?-1.1:-.4,r=[[0,0],[.46,0],[.5,.05],[.5,1.08],[.47,1.12],[.44,1.08],[.43,.1],[0,.08]].map(v=>new pt(v[0]*e,v[1]*e)),o=new _n({color:14278114,roughness:.32,clearcoat:.6,clearcoatRoughness:.2,side:on}),a=new At(new Xr(r,48),o);a.position.set(n,0,i),a.castShadow=a.receiveShadow=!0;let l=new At(new Yr(.3*e,.065*e,12,28,Math.PI),o);l.position.set(n+.5*e,.58*e,i),l.rotation.z=-Math.PI/2,l.castShadow=!0;let c=new At(new Ur(.43*e,36),new _n({color:1838342,roughness:.12,clearcoat:1}));c.rotation.x=-Math.PI/2,c.position.set(n,.95*e,i),t.add(a,l,c);let h=new Ye,u=new At(new Qe(1.5*e,.13*e,2.1*e,3,.03),new he({color:1914199,roughness:.65})),d=new At(new Re(1.45*e,.085*e,2.05*e),new he({color:15722971,roughness:.9}));u.position.y=.065*e,d.position.set(.035*e,.065*e,0),h.add(u,d);let f=new At(new Si(.035*e,.035*e,1.5*e,16),new he({color:13159636,metalness:1,roughness:.25}));f.rotation.set(Math.PI/2,0,.35),f.position.set(-.1*e,.165*e,.1),h.add(f),h.position.set(-n*1.04,0,i+.5),h.rotation.y=.32,h.traverse(v=>{v.castShadow=v.receiveShadow=!0}),t.add(h)}marks(){this.hl=[];for(let t of this.api.acts.filter(e=>e.act==="mark")){let e=this.scr.rects(t.n??0),n=0;e.forEach(r=>{n+=r[2]});let i=0;e.forEach(r=>{let o=r[3]*.12,a=new At(new xe(1,1),new Xe({color:new Bt(1,.82,.22),transparent:!0,blending:to,premultipliedAlpha:!0,depthWrite:!1,toneMapped:!1}));a.visible=!1,this.scene.add(a),this.hl.push({a:t,m:a,r,pad:o,s0:i/n,s1:(i+r[2])/n}),i+=r[2]})}}anchor(t){let e=this.scr;if(e instanceof sr&&e.pos[t])return this.pt(e.pos[t][0]/2048,e.pos[t][1]/1280,.02);if(typeof t=="string"&&t.startsWith("mark")){let n=e.rects?.(+(t.slice(4)||0))?.[0];if(n)return this.pt((n[0]+n[2]/2)/2560,n[1]/1600,.02)}return t==="top"?this.pt(.5,0,.02):t==="bar"?this.pt(.5,this.kind==="phone"?.09:.05,.02):Array.isArray(t)?this.pt(t[0],t[1],.02):this.pt(.5,.5,.02)}shot(t){t=typeof t=="string"?{view:t}:t||{};let e=t.view||"device",n=this.kind==="phone",i=t.u??.5,r=t.v??.5,o=t.zoom??1;if(t.mark!==void 0&&this.scr.rects){let g=this.scr.rects(t.mark);if(g.length){let m=Math.min(...g.map(R=>R[0])),S=Math.max(...g.map(R=>R[0]+R[2])),E=Math.min(...g.map(R=>R[1])),_=Math.max(...g.map(R=>R[1]+R[3]));i=(m+S)/2/2560,r=(E+_)/2/1600,o=t.zoom??Math.min(3.4,2560*.62/Math.max(500,S-m))}}let a=t.fov??30,l=this.fit/2/Math.tan(a*Math.PI/360),c,h,u,d;if(this.kind==="paper"){let g={wide:[-20,-50,1.75],device:[-9,-34,1.24],screen:[0,-16,1.12/o]}[e]||[0,-16,1.12/o];c=this.pt(e==="screen"?i:.5,e==="screen"?r:.5),u=t.angle??g[0],d=t.up??g[1],h=Math.max(l,this.wide_/2/Math.tan(a*Math.PI/360)/(16/9))*g[2]}else e==="wide"?(c=this.pt(.5,n?.55:.62),h=l*(n?1.55:1.95),u=t.angle??-26,d=t.up??12):e==="screen"||t.mark!==void 0?(c=this.pt(i,r),h=l*(n?1.1:this.kind==="laptop"&&t.mark===void 0?1.3:1.16)/o,u=t.angle??(n?0:-5),d=t.up??1):(c=this.pt(.5,n?.5:.56),h=l*(n?1.22:1.42),u=t.angle??-17,d=t.up??8);t.dist&&(h*=t.dist),u*=Math.PI/180,d*=Math.PI/180;let f=this.nz.clone(),v=Math.asin(f.y)+d,y=se(Math.sin(u)*Math.cos(v),Math.sin(v),Math.cos(u)*Math.cos(v));return Cn(c.clone().addScaledVector(y,h),c,a,{shift:t.shift??(e==="screen"&&this.kind==="laptop"?[.03,-.03]:[0,0]),dolly:t.dolly??.06,az:t.az??(e==="screen"||t.mark!==void 0?.02:.07),el:t.el??0,move:t.move??2.3,cut:t.cut,aperture:t.aperture??(e==="screen"||t.mark!==void 0?.5:1.6)})}update(t){this.scr.update(t);for(let e of this.hl||[]){let n=Zt(t,e.a.t,e.a.dur||1.1,Oe),i=Math.max(0,Math.min(1,(n-e.s0)/(e.s1-e.s0)));if(e.m.visible=i>0,!e.m.visible)continue;let r=e.r[0]-e.pad,o=(e.r[2]+2*e.pad)*i,a=this.pt((r+o/2)/2560,(e.r[1]+e.r[3]/2)/1600,.0035);e.m.position.copy(a),e.m.quaternion.copy(this.surf.getWorldQuaternion(new On)),e.m.scale.set(o/2560*this.SW,(e.r[3]+2*e.pad)/1600*this.SH,1)}}look(){return{bloom:.36,threshold:1.25,exposure:this.d.exposure??1.15,vignette:.6,sat:1.05,contrast:1.05,grain:.022,warm:this.night?.25:.1}}};async function ph(s,t){let e={},n=[t.page,t.image,...t.images||[]].filter(Boolean);for(let i of n){let r=s.assets.pages?.[i]||s.assets.photos?.[i];r&&(e[i]=await new Promise((o,a)=>{let l=new Image;l.onload=()=>o(l),l.onerror=()=>a(new Error("image "+r.src)),l.src=r.src}))}return e}var Mo=class s{static async create(t,e){let n=new s;n.d=t,n.api=e;let i=n.scene=new rn;i.background=new Bt(131846),e.img=await ph(e,t);let r=e.img[t.image],o=e.assets.photos[t.image];if(!r)throw new Error("photo missing: "+t.image);let a=new Ne(r);a.colorSpace=De,a.anisotropy=12,a.needsUpdate=!0;let l=r.width/r.height;n.H=10,n.W=n.H*l,n.rel=0;let c;if(o.depth&&t.depth!==!1){let h=await new Promise((S,E)=>{let _=new Image;_.onload=()=>S(_),_.onerror=E,_.src=o.depth}),u=420,d=Math.max(40,Math.round(u/l)),f=document.createElement("canvas");f.width=u+1,f.height=d+1;let v=f.getContext("2d",{willReadFrequently:!0});v.filter="blur(1.1px)",v.drawImage(h,0,0,u+1,d+1);let y=v.getImageData(0,0,u+1,d+1).data;c=new xe(1,1,u,d),n.rel=(t.relief??1)*3.4,n.dep=(S,E)=>y[(Math.round(Fe(E)*d)*(u+1)+Math.round(Fe(S)*u))*4]/255;let g=n.D0=n.H/2/Math.tan(17*Math.PI/180),m=c.attributes.position;for(let S=0;S<m.count;S++){let E=m.getX(S)+.5,_=.5-m.getY(S),R=(n.dep(E,_)-.5)*n.rel,C=(g-R)/g;m.setXYZ(S,(E-.5)*n.W*C,(.5-_)*n.H*C,R)}}else n.D0=n.H/2/Math.tan(17*Math.PI/180),n.dep=()=>.5,c=new xe(n.W,n.H);return n.mesh=new At(c,new Xe({map:a})),i.add(n.mesh),n.asp=l,n}at(t,e){let n=this.rel?(this.dep(t,e)-.5)*this.rel:0,i=(this.D0-n)/this.D0;return se((t-.5)*this.W*i,(.5-e)*this.H*i,n)}anchor(t){if(Array.isArray(t))return this.at(t[0],t[1]);let e=(this.d.spots||{})[t];return e?this.at(e[0],e[1]):this.at(.5,.5)}shot(t){t=typeof t=="string"?{}:t||{};let e=Math.max(1,16/9/this.asp),n=Math.max(1.1,t.zoom??1.12)*e,i=this.D0/n,r=this.H/n*(16/9)/2,o=this.H/n/2,a=(f,v,y)=>Math.max(-Math.max(0,v-y),Math.min(Math.max(0,v-y),f)),l=t.slide??.5,c=.985,h=a(((t.u??.5)-.5)*this.W,this.W/2*c,r+Math.abs(l)/2),u=a((.5-(t.v??.5))*this.H,this.H/2*c,o),d=se(h-l/2,u,0);return Cn(se(h-l/2-l*(t.parallax??.55),u,i),d,34,{dolly:t.push??.055,az:0,track:[l,0,0],move:t.move??2.6,cut:t.cut,focus:t.near!==void 0?i-(t.near-.5)*this.rel:void 0,aperture:this.rel?t.aperture??0:0,shift:t.shift??[0,0]})}update(){}look(){return{bloom:.18,threshold:1.1,exposure:this.d.exposure??1,vignette:.5,sat:this.d.sat??1.02,contrast:1.03,grain:.02,flat:1}}};var ri=1,Fl=.1,Tf=.05,Af=s=>1-.27/s;function Nv(s){let n=new Re(s,.62,ri,26,10,22),i=n.attributes.position,r=se(),o=se();for(let a=0;a<i.count;a++){r.fromBufferAttribute(i,a),o.set(Math.max(-s/2+.085,Math.min(s/2-.085,r.x)),Math.max(-.62/2+.085,Math.min(.62/2-.085,r.y)),Math.max(-ri/2+.085,Math.min(ri/2-.085,r.z))),r.sub(o),r.lengthSq()>0&&r.normalize().multiplyScalar(.085),r.add(o);let l=Fe((r.y+.62/2)/.62);if(r.x*=1-.27*l/s,r.z=r.z*(1-.24*l)-.035*l,r.y>.16){let c=1-Math.min(1,(r.x/(s/2*Af(s)*.96))**2);r.y-=Tf*c*Oe((r.y-.16)/.15)}i.setXYZ(a,r.x,r.y,r.z)}return n.computeVertexNormals(),n}function Fv(s,t,e){let[n,i]=qe(512,512);i.clearRect(0,0,512,512),i.fillStyle=t,i.textAlign="center",i.textBaseline="middle";let r=s.length>2?150:s.length>1?230:350;for(i.font=`700 ${r}px Inter`;i.measureText(s).width>440;)r-=6,i.font=`700 ${r}px Inter`;i.fillText(s,256,276);let o=Ke(n),a=new xe(e*.6,ri*.6,20,1);a.rotateX(-Math.PI/2);let l=a.attributes.position;for(let c=0;c<l.count;c++){let h=l.getX(c),u=1-Math.min(1,(h/(e/2*Af(e)*.96))**2);l.setY(c,.3125-Tf*u),l.setZ(c,l.getZ(c)-.035)}return new At(a,new he({map:o,transparent:!0,roughness:.6,polygonOffset:!0,polygonOffsetFactor:-4,polygonOffsetUnits:-4}))}var So=class s{static async create(t,e){let n=new s;n.d=t,n.api=e;let i=n.scene=new rn,r=await e.env(t.room||"studio");i.environment=r.map,i.environmentIntensity=t.ambient??.3,i.background=new Bt(t.back||"#0a0e17"),i.fog=new Ir(i.background,16,42);let o=t.items||[],a=t.rows||1,l=Math.ceil(o.length/a);n.it=[];let c=await Xn("assets/normals/leather.webp",!1);c.wrapS=c.wrapT=sn,c.repeat.set(22,22);let h=new At(new xe(90,60),new he({color:t.table||1053725,roughness:.72,normalMap:c,normalScale:new pt(.35,.35)}));h.rotation.x=-Math.PI/2,h.receiveShadow=!0,i.add(h);let u=l*(ri+Fl)+.34,d=a*(ri+Fl)+.34;if(n.W0=u,n.D0=d,t.case!==!1){let E=new he({color:10133933,metalness:1,roughness:.3,roughnessMap:qn()}),_=new Ye,R=new At(new Qe(u+.3,.22,d+.3,4,.08),E);R.position.y=.11,_.add(R);for(let[D,F]of[[u+.3,d/2+.075],[u+.3,-d/2-.075]]){let T=new At(new Qe(D,.62,.15,3,.05),E);T.position.set(0,.33,F),_.add(T)}for(let D of[-u/2-.075,u/2+.075]){let F=new At(new Qe(.15,.62,d+.3,3,.05),E);F.position.set(D,.33,0),_.add(F)}let C=new At(new xe(u,d),new he({color:855828,roughness:.8}));if(C.rotation.x=-Math.PI/2,C.position.y=.225,_.add(C),t.caseText){let[D,F]=qe(2048,128);F.fillStyle="#eaf1ff",F.font="700 74px Inter",F.textAlign="center",F.textBaseline="middle",F.letterSpacing="10px",F.fillText(t.caseText,1024,68);let T=new At(new xe(u*.8,u*.8/16),new Xe({map:Ke(D),transparent:!0,opacity:.8}));T.position.set(0,.34,d/2+.1515),_.add(T)}_.traverse(D=>{D.castShadow=D.receiveShadow=!0}),i.add(_)}let f=t.colors||["#e9e5dc"],v=new Bt(t.hot||e.accent),y=Rn(4);o.forEach((E,_)=>{let R=typeof E=="string"?{text:E}:E,C=Math.floor(_/l),D=Math.min(l,o.length-C*l),F=new Ye,T=new Bt(R.color||f[_%f.length]),b=new At(Nv(ri),new _n({color:T,roughness:.5,roughnessMap:qn(),clearcoat:.18,clearcoatRoughness:.45,emissive:v,emissiveIntensity:0}));b.castShadow=b.receiveShadow=!0,F.add(b,Fv(R.text,T.getHSL({}).l>.5?"#161a22":"#f3f6fc",ri)),F.home=se((_%l-(D-1)/2)*(ri+Fl),.56,(C-(a-1)/2)*(ri+Fl)),F.spin=[(y()-.5)*.9,(y()-.5)*.8],i.add(F),n.it.push({g:F,m:b,o:R,id:R.id||R.text})});let g=e.acts.find(E=>E.act==="drop");n.t0=g?g.t:-99,n.each=g?g.each??Math.min(.24,(g.dur||2.6)/Math.max(1,o.length)):0,n.lights=e.acts.filter(E=>E.act==="light");let m=new pn(16772829,135,40,.5,.8,1.75);m.position.set(-7.5,11,6.5),m.castShadow=!0,m.shadow.mapSize.set(2048,2048),m.shadow.bias=-4e-4,m.shadow.radius=6,m.shadow.camera.near=4,m.shadow.camera.far=30,i.add(m,m.target);let S=new pn(8368895,62,40,.6,1,1.75);return S.position.set(9,6,-8),i.add(S,S.target),n}anchor(t){let e=this.it.find(n=>n.id===t);return e?e.g.home.clone().add(se(0,.34,0)):t==="case"?se(0,.5,this.D0/2+.15):se(0,.5,0)}shot(t){t=typeof t=="string"?{view:t}:t||{};let e=this.W0+1,n=t.fov??28,i=e/2/Math.tan(n*Math.PI/360)/(16/9);if(t.on){let f=this.anchor(t.on),v=t.dist??6.2,y=(t.angle??-24)*Math.PI/180,g=(t.up??34)*Math.PI/180;return Cn(f.clone().add(se(Math.sin(y)*Math.cos(g),Math.sin(g),Math.cos(y)*Math.cos(g)).multiplyScalar(v)),f,n,{dolly:t.dolly??.07,az:t.az??.1,move:t.move??2.2,aperture:t.aperture??1.4,shift:t.shift??[0,0],cut:t.cut})}let r=t.view||"front",[o,a,l]=r==="top"?[0,74,1.12]:r==="left"?[-46,24,.74]:r==="low"?[-22,13,.92]:[-10,36,1.1],c=(t.angle??o)*Math.PI/180,h=(t.up??a)*Math.PI/180,u=i*l*(t.dist??1),d=se(r==="left"?-this.W0*.22:0,.3,0);return Cn(d.clone().add(se(Math.sin(c)*Math.cos(h),Math.sin(h),Math.cos(c)*Math.cos(h)).multiplyScalar(u)),d,n,{dolly:t.dolly??.05,az:t.az??.16,el:t.el??0,move:t.move??2.4,aperture:t.aperture??1.1,shift:t.shift??[0,0],cut:t.cut})}update(t){this.it.forEach((e,n)=>{let i=this.t0+n*this.each,r=.62,o=(t-i)/r,a=o<=0?1:o>=1?0:1-o*o,l=o>1?-Math.exp(-(o-1)*9)*.035*Math.cos((o-1)*14):0;e.g.visible=o>0,e.g.position.copy(e.g.home),e.g.position.y+=a*4.4+l,e.g.rotation.set(e.g.spin[0]*a,e.g.spin[1]*a,0);let c=0;for(let h of this.lights)(h.on===e.id||h.on==="all")&&t>=h.t&&(c=Math.max(c,Math.min(Zt(t,h.t,.4,Ce),h.stay?1:1-Zt(t,(h.until??h.end)-.4,.5))));e.m.material.emissiveIntensity=c*.55})}look(){return{bloom:.45,threshold:1,exposure:this.d.exposure??1,vignette:.55,sat:1.05,contrast:1.05,grain:.02}}};var Ov={earth:mo,datacenter:xo,desk:yo,photo:Mo,keys:So},Pn,Hl,oi,Rf,Bl=1,rr=new Map,mh=new Map;async function Bv(s){if(mh.has(s))return mh.get(s);let t=new Al().loadAsync(`assets/hdri/${s}.exr`).then(e=>{e.mapping=Gs;let n=new Ks(Pn),i=n.fromEquirectangular(e);return n.dispose(),i.texture.__keep=1,{map:i.texture,sky:e}});return mh.set(s,t),t}async function zl(s){if(rr.has(s))return rr.get(s);let t=oi.scenes[s],e=Ov[t.set];if(!e)throw new Error("unknown set "+t.set);let n={env:Bv,acts:t.acts,beats:t.beats,T0:t.start,T1:t.end,accent:new Bt(oi.accentCss),warm:new Bt(oi.warmCss),data:oi.data||{},assets:oi.assets||{},pr:Bl,renderer:Pn,when:(o,a)=>{let l=t.acts.find(c=>c.act===o&&(a===void 0||c.on===a));return l?l.t:void 0}},i=await e.create(t.data||{},n);i.cam=new Ge(34,Sn/An,i.near||.05,i.far||400);let r=[];t.beats.forEach((o,a)=>{let l=a+1<t.beats.length?t.beats[a+1].start:t.end+.4,c=o.shot,h=i.shot(c,o,a,t.beats.length),u=o.start;if(c&&c.from){let d=c.hold??1.6,f=i.shot(typeof c.from=="string"?{view:c.from}:c.from,o,a,t.beats.length);f.dolly*=.6,f.az*=.5,r.push({t:u,end:u+d,pose:f}),u+=d}r.push({t:u,end:l,pose:h})}),i.rig=new po(r),rr.set(s,i);for(let o of[...rr.keys()])rr.size>3&&o<s-1&&rr.delete(o);return i}function kl(s,t,e,n){let i=s.rig.at(t),r=s.cam;r.position.copy(i.pos),r.up.set(0,1,0),r.lookAt(i.look),r.fov=i.fov,i.shift[0]||i.shift[1]?r.setViewOffset(Sn,An,-i.shift[0]*Sn,i.shift[1]*An,Sn,An):r.clearViewOffset(),r.updateProjectionMatrix(),r.updateMatrixWorld(),s.update(t,r);let o={...s.look(t),...s.d&&s.d.look};return o.focus=i.focus??o.focus??r.position.distanceTo(i.look),o.aperture=i.aperture??o.aperture??0,o.dim=Math.max(o.dim||0,n.dim||0),s.d&&s.d.dofOff&&(o.aperture=0),Hl.draw(s.scene,r,o,e,t*61.7%97),r}var Ol=new B;function zv(s,t){return e=>{let n=s.anchor&&s.anchor(e);return n?(Ol.copy(n).project(t),{x:(Ol.x*.5+.5)*Sn,y:(-.5*Ol.y+.5)*An,ok:Ol.z<1&&(!s.visible||s.visible(e,t))}):null}}window.setup=async s=>{oi=s,Bl=window.devicePixelRatio||1,await Promise.all(["400 20px Inter","500 20px Inter","600 20px Inter","700 20px Inter","800 20px Inter","600 20px Figtree","700 20px Figtree","800 20px Figtree",'400 20px "JetBrains Mono"','700 20px "JetBrains Mono"'].map(n=>document.fonts.load(n))),Pn=new bl({canvas:document.getElementById("c"),antialias:!1,powerPreference:"high-performance"}),Pn.setPixelRatio(1);let t=Math.round(Sn*Bl),e=Math.round(An*Bl);return Pn.setSize(t,e,!1),Pn.toneMapping=kn,Pn.outputColorSpace=Ze,Pn.shadowMap.enabled=!0,Pn.shadowMap.type=Da,Pn.info.autoReset=!0,Hl=new Cl(Pn,t,e),Rf=new Ll(s),!0};var or=.7;window.frame=async(s,t={})=>{let e=oi.scenes,n=0;for(;n+1<e.length&&s>=e[n+1].start;)n++;let i=e[n],r=E=>e[E]&&e[E].enter==="cut",o=n,a=-1,l=0;n+1<e.length&&!r(n+1)&&s>e[n+1].start-or/2?(a=n+1,l=Oe((s-(e[n+1].start-or/2))/or)):n>0&&!r(n)&&s<i.start+or/2&&(o=n-1,a=n,l=Oe((s-(i.start-or/2))/or));let c=await zl(o),h=n===o?c:await zl(a),u=a>=0?await zl(a):null,d=E=>{let _=0;for(let R of E.acts)R.act==="aha"&&(_=Math.max(_,Math.min(Zt(s,R.t-.2,.9),1-Zt(s,(R.until??R.end)-.5,.6))));return _*.3},v=kl(c,s,0,{dim:d(e[o])});if(u){let E=kl(u,s,1,{dim:d(e[a])});h===u&&(v=E)}Hl.present(u?l:0);let y=Zt(s,oi.total-1,.9),g=1-Zt(s,0,.8);document.getElementById("c").style.opacity=(1-Math.max(y,g)).toFixed(3),document.getElementById("ui").style.opacity=(1-y).toFixed(3),t.clean||Rf.draw(s,{si:n,anchor:zv(h,v),credit:i.credit,scrim:h.scrim}),document.getElementById("ui").style.display=t.clean?"none":"";let m=Pn.getContext(),S=new Uint8Array(4);return m.readPixels(0,0,1,1,m.RGBA,m.UNSIGNED_BYTE,S),!0};window.thumb=async()=>{let s=oi.thumb,t=(s.scene||1)-1,e=oi.scenes[t],n=e.beats[(s.beat||1)-1],i=s.beat?n.start+(n.end-n.start)*(s.at??.8):e.start+(e.end-e.start)*(s.at??.8),r=await zl(t);if(s.shot){let f=r.rig;r.rig=new po([{t:i-1,end:i+1,pose:r.shot({...s.shot,dolly:0,az:0})}]),kl(r,i,0,{}),r.rig=f}else kl(r,i,0,{});Hl.present(0),document.getElementById("c").style.opacity=1;let o=document.getElementById("ui");o.style.display="",o.style.opacity=1,[...o.children].forEach(f=>{f.style.display="none"});let a=document.createElement("div");a.className="thumb "+(s.side||"left"),a.innerHTML=`<div class="g"></div><div class="x">${s.text.map(f=>`<div><span>${f.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/\*\*(.+?)\*\*/g,"<b>$1</b>")}</span></div>`).join("")}</div>`,a.style.position="absolute",o.appendChild(a);let l=[...a.querySelectorAll("span")],c=s.width||900,h=0,u=l.map(f=>{f.style.fontSize="100px";let v=Math.min(s.max||560,100*c/f.offsetWidth);return h+=v*.92,v}),d=Math.min(1,900/h);return l.forEach((f,v)=>{f.style.fontSize=Math.round(u[v]*d)+"px"}),!0};window.ENGINE=2;})();
/*! Bundled license information:

three/build/three.core.js:
three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2025 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)

three/examples/jsm/libs/fflate.module.js:
  (*!
  fflate - fast JavaScript compression/decompression
  <https://101arrowz.github.io/fflate>
  Licensed under MIT. https://github.com/101arrowz/fflate/blob/master/LICENSE
  version 0.8.2
  *)
*/
