(()=>{var eu=0,zc=1,nu=2;var kc=1,Go=2,oi=3,wi=0,un=1,Xe=2,Ci=0,is=1,en=2,Vc=3,oa=4,iu=5,Wi=100,su=101,ru=102,au=103,ou=104,lu=200,cu=201,hu=202,uu=203,go=204,vo=205,fu=206,du=207,pu=208,mu=209,gu=210,vu=211,xu=212,yu=213,_u=214,Wo=0,Xo=1,qo=2,ss=3,Yo=4,Zo=5,$o=6,Jo=7,Gc=0,Mu=1,Su=2,Kn=0,Eu=1,wu=2,bu=3,Tu=4,Au=5,Ru=6,Cu=7;var Wc=300,ps=301,ms=302,js=303,Ko=304,la=306,We=1e3,si=1001,ks=1002,Sn=1003,Iu=1004;var ca=1005;var Ke=1006,Qo=1007;var Qn=1008;var Dn=1009,Xc=1010,qc=1011,tr=1012,jo=1013,li=1014,xn=1015,bn=1016,tl=1017,el=1018,er=1020,Yc=35902,Zc=35899,$c=1021,Jc=1022,nn=1023,Vs=1026,nr=1027,Ii=1028,nl=1029,Pi=1030,il=1031;var sl=1033,ha=33776,ua=33777,fa=33778,da=33779,rl=35840,al=35841,ol=35842,ll=35843,cl=36196,hl=37492,ul=37496,fl=37808,dl=37809,pl=37810,ml=37811,gl=37812,vl=37813,xl=37814,yl=37815,_l=37816,Ml=37817,Sl=37818,El=37819,wl=37820,bl=37821,Tl=36492,Al=36494,Rl=36495,Cl=36283,Il=36284,Pl=36285,Ll=36286;var Tr=2300,xo=2301,mo=2302,Tc=2400,Ac=2401,Rc=2402;var Pu=3200,Lu=3201;var Kc=0,Du=1,jn="",Je="srgb",hn="srgb-linear",Ar="linear",Ae="srgb";var ns=7680;var Cc=519,Uu=512,Nu=513,Fu=514,Qc=515,Ou=516,Bu=517,Hu=518,zu=519,Ic=35044;var pa="300 es",$n=2e3,Rr=2001;var bi=class{addEventListener(t,e){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[t]===void 0&&(n[t]=[]),n[t].indexOf(e)===-1&&n[t].push(e)}hasEventListener(t,e){let n=this._listeners;return n===void 0?!1:n[t]!==void 0&&n[t].indexOf(e)!==-1}removeEventListener(t,e){let n=this._listeners;if(n===void 0)return;let i=n[t];if(i!==void 0){let r=i.indexOf(e);r!==-1&&i.splice(r,1)}}dispatchEvent(t){let e=this._listeners;if(e===void 0)return;let n=e[t.type];if(n!==void 0){t.target=this;let i=n.slice(0);for(let r=0,a=i.length;r<a;r++)i[r].call(this,t);t.target=null}}},pn=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"];var Ql=Math.PI/180,Cr=180/Math.PI;function ir(){let s=Math.random()*4294967295|0,t=Math.random()*4294967295|0,e=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(pn[s&255]+pn[s>>8&255]+pn[s>>16&255]+pn[s>>24&255]+"-"+pn[t&255]+pn[t>>8&255]+"-"+pn[t>>16&15|64]+pn[t>>24&255]+"-"+pn[e&63|128]+pn[e>>8&255]+"-"+pn[e>>16&255]+pn[e>>24&255]+pn[n&255]+pn[n>>8&255]+pn[n>>16&255]+pn[n>>24&255]).toLowerCase()}function oe(s,t,e){return Math.max(t,Math.min(e,s))}function Gf(s,t){return(s%t+t)%t}function jl(s,t,e){return(1-e)*s+e*t}function mr(s,t){switch(t.constructor){case Float32Array:return s;case Uint32Array:return s/4294967295;case Uint16Array:return s/65535;case Uint8Array:return s/255;case Int32Array:return Math.max(s/2147483647,-1);case Int16Array:return Math.max(s/32767,-1);case Int8Array:return Math.max(s/127,-1);default:throw new Error("Invalid component type.")}}function Mn(s,t){switch(t.constructor){case Float32Array:return s;case Uint32Array:return Math.round(s*4294967295);case Uint16Array:return Math.round(s*65535);case Uint8Array:return Math.round(s*255);case Int32Array:return Math.round(s*2147483647);case Int16Array:return Math.round(s*32767);case Int8Array:return Math.round(s*127);default:throw new Error("Invalid component type.")}}var mt=class s{constructor(t=0,e=0){s.prototype.isVector2=!0,this.x=t,this.y=e}get width(){return this.x}set width(t){this.x=t}get height(){return this.y}set height(t){this.y=t}set(t,e){return this.x=t,this.y=e,this}setScalar(t){return this.x=t,this.y=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y)}copy(t){return this.x=t.x,this.y=t.y,this}add(t){return this.x+=t.x,this.y+=t.y,this}addScalar(t){return this.x+=t,this.y+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this}subScalar(t){return this.x-=t,this.y-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this}multiply(t){return this.x*=t.x,this.y*=t.y,this}multiplyScalar(t){return this.x*=t,this.y*=t,this}divide(t){return this.x/=t.x,this.y/=t.y,this}divideScalar(t){return this.multiplyScalar(1/t)}applyMatrix3(t){let e=this.x,n=this.y,i=t.elements;return this.x=i[0]*e+i[3]*n+i[6],this.y=i[1]*e+i[4]*n+i[7],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this}clamp(t,e){return this.x=oe(this.x,t.x,e.x),this.y=oe(this.y,t.y,e.y),this}clampScalar(t,e){return this.x=oe(this.x,t,e),this.y=oe(this.y,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(oe(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(t){return this.x*t.x+this.y*t.y}cross(t){return this.x*t.y-this.y*t.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(oe(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y;return e*e+n*n}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this}equals(t){return t.x===this.x&&t.y===this.y}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this}rotateAround(t,e){let n=Math.cos(e),i=Math.sin(e),r=this.x-t.x,a=this.y-t.y;return this.x=r*n-a*i+t.x,this.y=r*i+a*n+t.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},En=class{constructor(t=0,e=0,n=0,i=1){this.isQuaternion=!0,this._x=t,this._y=e,this._z=n,this._w=i}static slerpFlat(t,e,n,i,r,a,o){let l=n[i+0],c=n[i+1],h=n[i+2],u=n[i+3],d=r[a+0],f=r[a+1],v=r[a+2],_=r[a+3];if(o===0){t[e+0]=l,t[e+1]=c,t[e+2]=h,t[e+3]=u;return}if(o===1){t[e+0]=d,t[e+1]=f,t[e+2]=v,t[e+3]=_;return}if(u!==_||l!==d||c!==f||h!==v){let g=1-o,p=l*d+c*f+h*v+u*_,S=p>=0?1:-1,M=1-p*p;if(M>Number.EPSILON){let A=Math.sqrt(M),C=Math.atan2(A,p*S);g=Math.sin(g*C)/A,o=Math.sin(o*C)/A}let y=o*S;if(l=l*g+d*y,c=c*g+f*y,h=h*g+v*y,u=u*g+_*y,g===1-o){let A=1/Math.sqrt(l*l+c*c+h*h+u*u);l*=A,c*=A,h*=A,u*=A}}t[e]=l,t[e+1]=c,t[e+2]=h,t[e+3]=u}static multiplyQuaternionsFlat(t,e,n,i,r,a){let o=n[i],l=n[i+1],c=n[i+2],h=n[i+3],u=r[a],d=r[a+1],f=r[a+2],v=r[a+3];return t[e]=o*v+h*u+l*f-c*d,t[e+1]=l*v+h*d+c*u-o*f,t[e+2]=c*v+h*f+o*d-l*u,t[e+3]=h*v-o*u-l*d-c*f,t}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get w(){return this._w}set w(t){this._w=t,this._onChangeCallback()}set(t,e,n,i){return this._x=t,this._y=e,this._z=n,this._w=i,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(t){return this._x=t.x,this._y=t.y,this._z=t.z,this._w=t.w,this._onChangeCallback(),this}setFromEuler(t,e=!0){let n=t._x,i=t._y,r=t._z,a=t._order,o=Math.cos,l=Math.sin,c=o(n/2),h=o(i/2),u=o(r/2),d=l(n/2),f=l(i/2),v=l(r/2);switch(a){case"XYZ":this._x=d*h*u+c*f*v,this._y=c*f*u-d*h*v,this._z=c*h*v+d*f*u,this._w=c*h*u-d*f*v;break;case"YXZ":this._x=d*h*u+c*f*v,this._y=c*f*u-d*h*v,this._z=c*h*v-d*f*u,this._w=c*h*u+d*f*v;break;case"ZXY":this._x=d*h*u-c*f*v,this._y=c*f*u+d*h*v,this._z=c*h*v+d*f*u,this._w=c*h*u-d*f*v;break;case"ZYX":this._x=d*h*u-c*f*v,this._y=c*f*u+d*h*v,this._z=c*h*v-d*f*u,this._w=c*h*u+d*f*v;break;case"YZX":this._x=d*h*u+c*f*v,this._y=c*f*u+d*h*v,this._z=c*h*v-d*f*u,this._w=c*h*u-d*f*v;break;case"XZY":this._x=d*h*u-c*f*v,this._y=c*f*u-d*h*v,this._z=c*h*v+d*f*u,this._w=c*h*u+d*f*v;break;default:console.warn("THREE.Quaternion: .setFromEuler() encountered an unknown order: "+a)}return e===!0&&this._onChangeCallback(),this}setFromAxisAngle(t,e){let n=e/2,i=Math.sin(n);return this._x=t.x*i,this._y=t.y*i,this._z=t.z*i,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(t){let e=t.elements,n=e[0],i=e[4],r=e[8],a=e[1],o=e[5],l=e[9],c=e[2],h=e[6],u=e[10],d=n+o+u;if(d>0){let f=.5/Math.sqrt(d+1);this._w=.25/f,this._x=(h-l)*f,this._y=(r-c)*f,this._z=(a-i)*f}else if(n>o&&n>u){let f=2*Math.sqrt(1+n-o-u);this._w=(h-l)/f,this._x=.25*f,this._y=(i+a)/f,this._z=(r+c)/f}else if(o>u){let f=2*Math.sqrt(1+o-n-u);this._w=(r-c)/f,this._x=(i+a)/f,this._y=.25*f,this._z=(l+h)/f}else{let f=2*Math.sqrt(1+u-n-o);this._w=(a-i)/f,this._x=(r+c)/f,this._y=(l+h)/f,this._z=.25*f}return this._onChangeCallback(),this}setFromUnitVectors(t,e){let n=t.dot(e)+1;return n<1e-8?(n=0,Math.abs(t.x)>Math.abs(t.z)?(this._x=-t.y,this._y=t.x,this._z=0,this._w=n):(this._x=0,this._y=-t.z,this._z=t.y,this._w=n)):(this._x=t.y*e.z-t.z*e.y,this._y=t.z*e.x-t.x*e.z,this._z=t.x*e.y-t.y*e.x,this._w=n),this.normalize()}angleTo(t){return 2*Math.acos(Math.abs(oe(this.dot(t),-1,1)))}rotateTowards(t,e){let n=this.angleTo(t);if(n===0)return this;let i=Math.min(1,e/n);return this.slerp(t,i),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(t){return this._x*t._x+this._y*t._y+this._z*t._z+this._w*t._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let t=this.length();return t===0?(this._x=0,this._y=0,this._z=0,this._w=1):(t=1/t,this._x=this._x*t,this._y=this._y*t,this._z=this._z*t,this._w=this._w*t),this._onChangeCallback(),this}multiply(t){return this.multiplyQuaternions(this,t)}premultiply(t){return this.multiplyQuaternions(t,this)}multiplyQuaternions(t,e){let n=t._x,i=t._y,r=t._z,a=t._w,o=e._x,l=e._y,c=e._z,h=e._w;return this._x=n*h+a*o+i*c-r*l,this._y=i*h+a*l+r*o-n*c,this._z=r*h+a*c+n*l-i*o,this._w=a*h-n*o-i*l-r*c,this._onChangeCallback(),this}slerp(t,e){if(e===0)return this;if(e===1)return this.copy(t);let n=this._x,i=this._y,r=this._z,a=this._w,o=a*t._w+n*t._x+i*t._y+r*t._z;if(o<0?(this._w=-t._w,this._x=-t._x,this._y=-t._y,this._z=-t._z,o=-o):this.copy(t),o>=1)return this._w=a,this._x=n,this._y=i,this._z=r,this;let l=1-o*o;if(l<=Number.EPSILON){let f=1-e;return this._w=f*a+e*this._w,this._x=f*n+e*this._x,this._y=f*i+e*this._y,this._z=f*r+e*this._z,this.normalize(),this}let c=Math.sqrt(l),h=Math.atan2(c,o),u=Math.sin((1-e)*h)/c,d=Math.sin(e*h)/c;return this._w=a*u+this._w*d,this._x=n*u+this._x*d,this._y=i*u+this._y*d,this._z=r*u+this._z*d,this._onChangeCallback(),this}slerpQuaternions(t,e,n){return this.copy(t).slerp(e,n)}random(){let t=2*Math.PI*Math.random(),e=2*Math.PI*Math.random(),n=Math.random(),i=Math.sqrt(1-n),r=Math.sqrt(n);return this.set(i*Math.sin(t),i*Math.cos(t),r*Math.sin(e),r*Math.cos(e))}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._w===this._w}fromArray(t,e=0){return this._x=t[e],this._y=t[e+1],this._z=t[e+2],this._w=t[e+3],this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._w,t}fromBufferAttribute(t,e){return this._x=t.getX(e),this._y=t.getY(e),this._z=t.getZ(e),this._w=t.getW(e),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},H=class s{constructor(t=0,e=0,n=0){s.prototype.isVector3=!0,this.x=t,this.y=e,this.z=n}set(t,e,n){return n===void 0&&(n=this.z),this.x=t,this.y=e,this.z=n,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this}multiplyVectors(t,e){return this.x=t.x*e.x,this.y=t.y*e.y,this.z=t.z*e.z,this}applyEuler(t){return this.applyQuaternion(Ah.setFromEuler(t))}applyAxisAngle(t,e){return this.applyQuaternion(Ah.setFromAxisAngle(t,e))}applyMatrix3(t){let e=this.x,n=this.y,i=this.z,r=t.elements;return this.x=r[0]*e+r[3]*n+r[6]*i,this.y=r[1]*e+r[4]*n+r[7]*i,this.z=r[2]*e+r[5]*n+r[8]*i,this}applyNormalMatrix(t){return this.applyMatrix3(t).normalize()}applyMatrix4(t){let e=this.x,n=this.y,i=this.z,r=t.elements,a=1/(r[3]*e+r[7]*n+r[11]*i+r[15]);return this.x=(r[0]*e+r[4]*n+r[8]*i+r[12])*a,this.y=(r[1]*e+r[5]*n+r[9]*i+r[13])*a,this.z=(r[2]*e+r[6]*n+r[10]*i+r[14])*a,this}applyQuaternion(t){let e=this.x,n=this.y,i=this.z,r=t.x,a=t.y,o=t.z,l=t.w,c=2*(a*i-o*n),h=2*(o*e-r*i),u=2*(r*n-a*e);return this.x=e+l*c+a*u-o*h,this.y=n+l*h+o*c-r*u,this.z=i+l*u+r*h-a*c,this}project(t){return this.applyMatrix4(t.matrixWorldInverse).applyMatrix4(t.projectionMatrix)}unproject(t){return this.applyMatrix4(t.projectionMatrixInverse).applyMatrix4(t.matrixWorld)}transformDirection(t){let e=this.x,n=this.y,i=this.z,r=t.elements;return this.x=r[0]*e+r[4]*n+r[8]*i,this.y=r[1]*e+r[5]*n+r[9]*i,this.z=r[2]*e+r[6]*n+r[10]*i,this.normalize()}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this}divideScalar(t){return this.multiplyScalar(1/t)}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this}clamp(t,e){return this.x=oe(this.x,t.x,e.x),this.y=oe(this.y,t.y,e.y),this.z=oe(this.z,t.z,e.z),this}clampScalar(t,e){return this.x=oe(this.x,t,e),this.y=oe(this.y,t,e),this.z=oe(this.z,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(oe(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this}cross(t){return this.crossVectors(this,t)}crossVectors(t,e){let n=t.x,i=t.y,r=t.z,a=e.x,o=e.y,l=e.z;return this.x=i*l-r*o,this.y=r*a-n*l,this.z=n*o-i*a,this}projectOnVector(t){let e=t.lengthSq();if(e===0)return this.set(0,0,0);let n=t.dot(this)/e;return this.copy(t).multiplyScalar(n)}projectOnPlane(t){return tc.copy(this).projectOnVector(t),this.sub(tc)}reflect(t){return this.sub(tc.copy(t).multiplyScalar(2*this.dot(t)))}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(oe(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y,i=this.z-t.z;return e*e+n*n+i*i}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)+Math.abs(this.z-t.z)}setFromSpherical(t){return this.setFromSphericalCoords(t.radius,t.phi,t.theta)}setFromSphericalCoords(t,e,n){let i=Math.sin(e)*t;return this.x=i*Math.sin(n),this.y=Math.cos(e)*t,this.z=i*Math.cos(n),this}setFromCylindrical(t){return this.setFromCylindricalCoords(t.radius,t.theta,t.y)}setFromCylindricalCoords(t,e,n){return this.x=t*Math.sin(e),this.y=n,this.z=t*Math.cos(e),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this}setFromMatrixScale(t){let e=this.setFromMatrixColumn(t,0).length(),n=this.setFromMatrixColumn(t,1).length(),i=this.setFromMatrixColumn(t,2).length();return this.x=e,this.y=n,this.z=i,this}setFromMatrixColumn(t,e){return this.fromArray(t.elements,e*4)}setFromMatrix3Column(t,e){return this.fromArray(t.elements,e*3)}setFromEuler(t){return this.x=t._x,this.y=t._y,this.z=t._z,this}setFromColor(t){return this.x=t.r,this.y=t.g,this.z=t.b,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let t=Math.random()*Math.PI*2,e=Math.random()*2-1,n=Math.sqrt(1-e*e);return this.x=n*Math.cos(t),this.y=e,this.z=n*Math.sin(t),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},tc=new H,Ah=new En,le=class s{constructor(t,e,n,i,r,a,o,l,c){s.prototype.isMatrix3=!0,this.elements=[1,0,0,0,1,0,0,0,1],t!==void 0&&this.set(t,e,n,i,r,a,o,l,c)}set(t,e,n,i,r,a,o,l,c){let h=this.elements;return h[0]=t,h[1]=i,h[2]=o,h[3]=e,h[4]=r,h[5]=l,h[6]=n,h[7]=a,h[8]=c,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],this}extractBasis(t,e,n){return t.setFromMatrix3Column(this,0),e.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(t){let e=t.elements;return this.set(e[0],e[4],e[8],e[1],e[5],e[9],e[2],e[6],e[10]),this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,i=e.elements,r=this.elements,a=n[0],o=n[3],l=n[6],c=n[1],h=n[4],u=n[7],d=n[2],f=n[5],v=n[8],_=i[0],g=i[3],p=i[6],S=i[1],M=i[4],y=i[7],A=i[2],C=i[5],R=i[8];return r[0]=a*_+o*S+l*A,r[3]=a*g+o*M+l*C,r[6]=a*p+o*y+l*R,r[1]=c*_+h*S+u*A,r[4]=c*g+h*M+u*C,r[7]=c*p+h*y+u*R,r[2]=d*_+f*S+v*A,r[5]=d*g+f*M+v*C,r[8]=d*p+f*y+v*R,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[3]*=t,e[6]*=t,e[1]*=t,e[4]*=t,e[7]*=t,e[2]*=t,e[5]*=t,e[8]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[1],i=t[2],r=t[3],a=t[4],o=t[5],l=t[6],c=t[7],h=t[8];return e*a*h-e*o*c-n*r*h+n*o*l+i*r*c-i*a*l}invert(){let t=this.elements,e=t[0],n=t[1],i=t[2],r=t[3],a=t[4],o=t[5],l=t[6],c=t[7],h=t[8],u=h*a-o*c,d=o*l-h*r,f=c*r-a*l,v=e*u+n*d+i*f;if(v===0)return this.set(0,0,0,0,0,0,0,0,0);let _=1/v;return t[0]=u*_,t[1]=(i*c-h*n)*_,t[2]=(o*n-i*a)*_,t[3]=d*_,t[4]=(h*e-i*l)*_,t[5]=(i*r-o*e)*_,t[6]=f*_,t[7]=(n*l-c*e)*_,t[8]=(a*e-n*r)*_,this}transpose(){let t,e=this.elements;return t=e[1],e[1]=e[3],e[3]=t,t=e[2],e[2]=e[6],e[6]=t,t=e[5],e[5]=e[7],e[7]=t,this}getNormalMatrix(t){return this.setFromMatrix4(t).invert().transpose()}transposeIntoArray(t){let e=this.elements;return t[0]=e[0],t[1]=e[3],t[2]=e[6],t[3]=e[1],t[4]=e[4],t[5]=e[7],t[6]=e[2],t[7]=e[5],t[8]=e[8],this}setUvTransform(t,e,n,i,r,a,o){let l=Math.cos(r),c=Math.sin(r);return this.set(n*l,n*c,-n*(l*a+c*o)+a+t,-i*c,i*l,-i*(-c*a+l*o)+o+e,0,0,1),this}scale(t,e){return this.premultiply(ec.makeScale(t,e)),this}rotate(t){return this.premultiply(ec.makeRotation(-t)),this}translate(t,e){return this.premultiply(ec.makeTranslation(t,e)),this}makeTranslation(t,e){return t.isVector2?this.set(1,0,t.x,0,1,t.y,0,0,1):this.set(1,0,t,0,1,e,0,0,1),this}makeRotation(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,n,e,0,0,0,1),this}makeScale(t,e){return this.set(t,0,0,0,e,0,0,0,1),this}equals(t){let e=this.elements,n=t.elements;for(let i=0;i<9;i++)if(e[i]!==n[i])return!1;return!0}fromArray(t,e=0){for(let n=0;n<9;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t}clone(){return new this.constructor().fromArray(this.elements)}},ec=new le;function jc(s){for(let t=s.length-1;t>=0;--t)if(s[t]>=65535)return!0;return!1}function Gs(s){return document.createElementNS("http://www.w3.org/1999/xhtml",s)}function ku(){let s=Gs("canvas");return s.style.display="block",s}var Rh={};function Ws(s){s in Rh||(Rh[s]=!0,console.warn(s))}function Vu(s,t,e){return new Promise(function(n,i){function r(){switch(s.clientWaitSync(t,s.SYNC_FLUSH_COMMANDS_BIT,0)){case s.WAIT_FAILED:i();break;case s.TIMEOUT_EXPIRED:setTimeout(r,e);break;default:n()}}setTimeout(r,e)})}var Ch=new le().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),Ih=new le().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function Wf(){let s={enabled:!0,workingColorSpace:hn,spaces:{},convert:function(i,r,a){return this.enabled===!1||r===a||!r||!a||(this.spaces[r].transfer===Ae&&(i.r=Ei(i.r),i.g=Ei(i.g),i.b=Ei(i.b)),this.spaces[r].primaries!==this.spaces[a].primaries&&(i.applyMatrix3(this.spaces[r].toXYZ),i.applyMatrix3(this.spaces[a].fromXYZ)),this.spaces[a].transfer===Ae&&(i.r=Hs(i.r),i.g=Hs(i.g),i.b=Hs(i.b))),i},workingToColorSpace:function(i,r){return this.convert(i,this.workingColorSpace,r)},colorSpaceToWorking:function(i,r){return this.convert(i,r,this.workingColorSpace)},getPrimaries:function(i){return this.spaces[i].primaries},getTransfer:function(i){return i===jn?Ar:this.spaces[i].transfer},getToneMappingMode:function(i){return this.spaces[i].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(i,r=this.workingColorSpace){return i.fromArray(this.spaces[r].luminanceCoefficients)},define:function(i){Object.assign(this.spaces,i)},_getMatrix:function(i,r,a){return i.copy(this.spaces[r].toXYZ).multiply(this.spaces[a].fromXYZ)},_getDrawingBufferColorSpace:function(i){return this.spaces[i].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(i=this.workingColorSpace){return this.spaces[i].workingColorSpaceConfig.unpackColorSpace},fromWorkingColorSpace:function(i,r){return Ws("THREE.ColorManagement: .fromWorkingColorSpace() has been renamed to .workingToColorSpace()."),s.workingToColorSpace(i,r)},toWorkingColorSpace:function(i,r){return Ws("THREE.ColorManagement: .toWorkingColorSpace() has been renamed to .colorSpaceToWorking()."),s.colorSpaceToWorking(i,r)}},t=[.64,.33,.3,.6,.15,.06],e=[.2126,.7152,.0722],n=[.3127,.329];return s.define({[hn]:{primaries:t,whitePoint:n,transfer:Ar,toXYZ:Ch,fromXYZ:Ih,luminanceCoefficients:e,workingColorSpaceConfig:{unpackColorSpace:Je},outputColorSpaceConfig:{drawingBufferColorSpace:Je}},[Je]:{primaries:t,whitePoint:n,transfer:Ae,toXYZ:Ch,fromXYZ:Ih,luminanceCoefficients:e,outputColorSpaceConfig:{drawingBufferColorSpace:Je}}}),s}var _e=Wf();function Ei(s){return s<.04045?s*.0773993808:Math.pow(s*.9478672986+.0521327014,2.4)}function Hs(s){return s<.0031308?s*12.92:1.055*Math.pow(s,.41666)-.055}var bs,yo=class{static getDataURL(t,e="image/png"){if(/^data:/i.test(t.src)||typeof HTMLCanvasElement>"u")return t.src;let n;if(t instanceof HTMLCanvasElement)n=t;else{bs===void 0&&(bs=Gs("canvas")),bs.width=t.width,bs.height=t.height;let i=bs.getContext("2d");t instanceof ImageData?i.putImageData(t,0,0):i.drawImage(t,0,0,t.width,t.height),n=bs}return n.toDataURL(e)}static sRGBToLinear(t){if(typeof HTMLImageElement<"u"&&t instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&t instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&t instanceof ImageBitmap){let e=Gs("canvas");e.width=t.width,e.height=t.height;let n=e.getContext("2d");n.drawImage(t,0,0,t.width,t.height);let i=n.getImageData(0,0,t.width,t.height),r=i.data;for(let a=0;a<r.length;a++)r[a]=Ei(r[a]/255)*255;return n.putImageData(i,0,0),e}else if(t.data){let e=t.data.slice(0);for(let n=0;n<e.length;n++)e instanceof Uint8Array||e instanceof Uint8ClampedArray?e[n]=Math.floor(Ei(e[n]/255)*255):e[n]=Ei(e[n]);return{data:e,width:t.width,height:t.height}}else return console.warn("THREE.ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),t}},Xf=0,Xs=class{constructor(t=null){this.isSource=!0,Object.defineProperty(this,"id",{value:Xf++}),this.uuid=ir(),this.data=t,this.dataReady=!0,this.version=0}getSize(t){let e=this.data;return typeof HTMLVideoElement<"u"&&e instanceof HTMLVideoElement?t.set(e.videoWidth,e.videoHeight,0):e instanceof VideoFrame?t.set(e.displayHeight,e.displayWidth,0):e!==null?t.set(e.width,e.height,e.depth||0):t.set(0,0,0),t}set needsUpdate(t){t===!0&&this.version++}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.images[this.uuid]!==void 0)return t.images[this.uuid];let n={uuid:this.uuid,url:""},i=this.data;if(i!==null){let r;if(Array.isArray(i)){r=[];for(let a=0,o=i.length;a<o;a++)i[a].isDataTexture?r.push(nc(i[a].image)):r.push(nc(i[a]))}else r=nc(i);n.url=r}return e||(t.images[this.uuid]=n),n}};function nc(s){return typeof HTMLImageElement<"u"&&s instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&s instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&s instanceof ImageBitmap?yo.getDataURL(s):s.data?{data:Array.from(s.data),width:s.width,height:s.height,type:s.data.constructor.name}:(console.warn("THREE.Texture: Unable to serialize Texture."),{})}var qf=0,ic=new H,Qe=class s extends bi{constructor(t=s.DEFAULT_IMAGE,e=s.DEFAULT_MAPPING,n=si,i=si,r=Ke,a=Qn,o=nn,l=Dn,c=s.DEFAULT_ANISOTROPY,h=jn){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:qf++}),this.uuid=ir(),this.name="",this.source=new Xs(t),this.mipmaps=[],this.mapping=e,this.channel=0,this.wrapS=n,this.wrapT=i,this.magFilter=r,this.minFilter=a,this.anisotropy=c,this.format=o,this.internalFormat=null,this.type=l,this.offset=new mt(0,0),this.repeat=new mt(1,1),this.center=new mt(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new le,this.generateMipmaps=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=h,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(t&&t.depth&&t.depth>1),this.pmremVersion=0}get width(){return this.source.getSize(ic).x}get height(){return this.source.getSize(ic).y}get depth(){return this.source.getSize(ic).z}get image(){return this.source.data}set image(t=null){this.source.data=t}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(t){return this.name=t.name,this.source=t.source,this.mipmaps=t.mipmaps.slice(0),this.mapping=t.mapping,this.channel=t.channel,this.wrapS=t.wrapS,this.wrapT=t.wrapT,this.magFilter=t.magFilter,this.minFilter=t.minFilter,this.anisotropy=t.anisotropy,this.format=t.format,this.internalFormat=t.internalFormat,this.type=t.type,this.offset.copy(t.offset),this.repeat.copy(t.repeat),this.center.copy(t.center),this.rotation=t.rotation,this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrix.copy(t.matrix),this.generateMipmaps=t.generateMipmaps,this.premultiplyAlpha=t.premultiplyAlpha,this.flipY=t.flipY,this.unpackAlignment=t.unpackAlignment,this.colorSpace=t.colorSpace,this.renderTarget=t.renderTarget,this.isRenderTargetTexture=t.isRenderTargetTexture,this.isArrayTexture=t.isArrayTexture,this.userData=JSON.parse(JSON.stringify(t.userData)),this.needsUpdate=!0,this}setValues(t){for(let e in t){let n=t[e];if(n===void 0){console.warn(`THREE.Texture.setValues(): parameter '${e}' has value of undefined.`);continue}let i=this[e];if(i===void 0){console.warn(`THREE.Texture.setValues(): property '${e}' does not exist.`);continue}i&&n&&i.isVector2&&n.isVector2||i&&n&&i.isVector3&&n.isVector3||i&&n&&i.isMatrix3&&n.isMatrix3?i.copy(n):this[e]=n}}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.textures[this.uuid]!==void 0)return t.textures[this.uuid];let n={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(t).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),e||(t.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(t){if(this.mapping!==Wc)return t;if(t.applyMatrix3(this.matrix),t.x<0||t.x>1)switch(this.wrapS){case We:t.x=t.x-Math.floor(t.x);break;case si:t.x=t.x<0?0:1;break;case ks:Math.abs(Math.floor(t.x)%2)===1?t.x=Math.ceil(t.x)-t.x:t.x=t.x-Math.floor(t.x);break}if(t.y<0||t.y>1)switch(this.wrapT){case We:t.y=t.y-Math.floor(t.y);break;case si:t.y=t.y<0?0:1;break;case ks:Math.abs(Math.floor(t.y)%2)===1?t.y=Math.ceil(t.y)-t.y:t.y=t.y-Math.floor(t.y);break}return this.flipY&&(t.y=1-t.y),t}set needsUpdate(t){t===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(t){t===!0&&this.pmremVersion++}};Qe.DEFAULT_IMAGE=null;Qe.DEFAULT_MAPPING=Wc;Qe.DEFAULT_ANISOTROPY=1;var Te=class s{constructor(t=0,e=0,n=0,i=1){s.prototype.isVector4=!0,this.x=t,this.y=e,this.z=n,this.w=i}get width(){return this.z}set width(t){this.z=t}get height(){return this.w}set height(t){this.w=t}set(t,e,n,i){return this.x=t,this.y=e,this.z=n,this.w=i,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this.w=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setW(t){return this.w=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;case 3:this.w=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this.w=t.w!==void 0?t.w:1,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this.w+=t.w,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this.w+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this.w=t.w+e.w,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this.w+=t.w*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this.w-=t.w,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this.w-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this.w=t.w-e.w,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this.w*=t.w,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this.w*=t,this}applyMatrix4(t){let e=this.x,n=this.y,i=this.z,r=this.w,a=t.elements;return this.x=a[0]*e+a[4]*n+a[8]*i+a[12]*r,this.y=a[1]*e+a[5]*n+a[9]*i+a[13]*r,this.z=a[2]*e+a[6]*n+a[10]*i+a[14]*r,this.w=a[3]*e+a[7]*n+a[11]*i+a[15]*r,this}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this.w/=t.w,this}divideScalar(t){return this.multiplyScalar(1/t)}setAxisAngleFromQuaternion(t){this.w=2*Math.acos(t.w);let e=Math.sqrt(1-t.w*t.w);return e<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=t.x/e,this.y=t.y/e,this.z=t.z/e),this}setAxisAngleFromRotationMatrix(t){let e,n,i,r,l=t.elements,c=l[0],h=l[4],u=l[8],d=l[1],f=l[5],v=l[9],_=l[2],g=l[6],p=l[10];if(Math.abs(h-d)<.01&&Math.abs(u-_)<.01&&Math.abs(v-g)<.01){if(Math.abs(h+d)<.1&&Math.abs(u+_)<.1&&Math.abs(v+g)<.1&&Math.abs(c+f+p-3)<.1)return this.set(1,0,0,0),this;e=Math.PI;let M=(c+1)/2,y=(f+1)/2,A=(p+1)/2,C=(h+d)/4,R=(u+_)/4,D=(v+g)/4;return M>y&&M>A?M<.01?(n=0,i=.707106781,r=.707106781):(n=Math.sqrt(M),i=C/n,r=R/n):y>A?y<.01?(n=.707106781,i=0,r=.707106781):(i=Math.sqrt(y),n=C/i,r=D/i):A<.01?(n=.707106781,i=.707106781,r=0):(r=Math.sqrt(A),n=R/r,i=D/r),this.set(n,i,r,e),this}let S=Math.sqrt((g-v)*(g-v)+(u-_)*(u-_)+(d-h)*(d-h));return Math.abs(S)<.001&&(S=1),this.x=(g-v)/S,this.y=(u-_)/S,this.z=(d-h)/S,this.w=Math.acos((c+f+p-1)/2),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this.w=e[15],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this.w=Math.min(this.w,t.w),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this.w=Math.max(this.w,t.w),this}clamp(t,e){return this.x=oe(this.x,t.x,e.x),this.y=oe(this.y,t.y,e.y),this.z=oe(this.z,t.z,e.z),this.w=oe(this.w,t.w,e.w),this}clampScalar(t,e){return this.x=oe(this.x,t,e),this.y=oe(this.y,t,e),this.z=oe(this.z,t,e),this.w=oe(this.w,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(oe(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z+this.w*t.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this.w+=(t.w-this.w)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this.w=t.w+(e.w-t.w)*n,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z&&t.w===this.w}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this.w=t[e+3],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t[e+3]=this.w,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this.w=t.getW(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},_o=class extends bi{constructor(t=1,e=1,n={}){super(),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:Ke,depthBuffer:!0,stencilBuffer:!1,resolveDepthBuffer:!0,resolveStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1},n),this.isRenderTarget=!0,this.width=t,this.height=e,this.depth=n.depth,this.scissor=new Te(0,0,t,e),this.scissorTest=!1,this.viewport=new Te(0,0,t,e);let i={width:t,height:e,depth:n.depth},r=new Qe(i);this.textures=[];let a=n.count;for(let o=0;o<a;o++)this.textures[o]=r.clone(),this.textures[o].isRenderTargetTexture=!0,this.textures[o].renderTarget=this;this._setTextureOptions(n),this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this._depthTexture=null,this.depthTexture=n.depthTexture,this.samples=n.samples,this.multiview=n.multiview}_setTextureOptions(t={}){let e={minFilter:Ke,generateMipmaps:!1,flipY:!1,internalFormat:null};t.mapping!==void 0&&(e.mapping=t.mapping),t.wrapS!==void 0&&(e.wrapS=t.wrapS),t.wrapT!==void 0&&(e.wrapT=t.wrapT),t.wrapR!==void 0&&(e.wrapR=t.wrapR),t.magFilter!==void 0&&(e.magFilter=t.magFilter),t.minFilter!==void 0&&(e.minFilter=t.minFilter),t.format!==void 0&&(e.format=t.format),t.type!==void 0&&(e.type=t.type),t.anisotropy!==void 0&&(e.anisotropy=t.anisotropy),t.colorSpace!==void 0&&(e.colorSpace=t.colorSpace),t.flipY!==void 0&&(e.flipY=t.flipY),t.generateMipmaps!==void 0&&(e.generateMipmaps=t.generateMipmaps),t.internalFormat!==void 0&&(e.internalFormat=t.internalFormat);for(let n=0;n<this.textures.length;n++)this.textures[n].setValues(e)}get texture(){return this.textures[0]}set texture(t){this.textures[0]=t}set depthTexture(t){this._depthTexture!==null&&(this._depthTexture.renderTarget=null),t!==null&&(t.renderTarget=this),this._depthTexture=t}get depthTexture(){return this._depthTexture}setSize(t,e,n=1){if(this.width!==t||this.height!==e||this.depth!==n){this.width=t,this.height=e,this.depth=n;for(let i=0,r=this.textures.length;i<r;i++)this.textures[i].image.width=t,this.textures[i].image.height=e,this.textures[i].image.depth=n,this.textures[i].isArrayTexture=this.textures[i].image.depth>1;this.dispose()}this.viewport.set(0,0,t,e),this.scissor.set(0,0,t,e)}clone(){return new this.constructor().copy(this)}copy(t){this.width=t.width,this.height=t.height,this.depth=t.depth,this.scissor.copy(t.scissor),this.scissorTest=t.scissorTest,this.viewport.copy(t.viewport),this.textures.length=0;for(let e=0,n=t.textures.length;e<n;e++){this.textures[e]=t.textures[e].clone(),this.textures[e].isRenderTargetTexture=!0,this.textures[e].renderTarget=this;let i=Object.assign({},t.textures[e].image);this.textures[e].source=new Xs(i)}return this.depthBuffer=t.depthBuffer,this.stencilBuffer=t.stencilBuffer,this.resolveDepthBuffer=t.resolveDepthBuffer,this.resolveStencilBuffer=t.resolveStencilBuffer,t.depthTexture!==null&&(this.depthTexture=t.depthTexture.clone()),this.samples=t.samples,this}dispose(){this.dispatchEvent({type:"dispose"})}},ln=class extends _o{constructor(t=1,e=1,n={}){super(t,e,n),this.isWebGLRenderTarget=!0}},Ir=class extends Qe{constructor(t=null,e=1,n=1,i=1){super(null),this.isDataArrayTexture=!0,this.image={data:t,width:e,height:n,depth:i},this.magFilter=Sn,this.minFilter=Sn,this.wrapR=si,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}addLayerUpdate(t){this.layerUpdates.add(t)}clearLayerUpdates(){this.layerUpdates.clear()}};var Mo=class extends Qe{constructor(t=null,e=1,n=1,i=1){super(null),this.isData3DTexture=!0,this.image={data:t,width:e,height:n,depth:i},this.magFilter=Sn,this.minFilter=Sn,this.wrapR=si,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var ai=class{constructor(t=new H(1/0,1/0,1/0),e=new H(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=t,this.max=e}set(t,e){return this.min.copy(t),this.max.copy(e),this}setFromArray(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e+=3)this.expandByPoint(qn.fromArray(t,e));return this}setFromBufferAttribute(t){this.makeEmpty();for(let e=0,n=t.count;e<n;e++)this.expandByPoint(qn.fromBufferAttribute(t,e));return this}setFromPoints(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e++)this.expandByPoint(t[e]);return this}setFromCenterAndSize(t,e){let n=qn.copy(e).multiplyScalar(.5);return this.min.copy(t).sub(n),this.max.copy(t).add(n),this}setFromObject(t,e=!1){return this.makeEmpty(),this.expandByObject(t,e)}clone(){return new this.constructor().copy(this)}copy(t){return this.min.copy(t.min),this.max.copy(t.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(t){return this.isEmpty()?t.set(0,0,0):t.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(t){return this.isEmpty()?t.set(0,0,0):t.subVectors(this.max,this.min)}expandByPoint(t){return this.min.min(t),this.max.max(t),this}expandByVector(t){return this.min.sub(t),this.max.add(t),this}expandByScalar(t){return this.min.addScalar(-t),this.max.addScalar(t),this}expandByObject(t,e=!1){t.updateWorldMatrix(!1,!1);let n=t.geometry;if(n!==void 0){let r=n.getAttribute("position");if(e===!0&&r!==void 0&&t.isInstancedMesh!==!0)for(let a=0,o=r.count;a<o;a++)t.isMesh===!0?t.getVertexPosition(a,qn):qn.fromBufferAttribute(r,a),qn.applyMatrix4(t.matrixWorld),this.expandByPoint(qn);else t.boundingBox!==void 0?(t.boundingBox===null&&t.computeBoundingBox(),Wa.copy(t.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),Wa.copy(n.boundingBox)),Wa.applyMatrix4(t.matrixWorld),this.union(Wa)}let i=t.children;for(let r=0,a=i.length;r<a;r++)this.expandByObject(i[r],e);return this}containsPoint(t){return t.x>=this.min.x&&t.x<=this.max.x&&t.y>=this.min.y&&t.y<=this.max.y&&t.z>=this.min.z&&t.z<=this.max.z}containsBox(t){return this.min.x<=t.min.x&&t.max.x<=this.max.x&&this.min.y<=t.min.y&&t.max.y<=this.max.y&&this.min.z<=t.min.z&&t.max.z<=this.max.z}getParameter(t,e){return e.set((t.x-this.min.x)/(this.max.x-this.min.x),(t.y-this.min.y)/(this.max.y-this.min.y),(t.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(t){return t.max.x>=this.min.x&&t.min.x<=this.max.x&&t.max.y>=this.min.y&&t.min.y<=this.max.y&&t.max.z>=this.min.z&&t.min.z<=this.max.z}intersectsSphere(t){return this.clampPoint(t.center,qn),qn.distanceToSquared(t.center)<=t.radius*t.radius}intersectsPlane(t){let e,n;return t.normal.x>0?(e=t.normal.x*this.min.x,n=t.normal.x*this.max.x):(e=t.normal.x*this.max.x,n=t.normal.x*this.min.x),t.normal.y>0?(e+=t.normal.y*this.min.y,n+=t.normal.y*this.max.y):(e+=t.normal.y*this.max.y,n+=t.normal.y*this.min.y),t.normal.z>0?(e+=t.normal.z*this.min.z,n+=t.normal.z*this.max.z):(e+=t.normal.z*this.max.z,n+=t.normal.z*this.min.z),e<=-t.constant&&n>=-t.constant}intersectsTriangle(t){if(this.isEmpty())return!1;this.getCenter(gr),Xa.subVectors(this.max,gr),Ts.subVectors(t.a,gr),As.subVectors(t.b,gr),Rs.subVectors(t.c,gr),Oi.subVectors(As,Ts),Bi.subVectors(Rs,As),Qi.subVectors(Ts,Rs);let e=[0,-Oi.z,Oi.y,0,-Bi.z,Bi.y,0,-Qi.z,Qi.y,Oi.z,0,-Oi.x,Bi.z,0,-Bi.x,Qi.z,0,-Qi.x,-Oi.y,Oi.x,0,-Bi.y,Bi.x,0,-Qi.y,Qi.x,0];return!sc(e,Ts,As,Rs,Xa)||(e=[1,0,0,0,1,0,0,0,1],!sc(e,Ts,As,Rs,Xa))?!1:(qa.crossVectors(Oi,Bi),e=[qa.x,qa.y,qa.z],sc(e,Ts,As,Rs,Xa))}clampPoint(t,e){return e.copy(t).clamp(this.min,this.max)}distanceToPoint(t){return this.clampPoint(t,qn).distanceTo(t)}getBoundingSphere(t){return this.isEmpty()?t.makeEmpty():(this.getCenter(t.center),t.radius=this.getSize(qn).length()*.5),t}intersect(t){return this.min.max(t.min),this.max.min(t.max),this.isEmpty()&&this.makeEmpty(),this}union(t){return this.min.min(t.min),this.max.max(t.max),this}applyMatrix4(t){return this.isEmpty()?this:(gi[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(t),gi[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(t),gi[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(t),gi[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(t),gi[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(t),gi[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(t),gi[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(t),gi[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(t),this.setFromPoints(gi),this)}translate(t){return this.min.add(t),this.max.add(t),this}equals(t){return t.min.equals(this.min)&&t.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(t){return this.min.fromArray(t.min),this.max.fromArray(t.max),this}},gi=[new H,new H,new H,new H,new H,new H,new H,new H],qn=new H,Wa=new ai,Ts=new H,As=new H,Rs=new H,Oi=new H,Bi=new H,Qi=new H,gr=new H,Xa=new H,qa=new H,ji=new H;function sc(s,t,e,n,i){for(let r=0,a=s.length-3;r<=a;r+=3){ji.fromArray(s,r);let o=i.x*Math.abs(ji.x)+i.y*Math.abs(ji.y)+i.z*Math.abs(ji.z),l=t.dot(ji),c=e.dot(ji),h=n.dot(ji);if(Math.max(-Math.max(l,c,h),Math.min(l,c,h))>o)return!1}return!0}var Yf=new ai,vr=new H,rc=new H,Ti=class{constructor(t=new H,e=-1){this.isSphere=!0,this.center=t,this.radius=e}set(t,e){return this.center.copy(t),this.radius=e,this}setFromPoints(t,e){let n=this.center;e!==void 0?n.copy(e):Yf.setFromPoints(t).getCenter(n);let i=0;for(let r=0,a=t.length;r<a;r++)i=Math.max(i,n.distanceToSquared(t[r]));return this.radius=Math.sqrt(i),this}copy(t){return this.center.copy(t.center),this.radius=t.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(t){return t.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(t){return t.distanceTo(this.center)-this.radius}intersectsSphere(t){let e=this.radius+t.radius;return t.center.distanceToSquared(this.center)<=e*e}intersectsBox(t){return t.intersectsSphere(this)}intersectsPlane(t){return Math.abs(t.distanceToPoint(this.center))<=this.radius}clampPoint(t,e){let n=this.center.distanceToSquared(t);return e.copy(t),n>this.radius*this.radius&&(e.sub(this.center).normalize(),e.multiplyScalar(this.radius).add(this.center)),e}getBoundingBox(t){return this.isEmpty()?(t.makeEmpty(),t):(t.set(this.center,this.center),t.expandByScalar(this.radius),t)}applyMatrix4(t){return this.center.applyMatrix4(t),this.radius=this.radius*t.getMaxScaleOnAxis(),this}translate(t){return this.center.add(t),this}expandByPoint(t){if(this.isEmpty())return this.center.copy(t),this.radius=0,this;vr.subVectors(t,this.center);let e=vr.lengthSq();if(e>this.radius*this.radius){let n=Math.sqrt(e),i=(n-this.radius)*.5;this.center.addScaledVector(vr,i/n),this.radius+=i}return this}union(t){return t.isEmpty()?this:this.isEmpty()?(this.copy(t),this):(this.center.equals(t.center)===!0?this.radius=Math.max(this.radius,t.radius):(rc.subVectors(t.center,this.center).setLength(t.radius),this.expandByPoint(vr.copy(t.center).add(rc)),this.expandByPoint(vr.copy(t.center).sub(rc))),this)}equals(t){return t.center.equals(this.center)&&t.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(t){return this.radius=t.radius,this.center.fromArray(t.center),this}},vi=new H,ac=new H,Ya=new H,Hi=new H,oc=new H,Za=new H,lc=new H,Pr=class{constructor(t=new H,e=new H(0,0,-1)){this.origin=t,this.direction=e}set(t,e){return this.origin.copy(t),this.direction.copy(e),this}copy(t){return this.origin.copy(t.origin),this.direction.copy(t.direction),this}at(t,e){return e.copy(this.origin).addScaledVector(this.direction,t)}lookAt(t){return this.direction.copy(t).sub(this.origin).normalize(),this}recast(t){return this.origin.copy(this.at(t,vi)),this}closestPointToPoint(t,e){e.subVectors(t,this.origin);let n=e.dot(this.direction);return n<0?e.copy(this.origin):e.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(t){return Math.sqrt(this.distanceSqToPoint(t))}distanceSqToPoint(t){let e=vi.subVectors(t,this.origin).dot(this.direction);return e<0?this.origin.distanceToSquared(t):(vi.copy(this.origin).addScaledVector(this.direction,e),vi.distanceToSquared(t))}distanceSqToSegment(t,e,n,i){ac.copy(t).add(e).multiplyScalar(.5),Ya.copy(e).sub(t).normalize(),Hi.copy(this.origin).sub(ac);let r=t.distanceTo(e)*.5,a=-this.direction.dot(Ya),o=Hi.dot(this.direction),l=-Hi.dot(Ya),c=Hi.lengthSq(),h=Math.abs(1-a*a),u,d,f,v;if(h>0)if(u=a*l-o,d=a*o-l,v=r*h,u>=0)if(d>=-v)if(d<=v){let _=1/h;u*=_,d*=_,f=u*(u+a*d+2*o)+d*(a*u+d+2*l)+c}else d=r,u=Math.max(0,-(a*d+o)),f=-u*u+d*(d+2*l)+c;else d=-r,u=Math.max(0,-(a*d+o)),f=-u*u+d*(d+2*l)+c;else d<=-v?(u=Math.max(0,-(-a*r+o)),d=u>0?-r:Math.min(Math.max(-r,-l),r),f=-u*u+d*(d+2*l)+c):d<=v?(u=0,d=Math.min(Math.max(-r,-l),r),f=d*(d+2*l)+c):(u=Math.max(0,-(a*r+o)),d=u>0?r:Math.min(Math.max(-r,-l),r),f=-u*u+d*(d+2*l)+c);else d=a>0?-r:r,u=Math.max(0,-(a*d+o)),f=-u*u+d*(d+2*l)+c;return n&&n.copy(this.origin).addScaledVector(this.direction,u),i&&i.copy(ac).addScaledVector(Ya,d),f}intersectSphere(t,e){vi.subVectors(t.center,this.origin);let n=vi.dot(this.direction),i=vi.dot(vi)-n*n,r=t.radius*t.radius;if(i>r)return null;let a=Math.sqrt(r-i),o=n-a,l=n+a;return l<0?null:o<0?this.at(l,e):this.at(o,e)}intersectsSphere(t){return t.radius<0?!1:this.distanceSqToPoint(t.center)<=t.radius*t.radius}distanceToPlane(t){let e=t.normal.dot(this.direction);if(e===0)return t.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(t.normal)+t.constant)/e;return n>=0?n:null}intersectPlane(t,e){let n=this.distanceToPlane(t);return n===null?null:this.at(n,e)}intersectsPlane(t){let e=t.distanceToPoint(this.origin);return e===0||t.normal.dot(this.direction)*e<0}intersectBox(t,e){let n,i,r,a,o,l,c=1/this.direction.x,h=1/this.direction.y,u=1/this.direction.z,d=this.origin;return c>=0?(n=(t.min.x-d.x)*c,i=(t.max.x-d.x)*c):(n=(t.max.x-d.x)*c,i=(t.min.x-d.x)*c),h>=0?(r=(t.min.y-d.y)*h,a=(t.max.y-d.y)*h):(r=(t.max.y-d.y)*h,a=(t.min.y-d.y)*h),n>a||r>i||((r>n||isNaN(n))&&(n=r),(a<i||isNaN(i))&&(i=a),u>=0?(o=(t.min.z-d.z)*u,l=(t.max.z-d.z)*u):(o=(t.max.z-d.z)*u,l=(t.min.z-d.z)*u),n>l||o>i)||((o>n||n!==n)&&(n=o),(l<i||i!==i)&&(i=l),i<0)?null:this.at(n>=0?n:i,e)}intersectsBox(t){return this.intersectBox(t,vi)!==null}intersectTriangle(t,e,n,i,r){oc.subVectors(e,t),Za.subVectors(n,t),lc.crossVectors(oc,Za);let a=this.direction.dot(lc),o;if(a>0){if(i)return null;o=1}else if(a<0)o=-1,a=-a;else return null;Hi.subVectors(this.origin,t);let l=o*this.direction.dot(Za.crossVectors(Hi,Za));if(l<0)return null;let c=o*this.direction.dot(oc.cross(Hi));if(c<0||l+c>a)return null;let h=-o*Hi.dot(lc);return h<0?null:this.at(h/a,r)}applyMatrix4(t){return this.origin.applyMatrix4(t),this.direction.transformDirection(t),this}equals(t){return t.origin.equals(this.origin)&&t.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},ge=class s{constructor(t,e,n,i,r,a,o,l,c,h,u,d,f,v,_,g){s.prototype.isMatrix4=!0,this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],t!==void 0&&this.set(t,e,n,i,r,a,o,l,c,h,u,d,f,v,_,g)}set(t,e,n,i,r,a,o,l,c,h,u,d,f,v,_,g){let p=this.elements;return p[0]=t,p[4]=e,p[8]=n,p[12]=i,p[1]=r,p[5]=a,p[9]=o,p[13]=l,p[2]=c,p[6]=h,p[10]=u,p[14]=d,p[3]=f,p[7]=v,p[11]=_,p[15]=g,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new s().fromArray(this.elements)}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],e[9]=n[9],e[10]=n[10],e[11]=n[11],e[12]=n[12],e[13]=n[13],e[14]=n[14],e[15]=n[15],this}copyPosition(t){let e=this.elements,n=t.elements;return e[12]=n[12],e[13]=n[13],e[14]=n[14],this}setFromMatrix3(t){let e=t.elements;return this.set(e[0],e[3],e[6],0,e[1],e[4],e[7],0,e[2],e[5],e[8],0,0,0,0,1),this}extractBasis(t,e,n){return t.setFromMatrixColumn(this,0),e.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this}makeBasis(t,e,n){return this.set(t.x,e.x,n.x,0,t.y,e.y,n.y,0,t.z,e.z,n.z,0,0,0,0,1),this}extractRotation(t){let e=this.elements,n=t.elements,i=1/Cs.setFromMatrixColumn(t,0).length(),r=1/Cs.setFromMatrixColumn(t,1).length(),a=1/Cs.setFromMatrixColumn(t,2).length();return e[0]=n[0]*i,e[1]=n[1]*i,e[2]=n[2]*i,e[3]=0,e[4]=n[4]*r,e[5]=n[5]*r,e[6]=n[6]*r,e[7]=0,e[8]=n[8]*a,e[9]=n[9]*a,e[10]=n[10]*a,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromEuler(t){let e=this.elements,n=t.x,i=t.y,r=t.z,a=Math.cos(n),o=Math.sin(n),l=Math.cos(i),c=Math.sin(i),h=Math.cos(r),u=Math.sin(r);if(t.order==="XYZ"){let d=a*h,f=a*u,v=o*h,_=o*u;e[0]=l*h,e[4]=-l*u,e[8]=c,e[1]=f+v*c,e[5]=d-_*c,e[9]=-o*l,e[2]=_-d*c,e[6]=v+f*c,e[10]=a*l}else if(t.order==="YXZ"){let d=l*h,f=l*u,v=c*h,_=c*u;e[0]=d+_*o,e[4]=v*o-f,e[8]=a*c,e[1]=a*u,e[5]=a*h,e[9]=-o,e[2]=f*o-v,e[6]=_+d*o,e[10]=a*l}else if(t.order==="ZXY"){let d=l*h,f=l*u,v=c*h,_=c*u;e[0]=d-_*o,e[4]=-a*u,e[8]=v+f*o,e[1]=f+v*o,e[5]=a*h,e[9]=_-d*o,e[2]=-a*c,e[6]=o,e[10]=a*l}else if(t.order==="ZYX"){let d=a*h,f=a*u,v=o*h,_=o*u;e[0]=l*h,e[4]=v*c-f,e[8]=d*c+_,e[1]=l*u,e[5]=_*c+d,e[9]=f*c-v,e[2]=-c,e[6]=o*l,e[10]=a*l}else if(t.order==="YZX"){let d=a*l,f=a*c,v=o*l,_=o*c;e[0]=l*h,e[4]=_-d*u,e[8]=v*u+f,e[1]=u,e[5]=a*h,e[9]=-o*h,e[2]=-c*h,e[6]=f*u+v,e[10]=d-_*u}else if(t.order==="XZY"){let d=a*l,f=a*c,v=o*l,_=o*c;e[0]=l*h,e[4]=-u,e[8]=c*h,e[1]=d*u+_,e[5]=a*h,e[9]=f*u-v,e[2]=v*u-f,e[6]=o*h,e[10]=_*u+d}return e[3]=0,e[7]=0,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromQuaternion(t){return this.compose(Zf,t,$f)}lookAt(t,e,n){let i=this.elements;return An.subVectors(t,e),An.lengthSq()===0&&(An.z=1),An.normalize(),zi.crossVectors(n,An),zi.lengthSq()===0&&(Math.abs(n.z)===1?An.x+=1e-4:An.z+=1e-4,An.normalize(),zi.crossVectors(n,An)),zi.normalize(),$a.crossVectors(An,zi),i[0]=zi.x,i[4]=$a.x,i[8]=An.x,i[1]=zi.y,i[5]=$a.y,i[9]=An.y,i[2]=zi.z,i[6]=$a.z,i[10]=An.z,this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,i=e.elements,r=this.elements,a=n[0],o=n[4],l=n[8],c=n[12],h=n[1],u=n[5],d=n[9],f=n[13],v=n[2],_=n[6],g=n[10],p=n[14],S=n[3],M=n[7],y=n[11],A=n[15],C=i[0],R=i[4],D=i[8],T=i[12],w=i[1],U=i[5],B=i[9],k=i[13],V=i[2],Z=i[6],G=i[10],et=i[14],X=i[3],ut=i[7],ft=i[11],At=i[15];return r[0]=a*C+o*w+l*V+c*X,r[4]=a*R+o*U+l*Z+c*ut,r[8]=a*D+o*B+l*G+c*ft,r[12]=a*T+o*k+l*et+c*At,r[1]=h*C+u*w+d*V+f*X,r[5]=h*R+u*U+d*Z+f*ut,r[9]=h*D+u*B+d*G+f*ft,r[13]=h*T+u*k+d*et+f*At,r[2]=v*C+_*w+g*V+p*X,r[6]=v*R+_*U+g*Z+p*ut,r[10]=v*D+_*B+g*G+p*ft,r[14]=v*T+_*k+g*et+p*At,r[3]=S*C+M*w+y*V+A*X,r[7]=S*R+M*U+y*Z+A*ut,r[11]=S*D+M*B+y*G+A*ft,r[15]=S*T+M*k+y*et+A*At,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[4]*=t,e[8]*=t,e[12]*=t,e[1]*=t,e[5]*=t,e[9]*=t,e[13]*=t,e[2]*=t,e[6]*=t,e[10]*=t,e[14]*=t,e[3]*=t,e[7]*=t,e[11]*=t,e[15]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[4],i=t[8],r=t[12],a=t[1],o=t[5],l=t[9],c=t[13],h=t[2],u=t[6],d=t[10],f=t[14],v=t[3],_=t[7],g=t[11],p=t[15];return v*(+r*l*u-i*c*u-r*o*d+n*c*d+i*o*f-n*l*f)+_*(+e*l*f-e*c*d+r*a*d-i*a*f+i*c*h-r*l*h)+g*(+e*c*u-e*o*f-r*a*u+n*a*f+r*o*h-n*c*h)+p*(-i*o*h-e*l*u+e*o*d+i*a*u-n*a*d+n*l*h)}transpose(){let t=this.elements,e;return e=t[1],t[1]=t[4],t[4]=e,e=t[2],t[2]=t[8],t[8]=e,e=t[6],t[6]=t[9],t[9]=e,e=t[3],t[3]=t[12],t[12]=e,e=t[7],t[7]=t[13],t[13]=e,e=t[11],t[11]=t[14],t[14]=e,this}setPosition(t,e,n){let i=this.elements;return t.isVector3?(i[12]=t.x,i[13]=t.y,i[14]=t.z):(i[12]=t,i[13]=e,i[14]=n),this}invert(){let t=this.elements,e=t[0],n=t[1],i=t[2],r=t[3],a=t[4],o=t[5],l=t[6],c=t[7],h=t[8],u=t[9],d=t[10],f=t[11],v=t[12],_=t[13],g=t[14],p=t[15],S=u*g*c-_*d*c+_*l*f-o*g*f-u*l*p+o*d*p,M=v*d*c-h*g*c-v*l*f+a*g*f+h*l*p-a*d*p,y=h*_*c-v*u*c+v*o*f-a*_*f-h*o*p+a*u*p,A=v*u*l-h*_*l-v*o*d+a*_*d+h*o*g-a*u*g,C=e*S+n*M+i*y+r*A;if(C===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let R=1/C;return t[0]=S*R,t[1]=(_*d*r-u*g*r-_*i*f+n*g*f+u*i*p-n*d*p)*R,t[2]=(o*g*r-_*l*r+_*i*c-n*g*c-o*i*p+n*l*p)*R,t[3]=(u*l*r-o*d*r-u*i*c+n*d*c+o*i*f-n*l*f)*R,t[4]=M*R,t[5]=(h*g*r-v*d*r+v*i*f-e*g*f-h*i*p+e*d*p)*R,t[6]=(v*l*r-a*g*r-v*i*c+e*g*c+a*i*p-e*l*p)*R,t[7]=(a*d*r-h*l*r+h*i*c-e*d*c-a*i*f+e*l*f)*R,t[8]=y*R,t[9]=(v*u*r-h*_*r-v*n*f+e*_*f+h*n*p-e*u*p)*R,t[10]=(a*_*r-v*o*r+v*n*c-e*_*c-a*n*p+e*o*p)*R,t[11]=(h*o*r-a*u*r-h*n*c+e*u*c+a*n*f-e*o*f)*R,t[12]=A*R,t[13]=(h*_*i-v*u*i+v*n*d-e*_*d-h*n*g+e*u*g)*R,t[14]=(v*o*i-a*_*i-v*n*l+e*_*l+a*n*g-e*o*g)*R,t[15]=(a*u*i-h*o*i+h*n*l-e*u*l-a*n*d+e*o*d)*R,this}scale(t){let e=this.elements,n=t.x,i=t.y,r=t.z;return e[0]*=n,e[4]*=i,e[8]*=r,e[1]*=n,e[5]*=i,e[9]*=r,e[2]*=n,e[6]*=i,e[10]*=r,e[3]*=n,e[7]*=i,e[11]*=r,this}getMaxScaleOnAxis(){let t=this.elements,e=t[0]*t[0]+t[1]*t[1]+t[2]*t[2],n=t[4]*t[4]+t[5]*t[5]+t[6]*t[6],i=t[8]*t[8]+t[9]*t[9]+t[10]*t[10];return Math.sqrt(Math.max(e,n,i))}makeTranslation(t,e,n){return t.isVector3?this.set(1,0,0,t.x,0,1,0,t.y,0,0,1,t.z,0,0,0,1):this.set(1,0,0,t,0,1,0,e,0,0,1,n,0,0,0,1),this}makeRotationX(t){let e=Math.cos(t),n=Math.sin(t);return this.set(1,0,0,0,0,e,-n,0,0,n,e,0,0,0,0,1),this}makeRotationY(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,0,n,0,0,1,0,0,-n,0,e,0,0,0,0,1),this}makeRotationZ(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,0,n,e,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(t,e){let n=Math.cos(e),i=Math.sin(e),r=1-n,a=t.x,o=t.y,l=t.z,c=r*a,h=r*o;return this.set(c*a+n,c*o-i*l,c*l+i*o,0,c*o+i*l,h*o+n,h*l-i*a,0,c*l-i*o,h*l+i*a,r*l*l+n,0,0,0,0,1),this}makeScale(t,e,n){return this.set(t,0,0,0,0,e,0,0,0,0,n,0,0,0,0,1),this}makeShear(t,e,n,i,r,a){return this.set(1,n,r,0,t,1,a,0,e,i,1,0,0,0,0,1),this}compose(t,e,n){let i=this.elements,r=e._x,a=e._y,o=e._z,l=e._w,c=r+r,h=a+a,u=o+o,d=r*c,f=r*h,v=r*u,_=a*h,g=a*u,p=o*u,S=l*c,M=l*h,y=l*u,A=n.x,C=n.y,R=n.z;return i[0]=(1-(_+p))*A,i[1]=(f+y)*A,i[2]=(v-M)*A,i[3]=0,i[4]=(f-y)*C,i[5]=(1-(d+p))*C,i[6]=(g+S)*C,i[7]=0,i[8]=(v+M)*R,i[9]=(g-S)*R,i[10]=(1-(d+_))*R,i[11]=0,i[12]=t.x,i[13]=t.y,i[14]=t.z,i[15]=1,this}decompose(t,e,n){let i=this.elements,r=Cs.set(i[0],i[1],i[2]).length(),a=Cs.set(i[4],i[5],i[6]).length(),o=Cs.set(i[8],i[9],i[10]).length();this.determinant()<0&&(r=-r),t.x=i[12],t.y=i[13],t.z=i[14],Yn.copy(this);let c=1/r,h=1/a,u=1/o;return Yn.elements[0]*=c,Yn.elements[1]*=c,Yn.elements[2]*=c,Yn.elements[4]*=h,Yn.elements[5]*=h,Yn.elements[6]*=h,Yn.elements[8]*=u,Yn.elements[9]*=u,Yn.elements[10]*=u,e.setFromRotationMatrix(Yn),n.x=r,n.y=a,n.z=o,this}makePerspective(t,e,n,i,r,a,o=$n,l=!1){let c=this.elements,h=2*r/(e-t),u=2*r/(n-i),d=(e+t)/(e-t),f=(n+i)/(n-i),v,_;if(l)v=r/(a-r),_=a*r/(a-r);else if(o===$n)v=-(a+r)/(a-r),_=-2*a*r/(a-r);else if(o===Rr)v=-a/(a-r),_=-a*r/(a-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return c[0]=h,c[4]=0,c[8]=d,c[12]=0,c[1]=0,c[5]=u,c[9]=f,c[13]=0,c[2]=0,c[6]=0,c[10]=v,c[14]=_,c[3]=0,c[7]=0,c[11]=-1,c[15]=0,this}makeOrthographic(t,e,n,i,r,a,o=$n,l=!1){let c=this.elements,h=2/(e-t),u=2/(n-i),d=-(e+t)/(e-t),f=-(n+i)/(n-i),v,_;if(l)v=1/(a-r),_=a/(a-r);else if(o===$n)v=-2/(a-r),_=-(a+r)/(a-r);else if(o===Rr)v=-1/(a-r),_=-r/(a-r);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return c[0]=h,c[4]=0,c[8]=0,c[12]=d,c[1]=0,c[5]=u,c[9]=0,c[13]=f,c[2]=0,c[6]=0,c[10]=v,c[14]=_,c[3]=0,c[7]=0,c[11]=0,c[15]=1,this}equals(t){let e=this.elements,n=t.elements;for(let i=0;i<16;i++)if(e[i]!==n[i])return!1;return!0}fromArray(t,e=0){for(let n=0;n<16;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t[e+9]=n[9],t[e+10]=n[10],t[e+11]=n[11],t[e+12]=n[12],t[e+13]=n[13],t[e+14]=n[14],t[e+15]=n[15],t}},Cs=new H,Yn=new ge,Zf=new H(0,0,0),$f=new H(1,1,1),zi=new H,$a=new H,An=new H,Ph=new ge,Lh=new En,Cn=class s{constructor(t=0,e=0,n=0,i=s.DEFAULT_ORDER){this.isEuler=!0,this._x=t,this._y=e,this._z=n,this._order=i}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get order(){return this._order}set order(t){this._order=t,this._onChangeCallback()}set(t,e,n,i=this._order){return this._x=t,this._y=e,this._z=n,this._order=i,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(t){return this._x=t._x,this._y=t._y,this._z=t._z,this._order=t._order,this._onChangeCallback(),this}setFromRotationMatrix(t,e=this._order,n=!0){let i=t.elements,r=i[0],a=i[4],o=i[8],l=i[1],c=i[5],h=i[9],u=i[2],d=i[6],f=i[10];switch(e){case"XYZ":this._y=Math.asin(oe(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-h,f),this._z=Math.atan2(-a,r)):(this._x=Math.atan2(d,c),this._z=0);break;case"YXZ":this._x=Math.asin(-oe(h,-1,1)),Math.abs(h)<.9999999?(this._y=Math.atan2(o,f),this._z=Math.atan2(l,c)):(this._y=Math.atan2(-u,r),this._z=0);break;case"ZXY":this._x=Math.asin(oe(d,-1,1)),Math.abs(d)<.9999999?(this._y=Math.atan2(-u,f),this._z=Math.atan2(-a,c)):(this._y=0,this._z=Math.atan2(l,r));break;case"ZYX":this._y=Math.asin(-oe(u,-1,1)),Math.abs(u)<.9999999?(this._x=Math.atan2(d,f),this._z=Math.atan2(l,r)):(this._x=0,this._z=Math.atan2(-a,c));break;case"YZX":this._z=Math.asin(oe(l,-1,1)),Math.abs(l)<.9999999?(this._x=Math.atan2(-h,c),this._y=Math.atan2(-u,r)):(this._x=0,this._y=Math.atan2(o,f));break;case"XZY":this._z=Math.asin(-oe(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(d,c),this._y=Math.atan2(o,r)):(this._x=Math.atan2(-h,f),this._y=0);break;default:console.warn("THREE.Euler: .setFromRotationMatrix() encountered an unknown order: "+e)}return this._order=e,n===!0&&this._onChangeCallback(),this}setFromQuaternion(t,e,n){return Ph.makeRotationFromQuaternion(t),this.setFromRotationMatrix(Ph,e,n)}setFromVector3(t,e=this._order){return this.set(t.x,t.y,t.z,e)}reorder(t){return Lh.setFromEuler(this),this.setFromQuaternion(Lh,t)}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._order===this._order}fromArray(t){return this._x=t[0],this._y=t[1],this._z=t[2],t[3]!==void 0&&(this._order=t[3]),this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._order,t}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};Cn.DEFAULT_ORDER="XYZ";var Lr=class{constructor(){this.mask=1}set(t){this.mask=(1<<t|0)>>>0}enable(t){this.mask|=1<<t|0}enableAll(){this.mask=-1}toggle(t){this.mask^=1<<t|0}disable(t){this.mask&=~(1<<t|0)}disableAll(){this.mask=0}test(t){return(this.mask&t.mask)!==0}isEnabled(t){return(this.mask&(1<<t|0))!==0}},Jf=0,Dh=new H,Is=new En,xi=new ge,Ja=new H,xr=new H,Kf=new H,Qf=new En,Uh=new H(1,0,0),Nh=new H(0,1,0),Fh=new H(0,0,1),Oh={type:"added"},jf={type:"removed"},Ps={type:"childadded",child:null},cc={type:"childremoved",child:null},tn=class s extends bi{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:Jf++}),this.uuid=ir(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=s.DEFAULT_UP.clone();let t=new H,e=new Cn,n=new En,i=new H(1,1,1);function r(){n.setFromEuler(e,!1)}function a(){e.setFromQuaternion(n,void 0,!1)}e._onChange(r),n._onChange(a),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:t},rotation:{configurable:!0,enumerable:!0,value:e},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:i},modelViewMatrix:{value:new ge},normalMatrix:{value:new le}}),this.matrix=new ge,this.matrixWorld=new ge,this.matrixAutoUpdate=s.DEFAULT_MATRIX_AUTO_UPDATE,this.matrixWorldAutoUpdate=s.DEFAULT_MATRIX_WORLD_AUTO_UPDATE,this.matrixWorldNeedsUpdate=!1,this.layers=new Lr,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.userData={}}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(t){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(t),this.matrix.decompose(this.position,this.quaternion,this.scale)}applyQuaternion(t){return this.quaternion.premultiply(t),this}setRotationFromAxisAngle(t,e){this.quaternion.setFromAxisAngle(t,e)}setRotationFromEuler(t){this.quaternion.setFromEuler(t,!0)}setRotationFromMatrix(t){this.quaternion.setFromRotationMatrix(t)}setRotationFromQuaternion(t){this.quaternion.copy(t)}rotateOnAxis(t,e){return Is.setFromAxisAngle(t,e),this.quaternion.multiply(Is),this}rotateOnWorldAxis(t,e){return Is.setFromAxisAngle(t,e),this.quaternion.premultiply(Is),this}rotateX(t){return this.rotateOnAxis(Uh,t)}rotateY(t){return this.rotateOnAxis(Nh,t)}rotateZ(t){return this.rotateOnAxis(Fh,t)}translateOnAxis(t,e){return Dh.copy(t).applyQuaternion(this.quaternion),this.position.add(Dh.multiplyScalar(e)),this}translateX(t){return this.translateOnAxis(Uh,t)}translateY(t){return this.translateOnAxis(Nh,t)}translateZ(t){return this.translateOnAxis(Fh,t)}localToWorld(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(this.matrixWorld)}worldToLocal(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(xi.copy(this.matrixWorld).invert())}lookAt(t,e,n){t.isVector3?Ja.copy(t):Ja.set(t,e,n);let i=this.parent;this.updateWorldMatrix(!0,!1),xr.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?xi.lookAt(xr,Ja,this.up):xi.lookAt(Ja,xr,this.up),this.quaternion.setFromRotationMatrix(xi),i&&(xi.extractRotation(i.matrixWorld),Is.setFromRotationMatrix(xi),this.quaternion.premultiply(Is.invert()))}add(t){if(arguments.length>1){for(let e=0;e<arguments.length;e++)this.add(arguments[e]);return this}return t===this?(console.error("THREE.Object3D.add: object can't be added as a child of itself.",t),this):(t&&t.isObject3D?(t.removeFromParent(),t.parent=this,this.children.push(t),t.dispatchEvent(Oh),Ps.child=t,this.dispatchEvent(Ps),Ps.child=null):console.error("THREE.Object3D.add: object not an instance of THREE.Object3D.",t),this)}remove(t){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let e=this.children.indexOf(t);return e!==-1&&(t.parent=null,this.children.splice(e,1),t.dispatchEvent(jf),cc.child=t,this.dispatchEvent(cc),cc.child=null),this}removeFromParent(){let t=this.parent;return t!==null&&t.remove(this),this}clear(){return this.remove(...this.children)}attach(t){return this.updateWorldMatrix(!0,!1),xi.copy(this.matrixWorld).invert(),t.parent!==null&&(t.parent.updateWorldMatrix(!0,!1),xi.multiply(t.parent.matrixWorld)),t.applyMatrix4(xi),t.removeFromParent(),t.parent=this,this.children.push(t),t.updateWorldMatrix(!1,!0),t.dispatchEvent(Oh),Ps.child=t,this.dispatchEvent(Ps),Ps.child=null,this}getObjectById(t){return this.getObjectByProperty("id",t)}getObjectByName(t){return this.getObjectByProperty("name",t)}getObjectByProperty(t,e){if(this[t]===e)return this;for(let n=0,i=this.children.length;n<i;n++){let a=this.children[n].getObjectByProperty(t,e);if(a!==void 0)return a}}getObjectsByProperty(t,e,n=[]){this[t]===e&&n.push(this);let i=this.children;for(let r=0,a=i.length;r<a;r++)i[r].getObjectsByProperty(t,e,n);return n}getWorldPosition(t){return this.updateWorldMatrix(!0,!1),t.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(xr,t,Kf),t}getWorldScale(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(xr,Qf,t),t}getWorldDirection(t){this.updateWorldMatrix(!0,!1);let e=this.matrixWorld.elements;return t.set(e[8],e[9],e[10]).normalize()}raycast(){}traverse(t){t(this);let e=this.children;for(let n=0,i=e.length;n<i;n++)e[n].traverse(t)}traverseVisible(t){if(this.visible===!1)return;t(this);let e=this.children;for(let n=0,i=e.length;n<i;n++)e[n].traverseVisible(t)}traverseAncestors(t){let e=this.parent;e!==null&&(t(e),e.traverseAncestors(t))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale),this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(t){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||t)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,t=!0);let e=this.children;for(let n=0,i=e.length;n<i;n++)e[n].updateMatrixWorld(t)}updateWorldMatrix(t,e){let n=this.parent;if(t===!0&&n!==null&&n.updateWorldMatrix(!0,!1),this.matrixAutoUpdate&&this.updateMatrix(),this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),e===!0){let i=this.children;for(let r=0,a=i.length;r<a;r++)i[r].updateWorldMatrix(!1,!0)}}toJSON(t){let e=t===void 0||typeof t=="string",n={};e&&(t={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let i={};i.uuid=this.uuid,i.type=this.type,this.name!==""&&(i.name=this.name),this.castShadow===!0&&(i.castShadow=!0),this.receiveShadow===!0&&(i.receiveShadow=!0),this.visible===!1&&(i.visible=!1),this.frustumCulled===!1&&(i.frustumCulled=!1),this.renderOrder!==0&&(i.renderOrder=this.renderOrder),Object.keys(this.userData).length>0&&(i.userData=this.userData),i.layers=this.layers.mask,i.matrix=this.matrix.toArray(),i.up=this.up.toArray(),this.matrixAutoUpdate===!1&&(i.matrixAutoUpdate=!1),this.isInstancedMesh&&(i.type="InstancedMesh",i.count=this.count,i.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(i.instanceColor=this.instanceColor.toJSON())),this.isBatchedMesh&&(i.type="BatchedMesh",i.perObjectFrustumCulled=this.perObjectFrustumCulled,i.sortObjects=this.sortObjects,i.drawRanges=this._drawRanges,i.reservedRanges=this._reservedRanges,i.geometryInfo=this._geometryInfo.map(o=>({...o,boundingBox:o.boundingBox?o.boundingBox.toJSON():void 0,boundingSphere:o.boundingSphere?o.boundingSphere.toJSON():void 0})),i.instanceInfo=this._instanceInfo.map(o=>({...o})),i.availableInstanceIds=this._availableInstanceIds.slice(),i.availableGeometryIds=this._availableGeometryIds.slice(),i.nextIndexStart=this._nextIndexStart,i.nextVertexStart=this._nextVertexStart,i.geometryCount=this._geometryCount,i.maxInstanceCount=this._maxInstanceCount,i.maxVertexCount=this._maxVertexCount,i.maxIndexCount=this._maxIndexCount,i.geometryInitialized=this._geometryInitialized,i.matricesTexture=this._matricesTexture.toJSON(t),i.indirectTexture=this._indirectTexture.toJSON(t),this._colorsTexture!==null&&(i.colorsTexture=this._colorsTexture.toJSON(t)),this.boundingSphere!==null&&(i.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(i.boundingBox=this.boundingBox.toJSON()));function r(o,l){return o[l.uuid]===void 0&&(o[l.uuid]=l.toJSON(t)),l.uuid}if(this.isScene)this.background&&(this.background.isColor?i.background=this.background.toJSON():this.background.isTexture&&(i.background=this.background.toJSON(t).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(i.environment=this.environment.toJSON(t).uuid);else if(this.isMesh||this.isLine||this.isPoints){i.geometry=r(t.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let l=o.shapes;if(Array.isArray(l))for(let c=0,h=l.length;c<h;c++){let u=l[c];r(t.shapes,u)}else r(t.shapes,l)}}if(this.isSkinnedMesh&&(i.bindMode=this.bindMode,i.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(t.skeletons,this.skeleton),i.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let l=0,c=this.material.length;l<c;l++)o.push(r(t.materials,this.material[l]));i.material=o}else i.material=r(t.materials,this.material);if(this.children.length>0){i.children=[];for(let o=0;o<this.children.length;o++)i.children.push(this.children[o].toJSON(t).object)}if(this.animations.length>0){i.animations=[];for(let o=0;o<this.animations.length;o++){let l=this.animations[o];i.animations.push(r(t.animations,l))}}if(e){let o=a(t.geometries),l=a(t.materials),c=a(t.textures),h=a(t.images),u=a(t.shapes),d=a(t.skeletons),f=a(t.animations),v=a(t.nodes);o.length>0&&(n.geometries=o),l.length>0&&(n.materials=l),c.length>0&&(n.textures=c),h.length>0&&(n.images=h),u.length>0&&(n.shapes=u),d.length>0&&(n.skeletons=d),f.length>0&&(n.animations=f),v.length>0&&(n.nodes=v)}return n.object=i,n;function a(o){let l=[];for(let c in o){let h=o[c];delete h.metadata,l.push(h)}return l}}clone(t){return new this.constructor().copy(this,t)}copy(t,e=!0){if(this.name=t.name,this.up.copy(t.up),this.position.copy(t.position),this.rotation.order=t.rotation.order,this.quaternion.copy(t.quaternion),this.scale.copy(t.scale),this.matrix.copy(t.matrix),this.matrixWorld.copy(t.matrixWorld),this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrixWorldAutoUpdate=t.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=t.matrixWorldNeedsUpdate,this.layers.mask=t.layers.mask,this.visible=t.visible,this.castShadow=t.castShadow,this.receiveShadow=t.receiveShadow,this.frustumCulled=t.frustumCulled,this.renderOrder=t.renderOrder,this.animations=t.animations.slice(),this.userData=JSON.parse(JSON.stringify(t.userData)),e===!0)for(let n=0;n<t.children.length;n++){let i=t.children[n];this.add(i.clone())}return this}};tn.DEFAULT_UP=new H(0,1,0);tn.DEFAULT_MATRIX_AUTO_UPDATE=!0;tn.DEFAULT_MATRIX_WORLD_AUTO_UPDATE=!0;var Zn=new H,yi=new H,hc=new H,_i=new H,Ls=new H,Ds=new H,Bh=new H,uc=new H,fc=new H,dc=new H,pc=new Te,mc=new Te,gc=new Te,Gi=class s{constructor(t=new H,e=new H,n=new H){this.a=t,this.b=e,this.c=n}static getNormal(t,e,n,i){i.subVectors(n,e),Zn.subVectors(t,e),i.cross(Zn);let r=i.lengthSq();return r>0?i.multiplyScalar(1/Math.sqrt(r)):i.set(0,0,0)}static getBarycoord(t,e,n,i,r){Zn.subVectors(i,e),yi.subVectors(n,e),hc.subVectors(t,e);let a=Zn.dot(Zn),o=Zn.dot(yi),l=Zn.dot(hc),c=yi.dot(yi),h=yi.dot(hc),u=a*c-o*o;if(u===0)return r.set(0,0,0),null;let d=1/u,f=(c*l-o*h)*d,v=(a*h-o*l)*d;return r.set(1-f-v,v,f)}static containsPoint(t,e,n,i){return this.getBarycoord(t,e,n,i,_i)===null?!1:_i.x>=0&&_i.y>=0&&_i.x+_i.y<=1}static getInterpolation(t,e,n,i,r,a,o,l){return this.getBarycoord(t,e,n,i,_i)===null?(l.x=0,l.y=0,"z"in l&&(l.z=0),"w"in l&&(l.w=0),null):(l.setScalar(0),l.addScaledVector(r,_i.x),l.addScaledVector(a,_i.y),l.addScaledVector(o,_i.z),l)}static getInterpolatedAttribute(t,e,n,i,r,a){return pc.setScalar(0),mc.setScalar(0),gc.setScalar(0),pc.fromBufferAttribute(t,e),mc.fromBufferAttribute(t,n),gc.fromBufferAttribute(t,i),a.setScalar(0),a.addScaledVector(pc,r.x),a.addScaledVector(mc,r.y),a.addScaledVector(gc,r.z),a}static isFrontFacing(t,e,n,i){return Zn.subVectors(n,e),yi.subVectors(t,e),Zn.cross(yi).dot(i)<0}set(t,e,n){return this.a.copy(t),this.b.copy(e),this.c.copy(n),this}setFromPointsAndIndices(t,e,n,i){return this.a.copy(t[e]),this.b.copy(t[n]),this.c.copy(t[i]),this}setFromAttributeAndIndices(t,e,n,i){return this.a.fromBufferAttribute(t,e),this.b.fromBufferAttribute(t,n),this.c.fromBufferAttribute(t,i),this}clone(){return new this.constructor().copy(this)}copy(t){return this.a.copy(t.a),this.b.copy(t.b),this.c.copy(t.c),this}getArea(){return Zn.subVectors(this.c,this.b),yi.subVectors(this.a,this.b),Zn.cross(yi).length()*.5}getMidpoint(t){return t.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(t){return s.getNormal(this.a,this.b,this.c,t)}getPlane(t){return t.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(t,e){return s.getBarycoord(t,this.a,this.b,this.c,e)}getInterpolation(t,e,n,i,r){return s.getInterpolation(t,this.a,this.b,this.c,e,n,i,r)}containsPoint(t){return s.containsPoint(t,this.a,this.b,this.c)}isFrontFacing(t){return s.isFrontFacing(this.a,this.b,this.c,t)}intersectsBox(t){return t.intersectsTriangle(this)}closestPointToPoint(t,e){let n=this.a,i=this.b,r=this.c,a,o;Ls.subVectors(i,n),Ds.subVectors(r,n),uc.subVectors(t,n);let l=Ls.dot(uc),c=Ds.dot(uc);if(l<=0&&c<=0)return e.copy(n);fc.subVectors(t,i);let h=Ls.dot(fc),u=Ds.dot(fc);if(h>=0&&u<=h)return e.copy(i);let d=l*u-h*c;if(d<=0&&l>=0&&h<=0)return a=l/(l-h),e.copy(n).addScaledVector(Ls,a);dc.subVectors(t,r);let f=Ls.dot(dc),v=Ds.dot(dc);if(v>=0&&f<=v)return e.copy(r);let _=f*c-l*v;if(_<=0&&c>=0&&v<=0)return o=c/(c-v),e.copy(n).addScaledVector(Ds,o);let g=h*v-f*u;if(g<=0&&u-h>=0&&f-v>=0)return Bh.subVectors(r,i),o=(u-h)/(u-h+(f-v)),e.copy(i).addScaledVector(Bh,o);let p=1/(g+_+d);return a=_*p,o=d*p,e.copy(n).addScaledVector(Ls,a).addScaledVector(Ds,o)}equals(t){return t.a.equals(this.a)&&t.b.equals(this.b)&&t.c.equals(this.c)}},Gu={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},ki={h:0,s:0,l:0},Ka={h:0,s:0,l:0};function vc(s,t,e){return e<0&&(e+=1),e>1&&(e-=1),e<1/6?s+(t-s)*6*e:e<1/2?t:e<2/3?s+(t-s)*6*(2/3-e):s}var Et=class{constructor(t,e,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(t,e,n)}set(t,e,n){if(e===void 0&&n===void 0){let i=t;i&&i.isColor?this.copy(i):typeof i=="number"?this.setHex(i):typeof i=="string"&&this.setStyle(i)}else this.setRGB(t,e,n);return this}setScalar(t){return this.r=t,this.g=t,this.b=t,this}setHex(t,e=Je){return t=Math.floor(t),this.r=(t>>16&255)/255,this.g=(t>>8&255)/255,this.b=(t&255)/255,_e.colorSpaceToWorking(this,e),this}setRGB(t,e,n,i=_e.workingColorSpace){return this.r=t,this.g=e,this.b=n,_e.colorSpaceToWorking(this,i),this}setHSL(t,e,n,i=_e.workingColorSpace){if(t=Gf(t,1),e=oe(e,0,1),n=oe(n,0,1),e===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+e):n+e-n*e,a=2*n-r;this.r=vc(a,r,t+1/3),this.g=vc(a,r,t),this.b=vc(a,r,t-1/3)}return _e.colorSpaceToWorking(this,i),this}setStyle(t,e=Je){function n(r){r!==void 0&&parseFloat(r)<1&&console.warn("THREE.Color: Alpha component of "+t+" will be ignored.")}let i;if(i=/^(\w+)\(([^\)]*)\)/.exec(t)){let r,a=i[1],o=i[2];switch(a){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,e);if(r=/^\s*(\d+)\%\s*,\s*(\d+)\%\s*,\s*(\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(100,parseInt(r[1],10))/100,Math.min(100,parseInt(r[2],10))/100,Math.min(100,parseInt(r[3],10))/100,e);break;case"hsl":case"hsla":if(r=/^\s*(\d*\.?\d+)\s*,\s*(\d*\.?\d+)\%\s*,\s*(\d*\.?\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,e);break;default:console.warn("THREE.Color: Unknown color model "+t)}}else if(i=/^\#([A-Fa-f\d]+)$/.exec(t)){let r=i[1],a=r.length;if(a===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,e);if(a===6)return this.setHex(parseInt(r,16),e);console.warn("THREE.Color: Invalid hex color "+t)}else if(t&&t.length>0)return this.setColorName(t,e);return this}setColorName(t,e=Je){let n=Gu[t.toLowerCase()];return n!==void 0?this.setHex(n,e):console.warn("THREE.Color: Unknown color "+t),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(t){return this.r=t.r,this.g=t.g,this.b=t.b,this}copySRGBToLinear(t){return this.r=Ei(t.r),this.g=Ei(t.g),this.b=Ei(t.b),this}copyLinearToSRGB(t){return this.r=Hs(t.r),this.g=Hs(t.g),this.b=Hs(t.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(t=Je){return _e.workingToColorSpace(mn.copy(this),t),Math.round(oe(mn.r*255,0,255))*65536+Math.round(oe(mn.g*255,0,255))*256+Math.round(oe(mn.b*255,0,255))}getHexString(t=Je){return("000000"+this.getHex(t).toString(16)).slice(-6)}getHSL(t,e=_e.workingColorSpace){_e.workingToColorSpace(mn.copy(this),e);let n=mn.r,i=mn.g,r=mn.b,a=Math.max(n,i,r),o=Math.min(n,i,r),l,c,h=(o+a)/2;if(o===a)l=0,c=0;else{let u=a-o;switch(c=h<=.5?u/(a+o):u/(2-a-o),a){case n:l=(i-r)/u+(i<r?6:0);break;case i:l=(r-n)/u+2;break;case r:l=(n-i)/u+4;break}l/=6}return t.h=l,t.s=c,t.l=h,t}getRGB(t,e=_e.workingColorSpace){return _e.workingToColorSpace(mn.copy(this),e),t.r=mn.r,t.g=mn.g,t.b=mn.b,t}getStyle(t=Je){_e.workingToColorSpace(mn.copy(this),t);let e=mn.r,n=mn.g,i=mn.b;return t!==Je?`color(${t} ${e.toFixed(3)} ${n.toFixed(3)} ${i.toFixed(3)})`:`rgb(${Math.round(e*255)},${Math.round(n*255)},${Math.round(i*255)})`}offsetHSL(t,e,n){return this.getHSL(ki),this.setHSL(ki.h+t,ki.s+e,ki.l+n)}add(t){return this.r+=t.r,this.g+=t.g,this.b+=t.b,this}addColors(t,e){return this.r=t.r+e.r,this.g=t.g+e.g,this.b=t.b+e.b,this}addScalar(t){return this.r+=t,this.g+=t,this.b+=t,this}sub(t){return this.r=Math.max(0,this.r-t.r),this.g=Math.max(0,this.g-t.g),this.b=Math.max(0,this.b-t.b),this}multiply(t){return this.r*=t.r,this.g*=t.g,this.b*=t.b,this}multiplyScalar(t){return this.r*=t,this.g*=t,this.b*=t,this}lerp(t,e){return this.r+=(t.r-this.r)*e,this.g+=(t.g-this.g)*e,this.b+=(t.b-this.b)*e,this}lerpColors(t,e,n){return this.r=t.r+(e.r-t.r)*n,this.g=t.g+(e.g-t.g)*n,this.b=t.b+(e.b-t.b)*n,this}lerpHSL(t,e){this.getHSL(ki),t.getHSL(Ka);let n=jl(ki.h,Ka.h,e),i=jl(ki.s,Ka.s,e),r=jl(ki.l,Ka.l,e);return this.setHSL(n,i,r),this}setFromVector3(t){return this.r=t.x,this.g=t.y,this.b=t.z,this}applyMatrix3(t){let e=this.r,n=this.g,i=this.b,r=t.elements;return this.r=r[0]*e+r[3]*n+r[6]*i,this.g=r[1]*e+r[4]*n+r[7]*i,this.b=r[2]*e+r[5]*n+r[8]*i,this}equals(t){return t.r===this.r&&t.g===this.g&&t.b===this.b}fromArray(t,e=0){return this.r=t[e],this.g=t[e+1],this.b=t[e+2],this}toArray(t=[],e=0){return t[e]=this.r,t[e+1]=this.g,t[e+2]=this.b,t}fromBufferAttribute(t,e){return this.r=t.getX(e),this.g=t.getY(e),this.b=t.getZ(e),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},mn=new Et;Et.NAMES=Gu;var td=0,Ai=class extends bi{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:td++}),this.uuid=ir(),this.name="",this.type="Material",this.blending=is,this.side=wi,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=go,this.blendDst=vo,this.blendEquation=Wi,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new Et(0,0,0),this.blendAlpha=0,this.depthFunc=ss,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=Cc,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=ns,this.stencilZFail=ns,this.stencilZPass=ns,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(t){this._alphaTest>0!=t>0&&this.version++,this._alphaTest=t}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(t){if(t!==void 0)for(let e in t){let n=t[e];if(n===void 0){console.warn(`THREE.Material: parameter '${e}' has value of undefined.`);continue}let i=this[e];if(i===void 0){console.warn(`THREE.Material: '${e}' is not a property of THREE.${this.type}.`);continue}i&&i.isColor?i.set(n):i&&i.isVector3&&n&&n.isVector3?i.copy(n):this[e]=n}}toJSON(t){let e=t===void 0||typeof t=="string";e&&(t={textures:{},images:{}});let n={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,this.name!==""&&(n.name=this.name),this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&this.emissiveIntensity!==1&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(t).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(t).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(t).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(n.sheenColorMap=this.sheenColorMap.toJSON(t).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(n.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(t).uuid),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessRange!==void 0&&(n.iridescenceThicknessRange=this.iridescenceThicknessRange),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(t).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(t).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(t).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(t).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(t).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(t).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(t).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(t).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(t).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(t).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(t).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(t).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(t).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(t).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(t).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(t).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(t).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(t).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(t).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(t).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(t).uuid),this.attenuationDistance!==void 0&&this.attenuationDistance!==1/0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.shadowSide!==null&&(n.shadowSide=this.shadowSide),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),this.blending!==is&&(n.blending=this.blending),this.side!==wi&&(n.side=this.side),this.vertexColors===!0&&(n.vertexColors=!0),this.opacity<1&&(n.opacity=this.opacity),this.transparent===!0&&(n.transparent=!0),this.blendSrc!==go&&(n.blendSrc=this.blendSrc),this.blendDst!==vo&&(n.blendDst=this.blendDst),this.blendEquation!==Wi&&(n.blendEquation=this.blendEquation),this.blendSrcAlpha!==null&&(n.blendSrcAlpha=this.blendSrcAlpha),this.blendDstAlpha!==null&&(n.blendDstAlpha=this.blendDstAlpha),this.blendEquationAlpha!==null&&(n.blendEquationAlpha=this.blendEquationAlpha),this.blendColor&&this.blendColor.isColor&&(n.blendColor=this.blendColor.getHex()),this.blendAlpha!==0&&(n.blendAlpha=this.blendAlpha),this.depthFunc!==ss&&(n.depthFunc=this.depthFunc),this.depthTest===!1&&(n.depthTest=this.depthTest),this.depthWrite===!1&&(n.depthWrite=this.depthWrite),this.colorWrite===!1&&(n.colorWrite=this.colorWrite),this.stencilWriteMask!==255&&(n.stencilWriteMask=this.stencilWriteMask),this.stencilFunc!==Cc&&(n.stencilFunc=this.stencilFunc),this.stencilRef!==0&&(n.stencilRef=this.stencilRef),this.stencilFuncMask!==255&&(n.stencilFuncMask=this.stencilFuncMask),this.stencilFail!==ns&&(n.stencilFail=this.stencilFail),this.stencilZFail!==ns&&(n.stencilZFail=this.stencilZFail),this.stencilZPass!==ns&&(n.stencilZPass=this.stencilZPass),this.stencilWrite===!0&&(n.stencilWrite=this.stencilWrite),this.rotation!==void 0&&this.rotation!==0&&(n.rotation=this.rotation),this.polygonOffset===!0&&(n.polygonOffset=!0),this.polygonOffsetFactor!==0&&(n.polygonOffsetFactor=this.polygonOffsetFactor),this.polygonOffsetUnits!==0&&(n.polygonOffsetUnits=this.polygonOffsetUnits),this.linewidth!==void 0&&this.linewidth!==1&&(n.linewidth=this.linewidth),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.dithering===!0&&(n.dithering=!0),this.alphaTest>0&&(n.alphaTest=this.alphaTest),this.alphaHash===!0&&(n.alphaHash=!0),this.alphaToCoverage===!0&&(n.alphaToCoverage=!0),this.premultipliedAlpha===!0&&(n.premultipliedAlpha=!0),this.forceSinglePass===!0&&(n.forceSinglePass=!0),this.wireframe===!0&&(n.wireframe=!0),this.wireframeLinewidth>1&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!=="round"&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!=="round"&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading===!0&&(n.flatShading=!0),this.visible===!1&&(n.visible=!1),this.toneMapped===!1&&(n.toneMapped=!1),this.fog===!1&&(n.fog=!1),Object.keys(this.userData).length>0&&(n.userData=this.userData);function i(r){let a=[];for(let o in r){let l=r[o];delete l.metadata,a.push(l)}return a}if(e){let r=i(t.textures),a=i(t.images);r.length>0&&(n.textures=r),a.length>0&&(n.images=a)}return n}clone(){return new this.constructor().copy(this)}copy(t){this.name=t.name,this.blending=t.blending,this.side=t.side,this.vertexColors=t.vertexColors,this.opacity=t.opacity,this.transparent=t.transparent,this.blendSrc=t.blendSrc,this.blendDst=t.blendDst,this.blendEquation=t.blendEquation,this.blendSrcAlpha=t.blendSrcAlpha,this.blendDstAlpha=t.blendDstAlpha,this.blendEquationAlpha=t.blendEquationAlpha,this.blendColor.copy(t.blendColor),this.blendAlpha=t.blendAlpha,this.depthFunc=t.depthFunc,this.depthTest=t.depthTest,this.depthWrite=t.depthWrite,this.stencilWriteMask=t.stencilWriteMask,this.stencilFunc=t.stencilFunc,this.stencilRef=t.stencilRef,this.stencilFuncMask=t.stencilFuncMask,this.stencilFail=t.stencilFail,this.stencilZFail=t.stencilZFail,this.stencilZPass=t.stencilZPass,this.stencilWrite=t.stencilWrite;let e=t.clippingPlanes,n=null;if(e!==null){let i=e.length;n=new Array(i);for(let r=0;r!==i;++r)n[r]=e[r].clone()}return this.clippingPlanes=n,this.clipIntersection=t.clipIntersection,this.clipShadows=t.clipShadows,this.shadowSide=t.shadowSide,this.colorWrite=t.colorWrite,this.precision=t.precision,this.polygonOffset=t.polygonOffset,this.polygonOffsetFactor=t.polygonOffsetFactor,this.polygonOffsetUnits=t.polygonOffsetUnits,this.dithering=t.dithering,this.alphaTest=t.alphaTest,this.alphaHash=t.alphaHash,this.alphaToCoverage=t.alphaToCoverage,this.premultipliedAlpha=t.premultipliedAlpha,this.forceSinglePass=t.forceSinglePass,this.visible=t.visible,this.toneMapped=t.toneMapped,this.userData=JSON.parse(JSON.stringify(t.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(t){t===!0&&this.version++}},Pe=class extends Ai{constructor(t){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new Et(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Cn,this.combine=Gc,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.specularMap=t.specularMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.combine=t.combine,this.reflectivity=t.reflectivity,this.refractionRatio=t.refractionRatio,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.fog=t.fog,this}},Si=ed();function ed(){let s=new ArrayBuffer(4),t=new Float32Array(s),e=new Uint32Array(s),n=new Uint32Array(512),i=new Uint32Array(512);for(let l=0;l<256;++l){let c=l-127;c<-27?(n[l]=0,n[l|256]=32768,i[l]=24,i[l|256]=24):c<-14?(n[l]=1024>>-c-14,n[l|256]=1024>>-c-14|32768,i[l]=-c-1,i[l|256]=-c-1):c<=15?(n[l]=c+15<<10,n[l|256]=c+15<<10|32768,i[l]=13,i[l|256]=13):c<128?(n[l]=31744,n[l|256]=64512,i[l]=24,i[l|256]=24):(n[l]=31744,n[l|256]=64512,i[l]=13,i[l|256]=13)}let r=new Uint32Array(2048),a=new Uint32Array(64),o=new Uint32Array(64);for(let l=1;l<1024;++l){let c=l<<13,h=0;for(;(c&8388608)===0;)c<<=1,h-=8388608;c&=-8388609,h+=947912704,r[l]=c|h}for(let l=1024;l<2048;++l)r[l]=939524096+(l-1024<<13);for(let l=1;l<31;++l)a[l]=l<<23;a[31]=1199570944,a[32]=2147483648;for(let l=33;l<63;++l)a[l]=2147483648+(l-32<<23);a[63]=3347054592;for(let l=1;l<64;++l)l!==32&&(o[l]=1024);return{floatView:t,uint32View:e,baseTable:n,shiftTable:i,mantissaTable:r,exponentTable:a,offsetTable:o}}function nd(s){Math.abs(s)>65504&&console.warn("THREE.DataUtils.toHalfFloat(): Value out of range."),s=oe(s,-65504,65504),Si.floatView[0]=s;let t=Si.uint32View[0],e=t>>23&511;return Si.baseTable[e]+((t&8388607)>>Si.shiftTable[e])}function id(s){let t=s>>10;return Si.uint32View[0]=Si.mantissaTable[Si.offsetTable[t]+(s&1023)]+Si.exponentTable[t],Si.floatView[0]}var qs=class{static toHalfFloat(t){return nd(t)}static fromHalfFloat(t){return id(t)}},$e=new H,Qa=new mt,sd=0,Ge=class{constructor(t,e,n=!1){if(Array.isArray(t))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:sd++}),this.name="",this.array=t,this.itemSize=e,this.count=t!==void 0?t.length/e:0,this.normalized=n,this.usage=Ic,this.updateRanges=[],this.gpuType=xn,this.version=0}onUploadCallback(){}set needsUpdate(t){t===!0&&this.version++}setUsage(t){return this.usage=t,this}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}copy(t){return this.name=t.name,this.array=new t.array.constructor(t.array),this.itemSize=t.itemSize,this.count=t.count,this.normalized=t.normalized,this.usage=t.usage,this.gpuType=t.gpuType,this}copyAt(t,e,n){t*=this.itemSize,n*=e.itemSize;for(let i=0,r=this.itemSize;i<r;i++)this.array[t+i]=e.array[n+i];return this}copyArray(t){return this.array.set(t),this}applyMatrix3(t){if(this.itemSize===2)for(let e=0,n=this.count;e<n;e++)Qa.fromBufferAttribute(this,e),Qa.applyMatrix3(t),this.setXY(e,Qa.x,Qa.y);else if(this.itemSize===3)for(let e=0,n=this.count;e<n;e++)$e.fromBufferAttribute(this,e),$e.applyMatrix3(t),this.setXYZ(e,$e.x,$e.y,$e.z);return this}applyMatrix4(t){for(let e=0,n=this.count;e<n;e++)$e.fromBufferAttribute(this,e),$e.applyMatrix4(t),this.setXYZ(e,$e.x,$e.y,$e.z);return this}applyNormalMatrix(t){for(let e=0,n=this.count;e<n;e++)$e.fromBufferAttribute(this,e),$e.applyNormalMatrix(t),this.setXYZ(e,$e.x,$e.y,$e.z);return this}transformDirection(t){for(let e=0,n=this.count;e<n;e++)$e.fromBufferAttribute(this,e),$e.transformDirection(t),this.setXYZ(e,$e.x,$e.y,$e.z);return this}set(t,e=0){return this.array.set(t,e),this}getComponent(t,e){let n=this.array[t*this.itemSize+e];return this.normalized&&(n=mr(n,this.array)),n}setComponent(t,e,n){return this.normalized&&(n=Mn(n,this.array)),this.array[t*this.itemSize+e]=n,this}getX(t){let e=this.array[t*this.itemSize];return this.normalized&&(e=mr(e,this.array)),e}setX(t,e){return this.normalized&&(e=Mn(e,this.array)),this.array[t*this.itemSize]=e,this}getY(t){let e=this.array[t*this.itemSize+1];return this.normalized&&(e=mr(e,this.array)),e}setY(t,e){return this.normalized&&(e=Mn(e,this.array)),this.array[t*this.itemSize+1]=e,this}getZ(t){let e=this.array[t*this.itemSize+2];return this.normalized&&(e=mr(e,this.array)),e}setZ(t,e){return this.normalized&&(e=Mn(e,this.array)),this.array[t*this.itemSize+2]=e,this}getW(t){let e=this.array[t*this.itemSize+3];return this.normalized&&(e=mr(e,this.array)),e}setW(t,e){return this.normalized&&(e=Mn(e,this.array)),this.array[t*this.itemSize+3]=e,this}setXY(t,e,n){return t*=this.itemSize,this.normalized&&(e=Mn(e,this.array),n=Mn(n,this.array)),this.array[t+0]=e,this.array[t+1]=n,this}setXYZ(t,e,n,i){return t*=this.itemSize,this.normalized&&(e=Mn(e,this.array),n=Mn(n,this.array),i=Mn(i,this.array)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=i,this}setXYZW(t,e,n,i,r){return t*=this.itemSize,this.normalized&&(e=Mn(e,this.array),n=Mn(n,this.array),i=Mn(i,this.array),r=Mn(r,this.array)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=i,this.array[t+3]=r,this}onUpload(t){return this.onUploadCallback=t,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let t={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return this.name!==""&&(t.name=this.name),this.usage!==Ic&&(t.usage=this.usage),t}};var Dr=class extends Ge{constructor(t,e,n){super(new Uint16Array(t),e,n)}};var Ur=class extends Ge{constructor(t,e,n){super(new Uint32Array(t),e,n)}};var Me=class extends Ge{constructor(t,e,n){super(new Float32Array(t),e,n)}},rd=0,Bn=new ge,xc=new tn,Us=new H,Rn=new ai,yr=new ai,an=new H,ze=class s extends bi{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:rd++}),this.uuid=ir(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={}}getIndex(){return this.index}setIndex(t){return Array.isArray(t)?this.index=new(jc(t)?Ur:Dr)(t,1):this.index=t,this}setIndirect(t){return this.indirect=t,this}getIndirect(){return this.indirect}getAttribute(t){return this.attributes[t]}setAttribute(t,e){return this.attributes[t]=e,this}deleteAttribute(t){return delete this.attributes[t],this}hasAttribute(t){return this.attributes[t]!==void 0}addGroup(t,e,n=0){this.groups.push({start:t,count:e,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(t,e){this.drawRange.start=t,this.drawRange.count=e}applyMatrix4(t){let e=this.attributes.position;e!==void 0&&(e.applyMatrix4(t),e.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new le().getNormalMatrix(t);n.applyNormalMatrix(r),n.needsUpdate=!0}let i=this.attributes.tangent;return i!==void 0&&(i.transformDirection(t),i.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this}applyQuaternion(t){return Bn.makeRotationFromQuaternion(t),this.applyMatrix4(Bn),this}rotateX(t){return Bn.makeRotationX(t),this.applyMatrix4(Bn),this}rotateY(t){return Bn.makeRotationY(t),this.applyMatrix4(Bn),this}rotateZ(t){return Bn.makeRotationZ(t),this.applyMatrix4(Bn),this}translate(t,e,n){return Bn.makeTranslation(t,e,n),this.applyMatrix4(Bn),this}scale(t,e,n){return Bn.makeScale(t,e,n),this.applyMatrix4(Bn),this}lookAt(t){return xc.lookAt(t),xc.updateMatrix(),this.applyMatrix4(xc.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(Us).negate(),this.translate(Us.x,Us.y,Us.z),this}setFromPoints(t){let e=this.getAttribute("position");if(e===void 0){let n=[];for(let i=0,r=t.length;i<r;i++){let a=t[i];n.push(a.x,a.y,a.z||0)}this.setAttribute("position",new Me(n,3))}else{let n=Math.min(t.length,e.count);for(let i=0;i<n;i++){let r=t[i];e.setXYZ(i,r.x,r.y,r.z||0)}t.length>e.count&&console.warn("THREE.BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),e.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new ai);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){console.error("THREE.BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new H(-1/0,-1/0,-1/0),new H(1/0,1/0,1/0));return}if(t!==void 0){if(this.boundingBox.setFromBufferAttribute(t),e)for(let n=0,i=e.length;n<i;n++){let r=e[n];Rn.setFromBufferAttribute(r),this.morphTargetsRelative?(an.addVectors(this.boundingBox.min,Rn.min),this.boundingBox.expandByPoint(an),an.addVectors(this.boundingBox.max,Rn.max),this.boundingBox.expandByPoint(an)):(this.boundingBox.expandByPoint(Rn.min),this.boundingBox.expandByPoint(Rn.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&console.error('THREE.BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new Ti);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){console.error("THREE.BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new H,1/0);return}if(t){let n=this.boundingSphere.center;if(Rn.setFromBufferAttribute(t),e)for(let r=0,a=e.length;r<a;r++){let o=e[r];yr.setFromBufferAttribute(o),this.morphTargetsRelative?(an.addVectors(Rn.min,yr.min),Rn.expandByPoint(an),an.addVectors(Rn.max,yr.max),Rn.expandByPoint(an)):(Rn.expandByPoint(yr.min),Rn.expandByPoint(yr.max))}Rn.getCenter(n);let i=0;for(let r=0,a=t.count;r<a;r++)an.fromBufferAttribute(t,r),i=Math.max(i,n.distanceToSquared(an));if(e)for(let r=0,a=e.length;r<a;r++){let o=e[r],l=this.morphTargetsRelative;for(let c=0,h=o.count;c<h;c++)an.fromBufferAttribute(o,c),l&&(Us.fromBufferAttribute(t,c),an.add(Us)),i=Math.max(i,n.distanceToSquared(an))}this.boundingSphere.radius=Math.sqrt(i),isNaN(this.boundingSphere.radius)&&console.error('THREE.BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let t=this.index,e=this.attributes;if(t===null||e.position===void 0||e.normal===void 0||e.uv===void 0){console.error("THREE.BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=e.position,i=e.normal,r=e.uv;this.hasAttribute("tangent")===!1&&this.setAttribute("tangent",new Ge(new Float32Array(4*n.count),4));let a=this.getAttribute("tangent"),o=[],l=[];for(let D=0;D<n.count;D++)o[D]=new H,l[D]=new H;let c=new H,h=new H,u=new H,d=new mt,f=new mt,v=new mt,_=new H,g=new H;function p(D,T,w){c.fromBufferAttribute(n,D),h.fromBufferAttribute(n,T),u.fromBufferAttribute(n,w),d.fromBufferAttribute(r,D),f.fromBufferAttribute(r,T),v.fromBufferAttribute(r,w),h.sub(c),u.sub(c),f.sub(d),v.sub(d);let U=1/(f.x*v.y-v.x*f.y);isFinite(U)&&(_.copy(h).multiplyScalar(v.y).addScaledVector(u,-f.y).multiplyScalar(U),g.copy(u).multiplyScalar(f.x).addScaledVector(h,-v.x).multiplyScalar(U),o[D].add(_),o[T].add(_),o[w].add(_),l[D].add(g),l[T].add(g),l[w].add(g))}let S=this.groups;S.length===0&&(S=[{start:0,count:t.count}]);for(let D=0,T=S.length;D<T;++D){let w=S[D],U=w.start,B=w.count;for(let k=U,V=U+B;k<V;k+=3)p(t.getX(k+0),t.getX(k+1),t.getX(k+2))}let M=new H,y=new H,A=new H,C=new H;function R(D){A.fromBufferAttribute(i,D),C.copy(A);let T=o[D];M.copy(T),M.sub(A.multiplyScalar(A.dot(T))).normalize(),y.crossVectors(C,T);let U=y.dot(l[D])<0?-1:1;a.setXYZW(D,M.x,M.y,M.z,U)}for(let D=0,T=S.length;D<T;++D){let w=S[D],U=w.start,B=w.count;for(let k=U,V=U+B;k<V;k+=3)R(t.getX(k+0)),R(t.getX(k+1)),R(t.getX(k+2))}}computeVertexNormals(){let t=this.index,e=this.getAttribute("position");if(e!==void 0){let n=this.getAttribute("normal");if(n===void 0)n=new Ge(new Float32Array(e.count*3),3),this.setAttribute("normal",n);else for(let d=0,f=n.count;d<f;d++)n.setXYZ(d,0,0,0);let i=new H,r=new H,a=new H,o=new H,l=new H,c=new H,h=new H,u=new H;if(t)for(let d=0,f=t.count;d<f;d+=3){let v=t.getX(d+0),_=t.getX(d+1),g=t.getX(d+2);i.fromBufferAttribute(e,v),r.fromBufferAttribute(e,_),a.fromBufferAttribute(e,g),h.subVectors(a,r),u.subVectors(i,r),h.cross(u),o.fromBufferAttribute(n,v),l.fromBufferAttribute(n,_),c.fromBufferAttribute(n,g),o.add(h),l.add(h),c.add(h),n.setXYZ(v,o.x,o.y,o.z),n.setXYZ(_,l.x,l.y,l.z),n.setXYZ(g,c.x,c.y,c.z)}else for(let d=0,f=e.count;d<f;d+=3)i.fromBufferAttribute(e,d+0),r.fromBufferAttribute(e,d+1),a.fromBufferAttribute(e,d+2),h.subVectors(a,r),u.subVectors(i,r),h.cross(u),n.setXYZ(d+0,h.x,h.y,h.z),n.setXYZ(d+1,h.x,h.y,h.z),n.setXYZ(d+2,h.x,h.y,h.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let t=this.attributes.normal;for(let e=0,n=t.count;e<n;e++)an.fromBufferAttribute(t,e),an.normalize(),t.setXYZ(e,an.x,an.y,an.z)}toNonIndexed(){function t(o,l){let c=o.array,h=o.itemSize,u=o.normalized,d=new c.constructor(l.length*h),f=0,v=0;for(let _=0,g=l.length;_<g;_++){o.isInterleavedBufferAttribute?f=l[_]*o.data.stride+o.offset:f=l[_]*h;for(let p=0;p<h;p++)d[v++]=c[f++]}return new Ge(d,h,u)}if(this.index===null)return console.warn("THREE.BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let e=new s,n=this.index.array,i=this.attributes;for(let o in i){let l=i[o],c=t(l,n);e.setAttribute(o,c)}let r=this.morphAttributes;for(let o in r){let l=[],c=r[o];for(let h=0,u=c.length;h<u;h++){let d=c[h],f=t(d,n);l.push(f)}e.morphAttributes[o]=l}e.morphTargetsRelative=this.morphTargetsRelative;let a=this.groups;for(let o=0,l=a.length;o<l;o++){let c=a[o];e.addGroup(c.start,c.count,c.materialIndex)}return e}toJSON(){let t={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(t.uuid=this.uuid,t.type=this.type,this.name!==""&&(t.name=this.name),Object.keys(this.userData).length>0&&(t.userData=this.userData),this.parameters!==void 0){let l=this.parameters;for(let c in l)l[c]!==void 0&&(t[c]=l[c]);return t}t.data={attributes:{}};let e=this.index;e!==null&&(t.data.index={type:e.array.constructor.name,array:Array.prototype.slice.call(e.array)});let n=this.attributes;for(let l in n){let c=n[l];t.data.attributes[l]=c.toJSON(t.data)}let i={},r=!1;for(let l in this.morphAttributes){let c=this.morphAttributes[l],h=[];for(let u=0,d=c.length;u<d;u++){let f=c[u];h.push(f.toJSON(t.data))}h.length>0&&(i[l]=h,r=!0)}r&&(t.data.morphAttributes=i,t.data.morphTargetsRelative=this.morphTargetsRelative);let a=this.groups;a.length>0&&(t.data.groups=JSON.parse(JSON.stringify(a)));let o=this.boundingSphere;return o!==null&&(t.data.boundingSphere=o.toJSON()),t}clone(){return new this.constructor().copy(this)}copy(t){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let e={};this.name=t.name;let n=t.index;n!==null&&this.setIndex(n.clone());let i=t.attributes;for(let c in i){let h=i[c];this.setAttribute(c,h.clone(e))}let r=t.morphAttributes;for(let c in r){let h=[],u=r[c];for(let d=0,f=u.length;d<f;d++)h.push(u[d].clone(e));this.morphAttributes[c]=h}this.morphTargetsRelative=t.morphTargetsRelative;let a=t.groups;for(let c=0,h=a.length;c<h;c++){let u=a[c];this.addGroup(u.start,u.count,u.materialIndex)}let o=t.boundingBox;o!==null&&(this.boundingBox=o.clone());let l=t.boundingSphere;return l!==null&&(this.boundingSphere=l.clone()),this.drawRange.start=t.drawRange.start,this.drawRange.count=t.drawRange.count,this.userData=t.userData,this}dispose(){this.dispatchEvent({type:"dispose"})}},Hh=new ge,ts=new Pr,ja=new Ti,zh=new H,to=new H,eo=new H,no=new H,yc=new H,io=new H,kh=new H,so=new H,ct=class extends tn{constructor(t=new ze,e=new Pe){super(),this.isMesh=!0,this.type="Mesh",this.geometry=t,this.material=e,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),t.morphTargetInfluences!==void 0&&(this.morphTargetInfluences=t.morphTargetInfluences.slice()),t.morphTargetDictionary!==void 0&&(this.morphTargetDictionary=Object.assign({},t.morphTargetDictionary)),this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let i=e[n[0]];if(i!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=i.length;r<a;r++){let o=i[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}getVertexPosition(t,e){let n=this.geometry,i=n.attributes.position,r=n.morphAttributes.position,a=n.morphTargetsRelative;e.fromBufferAttribute(i,t);let o=this.morphTargetInfluences;if(r&&o){io.set(0,0,0);for(let l=0,c=r.length;l<c;l++){let h=o[l],u=r[l];h!==0&&(yc.fromBufferAttribute(u,t),a?io.addScaledVector(yc,h):io.addScaledVector(yc.sub(e),h))}e.add(io)}return e}raycast(t,e){let n=this.geometry,i=this.material,r=this.matrixWorld;i!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),ja.copy(n.boundingSphere),ja.applyMatrix4(r),ts.copy(t.ray).recast(t.near),!(ja.containsPoint(ts.origin)===!1&&(ts.intersectSphere(ja,zh)===null||ts.origin.distanceToSquared(zh)>(t.far-t.near)**2))&&(Hh.copy(r).invert(),ts.copy(t.ray).applyMatrix4(Hh),!(n.boundingBox!==null&&ts.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(t,e,ts)))}_computeIntersections(t,e,n){let i,r=this.geometry,a=this.material,o=r.index,l=r.attributes.position,c=r.attributes.uv,h=r.attributes.uv1,u=r.attributes.normal,d=r.groups,f=r.drawRange;if(o!==null)if(Array.isArray(a))for(let v=0,_=d.length;v<_;v++){let g=d[v],p=a[g.materialIndex],S=Math.max(g.start,f.start),M=Math.min(o.count,Math.min(g.start+g.count,f.start+f.count));for(let y=S,A=M;y<A;y+=3){let C=o.getX(y),R=o.getX(y+1),D=o.getX(y+2);i=ro(this,p,t,n,c,h,u,C,R,D),i&&(i.faceIndex=Math.floor(y/3),i.face.materialIndex=g.materialIndex,e.push(i))}}else{let v=Math.max(0,f.start),_=Math.min(o.count,f.start+f.count);for(let g=v,p=_;g<p;g+=3){let S=o.getX(g),M=o.getX(g+1),y=o.getX(g+2);i=ro(this,a,t,n,c,h,u,S,M,y),i&&(i.faceIndex=Math.floor(g/3),e.push(i))}}else if(l!==void 0)if(Array.isArray(a))for(let v=0,_=d.length;v<_;v++){let g=d[v],p=a[g.materialIndex],S=Math.max(g.start,f.start),M=Math.min(l.count,Math.min(g.start+g.count,f.start+f.count));for(let y=S,A=M;y<A;y+=3){let C=y,R=y+1,D=y+2;i=ro(this,p,t,n,c,h,u,C,R,D),i&&(i.faceIndex=Math.floor(y/3),i.face.materialIndex=g.materialIndex,e.push(i))}}else{let v=Math.max(0,f.start),_=Math.min(l.count,f.start+f.count);for(let g=v,p=_;g<p;g+=3){let S=g,M=g+1,y=g+2;i=ro(this,a,t,n,c,h,u,S,M,y),i&&(i.faceIndex=Math.floor(g/3),e.push(i))}}}};function ad(s,t,e,n,i,r,a,o){let l;if(t.side===un?l=n.intersectTriangle(a,r,i,!0,o):l=n.intersectTriangle(i,r,a,t.side===wi,o),l===null)return null;so.copy(o),so.applyMatrix4(s.matrixWorld);let c=e.ray.origin.distanceTo(so);return c<e.near||c>e.far?null:{distance:c,point:so.clone(),object:s}}function ro(s,t,e,n,i,r,a,o,l,c){s.getVertexPosition(o,to),s.getVertexPosition(l,eo),s.getVertexPosition(c,no);let h=ad(s,t,e,n,to,eo,no,kh);if(h){let u=new H;Gi.getBarycoord(kh,to,eo,no,u),i&&(h.uv=Gi.getInterpolatedAttribute(i,o,l,c,u,new mt)),r&&(h.uv1=Gi.getInterpolatedAttribute(r,o,l,c,u,new mt)),a&&(h.normal=Gi.getInterpolatedAttribute(a,o,l,c,u,new H),h.normal.dot(n.direction)>0&&h.normal.multiplyScalar(-1));let d={a:o,b:l,c,normal:new H,materialIndex:0};Gi.getNormal(to,eo,no,d.normal),h.face=d,h.barycoord=u}return h}var Re=class s extends ze{constructor(t=1,e=1,n=1,i=1,r=1,a=1){super(),this.type="BoxGeometry",this.parameters={width:t,height:e,depth:n,widthSegments:i,heightSegments:r,depthSegments:a};let o=this;i=Math.floor(i),r=Math.floor(r),a=Math.floor(a);let l=[],c=[],h=[],u=[],d=0,f=0;v("z","y","x",-1,-1,n,e,t,a,r,0),v("z","y","x",1,-1,n,e,-t,a,r,1),v("x","z","y",1,1,t,n,e,i,a,2),v("x","z","y",1,-1,t,n,-e,i,a,3),v("x","y","z",1,-1,t,e,n,i,r,4),v("x","y","z",-1,-1,t,e,-n,i,r,5),this.setIndex(l),this.setAttribute("position",new Me(c,3)),this.setAttribute("normal",new Me(h,3)),this.setAttribute("uv",new Me(u,2));function v(_,g,p,S,M,y,A,C,R,D,T){let w=y/R,U=A/D,B=y/2,k=A/2,V=C/2,Z=R+1,G=D+1,et=0,X=0,ut=new H;for(let ft=0;ft<G;ft++){let At=ft*U-k;for(let zt=0;zt<Z;zt++){let Kt=zt*w-B;ut[_]=Kt*S,ut[g]=At*M,ut[p]=V,c.push(ut.x,ut.y,ut.z),ut[_]=0,ut[g]=0,ut[p]=C>0?1:-1,h.push(ut.x,ut.y,ut.z),u.push(zt/R),u.push(1-ft/D),et+=1}}for(let ft=0;ft<D;ft++)for(let At=0;At<R;At++){let zt=d+At+Z*ft,Kt=d+At+Z*(ft+1),re=d+(At+1)+Z*(ft+1),st=d+(At+1)+Z*ft;l.push(zt,Kt,st),l.push(Kt,re,st),X+=6}o.addGroup(f,X,T),f+=X,d+=et}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.width,t.height,t.depth,t.widthSegments,t.heightSegments,t.depthSegments)}};function gs(s){let t={};for(let e in s){t[e]={};for(let n in s[e]){let i=s[e][n];i&&(i.isColor||i.isMatrix3||i.isMatrix4||i.isVector2||i.isVector3||i.isVector4||i.isTexture||i.isQuaternion)?i.isRenderTargetTexture?(console.warn("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),t[e][n]=null):t[e][n]=i.clone():Array.isArray(i)?t[e][n]=i.slice():t[e][n]=i}}return t}function vn(s){let t={};for(let e=0;e<s.length;e++){let n=gs(s[e]);for(let i in n)t[i]=n[i]}return t}function od(s){let t=[];for(let e=0;e<s.length;e++)t.push(s[e].clone());return t}function th(s){let t=s.getRenderTarget();return t===null?s.outputColorSpace:t.isXRRenderTarget===!0?t.texture.colorSpace:_e.workingColorSpace}var Wu={clone:gs,merge:vn},ld=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,cd=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,be=class extends Ai{constructor(t){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=ld,this.fragmentShader=cd,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,t!==void 0&&this.setValues(t)}copy(t){return super.copy(t),this.fragmentShader=t.fragmentShader,this.vertexShader=t.vertexShader,this.uniforms=gs(t.uniforms),this.uniformsGroups=od(t.uniformsGroups),this.defines=Object.assign({},t.defines),this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.fog=t.fog,this.lights=t.lights,this.clipping=t.clipping,this.extensions=Object.assign({},t.extensions),this.glslVersion=t.glslVersion,this}toJSON(t){let e=super.toJSON(t);e.glslVersion=this.glslVersion,e.uniforms={};for(let i in this.uniforms){let a=this.uniforms[i].value;a&&a.isTexture?e.uniforms[i]={type:"t",value:a.toJSON(t).uuid}:a&&a.isColor?e.uniforms[i]={type:"c",value:a.getHex()}:a&&a.isVector2?e.uniforms[i]={type:"v2",value:a.toArray()}:a&&a.isVector3?e.uniforms[i]={type:"v3",value:a.toArray()}:a&&a.isVector4?e.uniforms[i]={type:"v4",value:a.toArray()}:a&&a.isMatrix3?e.uniforms[i]={type:"m3",value:a.toArray()}:a&&a.isMatrix4?e.uniforms[i]={type:"m4",value:a.toArray()}:e.uniforms[i]={value:a}}Object.keys(this.defines).length>0&&(e.defines=this.defines),e.vertexShader=this.vertexShader,e.fragmentShader=this.fragmentShader,e.lights=this.lights,e.clipping=this.clipping;let n={};for(let i in this.extensions)this.extensions[i]===!0&&(n[i]=!0);return Object.keys(n).length>0&&(e.extensions=n),e}},rs=class extends tn{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new ge,this.projectionMatrix=new ge,this.projectionMatrixInverse=new ge,this.coordinateSystem=$n,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(t,e){return super.copy(t,e),this.matrixWorldInverse.copy(t.matrixWorldInverse),this.projectionMatrix.copy(t.projectionMatrix),this.projectionMatrixInverse.copy(t.projectionMatrixInverse),this.coordinateSystem=t.coordinateSystem,this}getWorldDirection(t){return super.getWorldDirection(t).negate()}updateMatrixWorld(t){super.updateMatrixWorld(t),this.matrixWorldInverse.copy(this.matrixWorld).invert()}updateWorldMatrix(t,e){super.updateWorldMatrix(t,e),this.matrixWorldInverse.copy(this.matrixWorld).invert()}clone(){return new this.constructor().copy(this)}},Vi=new H,Vh=new mt,Gh=new mt,on=class extends rs{constructor(t=50,e=1,n=.1,i=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=t,this.zoom=1,this.near=n,this.far=i,this.focus=10,this.aspect=e,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.fov=t.fov,this.zoom=t.zoom,this.near=t.near,this.far=t.far,this.focus=t.focus,this.aspect=t.aspect,this.view=t.view===null?null:Object.assign({},t.view),this.filmGauge=t.filmGauge,this.filmOffset=t.filmOffset,this}setFocalLength(t){let e=.5*this.getFilmHeight()/t;this.fov=Cr*2*Math.atan(e),this.updateProjectionMatrix()}getFocalLength(){let t=Math.tan(Ql*.5*this.fov);return .5*this.getFilmHeight()/t}getEffectiveFOV(){return Cr*2*Math.atan(Math.tan(Ql*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(t,e,n){Vi.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),e.set(Vi.x,Vi.y).multiplyScalar(-t/Vi.z),Vi.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set(Vi.x,Vi.y).multiplyScalar(-t/Vi.z)}getViewSize(t,e){return this.getViewBounds(t,Vh,Gh),e.subVectors(Gh,Vh)}setViewOffset(t,e,n,i,r,a){this.aspect=t/e,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=i,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=this.near,e=t*Math.tan(Ql*.5*this.fov)/this.zoom,n=2*e,i=this.aspect*n,r=-.5*i,a=this.view;if(this.view!==null&&this.view.enabled){let l=a.fullWidth,c=a.fullHeight;r+=a.offsetX*i/l,e-=a.offsetY*n/c,i*=a.width/l,n*=a.height/c}let o=this.filmOffset;o!==0&&(r+=t*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+i,e,e-n,t,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.fov=this.fov,e.object.zoom=this.zoom,e.object.near=this.near,e.object.far=this.far,e.object.focus=this.focus,e.object.aspect=this.aspect,this.view!==null&&(e.object.view=Object.assign({},this.view)),e.object.filmGauge=this.filmGauge,e.object.filmOffset=this.filmOffset,e}},Ns=-90,Fs=1,So=class extends tn{constructor(t,e,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let i=new on(Ns,Fs,t,e);i.layers=this.layers,this.add(i);let r=new on(Ns,Fs,t,e);r.layers=this.layers,this.add(r);let a=new on(Ns,Fs,t,e);a.layers=this.layers,this.add(a);let o=new on(Ns,Fs,t,e);o.layers=this.layers,this.add(o);let l=new on(Ns,Fs,t,e);l.layers=this.layers,this.add(l);let c=new on(Ns,Fs,t,e);c.layers=this.layers,this.add(c)}updateCoordinateSystem(){let t=this.coordinateSystem,e=this.children.concat(),[n,i,r,a,o,l]=e;for(let c of e)this.remove(c);if(t===$n)n.up.set(0,1,0),n.lookAt(1,0,0),i.up.set(0,1,0),i.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),a.up.set(0,0,1),a.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),l.up.set(0,1,0),l.lookAt(0,0,-1);else if(t===Rr)n.up.set(0,-1,0),n.lookAt(-1,0,0),i.up.set(0,-1,0),i.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),a.up.set(0,0,-1),a.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),l.up.set(0,-1,0),l.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+t);for(let c of e)this.add(c),c.updateMatrixWorld()}update(t,e){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:i}=this;this.coordinateSystem!==t.coordinateSystem&&(this.coordinateSystem=t.coordinateSystem,this.updateCoordinateSystem());let[r,a,o,l,c,h]=this.children,u=t.getRenderTarget(),d=t.getActiveCubeFace(),f=t.getActiveMipmapLevel(),v=t.xr.enabled;t.xr.enabled=!1;let _=n.texture.generateMipmaps;n.texture.generateMipmaps=!1,t.setRenderTarget(n,0,i),t.render(e,r),t.setRenderTarget(n,1,i),t.render(e,a),t.setRenderTarget(n,2,i),t.render(e,o),t.setRenderTarget(n,3,i),t.render(e,l),t.setRenderTarget(n,4,i),t.render(e,c),n.texture.generateMipmaps=_,t.setRenderTarget(n,5,i),t.render(e,h),t.setRenderTarget(u,d,f),t.xr.enabled=v,n.texture.needsPMREMUpdate=!0}},Nr=class extends Qe{constructor(t=[],e=ps,n,i,r,a,o,l,c,h){super(t,e,n,i,r,a,o,l,c,h),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(t){this.image=t}},Eo=class extends ln{constructor(t=1,e={}){super(t,t,e),this.isWebGLCubeRenderTarget=!0;let n={width:t,height:t,depth:1},i=[n,n,n,n,n,n];this.texture=new Nr(i),this._setTextureOptions(e),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(t,e){this.texture.type=e.type,this.texture.colorSpace=e.colorSpace,this.texture.generateMipmaps=e.generateMipmaps,this.texture.minFilter=e.minFilter,this.texture.magFilter=e.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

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
			`},i=new Re(5,5,5),r=new be({name:"CubemapFromEquirect",uniforms:gs(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:un,blending:Ci});r.uniforms.tEquirect.value=e;let a=new ct(i,r),o=e.minFilter;return e.minFilter===Qn&&(e.minFilter=Ke),new So(1,10,this).update(t,a),e.minFilter=o,a.geometry.dispose(),a.material.dispose(),this}clear(t,e=!0,n=!0,i=!0){let r=t.getRenderTarget();for(let a=0;a<6;a++)t.setRenderTarget(this,a),t.clear(e,n,i);t.setRenderTarget(r)}},Ie=class extends tn{constructor(){super(),this.isGroup=!0,this.type="Group"}},hd={type:"move"},Ys=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new Ie,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new Ie,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new H,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new H),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new Ie,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new H,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new H),this._grip}dispatchEvent(t){return this._targetRay!==null&&this._targetRay.dispatchEvent(t),this._grip!==null&&this._grip.dispatchEvent(t),this._hand!==null&&this._hand.dispatchEvent(t),this}connect(t){if(t&&t.hand){let e=this._hand;if(e)for(let n of t.hand.values())this._getHandJoint(e,n)}return this.dispatchEvent({type:"connected",data:t}),this}disconnect(t){return this.dispatchEvent({type:"disconnected",data:t}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(t,e,n){let i=null,r=null,a=null,o=this._targetRay,l=this._grip,c=this._hand;if(t&&e.session.visibilityState!=="visible-blurred"){if(c&&t.hand){a=!0;for(let _ of t.hand.values()){let g=e.getJointPose(_,n),p=this._getHandJoint(c,_);g!==null&&(p.matrix.fromArray(g.transform.matrix),p.matrix.decompose(p.position,p.rotation,p.scale),p.matrixWorldNeedsUpdate=!0,p.jointRadius=g.radius),p.visible=g!==null}let h=c.joints["index-finger-tip"],u=c.joints["thumb-tip"],d=h.position.distanceTo(u.position),f=.02,v=.005;c.inputState.pinching&&d>f+v?(c.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:t.handedness,target:this})):!c.inputState.pinching&&d<=f-v&&(c.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:t.handedness,target:this}))}else l!==null&&t.gripSpace&&(r=e.getPose(t.gripSpace,n),r!==null&&(l.matrix.fromArray(r.transform.matrix),l.matrix.decompose(l.position,l.rotation,l.scale),l.matrixWorldNeedsUpdate=!0,r.linearVelocity?(l.hasLinearVelocity=!0,l.linearVelocity.copy(r.linearVelocity)):l.hasLinearVelocity=!1,r.angularVelocity?(l.hasAngularVelocity=!0,l.angularVelocity.copy(r.angularVelocity)):l.hasAngularVelocity=!1));o!==null&&(i=e.getPose(t.targetRaySpace,n),i===null&&r!==null&&(i=r),i!==null&&(o.matrix.fromArray(i.transform.matrix),o.matrix.decompose(o.position,o.rotation,o.scale),o.matrixWorldNeedsUpdate=!0,i.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(i.linearVelocity)):o.hasLinearVelocity=!1,i.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(i.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent(hd)))}return o!==null&&(o.visible=i!==null),l!==null&&(l.visible=r!==null),c!==null&&(c.visible=a!==null),this}_getHandJoint(t,e){if(t.joints[e.jointName]===void 0){let n=new Ie;n.matrixAutoUpdate=!1,n.visible=!1,t.joints[e.jointName]=n,t.add(n)}return t.joints[e.jointName]}},Fr=class s{constructor(t,e=25e-5){this.isFogExp2=!0,this.name="",this.color=new Et(t),this.density=e}clone(){return new s(this.color,this.density)}toJSON(){return{type:"FogExp2",name:this.name,color:this.color.getHex(),density:this.density}}},In=class s{constructor(t,e=1,n=1e3){this.isFog=!0,this.name="",this.color=new Et(t),this.near=e,this.far=n}clone(){return new s(this.color,this.near,this.far)}toJSON(){return{type:"Fog",name:this.name,color:this.color.getHex(),near:this.near,far:this.far}}},ke=class extends tn{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new Cn,this.environmentIntensity=1,this.environmentRotation=new Cn,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(t,e){return super.copy(t,e),t.background!==null&&(this.background=t.background.clone()),t.environment!==null&&(this.environment=t.environment.clone()),t.fog!==null&&(this.fog=t.fog.clone()),this.backgroundBlurriness=t.backgroundBlurriness,this.backgroundIntensity=t.backgroundIntensity,this.backgroundRotation.copy(t.backgroundRotation),this.environmentIntensity=t.environmentIntensity,this.environmentRotation.copy(t.environmentRotation),t.overrideMaterial!==null&&(this.overrideMaterial=t.overrideMaterial.clone()),this.matrixAutoUpdate=t.matrixAutoUpdate,this}toJSON(t){let e=super.toJSON(t);return this.fog!==null&&(e.object.fog=this.fog.toJSON()),this.backgroundBlurriness>0&&(e.object.backgroundBlurriness=this.backgroundBlurriness),this.backgroundIntensity!==1&&(e.object.backgroundIntensity=this.backgroundIntensity),e.object.backgroundRotation=this.backgroundRotation.toArray(),this.environmentIntensity!==1&&(e.object.environmentIntensity=this.environmentIntensity),e.object.environmentRotation=this.environmentRotation.toArray(),e}};var Or=class extends Qe{constructor(t=null,e=1,n=1,i,r,a,o,l,c=Sn,h=Sn,u,d){super(null,a,o,l,c,h,i,r,u,d),this.isDataTexture=!0,this.image={data:t,width:e,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var Ri=class extends Ge{constructor(t,e,n,i=1){super(t,e,n),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=i}copy(t){return super.copy(t),this.meshPerAttribute=t.meshPerAttribute,this}toJSON(){let t=super.toJSON();return t.meshPerAttribute=this.meshPerAttribute,t.isInstancedBufferAttribute=!0,t}},Os=new ge,Wh=new ge,ao=[],Xh=new ai,ud=new ge,_r=new ct,Mr=new Ti,gn=class extends ct{constructor(t,e,n){super(t,e),this.isInstancedMesh=!0,this.instanceMatrix=new Ri(new Float32Array(n*16),16),this.instanceColor=null,this.morphTexture=null,this.count=n,this.boundingBox=null,this.boundingSphere=null;for(let i=0;i<n;i++)this.setMatrixAt(i,ud)}computeBoundingBox(){let t=this.geometry,e=this.count;this.boundingBox===null&&(this.boundingBox=new ai),t.boundingBox===null&&t.computeBoundingBox(),this.boundingBox.makeEmpty();for(let n=0;n<e;n++)this.getMatrixAt(n,Os),Xh.copy(t.boundingBox).applyMatrix4(Os),this.boundingBox.union(Xh)}computeBoundingSphere(){let t=this.geometry,e=this.count;this.boundingSphere===null&&(this.boundingSphere=new Ti),t.boundingSphere===null&&t.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let n=0;n<e;n++)this.getMatrixAt(n,Os),Mr.copy(t.boundingSphere).applyMatrix4(Os),this.boundingSphere.union(Mr)}copy(t,e){return super.copy(t,e),this.instanceMatrix.copy(t.instanceMatrix),t.morphTexture!==null&&(this.morphTexture=t.morphTexture.clone()),t.instanceColor!==null&&(this.instanceColor=t.instanceColor.clone()),this.count=t.count,t.boundingBox!==null&&(this.boundingBox=t.boundingBox.clone()),t.boundingSphere!==null&&(this.boundingSphere=t.boundingSphere.clone()),this}getColorAt(t,e){e.fromArray(this.instanceColor.array,t*3)}getMatrixAt(t,e){e.fromArray(this.instanceMatrix.array,t*16)}getMorphAt(t,e){let n=e.morphTargetInfluences,i=this.morphTexture.source.data.data,r=n.length+1,a=t*r+1;for(let o=0;o<n.length;o++)n[o]=i[a+o]}raycast(t,e){let n=this.matrixWorld,i=this.count;if(_r.geometry=this.geometry,_r.material=this.material,_r.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Mr.copy(this.boundingSphere),Mr.applyMatrix4(n),t.ray.intersectsSphere(Mr)!==!1))for(let r=0;r<i;r++){this.getMatrixAt(r,Os),Wh.multiplyMatrices(n,Os),_r.matrixWorld=Wh,_r.raycast(t,ao);for(let a=0,o=ao.length;a<o;a++){let l=ao[a];l.instanceId=r,l.object=this,e.push(l)}ao.length=0}}setColorAt(t,e){this.instanceColor===null&&(this.instanceColor=new Ri(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),e.toArray(this.instanceColor.array,t*3)}setMatrixAt(t,e){e.toArray(this.instanceMatrix.array,t*16)}setMorphAt(t,e){let n=e.morphTargetInfluences,i=n.length+1;this.morphTexture===null&&(this.morphTexture=new Or(new Float32Array(i*this.count),i,this.count,Ii,xn));let r=this.morphTexture.source.data.data,a=0;for(let c=0;c<n.length;c++)a+=n[c];let o=this.geometry.morphTargetsRelative?1:1-a,l=i*t;r[l]=o,r.set(n,l+1)}updateMorphTargets(){}dispose(){this.dispatchEvent({type:"dispose"}),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null)}},_c=new H,fd=new H,dd=new le,ii=class{constructor(t=new H(1,0,0),e=0){this.isPlane=!0,this.normal=t,this.constant=e}set(t,e){return this.normal.copy(t),this.constant=e,this}setComponents(t,e,n,i){return this.normal.set(t,e,n),this.constant=i,this}setFromNormalAndCoplanarPoint(t,e){return this.normal.copy(t),this.constant=-e.dot(this.normal),this}setFromCoplanarPoints(t,e,n){let i=_c.subVectors(n,e).cross(fd.subVectors(t,e)).normalize();return this.setFromNormalAndCoplanarPoint(i,t),this}copy(t){return this.normal.copy(t.normal),this.constant=t.constant,this}normalize(){let t=1/this.normal.length();return this.normal.multiplyScalar(t),this.constant*=t,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(t){return this.normal.dot(t)+this.constant}distanceToSphere(t){return this.distanceToPoint(t.center)-t.radius}projectPoint(t,e){return e.copy(t).addScaledVector(this.normal,-this.distanceToPoint(t))}intersectLine(t,e){let n=t.delta(_c),i=this.normal.dot(n);if(i===0)return this.distanceToPoint(t.start)===0?e.copy(t.start):null;let r=-(t.start.dot(this.normal)+this.constant)/i;return r<0||r>1?null:e.copy(t.start).addScaledVector(n,r)}intersectsLine(t){let e=this.distanceToPoint(t.start),n=this.distanceToPoint(t.end);return e<0&&n>0||n<0&&e>0}intersectsBox(t){return t.intersectsPlane(this)}intersectsSphere(t){return t.intersectsPlane(this)}coplanarPoint(t){return t.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(t,e){let n=e||dd.getNormalMatrix(t),i=this.coplanarPoint(_c).applyMatrix4(t),r=this.normal.applyMatrix3(n).normalize();return this.constant=-i.dot(r),this}translate(t){return this.constant-=t.dot(this.normal),this}equals(t){return t.normal.equals(this.normal)&&t.constant===this.constant}clone(){return new this.constructor().copy(this)}},es=new Ti,pd=new mt(.5,.5),oo=new H,Zs=class{constructor(t=new ii,e=new ii,n=new ii,i=new ii,r=new ii,a=new ii){this.planes=[t,e,n,i,r,a]}set(t,e,n,i,r,a){let o=this.planes;return o[0].copy(t),o[1].copy(e),o[2].copy(n),o[3].copy(i),o[4].copy(r),o[5].copy(a),this}copy(t){let e=this.planes;for(let n=0;n<6;n++)e[n].copy(t.planes[n]);return this}setFromProjectionMatrix(t,e=$n,n=!1){let i=this.planes,r=t.elements,a=r[0],o=r[1],l=r[2],c=r[3],h=r[4],u=r[5],d=r[6],f=r[7],v=r[8],_=r[9],g=r[10],p=r[11],S=r[12],M=r[13],y=r[14],A=r[15];if(i[0].setComponents(c-a,f-h,p-v,A-S).normalize(),i[1].setComponents(c+a,f+h,p+v,A+S).normalize(),i[2].setComponents(c+o,f+u,p+_,A+M).normalize(),i[3].setComponents(c-o,f-u,p-_,A-M).normalize(),n)i[4].setComponents(l,d,g,y).normalize(),i[5].setComponents(c-l,f-d,p-g,A-y).normalize();else if(i[4].setComponents(c-l,f-d,p-g,A-y).normalize(),e===$n)i[5].setComponents(c+l,f+d,p+g,A+y).normalize();else if(e===Rr)i[5].setComponents(l,d,g,y).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+e);return this}intersectsObject(t){if(t.boundingSphere!==void 0)t.boundingSphere===null&&t.computeBoundingSphere(),es.copy(t.boundingSphere).applyMatrix4(t.matrixWorld);else{let e=t.geometry;e.boundingSphere===null&&e.computeBoundingSphere(),es.copy(e.boundingSphere).applyMatrix4(t.matrixWorld)}return this.intersectsSphere(es)}intersectsSprite(t){es.center.set(0,0,0);let e=pd.distanceTo(t.center);return es.radius=.7071067811865476+e,es.applyMatrix4(t.matrixWorld),this.intersectsSphere(es)}intersectsSphere(t){let e=this.planes,n=t.center,i=-t.radius;for(let r=0;r<6;r++)if(e[r].distanceToPoint(n)<i)return!1;return!0}intersectsBox(t){let e=this.planes;for(let n=0;n<6;n++){let i=e[n];if(oo.x=i.normal.x>0?t.max.x:t.min.x,oo.y=i.normal.y>0?t.max.y:t.min.y,oo.z=i.normal.z>0?t.max.z:t.min.z,i.distanceToPoint(oo)<0)return!1}return!0}containsPoint(t){let e=this.planes;for(let n=0;n<6;n++)if(e[n].distanceToPoint(t)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}};var wo=class extends Ai{constructor(t){super(),this.isPointsMaterial=!0,this.type="PointsMaterial",this.color=new Et(16777215),this.map=null,this.alphaMap=null,this.size=1,this.sizeAttenuation=!0,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.alphaMap=t.alphaMap,this.size=t.size,this.sizeAttenuation=t.sizeAttenuation,this.fog=t.fog,this}},qh=new ge,Pc=new Pr,lo=new Ti,co=new H,$s=class extends tn{constructor(t=new ze,e=new wo){super(),this.isPoints=!0,this.type="Points",this.geometry=t,this.material=e,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this}raycast(t,e){let n=this.geometry,i=this.matrixWorld,r=t.params.Points.threshold,a=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),lo.copy(n.boundingSphere),lo.applyMatrix4(i),lo.radius+=r,t.ray.intersectsSphere(lo)===!1)return;qh.copy(i).invert(),Pc.copy(t.ray).applyMatrix4(qh);let o=r/((this.scale.x+this.scale.y+this.scale.z)/3),l=o*o,c=n.index,u=n.attributes.position;if(c!==null){let d=Math.max(0,a.start),f=Math.min(c.count,a.start+a.count);for(let v=d,_=f;v<_;v++){let g=c.getX(v);co.fromBufferAttribute(u,g),Yh(co,g,l,i,t,e,this)}}else{let d=Math.max(0,a.start),f=Math.min(u.count,a.start+a.count);for(let v=d,_=f;v<_;v++)co.fromBufferAttribute(u,v),Yh(co,v,l,i,t,e,this)}}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let i=e[n[0]];if(i!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=i.length;r<a;r++){let o=i[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}};function Yh(s,t,e,n,i,r,a){let o=Pc.distanceSqToPoint(s);if(o<e){let l=new H;Pc.closestPointToPoint(s,l),l.applyMatrix4(n);let c=i.ray.origin.distanceTo(l);if(c<i.near||c>i.far)return;r.push({distance:c,distanceToRay:Math.sqrt(o),point:l,index:t,face:null,faceIndex:null,barycoord:null,object:a})}}var Js=class extends Qe{constructor(t,e,n,i,r,a,o,l,c){super(t,e,n,i,r,a,o,l,c),this.isCanvasTexture=!0,this.needsUpdate=!0}},as=class extends Qe{constructor(t,e,n=li,i,r,a,o=Sn,l=Sn,c,h=Vs,u=1){if(h!==Vs&&h!==nr)throw new Error("DepthTexture format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let d={width:t,height:e,depth:u};super(d,i,r,a,o,l,h,n,c),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(t){return super.copy(t),this.source=new Xs(Object.assign({},t.image)),this.compareFunction=t.compareFunction,this}toJSON(t){let e=super.toJSON(t);return this.compareFunction!==null&&(e.compareFunction=this.compareFunction),e}},Br=class extends Qe{constructor(t=null){super(),this.sourceTexture=t,this.isExternalTexture=!0}copy(t){return super.copy(t),this.sourceTexture=t.sourceTexture,this}};var Hr=class s extends ze{constructor(t=1,e=32,n=0,i=Math.PI*2){super(),this.type="CircleGeometry",this.parameters={radius:t,segments:e,thetaStart:n,thetaLength:i},e=Math.max(3,e);let r=[],a=[],o=[],l=[],c=new H,h=new mt;a.push(0,0,0),o.push(0,0,1),l.push(.5,.5);for(let u=0,d=3;u<=e;u++,d+=3){let f=n+u/e*i;c.x=t*Math.cos(f),c.y=t*Math.sin(f),a.push(c.x,c.y,c.z),o.push(0,0,1),h.x=(a[d]/t+1)/2,h.y=(a[d+1]/t+1)/2,l.push(h.x,h.y)}for(let u=1;u<=e;u++)r.push(u,u+1,0);this.setIndex(r),this.setAttribute("position",new Me(a,3)),this.setAttribute("normal",new Me(o,3)),this.setAttribute("uv",new Me(l,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.radius,t.segments,t.thetaStart,t.thetaLength)}},wn=class s extends ze{constructor(t=1,e=1,n=1,i=32,r=1,a=!1,o=0,l=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:t,radiusBottom:e,height:n,radialSegments:i,heightSegments:r,openEnded:a,thetaStart:o,thetaLength:l};let c=this;i=Math.floor(i),r=Math.floor(r);let h=[],u=[],d=[],f=[],v=0,_=[],g=n/2,p=0;S(),a===!1&&(t>0&&M(!0),e>0&&M(!1)),this.setIndex(h),this.setAttribute("position",new Me(u,3)),this.setAttribute("normal",new Me(d,3)),this.setAttribute("uv",new Me(f,2));function S(){let y=new H,A=new H,C=0,R=(e-t)/n;for(let D=0;D<=r;D++){let T=[],w=D/r,U=w*(e-t)+t;for(let B=0;B<=i;B++){let k=B/i,V=k*l+o,Z=Math.sin(V),G=Math.cos(V);A.x=U*Z,A.y=-w*n+g,A.z=U*G,u.push(A.x,A.y,A.z),y.set(Z,R,G).normalize(),d.push(y.x,y.y,y.z),f.push(k,1-w),T.push(v++)}_.push(T)}for(let D=0;D<i;D++)for(let T=0;T<r;T++){let w=_[T][D],U=_[T+1][D],B=_[T+1][D+1],k=_[T][D+1];(t>0||T!==0)&&(h.push(w,U,k),C+=3),(e>0||T!==r-1)&&(h.push(U,B,k),C+=3)}c.addGroup(p,C,0),p+=C}function M(y){let A=v,C=new mt,R=new H,D=0,T=y===!0?t:e,w=y===!0?1:-1;for(let B=1;B<=i;B++)u.push(0,g*w,0),d.push(0,w,0),f.push(.5,.5),v++;let U=v;for(let B=0;B<=i;B++){let V=B/i*l+o,Z=Math.cos(V),G=Math.sin(V);R.x=T*G,R.y=g*w,R.z=T*Z,u.push(R.x,R.y,R.z),d.push(0,w,0),C.x=Z*.5+.5,C.y=G*.5*w+.5,f.push(C.x,C.y),v++}for(let B=0;B<i;B++){let k=A+B,V=U+B;y===!0?h.push(V,V+1,k):h.push(V+1,V,k),D+=3}c.addGroup(p,D,y===!0?1:2),p+=D}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.radiusTop,t.radiusBottom,t.height,t.radialSegments,t.heightSegments,t.openEnded,t.thetaStart,t.thetaLength)}},Xi=class s extends wn{constructor(t=1,e=1,n=32,i=1,r=!1,a=0,o=Math.PI*2){super(0,t,e,n,i,r,a,o),this.type="ConeGeometry",this.parameters={radius:t,height:e,radialSegments:n,heightSegments:i,openEnded:r,thetaStart:a,thetaLength:o}}static fromJSON(t){return new s(t.radius,t.height,t.radialSegments,t.heightSegments,t.openEnded,t.thetaStart,t.thetaLength)}};var Pn=class{constructor(){this.type="Curve",this.arcLengthDivisions=200,this.needsUpdate=!1,this.cacheArcLengths=null}getPoint(){console.warn("THREE.Curve: .getPoint() not implemented.")}getPointAt(t,e){let n=this.getUtoTmapping(t);return this.getPoint(n,e)}getPoints(t=5){let e=[];for(let n=0;n<=t;n++)e.push(this.getPoint(n/t));return e}getSpacedPoints(t=5){let e=[];for(let n=0;n<=t;n++)e.push(this.getPointAt(n/t));return e}getLength(){let t=this.getLengths();return t[t.length-1]}getLengths(t=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===t+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let e=[],n,i=this.getPoint(0),r=0;e.push(0);for(let a=1;a<=t;a++)n=this.getPoint(a/t),r+=n.distanceTo(i),e.push(r),i=n;return this.cacheArcLengths=e,e}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(t,e=null){let n=this.getLengths(),i=0,r=n.length,a;e?a=e:a=t*n[r-1];let o=0,l=r-1,c;for(;o<=l;)if(i=Math.floor(o+(l-o)/2),c=n[i]-a,c<0)o=i+1;else if(c>0)l=i-1;else{l=i;break}if(i=l,n[i]===a)return i/(r-1);let h=n[i],d=n[i+1]-h,f=(a-h)/d;return(i+f)/(r-1)}getTangent(t,e){let i=t-1e-4,r=t+1e-4;i<0&&(i=0),r>1&&(r=1);let a=this.getPoint(i),o=this.getPoint(r),l=e||(a.isVector2?new mt:new H);return l.copy(o).sub(a).normalize(),l}getTangentAt(t,e){let n=this.getUtoTmapping(t);return this.getTangent(n,e)}computeFrenetFrames(t,e=!1){let n=new H,i=[],r=[],a=[],o=new H,l=new ge;for(let f=0;f<=t;f++){let v=f/t;i[f]=this.getTangentAt(v,new H)}r[0]=new H,a[0]=new H;let c=Number.MAX_VALUE,h=Math.abs(i[0].x),u=Math.abs(i[0].y),d=Math.abs(i[0].z);h<=c&&(c=h,n.set(1,0,0)),u<=c&&(c=u,n.set(0,1,0)),d<=c&&n.set(0,0,1),o.crossVectors(i[0],n).normalize(),r[0].crossVectors(i[0],o),a[0].crossVectors(i[0],r[0]);for(let f=1;f<=t;f++){if(r[f]=r[f-1].clone(),a[f]=a[f-1].clone(),o.crossVectors(i[f-1],i[f]),o.length()>Number.EPSILON){o.normalize();let v=Math.acos(oe(i[f-1].dot(i[f]),-1,1));r[f].applyMatrix4(l.makeRotationAxis(o,v))}a[f].crossVectors(i[f],r[f])}if(e===!0){let f=Math.acos(oe(r[0].dot(r[t]),-1,1));f/=t,i[0].dot(o.crossVectors(r[0],r[t]))>0&&(f=-f);for(let v=1;v<=t;v++)r[v].applyMatrix4(l.makeRotationAxis(i[v],f*v)),a[v].crossVectors(i[v],r[v])}return{tangents:i,normals:r,binormals:a}}clone(){return new this.constructor().copy(this)}copy(t){return this.arcLengthDivisions=t.arcLengthDivisions,this}toJSON(){let t={metadata:{version:4.7,type:"Curve",generator:"Curve.toJSON"}};return t.arcLengthDivisions=this.arcLengthDivisions,t.type=this.type,t}fromJSON(t){return this.arcLengthDivisions=t.arcLengthDivisions,this}},Ks=class extends Pn{constructor(t=0,e=0,n=1,i=1,r=0,a=Math.PI*2,o=!1,l=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=t,this.aY=e,this.xRadius=n,this.yRadius=i,this.aStartAngle=r,this.aEndAngle=a,this.aClockwise=o,this.aRotation=l}getPoint(t,e=new mt){let n=e,i=Math.PI*2,r=this.aEndAngle-this.aStartAngle,a=Math.abs(r)<Number.EPSILON;for(;r<0;)r+=i;for(;r>i;)r-=i;r<Number.EPSILON&&(a?r=0:r=i),this.aClockwise===!0&&!a&&(r===i?r=-i:r=r-i);let o=this.aStartAngle+t*r,l=this.aX+this.xRadius*Math.cos(o),c=this.aY+this.yRadius*Math.sin(o);if(this.aRotation!==0){let h=Math.cos(this.aRotation),u=Math.sin(this.aRotation),d=l-this.aX,f=c-this.aY;l=d*h-f*u+this.aX,c=d*u+f*h+this.aY}return n.set(l,c)}copy(t){return super.copy(t),this.aX=t.aX,this.aY=t.aY,this.xRadius=t.xRadius,this.yRadius=t.yRadius,this.aStartAngle=t.aStartAngle,this.aEndAngle=t.aEndAngle,this.aClockwise=t.aClockwise,this.aRotation=t.aRotation,this}toJSON(){let t=super.toJSON();return t.aX=this.aX,t.aY=this.aY,t.xRadius=this.xRadius,t.yRadius=this.yRadius,t.aStartAngle=this.aStartAngle,t.aEndAngle=this.aEndAngle,t.aClockwise=this.aClockwise,t.aRotation=this.aRotation,t}fromJSON(t){return super.fromJSON(t),this.aX=t.aX,this.aY=t.aY,this.xRadius=t.xRadius,this.yRadius=t.yRadius,this.aStartAngle=t.aStartAngle,this.aEndAngle=t.aEndAngle,this.aClockwise=t.aClockwise,this.aRotation=t.aRotation,this}},bo=class extends Ks{constructor(t,e,n,i,r,a){super(t,e,n,n,i,r,a),this.isArcCurve=!0,this.type="ArcCurve"}};function eh(){let s=0,t=0,e=0,n=0;function i(r,a,o,l){s=r,t=o,e=-3*r+3*a-2*o-l,n=2*r-2*a+o+l}return{initCatmullRom:function(r,a,o,l,c){i(a,o,c*(o-r),c*(l-a))},initNonuniformCatmullRom:function(r,a,o,l,c,h,u){let d=(a-r)/c-(o-r)/(c+h)+(o-a)/h,f=(o-a)/h-(l-a)/(h+u)+(l-o)/u;d*=h,f*=h,i(a,o,d,f)},calc:function(r){let a=r*r,o=a*r;return s+t*r+e*a+n*o}}}var ho=new H,Mc=new eh,Sc=new eh,Ec=new eh,Hn=class extends Pn{constructor(t=[],e=!1,n="centripetal",i=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=t,this.closed=e,this.curveType=n,this.tension=i}getPoint(t,e=new H){let n=e,i=this.points,r=i.length,a=(r-(this.closed?0:1))*t,o=Math.floor(a),l=a-o;this.closed?o+=o>0?0:(Math.floor(Math.abs(o)/r)+1)*r:l===0&&o===r-1&&(o=r-2,l=1);let c,h;this.closed||o>0?c=i[(o-1)%r]:(ho.subVectors(i[0],i[1]).add(i[0]),c=ho);let u=i[o%r],d=i[(o+1)%r];if(this.closed||o+2<r?h=i[(o+2)%r]:(ho.subVectors(i[r-1],i[r-2]).add(i[r-1]),h=ho),this.curveType==="centripetal"||this.curveType==="chordal"){let f=this.curveType==="chordal"?.5:.25,v=Math.pow(c.distanceToSquared(u),f),_=Math.pow(u.distanceToSquared(d),f),g=Math.pow(d.distanceToSquared(h),f);_<1e-4&&(_=1),v<1e-4&&(v=_),g<1e-4&&(g=_),Mc.initNonuniformCatmullRom(c.x,u.x,d.x,h.x,v,_,g),Sc.initNonuniformCatmullRom(c.y,u.y,d.y,h.y,v,_,g),Ec.initNonuniformCatmullRom(c.z,u.z,d.z,h.z,v,_,g)}else this.curveType==="catmullrom"&&(Mc.initCatmullRom(c.x,u.x,d.x,h.x,this.tension),Sc.initCatmullRom(c.y,u.y,d.y,h.y,this.tension),Ec.initCatmullRom(c.z,u.z,d.z,h.z,this.tension));return n.set(Mc.calc(l),Sc.calc(l),Ec.calc(l)),n}copy(t){super.copy(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let i=t.points[e];this.points.push(i.clone())}return this.closed=t.closed,this.curveType=t.curveType,this.tension=t.tension,this}toJSON(){let t=super.toJSON();t.points=[];for(let e=0,n=this.points.length;e<n;e++){let i=this.points[e];t.points.push(i.toArray())}return t.closed=this.closed,t.curveType=this.curveType,t.tension=this.tension,t}fromJSON(t){super.fromJSON(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let i=t.points[e];this.points.push(new H().fromArray(i))}return this.closed=t.closed,this.curveType=t.curveType,this.tension=t.tension,this}};function Zh(s,t,e,n,i){let r=(n-t)*.5,a=(i-e)*.5,o=s*s,l=s*o;return(2*e-2*n+r+a)*l+(-3*e+3*n-2*r-a)*o+r*s+e}function md(s,t){let e=1-s;return e*e*t}function gd(s,t){return 2*(1-s)*s*t}function vd(s,t){return s*s*t}function wr(s,t,e,n){return md(s,t)+gd(s,e)+vd(s,n)}function xd(s,t){let e=1-s;return e*e*e*t}function yd(s,t){let e=1-s;return 3*e*e*s*t}function _d(s,t){return 3*(1-s)*s*s*t}function Md(s,t){return s*s*s*t}function br(s,t,e,n,i){return xd(s,t)+yd(s,e)+_d(s,n)+Md(s,i)}var zr=class extends Pn{constructor(t=new mt,e=new mt,n=new mt,i=new mt){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=t,this.v1=e,this.v2=n,this.v3=i}getPoint(t,e=new mt){let n=e,i=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set(br(t,i.x,r.x,a.x,o.x),br(t,i.y,r.y,a.y,o.y)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this.v3.copy(t.v3),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t.v3=this.v3.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this.v3.fromArray(t.v3),this}},To=class extends Pn{constructor(t=new H,e=new H,n=new H,i=new H){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=t,this.v1=e,this.v2=n,this.v3=i}getPoint(t,e=new H){let n=e,i=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set(br(t,i.x,r.x,a.x,o.x),br(t,i.y,r.y,a.y,o.y),br(t,i.z,r.z,a.z,o.z)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this.v3.copy(t.v3),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t.v3=this.v3.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this.v3.fromArray(t.v3),this}},kr=class extends Pn{constructor(t=new mt,e=new mt){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=t,this.v2=e}getPoint(t,e=new mt){let n=e;return t===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(t).add(this.v1)),n}getPointAt(t,e){return this.getPoint(t,e)}getTangent(t,e=new mt){return e.subVectors(this.v2,this.v1).normalize()}getTangentAt(t,e){return this.getTangent(t,e)}copy(t){return super.copy(t),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},Ao=class extends Pn{constructor(t=new H,e=new H){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=t,this.v2=e}getPoint(t,e=new H){let n=e;return t===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(t).add(this.v1)),n}getPointAt(t,e){return this.getPoint(t,e)}getTangent(t,e=new H){return e.subVectors(this.v2,this.v1).normalize()}getTangentAt(t,e){return this.getTangent(t,e)}copy(t){return super.copy(t),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},Vr=class extends Pn{constructor(t=new mt,e=new mt,n=new mt){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=t,this.v1=e,this.v2=n}getPoint(t,e=new mt){let n=e,i=this.v0,r=this.v1,a=this.v2;return n.set(wr(t,i.x,r.x,a.x),wr(t,i.y,r.y,a.y)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},Gr=class extends Pn{constructor(t=new H,e=new H,n=new H){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=t,this.v1=e,this.v2=n}getPoint(t,e=new H){let n=e,i=this.v0,r=this.v1,a=this.v2;return n.set(wr(t,i.x,r.x,a.x),wr(t,i.y,r.y,a.y),wr(t,i.z,r.z,a.z)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},Wr=class extends Pn{constructor(t=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=t}getPoint(t,e=new mt){let n=e,i=this.points,r=(i.length-1)*t,a=Math.floor(r),o=r-a,l=i[a===0?a:a-1],c=i[a],h=i[a>i.length-2?i.length-1:a+1],u=i[a>i.length-3?i.length-1:a+2];return n.set(Zh(o,l.x,c.x,h.x,u.x),Zh(o,l.y,c.y,h.y,u.y)),n}copy(t){super.copy(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let i=t.points[e];this.points.push(i.clone())}return this}toJSON(){let t=super.toJSON();t.points=[];for(let e=0,n=this.points.length;e<n;e++){let i=this.points[e];t.points.push(i.toArray())}return t}fromJSON(t){super.fromJSON(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let i=t.points[e];this.points.push(new mt().fromArray(i))}return this}},Ro=Object.freeze({__proto__:null,ArcCurve:bo,CatmullRomCurve3:Hn,CubicBezierCurve:zr,CubicBezierCurve3:To,EllipseCurve:Ks,LineCurve:kr,LineCurve3:Ao,QuadraticBezierCurve:Vr,QuadraticBezierCurve3:Gr,SplineCurve:Wr}),Co=class extends Pn{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1}add(t){this.curves.push(t)}closePath(){let t=this.curves[0].getPoint(0),e=this.curves[this.curves.length-1].getPoint(1);if(!t.equals(e)){let n=t.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new Ro[n](e,t))}return this}getPoint(t,e){let n=t*this.getLength(),i=this.getCurveLengths(),r=0;for(;r<i.length;){if(i[r]>=n){let a=i[r]-n,o=this.curves[r],l=o.getLength(),c=l===0?0:1-a/l;return o.getPointAt(c,e)}r++}return null}getLength(){let t=this.getCurveLengths();return t[t.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let t=[],e=0;for(let n=0,i=this.curves.length;n<i;n++)e+=this.curves[n].getLength(),t.push(e);return this.cacheLengths=t,t}getSpacedPoints(t=40){let e=[];for(let n=0;n<=t;n++)e.push(this.getPoint(n/t));return this.autoClose&&e.push(e[0]),e}getPoints(t=12){let e=[],n;for(let i=0,r=this.curves;i<r.length;i++){let a=r[i],o=a.isEllipseCurve?t*2:a.isLineCurve||a.isLineCurve3?1:a.isSplineCurve?t*a.points.length:t,l=a.getPoints(o);for(let c=0;c<l.length;c++){let h=l[c];n&&n.equals(h)||(e.push(h),n=h)}}return this.autoClose&&e.length>1&&!e[e.length-1].equals(e[0])&&e.push(e[0]),e}copy(t){super.copy(t),this.curves=[];for(let e=0,n=t.curves.length;e<n;e++){let i=t.curves[e];this.curves.push(i.clone())}return this.autoClose=t.autoClose,this}toJSON(){let t=super.toJSON();t.autoClose=this.autoClose,t.curves=[];for(let e=0,n=this.curves.length;e<n;e++){let i=this.curves[e];t.curves.push(i.toJSON())}return t}fromJSON(t){super.fromJSON(t),this.autoClose=t.autoClose,this.curves=[];for(let e=0,n=t.curves.length;e<n;e++){let i=t.curves[e];this.curves.push(new Ro[i.type]().fromJSON(i))}return this}},Xr=class extends Co{constructor(t){super(),this.type="Path",this.currentPoint=new mt,t&&this.setFromPoints(t)}setFromPoints(t){this.moveTo(t[0].x,t[0].y);for(let e=1,n=t.length;e<n;e++)this.lineTo(t[e].x,t[e].y);return this}moveTo(t,e){return this.currentPoint.set(t,e),this}lineTo(t,e){let n=new kr(this.currentPoint.clone(),new mt(t,e));return this.curves.push(n),this.currentPoint.set(t,e),this}quadraticCurveTo(t,e,n,i){let r=new Vr(this.currentPoint.clone(),new mt(t,e),new mt(n,i));return this.curves.push(r),this.currentPoint.set(n,i),this}bezierCurveTo(t,e,n,i,r,a){let o=new zr(this.currentPoint.clone(),new mt(t,e),new mt(n,i),new mt(r,a));return this.curves.push(o),this.currentPoint.set(r,a),this}splineThru(t){let e=[this.currentPoint.clone()].concat(t),n=new Wr(e);return this.curves.push(n),this.currentPoint.copy(t[t.length-1]),this}arc(t,e,n,i,r,a){let o=this.currentPoint.x,l=this.currentPoint.y;return this.absarc(t+o,e+l,n,i,r,a),this}absarc(t,e,n,i,r,a){return this.absellipse(t,e,n,n,i,r,a),this}ellipse(t,e,n,i,r,a,o,l){let c=this.currentPoint.x,h=this.currentPoint.y;return this.absellipse(t+c,e+h,n,i,r,a,o,l),this}absellipse(t,e,n,i,r,a,o,l){let c=new Ks(t,e,n,i,r,a,o,l);if(this.curves.length>0){let u=c.getPoint(0);u.equals(this.currentPoint)||this.lineTo(u.x,u.y)}this.curves.push(c);let h=c.getPoint(1);return this.currentPoint.copy(h),this}copy(t){return super.copy(t),this.currentPoint.copy(t.currentPoint),this}toJSON(){let t=super.toJSON();return t.currentPoint=this.currentPoint.toArray(),t}fromJSON(t){return super.fromJSON(t),this.currentPoint.fromArray(t.currentPoint),this}},os=class extends Xr{constructor(t){super(t),this.uuid=ir(),this.type="Shape",this.holes=[]}getPointsHoles(t){let e=[];for(let n=0,i=this.holes.length;n<i;n++)e[n]=this.holes[n].getPoints(t);return e}extractPoints(t){return{shape:this.getPoints(t),holes:this.getPointsHoles(t)}}copy(t){super.copy(t),this.holes=[];for(let e=0,n=t.holes.length;e<n;e++){let i=t.holes[e];this.holes.push(i.clone())}return this}toJSON(){let t=super.toJSON();t.uuid=this.uuid,t.holes=[];for(let e=0,n=this.holes.length;e<n;e++){let i=this.holes[e];t.holes.push(i.toJSON())}return t}fromJSON(t){super.fromJSON(t),this.uuid=t.uuid,this.holes=[];for(let e=0,n=t.holes.length;e<n;e++){let i=t.holes[e];this.holes.push(new Xr().fromJSON(i))}return this}};function Sd(s,t,e=2){let n=t&&t.length,i=n?t[0]*e:s.length,r=Xu(s,0,i,e,!0),a=[];if(!r||r.next===r.prev)return a;let o,l,c;if(n&&(r=Ad(s,t,r,e)),s.length>80*e){o=1/0,l=1/0;let h=-1/0,u=-1/0;for(let d=e;d<i;d+=e){let f=s[d],v=s[d+1];f<o&&(o=f),v<l&&(l=v),f>h&&(h=f),v>u&&(u=v)}c=Math.max(h-o,u-l),c=c!==0?32767/c:0}return qr(r,a,e,o,l,c,0),a}function Xu(s,t,e,n,i){let r;if(i===Bd(s,t,e,n)>0)for(let a=t;a<e;a+=n)r=$h(a/n|0,s[a],s[a+1],r);else for(let a=e-n;a>=t;a-=n)r=$h(a/n|0,s[a],s[a+1],r);return r&&Qs(r,r.next)&&(Zr(r),r=r.next),r}function ls(s,t){if(!s)return s;t||(t=s);let e=s,n;do if(n=!1,!e.steiner&&(Qs(e,e.next)||He(e.prev,e,e.next)===0)){if(Zr(e),e=t=e.prev,e===e.next)break;n=!0}else e=e.next;while(n||e!==t);return t}function qr(s,t,e,n,i,r,a){if(!s)return;!a&&r&&Ld(s,n,i,r);let o=s;for(;s.prev!==s.next;){let l=s.prev,c=s.next;if(r?wd(s,n,i,r):Ed(s)){t.push(l.i,s.i,c.i),Zr(s),s=c.next,o=c.next;continue}if(s=c,s===o){a?a===1?(s=bd(ls(s),t),qr(s,t,e,n,i,r,2)):a===2&&Td(s,t,e,n,i,r):qr(ls(s),t,e,n,i,r,1);break}}}function Ed(s){let t=s.prev,e=s,n=s.next;if(He(t,e,n)>=0)return!1;let i=t.x,r=e.x,a=n.x,o=t.y,l=e.y,c=n.y,h=Math.min(i,r,a),u=Math.min(o,l,c),d=Math.max(i,r,a),f=Math.max(o,l,c),v=n.next;for(;v!==t;){if(v.x>=h&&v.x<=d&&v.y>=u&&v.y<=f&&Er(i,o,r,l,a,c,v.x,v.y)&&He(v.prev,v,v.next)>=0)return!1;v=v.next}return!0}function wd(s,t,e,n){let i=s.prev,r=s,a=s.next;if(He(i,r,a)>=0)return!1;let o=i.x,l=r.x,c=a.x,h=i.y,u=r.y,d=a.y,f=Math.min(o,l,c),v=Math.min(h,u,d),_=Math.max(o,l,c),g=Math.max(h,u,d),p=Lc(f,v,t,e,n),S=Lc(_,g,t,e,n),M=s.prevZ,y=s.nextZ;for(;M&&M.z>=p&&y&&y.z<=S;){if(M.x>=f&&M.x<=_&&M.y>=v&&M.y<=g&&M!==i&&M!==a&&Er(o,h,l,u,c,d,M.x,M.y)&&He(M.prev,M,M.next)>=0||(M=M.prevZ,y.x>=f&&y.x<=_&&y.y>=v&&y.y<=g&&y!==i&&y!==a&&Er(o,h,l,u,c,d,y.x,y.y)&&He(y.prev,y,y.next)>=0))return!1;y=y.nextZ}for(;M&&M.z>=p;){if(M.x>=f&&M.x<=_&&M.y>=v&&M.y<=g&&M!==i&&M!==a&&Er(o,h,l,u,c,d,M.x,M.y)&&He(M.prev,M,M.next)>=0)return!1;M=M.prevZ}for(;y&&y.z<=S;){if(y.x>=f&&y.x<=_&&y.y>=v&&y.y<=g&&y!==i&&y!==a&&Er(o,h,l,u,c,d,y.x,y.y)&&He(y.prev,y,y.next)>=0)return!1;y=y.nextZ}return!0}function bd(s,t){let e=s;do{let n=e.prev,i=e.next.next;!Qs(n,i)&&Yu(n,e,e.next,i)&&Yr(n,i)&&Yr(i,n)&&(t.push(n.i,e.i,i.i),Zr(e),Zr(e.next),e=s=i),e=e.next}while(e!==s);return ls(e)}function Td(s,t,e,n,i,r){let a=s;do{let o=a.next.next;for(;o!==a.prev;){if(a.i!==o.i&&Nd(a,o)){let l=Zu(a,o);a=ls(a,a.next),l=ls(l,l.next),qr(a,t,e,n,i,r,0),qr(l,t,e,n,i,r,0);return}o=o.next}a=a.next}while(a!==s)}function Ad(s,t,e,n){let i=[];for(let r=0,a=t.length;r<a;r++){let o=t[r]*n,l=r<a-1?t[r+1]*n:s.length,c=Xu(s,o,l,n,!1);c===c.next&&(c.steiner=!0),i.push(Ud(c))}i.sort(Rd);for(let r=0;r<i.length;r++)e=Cd(i[r],e);return e}function Rd(s,t){let e=s.x-t.x;if(e===0&&(e=s.y-t.y,e===0)){let n=(s.next.y-s.y)/(s.next.x-s.x),i=(t.next.y-t.y)/(t.next.x-t.x);e=n-i}return e}function Cd(s,t){let e=Id(s,t);if(!e)return t;let n=Zu(e,s);return ls(n,n.next),ls(e,e.next)}function Id(s,t){let e=t,n=s.x,i=s.y,r=-1/0,a;if(Qs(s,e))return e;do{if(Qs(s,e.next))return e.next;if(i<=e.y&&i>=e.next.y&&e.next.y!==e.y){let u=e.x+(i-e.y)*(e.next.x-e.x)/(e.next.y-e.y);if(u<=n&&u>r&&(r=u,a=e.x<e.next.x?e:e.next,u===n))return a}e=e.next}while(e!==t);if(!a)return null;let o=a,l=a.x,c=a.y,h=1/0;e=a;do{if(n>=e.x&&e.x>=l&&n!==e.x&&qu(i<c?n:r,i,l,c,i<c?r:n,i,e.x,e.y)){let u=Math.abs(i-e.y)/(n-e.x);Yr(e,s)&&(u<h||u===h&&(e.x>a.x||e.x===a.x&&Pd(a,e)))&&(a=e,h=u)}e=e.next}while(e!==o);return a}function Pd(s,t){return He(s.prev,s,t.prev)<0&&He(t.next,s,s.next)<0}function Ld(s,t,e,n){let i=s;do i.z===0&&(i.z=Lc(i.x,i.y,t,e,n)),i.prevZ=i.prev,i.nextZ=i.next,i=i.next;while(i!==s);i.prevZ.nextZ=null,i.prevZ=null,Dd(i)}function Dd(s){let t,e=1;do{let n=s,i;s=null;let r=null;for(t=0;n;){t++;let a=n,o=0;for(let c=0;c<e&&(o++,a=a.nextZ,!!a);c++);let l=e;for(;o>0||l>0&&a;)o!==0&&(l===0||!a||n.z<=a.z)?(i=n,n=n.nextZ,o--):(i=a,a=a.nextZ,l--),r?r.nextZ=i:s=i,i.prevZ=r,r=i;n=a}r.nextZ=null,e*=2}while(t>1);return s}function Lc(s,t,e,n,i){return s=(s-e)*i|0,t=(t-n)*i|0,s=(s|s<<8)&16711935,s=(s|s<<4)&252645135,s=(s|s<<2)&858993459,s=(s|s<<1)&1431655765,t=(t|t<<8)&16711935,t=(t|t<<4)&252645135,t=(t|t<<2)&858993459,t=(t|t<<1)&1431655765,s|t<<1}function Ud(s){let t=s,e=s;do(t.x<e.x||t.x===e.x&&t.y<e.y)&&(e=t),t=t.next;while(t!==s);return e}function qu(s,t,e,n,i,r,a,o){return(i-a)*(t-o)>=(s-a)*(r-o)&&(s-a)*(n-o)>=(e-a)*(t-o)&&(e-a)*(r-o)>=(i-a)*(n-o)}function Er(s,t,e,n,i,r,a,o){return!(s===a&&t===o)&&qu(s,t,e,n,i,r,a,o)}function Nd(s,t){return s.next.i!==t.i&&s.prev.i!==t.i&&!Fd(s,t)&&(Yr(s,t)&&Yr(t,s)&&Od(s,t)&&(He(s.prev,s,t.prev)||He(s,t.prev,t))||Qs(s,t)&&He(s.prev,s,s.next)>0&&He(t.prev,t,t.next)>0)}function He(s,t,e){return(t.y-s.y)*(e.x-t.x)-(t.x-s.x)*(e.y-t.y)}function Qs(s,t){return s.x===t.x&&s.y===t.y}function Yu(s,t,e,n){let i=fo(He(s,t,e)),r=fo(He(s,t,n)),a=fo(He(e,n,s)),o=fo(He(e,n,t));return!!(i!==r&&a!==o||i===0&&uo(s,e,t)||r===0&&uo(s,n,t)||a===0&&uo(e,s,n)||o===0&&uo(e,t,n))}function uo(s,t,e){return t.x<=Math.max(s.x,e.x)&&t.x>=Math.min(s.x,e.x)&&t.y<=Math.max(s.y,e.y)&&t.y>=Math.min(s.y,e.y)}function fo(s){return s>0?1:s<0?-1:0}function Fd(s,t){let e=s;do{if(e.i!==s.i&&e.next.i!==s.i&&e.i!==t.i&&e.next.i!==t.i&&Yu(e,e.next,s,t))return!0;e=e.next}while(e!==s);return!1}function Yr(s,t){return He(s.prev,s,s.next)<0?He(s,t,s.next)>=0&&He(s,s.prev,t)>=0:He(s,t,s.prev)<0||He(s,s.next,t)<0}function Od(s,t){let e=s,n=!1,i=(s.x+t.x)/2,r=(s.y+t.y)/2;do e.y>r!=e.next.y>r&&e.next.y!==e.y&&i<(e.next.x-e.x)*(r-e.y)/(e.next.y-e.y)+e.x&&(n=!n),e=e.next;while(e!==s);return n}function Zu(s,t){let e=Dc(s.i,s.x,s.y),n=Dc(t.i,t.x,t.y),i=s.next,r=t.prev;return s.next=t,t.prev=s,e.next=i,i.prev=e,n.next=e,e.prev=n,r.next=n,n.prev=r,n}function $h(s,t,e,n){let i=Dc(s,t,e);return n?(i.next=n.next,i.prev=n,n.next.prev=i,n.next=i):(i.prev=i,i.next=i),i}function Zr(s){s.next.prev=s.prev,s.prev.next=s.next,s.prevZ&&(s.prevZ.nextZ=s.nextZ),s.nextZ&&(s.nextZ.prevZ=s.prevZ)}function Dc(s,t,e){return{i:s,x:t,y:e,prev:null,next:null,z:0,prevZ:null,nextZ:null,steiner:!1}}function Bd(s,t,e,n){let i=0;for(let r=t,a=e-n;r<e;r+=n)i+=(s[a]-s[r])*(s[r+1]+s[a+1]),a=r;return i}var Uc=class{static triangulate(t,e,n=2){return Sd(t,e,n)}},ri=class s{static area(t){let e=t.length,n=0;for(let i=e-1,r=0;r<e;i=r++)n+=t[i].x*t[r].y-t[r].x*t[i].y;return n*.5}static isClockWise(t){return s.area(t)<0}static triangulateShape(t,e){let n=[],i=[],r=[];Jh(t),Kh(n,t);let a=t.length;e.forEach(Jh);for(let l=0;l<e.length;l++)i.push(a),a+=e[l].length,Kh(n,e[l]);let o=Uc.triangulate(n,i);for(let l=0;l<o.length;l+=3)r.push(o.slice(l,l+3));return r}};function Jh(s){let t=s.length;t>2&&s[t-1].equals(s[0])&&s.pop()}function Kh(s,t){for(let e=0;e<t.length;e++)s.push(t[e].x),s.push(t[e].y)}var $r=class s extends ze{constructor(t=new os([new mt(.5,.5),new mt(-.5,.5),new mt(-.5,-.5),new mt(.5,-.5)]),e={}){super(),this.type="ExtrudeGeometry",this.parameters={shapes:t,options:e},t=Array.isArray(t)?t:[t];let n=this,i=[],r=[];for(let o=0,l=t.length;o<l;o++){let c=t[o];a(c)}this.setAttribute("position",new Me(i,3)),this.setAttribute("uv",new Me(r,2)),this.computeVertexNormals();function a(o){let l=[],c=e.curveSegments!==void 0?e.curveSegments:12,h=e.steps!==void 0?e.steps:1,u=e.depth!==void 0?e.depth:1,d=e.bevelEnabled!==void 0?e.bevelEnabled:!0,f=e.bevelThickness!==void 0?e.bevelThickness:.2,v=e.bevelSize!==void 0?e.bevelSize:f-.1,_=e.bevelOffset!==void 0?e.bevelOffset:0,g=e.bevelSegments!==void 0?e.bevelSegments:3,p=e.extrudePath,S=e.UVGenerator!==void 0?e.UVGenerator:Hd,M,y=!1,A,C,R,D;p&&(M=p.getSpacedPoints(h),y=!0,d=!1,A=p.computeFrenetFrames(h,!1),C=new H,R=new H,D=new H),d||(g=0,f=0,v=0,_=0);let T=o.extractPoints(c),w=T.shape,U=T.holes;if(!ri.isClockWise(w)){w=w.reverse();for(let dt=0,at=U.length;dt<at;dt++){let lt=U[dt];ri.isClockWise(lt)&&(U[dt]=lt.reverse())}}function k(dt){let lt=10000000000000001e-36,ot=dt[0];for(let Pt=1;Pt<=dt.length;Pt++){let xt=Pt%dt.length,Lt=dt[xt],ie=Lt.x-ot.x,ee=Lt.y-ot.y,P=ie*ie+ee*ee,b=Math.max(Math.abs(Lt.x),Math.abs(Lt.y),Math.abs(ot.x),Math.abs(ot.y)),$=lt*b*b;if(P<=$){dt.splice(xt,1),Pt--;continue}ot=Lt}}k(w),U.forEach(k);let V=U.length,Z=w;for(let dt=0;dt<V;dt++){let at=U[dt];w=w.concat(at)}function G(dt,at,lt){return at||console.error("THREE.ExtrudeGeometry: vec does not exist"),dt.clone().addScaledVector(at,lt)}let et=w.length;function X(dt,at,lt){let ot,Pt,xt,Lt=dt.x-at.x,ie=dt.y-at.y,ee=lt.x-dt.x,P=lt.y-dt.y,b=Lt*Lt+ie*ie,$=Lt*P-ie*ee;if(Math.abs($)>Number.EPSILON){let tt=Math.sqrt(b),gt=Math.sqrt(ee*ee+P*P),it=at.x-ie/tt,kt=at.y+Lt/tt,Tt=lt.x-P/gt,Vt=lt.y+ee/gt,Gt=((Tt-it)*P-(Vt-kt)*ee)/(Lt*P-ie*ee);ot=it+Lt*Gt-dt.x,Pt=kt+ie*Gt-dt.y;let _t=ot*ot+Pt*Pt;if(_t<=2)return new mt(ot,Pt);xt=Math.sqrt(_t/2)}else{let tt=!1;Lt>Number.EPSILON?ee>Number.EPSILON&&(tt=!0):Lt<-Number.EPSILON?ee<-Number.EPSILON&&(tt=!0):Math.sign(ie)===Math.sign(P)&&(tt=!0),tt?(ot=-ie,Pt=Lt,xt=Math.sqrt(b)):(ot=Lt,Pt=ie,xt=Math.sqrt(b/2))}return new mt(ot/xt,Pt/xt)}let ut=[];for(let dt=0,at=Z.length,lt=at-1,ot=dt+1;dt<at;dt++,lt++,ot++)lt===at&&(lt=0),ot===at&&(ot=0),ut[dt]=X(Z[dt],Z[lt],Z[ot]);let ft=[],At,zt=ut.concat();for(let dt=0,at=V;dt<at;dt++){let lt=U[dt];At=[];for(let ot=0,Pt=lt.length,xt=Pt-1,Lt=ot+1;ot<Pt;ot++,xt++,Lt++)xt===Pt&&(xt=0),Lt===Pt&&(Lt=0),At[ot]=X(lt[ot],lt[xt],lt[Lt]);ft.push(At),zt=zt.concat(At)}let Kt;if(g===0)Kt=ri.triangulateShape(Z,U);else{let dt=[],at=[];for(let lt=0;lt<g;lt++){let ot=lt/g,Pt=f*Math.cos(ot*Math.PI/2),xt=v*Math.sin(ot*Math.PI/2)+_;for(let Lt=0,ie=Z.length;Lt<ie;Lt++){let ee=G(Z[Lt],ut[Lt],xt);Ft(ee.x,ee.y,-Pt),ot===0&&dt.push(ee)}for(let Lt=0,ie=V;Lt<ie;Lt++){let ee=U[Lt];At=ft[Lt];let P=[];for(let b=0,$=ee.length;b<$;b++){let tt=G(ee[b],At[b],xt);Ft(tt.x,tt.y,-Pt),ot===0&&P.push(tt)}ot===0&&at.push(P)}}Kt=ri.triangulateShape(dt,at)}let re=Kt.length,st=v+_;for(let dt=0;dt<et;dt++){let at=d?G(w[dt],zt[dt],st):w[dt];y?(R.copy(A.normals[0]).multiplyScalar(at.x),C.copy(A.binormals[0]).multiplyScalar(at.y),D.copy(M[0]).add(R).add(C),Ft(D.x,D.y,D.z)):Ft(at.x,at.y,0)}for(let dt=1;dt<=h;dt++)for(let at=0;at<et;at++){let lt=d?G(w[at],zt[at],st):w[at];y?(R.copy(A.normals[dt]).multiplyScalar(lt.x),C.copy(A.binormals[dt]).multiplyScalar(lt.y),D.copy(M[dt]).add(R).add(C),Ft(D.x,D.y,D.z)):Ft(lt.x,lt.y,u/h*dt)}for(let dt=g-1;dt>=0;dt--){let at=dt/g,lt=f*Math.cos(at*Math.PI/2),ot=v*Math.sin(at*Math.PI/2)+_;for(let Pt=0,xt=Z.length;Pt<xt;Pt++){let Lt=G(Z[Pt],ut[Pt],ot);Ft(Lt.x,Lt.y,u+lt)}for(let Pt=0,xt=U.length;Pt<xt;Pt++){let Lt=U[Pt];At=ft[Pt];for(let ie=0,ee=Lt.length;ie<ee;ie++){let P=G(Lt[ie],At[ie],ot);y?Ft(P.x,P.y+M[h-1].y,M[h-1].x+lt):Ft(P.x,P.y,u+lt)}}}q(),nt();function q(){let dt=i.length/3;if(d){let at=0,lt=et*at;for(let ot=0;ot<re;ot++){let Pt=Kt[ot];Bt(Pt[2]+lt,Pt[1]+lt,Pt[0]+lt)}at=h+g*2,lt=et*at;for(let ot=0;ot<re;ot++){let Pt=Kt[ot];Bt(Pt[0]+lt,Pt[1]+lt,Pt[2]+lt)}}else{for(let at=0;at<re;at++){let lt=Kt[at];Bt(lt[2],lt[1],lt[0])}for(let at=0;at<re;at++){let lt=Kt[at];Bt(lt[0]+et*h,lt[1]+et*h,lt[2]+et*h)}}n.addGroup(dt,i.length/3-dt,0)}function nt(){let dt=i.length/3,at=0;vt(Z,at),at+=Z.length;for(let lt=0,ot=U.length;lt<ot;lt++){let Pt=U[lt];vt(Pt,at),at+=Pt.length}n.addGroup(dt,i.length/3-dt,1)}function vt(dt,at){let lt=dt.length;for(;--lt>=0;){let ot=lt,Pt=lt-1;Pt<0&&(Pt=dt.length-1);for(let xt=0,Lt=h+g*2;xt<Lt;xt++){let ie=et*xt,ee=et*(xt+1),P=at+ot+ie,b=at+Pt+ie,$=at+Pt+ee,tt=at+ot+ee;$t(P,b,$,tt)}}}function Ft(dt,at,lt){l.push(dt),l.push(at),l.push(lt)}function Bt(dt,at,lt){de(dt),de(at),de(lt);let ot=i.length/3,Pt=S.generateTopUV(n,i,ot-3,ot-2,ot-1);O(Pt[0]),O(Pt[1]),O(Pt[2])}function $t(dt,at,lt,ot){de(dt),de(at),de(ot),de(at),de(lt),de(ot);let Pt=i.length/3,xt=S.generateSideWallUV(n,i,Pt-6,Pt-3,Pt-2,Pt-1);O(xt[0]),O(xt[1]),O(xt[3]),O(xt[1]),O(xt[2]),O(xt[3])}function de(dt){i.push(l[dt*3+0]),i.push(l[dt*3+1]),i.push(l[dt*3+2])}function O(dt){r.push(dt.x),r.push(dt.y)}}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}toJSON(){let t=super.toJSON(),e=this.parameters.shapes,n=this.parameters.options;return zd(e,n,t)}static fromJSON(t,e){let n=[];for(let r=0,a=t.shapes.length;r<a;r++){let o=e[t.shapes[r]];n.push(o)}let i=t.options.extrudePath;return i!==void 0&&(t.options.extrudePath=new Ro[i.type]().fromJSON(i)),new s(n,t.options)}},Hd={generateTopUV:function(s,t,e,n,i){let r=t[e*3],a=t[e*3+1],o=t[n*3],l=t[n*3+1],c=t[i*3],h=t[i*3+1];return[new mt(r,a),new mt(o,l),new mt(c,h)]},generateSideWallUV:function(s,t,e,n,i,r){let a=t[e*3],o=t[e*3+1],l=t[e*3+2],c=t[n*3],h=t[n*3+1],u=t[n*3+2],d=t[i*3],f=t[i*3+1],v=t[i*3+2],_=t[r*3],g=t[r*3+1],p=t[r*3+2];return Math.abs(o-h)<Math.abs(a-c)?[new mt(a,1-l),new mt(c,1-u),new mt(d,1-v),new mt(_,1-p)]:[new mt(o,1-l),new mt(h,1-u),new mt(f,1-v),new mt(g,1-p)]}};function zd(s,t,e){if(e.shapes=[],Array.isArray(s))for(let n=0,i=s.length;n<i;n++){let r=s[n];e.shapes.push(r.uuid)}else e.shapes.push(s.uuid);return e.options=Object.assign({},t),t.extrudePath!==void 0&&(e.options.extrudePath=t.extrudePath.toJSON()),e}var Jr=class s extends ze{constructor(t=[new mt(0,-.5),new mt(.5,0),new mt(0,.5)],e=12,n=0,i=Math.PI*2){super(),this.type="LatheGeometry",this.parameters={points:t,segments:e,phiStart:n,phiLength:i},e=Math.floor(e),i=oe(i,0,Math.PI*2);let r=[],a=[],o=[],l=[],c=[],h=1/e,u=new H,d=new mt,f=new H,v=new H,_=new H,g=0,p=0;for(let S=0;S<=t.length-1;S++)switch(S){case 0:g=t[S+1].x-t[S].x,p=t[S+1].y-t[S].y,f.x=p*1,f.y=-g,f.z=p*0,_.copy(f),f.normalize(),l.push(f.x,f.y,f.z);break;case t.length-1:l.push(_.x,_.y,_.z);break;default:g=t[S+1].x-t[S].x,p=t[S+1].y-t[S].y,f.x=p*1,f.y=-g,f.z=p*0,v.copy(f),f.x+=_.x,f.y+=_.y,f.z+=_.z,f.normalize(),l.push(f.x,f.y,f.z),_.copy(v)}for(let S=0;S<=e;S++){let M=n+S*h*i,y=Math.sin(M),A=Math.cos(M);for(let C=0;C<=t.length-1;C++){u.x=t[C].x*y,u.y=t[C].y,u.z=t[C].x*A,a.push(u.x,u.y,u.z),d.x=S/e,d.y=C/(t.length-1),o.push(d.x,d.y);let R=l[3*C+0]*y,D=l[3*C+1],T=l[3*C+0]*A;c.push(R,D,T)}}for(let S=0;S<e;S++)for(let M=0;M<t.length-1;M++){let y=M+S*t.length,A=y,C=y+t.length,R=y+t.length+1,D=y+1;r.push(A,C,D),r.push(R,D,C)}this.setIndex(r),this.setAttribute("position",new Me(a,3)),this.setAttribute("uv",new Me(o,2)),this.setAttribute("normal",new Me(c,3))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.points,t.segments,t.phiStart,t.phiLength)}};var ce=class s extends ze{constructor(t=1,e=1,n=1,i=1){super(),this.type="PlaneGeometry",this.parameters={width:t,height:e,widthSegments:n,heightSegments:i};let r=t/2,a=e/2,o=Math.floor(n),l=Math.floor(i),c=o+1,h=l+1,u=t/o,d=e/l,f=[],v=[],_=[],g=[];for(let p=0;p<h;p++){let S=p*d-a;for(let M=0;M<c;M++){let y=M*u-r;v.push(y,-S,0),_.push(0,0,1),g.push(M/o),g.push(1-p/l)}}for(let p=0;p<l;p++)for(let S=0;S<o;S++){let M=S+c*p,y=S+c*(p+1),A=S+1+c*(p+1),C=S+1+c*p;f.push(M,y,C),f.push(y,A,C)}this.setIndex(f),this.setAttribute("position",new Me(v,3)),this.setAttribute("normal",new Me(_,3)),this.setAttribute("uv",new Me(g,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.width,t.height,t.widthSegments,t.heightSegments)}};var Kr=class s extends ze{constructor(t=new os([new mt(0,.5),new mt(-.5,-.5),new mt(.5,-.5)]),e=12){super(),this.type="ShapeGeometry",this.parameters={shapes:t,curveSegments:e};let n=[],i=[],r=[],a=[],o=0,l=0;if(Array.isArray(t)===!1)c(t);else for(let h=0;h<t.length;h++)c(t[h]),this.addGroup(o,l,h),o+=l,l=0;this.setIndex(n),this.setAttribute("position",new Me(i,3)),this.setAttribute("normal",new Me(r,3)),this.setAttribute("uv",new Me(a,2));function c(h){let u=i.length/3,d=h.extractPoints(e),f=d.shape,v=d.holes;ri.isClockWise(f)===!1&&(f=f.reverse());for(let g=0,p=v.length;g<p;g++){let S=v[g];ri.isClockWise(S)===!0&&(v[g]=S.reverse())}let _=ri.triangulateShape(f,v);for(let g=0,p=v.length;g<p;g++){let S=v[g];f=f.concat(S)}for(let g=0,p=f.length;g<p;g++){let S=f[g];i.push(S.x,S.y,0),r.push(0,0,1),a.push(S.x,S.y)}for(let g=0,p=_.length;g<p;g++){let S=_[g],M=S[0]+u,y=S[1]+u,A=S[2]+u;n.push(M,y,A),l+=3}}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}toJSON(){let t=super.toJSON(),e=this.parameters.shapes;return kd(e,t)}static fromJSON(t,e){let n=[];for(let i=0,r=t.shapes.length;i<r;i++){let a=e[t.shapes[i]];n.push(a)}return new s(n,t.curveSegments)}};function kd(s,t){if(t.shapes=[],Array.isArray(s))for(let e=0,n=s.length;e<n;e++){let i=s[e];t.shapes.push(i.uuid)}else t.shapes.push(s.uuid);return t}var cs=class s extends ze{constructor(t=1,e=32,n=16,i=0,r=Math.PI*2,a=0,o=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:t,widthSegments:e,heightSegments:n,phiStart:i,phiLength:r,thetaStart:a,thetaLength:o},e=Math.max(3,Math.floor(e)),n=Math.max(2,Math.floor(n));let l=Math.min(a+o,Math.PI),c=0,h=[],u=new H,d=new H,f=[],v=[],_=[],g=[];for(let p=0;p<=n;p++){let S=[],M=p/n,y=0;p===0&&a===0?y=.5/e:p===n&&l===Math.PI&&(y=-.5/e);for(let A=0;A<=e;A++){let C=A/e;u.x=-t*Math.cos(i+C*r)*Math.sin(a+M*o),u.y=t*Math.cos(a+M*o),u.z=t*Math.sin(i+C*r)*Math.sin(a+M*o),v.push(u.x,u.y,u.z),d.copy(u).normalize(),_.push(d.x,d.y,d.z),g.push(C+y,1-M),S.push(c++)}h.push(S)}for(let p=0;p<n;p++)for(let S=0;S<e;S++){let M=h[p][S+1],y=h[p][S],A=h[p+1][S],C=h[p+1][S+1];(p!==0||a>0)&&f.push(M,y,C),(p!==n-1||l<Math.PI)&&f.push(y,A,C)}this.setIndex(f),this.setAttribute("position",new Me(v,3)),this.setAttribute("normal",new Me(_,3)),this.setAttribute("uv",new Me(g,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.radius,t.widthSegments,t.heightSegments,t.phiStart,t.phiLength,t.thetaStart,t.thetaLength)}};var hs=class s extends ze{constructor(t=1,e=.4,n=12,i=48,r=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:t,tube:e,radialSegments:n,tubularSegments:i,arc:r},n=Math.floor(n),i=Math.floor(i);let a=[],o=[],l=[],c=[],h=new H,u=new H,d=new H;for(let f=0;f<=n;f++)for(let v=0;v<=i;v++){let _=v/i*r,g=f/n*Math.PI*2;u.x=(t+e*Math.cos(g))*Math.cos(_),u.y=(t+e*Math.cos(g))*Math.sin(_),u.z=e*Math.sin(g),o.push(u.x,u.y,u.z),h.x=t*Math.cos(_),h.y=t*Math.sin(_),d.subVectors(u,h).normalize(),l.push(d.x,d.y,d.z),c.push(v/i),c.push(f/n)}for(let f=1;f<=n;f++)for(let v=1;v<=i;v++){let _=(i+1)*f+v-1,g=(i+1)*(f-1)+v-1,p=(i+1)*(f-1)+v,S=(i+1)*f+v;a.push(_,g,S),a.push(g,p,S)}this.setIndex(a),this.setAttribute("position",new Me(o,3)),this.setAttribute("normal",new Me(l,3)),this.setAttribute("uv",new Me(c,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.radius,t.tube,t.radialSegments,t.tubularSegments,t.arc)}};var Jn=class s extends ze{constructor(t=new Gr(new H(-1,-1,0),new H(-1,1,0),new H(1,1,0)),e=64,n=1,i=8,r=!1){super(),this.type="TubeGeometry",this.parameters={path:t,tubularSegments:e,radius:n,radialSegments:i,closed:r};let a=t.computeFrenetFrames(e,r);this.tangents=a.tangents,this.normals=a.normals,this.binormals=a.binormals;let o=new H,l=new H,c=new mt,h=new H,u=[],d=[],f=[],v=[];_(),this.setIndex(v),this.setAttribute("position",new Me(u,3)),this.setAttribute("normal",new Me(d,3)),this.setAttribute("uv",new Me(f,2));function _(){for(let M=0;M<e;M++)g(M);g(r===!1?e:0),S(),p()}function g(M){h=t.getPointAt(M/e,h);let y=a.normals[M],A=a.binormals[M];for(let C=0;C<=i;C++){let R=C/i*Math.PI*2,D=Math.sin(R),T=-Math.cos(R);l.x=T*y.x+D*A.x,l.y=T*y.y+D*A.y,l.z=T*y.z+D*A.z,l.normalize(),d.push(l.x,l.y,l.z),o.x=h.x+n*l.x,o.y=h.y+n*l.y,o.z=h.z+n*l.z,u.push(o.x,o.y,o.z)}}function p(){for(let M=1;M<=e;M++)for(let y=1;y<=i;y++){let A=(i+1)*(M-1)+(y-1),C=(i+1)*M+(y-1),R=(i+1)*M+y,D=(i+1)*(M-1)+y;v.push(A,C,D),v.push(C,R,D)}}function S(){for(let M=0;M<=e;M++)for(let y=0;y<=i;y++)c.x=M/e,c.y=y/i,f.push(c.x,c.y)}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}toJSON(){let t=super.toJSON();return t.path=this.parameters.path.toJSON(),t}static fromJSON(t){return new s(new Ro[t.path.type]().fromJSON(t.path),t.tubularSegments,t.radius,t.radialSegments,t.closed)}};var Qr=class extends be{constructor(t){super(t),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},Yt=class extends Ai{constructor(t){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new Et(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new Et(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=Kc,this.normalScale=new mt(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Cn,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.defines={STANDARD:""},this.color.copy(t.color),this.roughness=t.roughness,this.metalness=t.metalness,this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.emissive.copy(t.emissive),this.emissiveMap=t.emissiveMap,this.emissiveIntensity=t.emissiveIntensity,this.bumpMap=t.bumpMap,this.bumpScale=t.bumpScale,this.normalMap=t.normalMap,this.normalMapType=t.normalMapType,this.normalScale.copy(t.normalScale),this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.roughnessMap=t.roughnessMap,this.metalnessMap=t.metalnessMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.envMapIntensity=t.envMapIntensity,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.flatShading=t.flatShading,this.fog=t.fog,this}},he=class extends Yt{constructor(t){super(),this.isMeshPhysicalMaterial=!0,this.defines={STANDARD:"",PHYSICAL:""},this.type="MeshPhysicalMaterial",this.anisotropyRotation=0,this.anisotropyMap=null,this.clearcoatMap=null,this.clearcoatRoughness=0,this.clearcoatRoughnessMap=null,this.clearcoatNormalScale=new mt(1,1),this.clearcoatNormalMap=null,this.ior=1.5,Object.defineProperty(this,"reflectivity",{get:function(){return oe(2.5*(this.ior-1)/(this.ior+1),0,1)},set:function(e){this.ior=(1+.4*e)/(1-.4*e)}}),this.iridescenceMap=null,this.iridescenceIOR=1.3,this.iridescenceThicknessRange=[100,400],this.iridescenceThicknessMap=null,this.sheenColor=new Et(0),this.sheenColorMap=null,this.sheenRoughness=1,this.sheenRoughnessMap=null,this.transmissionMap=null,this.thickness=0,this.thicknessMap=null,this.attenuationDistance=1/0,this.attenuationColor=new Et(1,1,1),this.specularIntensity=1,this.specularIntensityMap=null,this.specularColor=new Et(1,1,1),this.specularColorMap=null,this._anisotropy=0,this._clearcoat=0,this._dispersion=0,this._iridescence=0,this._sheen=0,this._transmission=0,this.setValues(t)}get anisotropy(){return this._anisotropy}set anisotropy(t){this._anisotropy>0!=t>0&&this.version++,this._anisotropy=t}get clearcoat(){return this._clearcoat}set clearcoat(t){this._clearcoat>0!=t>0&&this.version++,this._clearcoat=t}get iridescence(){return this._iridescence}set iridescence(t){this._iridescence>0!=t>0&&this.version++,this._iridescence=t}get dispersion(){return this._dispersion}set dispersion(t){this._dispersion>0!=t>0&&this.version++,this._dispersion=t}get sheen(){return this._sheen}set sheen(t){this._sheen>0!=t>0&&this.version++,this._sheen=t}get transmission(){return this._transmission}set transmission(t){this._transmission>0!=t>0&&this.version++,this._transmission=t}copy(t){return super.copy(t),this.defines={STANDARD:"",PHYSICAL:""},this.anisotropy=t.anisotropy,this.anisotropyRotation=t.anisotropyRotation,this.anisotropyMap=t.anisotropyMap,this.clearcoat=t.clearcoat,this.clearcoatMap=t.clearcoatMap,this.clearcoatRoughness=t.clearcoatRoughness,this.clearcoatRoughnessMap=t.clearcoatRoughnessMap,this.clearcoatNormalMap=t.clearcoatNormalMap,this.clearcoatNormalScale.copy(t.clearcoatNormalScale),this.dispersion=t.dispersion,this.ior=t.ior,this.iridescence=t.iridescence,this.iridescenceMap=t.iridescenceMap,this.iridescenceIOR=t.iridescenceIOR,this.iridescenceThicknessRange=[...t.iridescenceThicknessRange],this.iridescenceThicknessMap=t.iridescenceThicknessMap,this.sheen=t.sheen,this.sheenColor.copy(t.sheenColor),this.sheenColorMap=t.sheenColorMap,this.sheenRoughness=t.sheenRoughness,this.sheenRoughnessMap=t.sheenRoughnessMap,this.transmission=t.transmission,this.transmissionMap=t.transmissionMap,this.thickness=t.thickness,this.thicknessMap=t.thicknessMap,this.attenuationDistance=t.attenuationDistance,this.attenuationColor.copy(t.attenuationColor),this.specularIntensity=t.specularIntensity,this.specularIntensityMap=t.specularIntensityMap,this.specularColor.copy(t.specularColor),this.specularColorMap=t.specularColorMap,this}};var Io=class extends Ai{constructor(t){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=Pu,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(t)}copy(t){return super.copy(t),this.depthPacking=t.depthPacking,this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this}},Po=class extends Ai{constructor(t){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(t)}copy(t){return super.copy(t),this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this}};function po(s,t){return!s||s.constructor===t?s:typeof t.BYTES_PER_ELEMENT=="number"?new t(s):Array.prototype.slice.call(s)}function Vd(s){return ArrayBuffer.isView(s)&&!(s instanceof DataView)}var us=class{constructor(t,e,n,i){this.parameterPositions=t,this._cachedIndex=0,this.resultBuffer=i!==void 0?i:new e.constructor(n),this.sampleValues=e,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(t){let e=this.parameterPositions,n=this._cachedIndex,i=e[n],r=e[n-1];n:{t:{let a;e:{i:if(!(t<i)){for(let o=n+2;;){if(i===void 0){if(t<r)break i;return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===o)break;if(r=i,i=e[++n],t<i)break t}a=e.length;break e}if(!(t>=r)){let o=e[1];t<o&&(n=2,r=o);for(let l=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===l)break;if(i=r,r=e[--n-1],t>=r)break t}a=n,n=0;break e}break n}for(;n<a;){let o=n+a>>>1;t<e[o]?a=o:n=o+1}if(i=e[n],r=e[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(i===void 0)return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,i)}return this.interpolate_(n,r,t,i)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(t){let e=this.resultBuffer,n=this.sampleValues,i=this.valueSize,r=t*i;for(let a=0;a!==i;++a)e[a]=n[r+a];return e}interpolate_(){throw new Error("call to abstract method")}intervalChanged_(){}},Lo=class extends us{constructor(t,e,n,i){super(t,e,n,i),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:Tc,endingEnd:Tc}}intervalChanged_(t,e,n){let i=this.parameterPositions,r=t-2,a=t+1,o=i[r],l=i[a];if(o===void 0)switch(this.getSettings_().endingStart){case Ac:r=t,o=2*e-n;break;case Rc:r=i.length-2,o=e+i[r]-i[r+1];break;default:r=t,o=n}if(l===void 0)switch(this.getSettings_().endingEnd){case Ac:a=t,l=2*n-e;break;case Rc:a=1,l=n+i[1]-i[0];break;default:a=t-1,l=e}let c=(n-e)*.5,h=this.valueSize;this._weightPrev=c/(e-o),this._weightNext=c/(l-n),this._offsetPrev=r*h,this._offsetNext=a*h}interpolate_(t,e,n,i){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=t*o,c=l-o,h=this._offsetPrev,u=this._offsetNext,d=this._weightPrev,f=this._weightNext,v=(n-e)/(i-e),_=v*v,g=_*v,p=-d*g+2*d*_-d*v,S=(1+d)*g+(-1.5-2*d)*_+(-.5+d)*v+1,M=(-1-f)*g+(1.5+f)*_+.5*v,y=f*g-f*_;for(let A=0;A!==o;++A)r[A]=p*a[h+A]+S*a[c+A]+M*a[l+A]+y*a[u+A];return r}},Do=class extends us{constructor(t,e,n,i){super(t,e,n,i)}interpolate_(t,e,n,i){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=t*o,c=l-o,h=(n-e)/(i-e),u=1-h;for(let d=0;d!==o;++d)r[d]=a[c+d]*u+a[l+d]*h;return r}},Uo=class extends us{constructor(t,e,n,i){super(t,e,n,i)}interpolate_(t){return this.copySampleValue_(t-1)}},Ln=class{constructor(t,e,n,i){if(t===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(e===void 0||e.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+t);this.name=t,this.times=po(e,this.TimeBufferType),this.values=po(n,this.ValueBufferType),this.setInterpolation(i||this.DefaultInterpolation)}static toJSON(t){let e=t.constructor,n;if(e.toJSON!==this.toJSON)n=e.toJSON(t);else{n={name:t.name,times:po(t.times,Array),values:po(t.values,Array)};let i=t.getInterpolation();i!==t.DefaultInterpolation&&(n.interpolation=i)}return n.type=t.ValueTypeName,n}InterpolantFactoryMethodDiscrete(t){return new Uo(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodLinear(t){return new Do(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodSmooth(t){return new Lo(this.times,this.values,this.getValueSize(),t)}setInterpolation(t){let e;switch(t){case Tr:e=this.InterpolantFactoryMethodDiscrete;break;case xo:e=this.InterpolantFactoryMethodLinear;break;case mo:e=this.InterpolantFactoryMethodSmooth;break}if(e===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(t!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return console.warn("THREE.KeyframeTrack:",n),this}return this.createInterpolant=e,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return Tr;case this.InterpolantFactoryMethodLinear:return xo;case this.InterpolantFactoryMethodSmooth:return mo}}getValueSize(){return this.values.length/this.times.length}shift(t){if(t!==0){let e=this.times;for(let n=0,i=e.length;n!==i;++n)e[n]+=t}return this}scale(t){if(t!==1){let e=this.times;for(let n=0,i=e.length;n!==i;++n)e[n]*=t}return this}trim(t,e){let n=this.times,i=n.length,r=0,a=i-1;for(;r!==i&&n[r]<t;)++r;for(;a!==-1&&n[a]>e;)--a;if(++a,r!==0||a!==i){r>=a&&(a=Math.max(a,1),r=a-1);let o=this.getValueSize();this.times=n.slice(r,a),this.values=this.values.slice(r*o,a*o)}return this}validate(){let t=!0,e=this.getValueSize();e-Math.floor(e)!==0&&(console.error("THREE.KeyframeTrack: Invalid value size in track.",this),t=!1);let n=this.times,i=this.values,r=n.length;r===0&&(console.error("THREE.KeyframeTrack: Track is empty.",this),t=!1);let a=null;for(let o=0;o!==r;o++){let l=n[o];if(typeof l=="number"&&isNaN(l)){console.error("THREE.KeyframeTrack: Time is not a valid number.",this,o,l),t=!1;break}if(a!==null&&a>l){console.error("THREE.KeyframeTrack: Out of order keys.",this,o,l,a),t=!1;break}a=l}if(i!==void 0&&Vd(i))for(let o=0,l=i.length;o!==l;++o){let c=i[o];if(isNaN(c)){console.error("THREE.KeyframeTrack: Value is not a valid number.",this,o,c),t=!1;break}}return t}optimize(){let t=this.times.slice(),e=this.values.slice(),n=this.getValueSize(),i=this.getInterpolation()===mo,r=t.length-1,a=1;for(let o=1;o<r;++o){let l=!1,c=t[o],h=t[o+1];if(c!==h&&(o!==1||c!==t[0]))if(i)l=!0;else{let u=o*n,d=u-n,f=u+n;for(let v=0;v!==n;++v){let _=e[u+v];if(_!==e[d+v]||_!==e[f+v]){l=!0;break}}}if(l){if(o!==a){t[a]=t[o];let u=o*n,d=a*n;for(let f=0;f!==n;++f)e[d+f]=e[u+f]}++a}}if(r>0){t[a]=t[r];for(let o=r*n,l=a*n,c=0;c!==n;++c)e[l+c]=e[o+c];++a}return a!==t.length?(this.times=t.slice(0,a),this.values=e.slice(0,a*n)):(this.times=t,this.values=e),this}clone(){let t=this.times.slice(),e=this.values.slice(),n=this.constructor,i=new n(this.name,t,e);return i.createInterpolant=this.createInterpolant,i}};Ln.prototype.ValueTypeName="";Ln.prototype.TimeBufferType=Float32Array;Ln.prototype.ValueBufferType=Float32Array;Ln.prototype.DefaultInterpolation=xo;var qi=class extends Ln{constructor(t,e,n){super(t,e,n)}};qi.prototype.ValueTypeName="bool";qi.prototype.ValueBufferType=Array;qi.prototype.DefaultInterpolation=Tr;qi.prototype.InterpolantFactoryMethodLinear=void 0;qi.prototype.InterpolantFactoryMethodSmooth=void 0;var No=class extends Ln{constructor(t,e,n,i){super(t,e,n,i)}};No.prototype.ValueTypeName="color";var Fo=class extends Ln{constructor(t,e,n,i){super(t,e,n,i)}};Fo.prototype.ValueTypeName="number";var Oo=class extends us{constructor(t,e,n,i){super(t,e,n,i)}interpolate_(t,e,n,i){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=(n-e)/(i-e),c=t*o;for(let h=c+o;c!==h;c+=4)En.slerpFlat(r,0,a,c-o,a,c,l);return r}},jr=class extends Ln{constructor(t,e,n,i){super(t,e,n,i)}InterpolantFactoryMethodLinear(t){return new Oo(this.times,this.values,this.getValueSize(),t)}};jr.prototype.ValueTypeName="quaternion";jr.prototype.InterpolantFactoryMethodSmooth=void 0;var Yi=class extends Ln{constructor(t,e,n){super(t,e,n)}};Yi.prototype.ValueTypeName="string";Yi.prototype.ValueBufferType=Array;Yi.prototype.DefaultInterpolation=Tr;Yi.prototype.InterpolantFactoryMethodLinear=void 0;Yi.prototype.InterpolantFactoryMethodSmooth=void 0;var Bo=class extends Ln{constructor(t,e,n,i){super(t,e,n,i)}};Bo.prototype.ValueTypeName="vector";var zs={enabled:!1,files:{},add:function(s,t){this.enabled!==!1&&(this.files[s]=t)},get:function(s){if(this.enabled!==!1)return this.files[s]},remove:function(s){delete this.files[s]},clear:function(){this.files={}}},Ho=class{constructor(t,e,n){let i=this,r=!1,a=0,o=0,l,c=[];this.onStart=void 0,this.onLoad=t,this.onProgress=e,this.onError=n,this.abortController=new AbortController,this.itemStart=function(h){o++,r===!1&&i.onStart!==void 0&&i.onStart(h,a,o),r=!0},this.itemEnd=function(h){a++,i.onProgress!==void 0&&i.onProgress(h,a,o),a===o&&(r=!1,i.onLoad!==void 0&&i.onLoad())},this.itemError=function(h){i.onError!==void 0&&i.onError(h)},this.resolveURL=function(h){return l?l(h):h},this.setURLModifier=function(h){return l=h,this},this.addHandler=function(h,u){return c.push(h,u),this},this.removeHandler=function(h){let u=c.indexOf(h);return u!==-1&&c.splice(u,2),this},this.getHandler=function(h){for(let u=0,d=c.length;u<d;u+=2){let f=c[u],v=c[u+1];if(f.global&&(f.lastIndex=0),f.test(h))return v}return null},this.abort=function(){return this.abortController.abort(),this.abortController=new AbortController,this}}},$u=new Ho,Zi=class{constructor(t){this.manager=t!==void 0?t:$u,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={}}load(){}loadAsync(t,e){let n=this;return new Promise(function(i,r){n.load(t,i,e,r)})}parse(){}setCrossOrigin(t){return this.crossOrigin=t,this}setWithCredentials(t){return this.withCredentials=t,this}setPath(t){return this.path=t,this}setResourcePath(t){return this.resourcePath=t,this}setRequestHeader(t){return this.requestHeader=t,this}abort(){return this}};Zi.DEFAULT_MATERIAL_NAME="__DEFAULT";var Mi={},Nc=class extends Error{constructor(t,e){super(t),this.response=e}},zo=class extends Zi{constructor(t){super(t),this.mimeType="",this.responseType="",this._abortController=new AbortController}load(t,e,n,i){t===void 0&&(t=""),this.path!==void 0&&(t=this.path+t),t=this.manager.resolveURL(t);let r=zs.get(`file:${t}`);if(r!==void 0)return this.manager.itemStart(t),setTimeout(()=>{e&&e(r),this.manager.itemEnd(t)},0),r;if(Mi[t]!==void 0){Mi[t].push({onLoad:e,onProgress:n,onError:i});return}Mi[t]=[],Mi[t].push({onLoad:e,onProgress:n,onError:i});let a=new Request(t,{headers:new Headers(this.requestHeader),credentials:this.withCredentials?"include":"same-origin",signal:typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal}),o=this.mimeType,l=this.responseType;fetch(a).then(c=>{if(c.status===200||c.status===0){if(c.status===0&&console.warn("THREE.FileLoader: HTTP Status 0 received."),typeof ReadableStream>"u"||c.body===void 0||c.body.getReader===void 0)return c;let h=Mi[t],u=c.body.getReader(),d=c.headers.get("X-File-Size")||c.headers.get("Content-Length"),f=d?parseInt(d):0,v=f!==0,_=0,g=new ReadableStream({start(p){S();function S(){u.read().then(({done:M,value:y})=>{if(M)p.close();else{_+=y.byteLength;let A=new ProgressEvent("progress",{lengthComputable:v,loaded:_,total:f});for(let C=0,R=h.length;C<R;C++){let D=h[C];D.onProgress&&D.onProgress(A)}p.enqueue(y),S()}},M=>{p.error(M)})}}});return new Response(g)}else throw new Nc(`fetch for "${c.url}" responded with ${c.status}: ${c.statusText}`,c)}).then(c=>{switch(l){case"arraybuffer":return c.arrayBuffer();case"blob":return c.blob();case"document":return c.text().then(h=>new DOMParser().parseFromString(h,o));case"json":return c.json();default:if(o==="")return c.text();{let u=/charset="?([^;"\s]*)"?/i.exec(o),d=u&&u[1]?u[1].toLowerCase():void 0,f=new TextDecoder(d);return c.arrayBuffer().then(v=>f.decode(v))}}}).then(c=>{zs.add(`file:${t}`,c);let h=Mi[t];delete Mi[t];for(let u=0,d=h.length;u<d;u++){let f=h[u];f.onLoad&&f.onLoad(c)}}).catch(c=>{let h=Mi[t];if(h===void 0)throw this.manager.itemError(t),c;delete Mi[t];for(let u=0,d=h.length;u<d;u++){let f=h[u];f.onError&&f.onError(c)}this.manager.itemError(t)}).finally(()=>{this.manager.itemEnd(t)}),this.manager.itemStart(t)}setResponseType(t){return this.responseType=t,this}setMimeType(t){return this.mimeType=t,this}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var Bs=new WeakMap,ko=class extends Zi{constructor(t){super(t)}load(t,e,n,i){this.path!==void 0&&(t=this.path+t),t=this.manager.resolveURL(t);let r=this,a=zs.get(`image:${t}`);if(a!==void 0){if(a.complete===!0)r.manager.itemStart(t),setTimeout(function(){e&&e(a),r.manager.itemEnd(t)},0);else{let u=Bs.get(a);u===void 0&&(u=[],Bs.set(a,u)),u.push({onLoad:e,onError:i})}return a}let o=Gs("img");function l(){h(),e&&e(this);let u=Bs.get(this)||[];for(let d=0;d<u.length;d++){let f=u[d];f.onLoad&&f.onLoad(this)}Bs.delete(this),r.manager.itemEnd(t)}function c(u){h(),i&&i(u),zs.remove(`image:${t}`);let d=Bs.get(this)||[];for(let f=0;f<d.length;f++){let v=d[f];v.onError&&v.onError(u)}Bs.delete(this),r.manager.itemError(t),r.manager.itemEnd(t)}function h(){o.removeEventListener("load",l,!1),o.removeEventListener("error",c,!1)}return o.addEventListener("load",l,!1),o.addEventListener("error",c,!1),t.slice(0,5)!=="data:"&&this.crossOrigin!==void 0&&(o.crossOrigin=this.crossOrigin),zs.add(`image:${t}`,o),r.manager.itemStart(t),o.src=t,o}};var ta=class extends Zi{constructor(t){super(t)}load(t,e,n,i){let r=this,a=new Or,o=new zo(this.manager);return o.setResponseType("arraybuffer"),o.setRequestHeader(this.requestHeader),o.setPath(this.path),o.setWithCredentials(r.withCredentials),o.load(t,function(l){let c;try{c=r.parse(l)}catch(h){if(i!==void 0)i(h);else{console.error(h);return}}c.image!==void 0?a.image=c.image:c.data!==void 0&&(a.image.width=c.width,a.image.height=c.height,a.image.data=c.data),a.wrapS=c.wrapS!==void 0?c.wrapS:si,a.wrapT=c.wrapT!==void 0?c.wrapT:si,a.magFilter=c.magFilter!==void 0?c.magFilter:Ke,a.minFilter=c.minFilter!==void 0?c.minFilter:Ke,a.anisotropy=c.anisotropy!==void 0?c.anisotropy:1,c.colorSpace!==void 0&&(a.colorSpace=c.colorSpace),c.flipY!==void 0&&(a.flipY=c.flipY),c.format!==void 0&&(a.format=c.format),c.type!==void 0&&(a.type=c.type),c.mipmaps!==void 0&&(a.mipmaps=c.mipmaps,a.minFilter=Qn),c.mipmapCount===1&&(a.minFilter=Ke),c.generateMipmaps!==void 0&&(a.generateMipmaps=c.generateMipmaps),a.needsUpdate=!0,e&&e(a,c)},n,i),a}},ea=class extends Zi{constructor(t){super(t)}load(t,e,n,i){let r=new Qe,a=new ko(this.manager);return a.setCrossOrigin(this.crossOrigin),a.setPath(this.path),a.load(t,function(o){r.image=o,r.needsUpdate=!0,e!==void 0&&e(r)},n,i),r}},fs=class extends tn{constructor(t,e=1){super(),this.isLight=!0,this.type="Light",this.color=new Et(t),this.intensity=e}dispose(){}copy(t,e){return super.copy(t,e),this.color.copy(t.color),this.intensity=t.intensity,this}toJSON(t){let e=super.toJSON(t);return e.object.color=this.color.getHex(),e.object.intensity=this.intensity,this.groundColor!==void 0&&(e.object.groundColor=this.groundColor.getHex()),this.distance!==void 0&&(e.object.distance=this.distance),this.angle!==void 0&&(e.object.angle=this.angle),this.decay!==void 0&&(e.object.decay=this.decay),this.penumbra!==void 0&&(e.object.penumbra=this.penumbra),this.shadow!==void 0&&(e.object.shadow=this.shadow.toJSON()),this.target!==void 0&&(e.object.target=this.target.uuid),e}},na=class extends fs{constructor(t,e,n){super(t,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(tn.DEFAULT_UP),this.updateMatrix(),this.groundColor=new Et(e)}copy(t,e){return super.copy(t,e),this.groundColor.copy(t.groundColor),this}},wc=new ge,Qh=new H,jh=new H,ia=class{constructor(t){this.camera=t,this.intensity=1,this.bias=0,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new mt(512,512),this.mapType=Dn,this.map=null,this.mapPass=null,this.matrix=new ge,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Zs,this._frameExtents=new mt(1,1),this._viewportCount=1,this._viewports=[new Te(0,0,1,1)]}getViewportCount(){return this._viewportCount}getFrustum(){return this._frustum}updateMatrices(t){let e=this.camera,n=this.matrix;Qh.setFromMatrixPosition(t.matrixWorld),e.position.copy(Qh),jh.setFromMatrixPosition(t.target.matrixWorld),e.lookAt(jh),e.updateMatrixWorld(),wc.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),this._frustum.setFromProjectionMatrix(wc,e.coordinateSystem,e.reversedDepth),e.reversedDepth?n.set(.5,0,0,.5,0,.5,0,.5,0,0,1,0,0,0,0,1):n.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1),n.multiply(wc)}getViewport(t){return this._viewports[t]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(t){return this.camera=t.camera.clone(),this.intensity=t.intensity,this.bias=t.bias,this.radius=t.radius,this.autoUpdate=t.autoUpdate,this.needsUpdate=t.needsUpdate,this.normalBias=t.normalBias,this.blurSamples=t.blurSamples,this.mapSize.copy(t.mapSize),this}clone(){return new this.constructor().copy(this)}toJSON(){let t={};return this.intensity!==1&&(t.intensity=this.intensity),this.bias!==0&&(t.bias=this.bias),this.normalBias!==0&&(t.normalBias=this.normalBias),this.radius!==1&&(t.radius=this.radius),(this.mapSize.x!==512||this.mapSize.y!==512)&&(t.mapSize=this.mapSize.toArray()),t.camera=this.camera.toJSON(!1).object,delete t.camera.matrix,t}},Fc=class extends ia{constructor(){super(new on(50,1,.5,500)),this.isSpotLightShadow=!0,this.focus=1,this.aspect=1}updateMatrices(t){let e=this.camera,n=Cr*2*t.angle*this.focus,i=this.mapSize.width/this.mapSize.height*this.aspect,r=t.distance||e.far;(n!==e.fov||i!==e.aspect||r!==e.far)&&(e.fov=n,e.aspect=i,e.far=r,e.updateProjectionMatrix()),super.updateMatrices(t)}copy(t){return super.copy(t),this.focus=t.focus,this}},De=class extends fs{constructor(t,e,n=0,i=Math.PI/3,r=0,a=2){super(t,e),this.isSpotLight=!0,this.type="SpotLight",this.position.copy(tn.DEFAULT_UP),this.updateMatrix(),this.target=new tn,this.distance=n,this.angle=i,this.penumbra=r,this.decay=a,this.map=null,this.shadow=new Fc}get power(){return this.intensity*Math.PI}set power(t){this.intensity=t/Math.PI}dispose(){this.shadow.dispose()}copy(t,e){return super.copy(t,e),this.distance=t.distance,this.angle=t.angle,this.penumbra=t.penumbra,this.decay=t.decay,this.target=t.target.clone(),this.shadow=t.shadow.clone(),this}},tu=new ge,Sr=new H,bc=new H,Oc=class extends ia{constructor(){super(new on(90,1,.5,500)),this.isPointLightShadow=!0,this._frameExtents=new mt(4,2),this._viewportCount=6,this._viewports=[new Te(2,1,1,1),new Te(0,1,1,1),new Te(3,1,1,1),new Te(1,1,1,1),new Te(3,0,1,1),new Te(1,0,1,1)],this._cubeDirections=[new H(1,0,0),new H(-1,0,0),new H(0,0,1),new H(0,0,-1),new H(0,1,0),new H(0,-1,0)],this._cubeUps=[new H(0,1,0),new H(0,1,0),new H(0,1,0),new H(0,1,0),new H(0,0,1),new H(0,0,-1)]}updateMatrices(t,e=0){let n=this.camera,i=this.matrix,r=t.distance||n.far;r!==n.far&&(n.far=r,n.updateProjectionMatrix()),Sr.setFromMatrixPosition(t.matrixWorld),n.position.copy(Sr),bc.copy(n.position),bc.add(this._cubeDirections[e]),n.up.copy(this._cubeUps[e]),n.lookAt(bc),n.updateMatrixWorld(),i.makeTranslation(-Sr.x,-Sr.y,-Sr.z),tu.multiplyMatrices(n.projectionMatrix,n.matrixWorldInverse),this._frustum.setFromProjectionMatrix(tu,n.coordinateSystem,n.reversedDepth)}},$i=class extends fs{constructor(t,e,n=0,i=2){super(t,e),this.isPointLight=!0,this.type="PointLight",this.distance=n,this.decay=i,this.shadow=new Oc}get power(){return this.intensity*4*Math.PI}set power(t){this.intensity=t/(4*Math.PI)}dispose(){this.shadow.dispose()}copy(t,e){return super.copy(t,e),this.distance=t.distance,this.decay=t.decay,this.shadow=t.shadow.clone(),this}},sa=class extends rs{constructor(t=-1,e=1,n=1,i=-1,r=.1,a=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=t,this.right=e,this.top=n,this.bottom=i,this.near=r,this.far=a,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.left=t.left,this.right=t.right,this.top=t.top,this.bottom=t.bottom,this.near=t.near,this.far=t.far,this.zoom=t.zoom,this.view=t.view===null?null:Object.assign({},t.view),this}setViewOffset(t,e,n,i,r,a){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=i,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=(this.right-this.left)/(2*this.zoom),e=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,i=(this.top+this.bottom)/2,r=n-t,a=n+t,o=i+e,l=i-e;if(this.view!==null&&this.view.enabled){let c=(this.right-this.left)/this.view.fullWidth/this.zoom,h=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=c*this.view.offsetX,a=r+c*this.view.width,o-=h*this.view.offsetY,l=o-h*this.view.height}this.projectionMatrix.makeOrthographic(r,a,o,l,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.zoom=this.zoom,e.object.left=this.left,e.object.right=this.right,e.object.top=this.top,e.object.bottom=this.bottom,e.object.near=this.near,e.object.far=this.far,this.view!==null&&(e.object.view=Object.assign({},this.view)),e}},Bc=class extends ia{constructor(){super(new sa(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},ra=class extends fs{constructor(t,e){super(t,e),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(tn.DEFAULT_UP),this.updateMatrix(),this.target=new tn,this.shadow=new Bc}dispose(){this.shadow.dispose()}copy(t){return super.copy(t),this.target=t.target.clone(),this.shadow=t.shadow.clone(),this}};var aa=class extends ze{constructor(){super(),this.isInstancedBufferGeometry=!0,this.type="InstancedBufferGeometry",this.instanceCount=1/0}copy(t){return super.copy(t),this.instanceCount=t.instanceCount,this}toJSON(){let t=super.toJSON();return t.instanceCount=this.instanceCount,t.isInstancedBufferGeometry=!0,t}};var Vo=class extends on{constructor(t=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=t}};var nh="\\[\\]\\.:\\/",Gd=new RegExp("["+nh+"]","g"),ih="[^"+nh+"]",Wd="[^"+nh.replace("\\.","")+"]",Xd=/((?:WC+[\/:])*)/.source.replace("WC",ih),qd=/(WCOD+)?/.source.replace("WCOD",Wd),Yd=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",ih),Zd=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",ih),$d=new RegExp("^"+Xd+qd+Yd+Zd+"$"),Jd=["material","materials","bones","map"],Hc=class{constructor(t,e,n){let i=n||Ne.parseTrackName(e);this._targetGroup=t,this._bindings=t.subscribe_(e,i)}getValue(t,e){this.bind();let n=this._targetGroup.nCachedObjects_,i=this._bindings[n];i!==void 0&&i.getValue(t,e)}setValue(t,e){let n=this._bindings;for(let i=this._targetGroup.nCachedObjects_,r=n.length;i!==r;++i)n[i].setValue(t,e)}bind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].bind()}unbind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].unbind()}},Ne=class s{constructor(t,e,n){this.path=e,this.parsedPath=n||s.parseTrackName(e),this.node=s.findNode(t,this.parsedPath.nodeName),this.rootNode=t,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(t,e,n){return t&&t.isAnimationObjectGroup?new s.Composite(t,e,n):new s(t,e,n)}static sanitizeNodeName(t){return t.replace(/\s/g,"_").replace(Gd,"")}static parseTrackName(t){let e=$d.exec(t);if(e===null)throw new Error("PropertyBinding: Cannot parse trackName: "+t);let n={nodeName:e[2],objectName:e[3],objectIndex:e[4],propertyName:e[5],propertyIndex:e[6]},i=n.nodeName&&n.nodeName.lastIndexOf(".");if(i!==void 0&&i!==-1){let r=n.nodeName.substring(i+1);Jd.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,i),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("PropertyBinding: can not parse propertyName from trackName: "+t);return n}static findNode(t,e){if(e===void 0||e===""||e==="."||e===-1||e===t.name||e===t.uuid)return t;if(t.skeleton){let n=t.skeleton.getBoneByName(e);if(n!==void 0)return n}if(t.children){let n=function(r){for(let a=0;a<r.length;a++){let o=r[a];if(o.name===e||o.uuid===e)return o;let l=n(o.children);if(l)return l}return null},i=n(t.children);if(i)return i}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(t,e){t[e]=this.targetObject[this.propertyName]}_getValue_array(t,e){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)t[e++]=n[i]}_getValue_arrayElement(t,e){t[e]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(t,e){this.resolvedProperty.toArray(t,e)}_setValue_direct(t,e){this.targetObject[this.propertyName]=t[e]}_setValue_direct_setNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(t,e){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=t[e++]}_setValue_array_setNeedsUpdate(t,e){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=t[e++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(t,e){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=t[e++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(t,e){this.resolvedProperty[this.propertyIndex]=t[e]}_setValue_arrayElement_setNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(t,e){this.resolvedProperty.fromArray(t,e)}_setValue_fromArray_setNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(t,e){this.bind(),this.getValue(t,e)}_setValue_unbound(t,e){this.bind(),this.setValue(t,e)}bind(){let t=this.node,e=this.parsedPath,n=e.objectName,i=e.propertyName,r=e.propertyIndex;if(t||(t=s.findNode(this.rootNode,e.nodeName),this.node=t),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!t){console.warn("THREE.PropertyBinding: No target node found for track: "+this.path+".");return}if(n){let c=e.objectIndex;switch(n){case"materials":if(!t.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.materials){console.error("THREE.PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}t=t.material.materials;break;case"bones":if(!t.skeleton){console.error("THREE.PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}t=t.skeleton.bones;for(let h=0;h<t.length;h++)if(t[h].name===c){c=h;break}break;case"map":if("map"in t){t=t.map;break}if(!t.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.map){console.error("THREE.PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}t=t.material.map;break;default:if(t[n]===void 0){console.error("THREE.PropertyBinding: Can not bind to objectName of node undefined.",this);return}t=t[n]}if(c!==void 0){if(t[c]===void 0){console.error("THREE.PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,t);return}t=t[c]}}let a=t[i];if(a===void 0){let c=e.nodeName;console.error("THREE.PropertyBinding: Trying to update property for track: "+c+"."+i+" but it wasn't found.",t);return}let o=this.Versioning.None;this.targetObject=t,t.isMaterial===!0?o=this.Versioning.NeedsUpdate:t.isObject3D===!0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let l=this.BindingType.Direct;if(r!==void 0){if(i==="morphTargetInfluences"){if(!t.geometry){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!t.geometry.morphAttributes){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}t.morphTargetDictionary[r]!==void 0&&(r=t.morphTargetDictionary[r])}l=this.BindingType.ArrayElement,this.resolvedProperty=a,this.propertyIndex=r}else a.fromArray!==void 0&&a.toArray!==void 0?(l=this.BindingType.HasFromToArray,this.resolvedProperty=a):Array.isArray(a)?(l=this.BindingType.EntireArray,this.resolvedProperty=a):this.propertyName=i;this.getValue=this.GetterByBindingType[l],this.setValue=this.SetterByBindingTypeAndVersioning[l][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};Ne.Composite=Hc;Ne.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};Ne.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};Ne.prototype.GetterByBindingType=[Ne.prototype._getValue_direct,Ne.prototype._getValue_array,Ne.prototype._getValue_arrayElement,Ne.prototype._getValue_toArray];Ne.prototype.SetterByBindingTypeAndVersioning=[[Ne.prototype._setValue_direct,Ne.prototype._setValue_direct_setNeedsUpdate,Ne.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[Ne.prototype._setValue_array,Ne.prototype._setValue_array_setNeedsUpdate,Ne.prototype._setValue_array_setMatrixWorldNeedsUpdate],[Ne.prototype._setValue_arrayElement,Ne.prototype._setValue_arrayElement_setNeedsUpdate,Ne.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[Ne.prototype._setValue_fromArray,Ne.prototype._setValue_fromArray_setNeedsUpdate,Ne.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var sv=new Float32Array(1);var ds=class{constructor(t=1,e=0,n=0){this.radius=t,this.phi=e,this.theta=n}set(t,e,n){return this.radius=t,this.phi=e,this.theta=n,this}copy(t){return this.radius=t.radius,this.phi=t.phi,this.theta=t.theta,this}makeSafe(){return this.phi=oe(this.phi,1e-6,Math.PI-1e-6),this}setFromVector3(t){return this.setFromCartesianCoords(t.x,t.y,t.z)}setFromCartesianCoords(t,e,n){return this.radius=Math.sqrt(t*t+e*e+n*n),this.radius===0?(this.theta=0,this.phi=0):(this.theta=Math.atan2(t,n),this.phi=Math.acos(oe(e/this.radius,-1,1))),this}clone(){return new this.constructor().copy(this)}};function sh(s,t,e,n){let i=Kd(n);switch(e){case $c:return s*t;case Ii:return s*t/i.components*i.byteLength;case nl:return s*t/i.components*i.byteLength;case Pi:return s*t*2/i.components*i.byteLength;case il:return s*t*2/i.components*i.byteLength;case Jc:return s*t*3/i.components*i.byteLength;case nn:return s*t*4/i.components*i.byteLength;case sl:return s*t*4/i.components*i.byteLength;case ha:case ua:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*8;case fa:case da:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*16;case al:case ll:return Math.max(s,16)*Math.max(t,8)/4;case rl:case ol:return Math.max(s,8)*Math.max(t,8)/2;case cl:case hl:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*8;case ul:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*16;case fl:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*16;case dl:return Math.floor((s+4)/5)*Math.floor((t+3)/4)*16;case pl:return Math.floor((s+4)/5)*Math.floor((t+4)/5)*16;case ml:return Math.floor((s+5)/6)*Math.floor((t+4)/5)*16;case gl:return Math.floor((s+5)/6)*Math.floor((t+5)/6)*16;case vl:return Math.floor((s+7)/8)*Math.floor((t+4)/5)*16;case xl:return Math.floor((s+7)/8)*Math.floor((t+5)/6)*16;case yl:return Math.floor((s+7)/8)*Math.floor((t+7)/8)*16;case _l:return Math.floor((s+9)/10)*Math.floor((t+4)/5)*16;case Ml:return Math.floor((s+9)/10)*Math.floor((t+5)/6)*16;case Sl:return Math.floor((s+9)/10)*Math.floor((t+7)/8)*16;case El:return Math.floor((s+9)/10)*Math.floor((t+9)/10)*16;case wl:return Math.floor((s+11)/12)*Math.floor((t+9)/10)*16;case bl:return Math.floor((s+11)/12)*Math.floor((t+11)/12)*16;case Tl:case Al:case Rl:return Math.ceil(s/4)*Math.ceil(t/4)*16;case Cl:case Il:return Math.ceil(s/4)*Math.ceil(t/4)*8;case Pl:case Ll:return Math.ceil(s/4)*Math.ceil(t/4)*16}throw new Error(`Unable to determine texture byte length for ${e} format.`)}function Kd(s){switch(s){case Dn:case Xc:return{byteLength:1,components:1};case tr:case qc:case bn:return{byteLength:2,components:1};case tl:case el:return{byteLength:2,components:4};case li:case jo:case xn:return{byteLength:4,components:1};case Yc:case Zc:return{byteLength:4,components:3}}throw new Error(`Unknown texture type ${s}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"180"}}));typeof window<"u"&&(window.__THREE__?console.warn("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="180");function _f(){let s=null,t=!1,e=null,n=null;function i(r,a){e(r,a),n=s.requestAnimationFrame(i)}return{start:function(){t!==!0&&e!==null&&(n=s.requestAnimationFrame(i),t=!0)},stop:function(){s.cancelAnimationFrame(n),t=!1},setAnimationLoop:function(r){e=r},setContext:function(r){s=r}}}function jd(s){let t=new WeakMap;function e(o,l){let c=o.array,h=o.usage,u=c.byteLength,d=s.createBuffer();s.bindBuffer(l,d),s.bufferData(l,c,h),o.onUploadCallback();let f;if(c instanceof Float32Array)f=s.FLOAT;else if(typeof Float16Array<"u"&&c instanceof Float16Array)f=s.HALF_FLOAT;else if(c instanceof Uint16Array)o.isFloat16BufferAttribute?f=s.HALF_FLOAT:f=s.UNSIGNED_SHORT;else if(c instanceof Int16Array)f=s.SHORT;else if(c instanceof Uint32Array)f=s.UNSIGNED_INT;else if(c instanceof Int32Array)f=s.INT;else if(c instanceof Int8Array)f=s.BYTE;else if(c instanceof Uint8Array)f=s.UNSIGNED_BYTE;else if(c instanceof Uint8ClampedArray)f=s.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+c);return{buffer:d,type:f,bytesPerElement:c.BYTES_PER_ELEMENT,version:o.version,size:u}}function n(o,l,c){let h=l.array,u=l.updateRanges;if(s.bindBuffer(c,o),u.length===0)s.bufferSubData(c,0,h);else{u.sort((f,v)=>f.start-v.start);let d=0;for(let f=1;f<u.length;f++){let v=u[d],_=u[f];_.start<=v.start+v.count+1?v.count=Math.max(v.count,_.start+_.count-v.start):(++d,u[d]=_)}u.length=d+1;for(let f=0,v=u.length;f<v;f++){let _=u[f];s.bufferSubData(c,_.start*h.BYTES_PER_ELEMENT,h,_.start,_.count)}l.clearUpdateRanges()}l.onUploadCallback()}function i(o){return o.isInterleavedBufferAttribute&&(o=o.data),t.get(o)}function r(o){o.isInterleavedBufferAttribute&&(o=o.data);let l=t.get(o);l&&(s.deleteBuffer(l.buffer),t.delete(o))}function a(o,l){if(o.isInterleavedBufferAttribute&&(o=o.data),o.isGLBufferAttribute){let h=t.get(o);(!h||h.version<o.version)&&t.set(o,{buffer:o.buffer,type:o.type,bytesPerElement:o.elementSize,version:o.version});return}let c=t.get(o);if(c===void 0)t.set(o,e(o,l));else if(c.version<o.version){if(c.size!==o.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(c.buffer,o,l),c.version=o.version}}return{get:i,remove:r,update:a}}var tp=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,ep=`#ifdef USE_ALPHAHASH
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
#endif`,np=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,ip=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,sp=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,rp=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,ap=`#ifdef USE_AOMAP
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
#endif`,op=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,lp=`#ifdef USE_BATCHING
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
#endif`,cp=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,hp=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,up=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,fp=`float G_BlinnPhong_Implicit( ) {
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
} // validated`,dp=`#ifdef USE_IRIDESCENCE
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
#endif`,pp=`#ifdef USE_BUMPMAP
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
#endif`,mp=`#if NUM_CLIPPING_PLANES > 0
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
#endif`,gp=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,vp=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,xp=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,yp=`#if defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#elif defined( USE_COLOR )
	diffuseColor.rgb *= vColor;
#endif`,_p=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR )
	varying vec3 vColor;
#endif`,Mp=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec3 vColor;
#endif`,Sp=`#if defined( USE_COLOR_ALPHA )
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
#endif`,Ep=`#define PI 3.141592653589793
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
} // validated`,wp=`#ifdef ENVMAP_TYPE_CUBE_UV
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
#endif`,bp=`vec3 transformedNormal = objectNormal;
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
#endif`,Tp=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,Ap=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,Rp=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,Cp=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,Ip="gl_FragColor = linearToOutputTexel( gl_FragColor );",Pp=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,Lp=`#ifdef USE_ENVMAP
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
#endif`,Dp=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform float flipEnvMap;
	uniform mat3 envMapRotation;
	#ifdef ENVMAP_TYPE_CUBE
		uniform samplerCube envMap;
	#else
		uniform sampler2D envMap;
	#endif
	
#endif`,Up=`#ifdef USE_ENVMAP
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
#endif`,Np=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,Fp=`#ifdef USE_ENVMAP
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
#endif`,Op=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,Bp=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,Hp=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,zp=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,kp=`#ifdef USE_GRADIENTMAP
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
}`,Vp=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,Gp=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,Wp=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,Xp=`uniform bool receiveShadow;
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
#endif`,qp=`#ifdef USE_ENVMAP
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
#endif`,Yp=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,Zp=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,$p=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,Jp=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,Kp=`PhysicalMaterial material;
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
#endif`,Qp=`struct PhysicalMaterial {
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
}`,jp=`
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
#endif`,tm=`#if defined( RE_IndirectDiffuse )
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
#endif`,em=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, iblIrradiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,nm=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,im=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,sm=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,rm=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,am=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,om=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,lm=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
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
#endif`,cm=`#if defined( USE_POINTS_UV )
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
#endif`,hm=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,um=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,fm=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,dm=`#if defined( USE_MORPHCOLORS )
	vColor *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,pm=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,mm=`#ifdef USE_MORPHTARGETS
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
#endif`,gm=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,vm=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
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
vec3 nonPerturbedNormal = normal;`,xm=`#ifdef USE_NORMALMAP_OBJECTSPACE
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
#endif`,ym=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,_m=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,Mm=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
	#endif
#endif`,Sm=`#ifdef USE_NORMALMAP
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
#endif`,Em=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,wm=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,bm=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,Tm=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,Am=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,Rm=`vec3 packNormalToRGB( const in vec3 normal ) {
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
}`,Cm=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,Im=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,Pm=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,Lm=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,Dm=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,Um=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,Nm=`#if NUM_SPOT_LIGHT_COORDS > 0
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
#endif`,Fm=`#if NUM_SPOT_LIGHT_COORDS > 0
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
#endif`,Om=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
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
#endif`,Bm=`float getShadowMask() {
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
}`,Hm=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,zm=`#ifdef USE_SKINNING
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
#endif`,km=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,Vm=`#ifdef USE_SKINNING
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
#endif`,Gm=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,Wm=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,Xm=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,qm=`#ifndef saturate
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
vec3 CustomToneMapping( vec3 color ) { return color; }`,Ym=`#ifdef USE_TRANSMISSION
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
#endif`,Zm=`#ifdef USE_TRANSMISSION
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
#endif`,$m=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,Jm=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,Km=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,Qm=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,jm=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,t0=`uniform sampler2D t2D;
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
}`,e0=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,n0=`#ifdef ENVMAP_TYPE_CUBE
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
}`,i0=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,s0=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,r0=`#include <common>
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
}`,a0=`#if DEPTH_PACKING == 3200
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
}`,o0=`#define DISTANCE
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
}`,l0=`#define DISTANCE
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
}`,c0=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,h0=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,u0=`uniform float scale;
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
}`,f0=`uniform vec3 diffuse;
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
}`,d0=`#include <common>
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
}`,p0=`uniform vec3 diffuse;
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
}`,m0=`#define LAMBERT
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
}`,g0=`#define LAMBERT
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
}`,v0=`#define MATCAP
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
}`,x0=`#define MATCAP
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
}`,y0=`#define NORMAL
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
}`,_0=`#define NORMAL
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
}`,M0=`#define PHONG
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
}`,S0=`#define PHONG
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
}`,E0=`#define STANDARD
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
}`,w0=`#define STANDARD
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
}`,b0=`#define TOON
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
}`,T0=`#define TOON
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
}`,A0=`uniform float size;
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
}`,R0=`uniform vec3 diffuse;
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
}`,C0=`#include <common>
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
}`,I0=`uniform vec3 color;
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
}`,P0=`uniform float rotation;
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
}`,L0=`uniform vec3 diffuse;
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
}`,ue={alphahash_fragment:tp,alphahash_pars_fragment:ep,alphamap_fragment:np,alphamap_pars_fragment:ip,alphatest_fragment:sp,alphatest_pars_fragment:rp,aomap_fragment:ap,aomap_pars_fragment:op,batching_pars_vertex:lp,batching_vertex:cp,begin_vertex:hp,beginnormal_vertex:up,bsdfs:fp,iridescence_fragment:dp,bumpmap_pars_fragment:pp,clipping_planes_fragment:mp,clipping_planes_pars_fragment:gp,clipping_planes_pars_vertex:vp,clipping_planes_vertex:xp,color_fragment:yp,color_pars_fragment:_p,color_pars_vertex:Mp,color_vertex:Sp,common:Ep,cube_uv_reflection_fragment:wp,defaultnormal_vertex:bp,displacementmap_pars_vertex:Tp,displacementmap_vertex:Ap,emissivemap_fragment:Rp,emissivemap_pars_fragment:Cp,colorspace_fragment:Ip,colorspace_pars_fragment:Pp,envmap_fragment:Lp,envmap_common_pars_fragment:Dp,envmap_pars_fragment:Up,envmap_pars_vertex:Np,envmap_physical_pars_fragment:qp,envmap_vertex:Fp,fog_vertex:Op,fog_pars_vertex:Bp,fog_fragment:Hp,fog_pars_fragment:zp,gradientmap_pars_fragment:kp,lightmap_pars_fragment:Vp,lights_lambert_fragment:Gp,lights_lambert_pars_fragment:Wp,lights_pars_begin:Xp,lights_toon_fragment:Yp,lights_toon_pars_fragment:Zp,lights_phong_fragment:$p,lights_phong_pars_fragment:Jp,lights_physical_fragment:Kp,lights_physical_pars_fragment:Qp,lights_fragment_begin:jp,lights_fragment_maps:tm,lights_fragment_end:em,logdepthbuf_fragment:nm,logdepthbuf_pars_fragment:im,logdepthbuf_pars_vertex:sm,logdepthbuf_vertex:rm,map_fragment:am,map_pars_fragment:om,map_particle_fragment:lm,map_particle_pars_fragment:cm,metalnessmap_fragment:hm,metalnessmap_pars_fragment:um,morphinstance_vertex:fm,morphcolor_vertex:dm,morphnormal_vertex:pm,morphtarget_pars_vertex:mm,morphtarget_vertex:gm,normal_fragment_begin:vm,normal_fragment_maps:xm,normal_pars_fragment:ym,normal_pars_vertex:_m,normal_vertex:Mm,normalmap_pars_fragment:Sm,clearcoat_normal_fragment_begin:Em,clearcoat_normal_fragment_maps:wm,clearcoat_pars_fragment:bm,iridescence_pars_fragment:Tm,opaque_fragment:Am,packing:Rm,premultiplied_alpha_fragment:Cm,project_vertex:Im,dithering_fragment:Pm,dithering_pars_fragment:Lm,roughnessmap_fragment:Dm,roughnessmap_pars_fragment:Um,shadowmap_pars_fragment:Nm,shadowmap_pars_vertex:Fm,shadowmap_vertex:Om,shadowmask_pars_fragment:Bm,skinbase_vertex:Hm,skinning_pars_vertex:zm,skinning_vertex:km,skinnormal_vertex:Vm,specularmap_fragment:Gm,specularmap_pars_fragment:Wm,tonemapping_fragment:Xm,tonemapping_pars_fragment:qm,transmission_fragment:Ym,transmission_pars_fragment:Zm,uv_pars_fragment:$m,uv_pars_vertex:Jm,uv_vertex:Km,worldpos_vertex:Qm,background_vert:jm,background_frag:t0,backgroundCube_vert:e0,backgroundCube_frag:n0,cube_vert:i0,cube_frag:s0,depth_vert:r0,depth_frag:a0,distanceRGBA_vert:o0,distanceRGBA_frag:l0,equirect_vert:c0,equirect_frag:h0,linedashed_vert:u0,linedashed_frag:f0,meshbasic_vert:d0,meshbasic_frag:p0,meshlambert_vert:m0,meshlambert_frag:g0,meshmatcap_vert:v0,meshmatcap_frag:x0,meshnormal_vert:y0,meshnormal_frag:_0,meshphong_vert:M0,meshphong_frag:S0,meshphysical_vert:E0,meshphysical_frag:w0,meshtoon_vert:b0,meshtoon_frag:T0,points_vert:A0,points_frag:R0,shadow_vert:C0,shadow_frag:I0,sprite_vert:P0,sprite_frag:L0},Ot={common:{diffuse:{value:new Et(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new le},alphaMap:{value:null},alphaMapTransform:{value:new le},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new le}},envmap:{envMap:{value:null},envMapRotation:{value:new le},flipEnvMap:{value:-1},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new le}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new le}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new le},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new le},normalScale:{value:new mt(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new le},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new le}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new le}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new le}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new Et(16777215)}},lights:{ambientLightColor:{value:[]},lightProbe:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMap:{value:[]},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotShadowMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMap:{value:[]},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null}},points:{diffuse:{value:new Et(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new le},alphaTest:{value:0},uvTransform:{value:new le}},sprite:{diffuse:{value:new Et(16777215)},opacity:{value:1},center:{value:new mt(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new le},alphaMap:{value:null},alphaMapTransform:{value:new le},alphaTest:{value:0}}},ci={basic:{uniforms:vn([Ot.common,Ot.specularmap,Ot.envmap,Ot.aomap,Ot.lightmap,Ot.fog]),vertexShader:ue.meshbasic_vert,fragmentShader:ue.meshbasic_frag},lambert:{uniforms:vn([Ot.common,Ot.specularmap,Ot.envmap,Ot.aomap,Ot.lightmap,Ot.emissivemap,Ot.bumpmap,Ot.normalmap,Ot.displacementmap,Ot.fog,Ot.lights,{emissive:{value:new Et(0)}}]),vertexShader:ue.meshlambert_vert,fragmentShader:ue.meshlambert_frag},phong:{uniforms:vn([Ot.common,Ot.specularmap,Ot.envmap,Ot.aomap,Ot.lightmap,Ot.emissivemap,Ot.bumpmap,Ot.normalmap,Ot.displacementmap,Ot.fog,Ot.lights,{emissive:{value:new Et(0)},specular:{value:new Et(1118481)},shininess:{value:30}}]),vertexShader:ue.meshphong_vert,fragmentShader:ue.meshphong_frag},standard:{uniforms:vn([Ot.common,Ot.envmap,Ot.aomap,Ot.lightmap,Ot.emissivemap,Ot.bumpmap,Ot.normalmap,Ot.displacementmap,Ot.roughnessmap,Ot.metalnessmap,Ot.fog,Ot.lights,{emissive:{value:new Et(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:ue.meshphysical_vert,fragmentShader:ue.meshphysical_frag},toon:{uniforms:vn([Ot.common,Ot.aomap,Ot.lightmap,Ot.emissivemap,Ot.bumpmap,Ot.normalmap,Ot.displacementmap,Ot.gradientmap,Ot.fog,Ot.lights,{emissive:{value:new Et(0)}}]),vertexShader:ue.meshtoon_vert,fragmentShader:ue.meshtoon_frag},matcap:{uniforms:vn([Ot.common,Ot.bumpmap,Ot.normalmap,Ot.displacementmap,Ot.fog,{matcap:{value:null}}]),vertexShader:ue.meshmatcap_vert,fragmentShader:ue.meshmatcap_frag},points:{uniforms:vn([Ot.points,Ot.fog]),vertexShader:ue.points_vert,fragmentShader:ue.points_frag},dashed:{uniforms:vn([Ot.common,Ot.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:ue.linedashed_vert,fragmentShader:ue.linedashed_frag},depth:{uniforms:vn([Ot.common,Ot.displacementmap]),vertexShader:ue.depth_vert,fragmentShader:ue.depth_frag},normal:{uniforms:vn([Ot.common,Ot.bumpmap,Ot.normalmap,Ot.displacementmap,{opacity:{value:1}}]),vertexShader:ue.meshnormal_vert,fragmentShader:ue.meshnormal_frag},sprite:{uniforms:vn([Ot.sprite,Ot.fog]),vertexShader:ue.sprite_vert,fragmentShader:ue.sprite_frag},background:{uniforms:{uvTransform:{value:new le},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:ue.background_vert,fragmentShader:ue.background_frag},backgroundCube:{uniforms:{envMap:{value:null},flipEnvMap:{value:-1},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new le}},vertexShader:ue.backgroundCube_vert,fragmentShader:ue.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:ue.cube_vert,fragmentShader:ue.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:ue.equirect_vert,fragmentShader:ue.equirect_frag},distanceRGBA:{uniforms:vn([Ot.common,Ot.displacementmap,{referencePosition:{value:new H},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:ue.distanceRGBA_vert,fragmentShader:ue.distanceRGBA_frag},shadow:{uniforms:vn([Ot.lights,Ot.fog,{color:{value:new Et(0)},opacity:{value:1}}]),vertexShader:ue.shadow_vert,fragmentShader:ue.shadow_frag}};ci.physical={uniforms:vn([ci.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new le},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new le},clearcoatNormalScale:{value:new mt(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new le},dispersion:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new le},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new le},sheen:{value:0},sheenColor:{value:new Et(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new le},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new le},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new le},transmissionSamplerSize:{value:new mt},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new le},attenuationDistance:{value:0},attenuationColor:{value:new Et(0)},specularColor:{value:new Et(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new le},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new le},anisotropyVector:{value:new mt},anisotropyMap:{value:null},anisotropyMapTransform:{value:new le}}]),vertexShader:ue.meshphysical_vert,fragmentShader:ue.meshphysical_frag};var Dl={r:0,b:0,g:0},vs=new Cn,D0=new ge;function U0(s,t,e,n,i,r,a){let o=new Et(0),l=r===!0?0:1,c,h,u=null,d=0,f=null;function v(M){let y=M.isScene===!0?M.background:null;return y&&y.isTexture&&(y=(M.backgroundBlurriness>0?e:t).get(y)),y}function _(M){let y=!1,A=v(M);A===null?p(o,l):A&&A.isColor&&(p(A,1),y=!0);let C=s.xr.getEnvironmentBlendMode();C==="additive"?n.buffers.color.setClear(0,0,0,1,a):C==="alpha-blend"&&n.buffers.color.setClear(0,0,0,0,a),(s.autoClear||y)&&(n.buffers.depth.setTest(!0),n.buffers.depth.setMask(!0),n.buffers.color.setMask(!0),s.clear(s.autoClearColor,s.autoClearDepth,s.autoClearStencil))}function g(M,y){let A=v(y);A&&(A.isCubeTexture||A.mapping===la)?(h===void 0&&(h=new ct(new Re(1,1,1),new be({name:"BackgroundCubeMaterial",uniforms:gs(ci.backgroundCube.uniforms),vertexShader:ci.backgroundCube.vertexShader,fragmentShader:ci.backgroundCube.fragmentShader,side:un,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),h.geometry.deleteAttribute("normal"),h.geometry.deleteAttribute("uv"),h.onBeforeRender=function(C,R,D){this.matrixWorld.copyPosition(D.matrixWorld)},Object.defineProperty(h.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),i.update(h)),vs.copy(y.backgroundRotation),vs.x*=-1,vs.y*=-1,vs.z*=-1,A.isCubeTexture&&A.isRenderTargetTexture===!1&&(vs.y*=-1,vs.z*=-1),h.material.uniforms.envMap.value=A,h.material.uniforms.flipEnvMap.value=A.isCubeTexture&&A.isRenderTargetTexture===!1?-1:1,h.material.uniforms.backgroundBlurriness.value=y.backgroundBlurriness,h.material.uniforms.backgroundIntensity.value=y.backgroundIntensity,h.material.uniforms.backgroundRotation.value.setFromMatrix4(D0.makeRotationFromEuler(vs)),h.material.toneMapped=_e.getTransfer(A.colorSpace)!==Ae,(u!==A||d!==A.version||f!==s.toneMapping)&&(h.material.needsUpdate=!0,u=A,d=A.version,f=s.toneMapping),h.layers.enableAll(),M.unshift(h,h.geometry,h.material,0,0,null)):A&&A.isTexture&&(c===void 0&&(c=new ct(new ce(2,2),new be({name:"BackgroundMaterial",uniforms:gs(ci.background.uniforms),vertexShader:ci.background.vertexShader,fragmentShader:ci.background.fragmentShader,side:wi,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),Object.defineProperty(c.material,"map",{get:function(){return this.uniforms.t2D.value}}),i.update(c)),c.material.uniforms.t2D.value=A,c.material.uniforms.backgroundIntensity.value=y.backgroundIntensity,c.material.toneMapped=_e.getTransfer(A.colorSpace)!==Ae,A.matrixAutoUpdate===!0&&A.updateMatrix(),c.material.uniforms.uvTransform.value.copy(A.matrix),(u!==A||d!==A.version||f!==s.toneMapping)&&(c.material.needsUpdate=!0,u=A,d=A.version,f=s.toneMapping),c.layers.enableAll(),M.unshift(c,c.geometry,c.material,0,0,null))}function p(M,y){M.getRGB(Dl,th(s)),n.buffers.color.setClear(Dl.r,Dl.g,Dl.b,y,a)}function S(){h!==void 0&&(h.geometry.dispose(),h.material.dispose(),h=void 0),c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0)}return{getClearColor:function(){return o},setClearColor:function(M,y=1){o.set(M),l=y,p(o,l)},getClearAlpha:function(){return l},setClearAlpha:function(M){l=M,p(o,l)},render:_,addToRenderList:g,dispose:S}}function N0(s,t){let e=s.getParameter(s.MAX_VERTEX_ATTRIBS),n={},i=d(null),r=i,a=!1;function o(w,U,B,k,V){let Z=!1,G=u(k,B,U);r!==G&&(r=G,c(r.object)),Z=f(w,k,B,V),Z&&v(w,k,B,V),V!==null&&t.update(V,s.ELEMENT_ARRAY_BUFFER),(Z||a)&&(a=!1,y(w,U,B,k),V!==null&&s.bindBuffer(s.ELEMENT_ARRAY_BUFFER,t.get(V).buffer))}function l(){return s.createVertexArray()}function c(w){return s.bindVertexArray(w)}function h(w){return s.deleteVertexArray(w)}function u(w,U,B){let k=B.wireframe===!0,V=n[w.id];V===void 0&&(V={},n[w.id]=V);let Z=V[U.id];Z===void 0&&(Z={},V[U.id]=Z);let G=Z[k];return G===void 0&&(G=d(l()),Z[k]=G),G}function d(w){let U=[],B=[],k=[];for(let V=0;V<e;V++)U[V]=0,B[V]=0,k[V]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:U,enabledAttributes:B,attributeDivisors:k,object:w,attributes:{},index:null}}function f(w,U,B,k){let V=r.attributes,Z=U.attributes,G=0,et=B.getAttributes();for(let X in et)if(et[X].location>=0){let ft=V[X],At=Z[X];if(At===void 0&&(X==="instanceMatrix"&&w.instanceMatrix&&(At=w.instanceMatrix),X==="instanceColor"&&w.instanceColor&&(At=w.instanceColor)),ft===void 0||ft.attribute!==At||At&&ft.data!==At.data)return!0;G++}return r.attributesNum!==G||r.index!==k}function v(w,U,B,k){let V={},Z=U.attributes,G=0,et=B.getAttributes();for(let X in et)if(et[X].location>=0){let ft=Z[X];ft===void 0&&(X==="instanceMatrix"&&w.instanceMatrix&&(ft=w.instanceMatrix),X==="instanceColor"&&w.instanceColor&&(ft=w.instanceColor));let At={};At.attribute=ft,ft&&ft.data&&(At.data=ft.data),V[X]=At,G++}r.attributes=V,r.attributesNum=G,r.index=k}function _(){let w=r.newAttributes;for(let U=0,B=w.length;U<B;U++)w[U]=0}function g(w){p(w,0)}function p(w,U){let B=r.newAttributes,k=r.enabledAttributes,V=r.attributeDivisors;B[w]=1,k[w]===0&&(s.enableVertexAttribArray(w),k[w]=1),V[w]!==U&&(s.vertexAttribDivisor(w,U),V[w]=U)}function S(){let w=r.newAttributes,U=r.enabledAttributes;for(let B=0,k=U.length;B<k;B++)U[B]!==w[B]&&(s.disableVertexAttribArray(B),U[B]=0)}function M(w,U,B,k,V,Z,G){G===!0?s.vertexAttribIPointer(w,U,B,V,Z):s.vertexAttribPointer(w,U,B,k,V,Z)}function y(w,U,B,k){_();let V=k.attributes,Z=B.getAttributes(),G=U.defaultAttributeValues;for(let et in Z){let X=Z[et];if(X.location>=0){let ut=V[et];if(ut===void 0&&(et==="instanceMatrix"&&w.instanceMatrix&&(ut=w.instanceMatrix),et==="instanceColor"&&w.instanceColor&&(ut=w.instanceColor)),ut!==void 0){let ft=ut.normalized,At=ut.itemSize,zt=t.get(ut);if(zt===void 0)continue;let Kt=zt.buffer,re=zt.type,st=zt.bytesPerElement,q=re===s.INT||re===s.UNSIGNED_INT||ut.gpuType===jo;if(ut.isInterleavedBufferAttribute){let nt=ut.data,vt=nt.stride,Ft=ut.offset;if(nt.isInstancedInterleavedBuffer){for(let Bt=0;Bt<X.locationSize;Bt++)p(X.location+Bt,nt.meshPerAttribute);w.isInstancedMesh!==!0&&k._maxInstanceCount===void 0&&(k._maxInstanceCount=nt.meshPerAttribute*nt.count)}else for(let Bt=0;Bt<X.locationSize;Bt++)g(X.location+Bt);s.bindBuffer(s.ARRAY_BUFFER,Kt);for(let Bt=0;Bt<X.locationSize;Bt++)M(X.location+Bt,At/X.locationSize,re,ft,vt*st,(Ft+At/X.locationSize*Bt)*st,q)}else{if(ut.isInstancedBufferAttribute){for(let nt=0;nt<X.locationSize;nt++)p(X.location+nt,ut.meshPerAttribute);w.isInstancedMesh!==!0&&k._maxInstanceCount===void 0&&(k._maxInstanceCount=ut.meshPerAttribute*ut.count)}else for(let nt=0;nt<X.locationSize;nt++)g(X.location+nt);s.bindBuffer(s.ARRAY_BUFFER,Kt);for(let nt=0;nt<X.locationSize;nt++)M(X.location+nt,At/X.locationSize,re,ft,At*st,At/X.locationSize*nt*st,q)}}else if(G!==void 0){let ft=G[et];if(ft!==void 0)switch(ft.length){case 2:s.vertexAttrib2fv(X.location,ft);break;case 3:s.vertexAttrib3fv(X.location,ft);break;case 4:s.vertexAttrib4fv(X.location,ft);break;default:s.vertexAttrib1fv(X.location,ft)}}}}S()}function A(){D();for(let w in n){let U=n[w];for(let B in U){let k=U[B];for(let V in k)h(k[V].object),delete k[V];delete U[B]}delete n[w]}}function C(w){if(n[w.id]===void 0)return;let U=n[w.id];for(let B in U){let k=U[B];for(let V in k)h(k[V].object),delete k[V];delete U[B]}delete n[w.id]}function R(w){for(let U in n){let B=n[U];if(B[w.id]===void 0)continue;let k=B[w.id];for(let V in k)h(k[V].object),delete k[V];delete B[w.id]}}function D(){T(),a=!0,r!==i&&(r=i,c(r.object))}function T(){i.geometry=null,i.program=null,i.wireframe=!1}return{setup:o,reset:D,resetDefaultState:T,dispose:A,releaseStatesOfGeometry:C,releaseStatesOfProgram:R,initAttributes:_,enableAttribute:g,disableUnusedAttributes:S}}function F0(s,t,e){let n;function i(c){n=c}function r(c,h){s.drawArrays(n,c,h),e.update(h,n,1)}function a(c,h,u){u!==0&&(s.drawArraysInstanced(n,c,h,u),e.update(h,n,u))}function o(c,h,u){if(u===0)return;t.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,c,0,h,0,u);let f=0;for(let v=0;v<u;v++)f+=h[v];e.update(f,n,1)}function l(c,h,u,d){if(u===0)return;let f=t.get("WEBGL_multi_draw");if(f===null)for(let v=0;v<c.length;v++)a(c[v],h[v],d[v]);else{f.multiDrawArraysInstancedWEBGL(n,c,0,h,0,d,0,u);let v=0;for(let _=0;_<u;_++)v+=h[_]*d[_];e.update(v,n,1)}}this.setMode=i,this.render=r,this.renderInstances=a,this.renderMultiDraw=o,this.renderMultiDrawInstances=l}function O0(s,t,e,n){let i;function r(){if(i!==void 0)return i;if(t.has("EXT_texture_filter_anisotropic")===!0){let R=t.get("EXT_texture_filter_anisotropic");i=s.getParameter(R.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else i=0;return i}function a(R){return!(R!==nn&&n.convert(R)!==s.getParameter(s.IMPLEMENTATION_COLOR_READ_FORMAT))}function o(R){let D=R===bn&&(t.has("EXT_color_buffer_half_float")||t.has("EXT_color_buffer_float"));return!(R!==Dn&&n.convert(R)!==s.getParameter(s.IMPLEMENTATION_COLOR_READ_TYPE)&&R!==xn&&!D)}function l(R){if(R==="highp"){if(s.getShaderPrecisionFormat(s.VERTEX_SHADER,s.HIGH_FLOAT).precision>0&&s.getShaderPrecisionFormat(s.FRAGMENT_SHADER,s.HIGH_FLOAT).precision>0)return"highp";R="mediump"}return R==="mediump"&&s.getShaderPrecisionFormat(s.VERTEX_SHADER,s.MEDIUM_FLOAT).precision>0&&s.getShaderPrecisionFormat(s.FRAGMENT_SHADER,s.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let c=e.precision!==void 0?e.precision:"highp",h=l(c);h!==c&&(console.warn("THREE.WebGLRenderer:",c,"not supported, using",h,"instead."),c=h);let u=e.logarithmicDepthBuffer===!0,d=e.reversedDepthBuffer===!0&&t.has("EXT_clip_control"),f=s.getParameter(s.MAX_TEXTURE_IMAGE_UNITS),v=s.getParameter(s.MAX_VERTEX_TEXTURE_IMAGE_UNITS),_=s.getParameter(s.MAX_TEXTURE_SIZE),g=s.getParameter(s.MAX_CUBE_MAP_TEXTURE_SIZE),p=s.getParameter(s.MAX_VERTEX_ATTRIBS),S=s.getParameter(s.MAX_VERTEX_UNIFORM_VECTORS),M=s.getParameter(s.MAX_VARYING_VECTORS),y=s.getParameter(s.MAX_FRAGMENT_UNIFORM_VECTORS),A=v>0,C=s.getParameter(s.MAX_SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:r,getMaxPrecision:l,textureFormatReadable:a,textureTypeReadable:o,precision:c,logarithmicDepthBuffer:u,reversedDepthBuffer:d,maxTextures:f,maxVertexTextures:v,maxTextureSize:_,maxCubemapSize:g,maxAttributes:p,maxVertexUniforms:S,maxVaryings:M,maxFragmentUniforms:y,vertexTextures:A,maxSamples:C}}function B0(s){let t=this,e=null,n=0,i=!1,r=!1,a=new ii,o=new le,l={value:null,needsUpdate:!1};this.uniform=l,this.numPlanes=0,this.numIntersection=0,this.init=function(u,d){let f=u.length!==0||d||n!==0||i;return i=d,n=u.length,f},this.beginShadows=function(){r=!0,h(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(u,d){e=h(u,d,0)},this.setState=function(u,d,f){let v=u.clippingPlanes,_=u.clipIntersection,g=u.clipShadows,p=s.get(u);if(!i||v===null||v.length===0||r&&!g)r?h(null):c();else{let S=r?0:n,M=S*4,y=p.clippingState||null;l.value=y,y=h(v,d,M,f);for(let A=0;A!==M;++A)y[A]=e[A];p.clippingState=y,this.numIntersection=_?this.numPlanes:0,this.numPlanes+=S}};function c(){l.value!==e&&(l.value=e,l.needsUpdate=n>0),t.numPlanes=n,t.numIntersection=0}function h(u,d,f,v){let _=u!==null?u.length:0,g=null;if(_!==0){if(g=l.value,v!==!0||g===null){let p=f+_*4,S=d.matrixWorldInverse;o.getNormalMatrix(S),(g===null||g.length<p)&&(g=new Float32Array(p));for(let M=0,y=f;M!==_;++M,y+=4)a.copy(u[M]).applyMatrix4(S,o),a.normal.toArray(g,y),g[y+3]=a.constant}l.value=g,l.needsUpdate=!0}return t.numPlanes=_,t.numIntersection=0,g}}function H0(s){let t=new WeakMap;function e(a,o){return o===js?a.mapping=ps:o===Ko&&(a.mapping=ms),a}function n(a){if(a&&a.isTexture){let o=a.mapping;if(o===js||o===Ko)if(t.has(a)){let l=t.get(a).texture;return e(l,a.mapping)}else{let l=a.image;if(l&&l.height>0){let c=new Eo(l.height);return c.fromEquirectangularTexture(s,a),t.set(a,c),a.addEventListener("dispose",i),e(c.texture,a.mapping)}else return null}}return a}function i(a){let o=a.target;o.removeEventListener("dispose",i);let l=t.get(o);l!==void 0&&(t.delete(o),l.dispose())}function r(){t=new WeakMap}return{get:n,dispose:r}}var rr=4,Ju=[.125,.215,.35,.446,.526,.582],_s=20,rh=new sa,Ku=new Et,ah=null,oh=0,lh=0,ch=!1,ys=(1+Math.sqrt(5))/2,sr=1/ys,Qu=[new H(-ys,sr,0),new H(ys,sr,0),new H(-sr,0,ys),new H(sr,0,ys),new H(0,ys,-sr),new H(0,ys,sr),new H(-1,1,-1),new H(1,1,-1),new H(-1,1,1),new H(1,1,1)],z0=new H,or=class{constructor(t){this._renderer=t,this._pingPongRenderTarget=null,this._lodMax=0,this._cubeSize=0,this._lodPlanes=[],this._sizeLods=[],this._sigmas=[],this._blurMaterial=null,this._cubemapMaterial=null,this._equirectMaterial=null,this._compileMaterial(this._blurMaterial)}fromScene(t,e=0,n=.1,i=100,r={}){let{size:a=256,position:o=z0}=r;ah=this._renderer.getRenderTarget(),oh=this._renderer.getActiveCubeFace(),lh=this._renderer.getActiveMipmapLevel(),ch=this._renderer.xr.enabled,this._renderer.xr.enabled=!1,this._setSize(a);let l=this._allocateTargets();return l.depthBuffer=!0,this._sceneToCubeUV(t,n,i,l,o),e>0&&this._blur(l,0,0,e),this._applyPMREM(l),this._cleanup(l),l}fromEquirectangular(t,e=null){return this._fromTexture(t,e)}fromCubemap(t,e=null){return this._fromTexture(t,e)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=ef(),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=tf(),this._compileMaterial(this._equirectMaterial))}dispose(){this._dispose(),this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose()}_setSize(t){this._lodMax=Math.floor(Math.log2(t)),this._cubeSize=Math.pow(2,this._lodMax)}_dispose(){this._blurMaterial!==null&&this._blurMaterial.dispose(),this._pingPongRenderTarget!==null&&this._pingPongRenderTarget.dispose();for(let t=0;t<this._lodPlanes.length;t++)this._lodPlanes[t].dispose()}_cleanup(t){this._renderer.setRenderTarget(ah,oh,lh),this._renderer.xr.enabled=ch,t.scissorTest=!1,Ul(t,0,0,t.width,t.height)}_fromTexture(t,e){t.mapping===ps||t.mapping===ms?this._setSize(t.image.length===0?16:t.image[0].width||t.image[0].image.width):this._setSize(t.image.width/4),ah=this._renderer.getRenderTarget(),oh=this._renderer.getActiveCubeFace(),lh=this._renderer.getActiveMipmapLevel(),ch=this._renderer.xr.enabled,this._renderer.xr.enabled=!1;let n=e||this._allocateTargets();return this._textureToCubeUV(t,n),this._applyPMREM(n),this._cleanup(n),n}_allocateTargets(){let t=3*Math.max(this._cubeSize,112),e=4*this._cubeSize,n={magFilter:Ke,minFilter:Ke,generateMipmaps:!1,type:bn,format:nn,colorSpace:hn,depthBuffer:!1},i=ju(t,e,n);if(this._pingPongRenderTarget===null||this._pingPongRenderTarget.width!==t||this._pingPongRenderTarget.height!==e){this._pingPongRenderTarget!==null&&this._dispose(),this._pingPongRenderTarget=ju(t,e,n);let{_lodMax:r}=this;({sizeLods:this._sizeLods,lodPlanes:this._lodPlanes,sigmas:this._sigmas}=k0(r)),this._blurMaterial=V0(r,t,e)}return i}_compileMaterial(t){let e=new ct(this._lodPlanes[0],t);this._renderer.compile(e,rh)}_sceneToCubeUV(t,e,n,i,r){let l=new on(90,1,e,n),c=[1,-1,1,1,1,1],h=[1,1,1,-1,-1,-1],u=this._renderer,d=u.autoClear,f=u.toneMapping;u.getClearColor(Ku),u.toneMapping=Kn,u.autoClear=!1,u.state.buffers.depth.getReversed()&&(u.setRenderTarget(i),u.clearDepth(),u.setRenderTarget(null));let _=new Pe({name:"PMREM.Background",side:un,depthWrite:!1,depthTest:!1}),g=new ct(new Re,_),p=!1,S=t.background;S?S.isColor&&(_.color.copy(S),t.background=null,p=!0):(_.color.copy(Ku),p=!0);for(let M=0;M<6;M++){let y=M%3;y===0?(l.up.set(0,c[M],0),l.position.set(r.x,r.y,r.z),l.lookAt(r.x+h[M],r.y,r.z)):y===1?(l.up.set(0,0,c[M]),l.position.set(r.x,r.y,r.z),l.lookAt(r.x,r.y+h[M],r.z)):(l.up.set(0,c[M],0),l.position.set(r.x,r.y,r.z),l.lookAt(r.x,r.y,r.z+h[M]));let A=this._cubeSize;Ul(i,y*A,M>2?A:0,A,A),u.setRenderTarget(i),p&&u.render(g,l),u.render(t,l)}g.geometry.dispose(),g.material.dispose(),u.toneMapping=f,u.autoClear=d,t.background=S}_textureToCubeUV(t,e){let n=this._renderer,i=t.mapping===ps||t.mapping===ms;i?(this._cubemapMaterial===null&&(this._cubemapMaterial=ef()),this._cubemapMaterial.uniforms.flipEnvMap.value=t.isRenderTargetTexture===!1?-1:1):this._equirectMaterial===null&&(this._equirectMaterial=tf());let r=i?this._cubemapMaterial:this._equirectMaterial,a=new ct(this._lodPlanes[0],r),o=r.uniforms;o.envMap.value=t;let l=this._cubeSize;Ul(e,0,0,3*l,2*l),n.setRenderTarget(e),n.render(a,rh)}_applyPMREM(t){let e=this._renderer,n=e.autoClear;e.autoClear=!1;let i=this._lodPlanes.length;for(let r=1;r<i;r++){let a=Math.sqrt(this._sigmas[r]*this._sigmas[r]-this._sigmas[r-1]*this._sigmas[r-1]),o=Qu[(i-r-1)%Qu.length];this._blur(t,r-1,r,a,o)}e.autoClear=n}_blur(t,e,n,i,r){let a=this._pingPongRenderTarget;this._halfBlur(t,a,e,n,i,"latitudinal",r),this._halfBlur(a,t,n,n,i,"longitudinal",r)}_halfBlur(t,e,n,i,r,a,o){let l=this._renderer,c=this._blurMaterial;a!=="latitudinal"&&a!=="longitudinal"&&console.error("blur direction must be either latitudinal or longitudinal!");let h=3,u=new ct(this._lodPlanes[i],c),d=c.uniforms,f=this._sizeLods[n]-1,v=isFinite(r)?Math.PI/(2*f):2*Math.PI/(2*_s-1),_=r/v,g=isFinite(r)?1+Math.floor(h*_):_s;g>_s&&console.warn(`sigmaRadians, ${r}, is too large and will clip, as it requested ${g} samples when the maximum is set to ${_s}`);let p=[],S=0;for(let R=0;R<_s;++R){let D=R/_,T=Math.exp(-D*D/2);p.push(T),R===0?S+=T:R<g&&(S+=2*T)}for(let R=0;R<p.length;R++)p[R]=p[R]/S;d.envMap.value=t.texture,d.samples.value=g,d.weights.value=p,d.latitudinal.value=a==="latitudinal",o&&(d.poleAxis.value=o);let{_lodMax:M}=this;d.dTheta.value=v,d.mipInt.value=M-n;let y=this._sizeLods[i],A=3*y*(i>M-rr?i-M+rr:0),C=4*(this._cubeSize-y);Ul(e,A,C,3*y,2*y),l.setRenderTarget(e),l.render(u,rh)}};function k0(s){let t=[],e=[],n=[],i=s,r=s-rr+1+Ju.length;for(let a=0;a<r;a++){let o=Math.pow(2,i);e.push(o);let l=1/o;a>s-rr?l=Ju[a-s+rr-1]:a===0&&(l=0),n.push(l);let c=1/(o-2),h=-c,u=1+c,d=[h,h,u,h,u,u,h,h,u,u,h,u],f=6,v=6,_=3,g=2,p=1,S=new Float32Array(_*v*f),M=new Float32Array(g*v*f),y=new Float32Array(p*v*f);for(let C=0;C<f;C++){let R=C%3*2/3-1,D=C>2?0:-1,T=[R,D,0,R+2/3,D,0,R+2/3,D+1,0,R,D,0,R+2/3,D+1,0,R,D+1,0];S.set(T,_*v*C),M.set(d,g*v*C);let w=[C,C,C,C,C,C];y.set(w,p*v*C)}let A=new ze;A.setAttribute("position",new Ge(S,_)),A.setAttribute("uv",new Ge(M,g)),A.setAttribute("faceIndex",new Ge(y,p)),t.push(A),i>rr&&i--}return{lodPlanes:t,sizeLods:e,sigmas:n}}function ju(s,t,e){let n=new ln(s,t,e);return n.texture.mapping=la,n.texture.name="PMREM.cubeUv",n.scissorTest=!0,n}function Ul(s,t,e,n,i){s.viewport.set(t,e,n,i),s.scissor.set(t,e,n,i)}function V0(s,t,e){let n=new Float32Array(_s),i=new H(0,1,0);return new be({name:"SphericalGaussianBlur",defines:{n:_s,CUBEUV_TEXEL_WIDTH:1/t,CUBEUV_TEXEL_HEIGHT:1/e,CUBEUV_MAX_MIP:`${s}.0`},uniforms:{envMap:{value:null},samples:{value:1},weights:{value:n},latitudinal:{value:!1},dTheta:{value:0},mipInt:{value:0},poleAxis:{value:i}},vertexShader:yh(),fragmentShader:`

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
		`,blending:Ci,depthTest:!1,depthWrite:!1})}function tf(){return new be({name:"EquirectangularToCubeUV",uniforms:{envMap:{value:null}},vertexShader:yh(),fragmentShader:`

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
		`,blending:Ci,depthTest:!1,depthWrite:!1})}function ef(){return new be({name:"CubemapToCubeUV",uniforms:{envMap:{value:null},flipEnvMap:{value:-1}},vertexShader:yh(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			uniform float flipEnvMap;

			varying vec3 vOutputDirection;

			uniform samplerCube envMap;

			void main() {

				gl_FragColor = textureCube( envMap, vec3( flipEnvMap * vOutputDirection.x, vOutputDirection.yz ) );

			}
		`,blending:Ci,depthTest:!1,depthWrite:!1})}function yh(){return`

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
	`}function G0(s){let t=new WeakMap,e=null;function n(o){if(o&&o.isTexture){let l=o.mapping,c=l===js||l===Ko,h=l===ps||l===ms;if(c||h){let u=t.get(o),d=u!==void 0?u.texture.pmremVersion:0;if(o.isRenderTargetTexture&&o.pmremVersion!==d)return e===null&&(e=new or(s)),u=c?e.fromEquirectangular(o,u):e.fromCubemap(o,u),u.texture.pmremVersion=o.pmremVersion,t.set(o,u),u.texture;if(u!==void 0)return u.texture;{let f=o.image;return c&&f&&f.height>0||h&&f&&i(f)?(e===null&&(e=new or(s)),u=c?e.fromEquirectangular(o):e.fromCubemap(o),u.texture.pmremVersion=o.pmremVersion,t.set(o,u),o.addEventListener("dispose",r),u.texture):null}}}return o}function i(o){let l=0,c=6;for(let h=0;h<c;h++)o[h]!==void 0&&l++;return l===c}function r(o){let l=o.target;l.removeEventListener("dispose",r);let c=t.get(l);c!==void 0&&(t.delete(l),c.dispose())}function a(){t=new WeakMap,e!==null&&(e.dispose(),e=null)}return{get:n,dispose:a}}function W0(s){let t={};function e(n){if(t[n]!==void 0)return t[n];let i;switch(n){case"WEBGL_depth_texture":i=s.getExtension("WEBGL_depth_texture")||s.getExtension("MOZ_WEBGL_depth_texture")||s.getExtension("WEBKIT_WEBGL_depth_texture");break;case"EXT_texture_filter_anisotropic":i=s.getExtension("EXT_texture_filter_anisotropic")||s.getExtension("MOZ_EXT_texture_filter_anisotropic")||s.getExtension("WEBKIT_EXT_texture_filter_anisotropic");break;case"WEBGL_compressed_texture_s3tc":i=s.getExtension("WEBGL_compressed_texture_s3tc")||s.getExtension("MOZ_WEBGL_compressed_texture_s3tc")||s.getExtension("WEBKIT_WEBGL_compressed_texture_s3tc");break;case"WEBGL_compressed_texture_pvrtc":i=s.getExtension("WEBGL_compressed_texture_pvrtc")||s.getExtension("WEBKIT_WEBGL_compressed_texture_pvrtc");break;default:i=s.getExtension(n)}return t[n]=i,i}return{has:function(n){return e(n)!==null},init:function(){e("EXT_color_buffer_float"),e("WEBGL_clip_cull_distance"),e("OES_texture_float_linear"),e("EXT_color_buffer_half_float"),e("WEBGL_multisampled_render_to_texture"),e("WEBGL_render_shared_exponent")},get:function(n){let i=e(n);return i===null&&Ws("THREE.WebGLRenderer: "+n+" extension not supported."),i}}}function X0(s,t,e,n){let i={},r=new WeakMap;function a(u){let d=u.target;d.index!==null&&t.remove(d.index);for(let v in d.attributes)t.remove(d.attributes[v]);d.removeEventListener("dispose",a),delete i[d.id];let f=r.get(d);f&&(t.remove(f),r.delete(d)),n.releaseStatesOfGeometry(d),d.isInstancedBufferGeometry===!0&&delete d._maxInstanceCount,e.memory.geometries--}function o(u,d){return i[d.id]===!0||(d.addEventListener("dispose",a),i[d.id]=!0,e.memory.geometries++),d}function l(u){let d=u.attributes;for(let f in d)t.update(d[f],s.ARRAY_BUFFER)}function c(u){let d=[],f=u.index,v=u.attributes.position,_=0;if(f!==null){let S=f.array;_=f.version;for(let M=0,y=S.length;M<y;M+=3){let A=S[M+0],C=S[M+1],R=S[M+2];d.push(A,C,C,R,R,A)}}else if(v!==void 0){let S=v.array;_=v.version;for(let M=0,y=S.length/3-1;M<y;M+=3){let A=M+0,C=M+1,R=M+2;d.push(A,C,C,R,R,A)}}else return;let g=new(jc(d)?Ur:Dr)(d,1);g.version=_;let p=r.get(u);p&&t.remove(p),r.set(u,g)}function h(u){let d=r.get(u);if(d){let f=u.index;f!==null&&d.version<f.version&&c(u)}else c(u);return r.get(u)}return{get:o,update:l,getWireframeAttribute:h}}function q0(s,t,e){let n;function i(d){n=d}let r,a;function o(d){r=d.type,a=d.bytesPerElement}function l(d,f){s.drawElements(n,f,r,d*a),e.update(f,n,1)}function c(d,f,v){v!==0&&(s.drawElementsInstanced(n,f,r,d*a,v),e.update(f,n,v))}function h(d,f,v){if(v===0)return;t.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,f,0,r,d,0,v);let g=0;for(let p=0;p<v;p++)g+=f[p];e.update(g,n,1)}function u(d,f,v,_){if(v===0)return;let g=t.get("WEBGL_multi_draw");if(g===null)for(let p=0;p<d.length;p++)c(d[p]/a,f[p],_[p]);else{g.multiDrawElementsInstancedWEBGL(n,f,0,r,d,0,_,0,v);let p=0;for(let S=0;S<v;S++)p+=f[S]*_[S];e.update(p,n,1)}}this.setMode=i,this.setIndex=o,this.render=l,this.renderInstances=c,this.renderMultiDraw=h,this.renderMultiDrawInstances=u}function Y0(s){let t={geometries:0,textures:0},e={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,a,o){switch(e.calls++,a){case s.TRIANGLES:e.triangles+=o*(r/3);break;case s.LINES:e.lines+=o*(r/2);break;case s.LINE_STRIP:e.lines+=o*(r-1);break;case s.LINE_LOOP:e.lines+=o*r;break;case s.POINTS:e.points+=o*r;break;default:console.error("THREE.WebGLInfo: Unknown draw mode:",a);break}}function i(){e.calls=0,e.triangles=0,e.points=0,e.lines=0}return{memory:t,render:e,programs:null,autoReset:!0,reset:i,update:n}}function Z0(s,t,e){let n=new WeakMap,i=new Te;function r(a,o,l){let c=a.morphTargetInfluences,h=o.morphAttributes.position||o.morphAttributes.normal||o.morphAttributes.color,u=h!==void 0?h.length:0,d=n.get(o);if(d===void 0||d.count!==u){let T=function(){R.dispose(),n.delete(o),o.removeEventListener("dispose",T)};d!==void 0&&d.texture.dispose();let f=o.morphAttributes.position!==void 0,v=o.morphAttributes.normal!==void 0,_=o.morphAttributes.color!==void 0,g=o.morphAttributes.position||[],p=o.morphAttributes.normal||[],S=o.morphAttributes.color||[],M=0;f===!0&&(M=1),v===!0&&(M=2),_===!0&&(M=3);let y=o.attributes.position.count*M,A=1;y>t.maxTextureSize&&(A=Math.ceil(y/t.maxTextureSize),y=t.maxTextureSize);let C=new Float32Array(y*A*4*u),R=new Ir(C,y,A,u);R.type=xn,R.needsUpdate=!0;let D=M*4;for(let w=0;w<u;w++){let U=g[w],B=p[w],k=S[w],V=y*A*4*w;for(let Z=0;Z<U.count;Z++){let G=Z*D;f===!0&&(i.fromBufferAttribute(U,Z),C[V+G+0]=i.x,C[V+G+1]=i.y,C[V+G+2]=i.z,C[V+G+3]=0),v===!0&&(i.fromBufferAttribute(B,Z),C[V+G+4]=i.x,C[V+G+5]=i.y,C[V+G+6]=i.z,C[V+G+7]=0),_===!0&&(i.fromBufferAttribute(k,Z),C[V+G+8]=i.x,C[V+G+9]=i.y,C[V+G+10]=i.z,C[V+G+11]=k.itemSize===4?i.w:1)}}d={count:u,texture:R,size:new mt(y,A)},n.set(o,d),o.addEventListener("dispose",T)}if(a.isInstancedMesh===!0&&a.morphTexture!==null)l.getUniforms().setValue(s,"morphTexture",a.morphTexture,e);else{let f=0;for(let _=0;_<c.length;_++)f+=c[_];let v=o.morphTargetsRelative?1:1-f;l.getUniforms().setValue(s,"morphTargetBaseInfluence",v),l.getUniforms().setValue(s,"morphTargetInfluences",c)}l.getUniforms().setValue(s,"morphTargetsTexture",d.texture,e),l.getUniforms().setValue(s,"morphTargetsTextureSize",d.size)}return{update:r}}function $0(s,t,e,n){let i=new WeakMap;function r(l){let c=n.render.frame,h=l.geometry,u=t.get(l,h);if(i.get(u)!==c&&(t.update(u),i.set(u,c)),l.isInstancedMesh&&(l.hasEventListener("dispose",o)===!1&&l.addEventListener("dispose",o),i.get(l)!==c&&(e.update(l.instanceMatrix,s.ARRAY_BUFFER),l.instanceColor!==null&&e.update(l.instanceColor,s.ARRAY_BUFFER),i.set(l,c))),l.isSkinnedMesh){let d=l.skeleton;i.get(d)!==c&&(d.update(),i.set(d,c))}return u}function a(){i=new WeakMap}function o(l){let c=l.target;c.removeEventListener("dispose",o),e.remove(c.instanceMatrix),c.instanceColor!==null&&e.remove(c.instanceColor)}return{update:r,dispose:a}}var Mf=new Qe,nf=new as(1,1),Sf=new Ir,Ef=new Mo,wf=new Nr,sf=[],rf=[],af=new Float32Array(16),of=new Float32Array(9),lf=new Float32Array(4);function lr(s,t,e){let n=s[0];if(n<=0||n>0)return s;let i=t*e,r=sf[i];if(r===void 0&&(r=new Float32Array(i),sf[i]=r),t!==0){n.toArray(r,0);for(let a=1,o=0;a!==t;++a)o+=e,s[a].toArray(r,o)}return r}function sn(s,t){if(s.length!==t.length)return!1;for(let e=0,n=s.length;e<n;e++)if(s[e]!==t[e])return!1;return!0}function rn(s,t){for(let e=0,n=t.length;e<n;e++)s[e]=t[e]}function Ol(s,t){let e=rf[t];e===void 0&&(e=new Int32Array(t),rf[t]=e);for(let n=0;n!==t;++n)e[n]=s.allocateTextureUnit();return e}function J0(s,t){let e=this.cache;e[0]!==t&&(s.uniform1f(this.addr,t),e[0]=t)}function K0(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(s.uniform2f(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(sn(e,t))return;s.uniform2fv(this.addr,t),rn(e,t)}}function Q0(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(s.uniform3f(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else if(t.r!==void 0)(e[0]!==t.r||e[1]!==t.g||e[2]!==t.b)&&(s.uniform3f(this.addr,t.r,t.g,t.b),e[0]=t.r,e[1]=t.g,e[2]=t.b);else{if(sn(e,t))return;s.uniform3fv(this.addr,t),rn(e,t)}}function j0(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(s.uniform4f(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(sn(e,t))return;s.uniform4fv(this.addr,t),rn(e,t)}}function tg(s,t){let e=this.cache,n=t.elements;if(n===void 0){if(sn(e,t))return;s.uniformMatrix2fv(this.addr,!1,t),rn(e,t)}else{if(sn(e,n))return;lf.set(n),s.uniformMatrix2fv(this.addr,!1,lf),rn(e,n)}}function eg(s,t){let e=this.cache,n=t.elements;if(n===void 0){if(sn(e,t))return;s.uniformMatrix3fv(this.addr,!1,t),rn(e,t)}else{if(sn(e,n))return;of.set(n),s.uniformMatrix3fv(this.addr,!1,of),rn(e,n)}}function ng(s,t){let e=this.cache,n=t.elements;if(n===void 0){if(sn(e,t))return;s.uniformMatrix4fv(this.addr,!1,t),rn(e,t)}else{if(sn(e,n))return;af.set(n),s.uniformMatrix4fv(this.addr,!1,af),rn(e,n)}}function ig(s,t){let e=this.cache;e[0]!==t&&(s.uniform1i(this.addr,t),e[0]=t)}function sg(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(s.uniform2i(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(sn(e,t))return;s.uniform2iv(this.addr,t),rn(e,t)}}function rg(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(s.uniform3i(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(sn(e,t))return;s.uniform3iv(this.addr,t),rn(e,t)}}function ag(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(s.uniform4i(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(sn(e,t))return;s.uniform4iv(this.addr,t),rn(e,t)}}function og(s,t){let e=this.cache;e[0]!==t&&(s.uniform1ui(this.addr,t),e[0]=t)}function lg(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(s.uniform2ui(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(sn(e,t))return;s.uniform2uiv(this.addr,t),rn(e,t)}}function cg(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(s.uniform3ui(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(sn(e,t))return;s.uniform3uiv(this.addr,t),rn(e,t)}}function hg(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(s.uniform4ui(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(sn(e,t))return;s.uniform4uiv(this.addr,t),rn(e,t)}}function ug(s,t,e){let n=this.cache,i=e.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i);let r;this.type===s.SAMPLER_2D_SHADOW?(nf.compareFunction=Qc,r=nf):r=Mf,e.setTexture2D(t||r,i)}function fg(s,t,e){let n=this.cache,i=e.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i),e.setTexture3D(t||Ef,i)}function dg(s,t,e){let n=this.cache,i=e.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i),e.setTextureCube(t||wf,i)}function pg(s,t,e){let n=this.cache,i=e.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i),e.setTexture2DArray(t||Sf,i)}function mg(s){switch(s){case 5126:return J0;case 35664:return K0;case 35665:return Q0;case 35666:return j0;case 35674:return tg;case 35675:return eg;case 35676:return ng;case 5124:case 35670:return ig;case 35667:case 35671:return sg;case 35668:case 35672:return rg;case 35669:case 35673:return ag;case 5125:return og;case 36294:return lg;case 36295:return cg;case 36296:return hg;case 35678:case 36198:case 36298:case 36306:case 35682:return ug;case 35679:case 36299:case 36307:return fg;case 35680:case 36300:case 36308:case 36293:return dg;case 36289:case 36303:case 36311:case 36292:return pg}}function gg(s,t){s.uniform1fv(this.addr,t)}function vg(s,t){let e=lr(t,this.size,2);s.uniform2fv(this.addr,e)}function xg(s,t){let e=lr(t,this.size,3);s.uniform3fv(this.addr,e)}function yg(s,t){let e=lr(t,this.size,4);s.uniform4fv(this.addr,e)}function _g(s,t){let e=lr(t,this.size,4);s.uniformMatrix2fv(this.addr,!1,e)}function Mg(s,t){let e=lr(t,this.size,9);s.uniformMatrix3fv(this.addr,!1,e)}function Sg(s,t){let e=lr(t,this.size,16);s.uniformMatrix4fv(this.addr,!1,e)}function Eg(s,t){s.uniform1iv(this.addr,t)}function wg(s,t){s.uniform2iv(this.addr,t)}function bg(s,t){s.uniform3iv(this.addr,t)}function Tg(s,t){s.uniform4iv(this.addr,t)}function Ag(s,t){s.uniform1uiv(this.addr,t)}function Rg(s,t){s.uniform2uiv(this.addr,t)}function Cg(s,t){s.uniform3uiv(this.addr,t)}function Ig(s,t){s.uniform4uiv(this.addr,t)}function Pg(s,t,e){let n=this.cache,i=t.length,r=Ol(e,i);sn(n,r)||(s.uniform1iv(this.addr,r),rn(n,r));for(let a=0;a!==i;++a)e.setTexture2D(t[a]||Mf,r[a])}function Lg(s,t,e){let n=this.cache,i=t.length,r=Ol(e,i);sn(n,r)||(s.uniform1iv(this.addr,r),rn(n,r));for(let a=0;a!==i;++a)e.setTexture3D(t[a]||Ef,r[a])}function Dg(s,t,e){let n=this.cache,i=t.length,r=Ol(e,i);sn(n,r)||(s.uniform1iv(this.addr,r),rn(n,r));for(let a=0;a!==i;++a)e.setTextureCube(t[a]||wf,r[a])}function Ug(s,t,e){let n=this.cache,i=t.length,r=Ol(e,i);sn(n,r)||(s.uniform1iv(this.addr,r),rn(n,r));for(let a=0;a!==i;++a)e.setTexture2DArray(t[a]||Sf,r[a])}function Ng(s){switch(s){case 5126:return gg;case 35664:return vg;case 35665:return xg;case 35666:return yg;case 35674:return _g;case 35675:return Mg;case 35676:return Sg;case 5124:case 35670:return Eg;case 35667:case 35671:return wg;case 35668:case 35672:return bg;case 35669:case 35673:return Tg;case 5125:return Ag;case 36294:return Rg;case 36295:return Cg;case 36296:return Ig;case 35678:case 36198:case 36298:case 36306:case 35682:return Pg;case 35679:case 36299:case 36307:return Lg;case 35680:case 36300:case 36308:case 36293:return Dg;case 36289:case 36303:case 36311:case 36292:return Ug}}var uh=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.setValue=mg(e.type)}},fh=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.size=e.size,this.setValue=Ng(e.type)}},dh=class{constructor(t){this.id=t,this.seq=[],this.map={}}setValue(t,e,n){let i=this.seq;for(let r=0,a=i.length;r!==a;++r){let o=i[r];o.setValue(t,e[o.id],n)}}},hh=/(\w+)(\])?(\[|\.)?/g;function cf(s,t){s.seq.push(t),s.map[t.id]=t}function Fg(s,t,e){let n=s.name,i=n.length;for(hh.lastIndex=0;;){let r=hh.exec(n),a=hh.lastIndex,o=r[1],l=r[2]==="]",c=r[3];if(l&&(o=o|0),c===void 0||c==="["&&a+2===i){cf(e,c===void 0?new uh(o,s,t):new fh(o,s,t));break}else{let u=e.map[o];u===void 0&&(u=new dh(o),cf(e,u)),e=u}}}var ar=class{constructor(t,e){this.seq=[],this.map={};let n=t.getProgramParameter(e,t.ACTIVE_UNIFORMS);for(let i=0;i<n;++i){let r=t.getActiveUniform(e,i),a=t.getUniformLocation(e,r.name);Fg(r,a,this)}}setValue(t,e,n,i){let r=this.map[e];r!==void 0&&r.setValue(t,n,i)}setOptional(t,e,n){let i=e[n];i!==void 0&&this.setValue(t,n,i)}static upload(t,e,n,i){for(let r=0,a=e.length;r!==a;++r){let o=e[r],l=n[o.id];l.needsUpdate!==!1&&o.setValue(t,l.value,i)}}static seqWithValue(t,e){let n=[];for(let i=0,r=t.length;i!==r;++i){let a=t[i];a.id in e&&n.push(a)}return n}};function hf(s,t,e){let n=s.createShader(t);return s.shaderSource(n,e),s.compileShader(n),n}var Og=37297,Bg=0;function Hg(s,t){let e=s.split(`
`),n=[],i=Math.max(t-6,0),r=Math.min(t+6,e.length);for(let a=i;a<r;a++){let o=a+1;n.push(`${o===t?">":" "} ${o}: ${e[a]}`)}return n.join(`
`)}var uf=new le;function zg(s){_e._getMatrix(uf,_e.workingColorSpace,s);let t=`mat3( ${uf.elements.map(e=>e.toFixed(4))} )`;switch(_e.getTransfer(s)){case Ar:return[t,"LinearTransferOETF"];case Ae:return[t,"sRGBTransferOETF"];default:return console.warn("THREE.WebGLProgram: Unsupported color space: ",s),[t,"LinearTransferOETF"]}}function ff(s,t,e){let n=s.getShaderParameter(t,s.COMPILE_STATUS),r=(s.getShaderInfoLog(t)||"").trim();if(n&&r==="")return"";let a=/ERROR: 0:(\d+)/.exec(r);if(a){let o=parseInt(a[1]);return e.toUpperCase()+`

`+r+`

`+Hg(s.getShaderSource(t),o)}else return r}function kg(s,t){let e=zg(t);return[`vec4 ${s}( vec4 value ) {`,`	return ${e[1]}( vec4( value.rgb * ${e[0]}, value.a ) );`,"}"].join(`
`)}function Vg(s,t){let e;switch(t){case Eu:e="Linear";break;case wu:e="Reinhard";break;case bu:e="Cineon";break;case Tu:e="ACESFilmic";break;case Ru:e="AgX";break;case Cu:e="Neutral";break;case Au:e="Custom";break;default:console.warn("THREE.WebGLProgram: Unsupported toneMapping:",t),e="Linear"}return"vec3 "+s+"( vec3 color ) { return "+e+"ToneMapping( color ); }"}var Nl=new H;function Gg(){_e.getLuminanceCoefficients(Nl);let s=Nl.x.toFixed(4),t=Nl.y.toFixed(4),e=Nl.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${s}, ${t}, ${e} );`,"	return dot( weights, rgb );","}"].join(`
`)}function Wg(s){return[s.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",s.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(ma).join(`
`)}function Xg(s){let t=[];for(let e in s){let n=s[e];n!==!1&&t.push("#define "+e+" "+n)}return t.join(`
`)}function qg(s,t){let e={},n=s.getProgramParameter(t,s.ACTIVE_ATTRIBUTES);for(let i=0;i<n;i++){let r=s.getActiveAttrib(t,i),a=r.name,o=1;r.type===s.FLOAT_MAT2&&(o=2),r.type===s.FLOAT_MAT3&&(o=3),r.type===s.FLOAT_MAT4&&(o=4),e[a]={type:r.type,location:s.getAttribLocation(t,a),locationSize:o}}return e}function ma(s){return s!==""}function df(s,t){let e=t.numSpotLightShadows+t.numSpotLightMaps-t.numSpotLightShadowsWithMaps;return s.replace(/NUM_DIR_LIGHTS/g,t.numDirLights).replace(/NUM_SPOT_LIGHTS/g,t.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,t.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,e).replace(/NUM_RECT_AREA_LIGHTS/g,t.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,t.numPointLights).replace(/NUM_HEMI_LIGHTS/g,t.numHemiLights).replace(/NUM_DIR_LIGHT_SHADOWS/g,t.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,t.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,t.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,t.numPointLightShadows)}function pf(s,t){return s.replace(/NUM_CLIPPING_PLANES/g,t.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,t.numClippingPlanes-t.numClipIntersection)}var Yg=/^[ \t]*#include +<([\w\d./]+)>/gm;function ph(s){return s.replace(Yg,$g)}var Zg=new Map;function $g(s,t){let e=ue[t];if(e===void 0){let n=Zg.get(t);if(n!==void 0)e=ue[n],console.warn('THREE.WebGLRenderer: Shader chunk "%s" has been deprecated. Use "%s" instead.',t,n);else throw new Error("Can not resolve #include <"+t+">")}return ph(e)}var Jg=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function mf(s){return s.replace(Jg,Kg)}function Kg(s,t,e,n){let i="";for(let r=parseInt(t);r<parseInt(e);r++)i+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return i}function gf(s){let t=`precision ${s.precision} float;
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
#define LOW_PRECISION`),t}function Qg(s){let t="SHADOWMAP_TYPE_BASIC";return s.shadowMapType===kc?t="SHADOWMAP_TYPE_PCF":s.shadowMapType===Go?t="SHADOWMAP_TYPE_PCF_SOFT":s.shadowMapType===oi&&(t="SHADOWMAP_TYPE_VSM"),t}function jg(s){let t="ENVMAP_TYPE_CUBE";if(s.envMap)switch(s.envMapMode){case ps:case ms:t="ENVMAP_TYPE_CUBE";break;case la:t="ENVMAP_TYPE_CUBE_UV";break}return t}function t1(s){let t="ENVMAP_MODE_REFLECTION";return s.envMap&&s.envMapMode===ms&&(t="ENVMAP_MODE_REFRACTION"),t}function e1(s){let t="ENVMAP_BLENDING_NONE";if(s.envMap)switch(s.combine){case Gc:t="ENVMAP_BLENDING_MULTIPLY";break;case Mu:t="ENVMAP_BLENDING_MIX";break;case Su:t="ENVMAP_BLENDING_ADD";break}return t}function n1(s){let t=s.envMapCubeUVHeight;if(t===null)return null;let e=Math.log2(t)-2,n=1/t;return{texelWidth:1/(3*Math.max(Math.pow(2,e),112)),texelHeight:n,maxMip:e}}function i1(s,t,e,n){let i=s.getContext(),r=e.defines,a=e.vertexShader,o=e.fragmentShader,l=Qg(e),c=jg(e),h=t1(e),u=e1(e),d=n1(e),f=Wg(e),v=Xg(r),_=i.createProgram(),g,p,S=e.glslVersion?"#version "+e.glslVersion+`
`:"";e.isRawShaderMaterial?(g=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,v].filter(ma).join(`
`),g.length>0&&(g+=`
`),p=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,v].filter(ma).join(`
`),p.length>0&&(p+=`
`)):(g=[gf(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,v,e.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",e.batching?"#define USE_BATCHING":"",e.batchingColor?"#define USE_BATCHING_COLOR":"",e.instancing?"#define USE_INSTANCING":"",e.instancingColor?"#define USE_INSTANCING_COLOR":"",e.instancingMorph?"#define USE_INSTANCING_MORPH":"",e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.map?"#define USE_MAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+h:"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.displacementMap?"#define USE_DISPLACEMENTMAP":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.mapUv?"#define MAP_UV "+e.mapUv:"",e.alphaMapUv?"#define ALPHAMAP_UV "+e.alphaMapUv:"",e.lightMapUv?"#define LIGHTMAP_UV "+e.lightMapUv:"",e.aoMapUv?"#define AOMAP_UV "+e.aoMapUv:"",e.emissiveMapUv?"#define EMISSIVEMAP_UV "+e.emissiveMapUv:"",e.bumpMapUv?"#define BUMPMAP_UV "+e.bumpMapUv:"",e.normalMapUv?"#define NORMALMAP_UV "+e.normalMapUv:"",e.displacementMapUv?"#define DISPLACEMENTMAP_UV "+e.displacementMapUv:"",e.metalnessMapUv?"#define METALNESSMAP_UV "+e.metalnessMapUv:"",e.roughnessMapUv?"#define ROUGHNESSMAP_UV "+e.roughnessMapUv:"",e.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+e.anisotropyMapUv:"",e.clearcoatMapUv?"#define CLEARCOATMAP_UV "+e.clearcoatMapUv:"",e.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+e.clearcoatNormalMapUv:"",e.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+e.clearcoatRoughnessMapUv:"",e.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+e.iridescenceMapUv:"",e.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+e.iridescenceThicknessMapUv:"",e.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+e.sheenColorMapUv:"",e.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+e.sheenRoughnessMapUv:"",e.specularMapUv?"#define SPECULARMAP_UV "+e.specularMapUv:"",e.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+e.specularColorMapUv:"",e.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+e.specularIntensityMapUv:"",e.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+e.transmissionMapUv:"",e.thicknessMapUv?"#define THICKNESSMAP_UV "+e.thicknessMapUv:"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.flatShading?"#define FLAT_SHADED":"",e.skinning?"#define USE_SKINNING":"",e.morphTargets?"#define USE_MORPHTARGETS":"",e.morphNormals&&e.flatShading===!1?"#define USE_MORPHNORMALS":"",e.morphColors?"#define USE_MORPHCOLORS":"",e.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+e.morphTextureStride:"",e.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+e.morphTargetsCount:"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+l:"",e.sizeAttenuation?"#define USE_SIZEATTENUATION":"",e.numLightProbes>0?"#define USE_LIGHT_PROBES":"",e.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",e.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(ma).join(`
`),p=[gf(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,v,e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",e.map?"#define USE_MAP":"",e.matcap?"#define USE_MATCAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+c:"",e.envMap?"#define "+h:"",e.envMap?"#define "+u:"",d?"#define CUBEUV_TEXEL_WIDTH "+d.texelWidth:"",d?"#define CUBEUV_TEXEL_HEIGHT "+d.texelHeight:"",d?"#define CUBEUV_MAX_MIP "+d.maxMip+".0":"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoat?"#define USE_CLEARCOAT":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.dispersion?"#define USE_DISPERSION":"",e.iridescence?"#define USE_IRIDESCENCE":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaTest?"#define USE_ALPHATEST":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.sheen?"#define USE_SHEEN":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors||e.instancingColor||e.batchingColor?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.gradientMap?"#define USE_GRADIENTMAP":"",e.flatShading?"#define FLAT_SHADED":"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+l:"",e.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",e.numLightProbes>0?"#define USE_LIGHT_PROBES":"",e.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",e.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",e.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",e.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",e.toneMapping!==Kn?"#define TONE_MAPPING":"",e.toneMapping!==Kn?ue.tonemapping_pars_fragment:"",e.toneMapping!==Kn?Vg("toneMapping",e.toneMapping):"",e.dithering?"#define DITHERING":"",e.opaque?"#define OPAQUE":"",ue.colorspace_pars_fragment,kg("linearToOutputTexel",e.outputColorSpace),Gg(),e.useDepthPacking?"#define DEPTH_PACKING "+e.depthPacking:"",`
`].filter(ma).join(`
`)),a=ph(a),a=df(a,e),a=pf(a,e),o=ph(o),o=df(o,e),o=pf(o,e),a=mf(a),o=mf(o),e.isRawShaderMaterial!==!0&&(S=`#version 300 es
`,g=[f,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+g,p=["#define varying in",e.glslVersion===pa?"":"layout(location = 0) out highp vec4 pc_fragColor;",e.glslVersion===pa?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+p);let M=S+g+a,y=S+p+o,A=hf(i,i.VERTEX_SHADER,M),C=hf(i,i.FRAGMENT_SHADER,y);i.attachShader(_,A),i.attachShader(_,C),e.index0AttributeName!==void 0?i.bindAttribLocation(_,0,e.index0AttributeName):e.morphTargets===!0&&i.bindAttribLocation(_,0,"position"),i.linkProgram(_);function R(U){if(s.debug.checkShaderErrors){let B=i.getProgramInfoLog(_)||"",k=i.getShaderInfoLog(A)||"",V=i.getShaderInfoLog(C)||"",Z=B.trim(),G=k.trim(),et=V.trim(),X=!0,ut=!0;if(i.getProgramParameter(_,i.LINK_STATUS)===!1)if(X=!1,typeof s.debug.onShaderError=="function")s.debug.onShaderError(i,_,A,C);else{let ft=ff(i,A,"vertex"),At=ff(i,C,"fragment");console.error("THREE.WebGLProgram: Shader Error "+i.getError()+" - VALIDATE_STATUS "+i.getProgramParameter(_,i.VALIDATE_STATUS)+`

Material Name: `+U.name+`
Material Type: `+U.type+`

Program Info Log: `+Z+`
`+ft+`
`+At)}else Z!==""?console.warn("THREE.WebGLProgram: Program Info Log:",Z):(G===""||et==="")&&(ut=!1);ut&&(U.diagnostics={runnable:X,programLog:Z,vertexShader:{log:G,prefix:g},fragmentShader:{log:et,prefix:p}})}i.deleteShader(A),i.deleteShader(C),D=new ar(i,_),T=qg(i,_)}let D;this.getUniforms=function(){return D===void 0&&R(this),D};let T;this.getAttributes=function(){return T===void 0&&R(this),T};let w=e.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return w===!1&&(w=i.getProgramParameter(_,Og)),w},this.destroy=function(){n.releaseStatesOfProgram(this),i.deleteProgram(_),this.program=void 0},this.type=e.shaderType,this.name=e.shaderName,this.id=Bg++,this.cacheKey=t,this.usedTimes=1,this.program=_,this.vertexShader=A,this.fragmentShader=C,this}var s1=0,mh=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(t){let e=t.vertexShader,n=t.fragmentShader,i=this._getShaderStage(e),r=this._getShaderStage(n),a=this._getShaderCacheForMaterial(t);return a.has(i)===!1&&(a.add(i),i.usedTimes++),a.has(r)===!1&&(a.add(r),r.usedTimes++),this}remove(t){let e=this.materialCache.get(t);for(let n of e)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(t),this}getVertexShaderID(t){return this._getShaderStage(t.vertexShader).id}getFragmentShaderID(t){return this._getShaderStage(t.fragmentShader).id}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(t){let e=this.materialCache,n=e.get(t);return n===void 0&&(n=new Set,e.set(t,n)),n}_getShaderStage(t){let e=this.shaderCache,n=e.get(t);return n===void 0&&(n=new gh(t),e.set(t,n)),n}},gh=class{constructor(t){this.id=s1++,this.code=t,this.usedTimes=0}};function r1(s,t,e,n,i,r,a){let o=new Lr,l=new mh,c=new Set,h=[],u=i.logarithmicDepthBuffer,d=i.vertexTextures,f=i.precision,v={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distanceRGBA",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function _(T){return c.add(T),T===0?"uv":`uv${T}`}function g(T,w,U,B,k){let V=B.fog,Z=k.geometry,G=T.isMeshStandardMaterial?B.environment:null,et=(T.isMeshStandardMaterial?e:t).get(T.envMap||G),X=et&&et.mapping===la?et.image.height:null,ut=v[T.type];T.precision!==null&&(f=i.getMaxPrecision(T.precision),f!==T.precision&&console.warn("THREE.WebGLProgram.getParameters:",T.precision,"not supported, using",f,"instead."));let ft=Z.morphAttributes.position||Z.morphAttributes.normal||Z.morphAttributes.color,At=ft!==void 0?ft.length:0,zt=0;Z.morphAttributes.position!==void 0&&(zt=1),Z.morphAttributes.normal!==void 0&&(zt=2),Z.morphAttributes.color!==void 0&&(zt=3);let Kt,re,st,q;if(ut){let Ee=ci[ut];Kt=Ee.vertexShader,re=Ee.fragmentShader}else Kt=T.vertexShader,re=T.fragmentShader,l.update(T),st=l.getVertexShaderID(T),q=l.getFragmentShaderID(T);let nt=s.getRenderTarget(),vt=s.state.buffers.depth.getReversed(),Ft=k.isInstancedMesh===!0,Bt=k.isBatchedMesh===!0,$t=!!T.map,de=!!T.matcap,O=!!et,dt=!!T.aoMap,at=!!T.lightMap,lt=!!T.bumpMap,ot=!!T.normalMap,Pt=!!T.displacementMap,xt=!!T.emissiveMap,Lt=!!T.metalnessMap,ie=!!T.roughnessMap,ee=T.anisotropy>0,P=T.clearcoat>0,b=T.dispersion>0,$=T.iridescence>0,tt=T.sheen>0,gt=T.transmission>0,it=ee&&!!T.anisotropyMap,kt=P&&!!T.clearcoatMap,Tt=P&&!!T.clearcoatNormalMap,Vt=P&&!!T.clearcoatRoughnessMap,Gt=$&&!!T.iridescenceMap,_t=$&&!!T.iridescenceThicknessMap,It=tt&&!!T.sheenColorMap,Xt=tt&&!!T.sheenRoughnessMap,qt=!!T.specularMap,Ut=!!T.specularColorMap,Zt=!!T.specularIntensityMap,z=gt&&!!T.transmissionMap,bt=gt&&!!T.thicknessMap,Q=!!T.gradientMap,Ht=!!T.alphaMap,Mt=T.alphaTest>0,ht=!!T.alphaHash,Wt=!!T.extensions,se=Kn;T.toneMapped&&(nt===null||nt.isXRRenderTarget===!0)&&(se=s.toneMapping);let Ce={shaderID:ut,shaderType:T.type,shaderName:T.name,vertexShader:Kt,fragmentShader:re,defines:T.defines,customVertexShaderID:st,customFragmentShaderID:q,isRawShaderMaterial:T.isRawShaderMaterial===!0,glslVersion:T.glslVersion,precision:f,batching:Bt,batchingColor:Bt&&k._colorsTexture!==null,instancing:Ft,instancingColor:Ft&&k.instanceColor!==null,instancingMorph:Ft&&k.morphTexture!==null,supportsVertexTextures:d,outputColorSpace:nt===null?s.outputColorSpace:nt.isXRRenderTarget===!0?nt.texture.colorSpace:hn,alphaToCoverage:!!T.alphaToCoverage,map:$t,matcap:de,envMap:O,envMapMode:O&&et.mapping,envMapCubeUVHeight:X,aoMap:dt,lightMap:at,bumpMap:lt,normalMap:ot,displacementMap:d&&Pt,emissiveMap:xt,normalMapObjectSpace:ot&&T.normalMapType===Du,normalMapTangentSpace:ot&&T.normalMapType===Kc,metalnessMap:Lt,roughnessMap:ie,anisotropy:ee,anisotropyMap:it,clearcoat:P,clearcoatMap:kt,clearcoatNormalMap:Tt,clearcoatRoughnessMap:Vt,dispersion:b,iridescence:$,iridescenceMap:Gt,iridescenceThicknessMap:_t,sheen:tt,sheenColorMap:It,sheenRoughnessMap:Xt,specularMap:qt,specularColorMap:Ut,specularIntensityMap:Zt,transmission:gt,transmissionMap:z,thicknessMap:bt,gradientMap:Q,opaque:T.transparent===!1&&T.blending===is&&T.alphaToCoverage===!1,alphaMap:Ht,alphaTest:Mt,alphaHash:ht,combine:T.combine,mapUv:$t&&_(T.map.channel),aoMapUv:dt&&_(T.aoMap.channel),lightMapUv:at&&_(T.lightMap.channel),bumpMapUv:lt&&_(T.bumpMap.channel),normalMapUv:ot&&_(T.normalMap.channel),displacementMapUv:Pt&&_(T.displacementMap.channel),emissiveMapUv:xt&&_(T.emissiveMap.channel),metalnessMapUv:Lt&&_(T.metalnessMap.channel),roughnessMapUv:ie&&_(T.roughnessMap.channel),anisotropyMapUv:it&&_(T.anisotropyMap.channel),clearcoatMapUv:kt&&_(T.clearcoatMap.channel),clearcoatNormalMapUv:Tt&&_(T.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:Vt&&_(T.clearcoatRoughnessMap.channel),iridescenceMapUv:Gt&&_(T.iridescenceMap.channel),iridescenceThicknessMapUv:_t&&_(T.iridescenceThicknessMap.channel),sheenColorMapUv:It&&_(T.sheenColorMap.channel),sheenRoughnessMapUv:Xt&&_(T.sheenRoughnessMap.channel),specularMapUv:qt&&_(T.specularMap.channel),specularColorMapUv:Ut&&_(T.specularColorMap.channel),specularIntensityMapUv:Zt&&_(T.specularIntensityMap.channel),transmissionMapUv:z&&_(T.transmissionMap.channel),thicknessMapUv:bt&&_(T.thicknessMap.channel),alphaMapUv:Ht&&_(T.alphaMap.channel),vertexTangents:!!Z.attributes.tangent&&(ot||ee),vertexColors:T.vertexColors,vertexAlphas:T.vertexColors===!0&&!!Z.attributes.color&&Z.attributes.color.itemSize===4,pointsUvs:k.isPoints===!0&&!!Z.attributes.uv&&($t||Ht),fog:!!V,useFog:T.fog===!0,fogExp2:!!V&&V.isFogExp2,flatShading:T.flatShading===!0&&T.wireframe===!1,sizeAttenuation:T.sizeAttenuation===!0,logarithmicDepthBuffer:u,reversedDepthBuffer:vt,skinning:k.isSkinnedMesh===!0,morphTargets:Z.morphAttributes.position!==void 0,morphNormals:Z.morphAttributes.normal!==void 0,morphColors:Z.morphAttributes.color!==void 0,morphTargetsCount:At,morphTextureStride:zt,numDirLights:w.directional.length,numPointLights:w.point.length,numSpotLights:w.spot.length,numSpotLightMaps:w.spotLightMap.length,numRectAreaLights:w.rectArea.length,numHemiLights:w.hemi.length,numDirLightShadows:w.directionalShadowMap.length,numPointLightShadows:w.pointShadowMap.length,numSpotLightShadows:w.spotShadowMap.length,numSpotLightShadowsWithMaps:w.numSpotLightShadowsWithMaps,numLightProbes:w.numLightProbes,numClippingPlanes:a.numPlanes,numClipIntersection:a.numIntersection,dithering:T.dithering,shadowMapEnabled:s.shadowMap.enabled&&U.length>0,shadowMapType:s.shadowMap.type,toneMapping:se,decodeVideoTexture:$t&&T.map.isVideoTexture===!0&&_e.getTransfer(T.map.colorSpace)===Ae,decodeVideoTextureEmissive:xt&&T.emissiveMap.isVideoTexture===!0&&_e.getTransfer(T.emissiveMap.colorSpace)===Ae,premultipliedAlpha:T.premultipliedAlpha,doubleSided:T.side===Xe,flipSided:T.side===un,useDepthPacking:T.depthPacking>=0,depthPacking:T.depthPacking||0,index0AttributeName:T.index0AttributeName,extensionClipCullDistance:Wt&&T.extensions.clipCullDistance===!0&&n.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(Wt&&T.extensions.multiDraw===!0||Bt)&&n.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:n.has("KHR_parallel_shader_compile"),customProgramCacheKey:T.customProgramCacheKey()};return Ce.vertexUv1s=c.has(1),Ce.vertexUv2s=c.has(2),Ce.vertexUv3s=c.has(3),c.clear(),Ce}function p(T){let w=[];if(T.shaderID?w.push(T.shaderID):(w.push(T.customVertexShaderID),w.push(T.customFragmentShaderID)),T.defines!==void 0)for(let U in T.defines)w.push(U),w.push(T.defines[U]);return T.isRawShaderMaterial===!1&&(S(w,T),M(w,T),w.push(s.outputColorSpace)),w.push(T.customProgramCacheKey),w.join()}function S(T,w){T.push(w.precision),T.push(w.outputColorSpace),T.push(w.envMapMode),T.push(w.envMapCubeUVHeight),T.push(w.mapUv),T.push(w.alphaMapUv),T.push(w.lightMapUv),T.push(w.aoMapUv),T.push(w.bumpMapUv),T.push(w.normalMapUv),T.push(w.displacementMapUv),T.push(w.emissiveMapUv),T.push(w.metalnessMapUv),T.push(w.roughnessMapUv),T.push(w.anisotropyMapUv),T.push(w.clearcoatMapUv),T.push(w.clearcoatNormalMapUv),T.push(w.clearcoatRoughnessMapUv),T.push(w.iridescenceMapUv),T.push(w.iridescenceThicknessMapUv),T.push(w.sheenColorMapUv),T.push(w.sheenRoughnessMapUv),T.push(w.specularMapUv),T.push(w.specularColorMapUv),T.push(w.specularIntensityMapUv),T.push(w.transmissionMapUv),T.push(w.thicknessMapUv),T.push(w.combine),T.push(w.fogExp2),T.push(w.sizeAttenuation),T.push(w.morphTargetsCount),T.push(w.morphAttributeCount),T.push(w.numDirLights),T.push(w.numPointLights),T.push(w.numSpotLights),T.push(w.numSpotLightMaps),T.push(w.numHemiLights),T.push(w.numRectAreaLights),T.push(w.numDirLightShadows),T.push(w.numPointLightShadows),T.push(w.numSpotLightShadows),T.push(w.numSpotLightShadowsWithMaps),T.push(w.numLightProbes),T.push(w.shadowMapType),T.push(w.toneMapping),T.push(w.numClippingPlanes),T.push(w.numClipIntersection),T.push(w.depthPacking)}function M(T,w){o.disableAll(),w.supportsVertexTextures&&o.enable(0),w.instancing&&o.enable(1),w.instancingColor&&o.enable(2),w.instancingMorph&&o.enable(3),w.matcap&&o.enable(4),w.envMap&&o.enable(5),w.normalMapObjectSpace&&o.enable(6),w.normalMapTangentSpace&&o.enable(7),w.clearcoat&&o.enable(8),w.iridescence&&o.enable(9),w.alphaTest&&o.enable(10),w.vertexColors&&o.enable(11),w.vertexAlphas&&o.enable(12),w.vertexUv1s&&o.enable(13),w.vertexUv2s&&o.enable(14),w.vertexUv3s&&o.enable(15),w.vertexTangents&&o.enable(16),w.anisotropy&&o.enable(17),w.alphaHash&&o.enable(18),w.batching&&o.enable(19),w.dispersion&&o.enable(20),w.batchingColor&&o.enable(21),w.gradientMap&&o.enable(22),T.push(o.mask),o.disableAll(),w.fog&&o.enable(0),w.useFog&&o.enable(1),w.flatShading&&o.enable(2),w.logarithmicDepthBuffer&&o.enable(3),w.reversedDepthBuffer&&o.enable(4),w.skinning&&o.enable(5),w.morphTargets&&o.enable(6),w.morphNormals&&o.enable(7),w.morphColors&&o.enable(8),w.premultipliedAlpha&&o.enable(9),w.shadowMapEnabled&&o.enable(10),w.doubleSided&&o.enable(11),w.flipSided&&o.enable(12),w.useDepthPacking&&o.enable(13),w.dithering&&o.enable(14),w.transmission&&o.enable(15),w.sheen&&o.enable(16),w.opaque&&o.enable(17),w.pointsUvs&&o.enable(18),w.decodeVideoTexture&&o.enable(19),w.decodeVideoTextureEmissive&&o.enable(20),w.alphaToCoverage&&o.enable(21),T.push(o.mask)}function y(T){let w=v[T.type],U;if(w){let B=ci[w];U=Wu.clone(B.uniforms)}else U=T.uniforms;return U}function A(T,w){let U;for(let B=0,k=h.length;B<k;B++){let V=h[B];if(V.cacheKey===w){U=V,++U.usedTimes;break}}return U===void 0&&(U=new i1(s,w,T,r),h.push(U)),U}function C(T){if(--T.usedTimes===0){let w=h.indexOf(T);h[w]=h[h.length-1],h.pop(),T.destroy()}}function R(T){l.remove(T)}function D(){l.dispose()}return{getParameters:g,getProgramCacheKey:p,getUniforms:y,acquireProgram:A,releaseProgram:C,releaseShaderCache:R,programs:h,dispose:D}}function a1(){let s=new WeakMap;function t(a){return s.has(a)}function e(a){let o=s.get(a);return o===void 0&&(o={},s.set(a,o)),o}function n(a){s.delete(a)}function i(a,o,l){s.get(a)[o]=l}function r(){s=new WeakMap}return{has:t,get:e,remove:n,update:i,dispose:r}}function o1(s,t){return s.groupOrder!==t.groupOrder?s.groupOrder-t.groupOrder:s.renderOrder!==t.renderOrder?s.renderOrder-t.renderOrder:s.material.id!==t.material.id?s.material.id-t.material.id:s.z!==t.z?s.z-t.z:s.id-t.id}function vf(s,t){return s.groupOrder!==t.groupOrder?s.groupOrder-t.groupOrder:s.renderOrder!==t.renderOrder?s.renderOrder-t.renderOrder:s.z!==t.z?t.z-s.z:s.id-t.id}function xf(){let s=[],t=0,e=[],n=[],i=[];function r(){t=0,e.length=0,n.length=0,i.length=0}function a(u,d,f,v,_,g){let p=s[t];return p===void 0?(p={id:u.id,object:u,geometry:d,material:f,groupOrder:v,renderOrder:u.renderOrder,z:_,group:g},s[t]=p):(p.id=u.id,p.object=u,p.geometry=d,p.material=f,p.groupOrder=v,p.renderOrder=u.renderOrder,p.z=_,p.group=g),t++,p}function o(u,d,f,v,_,g){let p=a(u,d,f,v,_,g);f.transmission>0?n.push(p):f.transparent===!0?i.push(p):e.push(p)}function l(u,d,f,v,_,g){let p=a(u,d,f,v,_,g);f.transmission>0?n.unshift(p):f.transparent===!0?i.unshift(p):e.unshift(p)}function c(u,d){e.length>1&&e.sort(u||o1),n.length>1&&n.sort(d||vf),i.length>1&&i.sort(d||vf)}function h(){for(let u=t,d=s.length;u<d;u++){let f=s[u];if(f.id===null)break;f.id=null,f.object=null,f.geometry=null,f.material=null,f.group=null}}return{opaque:e,transmissive:n,transparent:i,init:r,push:o,unshift:l,finish:h,sort:c}}function l1(){let s=new WeakMap;function t(n,i){let r=s.get(n),a;return r===void 0?(a=new xf,s.set(n,[a])):i>=r.length?(a=new xf,r.push(a)):a=r[i],a}function e(){s=new WeakMap}return{get:t,dispose:e}}function c1(){let s={};return{get:function(t){if(s[t.id]!==void 0)return s[t.id];let e;switch(t.type){case"DirectionalLight":e={direction:new H,color:new Et};break;case"SpotLight":e={position:new H,direction:new H,color:new Et,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":e={position:new H,color:new Et,distance:0,decay:0};break;case"HemisphereLight":e={direction:new H,skyColor:new Et,groundColor:new Et};break;case"RectAreaLight":e={color:new Et,position:new H,halfWidth:new H,halfHeight:new H};break}return s[t.id]=e,e}}}function h1(){let s={};return{get:function(t){if(s[t.id]!==void 0)return s[t.id];let e;switch(t.type){case"DirectionalLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new mt};break;case"SpotLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new mt};break;case"PointLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new mt,shadowCameraNear:1,shadowCameraFar:1e3};break}return s[t.id]=e,e}}}var u1=0;function f1(s,t){return(t.castShadow?2:0)-(s.castShadow?2:0)+(t.map?1:0)-(s.map?1:0)}function d1(s){let t=new c1,e=h1(),n={version:0,hash:{directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1,numLightProbes:-1},ambient:[0,0,0],probe:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0,numLightProbes:0};for(let c=0;c<9;c++)n.probe.push(new H);let i=new H,r=new ge,a=new ge;function o(c){let h=0,u=0,d=0;for(let T=0;T<9;T++)n.probe[T].set(0,0,0);let f=0,v=0,_=0,g=0,p=0,S=0,M=0,y=0,A=0,C=0,R=0;c.sort(f1);for(let T=0,w=c.length;T<w;T++){let U=c[T],B=U.color,k=U.intensity,V=U.distance,Z=U.shadow&&U.shadow.map?U.shadow.map.texture:null;if(U.isAmbientLight)h+=B.r*k,u+=B.g*k,d+=B.b*k;else if(U.isLightProbe){for(let G=0;G<9;G++)n.probe[G].addScaledVector(U.sh.coefficients[G],k);R++}else if(U.isDirectionalLight){let G=t.get(U);if(G.color.copy(U.color).multiplyScalar(U.intensity),U.castShadow){let et=U.shadow,X=e.get(U);X.shadowIntensity=et.intensity,X.shadowBias=et.bias,X.shadowNormalBias=et.normalBias,X.shadowRadius=et.radius,X.shadowMapSize=et.mapSize,n.directionalShadow[f]=X,n.directionalShadowMap[f]=Z,n.directionalShadowMatrix[f]=U.shadow.matrix,S++}n.directional[f]=G,f++}else if(U.isSpotLight){let G=t.get(U);G.position.setFromMatrixPosition(U.matrixWorld),G.color.copy(B).multiplyScalar(k),G.distance=V,G.coneCos=Math.cos(U.angle),G.penumbraCos=Math.cos(U.angle*(1-U.penumbra)),G.decay=U.decay,n.spot[_]=G;let et=U.shadow;if(U.map&&(n.spotLightMap[A]=U.map,A++,et.updateMatrices(U),U.castShadow&&C++),n.spotLightMatrix[_]=et.matrix,U.castShadow){let X=e.get(U);X.shadowIntensity=et.intensity,X.shadowBias=et.bias,X.shadowNormalBias=et.normalBias,X.shadowRadius=et.radius,X.shadowMapSize=et.mapSize,n.spotShadow[_]=X,n.spotShadowMap[_]=Z,y++}_++}else if(U.isRectAreaLight){let G=t.get(U);G.color.copy(B).multiplyScalar(k),G.halfWidth.set(U.width*.5,0,0),G.halfHeight.set(0,U.height*.5,0),n.rectArea[g]=G,g++}else if(U.isPointLight){let G=t.get(U);if(G.color.copy(U.color).multiplyScalar(U.intensity),G.distance=U.distance,G.decay=U.decay,U.castShadow){let et=U.shadow,X=e.get(U);X.shadowIntensity=et.intensity,X.shadowBias=et.bias,X.shadowNormalBias=et.normalBias,X.shadowRadius=et.radius,X.shadowMapSize=et.mapSize,X.shadowCameraNear=et.camera.near,X.shadowCameraFar=et.camera.far,n.pointShadow[v]=X,n.pointShadowMap[v]=Z,n.pointShadowMatrix[v]=U.shadow.matrix,M++}n.point[v]=G,v++}else if(U.isHemisphereLight){let G=t.get(U);G.skyColor.copy(U.color).multiplyScalar(k),G.groundColor.copy(U.groundColor).multiplyScalar(k),n.hemi[p]=G,p++}}g>0&&(s.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=Ot.LTC_FLOAT_1,n.rectAreaLTC2=Ot.LTC_FLOAT_2):(n.rectAreaLTC1=Ot.LTC_HALF_1,n.rectAreaLTC2=Ot.LTC_HALF_2)),n.ambient[0]=h,n.ambient[1]=u,n.ambient[2]=d;let D=n.hash;(D.directionalLength!==f||D.pointLength!==v||D.spotLength!==_||D.rectAreaLength!==g||D.hemiLength!==p||D.numDirectionalShadows!==S||D.numPointShadows!==M||D.numSpotShadows!==y||D.numSpotMaps!==A||D.numLightProbes!==R)&&(n.directional.length=f,n.spot.length=_,n.rectArea.length=g,n.point.length=v,n.hemi.length=p,n.directionalShadow.length=S,n.directionalShadowMap.length=S,n.pointShadow.length=M,n.pointShadowMap.length=M,n.spotShadow.length=y,n.spotShadowMap.length=y,n.directionalShadowMatrix.length=S,n.pointShadowMatrix.length=M,n.spotLightMatrix.length=y+A-C,n.spotLightMap.length=A,n.numSpotLightShadowsWithMaps=C,n.numLightProbes=R,D.directionalLength=f,D.pointLength=v,D.spotLength=_,D.rectAreaLength=g,D.hemiLength=p,D.numDirectionalShadows=S,D.numPointShadows=M,D.numSpotShadows=y,D.numSpotMaps=A,D.numLightProbes=R,n.version=u1++)}function l(c,h){let u=0,d=0,f=0,v=0,_=0,g=h.matrixWorldInverse;for(let p=0,S=c.length;p<S;p++){let M=c[p];if(M.isDirectionalLight){let y=n.directional[u];y.direction.setFromMatrixPosition(M.matrixWorld),i.setFromMatrixPosition(M.target.matrixWorld),y.direction.sub(i),y.direction.transformDirection(g),u++}else if(M.isSpotLight){let y=n.spot[f];y.position.setFromMatrixPosition(M.matrixWorld),y.position.applyMatrix4(g),y.direction.setFromMatrixPosition(M.matrixWorld),i.setFromMatrixPosition(M.target.matrixWorld),y.direction.sub(i),y.direction.transformDirection(g),f++}else if(M.isRectAreaLight){let y=n.rectArea[v];y.position.setFromMatrixPosition(M.matrixWorld),y.position.applyMatrix4(g),a.identity(),r.copy(M.matrixWorld),r.premultiply(g),a.extractRotation(r),y.halfWidth.set(M.width*.5,0,0),y.halfHeight.set(0,M.height*.5,0),y.halfWidth.applyMatrix4(a),y.halfHeight.applyMatrix4(a),v++}else if(M.isPointLight){let y=n.point[d];y.position.setFromMatrixPosition(M.matrixWorld),y.position.applyMatrix4(g),d++}else if(M.isHemisphereLight){let y=n.hemi[_];y.direction.setFromMatrixPosition(M.matrixWorld),y.direction.transformDirection(g),_++}}}return{setup:o,setupView:l,state:n}}function yf(s){let t=new d1(s),e=[],n=[];function i(h){c.camera=h,e.length=0,n.length=0}function r(h){e.push(h)}function a(h){n.push(h)}function o(){t.setup(e)}function l(h){t.setupView(e,h)}let c={lightsArray:e,shadowsArray:n,camera:null,lights:t,transmissionRenderTarget:{}};return{init:i,state:c,setupLights:o,setupLightsView:l,pushLight:r,pushShadow:a}}function p1(s){let t=new WeakMap;function e(i,r=0){let a=t.get(i),o;return a===void 0?(o=new yf(s),t.set(i,[o])):r>=a.length?(o=new yf(s),a.push(o)):o=a[r],o}function n(){t=new WeakMap}return{get:e,dispose:n}}var m1=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,g1=`uniform sampler2D shadow_pass;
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
}`;function v1(s,t,e){let n=new Zs,i=new mt,r=new mt,a=new Te,o=new Io({depthPacking:Lu}),l=new Po,c={},h=e.maxTextureSize,u={[wi]:un,[un]:wi,[Xe]:Xe},d=new be({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new mt},radius:{value:4}},vertexShader:m1,fragmentShader:g1}),f=d.clone();f.defines.HORIZONTAL_PASS=1;let v=new ze;v.setAttribute("position",new Ge(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let _=new ct(v,d),g=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=kc;let p=this.type;this.render=function(C,R,D){if(g.enabled===!1||g.autoUpdate===!1&&g.needsUpdate===!1||C.length===0)return;let T=s.getRenderTarget(),w=s.getActiveCubeFace(),U=s.getActiveMipmapLevel(),B=s.state;B.setBlending(Ci),B.buffers.depth.getReversed()===!0?B.buffers.color.setClear(0,0,0,0):B.buffers.color.setClear(1,1,1,1),B.buffers.depth.setTest(!0),B.setScissorTest(!1);let k=p!==oi&&this.type===oi,V=p===oi&&this.type!==oi;for(let Z=0,G=C.length;Z<G;Z++){let et=C[Z],X=et.shadow;if(X===void 0){console.warn("THREE.WebGLShadowMap:",et,"has no shadow.");continue}if(X.autoUpdate===!1&&X.needsUpdate===!1)continue;i.copy(X.mapSize);let ut=X.getFrameExtents();if(i.multiply(ut),r.copy(X.mapSize),(i.x>h||i.y>h)&&(i.x>h&&(r.x=Math.floor(h/ut.x),i.x=r.x*ut.x,X.mapSize.x=r.x),i.y>h&&(r.y=Math.floor(h/ut.y),i.y=r.y*ut.y,X.mapSize.y=r.y)),X.map===null||k===!0||V===!0){let At=this.type!==oi?{minFilter:Sn,magFilter:Sn}:{};X.map!==null&&X.map.dispose(),X.map=new ln(i.x,i.y,At),X.map.texture.name=et.name+".shadowMap",X.camera.updateProjectionMatrix()}s.setRenderTarget(X.map),s.clear();let ft=X.getViewportCount();for(let At=0;At<ft;At++){let zt=X.getViewport(At);a.set(r.x*zt.x,r.y*zt.y,r.x*zt.z,r.y*zt.w),B.viewport(a),X.updateMatrices(et,At),n=X.getFrustum(),y(R,D,X.camera,et,this.type)}X.isPointLightShadow!==!0&&this.type===oi&&S(X,D),X.needsUpdate=!1}p=this.type,g.needsUpdate=!1,s.setRenderTarget(T,w,U)};function S(C,R){let D=t.update(_);d.defines.VSM_SAMPLES!==C.blurSamples&&(d.defines.VSM_SAMPLES=C.blurSamples,f.defines.VSM_SAMPLES=C.blurSamples,d.needsUpdate=!0,f.needsUpdate=!0),C.mapPass===null&&(C.mapPass=new ln(i.x,i.y)),d.uniforms.shadow_pass.value=C.map.texture,d.uniforms.resolution.value=C.mapSize,d.uniforms.radius.value=C.radius,s.setRenderTarget(C.mapPass),s.clear(),s.renderBufferDirect(R,null,D,d,_,null),f.uniforms.shadow_pass.value=C.mapPass.texture,f.uniforms.resolution.value=C.mapSize,f.uniforms.radius.value=C.radius,s.setRenderTarget(C.map),s.clear(),s.renderBufferDirect(R,null,D,f,_,null)}function M(C,R,D,T){let w=null,U=D.isPointLight===!0?C.customDistanceMaterial:C.customDepthMaterial;if(U!==void 0)w=U;else if(w=D.isPointLight===!0?l:o,s.localClippingEnabled&&R.clipShadows===!0&&Array.isArray(R.clippingPlanes)&&R.clippingPlanes.length!==0||R.displacementMap&&R.displacementScale!==0||R.alphaMap&&R.alphaTest>0||R.map&&R.alphaTest>0||R.alphaToCoverage===!0){let B=w.uuid,k=R.uuid,V=c[B];V===void 0&&(V={},c[B]=V);let Z=V[k];Z===void 0&&(Z=w.clone(),V[k]=Z,R.addEventListener("dispose",A)),w=Z}if(w.visible=R.visible,w.wireframe=R.wireframe,T===oi?w.side=R.shadowSide!==null?R.shadowSide:R.side:w.side=R.shadowSide!==null?R.shadowSide:u[R.side],w.alphaMap=R.alphaMap,w.alphaTest=R.alphaToCoverage===!0?.5:R.alphaTest,w.map=R.map,w.clipShadows=R.clipShadows,w.clippingPlanes=R.clippingPlanes,w.clipIntersection=R.clipIntersection,w.displacementMap=R.displacementMap,w.displacementScale=R.displacementScale,w.displacementBias=R.displacementBias,w.wireframeLinewidth=R.wireframeLinewidth,w.linewidth=R.linewidth,D.isPointLight===!0&&w.isMeshDistanceMaterial===!0){let B=s.properties.get(w);B.light=D}return w}function y(C,R,D,T,w){if(C.visible===!1)return;if(C.layers.test(R.layers)&&(C.isMesh||C.isLine||C.isPoints)&&(C.castShadow||C.receiveShadow&&w===oi)&&(!C.frustumCulled||n.intersectsObject(C))){C.modelViewMatrix.multiplyMatrices(D.matrixWorldInverse,C.matrixWorld);let k=t.update(C),V=C.material;if(Array.isArray(V)){let Z=k.groups;for(let G=0,et=Z.length;G<et;G++){let X=Z[G],ut=V[X.materialIndex];if(ut&&ut.visible){let ft=M(C,ut,T,w);C.onBeforeShadow(s,C,R,D,k,ft,X),s.renderBufferDirect(D,null,k,ft,C,X),C.onAfterShadow(s,C,R,D,k,ft,X)}}}else if(V.visible){let Z=M(C,V,T,w);C.onBeforeShadow(s,C,R,D,k,Z,null),s.renderBufferDirect(D,null,k,Z,C,null),C.onAfterShadow(s,C,R,D,k,Z,null)}}let B=C.children;for(let k=0,V=B.length;k<V;k++)y(B[k],R,D,T,w)}function A(C){C.target.removeEventListener("dispose",A);for(let D in c){let T=c[D],w=C.target.uuid;w in T&&(T[w].dispose(),delete T[w])}}}var x1={[Wo]:Xo,[qo]:$o,[Yo]:Jo,[ss]:Zo,[Xo]:Wo,[$o]:qo,[Jo]:Yo,[Zo]:ss};function y1(s,t){function e(){let z=!1,bt=new Te,Q=null,Ht=new Te(0,0,0,0);return{setMask:function(Mt){Q!==Mt&&!z&&(s.colorMask(Mt,Mt,Mt,Mt),Q=Mt)},setLocked:function(Mt){z=Mt},setClear:function(Mt,ht,Wt,se,Ce){Ce===!0&&(Mt*=se,ht*=se,Wt*=se),bt.set(Mt,ht,Wt,se),Ht.equals(bt)===!1&&(s.clearColor(Mt,ht,Wt,se),Ht.copy(bt))},reset:function(){z=!1,Q=null,Ht.set(-1,0,0,0)}}}function n(){let z=!1,bt=!1,Q=null,Ht=null,Mt=null;return{setReversed:function(ht){if(bt!==ht){let Wt=t.get("EXT_clip_control");ht?Wt.clipControlEXT(Wt.LOWER_LEFT_EXT,Wt.ZERO_TO_ONE_EXT):Wt.clipControlEXT(Wt.LOWER_LEFT_EXT,Wt.NEGATIVE_ONE_TO_ONE_EXT),bt=ht;let se=Mt;Mt=null,this.setClear(se)}},getReversed:function(){return bt},setTest:function(ht){ht?nt(s.DEPTH_TEST):vt(s.DEPTH_TEST)},setMask:function(ht){Q!==ht&&!z&&(s.depthMask(ht),Q=ht)},setFunc:function(ht){if(bt&&(ht=x1[ht]),Ht!==ht){switch(ht){case Wo:s.depthFunc(s.NEVER);break;case Xo:s.depthFunc(s.ALWAYS);break;case qo:s.depthFunc(s.LESS);break;case ss:s.depthFunc(s.LEQUAL);break;case Yo:s.depthFunc(s.EQUAL);break;case Zo:s.depthFunc(s.GEQUAL);break;case $o:s.depthFunc(s.GREATER);break;case Jo:s.depthFunc(s.NOTEQUAL);break;default:s.depthFunc(s.LEQUAL)}Ht=ht}},setLocked:function(ht){z=ht},setClear:function(ht){Mt!==ht&&(bt&&(ht=1-ht),s.clearDepth(ht),Mt=ht)},reset:function(){z=!1,Q=null,Ht=null,Mt=null,bt=!1}}}function i(){let z=!1,bt=null,Q=null,Ht=null,Mt=null,ht=null,Wt=null,se=null,Ce=null;return{setTest:function(Ee){z||(Ee?nt(s.STENCIL_TEST):vt(s.STENCIL_TEST))},setMask:function(Ee){bt!==Ee&&!z&&(s.stencilMask(Ee),bt=Ee)},setFunc:function(Ee,Xn,Fn){(Q!==Ee||Ht!==Xn||Mt!==Fn)&&(s.stencilFunc(Ee,Xn,Fn),Q=Ee,Ht=Xn,Mt=Fn)},setOp:function(Ee,Xn,Fn){(ht!==Ee||Wt!==Xn||se!==Fn)&&(s.stencilOp(Ee,Xn,Fn),ht=Ee,Wt=Xn,se=Fn)},setLocked:function(Ee){z=Ee},setClear:function(Ee){Ce!==Ee&&(s.clearStencil(Ee),Ce=Ee)},reset:function(){z=!1,bt=null,Q=null,Ht=null,Mt=null,ht=null,Wt=null,se=null,Ce=null}}}let r=new e,a=new n,o=new i,l=new WeakMap,c=new WeakMap,h={},u={},d=new WeakMap,f=[],v=null,_=!1,g=null,p=null,S=null,M=null,y=null,A=null,C=null,R=new Et(0,0,0),D=0,T=!1,w=null,U=null,B=null,k=null,V=null,Z=s.getParameter(s.MAX_COMBINED_TEXTURE_IMAGE_UNITS),G=!1,et=0,X=s.getParameter(s.VERSION);X.indexOf("WebGL")!==-1?(et=parseFloat(/^WebGL (\d)/.exec(X)[1]),G=et>=1):X.indexOf("OpenGL ES")!==-1&&(et=parseFloat(/^OpenGL ES (\d)/.exec(X)[1]),G=et>=2);let ut=null,ft={},At=s.getParameter(s.SCISSOR_BOX),zt=s.getParameter(s.VIEWPORT),Kt=new Te().fromArray(At),re=new Te().fromArray(zt);function st(z,bt,Q,Ht){let Mt=new Uint8Array(4),ht=s.createTexture();s.bindTexture(z,ht),s.texParameteri(z,s.TEXTURE_MIN_FILTER,s.NEAREST),s.texParameteri(z,s.TEXTURE_MAG_FILTER,s.NEAREST);for(let Wt=0;Wt<Q;Wt++)z===s.TEXTURE_3D||z===s.TEXTURE_2D_ARRAY?s.texImage3D(bt,0,s.RGBA,1,1,Ht,0,s.RGBA,s.UNSIGNED_BYTE,Mt):s.texImage2D(bt+Wt,0,s.RGBA,1,1,0,s.RGBA,s.UNSIGNED_BYTE,Mt);return ht}let q={};q[s.TEXTURE_2D]=st(s.TEXTURE_2D,s.TEXTURE_2D,1),q[s.TEXTURE_CUBE_MAP]=st(s.TEXTURE_CUBE_MAP,s.TEXTURE_CUBE_MAP_POSITIVE_X,6),q[s.TEXTURE_2D_ARRAY]=st(s.TEXTURE_2D_ARRAY,s.TEXTURE_2D_ARRAY,1,1),q[s.TEXTURE_3D]=st(s.TEXTURE_3D,s.TEXTURE_3D,1,1),r.setClear(0,0,0,1),a.setClear(1),o.setClear(0),nt(s.DEPTH_TEST),a.setFunc(ss),lt(!1),ot(zc),nt(s.CULL_FACE),dt(Ci);function nt(z){h[z]!==!0&&(s.enable(z),h[z]=!0)}function vt(z){h[z]!==!1&&(s.disable(z),h[z]=!1)}function Ft(z,bt){return u[z]!==bt?(s.bindFramebuffer(z,bt),u[z]=bt,z===s.DRAW_FRAMEBUFFER&&(u[s.FRAMEBUFFER]=bt),z===s.FRAMEBUFFER&&(u[s.DRAW_FRAMEBUFFER]=bt),!0):!1}function Bt(z,bt){let Q=f,Ht=!1;if(z){Q=d.get(bt),Q===void 0&&(Q=[],d.set(bt,Q));let Mt=z.textures;if(Q.length!==Mt.length||Q[0]!==s.COLOR_ATTACHMENT0){for(let ht=0,Wt=Mt.length;ht<Wt;ht++)Q[ht]=s.COLOR_ATTACHMENT0+ht;Q.length=Mt.length,Ht=!0}}else Q[0]!==s.BACK&&(Q[0]=s.BACK,Ht=!0);Ht&&s.drawBuffers(Q)}function $t(z){return v!==z?(s.useProgram(z),v=z,!0):!1}let de={[Wi]:s.FUNC_ADD,[su]:s.FUNC_SUBTRACT,[ru]:s.FUNC_REVERSE_SUBTRACT};de[au]=s.MIN,de[ou]=s.MAX;let O={[lu]:s.ZERO,[cu]:s.ONE,[hu]:s.SRC_COLOR,[go]:s.SRC_ALPHA,[gu]:s.SRC_ALPHA_SATURATE,[pu]:s.DST_COLOR,[fu]:s.DST_ALPHA,[uu]:s.ONE_MINUS_SRC_COLOR,[vo]:s.ONE_MINUS_SRC_ALPHA,[mu]:s.ONE_MINUS_DST_COLOR,[du]:s.ONE_MINUS_DST_ALPHA,[vu]:s.CONSTANT_COLOR,[xu]:s.ONE_MINUS_CONSTANT_COLOR,[yu]:s.CONSTANT_ALPHA,[_u]:s.ONE_MINUS_CONSTANT_ALPHA};function dt(z,bt,Q,Ht,Mt,ht,Wt,se,Ce,Ee){if(z===Ci){_===!0&&(vt(s.BLEND),_=!1);return}if(_===!1&&(nt(s.BLEND),_=!0),z!==iu){if(z!==g||Ee!==T){if((p!==Wi||y!==Wi)&&(s.blendEquation(s.FUNC_ADD),p=Wi,y=Wi),Ee)switch(z){case is:s.blendFuncSeparate(s.ONE,s.ONE_MINUS_SRC_ALPHA,s.ONE,s.ONE_MINUS_SRC_ALPHA);break;case en:s.blendFunc(s.ONE,s.ONE);break;case Vc:s.blendFuncSeparate(s.ZERO,s.ONE_MINUS_SRC_COLOR,s.ZERO,s.ONE);break;case oa:s.blendFuncSeparate(s.DST_COLOR,s.ONE_MINUS_SRC_ALPHA,s.ZERO,s.ONE);break;default:console.error("THREE.WebGLState: Invalid blending: ",z);break}else switch(z){case is:s.blendFuncSeparate(s.SRC_ALPHA,s.ONE_MINUS_SRC_ALPHA,s.ONE,s.ONE_MINUS_SRC_ALPHA);break;case en:s.blendFuncSeparate(s.SRC_ALPHA,s.ONE,s.ONE,s.ONE);break;case Vc:console.error("THREE.WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case oa:console.error("THREE.WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:console.error("THREE.WebGLState: Invalid blending: ",z);break}S=null,M=null,A=null,C=null,R.set(0,0,0),D=0,g=z,T=Ee}return}Mt=Mt||bt,ht=ht||Q,Wt=Wt||Ht,(bt!==p||Mt!==y)&&(s.blendEquationSeparate(de[bt],de[Mt]),p=bt,y=Mt),(Q!==S||Ht!==M||ht!==A||Wt!==C)&&(s.blendFuncSeparate(O[Q],O[Ht],O[ht],O[Wt]),S=Q,M=Ht,A=ht,C=Wt),(se.equals(R)===!1||Ce!==D)&&(s.blendColor(se.r,se.g,se.b,Ce),R.copy(se),D=Ce),g=z,T=!1}function at(z,bt){z.side===Xe?vt(s.CULL_FACE):nt(s.CULL_FACE);let Q=z.side===un;bt&&(Q=!Q),lt(Q),z.blending===is&&z.transparent===!1?dt(Ci):dt(z.blending,z.blendEquation,z.blendSrc,z.blendDst,z.blendEquationAlpha,z.blendSrcAlpha,z.blendDstAlpha,z.blendColor,z.blendAlpha,z.premultipliedAlpha),a.setFunc(z.depthFunc),a.setTest(z.depthTest),a.setMask(z.depthWrite),r.setMask(z.colorWrite);let Ht=z.stencilWrite;o.setTest(Ht),Ht&&(o.setMask(z.stencilWriteMask),o.setFunc(z.stencilFunc,z.stencilRef,z.stencilFuncMask),o.setOp(z.stencilFail,z.stencilZFail,z.stencilZPass)),xt(z.polygonOffset,z.polygonOffsetFactor,z.polygonOffsetUnits),z.alphaToCoverage===!0?nt(s.SAMPLE_ALPHA_TO_COVERAGE):vt(s.SAMPLE_ALPHA_TO_COVERAGE)}function lt(z){w!==z&&(z?s.frontFace(s.CW):s.frontFace(s.CCW),w=z)}function ot(z){z!==eu?(nt(s.CULL_FACE),z!==U&&(z===zc?s.cullFace(s.BACK):z===nu?s.cullFace(s.FRONT):s.cullFace(s.FRONT_AND_BACK))):vt(s.CULL_FACE),U=z}function Pt(z){z!==B&&(G&&s.lineWidth(z),B=z)}function xt(z,bt,Q){z?(nt(s.POLYGON_OFFSET_FILL),(k!==bt||V!==Q)&&(s.polygonOffset(bt,Q),k=bt,V=Q)):vt(s.POLYGON_OFFSET_FILL)}function Lt(z){z?nt(s.SCISSOR_TEST):vt(s.SCISSOR_TEST)}function ie(z){z===void 0&&(z=s.TEXTURE0+Z-1),ut!==z&&(s.activeTexture(z),ut=z)}function ee(z,bt,Q){Q===void 0&&(ut===null?Q=s.TEXTURE0+Z-1:Q=ut);let Ht=ft[Q];Ht===void 0&&(Ht={type:void 0,texture:void 0},ft[Q]=Ht),(Ht.type!==z||Ht.texture!==bt)&&(ut!==Q&&(s.activeTexture(Q),ut=Q),s.bindTexture(z,bt||q[z]),Ht.type=z,Ht.texture=bt)}function P(){let z=ft[ut];z!==void 0&&z.type!==void 0&&(s.bindTexture(z.type,null),z.type=void 0,z.texture=void 0)}function b(){try{s.compressedTexImage2D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function $(){try{s.compressedTexImage3D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function tt(){try{s.texSubImage2D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function gt(){try{s.texSubImage3D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function it(){try{s.compressedTexSubImage2D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function kt(){try{s.compressedTexSubImage3D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function Tt(){try{s.texStorage2D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function Vt(){try{s.texStorage3D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function Gt(){try{s.texImage2D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function _t(){try{s.texImage3D(...arguments)}catch(z){console.error("THREE.WebGLState:",z)}}function It(z){Kt.equals(z)===!1&&(s.scissor(z.x,z.y,z.z,z.w),Kt.copy(z))}function Xt(z){re.equals(z)===!1&&(s.viewport(z.x,z.y,z.z,z.w),re.copy(z))}function qt(z,bt){let Q=c.get(bt);Q===void 0&&(Q=new WeakMap,c.set(bt,Q));let Ht=Q.get(z);Ht===void 0&&(Ht=s.getUniformBlockIndex(bt,z.name),Q.set(z,Ht))}function Ut(z,bt){let Ht=c.get(bt).get(z);l.get(bt)!==Ht&&(s.uniformBlockBinding(bt,Ht,z.__bindingPointIndex),l.set(bt,Ht))}function Zt(){s.disable(s.BLEND),s.disable(s.CULL_FACE),s.disable(s.DEPTH_TEST),s.disable(s.POLYGON_OFFSET_FILL),s.disable(s.SCISSOR_TEST),s.disable(s.STENCIL_TEST),s.disable(s.SAMPLE_ALPHA_TO_COVERAGE),s.blendEquation(s.FUNC_ADD),s.blendFunc(s.ONE,s.ZERO),s.blendFuncSeparate(s.ONE,s.ZERO,s.ONE,s.ZERO),s.blendColor(0,0,0,0),s.colorMask(!0,!0,!0,!0),s.clearColor(0,0,0,0),s.depthMask(!0),s.depthFunc(s.LESS),a.setReversed(!1),s.clearDepth(1),s.stencilMask(4294967295),s.stencilFunc(s.ALWAYS,0,4294967295),s.stencilOp(s.KEEP,s.KEEP,s.KEEP),s.clearStencil(0),s.cullFace(s.BACK),s.frontFace(s.CCW),s.polygonOffset(0,0),s.activeTexture(s.TEXTURE0),s.bindFramebuffer(s.FRAMEBUFFER,null),s.bindFramebuffer(s.DRAW_FRAMEBUFFER,null),s.bindFramebuffer(s.READ_FRAMEBUFFER,null),s.useProgram(null),s.lineWidth(1),s.scissor(0,0,s.canvas.width,s.canvas.height),s.viewport(0,0,s.canvas.width,s.canvas.height),h={},ut=null,ft={},u={},d=new WeakMap,f=[],v=null,_=!1,g=null,p=null,S=null,M=null,y=null,A=null,C=null,R=new Et(0,0,0),D=0,T=!1,w=null,U=null,B=null,k=null,V=null,Kt.set(0,0,s.canvas.width,s.canvas.height),re.set(0,0,s.canvas.width,s.canvas.height),r.reset(),a.reset(),o.reset()}return{buffers:{color:r,depth:a,stencil:o},enable:nt,disable:vt,bindFramebuffer:Ft,drawBuffers:Bt,useProgram:$t,setBlending:dt,setMaterial:at,setFlipSided:lt,setCullFace:ot,setLineWidth:Pt,setPolygonOffset:xt,setScissorTest:Lt,activeTexture:ie,bindTexture:ee,unbindTexture:P,compressedTexImage2D:b,compressedTexImage3D:$,texImage2D:Gt,texImage3D:_t,updateUBOMapping:qt,uniformBlockBinding:Ut,texStorage2D:Tt,texStorage3D:Vt,texSubImage2D:tt,texSubImage3D:gt,compressedTexSubImage2D:it,compressedTexSubImage3D:kt,scissor:It,viewport:Xt,reset:Zt}}function _1(s,t,e,n,i,r,a){let o=t.has("WEBGL_multisampled_render_to_texture")?t.get("WEBGL_multisampled_render_to_texture"):null,l=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),c=new mt,h=new WeakMap,u,d=new WeakMap,f=!1;try{f=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function v(P,b){return f?new OffscreenCanvas(P,b):Gs("canvas")}function _(P,b,$){let tt=1,gt=ee(P);if((gt.width>$||gt.height>$)&&(tt=$/Math.max(gt.width,gt.height)),tt<1)if(typeof HTMLImageElement<"u"&&P instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&P instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&P instanceof ImageBitmap||typeof VideoFrame<"u"&&P instanceof VideoFrame){let it=Math.floor(tt*gt.width),kt=Math.floor(tt*gt.height);u===void 0&&(u=v(it,kt));let Tt=b?v(it,kt):u;return Tt.width=it,Tt.height=kt,Tt.getContext("2d").drawImage(P,0,0,it,kt),console.warn("THREE.WebGLRenderer: Texture has been resized from ("+gt.width+"x"+gt.height+") to ("+it+"x"+kt+")."),Tt}else return"data"in P&&console.warn("THREE.WebGLRenderer: Image in DataTexture is too big ("+gt.width+"x"+gt.height+")."),P;return P}function g(P){return P.generateMipmaps}function p(P){s.generateMipmap(P)}function S(P){return P.isWebGLCubeRenderTarget?s.TEXTURE_CUBE_MAP:P.isWebGL3DRenderTarget?s.TEXTURE_3D:P.isWebGLArrayRenderTarget||P.isCompressedArrayTexture?s.TEXTURE_2D_ARRAY:s.TEXTURE_2D}function M(P,b,$,tt,gt=!1){if(P!==null){if(s[P]!==void 0)return s[P];console.warn("THREE.WebGLRenderer: Attempt to use non-existing WebGL internal format '"+P+"'")}let it=b;if(b===s.RED&&($===s.FLOAT&&(it=s.R32F),$===s.HALF_FLOAT&&(it=s.R16F),$===s.UNSIGNED_BYTE&&(it=s.R8)),b===s.RED_INTEGER&&($===s.UNSIGNED_BYTE&&(it=s.R8UI),$===s.UNSIGNED_SHORT&&(it=s.R16UI),$===s.UNSIGNED_INT&&(it=s.R32UI),$===s.BYTE&&(it=s.R8I),$===s.SHORT&&(it=s.R16I),$===s.INT&&(it=s.R32I)),b===s.RG&&($===s.FLOAT&&(it=s.RG32F),$===s.HALF_FLOAT&&(it=s.RG16F),$===s.UNSIGNED_BYTE&&(it=s.RG8)),b===s.RG_INTEGER&&($===s.UNSIGNED_BYTE&&(it=s.RG8UI),$===s.UNSIGNED_SHORT&&(it=s.RG16UI),$===s.UNSIGNED_INT&&(it=s.RG32UI),$===s.BYTE&&(it=s.RG8I),$===s.SHORT&&(it=s.RG16I),$===s.INT&&(it=s.RG32I)),b===s.RGB_INTEGER&&($===s.UNSIGNED_BYTE&&(it=s.RGB8UI),$===s.UNSIGNED_SHORT&&(it=s.RGB16UI),$===s.UNSIGNED_INT&&(it=s.RGB32UI),$===s.BYTE&&(it=s.RGB8I),$===s.SHORT&&(it=s.RGB16I),$===s.INT&&(it=s.RGB32I)),b===s.RGBA_INTEGER&&($===s.UNSIGNED_BYTE&&(it=s.RGBA8UI),$===s.UNSIGNED_SHORT&&(it=s.RGBA16UI),$===s.UNSIGNED_INT&&(it=s.RGBA32UI),$===s.BYTE&&(it=s.RGBA8I),$===s.SHORT&&(it=s.RGBA16I),$===s.INT&&(it=s.RGBA32I)),b===s.RGB&&($===s.UNSIGNED_INT_5_9_9_9_REV&&(it=s.RGB9_E5),$===s.UNSIGNED_INT_10F_11F_11F_REV&&(it=s.R11F_G11F_B10F)),b===s.RGBA){let kt=gt?Ar:_e.getTransfer(tt);$===s.FLOAT&&(it=s.RGBA32F),$===s.HALF_FLOAT&&(it=s.RGBA16F),$===s.UNSIGNED_BYTE&&(it=kt===Ae?s.SRGB8_ALPHA8:s.RGBA8),$===s.UNSIGNED_SHORT_4_4_4_4&&(it=s.RGBA4),$===s.UNSIGNED_SHORT_5_5_5_1&&(it=s.RGB5_A1)}return(it===s.R16F||it===s.R32F||it===s.RG16F||it===s.RG32F||it===s.RGBA16F||it===s.RGBA32F)&&t.get("EXT_color_buffer_float"),it}function y(P,b){let $;return P?b===null||b===li||b===er?$=s.DEPTH24_STENCIL8:b===xn?$=s.DEPTH32F_STENCIL8:b===tr&&($=s.DEPTH24_STENCIL8,console.warn("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):b===null||b===li||b===er?$=s.DEPTH_COMPONENT24:b===xn?$=s.DEPTH_COMPONENT32F:b===tr&&($=s.DEPTH_COMPONENT16),$}function A(P,b){return g(P)===!0||P.isFramebufferTexture&&P.minFilter!==Sn&&P.minFilter!==Ke?Math.log2(Math.max(b.width,b.height))+1:P.mipmaps!==void 0&&P.mipmaps.length>0?P.mipmaps.length:P.isCompressedTexture&&Array.isArray(P.image)?b.mipmaps.length:1}function C(P){let b=P.target;b.removeEventListener("dispose",C),D(b),b.isVideoTexture&&h.delete(b)}function R(P){let b=P.target;b.removeEventListener("dispose",R),w(b)}function D(P){let b=n.get(P);if(b.__webglInit===void 0)return;let $=P.source,tt=d.get($);if(tt){let gt=tt[b.__cacheKey];gt.usedTimes--,gt.usedTimes===0&&T(P),Object.keys(tt).length===0&&d.delete($)}n.remove(P)}function T(P){let b=n.get(P);s.deleteTexture(b.__webglTexture);let $=P.source,tt=d.get($);delete tt[b.__cacheKey],a.memory.textures--}function w(P){let b=n.get(P);if(P.depthTexture&&(P.depthTexture.dispose(),n.remove(P.depthTexture)),P.isWebGLCubeRenderTarget)for(let tt=0;tt<6;tt++){if(Array.isArray(b.__webglFramebuffer[tt]))for(let gt=0;gt<b.__webglFramebuffer[tt].length;gt++)s.deleteFramebuffer(b.__webglFramebuffer[tt][gt]);else s.deleteFramebuffer(b.__webglFramebuffer[tt]);b.__webglDepthbuffer&&s.deleteRenderbuffer(b.__webglDepthbuffer[tt])}else{if(Array.isArray(b.__webglFramebuffer))for(let tt=0;tt<b.__webglFramebuffer.length;tt++)s.deleteFramebuffer(b.__webglFramebuffer[tt]);else s.deleteFramebuffer(b.__webglFramebuffer);if(b.__webglDepthbuffer&&s.deleteRenderbuffer(b.__webglDepthbuffer),b.__webglMultisampledFramebuffer&&s.deleteFramebuffer(b.__webglMultisampledFramebuffer),b.__webglColorRenderbuffer)for(let tt=0;tt<b.__webglColorRenderbuffer.length;tt++)b.__webglColorRenderbuffer[tt]&&s.deleteRenderbuffer(b.__webglColorRenderbuffer[tt]);b.__webglDepthRenderbuffer&&s.deleteRenderbuffer(b.__webglDepthRenderbuffer)}let $=P.textures;for(let tt=0,gt=$.length;tt<gt;tt++){let it=n.get($[tt]);it.__webglTexture&&(s.deleteTexture(it.__webglTexture),a.memory.textures--),n.remove($[tt])}n.remove(P)}let U=0;function B(){U=0}function k(){let P=U;return P>=i.maxTextures&&console.warn("THREE.WebGLTextures: Trying to use "+P+" texture units while this GPU supports only "+i.maxTextures),U+=1,P}function V(P){let b=[];return b.push(P.wrapS),b.push(P.wrapT),b.push(P.wrapR||0),b.push(P.magFilter),b.push(P.minFilter),b.push(P.anisotropy),b.push(P.internalFormat),b.push(P.format),b.push(P.type),b.push(P.generateMipmaps),b.push(P.premultiplyAlpha),b.push(P.flipY),b.push(P.unpackAlignment),b.push(P.colorSpace),b.join()}function Z(P,b){let $=n.get(P);if(P.isVideoTexture&&Lt(P),P.isRenderTargetTexture===!1&&P.isExternalTexture!==!0&&P.version>0&&$.__version!==P.version){let tt=P.image;if(tt===null)console.warn("THREE.WebGLRenderer: Texture marked for update but no image data found.");else if(tt.complete===!1)console.warn("THREE.WebGLRenderer: Texture marked for update but image is incomplete");else{q($,P,b);return}}else P.isExternalTexture&&($.__webglTexture=P.sourceTexture?P.sourceTexture:null);e.bindTexture(s.TEXTURE_2D,$.__webglTexture,s.TEXTURE0+b)}function G(P,b){let $=n.get(P);if(P.isRenderTargetTexture===!1&&P.version>0&&$.__version!==P.version){q($,P,b);return}e.bindTexture(s.TEXTURE_2D_ARRAY,$.__webglTexture,s.TEXTURE0+b)}function et(P,b){let $=n.get(P);if(P.isRenderTargetTexture===!1&&P.version>0&&$.__version!==P.version){q($,P,b);return}e.bindTexture(s.TEXTURE_3D,$.__webglTexture,s.TEXTURE0+b)}function X(P,b){let $=n.get(P);if(P.version>0&&$.__version!==P.version){nt($,P,b);return}e.bindTexture(s.TEXTURE_CUBE_MAP,$.__webglTexture,s.TEXTURE0+b)}let ut={[We]:s.REPEAT,[si]:s.CLAMP_TO_EDGE,[ks]:s.MIRRORED_REPEAT},ft={[Sn]:s.NEAREST,[Iu]:s.NEAREST_MIPMAP_NEAREST,[ca]:s.NEAREST_MIPMAP_LINEAR,[Ke]:s.LINEAR,[Qo]:s.LINEAR_MIPMAP_NEAREST,[Qn]:s.LINEAR_MIPMAP_LINEAR},At={[Uu]:s.NEVER,[zu]:s.ALWAYS,[Nu]:s.LESS,[Qc]:s.LEQUAL,[Fu]:s.EQUAL,[Hu]:s.GEQUAL,[Ou]:s.GREATER,[Bu]:s.NOTEQUAL};function zt(P,b){if(b.type===xn&&t.has("OES_texture_float_linear")===!1&&(b.magFilter===Ke||b.magFilter===Qo||b.magFilter===ca||b.magFilter===Qn||b.minFilter===Ke||b.minFilter===Qo||b.minFilter===ca||b.minFilter===Qn)&&console.warn("THREE.WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device."),s.texParameteri(P,s.TEXTURE_WRAP_S,ut[b.wrapS]),s.texParameteri(P,s.TEXTURE_WRAP_T,ut[b.wrapT]),(P===s.TEXTURE_3D||P===s.TEXTURE_2D_ARRAY)&&s.texParameteri(P,s.TEXTURE_WRAP_R,ut[b.wrapR]),s.texParameteri(P,s.TEXTURE_MAG_FILTER,ft[b.magFilter]),s.texParameteri(P,s.TEXTURE_MIN_FILTER,ft[b.minFilter]),b.compareFunction&&(s.texParameteri(P,s.TEXTURE_COMPARE_MODE,s.COMPARE_REF_TO_TEXTURE),s.texParameteri(P,s.TEXTURE_COMPARE_FUNC,At[b.compareFunction])),t.has("EXT_texture_filter_anisotropic")===!0){if(b.magFilter===Sn||b.minFilter!==ca&&b.minFilter!==Qn||b.type===xn&&t.has("OES_texture_float_linear")===!1)return;if(b.anisotropy>1||n.get(b).__currentAnisotropy){let $=t.get("EXT_texture_filter_anisotropic");s.texParameterf(P,$.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(b.anisotropy,i.getMaxAnisotropy())),n.get(b).__currentAnisotropy=b.anisotropy}}}function Kt(P,b){let $=!1;P.__webglInit===void 0&&(P.__webglInit=!0,b.addEventListener("dispose",C));let tt=b.source,gt=d.get(tt);gt===void 0&&(gt={},d.set(tt,gt));let it=V(b);if(it!==P.__cacheKey){gt[it]===void 0&&(gt[it]={texture:s.createTexture(),usedTimes:0},a.memory.textures++,$=!0),gt[it].usedTimes++;let kt=gt[P.__cacheKey];kt!==void 0&&(gt[P.__cacheKey].usedTimes--,kt.usedTimes===0&&T(b)),P.__cacheKey=it,P.__webglTexture=gt[it].texture}return $}function re(P,b,$){return Math.floor(Math.floor(P/$)/b)}function st(P,b,$,tt){let it=P.updateRanges;if(it.length===0)e.texSubImage2D(s.TEXTURE_2D,0,0,0,b.width,b.height,$,tt,b.data);else{it.sort((_t,It)=>_t.start-It.start);let kt=0;for(let _t=1;_t<it.length;_t++){let It=it[kt],Xt=it[_t],qt=It.start+It.count,Ut=re(Xt.start,b.width,4),Zt=re(It.start,b.width,4);Xt.start<=qt+1&&Ut===Zt&&re(Xt.start+Xt.count-1,b.width,4)===Ut?It.count=Math.max(It.count,Xt.start+Xt.count-It.start):(++kt,it[kt]=Xt)}it.length=kt+1;let Tt=s.getParameter(s.UNPACK_ROW_LENGTH),Vt=s.getParameter(s.UNPACK_SKIP_PIXELS),Gt=s.getParameter(s.UNPACK_SKIP_ROWS);s.pixelStorei(s.UNPACK_ROW_LENGTH,b.width);for(let _t=0,It=it.length;_t<It;_t++){let Xt=it[_t],qt=Math.floor(Xt.start/4),Ut=Math.ceil(Xt.count/4),Zt=qt%b.width,z=Math.floor(qt/b.width),bt=Ut,Q=1;s.pixelStorei(s.UNPACK_SKIP_PIXELS,Zt),s.pixelStorei(s.UNPACK_SKIP_ROWS,z),e.texSubImage2D(s.TEXTURE_2D,0,Zt,z,bt,Q,$,tt,b.data)}P.clearUpdateRanges(),s.pixelStorei(s.UNPACK_ROW_LENGTH,Tt),s.pixelStorei(s.UNPACK_SKIP_PIXELS,Vt),s.pixelStorei(s.UNPACK_SKIP_ROWS,Gt)}}function q(P,b,$){let tt=s.TEXTURE_2D;(b.isDataArrayTexture||b.isCompressedArrayTexture)&&(tt=s.TEXTURE_2D_ARRAY),b.isData3DTexture&&(tt=s.TEXTURE_3D);let gt=Kt(P,b),it=b.source;e.bindTexture(tt,P.__webglTexture,s.TEXTURE0+$);let kt=n.get(it);if(it.version!==kt.__version||gt===!0){e.activeTexture(s.TEXTURE0+$);let Tt=_e.getPrimaries(_e.workingColorSpace),Vt=b.colorSpace===jn?null:_e.getPrimaries(b.colorSpace),Gt=b.colorSpace===jn||Tt===Vt?s.NONE:s.BROWSER_DEFAULT_WEBGL;s.pixelStorei(s.UNPACK_FLIP_Y_WEBGL,b.flipY),s.pixelStorei(s.UNPACK_PREMULTIPLY_ALPHA_WEBGL,b.premultiplyAlpha),s.pixelStorei(s.UNPACK_ALIGNMENT,b.unpackAlignment),s.pixelStorei(s.UNPACK_COLORSPACE_CONVERSION_WEBGL,Gt);let _t=_(b.image,!1,i.maxTextureSize);_t=ie(b,_t);let It=r.convert(b.format,b.colorSpace),Xt=r.convert(b.type),qt=M(b.internalFormat,It,Xt,b.colorSpace,b.isVideoTexture);zt(tt,b);let Ut,Zt=b.mipmaps,z=b.isVideoTexture!==!0,bt=kt.__version===void 0||gt===!0,Q=it.dataReady,Ht=A(b,_t);if(b.isDepthTexture)qt=y(b.format===nr,b.type),bt&&(z?e.texStorage2D(s.TEXTURE_2D,1,qt,_t.width,_t.height):e.texImage2D(s.TEXTURE_2D,0,qt,_t.width,_t.height,0,It,Xt,null));else if(b.isDataTexture)if(Zt.length>0){z&&bt&&e.texStorage2D(s.TEXTURE_2D,Ht,qt,Zt[0].width,Zt[0].height);for(let Mt=0,ht=Zt.length;Mt<ht;Mt++)Ut=Zt[Mt],z?Q&&e.texSubImage2D(s.TEXTURE_2D,Mt,0,0,Ut.width,Ut.height,It,Xt,Ut.data):e.texImage2D(s.TEXTURE_2D,Mt,qt,Ut.width,Ut.height,0,It,Xt,Ut.data);b.generateMipmaps=!1}else z?(bt&&e.texStorage2D(s.TEXTURE_2D,Ht,qt,_t.width,_t.height),Q&&st(b,_t,It,Xt)):e.texImage2D(s.TEXTURE_2D,0,qt,_t.width,_t.height,0,It,Xt,_t.data);else if(b.isCompressedTexture)if(b.isCompressedArrayTexture){z&&bt&&e.texStorage3D(s.TEXTURE_2D_ARRAY,Ht,qt,Zt[0].width,Zt[0].height,_t.depth);for(let Mt=0,ht=Zt.length;Mt<ht;Mt++)if(Ut=Zt[Mt],b.format!==nn)if(It!==null)if(z){if(Q)if(b.layerUpdates.size>0){let Wt=sh(Ut.width,Ut.height,b.format,b.type);for(let se of b.layerUpdates){let Ce=Ut.data.subarray(se*Wt/Ut.data.BYTES_PER_ELEMENT,(se+1)*Wt/Ut.data.BYTES_PER_ELEMENT);e.compressedTexSubImage3D(s.TEXTURE_2D_ARRAY,Mt,0,0,se,Ut.width,Ut.height,1,It,Ce)}b.clearLayerUpdates()}else e.compressedTexSubImage3D(s.TEXTURE_2D_ARRAY,Mt,0,0,0,Ut.width,Ut.height,_t.depth,It,Ut.data)}else e.compressedTexImage3D(s.TEXTURE_2D_ARRAY,Mt,qt,Ut.width,Ut.height,_t.depth,0,Ut.data,0,0);else console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else z?Q&&e.texSubImage3D(s.TEXTURE_2D_ARRAY,Mt,0,0,0,Ut.width,Ut.height,_t.depth,It,Xt,Ut.data):e.texImage3D(s.TEXTURE_2D_ARRAY,Mt,qt,Ut.width,Ut.height,_t.depth,0,It,Xt,Ut.data)}else{z&&bt&&e.texStorage2D(s.TEXTURE_2D,Ht,qt,Zt[0].width,Zt[0].height);for(let Mt=0,ht=Zt.length;Mt<ht;Mt++)Ut=Zt[Mt],b.format!==nn?It!==null?z?Q&&e.compressedTexSubImage2D(s.TEXTURE_2D,Mt,0,0,Ut.width,Ut.height,It,Ut.data):e.compressedTexImage2D(s.TEXTURE_2D,Mt,qt,Ut.width,Ut.height,0,Ut.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):z?Q&&e.texSubImage2D(s.TEXTURE_2D,Mt,0,0,Ut.width,Ut.height,It,Xt,Ut.data):e.texImage2D(s.TEXTURE_2D,Mt,qt,Ut.width,Ut.height,0,It,Xt,Ut.data)}else if(b.isDataArrayTexture)if(z){if(bt&&e.texStorage3D(s.TEXTURE_2D_ARRAY,Ht,qt,_t.width,_t.height,_t.depth),Q)if(b.layerUpdates.size>0){let Mt=sh(_t.width,_t.height,b.format,b.type);for(let ht of b.layerUpdates){let Wt=_t.data.subarray(ht*Mt/_t.data.BYTES_PER_ELEMENT,(ht+1)*Mt/_t.data.BYTES_PER_ELEMENT);e.texSubImage3D(s.TEXTURE_2D_ARRAY,0,0,0,ht,_t.width,_t.height,1,It,Xt,Wt)}b.clearLayerUpdates()}else e.texSubImage3D(s.TEXTURE_2D_ARRAY,0,0,0,0,_t.width,_t.height,_t.depth,It,Xt,_t.data)}else e.texImage3D(s.TEXTURE_2D_ARRAY,0,qt,_t.width,_t.height,_t.depth,0,It,Xt,_t.data);else if(b.isData3DTexture)z?(bt&&e.texStorage3D(s.TEXTURE_3D,Ht,qt,_t.width,_t.height,_t.depth),Q&&e.texSubImage3D(s.TEXTURE_3D,0,0,0,0,_t.width,_t.height,_t.depth,It,Xt,_t.data)):e.texImage3D(s.TEXTURE_3D,0,qt,_t.width,_t.height,_t.depth,0,It,Xt,_t.data);else if(b.isFramebufferTexture){if(bt)if(z)e.texStorage2D(s.TEXTURE_2D,Ht,qt,_t.width,_t.height);else{let Mt=_t.width,ht=_t.height;for(let Wt=0;Wt<Ht;Wt++)e.texImage2D(s.TEXTURE_2D,Wt,qt,Mt,ht,0,It,Xt,null),Mt>>=1,ht>>=1}}else if(Zt.length>0){if(z&&bt){let Mt=ee(Zt[0]);e.texStorage2D(s.TEXTURE_2D,Ht,qt,Mt.width,Mt.height)}for(let Mt=0,ht=Zt.length;Mt<ht;Mt++)Ut=Zt[Mt],z?Q&&e.texSubImage2D(s.TEXTURE_2D,Mt,0,0,It,Xt,Ut):e.texImage2D(s.TEXTURE_2D,Mt,qt,It,Xt,Ut);b.generateMipmaps=!1}else if(z){if(bt){let Mt=ee(_t);e.texStorage2D(s.TEXTURE_2D,Ht,qt,Mt.width,Mt.height)}Q&&e.texSubImage2D(s.TEXTURE_2D,0,0,0,It,Xt,_t)}else e.texImage2D(s.TEXTURE_2D,0,qt,It,Xt,_t);g(b)&&p(tt),kt.__version=it.version,b.onUpdate&&b.onUpdate(b)}P.__version=b.version}function nt(P,b,$){if(b.image.length!==6)return;let tt=Kt(P,b),gt=b.source;e.bindTexture(s.TEXTURE_CUBE_MAP,P.__webglTexture,s.TEXTURE0+$);let it=n.get(gt);if(gt.version!==it.__version||tt===!0){e.activeTexture(s.TEXTURE0+$);let kt=_e.getPrimaries(_e.workingColorSpace),Tt=b.colorSpace===jn?null:_e.getPrimaries(b.colorSpace),Vt=b.colorSpace===jn||kt===Tt?s.NONE:s.BROWSER_DEFAULT_WEBGL;s.pixelStorei(s.UNPACK_FLIP_Y_WEBGL,b.flipY),s.pixelStorei(s.UNPACK_PREMULTIPLY_ALPHA_WEBGL,b.premultiplyAlpha),s.pixelStorei(s.UNPACK_ALIGNMENT,b.unpackAlignment),s.pixelStorei(s.UNPACK_COLORSPACE_CONVERSION_WEBGL,Vt);let Gt=b.isCompressedTexture||b.image[0].isCompressedTexture,_t=b.image[0]&&b.image[0].isDataTexture,It=[];for(let ht=0;ht<6;ht++)!Gt&&!_t?It[ht]=_(b.image[ht],!0,i.maxCubemapSize):It[ht]=_t?b.image[ht].image:b.image[ht],It[ht]=ie(b,It[ht]);let Xt=It[0],qt=r.convert(b.format,b.colorSpace),Ut=r.convert(b.type),Zt=M(b.internalFormat,qt,Ut,b.colorSpace),z=b.isVideoTexture!==!0,bt=it.__version===void 0||tt===!0,Q=gt.dataReady,Ht=A(b,Xt);zt(s.TEXTURE_CUBE_MAP,b);let Mt;if(Gt){z&&bt&&e.texStorage2D(s.TEXTURE_CUBE_MAP,Ht,Zt,Xt.width,Xt.height);for(let ht=0;ht<6;ht++){Mt=It[ht].mipmaps;for(let Wt=0;Wt<Mt.length;Wt++){let se=Mt[Wt];b.format!==nn?qt!==null?z?Q&&e.compressedTexSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ht,Wt,0,0,se.width,se.height,qt,se.data):e.compressedTexImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ht,Wt,Zt,se.width,se.height,0,se.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):z?Q&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ht,Wt,0,0,se.width,se.height,qt,Ut,se.data):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ht,Wt,Zt,se.width,se.height,0,qt,Ut,se.data)}}}else{if(Mt=b.mipmaps,z&&bt){Mt.length>0&&Ht++;let ht=ee(It[0]);e.texStorage2D(s.TEXTURE_CUBE_MAP,Ht,Zt,ht.width,ht.height)}for(let ht=0;ht<6;ht++)if(_t){z?Q&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ht,0,0,0,It[ht].width,It[ht].height,qt,Ut,It[ht].data):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ht,0,Zt,It[ht].width,It[ht].height,0,qt,Ut,It[ht].data);for(let Wt=0;Wt<Mt.length;Wt++){let Ce=Mt[Wt].image[ht].image;z?Q&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ht,Wt+1,0,0,Ce.width,Ce.height,qt,Ut,Ce.data):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ht,Wt+1,Zt,Ce.width,Ce.height,0,qt,Ut,Ce.data)}}else{z?Q&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ht,0,0,0,qt,Ut,It[ht]):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ht,0,Zt,qt,Ut,It[ht]);for(let Wt=0;Wt<Mt.length;Wt++){let se=Mt[Wt];z?Q&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ht,Wt+1,0,0,qt,Ut,se.image[ht]):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ht,Wt+1,Zt,qt,Ut,se.image[ht])}}}g(b)&&p(s.TEXTURE_CUBE_MAP),it.__version=gt.version,b.onUpdate&&b.onUpdate(b)}P.__version=b.version}function vt(P,b,$,tt,gt,it){let kt=r.convert($.format,$.colorSpace),Tt=r.convert($.type),Vt=M($.internalFormat,kt,Tt,$.colorSpace),Gt=n.get(b),_t=n.get($);if(_t.__renderTarget=b,!Gt.__hasExternalTextures){let It=Math.max(1,b.width>>it),Xt=Math.max(1,b.height>>it);gt===s.TEXTURE_3D||gt===s.TEXTURE_2D_ARRAY?e.texImage3D(gt,it,Vt,It,Xt,b.depth,0,kt,Tt,null):e.texImage2D(gt,it,Vt,It,Xt,0,kt,Tt,null)}e.bindFramebuffer(s.FRAMEBUFFER,P),xt(b)?o.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,tt,gt,_t.__webglTexture,0,Pt(b)):(gt===s.TEXTURE_2D||gt>=s.TEXTURE_CUBE_MAP_POSITIVE_X&&gt<=s.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&s.framebufferTexture2D(s.FRAMEBUFFER,tt,gt,_t.__webglTexture,it),e.bindFramebuffer(s.FRAMEBUFFER,null)}function Ft(P,b,$){if(s.bindRenderbuffer(s.RENDERBUFFER,P),b.depthBuffer){let tt=b.depthTexture,gt=tt&&tt.isDepthTexture?tt.type:null,it=y(b.stencilBuffer,gt),kt=b.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,Tt=Pt(b);xt(b)?o.renderbufferStorageMultisampleEXT(s.RENDERBUFFER,Tt,it,b.width,b.height):$?s.renderbufferStorageMultisample(s.RENDERBUFFER,Tt,it,b.width,b.height):s.renderbufferStorage(s.RENDERBUFFER,it,b.width,b.height),s.framebufferRenderbuffer(s.FRAMEBUFFER,kt,s.RENDERBUFFER,P)}else{let tt=b.textures;for(let gt=0;gt<tt.length;gt++){let it=tt[gt],kt=r.convert(it.format,it.colorSpace),Tt=r.convert(it.type),Vt=M(it.internalFormat,kt,Tt,it.colorSpace),Gt=Pt(b);$&&xt(b)===!1?s.renderbufferStorageMultisample(s.RENDERBUFFER,Gt,Vt,b.width,b.height):xt(b)?o.renderbufferStorageMultisampleEXT(s.RENDERBUFFER,Gt,Vt,b.width,b.height):s.renderbufferStorage(s.RENDERBUFFER,Vt,b.width,b.height)}}s.bindRenderbuffer(s.RENDERBUFFER,null)}function Bt(P,b){if(b&&b.isWebGLCubeRenderTarget)throw new Error("Depth Texture with cube render targets is not supported");if(e.bindFramebuffer(s.FRAMEBUFFER,P),!(b.depthTexture&&b.depthTexture.isDepthTexture))throw new Error("renderTarget.depthTexture must be an instance of THREE.DepthTexture");let tt=n.get(b.depthTexture);tt.__renderTarget=b,(!tt.__webglTexture||b.depthTexture.image.width!==b.width||b.depthTexture.image.height!==b.height)&&(b.depthTexture.image.width=b.width,b.depthTexture.image.height=b.height,b.depthTexture.needsUpdate=!0),Z(b.depthTexture,0);let gt=tt.__webglTexture,it=Pt(b);if(b.depthTexture.format===Vs)xt(b)?o.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,s.DEPTH_ATTACHMENT,s.TEXTURE_2D,gt,0,it):s.framebufferTexture2D(s.FRAMEBUFFER,s.DEPTH_ATTACHMENT,s.TEXTURE_2D,gt,0);else if(b.depthTexture.format===nr)xt(b)?o.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,s.DEPTH_STENCIL_ATTACHMENT,s.TEXTURE_2D,gt,0,it):s.framebufferTexture2D(s.FRAMEBUFFER,s.DEPTH_STENCIL_ATTACHMENT,s.TEXTURE_2D,gt,0);else throw new Error("Unknown depthTexture format")}function $t(P){let b=n.get(P),$=P.isWebGLCubeRenderTarget===!0;if(b.__boundDepthTexture!==P.depthTexture){let tt=P.depthTexture;if(b.__depthDisposeCallback&&b.__depthDisposeCallback(),tt){let gt=()=>{delete b.__boundDepthTexture,delete b.__depthDisposeCallback,tt.removeEventListener("dispose",gt)};tt.addEventListener("dispose",gt),b.__depthDisposeCallback=gt}b.__boundDepthTexture=tt}if(P.depthTexture&&!b.__autoAllocateDepthBuffer){if($)throw new Error("target.depthTexture not supported in Cube render targets");let tt=P.texture.mipmaps;tt&&tt.length>0?Bt(b.__webglFramebuffer[0],P):Bt(b.__webglFramebuffer,P)}else if($){b.__webglDepthbuffer=[];for(let tt=0;tt<6;tt++)if(e.bindFramebuffer(s.FRAMEBUFFER,b.__webglFramebuffer[tt]),b.__webglDepthbuffer[tt]===void 0)b.__webglDepthbuffer[tt]=s.createRenderbuffer(),Ft(b.__webglDepthbuffer[tt],P,!1);else{let gt=P.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,it=b.__webglDepthbuffer[tt];s.bindRenderbuffer(s.RENDERBUFFER,it),s.framebufferRenderbuffer(s.FRAMEBUFFER,gt,s.RENDERBUFFER,it)}}else{let tt=P.texture.mipmaps;if(tt&&tt.length>0?e.bindFramebuffer(s.FRAMEBUFFER,b.__webglFramebuffer[0]):e.bindFramebuffer(s.FRAMEBUFFER,b.__webglFramebuffer),b.__webglDepthbuffer===void 0)b.__webglDepthbuffer=s.createRenderbuffer(),Ft(b.__webglDepthbuffer,P,!1);else{let gt=P.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,it=b.__webglDepthbuffer;s.bindRenderbuffer(s.RENDERBUFFER,it),s.framebufferRenderbuffer(s.FRAMEBUFFER,gt,s.RENDERBUFFER,it)}}e.bindFramebuffer(s.FRAMEBUFFER,null)}function de(P,b,$){let tt=n.get(P);b!==void 0&&vt(tt.__webglFramebuffer,P,P.texture,s.COLOR_ATTACHMENT0,s.TEXTURE_2D,0),$!==void 0&&$t(P)}function O(P){let b=P.texture,$=n.get(P),tt=n.get(b);P.addEventListener("dispose",R);let gt=P.textures,it=P.isWebGLCubeRenderTarget===!0,kt=gt.length>1;if(kt||(tt.__webglTexture===void 0&&(tt.__webglTexture=s.createTexture()),tt.__version=b.version,a.memory.textures++),it){$.__webglFramebuffer=[];for(let Tt=0;Tt<6;Tt++)if(b.mipmaps&&b.mipmaps.length>0){$.__webglFramebuffer[Tt]=[];for(let Vt=0;Vt<b.mipmaps.length;Vt++)$.__webglFramebuffer[Tt][Vt]=s.createFramebuffer()}else $.__webglFramebuffer[Tt]=s.createFramebuffer()}else{if(b.mipmaps&&b.mipmaps.length>0){$.__webglFramebuffer=[];for(let Tt=0;Tt<b.mipmaps.length;Tt++)$.__webglFramebuffer[Tt]=s.createFramebuffer()}else $.__webglFramebuffer=s.createFramebuffer();if(kt)for(let Tt=0,Vt=gt.length;Tt<Vt;Tt++){let Gt=n.get(gt[Tt]);Gt.__webglTexture===void 0&&(Gt.__webglTexture=s.createTexture(),a.memory.textures++)}if(P.samples>0&&xt(P)===!1){$.__webglMultisampledFramebuffer=s.createFramebuffer(),$.__webglColorRenderbuffer=[],e.bindFramebuffer(s.FRAMEBUFFER,$.__webglMultisampledFramebuffer);for(let Tt=0;Tt<gt.length;Tt++){let Vt=gt[Tt];$.__webglColorRenderbuffer[Tt]=s.createRenderbuffer(),s.bindRenderbuffer(s.RENDERBUFFER,$.__webglColorRenderbuffer[Tt]);let Gt=r.convert(Vt.format,Vt.colorSpace),_t=r.convert(Vt.type),It=M(Vt.internalFormat,Gt,_t,Vt.colorSpace,P.isXRRenderTarget===!0),Xt=Pt(P);s.renderbufferStorageMultisample(s.RENDERBUFFER,Xt,It,P.width,P.height),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+Tt,s.RENDERBUFFER,$.__webglColorRenderbuffer[Tt])}s.bindRenderbuffer(s.RENDERBUFFER,null),P.depthBuffer&&($.__webglDepthRenderbuffer=s.createRenderbuffer(),Ft($.__webglDepthRenderbuffer,P,!0)),e.bindFramebuffer(s.FRAMEBUFFER,null)}}if(it){e.bindTexture(s.TEXTURE_CUBE_MAP,tt.__webglTexture),zt(s.TEXTURE_CUBE_MAP,b);for(let Tt=0;Tt<6;Tt++)if(b.mipmaps&&b.mipmaps.length>0)for(let Vt=0;Vt<b.mipmaps.length;Vt++)vt($.__webglFramebuffer[Tt][Vt],P,b,s.COLOR_ATTACHMENT0,s.TEXTURE_CUBE_MAP_POSITIVE_X+Tt,Vt);else vt($.__webglFramebuffer[Tt],P,b,s.COLOR_ATTACHMENT0,s.TEXTURE_CUBE_MAP_POSITIVE_X+Tt,0);g(b)&&p(s.TEXTURE_CUBE_MAP),e.unbindTexture()}else if(kt){for(let Tt=0,Vt=gt.length;Tt<Vt;Tt++){let Gt=gt[Tt],_t=n.get(Gt),It=s.TEXTURE_2D;(P.isWebGL3DRenderTarget||P.isWebGLArrayRenderTarget)&&(It=P.isWebGL3DRenderTarget?s.TEXTURE_3D:s.TEXTURE_2D_ARRAY),e.bindTexture(It,_t.__webglTexture),zt(It,Gt),vt($.__webglFramebuffer,P,Gt,s.COLOR_ATTACHMENT0+Tt,It,0),g(Gt)&&p(It)}e.unbindTexture()}else{let Tt=s.TEXTURE_2D;if((P.isWebGL3DRenderTarget||P.isWebGLArrayRenderTarget)&&(Tt=P.isWebGL3DRenderTarget?s.TEXTURE_3D:s.TEXTURE_2D_ARRAY),e.bindTexture(Tt,tt.__webglTexture),zt(Tt,b),b.mipmaps&&b.mipmaps.length>0)for(let Vt=0;Vt<b.mipmaps.length;Vt++)vt($.__webglFramebuffer[Vt],P,b,s.COLOR_ATTACHMENT0,Tt,Vt);else vt($.__webglFramebuffer,P,b,s.COLOR_ATTACHMENT0,Tt,0);g(b)&&p(Tt),e.unbindTexture()}P.depthBuffer&&$t(P)}function dt(P){let b=P.textures;for(let $=0,tt=b.length;$<tt;$++){let gt=b[$];if(g(gt)){let it=S(P),kt=n.get(gt).__webglTexture;e.bindTexture(it,kt),p(it),e.unbindTexture()}}}let at=[],lt=[];function ot(P){if(P.samples>0){if(xt(P)===!1){let b=P.textures,$=P.width,tt=P.height,gt=s.COLOR_BUFFER_BIT,it=P.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,kt=n.get(P),Tt=b.length>1;if(Tt)for(let Gt=0;Gt<b.length;Gt++)e.bindFramebuffer(s.FRAMEBUFFER,kt.__webglMultisampledFramebuffer),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+Gt,s.RENDERBUFFER,null),e.bindFramebuffer(s.FRAMEBUFFER,kt.__webglFramebuffer),s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0+Gt,s.TEXTURE_2D,null,0);e.bindFramebuffer(s.READ_FRAMEBUFFER,kt.__webglMultisampledFramebuffer);let Vt=P.texture.mipmaps;Vt&&Vt.length>0?e.bindFramebuffer(s.DRAW_FRAMEBUFFER,kt.__webglFramebuffer[0]):e.bindFramebuffer(s.DRAW_FRAMEBUFFER,kt.__webglFramebuffer);for(let Gt=0;Gt<b.length;Gt++){if(P.resolveDepthBuffer&&(P.depthBuffer&&(gt|=s.DEPTH_BUFFER_BIT),P.stencilBuffer&&P.resolveStencilBuffer&&(gt|=s.STENCIL_BUFFER_BIT)),Tt){s.framebufferRenderbuffer(s.READ_FRAMEBUFFER,s.COLOR_ATTACHMENT0,s.RENDERBUFFER,kt.__webglColorRenderbuffer[Gt]);let _t=n.get(b[Gt]).__webglTexture;s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0,s.TEXTURE_2D,_t,0)}s.blitFramebuffer(0,0,$,tt,0,0,$,tt,gt,s.NEAREST),l===!0&&(at.length=0,lt.length=0,at.push(s.COLOR_ATTACHMENT0+Gt),P.depthBuffer&&P.resolveDepthBuffer===!1&&(at.push(it),lt.push(it),s.invalidateFramebuffer(s.DRAW_FRAMEBUFFER,lt)),s.invalidateFramebuffer(s.READ_FRAMEBUFFER,at))}if(e.bindFramebuffer(s.READ_FRAMEBUFFER,null),e.bindFramebuffer(s.DRAW_FRAMEBUFFER,null),Tt)for(let Gt=0;Gt<b.length;Gt++){e.bindFramebuffer(s.FRAMEBUFFER,kt.__webglMultisampledFramebuffer),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+Gt,s.RENDERBUFFER,kt.__webglColorRenderbuffer[Gt]);let _t=n.get(b[Gt]).__webglTexture;e.bindFramebuffer(s.FRAMEBUFFER,kt.__webglFramebuffer),s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0+Gt,s.TEXTURE_2D,_t,0)}e.bindFramebuffer(s.DRAW_FRAMEBUFFER,kt.__webglMultisampledFramebuffer)}else if(P.depthBuffer&&P.resolveDepthBuffer===!1&&l){let b=P.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT;s.invalidateFramebuffer(s.DRAW_FRAMEBUFFER,[b])}}}function Pt(P){return Math.min(i.maxSamples,P.samples)}function xt(P){let b=n.get(P);return P.samples>0&&t.has("WEBGL_multisampled_render_to_texture")===!0&&b.__useRenderToTexture!==!1}function Lt(P){let b=a.render.frame;h.get(P)!==b&&(h.set(P,b),P.update())}function ie(P,b){let $=P.colorSpace,tt=P.format,gt=P.type;return P.isCompressedTexture===!0||P.isVideoTexture===!0||$!==hn&&$!==jn&&(_e.getTransfer($)===Ae?(tt!==nn||gt!==Dn)&&console.warn("THREE.WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):console.error("THREE.WebGLTextures: Unsupported texture color space:",$)),b}function ee(P){return typeof HTMLImageElement<"u"&&P instanceof HTMLImageElement?(c.width=P.naturalWidth||P.width,c.height=P.naturalHeight||P.height):typeof VideoFrame<"u"&&P instanceof VideoFrame?(c.width=P.displayWidth,c.height=P.displayHeight):(c.width=P.width,c.height=P.height),c}this.allocateTextureUnit=k,this.resetTextureUnits=B,this.setTexture2D=Z,this.setTexture2DArray=G,this.setTexture3D=et,this.setTextureCube=X,this.rebindTextures=de,this.setupRenderTarget=O,this.updateRenderTargetMipmap=dt,this.updateMultisampleRenderTarget=ot,this.setupDepthRenderbuffer=$t,this.setupFrameBufferTexture=vt,this.useMultisampledRTT=xt}function M1(s,t){function e(n,i=jn){let r,a=_e.getTransfer(i);if(n===Dn)return s.UNSIGNED_BYTE;if(n===tl)return s.UNSIGNED_SHORT_4_4_4_4;if(n===el)return s.UNSIGNED_SHORT_5_5_5_1;if(n===Yc)return s.UNSIGNED_INT_5_9_9_9_REV;if(n===Zc)return s.UNSIGNED_INT_10F_11F_11F_REV;if(n===Xc)return s.BYTE;if(n===qc)return s.SHORT;if(n===tr)return s.UNSIGNED_SHORT;if(n===jo)return s.INT;if(n===li)return s.UNSIGNED_INT;if(n===xn)return s.FLOAT;if(n===bn)return s.HALF_FLOAT;if(n===$c)return s.ALPHA;if(n===Jc)return s.RGB;if(n===nn)return s.RGBA;if(n===Vs)return s.DEPTH_COMPONENT;if(n===nr)return s.DEPTH_STENCIL;if(n===Ii)return s.RED;if(n===nl)return s.RED_INTEGER;if(n===Pi)return s.RG;if(n===il)return s.RG_INTEGER;if(n===sl)return s.RGBA_INTEGER;if(n===ha||n===ua||n===fa||n===da)if(a===Ae)if(r=t.get("WEBGL_compressed_texture_s3tc_srgb"),r!==null){if(n===ha)return r.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===ua)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===fa)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===da)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(r=t.get("WEBGL_compressed_texture_s3tc"),r!==null){if(n===ha)return r.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===ua)return r.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===fa)return r.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===da)return r.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===rl||n===al||n===ol||n===ll)if(r=t.get("WEBGL_compressed_texture_pvrtc"),r!==null){if(n===rl)return r.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===al)return r.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===ol)return r.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===ll)return r.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===cl||n===hl||n===ul)if(r=t.get("WEBGL_compressed_texture_etc"),r!==null){if(n===cl||n===hl)return a===Ae?r.COMPRESSED_SRGB8_ETC2:r.COMPRESSED_RGB8_ETC2;if(n===ul)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:r.COMPRESSED_RGBA8_ETC2_EAC}else return null;if(n===fl||n===dl||n===pl||n===ml||n===gl||n===vl||n===xl||n===yl||n===_l||n===Ml||n===Sl||n===El||n===wl||n===bl)if(r=t.get("WEBGL_compressed_texture_astc"),r!==null){if(n===fl)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:r.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===dl)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:r.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===pl)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:r.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===ml)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:r.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===gl)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:r.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===vl)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:r.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===xl)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:r.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===yl)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:r.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===_l)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:r.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===Ml)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:r.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===Sl)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:r.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===El)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:r.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===wl)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:r.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===bl)return a===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:r.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===Tl||n===Al||n===Rl)if(r=t.get("EXT_texture_compression_bptc"),r!==null){if(n===Tl)return a===Ae?r.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:r.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===Al)return r.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===Rl)return r.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===Cl||n===Il||n===Pl||n===Ll)if(r=t.get("EXT_texture_compression_rgtc"),r!==null){if(n===Cl)return r.COMPRESSED_RED_RGTC1_EXT;if(n===Il)return r.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===Pl)return r.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===Ll)return r.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===er?s.UNSIGNED_INT_24_8:s[n]!==void 0?s[n]:null}return{convert:e}}var S1=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,E1=`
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

}`,vh=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(t,e){if(this.texture===null){let n=new Br(t.texture);(t.depthNear!==e.depthNear||t.depthFar!==e.depthFar)&&(this.depthNear=t.depthNear,this.depthFar=t.depthFar),this.texture=n}}getMesh(t){if(this.texture!==null&&this.mesh===null){let e=t.cameras[0].viewport,n=new be({vertexShader:S1,fragmentShader:E1,uniforms:{depthColor:{value:this.texture},depthWidth:{value:e.z},depthHeight:{value:e.w}}});this.mesh=new ct(new ce(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},xh=class extends bi{constructor(t,e){super();let n=this,i=null,r=1,a=null,o="local-floor",l=1,c=null,h=null,u=null,d=null,f=null,v=null,_=typeof XRWebGLBinding<"u",g=new vh,p={},S=e.getContextAttributes(),M=null,y=null,A=[],C=[],R=new mt,D=null,T=new on;T.viewport=new Te;let w=new on;w.viewport=new Te;let U=[T,w],B=new Vo,k=null,V=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(q){let nt=A[q];return nt===void 0&&(nt=new Ys,A[q]=nt),nt.getTargetRaySpace()},this.getControllerGrip=function(q){let nt=A[q];return nt===void 0&&(nt=new Ys,A[q]=nt),nt.getGripSpace()},this.getHand=function(q){let nt=A[q];return nt===void 0&&(nt=new Ys,A[q]=nt),nt.getHandSpace()};function Z(q){let nt=C.indexOf(q.inputSource);if(nt===-1)return;let vt=A[nt];vt!==void 0&&(vt.update(q.inputSource,q.frame,c||a),vt.dispatchEvent({type:q.type,data:q.inputSource}))}function G(){i.removeEventListener("select",Z),i.removeEventListener("selectstart",Z),i.removeEventListener("selectend",Z),i.removeEventListener("squeeze",Z),i.removeEventListener("squeezestart",Z),i.removeEventListener("squeezeend",Z),i.removeEventListener("end",G),i.removeEventListener("inputsourceschange",et);for(let q=0;q<A.length;q++){let nt=C[q];nt!==null&&(C[q]=null,A[q].disconnect(nt))}k=null,V=null,g.reset();for(let q in p)delete p[q];t.setRenderTarget(M),f=null,d=null,u=null,i=null,y=null,st.stop(),n.isPresenting=!1,t.setPixelRatio(D),t.setSize(R.width,R.height,!1),n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(q){r=q,n.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(q){o=q,n.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return c||a},this.setReferenceSpace=function(q){c=q},this.getBaseLayer=function(){return d!==null?d:f},this.getBinding=function(){return u===null&&_&&(u=new XRWebGLBinding(i,e)),u},this.getFrame=function(){return v},this.getSession=function(){return i},this.setSession=async function(q){if(i=q,i!==null){if(M=t.getRenderTarget(),i.addEventListener("select",Z),i.addEventListener("selectstart",Z),i.addEventListener("selectend",Z),i.addEventListener("squeeze",Z),i.addEventListener("squeezestart",Z),i.addEventListener("squeezeend",Z),i.addEventListener("end",G),i.addEventListener("inputsourceschange",et),S.xrCompatible!==!0&&await e.makeXRCompatible(),D=t.getPixelRatio(),t.getSize(R),_&&"createProjectionLayer"in XRWebGLBinding.prototype){let vt=null,Ft=null,Bt=null;S.depth&&(Bt=S.stencil?e.DEPTH24_STENCIL8:e.DEPTH_COMPONENT24,vt=S.stencil?nr:Vs,Ft=S.stencil?er:li);let $t={colorFormat:e.RGBA8,depthFormat:Bt,scaleFactor:r};u=this.getBinding(),d=u.createProjectionLayer($t),i.updateRenderState({layers:[d]}),t.setPixelRatio(1),t.setSize(d.textureWidth,d.textureHeight,!1),y=new ln(d.textureWidth,d.textureHeight,{format:nn,type:Dn,depthTexture:new as(d.textureWidth,d.textureHeight,Ft,void 0,void 0,void 0,void 0,void 0,void 0,vt),stencilBuffer:S.stencil,colorSpace:t.outputColorSpace,samples:S.antialias?4:0,resolveDepthBuffer:d.ignoreDepthValues===!1,resolveStencilBuffer:d.ignoreDepthValues===!1})}else{let vt={antialias:S.antialias,alpha:!0,depth:S.depth,stencil:S.stencil,framebufferScaleFactor:r};f=new XRWebGLLayer(i,e,vt),i.updateRenderState({baseLayer:f}),t.setPixelRatio(1),t.setSize(f.framebufferWidth,f.framebufferHeight,!1),y=new ln(f.framebufferWidth,f.framebufferHeight,{format:nn,type:Dn,colorSpace:t.outputColorSpace,stencilBuffer:S.stencil,resolveDepthBuffer:f.ignoreDepthValues===!1,resolveStencilBuffer:f.ignoreDepthValues===!1})}y.isXRRenderTarget=!0,this.setFoveation(l),c=null,a=await i.requestReferenceSpace(o),st.setContext(i),st.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(i!==null)return i.environmentBlendMode},this.getDepthTexture=function(){return g.getDepthTexture()};function et(q){for(let nt=0;nt<q.removed.length;nt++){let vt=q.removed[nt],Ft=C.indexOf(vt);Ft>=0&&(C[Ft]=null,A[Ft].disconnect(vt))}for(let nt=0;nt<q.added.length;nt++){let vt=q.added[nt],Ft=C.indexOf(vt);if(Ft===-1){for(let $t=0;$t<A.length;$t++)if($t>=C.length){C.push(vt),Ft=$t;break}else if(C[$t]===null){C[$t]=vt,Ft=$t;break}if(Ft===-1)break}let Bt=A[Ft];Bt&&Bt.connect(vt)}}let X=new H,ut=new H;function ft(q,nt,vt){X.setFromMatrixPosition(nt.matrixWorld),ut.setFromMatrixPosition(vt.matrixWorld);let Ft=X.distanceTo(ut),Bt=nt.projectionMatrix.elements,$t=vt.projectionMatrix.elements,de=Bt[14]/(Bt[10]-1),O=Bt[14]/(Bt[10]+1),dt=(Bt[9]+1)/Bt[5],at=(Bt[9]-1)/Bt[5],lt=(Bt[8]-1)/Bt[0],ot=($t[8]+1)/$t[0],Pt=de*lt,xt=de*ot,Lt=Ft/(-lt+ot),ie=Lt*-lt;if(nt.matrixWorld.decompose(q.position,q.quaternion,q.scale),q.translateX(ie),q.translateZ(Lt),q.matrixWorld.compose(q.position,q.quaternion,q.scale),q.matrixWorldInverse.copy(q.matrixWorld).invert(),Bt[10]===-1)q.projectionMatrix.copy(nt.projectionMatrix),q.projectionMatrixInverse.copy(nt.projectionMatrixInverse);else{let ee=de+Lt,P=O+Lt,b=Pt-ie,$=xt+(Ft-ie),tt=dt*O/P*ee,gt=at*O/P*ee;q.projectionMatrix.makePerspective(b,$,tt,gt,ee,P),q.projectionMatrixInverse.copy(q.projectionMatrix).invert()}}function At(q,nt){nt===null?q.matrixWorld.copy(q.matrix):q.matrixWorld.multiplyMatrices(nt.matrixWorld,q.matrix),q.matrixWorldInverse.copy(q.matrixWorld).invert()}this.updateCamera=function(q){if(i===null)return;let nt=q.near,vt=q.far;g.texture!==null&&(g.depthNear>0&&(nt=g.depthNear),g.depthFar>0&&(vt=g.depthFar)),B.near=w.near=T.near=nt,B.far=w.far=T.far=vt,(k!==B.near||V!==B.far)&&(i.updateRenderState({depthNear:B.near,depthFar:B.far}),k=B.near,V=B.far),B.layers.mask=q.layers.mask|6,T.layers.mask=B.layers.mask&3,w.layers.mask=B.layers.mask&5;let Ft=q.parent,Bt=B.cameras;At(B,Ft);for(let $t=0;$t<Bt.length;$t++)At(Bt[$t],Ft);Bt.length===2?ft(B,T,w):B.projectionMatrix.copy(T.projectionMatrix),zt(q,B,Ft)};function zt(q,nt,vt){vt===null?q.matrix.copy(nt.matrixWorld):(q.matrix.copy(vt.matrixWorld),q.matrix.invert(),q.matrix.multiply(nt.matrixWorld)),q.matrix.decompose(q.position,q.quaternion,q.scale),q.updateMatrixWorld(!0),q.projectionMatrix.copy(nt.projectionMatrix),q.projectionMatrixInverse.copy(nt.projectionMatrixInverse),q.isPerspectiveCamera&&(q.fov=Cr*2*Math.atan(1/q.projectionMatrix.elements[5]),q.zoom=1)}this.getCamera=function(){return B},this.getFoveation=function(){if(!(d===null&&f===null))return l},this.setFoveation=function(q){l=q,d!==null&&(d.fixedFoveation=q),f!==null&&f.fixedFoveation!==void 0&&(f.fixedFoveation=q)},this.hasDepthSensing=function(){return g.texture!==null},this.getDepthSensingMesh=function(){return g.getMesh(B)},this.getCameraTexture=function(q){return p[q]};let Kt=null;function re(q,nt){if(h=nt.getViewerPose(c||a),v=nt,h!==null){let vt=h.views;f!==null&&(t.setRenderTargetFramebuffer(y,f.framebuffer),t.setRenderTarget(y));let Ft=!1;vt.length!==B.cameras.length&&(B.cameras.length=0,Ft=!0);for(let O=0;O<vt.length;O++){let dt=vt[O],at=null;if(f!==null)at=f.getViewport(dt);else{let ot=u.getViewSubImage(d,dt);at=ot.viewport,O===0&&(t.setRenderTargetTextures(y,ot.colorTexture,ot.depthStencilTexture),t.setRenderTarget(y))}let lt=U[O];lt===void 0&&(lt=new on,lt.layers.enable(O),lt.viewport=new Te,U[O]=lt),lt.matrix.fromArray(dt.transform.matrix),lt.matrix.decompose(lt.position,lt.quaternion,lt.scale),lt.projectionMatrix.fromArray(dt.projectionMatrix),lt.projectionMatrixInverse.copy(lt.projectionMatrix).invert(),lt.viewport.set(at.x,at.y,at.width,at.height),O===0&&(B.matrix.copy(lt.matrix),B.matrix.decompose(B.position,B.quaternion,B.scale)),Ft===!0&&B.cameras.push(lt)}let Bt=i.enabledFeatures;if(Bt&&Bt.includes("depth-sensing")&&i.depthUsage=="gpu-optimized"&&_){u=n.getBinding();let O=u.getDepthInformation(vt[0]);O&&O.isValid&&O.texture&&g.init(O,i.renderState)}if(Bt&&Bt.includes("camera-access")&&_){t.state.unbindTexture(),u=n.getBinding();for(let O=0;O<vt.length;O++){let dt=vt[O].camera;if(dt){let at=p[dt];at||(at=new Br,p[dt]=at);let lt=u.getCameraImage(dt);at.sourceTexture=lt}}}}for(let vt=0;vt<A.length;vt++){let Ft=C[vt],Bt=A[vt];Ft!==null&&Bt!==void 0&&Bt.update(Ft,nt,c||a)}Kt&&Kt(q,nt),nt.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:nt}),v=null}let st=new _f;st.setAnimationLoop(re),this.setAnimationLoop=function(q){Kt=q},this.dispose=function(){}}},xs=new Cn,w1=new ge;function b1(s,t){function e(g,p){g.matrixAutoUpdate===!0&&g.updateMatrix(),p.value.copy(g.matrix)}function n(g,p){p.color.getRGB(g.fogColor.value,th(s)),p.isFog?(g.fogNear.value=p.near,g.fogFar.value=p.far):p.isFogExp2&&(g.fogDensity.value=p.density)}function i(g,p,S,M,y){p.isMeshBasicMaterial||p.isMeshLambertMaterial?r(g,p):p.isMeshToonMaterial?(r(g,p),u(g,p)):p.isMeshPhongMaterial?(r(g,p),h(g,p)):p.isMeshStandardMaterial?(r(g,p),d(g,p),p.isMeshPhysicalMaterial&&f(g,p,y)):p.isMeshMatcapMaterial?(r(g,p),v(g,p)):p.isMeshDepthMaterial?r(g,p):p.isMeshDistanceMaterial?(r(g,p),_(g,p)):p.isMeshNormalMaterial?r(g,p):p.isLineBasicMaterial?(a(g,p),p.isLineDashedMaterial&&o(g,p)):p.isPointsMaterial?l(g,p,S,M):p.isSpriteMaterial?c(g,p):p.isShadowMaterial?(g.color.value.copy(p.color),g.opacity.value=p.opacity):p.isShaderMaterial&&(p.uniformsNeedUpdate=!1)}function r(g,p){g.opacity.value=p.opacity,p.color&&g.diffuse.value.copy(p.color),p.emissive&&g.emissive.value.copy(p.emissive).multiplyScalar(p.emissiveIntensity),p.map&&(g.map.value=p.map,e(p.map,g.mapTransform)),p.alphaMap&&(g.alphaMap.value=p.alphaMap,e(p.alphaMap,g.alphaMapTransform)),p.bumpMap&&(g.bumpMap.value=p.bumpMap,e(p.bumpMap,g.bumpMapTransform),g.bumpScale.value=p.bumpScale,p.side===un&&(g.bumpScale.value*=-1)),p.normalMap&&(g.normalMap.value=p.normalMap,e(p.normalMap,g.normalMapTransform),g.normalScale.value.copy(p.normalScale),p.side===un&&g.normalScale.value.negate()),p.displacementMap&&(g.displacementMap.value=p.displacementMap,e(p.displacementMap,g.displacementMapTransform),g.displacementScale.value=p.displacementScale,g.displacementBias.value=p.displacementBias),p.emissiveMap&&(g.emissiveMap.value=p.emissiveMap,e(p.emissiveMap,g.emissiveMapTransform)),p.specularMap&&(g.specularMap.value=p.specularMap,e(p.specularMap,g.specularMapTransform)),p.alphaTest>0&&(g.alphaTest.value=p.alphaTest);let S=t.get(p),M=S.envMap,y=S.envMapRotation;M&&(g.envMap.value=M,xs.copy(y),xs.x*=-1,xs.y*=-1,xs.z*=-1,M.isCubeTexture&&M.isRenderTargetTexture===!1&&(xs.y*=-1,xs.z*=-1),g.envMapRotation.value.setFromMatrix4(w1.makeRotationFromEuler(xs)),g.flipEnvMap.value=M.isCubeTexture&&M.isRenderTargetTexture===!1?-1:1,g.reflectivity.value=p.reflectivity,g.ior.value=p.ior,g.refractionRatio.value=p.refractionRatio),p.lightMap&&(g.lightMap.value=p.lightMap,g.lightMapIntensity.value=p.lightMapIntensity,e(p.lightMap,g.lightMapTransform)),p.aoMap&&(g.aoMap.value=p.aoMap,g.aoMapIntensity.value=p.aoMapIntensity,e(p.aoMap,g.aoMapTransform))}function a(g,p){g.diffuse.value.copy(p.color),g.opacity.value=p.opacity,p.map&&(g.map.value=p.map,e(p.map,g.mapTransform))}function o(g,p){g.dashSize.value=p.dashSize,g.totalSize.value=p.dashSize+p.gapSize,g.scale.value=p.scale}function l(g,p,S,M){g.diffuse.value.copy(p.color),g.opacity.value=p.opacity,g.size.value=p.size*S,g.scale.value=M*.5,p.map&&(g.map.value=p.map,e(p.map,g.uvTransform)),p.alphaMap&&(g.alphaMap.value=p.alphaMap,e(p.alphaMap,g.alphaMapTransform)),p.alphaTest>0&&(g.alphaTest.value=p.alphaTest)}function c(g,p){g.diffuse.value.copy(p.color),g.opacity.value=p.opacity,g.rotation.value=p.rotation,p.map&&(g.map.value=p.map,e(p.map,g.mapTransform)),p.alphaMap&&(g.alphaMap.value=p.alphaMap,e(p.alphaMap,g.alphaMapTransform)),p.alphaTest>0&&(g.alphaTest.value=p.alphaTest)}function h(g,p){g.specular.value.copy(p.specular),g.shininess.value=Math.max(p.shininess,1e-4)}function u(g,p){p.gradientMap&&(g.gradientMap.value=p.gradientMap)}function d(g,p){g.metalness.value=p.metalness,p.metalnessMap&&(g.metalnessMap.value=p.metalnessMap,e(p.metalnessMap,g.metalnessMapTransform)),g.roughness.value=p.roughness,p.roughnessMap&&(g.roughnessMap.value=p.roughnessMap,e(p.roughnessMap,g.roughnessMapTransform)),p.envMap&&(g.envMapIntensity.value=p.envMapIntensity)}function f(g,p,S){g.ior.value=p.ior,p.sheen>0&&(g.sheenColor.value.copy(p.sheenColor).multiplyScalar(p.sheen),g.sheenRoughness.value=p.sheenRoughness,p.sheenColorMap&&(g.sheenColorMap.value=p.sheenColorMap,e(p.sheenColorMap,g.sheenColorMapTransform)),p.sheenRoughnessMap&&(g.sheenRoughnessMap.value=p.sheenRoughnessMap,e(p.sheenRoughnessMap,g.sheenRoughnessMapTransform))),p.clearcoat>0&&(g.clearcoat.value=p.clearcoat,g.clearcoatRoughness.value=p.clearcoatRoughness,p.clearcoatMap&&(g.clearcoatMap.value=p.clearcoatMap,e(p.clearcoatMap,g.clearcoatMapTransform)),p.clearcoatRoughnessMap&&(g.clearcoatRoughnessMap.value=p.clearcoatRoughnessMap,e(p.clearcoatRoughnessMap,g.clearcoatRoughnessMapTransform)),p.clearcoatNormalMap&&(g.clearcoatNormalMap.value=p.clearcoatNormalMap,e(p.clearcoatNormalMap,g.clearcoatNormalMapTransform),g.clearcoatNormalScale.value.copy(p.clearcoatNormalScale),p.side===un&&g.clearcoatNormalScale.value.negate())),p.dispersion>0&&(g.dispersion.value=p.dispersion),p.iridescence>0&&(g.iridescence.value=p.iridescence,g.iridescenceIOR.value=p.iridescenceIOR,g.iridescenceThicknessMinimum.value=p.iridescenceThicknessRange[0],g.iridescenceThicknessMaximum.value=p.iridescenceThicknessRange[1],p.iridescenceMap&&(g.iridescenceMap.value=p.iridescenceMap,e(p.iridescenceMap,g.iridescenceMapTransform)),p.iridescenceThicknessMap&&(g.iridescenceThicknessMap.value=p.iridescenceThicknessMap,e(p.iridescenceThicknessMap,g.iridescenceThicknessMapTransform))),p.transmission>0&&(g.transmission.value=p.transmission,g.transmissionSamplerMap.value=S.texture,g.transmissionSamplerSize.value.set(S.width,S.height),p.transmissionMap&&(g.transmissionMap.value=p.transmissionMap,e(p.transmissionMap,g.transmissionMapTransform)),g.thickness.value=p.thickness,p.thicknessMap&&(g.thicknessMap.value=p.thicknessMap,e(p.thicknessMap,g.thicknessMapTransform)),g.attenuationDistance.value=p.attenuationDistance,g.attenuationColor.value.copy(p.attenuationColor)),p.anisotropy>0&&(g.anisotropyVector.value.set(p.anisotropy*Math.cos(p.anisotropyRotation),p.anisotropy*Math.sin(p.anisotropyRotation)),p.anisotropyMap&&(g.anisotropyMap.value=p.anisotropyMap,e(p.anisotropyMap,g.anisotropyMapTransform))),g.specularIntensity.value=p.specularIntensity,g.specularColor.value.copy(p.specularColor),p.specularColorMap&&(g.specularColorMap.value=p.specularColorMap,e(p.specularColorMap,g.specularColorMapTransform)),p.specularIntensityMap&&(g.specularIntensityMap.value=p.specularIntensityMap,e(p.specularIntensityMap,g.specularIntensityMapTransform))}function v(g,p){p.matcap&&(g.matcap.value=p.matcap)}function _(g,p){let S=t.get(p).light;g.referencePosition.value.setFromMatrixPosition(S.matrixWorld),g.nearDistance.value=S.shadow.camera.near,g.farDistance.value=S.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:i}}function T1(s,t,e,n){let i={},r={},a=[],o=s.getParameter(s.MAX_UNIFORM_BUFFER_BINDINGS);function l(S,M){let y=M.program;n.uniformBlockBinding(S,y)}function c(S,M){let y=i[S.id];y===void 0&&(v(S),y=h(S),i[S.id]=y,S.addEventListener("dispose",g));let A=M.program;n.updateUBOMapping(S,A);let C=t.render.frame;r[S.id]!==C&&(d(S),r[S.id]=C)}function h(S){let M=u();S.__bindingPointIndex=M;let y=s.createBuffer(),A=S.__size,C=S.usage;return s.bindBuffer(s.UNIFORM_BUFFER,y),s.bufferData(s.UNIFORM_BUFFER,A,C),s.bindBuffer(s.UNIFORM_BUFFER,null),s.bindBufferBase(s.UNIFORM_BUFFER,M,y),y}function u(){for(let S=0;S<o;S++)if(a.indexOf(S)===-1)return a.push(S),S;return console.error("THREE.WebGLRenderer: Maximum number of simultaneously usable uniforms groups reached."),0}function d(S){let M=i[S.id],y=S.uniforms,A=S.__cache;s.bindBuffer(s.UNIFORM_BUFFER,M);for(let C=0,R=y.length;C<R;C++){let D=Array.isArray(y[C])?y[C]:[y[C]];for(let T=0,w=D.length;T<w;T++){let U=D[T];if(f(U,C,T,A)===!0){let B=U.__offset,k=Array.isArray(U.value)?U.value:[U.value],V=0;for(let Z=0;Z<k.length;Z++){let G=k[Z],et=_(G);typeof G=="number"||typeof G=="boolean"?(U.__data[0]=G,s.bufferSubData(s.UNIFORM_BUFFER,B+V,U.__data)):G.isMatrix3?(U.__data[0]=G.elements[0],U.__data[1]=G.elements[1],U.__data[2]=G.elements[2],U.__data[3]=0,U.__data[4]=G.elements[3],U.__data[5]=G.elements[4],U.__data[6]=G.elements[5],U.__data[7]=0,U.__data[8]=G.elements[6],U.__data[9]=G.elements[7],U.__data[10]=G.elements[8],U.__data[11]=0):(G.toArray(U.__data,V),V+=et.storage/Float32Array.BYTES_PER_ELEMENT)}s.bufferSubData(s.UNIFORM_BUFFER,B,U.__data)}}}s.bindBuffer(s.UNIFORM_BUFFER,null)}function f(S,M,y,A){let C=S.value,R=M+"_"+y;if(A[R]===void 0)return typeof C=="number"||typeof C=="boolean"?A[R]=C:A[R]=C.clone(),!0;{let D=A[R];if(typeof C=="number"||typeof C=="boolean"){if(D!==C)return A[R]=C,!0}else if(D.equals(C)===!1)return D.copy(C),!0}return!1}function v(S){let M=S.uniforms,y=0,A=16;for(let R=0,D=M.length;R<D;R++){let T=Array.isArray(M[R])?M[R]:[M[R]];for(let w=0,U=T.length;w<U;w++){let B=T[w],k=Array.isArray(B.value)?B.value:[B.value];for(let V=0,Z=k.length;V<Z;V++){let G=k[V],et=_(G),X=y%A,ut=X%et.boundary,ft=X+ut;y+=ut,ft!==0&&A-ft<et.storage&&(y+=A-ft),B.__data=new Float32Array(et.storage/Float32Array.BYTES_PER_ELEMENT),B.__offset=y,y+=et.storage}}}let C=y%A;return C>0&&(y+=A-C),S.__size=y,S.__cache={},this}function _(S){let M={boundary:0,storage:0};return typeof S=="number"||typeof S=="boolean"?(M.boundary=4,M.storage=4):S.isVector2?(M.boundary=8,M.storage=8):S.isVector3||S.isColor?(M.boundary=16,M.storage=12):S.isVector4?(M.boundary=16,M.storage=16):S.isMatrix3?(M.boundary=48,M.storage=48):S.isMatrix4?(M.boundary=64,M.storage=64):S.isTexture?console.warn("THREE.WebGLRenderer: Texture samplers can not be part of an uniforms group."):console.warn("THREE.WebGLRenderer: Unsupported uniform value type.",S),M}function g(S){let M=S.target;M.removeEventListener("dispose",g);let y=a.indexOf(M.__bindingPointIndex);a.splice(y,1),s.deleteBuffer(i[M.id]),delete i[M.id],delete r[M.id]}function p(){for(let S in i)s.deleteBuffer(i[S]);a=[],i={},r={}}return{bind:l,update:c,dispose:p}}var Fl=class{constructor(t={}){let{canvas:e=ku(),context:n=null,depth:i=!0,stencil:r=!1,alpha:a=!1,antialias:o=!1,premultipliedAlpha:l=!0,preserveDrawingBuffer:c=!1,powerPreference:h="default",failIfMajorPerformanceCaveat:u=!1,reversedDepthBuffer:d=!1}=t;this.isWebGLRenderer=!0;let f;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");f=n.getContextAttributes().alpha}else f=a;let v=new Uint32Array(4),_=new Int32Array(4),g=null,p=null,S=[],M=[];this.domElement=e,this.debug={checkShaderErrors:!0,onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=Kn,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let y=this,A=!1;this._outputColorSpace=Je;let C=0,R=0,D=null,T=-1,w=null,U=new Te,B=new Te,k=null,V=new Et(0),Z=0,G=e.width,et=e.height,X=1,ut=null,ft=null,At=new Te(0,0,G,et),zt=new Te(0,0,G,et),Kt=!1,re=new Zs,st=!1,q=!1,nt=new ge,vt=new H,Ft=new Te,Bt={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},$t=!1;function de(){return D===null?X:1}let O=n;function dt(m,E){return e.getContext(m,E)}try{let m={alpha:!0,depth:i,stencil:r,antialias:o,premultipliedAlpha:l,preserveDrawingBuffer:c,powerPreference:h,failIfMajorPerformanceCaveat:u};if("setAttribute"in e&&e.setAttribute("data-engine",`three.js r${"180"}`),e.addEventListener("webglcontextlost",Q,!1),e.addEventListener("webglcontextrestored",Ht,!1),e.addEventListener("webglcontextcreationerror",Mt,!1),O===null){let E="webgl2";if(O=dt(E,m),O===null)throw dt(E)?new Error("Error creating WebGL context with your selected attributes."):new Error("Error creating WebGL context.")}}catch(m){throw console.error("THREE.WebGLRenderer: "+m.message),m}let at,lt,ot,Pt,xt,Lt,ie,ee,P,b,$,tt,gt,it,kt,Tt,Vt,Gt,_t,It,Xt,qt,Ut,Zt;function z(){at=new W0(O),at.init(),qt=new M1(O,at),lt=new O0(O,at,t,qt),ot=new y1(O,at),lt.reversedDepthBuffer&&d&&ot.buffers.depth.setReversed(!0),Pt=new Y0(O),xt=new a1,Lt=new _1(O,at,ot,xt,lt,qt,Pt),ie=new H0(y),ee=new G0(y),P=new jd(O),Ut=new N0(O,P),b=new X0(O,P,Pt,Ut),$=new $0(O,b,P,Pt),_t=new Z0(O,lt,Lt),Tt=new B0(xt),tt=new r1(y,ie,ee,at,lt,Ut,Tt),gt=new b1(y,xt),it=new l1,kt=new p1(at),Gt=new U0(y,ie,ee,ot,$,f,l),Vt=new v1(y,$,lt),Zt=new T1(O,Pt,lt,ot),It=new F0(O,at,Pt),Xt=new q0(O,at,Pt),Pt.programs=tt.programs,y.capabilities=lt,y.extensions=at,y.properties=xt,y.renderLists=it,y.shadowMap=Vt,y.state=ot,y.info=Pt}z();let bt=new xh(y,O);this.xr=bt,this.getContext=function(){return O},this.getContextAttributes=function(){return O.getContextAttributes()},this.forceContextLoss=function(){let m=at.get("WEBGL_lose_context");m&&m.loseContext()},this.forceContextRestore=function(){let m=at.get("WEBGL_lose_context");m&&m.restoreContext()},this.getPixelRatio=function(){return X},this.setPixelRatio=function(m){m!==void 0&&(X=m,this.setSize(G,et,!1))},this.getSize=function(m){return m.set(G,et)},this.setSize=function(m,E,I=!0){if(bt.isPresenting){console.warn("THREE.WebGLRenderer: Can't change size while VR device is presenting.");return}G=m,et=E,e.width=Math.floor(m*X),e.height=Math.floor(E*X),I===!0&&(e.style.width=m+"px",e.style.height=E+"px"),this.setViewport(0,0,m,E)},this.getDrawingBufferSize=function(m){return m.set(G*X,et*X).floor()},this.setDrawingBufferSize=function(m,E,I){G=m,et=E,X=I,e.width=Math.floor(m*I),e.height=Math.floor(E*I),this.setViewport(0,0,m,E)},this.getCurrentViewport=function(m){return m.copy(U)},this.getViewport=function(m){return m.copy(At)},this.setViewport=function(m,E,I,N){m.isVector4?At.set(m.x,m.y,m.z,m.w):At.set(m,E,I,N),ot.viewport(U.copy(At).multiplyScalar(X).round())},this.getScissor=function(m){return m.copy(zt)},this.setScissor=function(m,E,I,N){m.isVector4?zt.set(m.x,m.y,m.z,m.w):zt.set(m,E,I,N),ot.scissor(B.copy(zt).multiplyScalar(X).round())},this.getScissorTest=function(){return Kt},this.setScissorTest=function(m){ot.setScissorTest(Kt=m)},this.setOpaqueSort=function(m){ut=m},this.setTransparentSort=function(m){ft=m},this.getClearColor=function(m){return m.copy(Gt.getClearColor())},this.setClearColor=function(){Gt.setClearColor(...arguments)},this.getClearAlpha=function(){return Gt.getClearAlpha()},this.setClearAlpha=function(){Gt.setClearAlpha(...arguments)},this.clear=function(m=!0,E=!0,I=!0){let N=0;if(m){let F=!1;if(D!==null){let L=D.texture.format;F=L===sl||L===il||L===nl}if(F){let L=D.texture.type,J=L===Dn||L===li||L===tr||L===er||L===tl||L===el,Y=Gt.getClearColor(),W=Gt.getClearAlpha(),K=Y.r,rt=Y.g,j=Y.b;J?(v[0]=K,v[1]=rt,v[2]=j,v[3]=W,O.clearBufferuiv(O.COLOR,0,v)):(_[0]=K,_[1]=rt,_[2]=j,_[3]=W,O.clearBufferiv(O.COLOR,0,_))}else N|=O.COLOR_BUFFER_BIT}E&&(N|=O.DEPTH_BUFFER_BIT),I&&(N|=O.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),O.clear(N)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.dispose=function(){e.removeEventListener("webglcontextlost",Q,!1),e.removeEventListener("webglcontextrestored",Ht,!1),e.removeEventListener("webglcontextcreationerror",Mt,!1),Gt.dispose(),it.dispose(),kt.dispose(),xt.dispose(),ie.dispose(),ee.dispose(),$.dispose(),Ut.dispose(),Zt.dispose(),tt.dispose(),bt.dispose(),bt.removeEventListener("sessionstart",Fn),bt.removeEventListener("sessionend",Fa),pi.stop()};function Q(m){m.preventDefault(),console.log("THREE.WebGLRenderer: Context Lost."),A=!0}function Ht(){console.log("THREE.WebGLRenderer: Context Restored."),A=!1;let m=Pt.autoReset,E=Vt.enabled,I=Vt.autoUpdate,N=Vt.needsUpdate,F=Vt.type;z(),Pt.autoReset=m,Vt.enabled=E,Vt.autoUpdate=I,Vt.needsUpdate=N,Vt.type=F}function Mt(m){console.error("THREE.WebGLRenderer: A WebGL context could not be created. Reason: ",m.statusMessage)}function ht(m){let E=m.target;E.removeEventListener("dispose",ht),Wt(E)}function Wt(m){se(m),xt.remove(m)}function se(m){let E=xt.get(m).programs;E!==void 0&&(E.forEach(function(I){tt.releaseProgram(I)}),m.isShaderMaterial&&tt.releaseShaderCache(m))}this.renderBufferDirect=function(m,E,I,N,F,L){E===null&&(E=Bt);let J=F.isMesh&&F.matrixWorld.determinant()<0,Y=Va(m,E,I,N,F);ot.setMaterial(N,J);let W=I.index,K=1;if(N.wireframe===!0){if(W=b.getWireframeAttribute(I),W===void 0)return;K=2}let rt=I.drawRange,j=I.attributes.position,pt=rt.start*K,Rt=(rt.start+rt.count)*K;L!==null&&(pt=Math.max(pt,L.start*K),Rt=Math.min(Rt,(L.start+L.count)*K)),W!==null?(pt=Math.max(pt,0),Rt=Math.min(Rt,W.count)):j!=null&&(pt=Math.max(pt,0),Rt=Math.min(Rt,j.count));let yt=Rt-pt;if(yt<0||yt===1/0)return;Ut.setup(F,N,Y,I,W);let wt,Nt=It;if(W!==null&&(wt=P.get(W),Nt=Xt,Nt.setIndex(wt)),F.isMesh)N.wireframe===!0?(ot.setLineWidth(N.wireframeLinewidth*de()),Nt.setMode(O.LINES)):Nt.setMode(O.TRIANGLES);else if(F.isLine){let Ct=N.linewidth;Ct===void 0&&(Ct=1),ot.setLineWidth(Ct*de()),F.isLineSegments?Nt.setMode(O.LINES):F.isLineLoop?Nt.setMode(O.LINE_LOOP):Nt.setMode(O.LINE_STRIP)}else F.isPoints?Nt.setMode(O.POINTS):F.isSprite&&Nt.setMode(O.TRIANGLES);if(F.isBatchedMesh)if(F._multiDrawInstances!==null)Ws("THREE.WebGLRenderer: renderMultiDrawInstances has been deprecated and will be removed in r184. Append to renderMultiDraw arguments and use indirection."),Nt.renderMultiDrawInstances(F._multiDrawStarts,F._multiDrawCounts,F._multiDrawCount,F._multiDrawInstances);else if(at.get("WEBGL_multi_draw"))Nt.renderMultiDraw(F._multiDrawStarts,F._multiDrawCounts,F._multiDrawCount);else{let Ct=F._multiDrawStarts,Qt=F._multiDrawCounts,Jt=F._multiDrawCount,ae=W?P.get(W).bytesPerElement:1,jt=xt.get(N).currentProgram.getUniforms();for(let pe=0;pe<Jt;pe++)jt.setValue(O,"_gl_DrawID",pe),Nt.render(Ct[pe]/ae,Qt[pe])}else if(F.isInstancedMesh)Nt.renderInstances(pt,yt,F.count);else if(I.isInstancedBufferGeometry){let Ct=I._maxInstanceCount!==void 0?I._maxInstanceCount:1/0,Qt=Math.min(I.instanceCount,Ct);Nt.renderInstances(pt,yt,Qt)}else Nt.render(pt,yt)};function Ce(m,E,I){m.transparent===!0&&m.side===Xe&&m.forceSinglePass===!1?(m.side=un,m.needsUpdate=!0,ws(m,E,I),m.side=wi,m.needsUpdate=!0,ws(m,E,I),m.side=Xe):ws(m,E,I)}this.compile=function(m,E,I=null){I===null&&(I=m),p=kt.get(I),p.init(E),M.push(p),I.traverseVisible(function(F){F.isLight&&F.layers.test(E.layers)&&(p.pushLight(F),F.castShadow&&p.pushShadow(F))}),m!==I&&m.traverseVisible(function(F){F.isLight&&F.layers.test(E.layers)&&(p.pushLight(F),F.castShadow&&p.pushShadow(F))}),p.setupLights();let N=new Set;return m.traverse(function(F){if(!(F.isMesh||F.isPoints||F.isLine||F.isSprite))return;let L=F.material;if(L)if(Array.isArray(L))for(let J=0;J<L.length;J++){let Y=L[J];Ce(Y,I,F),N.add(Y)}else Ce(L,I,F),N.add(L)}),p=M.pop(),N},this.compileAsync=function(m,E,I=null){let N=this.compile(m,E,I);return new Promise(F=>{function L(){if(N.forEach(function(J){xt.get(J).currentProgram.isReady()&&N.delete(J)}),N.size===0){F(m);return}setTimeout(L,10)}at.get("KHR_parallel_shader_compile")!==null?L():setTimeout(L,10)})};let Ee=null;function Xn(m){Ee&&Ee(m)}function Fn(){pi.stop()}function Fa(){pi.start()}let pi=new _f;pi.setAnimationLoop(Xn),typeof self<"u"&&pi.setContext(self),this.setAnimationLoop=function(m){Ee=m,bt.setAnimationLoop(m),m===null?pi.stop():pi.start()},bt.addEventListener("sessionstart",Fn),bt.addEventListener("sessionend",Fa),this.render=function(m,E){if(E!==void 0&&E.isCamera!==!0){console.error("THREE.WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(A===!0)return;if(m.matrixWorldAutoUpdate===!0&&m.updateMatrixWorld(),E.parent===null&&E.matrixWorldAutoUpdate===!0&&E.updateMatrixWorld(),bt.enabled===!0&&bt.isPresenting===!0&&(bt.cameraAutoUpdate===!0&&bt.updateCamera(E),E=bt.getCamera()),m.isScene===!0&&m.onBeforeRender(y,m,E,D),p=kt.get(m,M.length),p.init(E),M.push(p),nt.multiplyMatrices(E.projectionMatrix,E.matrixWorldInverse),re.setFromProjectionMatrix(nt,$n,E.reversedDepth),q=this.localClippingEnabled,st=Tt.init(this.clippingPlanes,q),g=it.get(m,S.length),g.init(),S.push(g),bt.enabled===!0&&bt.isPresenting===!0){let L=y.xr.getDepthSensingMesh();L!==null&&pr(L,E,-1/0,y.sortObjects)}pr(m,E,0,y.sortObjects),g.finish(),y.sortObjects===!0&&g.sort(ut,ft),$t=bt.enabled===!1||bt.isPresenting===!1||bt.hasDepthSensing()===!1,$t&&Gt.addToRenderList(g,m),this.info.render.frame++,st===!0&&Tt.beginShadows();let I=p.state.shadowsArray;Vt.render(I,m,E),st===!0&&Tt.endShadows(),this.info.autoReset===!0&&this.info.reset();let N=g.opaque,F=g.transmissive;if(p.setupLights(),E.isArrayCamera){let L=E.cameras;if(F.length>0)for(let J=0,Y=L.length;J<Y;J++){let W=L[J];Ba(N,F,m,W)}$t&&Gt.render(m);for(let J=0,Y=L.length;J<Y;J++){let W=L[J];Oa(g,m,W,W.viewport)}}else F.length>0&&Ba(N,F,m,E),$t&&Gt.render(m),Oa(g,m,E);D!==null&&R===0&&(Lt.updateMultisampleRenderTarget(D),Lt.updateRenderTargetMipmap(D)),m.isScene===!0&&m.onAfterRender(y,m,E),Ut.resetDefaultState(),T=-1,w=null,M.pop(),M.length>0?(p=M[M.length-1],st===!0&&Tt.setGlobalState(y.clippingPlanes,p.state.camera)):p=null,S.pop(),S.length>0?g=S[S.length-1]:g=null};function pr(m,E,I,N){if(m.visible===!1)return;if(m.layers.test(E.layers)){if(m.isGroup)I=m.renderOrder;else if(m.isLOD)m.autoUpdate===!0&&m.update(E);else if(m.isLight)p.pushLight(m),m.castShadow&&p.pushShadow(m);else if(m.isSprite){if(!m.frustumCulled||re.intersectsSprite(m)){N&&Ft.setFromMatrixPosition(m.matrixWorld).applyMatrix4(nt);let J=$.update(m),Y=m.material;Y.visible&&g.push(m,J,Y,I,Ft.z,null)}}else if((m.isMesh||m.isLine||m.isPoints)&&(!m.frustumCulled||re.intersectsObject(m))){let J=$.update(m),Y=m.material;if(N&&(m.boundingSphere!==void 0?(m.boundingSphere===null&&m.computeBoundingSphere(),Ft.copy(m.boundingSphere.center)):(J.boundingSphere===null&&J.computeBoundingSphere(),Ft.copy(J.boundingSphere.center)),Ft.applyMatrix4(m.matrixWorld).applyMatrix4(nt)),Array.isArray(Y)){let W=J.groups;for(let K=0,rt=W.length;K<rt;K++){let j=W[K],pt=Y[j.materialIndex];pt&&pt.visible&&g.push(m,J,pt,I,Ft.z,j)}}else Y.visible&&g.push(m,J,Y,I,Ft.z,null)}}let L=m.children;for(let J=0,Y=L.length;J<Y;J++)pr(L[J],E,I,N)}function Oa(m,E,I,N){let F=m.opaque,L=m.transmissive,J=m.transparent;p.setupLightsView(I),st===!0&&Tt.setGlobalState(y.clippingPlanes,I),N&&ot.viewport(U.copy(N)),F.length>0&&Ki(F,E,I),L.length>0&&Ki(L,E,I),J.length>0&&Ki(J,E,I),ot.buffers.depth.setTest(!0),ot.buffers.depth.setMask(!0),ot.buffers.color.setMask(!0),ot.setPolygonOffset(!1)}function Ba(m,E,I,N){if((I.isScene===!0?I.overrideMaterial:null)!==null)return;p.state.transmissionRenderTarget[N.id]===void 0&&(p.state.transmissionRenderTarget[N.id]=new ln(1,1,{generateMipmaps:!0,type:at.has("EXT_color_buffer_half_float")||at.has("EXT_color_buffer_float")?bn:Dn,minFilter:Qn,samples:4,stencilBuffer:r,resolveDepthBuffer:!1,resolveStencilBuffer:!1,colorSpace:_e.workingColorSpace}));let L=p.state.transmissionRenderTarget[N.id],J=N.viewport||U;L.setSize(J.z*y.transmissionResolutionScale,J.w*y.transmissionResolutionScale);let Y=y.getRenderTarget(),W=y.getActiveCubeFace(),K=y.getActiveMipmapLevel();y.setRenderTarget(L),y.getClearColor(V),Z=y.getClearAlpha(),Z<1&&y.setClearColor(16777215,.5),y.clear(),$t&&Gt.render(I);let rt=y.toneMapping;y.toneMapping=Kn;let j=N.viewport;if(N.viewport!==void 0&&(N.viewport=void 0),p.setupLightsView(N),st===!0&&Tt.setGlobalState(y.clippingPlanes,N),Ki(m,I,N),Lt.updateMultisampleRenderTarget(L),Lt.updateRenderTargetMipmap(L),at.has("WEBGL_multisampled_render_to_texture")===!1){let pt=!1;for(let Rt=0,yt=E.length;Rt<yt;Rt++){let wt=E[Rt],Nt=wt.object,Ct=wt.geometry,Qt=wt.material,Jt=wt.group;if(Qt.side===Xe&&Nt.layers.test(N.layers)){let ae=Qt.side;Qt.side=un,Qt.needsUpdate=!0,Ha(Nt,I,N,Ct,Qt,Jt),Qt.side=ae,Qt.needsUpdate=!0,pt=!0}}pt===!0&&(Lt.updateMultisampleRenderTarget(L),Lt.updateRenderTargetMipmap(L))}y.setRenderTarget(Y,W,K),y.setClearColor(V,Z),j!==void 0&&(N.viewport=j),y.toneMapping=rt}function Ki(m,E,I){let N=E.isScene===!0?E.overrideMaterial:null;for(let F=0,L=m.length;F<L;F++){let J=m[F],Y=J.object,W=J.geometry,K=J.group,rt=J.material;rt.allowOverride===!0&&N!==null&&(rt=N),Y.layers.test(I.layers)&&Ha(Y,E,I,W,rt,K)}}function Ha(m,E,I,N,F,L){m.onBeforeRender(y,E,I,N,F,L),m.modelViewMatrix.multiplyMatrices(I.matrixWorldInverse,m.matrixWorld),m.normalMatrix.getNormalMatrix(m.modelViewMatrix),F.onBeforeRender(y,E,I,N,m,L),F.transparent===!0&&F.side===Xe&&F.forceSinglePass===!1?(F.side=un,F.needsUpdate=!0,y.renderBufferDirect(I,E,N,F,m,L),F.side=wi,F.needsUpdate=!0,y.renderBufferDirect(I,E,N,F,m,L),F.side=Xe):y.renderBufferDirect(I,E,N,F,m,L),m.onAfterRender(y,E,I,N,F,L)}function ws(m,E,I){E.isScene!==!0&&(E=Bt);let N=xt.get(m),F=p.state.lights,L=p.state.shadowsArray,J=F.state.version,Y=tt.getParameters(m,F.state,L,E,I),W=tt.getProgramCacheKey(Y),K=N.programs;N.environment=m.isMeshStandardMaterial?E.environment:null,N.fog=E.fog,N.envMap=(m.isMeshStandardMaterial?ee:ie).get(m.envMap||N.environment),N.envMapRotation=N.environment!==null&&m.envMap===null?E.environmentRotation:m.envMapRotation,K===void 0&&(m.addEventListener("dispose",ht),K=new Map,N.programs=K);let rt=K.get(W);if(rt!==void 0){if(N.currentProgram===rt&&N.lightsStateVersion===J)return ka(m,Y),rt}else Y.uniforms=tt.getUniforms(m),m.onBeforeCompile(Y,y),rt=tt.acquireProgram(Y,W),K.set(W,rt),N.uniforms=Y.uniforms;let j=N.uniforms;return(!m.isShaderMaterial&&!m.isRawShaderMaterial||m.clipping===!0)&&(j.clippingPlanes=Tt.uniform),ka(m,Y),N.needsLights=Kl(m),N.lightsStateVersion=J,N.needsLights&&(j.ambientLightColor.value=F.state.ambient,j.lightProbe.value=F.state.probe,j.directionalLights.value=F.state.directional,j.directionalLightShadows.value=F.state.directionalShadow,j.spotLights.value=F.state.spot,j.spotLightShadows.value=F.state.spotShadow,j.rectAreaLights.value=F.state.rectArea,j.ltc_1.value=F.state.rectAreaLTC1,j.ltc_2.value=F.state.rectAreaLTC2,j.pointLights.value=F.state.point,j.pointLightShadows.value=F.state.pointShadow,j.hemisphereLights.value=F.state.hemi,j.directionalShadowMap.value=F.state.directionalShadowMap,j.directionalShadowMatrix.value=F.state.directionalShadowMatrix,j.spotShadowMap.value=F.state.spotShadowMap,j.spotLightMatrix.value=F.state.spotLightMatrix,j.spotLightMap.value=F.state.spotLightMap,j.pointShadowMap.value=F.state.pointShadowMap,j.pointShadowMatrix.value=F.state.pointShadowMatrix),N.currentProgram=rt,N.uniformsList=null,rt}function za(m){if(m.uniformsList===null){let E=m.currentProgram.getUniforms();m.uniformsList=ar.seqWithValue(E.seq,m.uniforms)}return m.uniformsList}function ka(m,E){let I=xt.get(m);I.outputColorSpace=E.outputColorSpace,I.batching=E.batching,I.batchingColor=E.batchingColor,I.instancing=E.instancing,I.instancingColor=E.instancingColor,I.instancingMorph=E.instancingMorph,I.skinning=E.skinning,I.morphTargets=E.morphTargets,I.morphNormals=E.morphNormals,I.morphColors=E.morphColors,I.morphTargetsCount=E.morphTargetsCount,I.numClippingPlanes=E.numClippingPlanes,I.numIntersection=E.numClipIntersection,I.vertexAlphas=E.vertexAlphas,I.vertexTangents=E.vertexTangents,I.toneMapping=E.toneMapping}function Va(m,E,I,N,F){E.isScene!==!0&&(E=Bt),Lt.resetTextureUnits();let L=E.fog,J=N.isMeshStandardMaterial?E.environment:null,Y=D===null?y.outputColorSpace:D.isXRRenderTarget===!0?D.texture.colorSpace:hn,W=(N.isMeshStandardMaterial?ee:ie).get(N.envMap||J),K=N.vertexColors===!0&&!!I.attributes.color&&I.attributes.color.itemSize===4,rt=!!I.attributes.tangent&&(!!N.normalMap||N.anisotropy>0),j=!!I.morphAttributes.position,pt=!!I.morphAttributes.normal,Rt=!!I.morphAttributes.color,yt=Kn;N.toneMapped&&(D===null||D.isXRRenderTarget===!0)&&(yt=y.toneMapping);let wt=I.morphAttributes.position||I.morphAttributes.normal||I.morphAttributes.color,Nt=wt!==void 0?wt.length:0,Ct=xt.get(N),Qt=p.state.lights;if(st===!0&&(q===!0||m!==w)){let Ue=m===w&&N.id===T;Tt.setState(N,m,Ue)}let Jt=!1;N.version===Ct.__version?(Ct.needsLights&&Ct.lightsStateVersion!==Qt.state.version||Ct.outputColorSpace!==Y||F.isBatchedMesh&&Ct.batching===!1||!F.isBatchedMesh&&Ct.batching===!0||F.isBatchedMesh&&Ct.batchingColor===!0&&F.colorTexture===null||F.isBatchedMesh&&Ct.batchingColor===!1&&F.colorTexture!==null||F.isInstancedMesh&&Ct.instancing===!1||!F.isInstancedMesh&&Ct.instancing===!0||F.isSkinnedMesh&&Ct.skinning===!1||!F.isSkinnedMesh&&Ct.skinning===!0||F.isInstancedMesh&&Ct.instancingColor===!0&&F.instanceColor===null||F.isInstancedMesh&&Ct.instancingColor===!1&&F.instanceColor!==null||F.isInstancedMesh&&Ct.instancingMorph===!0&&F.morphTexture===null||F.isInstancedMesh&&Ct.instancingMorph===!1&&F.morphTexture!==null||Ct.envMap!==W||N.fog===!0&&Ct.fog!==L||Ct.numClippingPlanes!==void 0&&(Ct.numClippingPlanes!==Tt.numPlanes||Ct.numIntersection!==Tt.numIntersection)||Ct.vertexAlphas!==K||Ct.vertexTangents!==rt||Ct.morphTargets!==j||Ct.morphNormals!==pt||Ct.morphColors!==Rt||Ct.toneMapping!==yt||Ct.morphTargetsCount!==Nt)&&(Jt=!0):(Jt=!0,Ct.__version=N.version);let ae=Ct.currentProgram;Jt===!0&&(ae=ws(N,E,F));let jt=!1,pe=!1,Fe=!1,te=ae.getUniforms(),ne=Ct.uniforms;if(ot.useProgram(ae.program)&&(jt=!0,pe=!0,Fe=!0),N.id!==T&&(T=N.id,pe=!0),jt||w!==m){ot.buffers.depth.getReversed()&&m.reversedDepth!==!0&&(m._reversedDepth=!0,m.updateProjectionMatrix()),te.setValue(O,"projectionMatrix",m.projectionMatrix),te.setValue(O,"viewMatrix",m.matrixWorldInverse);let Ze=te.map.cameraPosition;Ze!==void 0&&Ze.setValue(O,vt.setFromMatrixPosition(m.matrixWorld)),lt.logarithmicDepthBuffer&&te.setValue(O,"logDepthBufFC",2/(Math.log(m.far+1)/Math.LN2)),(N.isMeshPhongMaterial||N.isMeshToonMaterial||N.isMeshLambertMaterial||N.isMeshBasicMaterial||N.isMeshStandardMaterial||N.isShaderMaterial)&&te.setValue(O,"isOrthographic",m.isOrthographicCamera===!0),w!==m&&(w=m,pe=!0,Fe=!0)}if(F.isSkinnedMesh){te.setOptional(O,F,"bindMatrix"),te.setOptional(O,F,"bindMatrixInverse");let Ue=F.skeleton;Ue&&(Ue.boneTexture===null&&Ue.computeBoneTexture(),te.setValue(O,"boneTexture",Ue.boneTexture,Lt))}F.isBatchedMesh&&(te.setOptional(O,F,"batchingTexture"),te.setValue(O,"batchingTexture",F._matricesTexture,Lt),te.setOptional(O,F,"batchingIdTexture"),te.setValue(O,"batchingIdTexture",F._indirectTexture,Lt),te.setOptional(O,F,"batchingColorTexture"),F._colorsTexture!==null&&te.setValue(O,"batchingColorTexture",F._colorsTexture,Lt));let fe=I.morphAttributes;if((fe.position!==void 0||fe.normal!==void 0||fe.color!==void 0)&&_t.update(F,I,ae),(pe||Ct.receiveShadow!==F.receiveShadow)&&(Ct.receiveShadow=F.receiveShadow,te.setValue(O,"receiveShadow",F.receiveShadow)),N.isMeshGouraudMaterial&&N.envMap!==null&&(ne.envMap.value=W,ne.flipEnvMap.value=W.isCubeTexture&&W.isRenderTargetTexture===!1?-1:1),N.isMeshStandardMaterial&&N.envMap===null&&E.environment!==null&&(ne.envMapIntensity.value=E.environmentIntensity),pe&&(te.setValue(O,"toneMappingExposure",y.toneMappingExposure),Ct.needsLights&&Ga(ne,Fe),L&&N.fog===!0&&gt.refreshFogUniforms(ne,L),gt.refreshMaterialUniforms(ne,N,X,et,p.state.transmissionRenderTarget[m.id]),ar.upload(O,za(Ct),ne,Lt)),N.isShaderMaterial&&N.uniformsNeedUpdate===!0&&(ar.upload(O,za(Ct),ne,Lt),N.uniformsNeedUpdate=!1),N.isSpriteMaterial&&te.setValue(O,"center",F.center),te.setValue(O,"modelViewMatrix",F.modelViewMatrix),te.setValue(O,"normalMatrix",F.normalMatrix),te.setValue(O,"modelMatrix",F.matrixWorld),N.isShaderMaterial||N.isRawShaderMaterial){let Ue=N.uniformsGroups;for(let Ze=0,_n=Ue.length;Ze<_n;Ze++){let On=Ue[Ze];Zt.update(On,ae),Zt.bind(On,ae)}}return ae}function Ga(m,E){m.ambientLightColor.needsUpdate=E,m.lightProbe.needsUpdate=E,m.directionalLights.needsUpdate=E,m.directionalLightShadows.needsUpdate=E,m.pointLights.needsUpdate=E,m.pointLightShadows.needsUpdate=E,m.spotLights.needsUpdate=E,m.spotLightShadows.needsUpdate=E,m.rectAreaLights.needsUpdate=E,m.hemisphereLights.needsUpdate=E}function Kl(m){return m.isMeshLambertMaterial||m.isMeshToonMaterial||m.isMeshPhongMaterial||m.isMeshStandardMaterial||m.isShadowMaterial||m.isShaderMaterial&&m.lights===!0}this.getActiveCubeFace=function(){return C},this.getActiveMipmapLevel=function(){return R},this.getRenderTarget=function(){return D},this.setRenderTargetTextures=function(m,E,I){let N=xt.get(m);N.__autoAllocateDepthBuffer=m.resolveDepthBuffer===!1,N.__autoAllocateDepthBuffer===!1&&(N.__useRenderToTexture=!1),xt.get(m.texture).__webglTexture=E,xt.get(m.depthTexture).__webglTexture=N.__autoAllocateDepthBuffer?void 0:I,N.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(m,E){let I=xt.get(m);I.__webglFramebuffer=E,I.__useDefaultFramebuffer=E===void 0};let mi=O.createFramebuffer();this.setRenderTarget=function(m,E=0,I=0){D=m,C=E,R=I;let N=!0,F=null,L=!1,J=!1;if(m){let W=xt.get(m);if(W.__useDefaultFramebuffer!==void 0)ot.bindFramebuffer(O.FRAMEBUFFER,null),N=!1;else if(W.__webglFramebuffer===void 0)Lt.setupRenderTarget(m);else if(W.__hasExternalTextures)Lt.rebindTextures(m,xt.get(m.texture).__webglTexture,xt.get(m.depthTexture).__webglTexture);else if(m.depthBuffer){let j=m.depthTexture;if(W.__boundDepthTexture!==j){if(j!==null&&xt.has(j)&&(m.width!==j.image.width||m.height!==j.image.height))throw new Error("WebGLRenderTarget: Attached DepthTexture is initialized to the incorrect size.");Lt.setupDepthRenderbuffer(m)}}let K=m.texture;(K.isData3DTexture||K.isDataArrayTexture||K.isCompressedArrayTexture)&&(J=!0);let rt=xt.get(m).__webglFramebuffer;m.isWebGLCubeRenderTarget?(Array.isArray(rt[E])?F=rt[E][I]:F=rt[E],L=!0):m.samples>0&&Lt.useMultisampledRTT(m)===!1?F=xt.get(m).__webglMultisampledFramebuffer:Array.isArray(rt)?F=rt[I]:F=rt,U.copy(m.viewport),B.copy(m.scissor),k=m.scissorTest}else U.copy(At).multiplyScalar(X).floor(),B.copy(zt).multiplyScalar(X).floor(),k=Kt;if(I!==0&&(F=mi),ot.bindFramebuffer(O.FRAMEBUFFER,F)&&N&&ot.drawBuffers(m,F),ot.viewport(U),ot.scissor(B),ot.setScissorTest(k),L){let W=xt.get(m.texture);O.framebufferTexture2D(O.FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_CUBE_MAP_POSITIVE_X+E,W.__webglTexture,I)}else if(J){let W=E;for(let K=0;K<m.textures.length;K++){let rt=xt.get(m.textures[K]);O.framebufferTextureLayer(O.FRAMEBUFFER,O.COLOR_ATTACHMENT0+K,rt.__webglTexture,I,W)}}else if(m!==null&&I!==0){let W=xt.get(m.texture);O.framebufferTexture2D(O.FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_2D,W.__webglTexture,I)}T=-1},this.readRenderTargetPixels=function(m,E,I,N,F,L,J,Y=0){if(!(m&&m.isWebGLRenderTarget)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let W=xt.get(m).__webglFramebuffer;if(m.isWebGLCubeRenderTarget&&J!==void 0&&(W=W[J]),W){ot.bindFramebuffer(O.FRAMEBUFFER,W);try{let K=m.textures[Y],rt=K.format,j=K.type;if(!lt.textureFormatReadable(rt)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(!lt.textureTypeReadable(j)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}E>=0&&E<=m.width-N&&I>=0&&I<=m.height-F&&(m.textures.length>1&&O.readBuffer(O.COLOR_ATTACHMENT0+Y),O.readPixels(E,I,N,F,qt.convert(rt),qt.convert(j),L))}finally{let K=D!==null?xt.get(D).__webglFramebuffer:null;ot.bindFramebuffer(O.FRAMEBUFFER,K)}}},this.readRenderTargetPixelsAsync=async function(m,E,I,N,F,L,J,Y=0){if(!(m&&m.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let W=xt.get(m).__webglFramebuffer;if(m.isWebGLCubeRenderTarget&&J!==void 0&&(W=W[J]),W)if(E>=0&&E<=m.width-N&&I>=0&&I<=m.height-F){ot.bindFramebuffer(O.FRAMEBUFFER,W);let K=m.textures[Y],rt=K.format,j=K.type;if(!lt.textureFormatReadable(rt))throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(!lt.textureTypeReadable(j))throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let pt=O.createBuffer();O.bindBuffer(O.PIXEL_PACK_BUFFER,pt),O.bufferData(O.PIXEL_PACK_BUFFER,L.byteLength,O.STREAM_READ),m.textures.length>1&&O.readBuffer(O.COLOR_ATTACHMENT0+Y),O.readPixels(E,I,N,F,qt.convert(rt),qt.convert(j),0);let Rt=D!==null?xt.get(D).__webglFramebuffer:null;ot.bindFramebuffer(O.FRAMEBUFFER,Rt);let yt=O.fenceSync(O.SYNC_GPU_COMMANDS_COMPLETE,0);return O.flush(),await Vu(O,yt,4),O.bindBuffer(O.PIXEL_PACK_BUFFER,pt),O.getBufferSubData(O.PIXEL_PACK_BUFFER,0,L),O.deleteBuffer(pt),O.deleteSync(yt),L}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(m,E=null,I=0){let N=Math.pow(2,-I),F=Math.floor(m.image.width*N),L=Math.floor(m.image.height*N),J=E!==null?E.x:0,Y=E!==null?E.y:0;Lt.setTexture2D(m,0),O.copyTexSubImage2D(O.TEXTURE_2D,I,0,0,J,Y,F,L),ot.unbindTexture()};let ni=O.createFramebuffer(),x=O.createFramebuffer();this.copyTextureToTexture=function(m,E,I=null,N=null,F=0,L=null){L===null&&(F!==0?(Ws("WebGLRenderer: copyTextureToTexture function signature has changed to support src and dst mipmap levels."),L=F,F=0):L=0);let J,Y,W,K,rt,j,pt,Rt,yt,wt=m.isCompressedTexture?m.mipmaps[L]:m.image;if(I!==null)J=I.max.x-I.min.x,Y=I.max.y-I.min.y,W=I.isBox3?I.max.z-I.min.z:1,K=I.min.x,rt=I.min.y,j=I.isBox3?I.min.z:0;else{let fe=Math.pow(2,-F);J=Math.floor(wt.width*fe),Y=Math.floor(wt.height*fe),m.isDataArrayTexture?W=wt.depth:m.isData3DTexture?W=Math.floor(wt.depth*fe):W=1,K=0,rt=0,j=0}N!==null?(pt=N.x,Rt=N.y,yt=N.z):(pt=0,Rt=0,yt=0);let Nt=qt.convert(E.format),Ct=qt.convert(E.type),Qt;E.isData3DTexture?(Lt.setTexture3D(E,0),Qt=O.TEXTURE_3D):E.isDataArrayTexture||E.isCompressedArrayTexture?(Lt.setTexture2DArray(E,0),Qt=O.TEXTURE_2D_ARRAY):(Lt.setTexture2D(E,0),Qt=O.TEXTURE_2D),O.pixelStorei(O.UNPACK_FLIP_Y_WEBGL,E.flipY),O.pixelStorei(O.UNPACK_PREMULTIPLY_ALPHA_WEBGL,E.premultiplyAlpha),O.pixelStorei(O.UNPACK_ALIGNMENT,E.unpackAlignment);let Jt=O.getParameter(O.UNPACK_ROW_LENGTH),ae=O.getParameter(O.UNPACK_IMAGE_HEIGHT),jt=O.getParameter(O.UNPACK_SKIP_PIXELS),pe=O.getParameter(O.UNPACK_SKIP_ROWS),Fe=O.getParameter(O.UNPACK_SKIP_IMAGES);O.pixelStorei(O.UNPACK_ROW_LENGTH,wt.width),O.pixelStorei(O.UNPACK_IMAGE_HEIGHT,wt.height),O.pixelStorei(O.UNPACK_SKIP_PIXELS,K),O.pixelStorei(O.UNPACK_SKIP_ROWS,rt),O.pixelStorei(O.UNPACK_SKIP_IMAGES,j);let te=m.isDataArrayTexture||m.isData3DTexture,ne=E.isDataArrayTexture||E.isData3DTexture;if(m.isDepthTexture){let fe=xt.get(m),Ue=xt.get(E),Ze=xt.get(fe.__renderTarget),_n=xt.get(Ue.__renderTarget);ot.bindFramebuffer(O.READ_FRAMEBUFFER,Ze.__webglFramebuffer),ot.bindFramebuffer(O.DRAW_FRAMEBUFFER,_n.__webglFramebuffer);for(let On=0;On<W;On++)te&&(O.framebufferTextureLayer(O.READ_FRAMEBUFFER,O.COLOR_ATTACHMENT0,xt.get(m).__webglTexture,F,j+On),O.framebufferTextureLayer(O.DRAW_FRAMEBUFFER,O.COLOR_ATTACHMENT0,xt.get(E).__webglTexture,L,yt+On)),O.blitFramebuffer(K,rt,J,Y,pt,Rt,J,Y,O.DEPTH_BUFFER_BIT,O.NEAREST);ot.bindFramebuffer(O.READ_FRAMEBUFFER,null),ot.bindFramebuffer(O.DRAW_FRAMEBUFFER,null)}else if(F!==0||m.isRenderTargetTexture||xt.has(m)){let fe=xt.get(m),Ue=xt.get(E);ot.bindFramebuffer(O.READ_FRAMEBUFFER,ni),ot.bindFramebuffer(O.DRAW_FRAMEBUFFER,x);for(let Ze=0;Ze<W;Ze++)te?O.framebufferTextureLayer(O.READ_FRAMEBUFFER,O.COLOR_ATTACHMENT0,fe.__webglTexture,F,j+Ze):O.framebufferTexture2D(O.READ_FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_2D,fe.__webglTexture,F),ne?O.framebufferTextureLayer(O.DRAW_FRAMEBUFFER,O.COLOR_ATTACHMENT0,Ue.__webglTexture,L,yt+Ze):O.framebufferTexture2D(O.DRAW_FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_2D,Ue.__webglTexture,L),F!==0?O.blitFramebuffer(K,rt,J,Y,pt,Rt,J,Y,O.COLOR_BUFFER_BIT,O.NEAREST):ne?O.copyTexSubImage3D(Qt,L,pt,Rt,yt+Ze,K,rt,J,Y):O.copyTexSubImage2D(Qt,L,pt,Rt,K,rt,J,Y);ot.bindFramebuffer(O.READ_FRAMEBUFFER,null),ot.bindFramebuffer(O.DRAW_FRAMEBUFFER,null)}else ne?m.isDataTexture||m.isData3DTexture?O.texSubImage3D(Qt,L,pt,Rt,yt,J,Y,W,Nt,Ct,wt.data):E.isCompressedArrayTexture?O.compressedTexSubImage3D(Qt,L,pt,Rt,yt,J,Y,W,Nt,wt.data):O.texSubImage3D(Qt,L,pt,Rt,yt,J,Y,W,Nt,Ct,wt):m.isDataTexture?O.texSubImage2D(O.TEXTURE_2D,L,pt,Rt,J,Y,Nt,Ct,wt.data):m.isCompressedTexture?O.compressedTexSubImage2D(O.TEXTURE_2D,L,pt,Rt,wt.width,wt.height,Nt,wt.data):O.texSubImage2D(O.TEXTURE_2D,L,pt,Rt,J,Y,Nt,Ct,wt);O.pixelStorei(O.UNPACK_ROW_LENGTH,Jt),O.pixelStorei(O.UNPACK_IMAGE_HEIGHT,ae),O.pixelStorei(O.UNPACK_SKIP_PIXELS,jt),O.pixelStorei(O.UNPACK_SKIP_ROWS,pe),O.pixelStorei(O.UNPACK_SKIP_IMAGES,Fe),L===0&&E.generateMipmaps&&O.generateMipmap(Qt),ot.unbindTexture()},this.initRenderTarget=function(m){xt.get(m).__webglFramebuffer===void 0&&Lt.setupRenderTarget(m)},this.initTexture=function(m){m.isCubeTexture?Lt.setTextureCube(m,0):m.isData3DTexture?Lt.setTexture3D(m,0):m.isDataArrayTexture||m.isCompressedArrayTexture?Lt.setTexture2DArray(m,0):Lt.setTexture2D(m,0),ot.unbindTexture()},this.resetState=function(){C=0,R=0,D=null,ot.reset(),Ut.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return $n}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(t){this._outputColorSpace=t;let e=this.getContext();e.drawingBufferColorSpace=_e._getDrawingBufferColorSpace(t),e.unpackColorSpace=_e._getUnpackColorSpace()}};var zn=Uint8Array,cr=Uint16Array,A1=Int32Array,bf=new zn([0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,0,0,0,0]),Tf=new zn([0,0,0,0,1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11,12,12,13,13,0,0]),R1=new zn([16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15]),Af=function(s,t){for(var e=new cr(31),n=0;n<31;++n)e[n]=t+=1<<s[n-1];for(var i=new A1(e[30]),n=1;n<30;++n)for(var r=e[n];r<e[n+1];++r)i[r]=r-e[n]<<5|n;return{b:e,r:i}},Rf=Af(bf,2),Cf=Rf.b,C1=Rf.r;Cf[28]=258,C1[258]=28;var If=Af(Tf,0),I1=If.b,qy=If.r,Sh=new cr(32768);for(we=0;we<32768;++we)Li=(we&43690)>>1|(we&21845)<<1,Li=(Li&52428)>>2|(Li&13107)<<2,Li=(Li&61680)>>4|(Li&3855)<<4,Sh[we]=((Li&65280)>>8|(Li&255)<<8)>>1;var Li,we,ga=(function(s,t,e){for(var n=s.length,i=0,r=new cr(t);i<n;++i)s[i]&&++r[s[i]-1];var a=new cr(t);for(i=1;i<t;++i)a[i]=a[i-1]+r[i-1]<<1;var o;if(e){o=new cr(1<<t);var l=15-t;for(i=0;i<n;++i)if(s[i])for(var c=i<<4|s[i],h=t-s[i],u=a[s[i]-1]++<<h,d=u|(1<<h)-1;u<=d;++u)o[Sh[u]>>l]=c}else for(o=new cr(n),i=0;i<n;++i)s[i]&&(o[i]=Sh[a[s[i]-1]++]>>15-s[i]);return o}),va=new zn(288);for(we=0;we<144;++we)va[we]=8;var we;for(we=144;we<256;++we)va[we]=9;var we;for(we=256;we<280;++we)va[we]=7;var we;for(we=280;we<288;++we)va[we]=8;var we,Pf=new zn(32);for(we=0;we<32;++we)Pf[we]=5;var we;var P1=ga(va,9,1);var L1=ga(Pf,5,1),_h=function(s){for(var t=s[0],e=1;e<s.length;++e)s[e]>t&&(t=s[e]);return t},ti=function(s,t,e){var n=t/8|0;return(s[n]|s[n+1]<<8)>>(t&7)&e},Mh=function(s,t){var e=t/8|0;return(s[e]|s[e+1]<<8|s[e+2]<<16)>>(t&7)},D1=function(s){return(s+7)/8|0},U1=function(s,t,e){return(t==null||t<0)&&(t=0),(e==null||e>s.length)&&(e=s.length),new zn(s.subarray(t,e))};var N1=["unexpected EOF","invalid block type","invalid length/literal","invalid distance","stream finished","no stream handler",,"no callback","invalid UTF-8 data","extra field too long","date not in range 1980-2099","filename too long","stream finishing","invalid zip data"],ei=function(s,t,e){var n=new Error(t||N1[s]);if(n.code=s,Error.captureStackTrace&&Error.captureStackTrace(n,ei),!e)throw n;return n},F1=function(s,t,e,n){var i=s.length,r=n?n.length:0;if(!i||t.f&&!t.l)return e||new zn(0);var a=!e,o=a||t.i!=2,l=t.i;a&&(e=new zn(i*3));var c=function($t){var de=e.length;if($t>de){var O=new zn(Math.max(de*2,$t));O.set(e),e=O}},h=t.f||0,u=t.p||0,d=t.b||0,f=t.l,v=t.d,_=t.m,g=t.n,p=i*8;do{if(!f){h=ti(s,u,1);var S=ti(s,u+1,3);if(u+=3,S)if(S==1)f=P1,v=L1,_=9,g=5;else if(S==2){var C=ti(s,u,31)+257,R=ti(s,u+10,15)+4,D=C+ti(s,u+5,31)+1;u+=14;for(var T=new zn(D),w=new zn(19),U=0;U<R;++U)w[R1[U]]=ti(s,u+U*3,7);u+=R*3;for(var B=_h(w),k=(1<<B)-1,V=ga(w,B,1),U=0;U<D;){var Z=V[ti(s,u,k)];u+=Z&15;var M=Z>>4;if(M<16)T[U++]=M;else{var G=0,et=0;for(M==16?(et=3+ti(s,u,3),u+=2,G=T[U-1]):M==17?(et=3+ti(s,u,7),u+=3):M==18&&(et=11+ti(s,u,127),u+=7);et--;)T[U++]=G}}var X=T.subarray(0,C),ut=T.subarray(C);_=_h(X),g=_h(ut),f=ga(X,_,1),v=ga(ut,g,1)}else ei(1);else{var M=D1(u)+4,y=s[M-4]|s[M-3]<<8,A=M+y;if(A>i){l&&ei(0);break}o&&c(d+y),e.set(s.subarray(M,A),d),t.b=d+=y,t.p=u=A*8,t.f=h;continue}if(u>p){l&&ei(0);break}}o&&c(d+131072);for(var ft=(1<<_)-1,At=(1<<g)-1,zt=u;;zt=u){var G=f[Mh(s,u)&ft],Kt=G>>4;if(u+=G&15,u>p){l&&ei(0);break}if(G||ei(2),Kt<256)e[d++]=Kt;else if(Kt==256){zt=u,f=null;break}else{var re=Kt-254;if(Kt>264){var U=Kt-257,st=bf[U];re=ti(s,u,(1<<st)-1)+Cf[U],u+=st}var q=v[Mh(s,u)&At],nt=q>>4;q||ei(3),u+=q&15;var ut=I1[nt];if(nt>3){var st=Tf[nt];ut+=Mh(s,u)&(1<<st)-1,u+=st}if(u>p){l&&ei(0);break}o&&c(d+131072);var vt=d+re;if(d<ut){var Ft=r-ut,Bt=Math.min(ut,vt);for(Ft+d<0&&ei(3);d<Bt;++d)e[d]=n[Ft+d]}for(;d<vt;++d)e[d]=e[d-ut]}}t.l=f,t.p=zt,t.b=d,t.f=h,f&&(h=1,t.m=_,t.d=v,t.n=g)}while(!h);return d!=e.length&&a?U1(e,0,d):e.subarray(0,d)};var O1=new zn(0);var B1=function(s,t){return((s[0]&15)!=8||s[0]>>4>7||(s[0]<<8|s[1])%31)&&ei(6,"invalid zlib data"),(s[1]>>5&1)==+!t&&ei(6,"invalid zlib data: "+(s[1]&32?"need":"unexpected")+" dictionary"),(s[1]>>3&4)+2};function xa(s,t){return F1(s.subarray(B1(s,t&&t.dictionary),-4),{i:2},t&&t.out,t&&t.dictionary)}var H1=typeof TextDecoder<"u"&&new TextDecoder,z1=0;try{H1.decode(O1,{stream:!0}),z1=1}catch{}var Bl=class extends ta{constructor(t){super(t),this.type=bn,this.outputFormat=nn}parse(t){let T=Math.pow(2.7182818,2.2);function w(x,m){let E=0;for(let N=0;N<65536;++N)(N==0||x[N>>3]&1<<(N&7))&&(m[E++]=N);let I=E-1;for(;E<65536;)m[E++]=0;return I}function U(x){for(let m=0;m<16384;m++)x[m]={},x[m].len=0,x[m].lit=0,x[m].p=null}let B={l:0,c:0,lc:0};function k(x,m,E,I,N){for(;E<x;)m=m<<8|qt(I,N),E+=8;E-=x,B.l=m>>E&(1<<x)-1,B.c=m,B.lc=E}let V=new Array(59);function Z(x){for(let E=0;E<=58;++E)V[E]=0;for(let E=0;E<65537;++E)V[x[E]]+=1;let m=0;for(let E=58;E>0;--E){let I=m+V[E]>>1;V[E]=m,m=I}for(let E=0;E<65537;++E){let I=x[E];I>0&&(x[E]=I|V[I]++<<6)}}function G(x,m,E,I,N,F){let L=m,J=0,Y=0;for(;I<=N;I++){if(L.value-m.value>E)return!1;k(6,J,Y,x,L);let W=B.l;if(J=B.c,Y=B.lc,F[I]=W,W==63){if(L.value-m.value>E)throw new Error("Something wrong with hufUnpackEncTable");k(8,J,Y,x,L);let K=B.l+6;if(J=B.c,Y=B.lc,I+K>N+1)throw new Error("Something wrong with hufUnpackEncTable");for(;K--;)F[I++]=0;I--}else if(W>=59){let K=W-59+2;if(I+K>N+1)throw new Error("Something wrong with hufUnpackEncTable");for(;K--;)F[I++]=0;I--}}Z(F)}function et(x){return x&63}function X(x){return x>>6}function ut(x,m,E,I){for(;m<=E;m++){let N=X(x[m]),F=et(x[m]);if(N>>F)throw new Error("Invalid table entry");if(F>14){let L=I[N>>F-14];if(L.len)throw new Error("Invalid table entry");if(L.lit++,L.p){let J=L.p;L.p=new Array(L.lit);for(let Y=0;Y<L.lit-1;++Y)L.p[Y]=J[Y]}else L.p=new Array(1);L.p[L.lit-1]=m}else if(F){let L=0;for(let J=1<<14-F;J>0;J--){let Y=I[(N<<14-F)+L];if(Y.len||Y.p)throw new Error("Invalid table entry");Y.len=F,Y.lit=m,L++}}}return!0}let ft={c:0,lc:0};function At(x,m,E,I){x=x<<8|qt(E,I),m+=8,ft.c=x,ft.lc=m}let zt={c:0,lc:0};function Kt(x,m,E,I,N,F,L,J,Y){if(x==m){I<8&&(At(E,I,N,F),E=ft.c,I=ft.lc),I-=8;let W=E>>I;if(W=new Uint8Array([W])[0],J.value+W>Y)return!1;let K=L[J.value-1];for(;W-- >0;)L[J.value++]=K}else if(J.value<Y)L[J.value++]=x;else return!1;zt.c=E,zt.lc=I}function re(x){return x&65535}function st(x){let m=re(x);return m>32767?m-65536:m}let q={a:0,b:0};function nt(x,m){let E=st(x),N=st(m),F=E+(N&1)+(N>>1),L=F,J=F-N;q.a=L,q.b=J}function vt(x,m){let E=re(x),I=re(m),N=E-(I>>1)&65535,F=I+N-32768&65535;q.a=F,q.b=N}function Ft(x,m,E,I,N,F,L){let J=L<16384,Y=E>N?N:E,W=1,K,rt;for(;W<=Y;)W<<=1;for(W>>=1,K=W,W>>=1;W>=1;){rt=0;let j=rt+F*(N-K),pt=F*W,Rt=F*K,yt=I*W,wt=I*K,Nt,Ct,Qt,Jt;for(;rt<=j;rt+=Rt){let ae=rt,jt=rt+I*(E-K);for(;ae<=jt;ae+=wt){let pe=ae+yt,Fe=ae+pt,te=Fe+yt;J?(nt(x[ae+m],x[Fe+m]),Nt=q.a,Qt=q.b,nt(x[pe+m],x[te+m]),Ct=q.a,Jt=q.b,nt(Nt,Ct),x[ae+m]=q.a,x[pe+m]=q.b,nt(Qt,Jt),x[Fe+m]=q.a,x[te+m]=q.b):(vt(x[ae+m],x[Fe+m]),Nt=q.a,Qt=q.b,vt(x[pe+m],x[te+m]),Ct=q.a,Jt=q.b,vt(Nt,Ct),x[ae+m]=q.a,x[pe+m]=q.b,vt(Qt,Jt),x[Fe+m]=q.a,x[te+m]=q.b)}if(E&W){let pe=ae+pt;J?nt(x[ae+m],x[pe+m]):vt(x[ae+m],x[pe+m]),Nt=q.a,x[pe+m]=q.b,x[ae+m]=Nt}}if(N&W){let ae=rt,jt=rt+I*(E-K);for(;ae<=jt;ae+=wt){let pe=ae+yt;J?nt(x[ae+m],x[pe+m]):vt(x[ae+m],x[pe+m]),Nt=q.a,x[pe+m]=q.b,x[ae+m]=Nt}}K=W,W>>=1}return rt}function Bt(x,m,E,I,N,F,L,J,Y){let W=0,K=0,rt=L,j=Math.trunc(I.value+(N+7)/8);for(;I.value<j;)for(At(W,K,E,I),W=ft.c,K=ft.lc;K>=14;){let Rt=W>>K-14&16383,yt=m[Rt];if(yt.len)K-=yt.len,Kt(yt.lit,F,W,K,E,I,J,Y,rt),W=zt.c,K=zt.lc;else{if(!yt.p)throw new Error("hufDecode issues");let wt;for(wt=0;wt<yt.lit;wt++){let Nt=et(x[yt.p[wt]]);for(;K<Nt&&I.value<j;)At(W,K,E,I),W=ft.c,K=ft.lc;if(K>=Nt&&X(x[yt.p[wt]])==(W>>K-Nt&(1<<Nt)-1)){K-=Nt,Kt(yt.p[wt],F,W,K,E,I,J,Y,rt),W=zt.c,K=zt.lc;break}}if(wt==yt.lit)throw new Error("hufDecode issues")}}let pt=8-N&7;for(W>>=pt,K-=pt;K>0;){let Rt=m[W<<14-K&16383];if(Rt.len)K-=Rt.len,Kt(Rt.lit,F,W,K,E,I,J,Y,rt),W=zt.c,K=zt.lc;else throw new Error("hufDecode issues")}return!0}function $t(x,m,E,I,N,F){let L={value:0},J=E.value,Y=Xt(m,E),W=Xt(m,E);E.value+=4;let K=Xt(m,E);if(E.value+=4,Y<0||Y>=65537||W<0||W>=65537)throw new Error("Something wrong with HUF_ENCSIZE");let rt=new Array(65537),j=new Array(16384);U(j);let pt=I-(E.value-J);if(G(x,E,pt,Y,W,rt),K>8*(I-(E.value-J)))throw new Error("Something wrong with hufUncompress");ut(rt,Y,W,j),Bt(rt,j,x,E,K,W,F,N,L)}function de(x,m,E){for(let I=0;I<E;++I)m[I]=x[m[I]]}function O(x){for(let m=1;m<x.length;m++){let E=x[m-1]+x[m]-128;x[m]=E}}function dt(x,m){let E=0,I=Math.floor((x.length+1)/2),N=0,F=x.length-1;for(;!(N>F||(m[N++]=x[E++],N>F));)m[N++]=x[I++]}function at(x){let m=x.byteLength,E=new Array,I=0,N=new DataView(x);for(;m>0;){let F=N.getInt8(I++);if(F<0){let L=-F;m-=L+1;for(let J=0;J<L;J++)E.push(N.getUint8(I++))}else{let L=F;m-=2;let J=N.getUint8(I++);for(let Y=0;Y<L+1;Y++)E.push(J)}}return E}function lt(x,m,E,I,N,F){let L=new DataView(F.buffer),J=E[x.idx[0]].width,Y=E[x.idx[0]].height,W=3,K=Math.floor(J/8),rt=Math.ceil(J/8),j=Math.ceil(Y/8),pt=J-(rt-1)*8,Rt=Y-(j-1)*8,yt={value:0},wt=new Array(W),Nt=new Array(W),Ct=new Array(W),Qt=new Array(W),Jt=new Array(W);for(let jt=0;jt<W;++jt)Jt[jt]=m[x.idx[jt]],wt[jt]=jt<1?0:wt[jt-1]+rt*j,Nt[jt]=new Float32Array(64),Ct[jt]=new Uint16Array(64),Qt[jt]=new Uint16Array(rt*64);for(let jt=0;jt<j;++jt){let pe=8;jt==j-1&&(pe=Rt);let Fe=8;for(let ne=0;ne<rt;++ne){ne==rt-1&&(Fe=pt);for(let fe=0;fe<W;++fe)Ct[fe].fill(0),Ct[fe][0]=N[wt[fe]++],Pt(yt,I,Ct[fe]),xt(Ct[fe],Nt[fe]),Lt(Nt[fe]);W==3&&ie(Nt);for(let fe=0;fe<W;++fe)ee(Nt[fe],Qt[fe],ne*64)}let te=0;for(let ne=0;ne<W;++ne){let fe=E[x.idx[ne]].type;for(let Ue=8*jt;Ue<8*jt+pe;++Ue){te=Jt[ne][Ue];for(let Ze=0;Ze<K;++Ze){let _n=Ze*64+(Ue&7)*8;L.setUint16(te+0*fe,Qt[ne][_n+0],!0),L.setUint16(te+2*fe,Qt[ne][_n+1],!0),L.setUint16(te+4*fe,Qt[ne][_n+2],!0),L.setUint16(te+6*fe,Qt[ne][_n+3],!0),L.setUint16(te+8*fe,Qt[ne][_n+4],!0),L.setUint16(te+10*fe,Qt[ne][_n+5],!0),L.setUint16(te+12*fe,Qt[ne][_n+6],!0),L.setUint16(te+14*fe,Qt[ne][_n+7],!0),te+=16*fe}}if(K!=rt)for(let Ue=8*jt;Ue<8*jt+pe;++Ue){let Ze=Jt[ne][Ue]+8*K*2*fe,_n=K*64+(Ue&7)*8;for(let On=0;On<Fe;++On)L.setUint16(Ze+On*2*fe,Qt[ne][_n+On],!0)}}}let ae=new Uint16Array(J);L=new DataView(F.buffer);for(let jt=0;jt<W;++jt){E[x.idx[jt]].decoded=!0;let pe=E[x.idx[jt]].type;if(E[jt].type==2)for(let Fe=0;Fe<Y;++Fe){let te=Jt[jt][Fe];for(let ne=0;ne<J;++ne)ae[ne]=L.getUint16(te+ne*2*pe,!0);for(let ne=0;ne<J;++ne)L.setFloat32(te+ne*2*pe,Q(ae[ne]),!0)}}}function ot(x,m,E,I,N,F){let L=new DataView(F.buffer),J=E[x],Y=J.width,W=J.height,K=Math.ceil(Y/8),rt=Math.ceil(W/8),j=Math.floor(Y/8),pt=Y-(K-1)*8,Rt=W-(rt-1)*8,yt={value:0},wt=0,Nt=new Float32Array(64),Ct=new Uint16Array(64),Qt=new Uint16Array(K*64);for(let Jt=0;Jt<rt;++Jt){let ae=8;Jt==rt-1&&(ae=Rt);for(let jt=0;jt<K;++jt)Ct.fill(0),Ct[0]=N[wt++],Pt(yt,I,Ct),xt(Ct,Nt),Lt(Nt),ee(Nt,Qt,jt*64);for(let jt=8*Jt;jt<8*Jt+ae;++jt){let pe=m[x][jt];for(let Fe=0;Fe<j;++Fe){let te=Fe*64+(jt&7)*8;for(let ne=0;ne<8;++ne)L.setUint16(pe+ne*2*J.type,Qt[te+ne],!0);pe+=16*J.type}if(K!=j){let Fe=j*64+(jt&7)*8;for(let te=0;te<pt;++te)L.setUint16(pe+te*2*J.type,Qt[Fe+te],!0)}}}J.decoded=!0}function Pt(x,m,E){let I,N=1;for(;N<64;)I=m[x.value],I==65280?N=64:I>>8==255?N+=I&255:(E[N]=I,N++),x.value++}function xt(x,m){m[0]=Q(x[0]),m[1]=Q(x[1]),m[2]=Q(x[5]),m[3]=Q(x[6]),m[4]=Q(x[14]),m[5]=Q(x[15]),m[6]=Q(x[27]),m[7]=Q(x[28]),m[8]=Q(x[2]),m[9]=Q(x[4]),m[10]=Q(x[7]),m[11]=Q(x[13]),m[12]=Q(x[16]),m[13]=Q(x[26]),m[14]=Q(x[29]),m[15]=Q(x[42]),m[16]=Q(x[3]),m[17]=Q(x[8]),m[18]=Q(x[12]),m[19]=Q(x[17]),m[20]=Q(x[25]),m[21]=Q(x[30]),m[22]=Q(x[41]),m[23]=Q(x[43]),m[24]=Q(x[9]),m[25]=Q(x[11]),m[26]=Q(x[18]),m[27]=Q(x[24]),m[28]=Q(x[31]),m[29]=Q(x[40]),m[30]=Q(x[44]),m[31]=Q(x[53]),m[32]=Q(x[10]),m[33]=Q(x[19]),m[34]=Q(x[23]),m[35]=Q(x[32]),m[36]=Q(x[39]),m[37]=Q(x[45]),m[38]=Q(x[52]),m[39]=Q(x[54]),m[40]=Q(x[20]),m[41]=Q(x[22]),m[42]=Q(x[33]),m[43]=Q(x[38]),m[44]=Q(x[46]),m[45]=Q(x[51]),m[46]=Q(x[55]),m[47]=Q(x[60]),m[48]=Q(x[21]),m[49]=Q(x[34]),m[50]=Q(x[37]),m[51]=Q(x[47]),m[52]=Q(x[50]),m[53]=Q(x[56]),m[54]=Q(x[59]),m[55]=Q(x[61]),m[56]=Q(x[35]),m[57]=Q(x[36]),m[58]=Q(x[48]),m[59]=Q(x[49]),m[60]=Q(x[57]),m[61]=Q(x[58]),m[62]=Q(x[62]),m[63]=Q(x[63])}function Lt(x){let m=.5*Math.cos(.7853975),E=.5*Math.cos(3.14159/16),I=.5*Math.cos(3.14159/8),N=.5*Math.cos(3*3.14159/16),F=.5*Math.cos(5*3.14159/16),L=.5*Math.cos(3*3.14159/8),J=.5*Math.cos(7*3.14159/16),Y=new Array(4),W=new Array(4),K=new Array(4),rt=new Array(4);for(let j=0;j<8;++j){let pt=j*8;Y[0]=I*x[pt+2],Y[1]=L*x[pt+2],Y[2]=I*x[pt+6],Y[3]=L*x[pt+6],W[0]=E*x[pt+1]+N*x[pt+3]+F*x[pt+5]+J*x[pt+7],W[1]=N*x[pt+1]-J*x[pt+3]-E*x[pt+5]-F*x[pt+7],W[2]=F*x[pt+1]-E*x[pt+3]+J*x[pt+5]+N*x[pt+7],W[3]=J*x[pt+1]-F*x[pt+3]+N*x[pt+5]-E*x[pt+7],K[0]=m*(x[pt+0]+x[pt+4]),K[3]=m*(x[pt+0]-x[pt+4]),K[1]=Y[0]+Y[3],K[2]=Y[1]-Y[2],rt[0]=K[0]+K[1],rt[1]=K[3]+K[2],rt[2]=K[3]-K[2],rt[3]=K[0]-K[1],x[pt+0]=rt[0]+W[0],x[pt+1]=rt[1]+W[1],x[pt+2]=rt[2]+W[2],x[pt+3]=rt[3]+W[3],x[pt+4]=rt[3]-W[3],x[pt+5]=rt[2]-W[2],x[pt+6]=rt[1]-W[1],x[pt+7]=rt[0]-W[0]}for(let j=0;j<8;++j)Y[0]=I*x[16+j],Y[1]=L*x[16+j],Y[2]=I*x[48+j],Y[3]=L*x[48+j],W[0]=E*x[8+j]+N*x[24+j]+F*x[40+j]+J*x[56+j],W[1]=N*x[8+j]-J*x[24+j]-E*x[40+j]-F*x[56+j],W[2]=F*x[8+j]-E*x[24+j]+J*x[40+j]+N*x[56+j],W[3]=J*x[8+j]-F*x[24+j]+N*x[40+j]-E*x[56+j],K[0]=m*(x[j]+x[32+j]),K[3]=m*(x[j]-x[32+j]),K[1]=Y[0]+Y[3],K[2]=Y[1]-Y[2],rt[0]=K[0]+K[1],rt[1]=K[3]+K[2],rt[2]=K[3]-K[2],rt[3]=K[0]-K[1],x[0+j]=rt[0]+W[0],x[8+j]=rt[1]+W[1],x[16+j]=rt[2]+W[2],x[24+j]=rt[3]+W[3],x[32+j]=rt[3]-W[3],x[40+j]=rt[2]-W[2],x[48+j]=rt[1]-W[1],x[56+j]=rt[0]-W[0]}function ie(x){for(let m=0;m<64;++m){let E=x[0][m],I=x[1][m],N=x[2][m];x[0][m]=E+1.5747*N,x[1][m]=E-.1873*I-.4682*N,x[2][m]=E+1.8556*I}}function ee(x,m,E){for(let I=0;I<64;++I)m[E+I]=qs.toHalfFloat(P(x[I]))}function P(x){return x<=1?Math.sign(x)*Math.pow(Math.abs(x),2.2):Math.sign(x)*Math.pow(T,Math.abs(x)-1)}function b(x){return new DataView(x.array.buffer,x.offset.value,x.size)}function $(x){let m=x.viewer.buffer.slice(x.offset.value,x.offset.value+x.size),E=new Uint8Array(at(m)),I=new Uint8Array(E.length);return O(E),dt(E,I),new DataView(I.buffer)}function tt(x){let m=x.array.slice(x.offset.value,x.offset.value+x.size),E=xa(m),I=new Uint8Array(E.length);return O(E),dt(E,I),new DataView(I.buffer)}function gt(x){let m=x.viewer,E={value:x.offset.value},I=new Uint16Array(x.columns*x.lines*(x.inputChannels.length*x.type)),N=new Uint8Array(8192),F=0,L=new Array(x.inputChannels.length);for(let Rt=0,yt=x.inputChannels.length;Rt<yt;Rt++)L[Rt]={},L[Rt].start=F,L[Rt].end=L[Rt].start,L[Rt].nx=x.columns,L[Rt].ny=x.lines,L[Rt].size=x.type,F+=L[Rt].nx*L[Rt].ny*L[Rt].size;let J=Ht(m,E),Y=Ht(m,E);if(Y>=8192)throw new Error("Something is wrong with PIZ_COMPRESSION BITMAP_SIZE");if(J<=Y)for(let Rt=0;Rt<Y-J+1;Rt++)N[Rt+J]=Ut(m,E);let W=new Uint16Array(65536),K=w(N,W),rt=Xt(m,E);$t(x.array,m,E,rt,I,F);for(let Rt=0;Rt<x.inputChannels.length;++Rt){let yt=L[Rt];for(let wt=0;wt<L[Rt].size;++wt)Ft(I,yt.start+wt,yt.nx,yt.size,yt.ny,yt.nx*yt.size,K)}de(W,I,F);let j=0,pt=new Uint8Array(I.buffer.byteLength);for(let Rt=0;Rt<x.lines;Rt++)for(let yt=0;yt<x.inputChannels.length;yt++){let wt=L[yt],Nt=wt.nx*wt.size,Ct=new Uint8Array(I.buffer,wt.end*2,Nt*2);pt.set(Ct,j),j+=Nt*2,wt.end+=Nt}return new DataView(pt.buffer)}function it(x){let m=x.array.slice(x.offset.value,x.offset.value+x.size),E=xa(m),I=x.inputChannels.length*x.lines*x.columns*x.totalBytes,N=new ArrayBuffer(I),F=new DataView(N),L=0,J=0,Y=new Array(4);for(let W=0;W<x.lines;W++)for(let K=0;K<x.inputChannels.length;K++){let rt=0;switch(x.inputChannels[K].pixelType){case 1:Y[0]=L,Y[1]=Y[0]+x.columns,L=Y[1]+x.columns;for(let pt=0;pt<x.columns;++pt){let Rt=E[Y[0]++]<<8|E[Y[1]++];rt+=Rt,F.setUint16(J,rt,!0),J+=2}break;case 2:Y[0]=L,Y[1]=Y[0]+x.columns,Y[2]=Y[1]+x.columns,L=Y[2]+x.columns;for(let pt=0;pt<x.columns;++pt){let Rt=E[Y[0]++]<<24|E[Y[1]++]<<16|E[Y[2]++]<<8;rt+=Rt,F.setUint32(J,rt,!0),J+=4}break}}return F}function kt(x){let m=x.viewer,E={value:x.offset.value},I=new Uint8Array(x.columns*x.lines*(x.inputChannels.length*x.type*2)),N={version:Zt(m,E),unknownUncompressedSize:Zt(m,E),unknownCompressedSize:Zt(m,E),acCompressedSize:Zt(m,E),dcCompressedSize:Zt(m,E),rleCompressedSize:Zt(m,E),rleUncompressedSize:Zt(m,E),rleRawSize:Zt(m,E),totalAcUncompressedCount:Zt(m,E),totalDcUncompressedCount:Zt(m,E),acCompression:Zt(m,E)};if(N.version<2)throw new Error("EXRLoader.parse: "+mi.compression+" version "+N.version+" is unsupported");let F=new Array,L=Ht(m,E)-2;for(;L>0;){let yt=Tt(m.buffer,E),wt=Ut(m,E),Nt=wt>>2&3,Ct=(wt>>4)-1,Qt=new Int8Array([Ct])[0],Jt=Ut(m,E);F.push({name:yt,index:Qt,type:Jt,compression:Nt}),L-=yt.length+3}let J=mi.channels,Y=new Array(x.inputChannels.length);for(let yt=0;yt<x.inputChannels.length;++yt){let wt=Y[yt]={},Nt=J[yt];wt.name=Nt.name,wt.compression=0,wt.decoded=!1,wt.type=Nt.pixelType,wt.pLinear=Nt.pLinear,wt.width=x.columns,wt.height=x.lines}let W={idx:new Array(3)};for(let yt=0;yt<x.inputChannels.length;++yt){let wt=Y[yt];for(let Nt=0;Nt<F.length;++Nt){let Ct=F[Nt];wt.name==Ct.name&&(wt.compression=Ct.compression,Ct.index>=0&&(W.idx[Ct.index]=yt),wt.offset=yt)}}let K,rt,j;if(N.acCompressedSize>0)switch(N.acCompression){case 0:K=new Uint16Array(N.totalAcUncompressedCount),$t(x.array,m,E,N.acCompressedSize,K,N.totalAcUncompressedCount);break;case 1:let yt=x.array.slice(E.value,E.value+N.totalAcUncompressedCount),wt=xa(yt);K=new Uint16Array(wt.buffer),E.value+=N.totalAcUncompressedCount;break}if(N.dcCompressedSize>0){let yt={array:x.array,offset:E,size:N.dcCompressedSize};rt=new Uint16Array(tt(yt).buffer),E.value+=N.dcCompressedSize}if(N.rleRawSize>0){let yt=x.array.slice(E.value,E.value+N.rleCompressedSize),wt=xa(yt);j=at(wt.buffer),E.value+=N.rleCompressedSize}let pt=0,Rt=new Array(Y.length);for(let yt=0;yt<Rt.length;++yt)Rt[yt]=new Array;for(let yt=0;yt<x.lines;++yt)for(let wt=0;wt<Y.length;++wt)Rt[wt].push(pt),pt+=Y[wt].width*x.type*2;W.idx[0]!==void 0&&Y[W.idx[0]]&&lt(W,Rt,Y,K,rt,I);for(let yt=0;yt<Y.length;++yt){let wt=Y[yt];if(!wt.decoded)switch(wt.compression){case 2:let Nt=0,Ct=0;for(let Qt=0;Qt<x.lines;++Qt){let Jt=Rt[yt][Nt];for(let ae=0;ae<wt.width;++ae){for(let jt=0;jt<2*wt.type;++jt)I[Jt++]=j[Ct+jt*wt.width*wt.height];Ct++}Nt++}break;case 1:ot(yt,Rt,Y,K,rt,I);break;default:throw new Error("EXRLoader.parse: unsupported channel compression")}}return new DataView(I.buffer)}function Tt(x,m){let E=new Uint8Array(x),I=0;for(;E[m.value+I]!=0;)I+=1;let N=new TextDecoder().decode(E.slice(m.value,m.value+I));return m.value=m.value+I+1,N}function Vt(x,m,E){let I=new TextDecoder().decode(new Uint8Array(x).slice(m.value,m.value+E));return m.value=m.value+E,I}function Gt(x,m){let E=It(x,m),I=Xt(x,m);return[E,I]}function _t(x,m){let E=Xt(x,m),I=Xt(x,m);return[E,I]}function It(x,m){let E=x.getInt32(m.value,!0);return m.value=m.value+4,E}function Xt(x,m){let E=x.getUint32(m.value,!0);return m.value=m.value+4,E}function qt(x,m){let E=x[m.value];return m.value=m.value+1,E}function Ut(x,m){let E=x.getUint8(m.value);return m.value=m.value+1,E}let Zt=function(x,m){let E;return"getBigInt64"in DataView.prototype?E=Number(x.getBigInt64(m.value,!0)):E=x.getUint32(m.value+4,!0)+Number(x.getUint32(m.value,!0)<<32),m.value+=8,E};function z(x,m){let E=x.getFloat32(m.value,!0);return m.value+=4,E}function bt(x,m){return qs.toHalfFloat(z(x,m))}function Q(x){let m=(x&31744)>>10,E=x&1023;return(x>>15?-1:1)*(m?m===31?E?NaN:1/0:Math.pow(2,m-15)*(1+E/1024):6103515625e-14*(E/1024))}function Ht(x,m){let E=x.getUint16(m.value,!0);return m.value+=2,E}function Mt(x,m){return Q(Ht(x,m))}function ht(x,m,E,I){let N=E.value,F=[];for(;E.value<N+I-1;){let L=Tt(m,E),J=It(x,E),Y=Ut(x,E);E.value+=3;let W=It(x,E),K=It(x,E);F.push({name:L,pixelType:J,pLinear:Y,xSampling:W,ySampling:K})}return E.value+=1,F}function Wt(x,m){let E=z(x,m),I=z(x,m),N=z(x,m),F=z(x,m),L=z(x,m),J=z(x,m),Y=z(x,m),W=z(x,m);return{redX:E,redY:I,greenX:N,greenY:F,blueX:L,blueY:J,whiteX:Y,whiteY:W}}function se(x,m){let E=["NO_COMPRESSION","RLE_COMPRESSION","ZIPS_COMPRESSION","ZIP_COMPRESSION","PIZ_COMPRESSION","PXR24_COMPRESSION","B44_COMPRESSION","B44A_COMPRESSION","DWAA_COMPRESSION","DWAB_COMPRESSION"],I=Ut(x,m);return E[I]}function Ce(x,m){let E=It(x,m),I=It(x,m),N=It(x,m),F=It(x,m);return{xMin:E,yMin:I,xMax:N,yMax:F}}function Ee(x,m){let E=["INCREASING_Y","DECREASING_Y","RANDOM_Y"],I=Ut(x,m);return E[I]}function Xn(x,m){let E=["ENVMAP_LATLONG","ENVMAP_CUBE"],I=Ut(x,m);return E[I]}function Fn(x,m){let E=["ONE_LEVEL","MIPMAP_LEVELS","RIPMAP_LEVELS"],I=["ROUND_DOWN","ROUND_UP"],N=Xt(x,m),F=Xt(x,m),L=Ut(x,m);return{xSize:N,ySize:F,levelMode:E[L&15],roundingMode:I[L>>4]}}function Fa(x,m){let E=z(x,m),I=z(x,m);return[E,I]}function pi(x,m){let E=z(x,m),I=z(x,m),N=z(x,m);return[E,I,N]}function pr(x,m,E,I,N){if(I==="string"||I==="stringvector"||I==="iccProfile")return Vt(m,E,N);if(I==="chlist")return ht(x,m,E,N);if(I==="chromaticities")return Wt(x,E);if(I==="compression")return se(x,E);if(I==="box2i")return Ce(x,E);if(I==="envmap")return Xn(x,E);if(I==="tiledesc")return Fn(x,E);if(I==="lineOrder")return Ee(x,E);if(I==="float")return z(x,E);if(I==="v2f")return Fa(x,E);if(I==="v3f")return pi(x,E);if(I==="int")return It(x,E);if(I==="rational")return Gt(x,E);if(I==="timecode")return _t(x,E);if(I==="preview")return E.value+=N,"skipped";E.value+=N}function Oa(x,m){let E=Math.log2(x);return m=="ROUND_DOWN"?Math.floor(E):Math.ceil(E)}function Ba(x,m,E){let I=0;switch(x.levelMode){case"ONE_LEVEL":I=1;break;case"MIPMAP_LEVELS":I=Oa(Math.max(m,E),x.roundingMode)+1;break;case"RIPMAP_LEVELS":throw new Error("THREE.EXRLoader: RIPMAP_LEVELS tiles currently unsupported.")}return I}function Ki(x,m,E,I){let N=new Array(x);for(let F=0;F<x;F++){let L=1<<F,J=m/L|0;I=="ROUND_UP"&&J*L<m&&(J+=1);let Y=Math.max(J,1);N[F]=(Y+E-1)/E|0}return N}function Ha(){let x=this,m=x.offset,E={value:0};for(let I=0;I<x.tileCount;I++){let N=It(x.viewer,m),F=It(x.viewer,m);m.value+=8,x.size=Xt(x.viewer,m);let L=N*x.blockWidth,J=F*x.blockHeight;x.columns=L+x.blockWidth>x.width?x.width-L:x.blockWidth,x.lines=J+x.blockHeight>x.height?x.height-J:x.blockHeight;let Y=x.columns*x.totalBytes,K=x.size<x.lines*Y?x.uncompress(x):b(x);m.value+=x.size;for(let rt=0;rt<x.lines;rt++){let j=rt*x.columns*x.totalBytes;for(let pt=0;pt<x.inputChannels.length;pt++){let Rt=mi.channels[pt].name,yt=x.channelByteOffsets[Rt]*x.columns,wt=x.decodeChannels[Rt];if(wt===void 0)continue;E.value=j+yt;let Nt=(x.height-(1+J+rt))*x.outLineWidth;for(let Ct=0;Ct<x.columns;Ct++){let Qt=Nt+(Ct+L)*x.outputChannels+wt;x.byteArray[Qt]=x.getter(K,E)}}}}}function ws(){let x=this,m=x.offset,E={value:0};for(let I=0;I<x.height/x.blockHeight;I++){let N=It(x.viewer,m)-mi.dataWindow.yMin;x.size=Xt(x.viewer,m),x.lines=N+x.blockHeight>x.height?x.height-N:x.blockHeight;let F=x.columns*x.totalBytes,J=x.size<x.lines*F?x.uncompress(x):b(x);m.value+=x.size;for(let Y=0;Y<x.blockHeight;Y++){let W=I*x.blockHeight,K=Y+x.scanOrder(W);if(K>=x.height)continue;let rt=Y*F,j=(x.height-1-K)*x.outLineWidth;for(let pt=0;pt<x.inputChannels.length;pt++){let Rt=mi.channels[pt].name,yt=x.channelByteOffsets[Rt]*x.columns,wt=x.decodeChannels[Rt];if(wt!==void 0){E.value=rt+yt;for(let Nt=0;Nt<x.columns;Nt++){let Ct=j+Nt*x.outputChannels+wt;x.byteArray[Ct]=x.getter(J,E)}}}}}}function za(x,m,E){let I={};if(x.getUint32(0,!0)!=20000630)throw new Error("THREE.EXRLoader: Provided file doesn't appear to be in OpenEXR format.");I.version=x.getUint8(4);let N=x.getUint8(5);I.spec={singleTile:!!(N&2),longName:!!(N&4),deepFormat:!!(N&8),multiPart:!!(N&16)},E.value=8;let F=!0;for(;F;){let L=Tt(m,E);if(L==="")F=!1;else{let J=Tt(m,E),Y=Xt(x,E),W=pr(x,m,E,J,Y);W===void 0?console.warn(`THREE.EXRLoader: Skipped unknown header attribute type '${J}'.`):I[L]=W}}if((N&-7)!=0)throw console.error("THREE.EXRHeader:",I),new Error("THREE.EXRLoader: Provided file is currently unsupported.");return I}function ka(x,m,E,I,N,F){let L={size:0,viewer:m,array:E,offset:I,width:x.dataWindow.xMax-x.dataWindow.xMin+1,height:x.dataWindow.yMax-x.dataWindow.yMin+1,inputChannels:x.channels,channelByteOffsets:{},shouldExpand:!1,scanOrder:null,totalBytes:null,columns:null,lines:null,type:null,uncompress:null,getter:null,format:null,colorSpace:hn};switch(x.compression){case"NO_COMPRESSION":L.blockHeight=1,L.uncompress=b;break;case"RLE_COMPRESSION":L.blockHeight=1,L.uncompress=$;break;case"ZIPS_COMPRESSION":L.blockHeight=1,L.uncompress=tt;break;case"ZIP_COMPRESSION":L.blockHeight=16,L.uncompress=tt;break;case"PIZ_COMPRESSION":L.blockHeight=32,L.uncompress=gt;break;case"PXR24_COMPRESSION":L.blockHeight=16,L.uncompress=it;break;case"DWAA_COMPRESSION":L.blockHeight=32,L.uncompress=kt;break;case"DWAB_COMPRESSION":L.blockHeight=256,L.uncompress=kt;break;default:throw new Error("EXRLoader.parse: "+x.compression+" is unsupported")}let J={};for(let j of x.channels)switch(j.name){case"Y":case"R":case"G":case"B":case"A":J[j.name]=!0,L.type=j.pixelType}let Y=!1,W=!1;if(J.R&&J.G&&J.B)L.outputChannels=4;else if(J.Y)L.outputChannels=1;else throw new Error("EXRLoader.parse: file contains unsupported data channels.");switch(L.outputChannels){case 4:F==nn?(Y=!J.A,L.format=nn,L.colorSpace=hn,L.outputChannels=4,L.decodeChannels={R:0,G:1,B:2,A:3}):F==Pi?(L.format=Pi,L.colorSpace=hn,L.outputChannels=2,L.decodeChannels={R:0,G:1}):F==Ii?(L.format=Ii,L.colorSpace=hn,L.outputChannels=1,L.decodeChannels={R:0}):W=!0;break;case 1:F==nn?(Y=!0,L.format=nn,L.colorSpace=hn,L.outputChannels=4,L.shouldExpand=!0,L.decodeChannels={Y:0}):F==Pi?(L.format=Pi,L.colorSpace=hn,L.outputChannels=2,L.shouldExpand=!0,L.decodeChannels={Y:0}):F==Ii?(L.format=Ii,L.colorSpace=hn,L.outputChannels=1,L.decodeChannels={Y:0}):W=!0;break;default:W=!0}if(W)throw new Error("EXRLoader.parse: invalid output format for specified file.");if(L.type==1)switch(N){case xn:L.getter=Mt;break;case bn:L.getter=Ht;break}else if(L.type==2)switch(N){case xn:L.getter=z;break;case bn:L.getter=bt}else throw new Error("EXRLoader.parse: unsupported pixelType "+L.type+" for "+x.compression+".");L.columns=L.width;let K=L.width*L.height*L.outputChannels;switch(N){case xn:L.byteArray=new Float32Array(K),Y&&L.byteArray.fill(1,0,K);break;case bn:L.byteArray=new Uint16Array(K),Y&&L.byteArray.fill(15360,0,K);break;default:console.error("THREE.EXRLoader: unsupported type: ",N);break}let rt=0;for(let j of x.channels)L.decodeChannels[j.name]!==void 0&&(L.channelByteOffsets[j.name]=rt),rt+=j.pixelType*2;if(L.totalBytes=rt,L.outLineWidth=L.width*L.outputChannels,x.lineOrder==="INCREASING_Y"?L.scanOrder=j=>j:L.scanOrder=j=>L.height-1-j,x.spec.singleTile){L.blockHeight=x.tiles.ySize,L.blockWidth=x.tiles.xSize;let j=Ba(x.tiles,L.width,L.height),pt=Ki(j,L.width,x.tiles.xSize,x.tiles.roundingMode),Rt=Ki(j,L.height,x.tiles.ySize,x.tiles.roundingMode);L.tileCount=pt[0]*Rt[0];for(let yt=0;yt<j;yt++)for(let wt=0;wt<Rt[yt];wt++)for(let Nt=0;Nt<pt[yt];Nt++)Zt(m,I);L.decode=Ha.bind(L)}else{L.blockWidth=L.width;let j=Math.ceil(L.height/L.blockHeight);for(let pt=0;pt<j;pt++)Zt(m,I);L.decode=ws.bind(L)}return L}let Va={value:0},Ga=new DataView(t),Kl=new Uint8Array(t),mi=za(Ga,t,Va),ni=ka(mi,Ga,Kl,Va,this.type,this.outputFormat);if(ni.decode(),ni.shouldExpand){let x=ni.byteArray;if(this.outputFormat==nn)for(let m=0;m<x.length;m+=4)x[m+2]=x[m+1]=x[m];else if(this.outputFormat==Pi)for(let m=0;m<x.length;m+=2)x[m+1]=x[m]}return{header:mi,width:ni.width,height:ni.height,data:ni.byteArray,format:ni.format,colorSpace:ni.colorSpace,type:this.type}}setDataType(t){return this.type=t,this}setOutputFormat(t){return this.outputFormat=t,this}load(t,e,n,i){function r(a,o){a.colorSpace=o.colorSpace,a.minFilter=Ke,a.magFilter=Ke,a.generateMipmaps=!1,a.flipY=!1,e&&e(a,o)}return super.load(t,r,n,i)}};var ve=1920,xe=1080;function Lf(s,t){ve=s,xe=t}var St=(s=0,t=0,e=0)=>new H(s,t,e),Oe=s=>Math.max(0,Math.min(1,s)),Ss=(s,t,e)=>Math.max(t,Math.min(e,s)),Be=(s,t,e)=>s+(t-s)*e,Ve=s=>(s=Oe(s),s*s*(3-2*s)),kn=s=>(s=Oe(s),s*s*s*(s*(s*6-15)+10)),Se=s=>1-Math.pow(1-Oe(s),3),Df=s=>1-Math.pow(1-Oe(s),5);var Dt=(s,t,e,n=kn)=>t==null?0:n((s-t)/Math.max(.001,e)),ya=(s,t,e,n=.6,i=.45)=>Math.min(Dt(s,t,n,Se),1-Dt(s,e-i,i,Ve));function qe(s){let t=s>>>0;return()=>{t|=0,t=t+1831565813|0;let e=Math.imul(t^t>>>15,1|t);return e=e+Math.imul(e^e>>>7,61|e)^e,((e^e>>>14)>>>0)/4294967296}}function me(s,t){let e=document.createElement("canvas");return e.width=s,e.height=t,[e,e.getContext("2d")]}function ye(s,t=!0,e=8){let n=new Js(s);return t&&(n.colorSpace=Je),n.anisotropy=e,n.generateMipmaps=!0,n.minFilter=Qn,n}function fn(s,t,e,n,i,r){s.beginPath(),s.roundRect(t,e,n,i,r)}function hr(s,t,e,n,i=600,r="Inter",a=14){let o=n;do{if(s.font=`${i} ${o}px "${r}"`,s.measureText(t).width<=e)break;o-=1}while(o>a);return o}function Hl(s,t,e){let n=[],i="";for(let r of String(t).split(/\s+/)){let a=i?i+" "+r:r;s.measureText(a).width>e&&i?(n.push(i),i=r):i=a}return i&&n.push(i),n}var V1=new ea,Eh=new Map;function dn(s,t=!0){let e=s+t;if(Eh.has(e))return Eh.get(e);let n=V1.loadAsync(s).then(i=>(i.colorSpace=t?Je:jn,i.anisotropy=8,i));return Eh.set(e,n),n}var Ms;function je(){if(Ms)return Ms;let[s,t]=me(512,512),e=qe(11),n=t.createImageData(512,512);for(let i=0;i<512*512;i++){let r=170+e()*60;n.data[i*4]=n.data[i*4+1]=n.data[i*4+2]=r,n.data[i*4+3]=255}t.putImageData(n,0,0),t.globalAlpha=.25;for(let i=0;i<160;i++){t.strokeStyle=e()<.5?"#fff":"#555",t.lineWidth=e()*1.2,t.beginPath();let r=e()*512,a=e()*512;t.moveTo(r,a),t.lineTo(r+(e()-.5)*160,a+(e()-.5)*40),t.stroke()}return Ms=new Js(s),Ms.wrapS=Ms.wrapT=We,Ms.anisotropy=8,Ms}function Uf(s,t,e){let n=new os,i=-s/2,r=-t/2;return n.moveTo(i+e,r),n.lineTo(i+s-e,r),n.absarc(i+s-e,r+e,e,-Math.PI/2,0),n.lineTo(i+s,r+t-e),n.absarc(i+s-e,r+t-e,e,0,Math.PI/2),n.lineTo(i+e,r+t),n.absarc(i+e,r+t-e,e,Math.PI/2,Math.PI),n.lineTo(i,r+e),n.absarc(i+e,r+e,e,Math.PI,Math.PI*1.5),n}function Vn(s,t,e,n=10){let i=new Kr(Uf(s,t,e),n),r=i.attributes.position,a=i.attributes.uv;for(let o=0;o<r.count;o++)a.setXY(o,r.getX(o)/s+.5,r.getY(o)/t+.5);return i}function hi(s,t,e,n,i=.02,r=10){let a=new $r(Uf(s-2*i,t-2*i,Math.max(.001,n-i)),{depth:Math.max(5e-4,e-2*i),bevelEnabled:!0,bevelSize:i,bevelThickness:i,bevelSegments:4,curveSegments:r});return a.translate(0,0,-(e-2*i)/2),a.computeVertexNormals(),a}var G1="out vec2 uv; void main(){ uv=vec2((gl_VertexID<<1)&2, gl_VertexID&2); gl_Position=vec4(uv*2.-1.,0.,1.); }",Di=(s,t,e={})=>new Qr({glslVersion:pa,vertexShader:`precision highp float; precision highp int;
`+G1,fragmentShader:`precision highp float; precision highp int; precision highp sampler2D; in vec2 uv; out vec4 o;
`+s,uniforms:t,depthTest:!1,depthWrite:!1,...e}),zl=class{constructor(t,e,n){this.r=t,this.w=e,this.h=n;let i=new ze;i.setAttribute("position",new Ge(new Float32Array(9),3)),this.tri=new ct(i,null),this.tri.frustumCulled=!1,this.sc=new ke,this.sc.add(this.tri),this.cam=new rs;let r={type:bn,minFilter:Ke,magFilter:Ke,depthBuffer:!1};this.main=new ln(e,n,{type:bn,samples:4,depthTexture:new as(e,n,li)}),this.half=new ln(e>>1,n>>1,r),this.q1=new ln(Math.round(e/3.2),Math.round(n/3.2),r),this.q2=new ln(this.q1.width,this.q1.height,r),this.mips=[];let a=e>>1,o=n>>1;for(let h=0;h<6;h++)this.mips.push([new ln(a,o,r),new ln(a,o,r)]),a=Math.max(2,a>>1),o=Math.max(2,o>>1);this.out=[0,1].map(()=>new ln(e,n,{type:Dn,depthBuffer:!1}));let l=h=>({value:h});this.mPre=Di(`uniform sampler2D t; uniform vec2 px; uniform float thr;
      vec3 f(vec2 d){ vec3 c=min(texture(t,uv+d*px).rgb,vec3(40.)); float l=max(c.r,max(c.g,c.b)); return c*max(0.,l-thr)/max(l,1e-4)/(1.+l*.12); }
      void main(){ o=vec4((f(vec2(-1,-1))+f(vec2(1,-1))+f(vec2(-1,1))+f(vec2(1,1)))*.25,1.); }`,{t:l(null),px:l(new mt),thr:l(1)}),this.mDown=Di("uniform sampler2D t; uniform vec2 px; void main(){ vec3 c=texture(t,uv).rgb*4.; c+=texture(t,uv+px*vec2(1,1)).rgb+texture(t,uv+px*vec2(-1,1)).rgb+texture(t,uv+px*vec2(1,-1)).rgb+texture(t,uv+px*vec2(-1,-1)).rgb; o=vec4(c/8.,1.); }",{t:l(null),px:l(new mt)}),this.mUp=Di(`uniform sampler2D t, b; uniform vec2 px; uniform float k; void main(){ vec3 c=texture(t,uv+px*vec2(-2,0)).rgb+texture(t,uv+px*vec2(2,0)).rgb+texture(t,uv+px*vec2(0,2)).rgb+texture(t,uv+px*vec2(0,-2)).rgb;
      c+=2.*(texture(t,uv+px*vec2(-1,1)).rgb+texture(t,uv+px*vec2(1,1)).rgb+texture(t,uv+px*vec2(1,-1)).rgb+texture(t,uv+px*vec2(-1,-1)).rgb); o=vec4(texture(b,uv).rgb+c/12.*k,1.); }`,{t:l(null),b:l(null),px:l(new mt),k:l(1)});let c=`uniform sampler2D d; uniform float near, far, focus, ap; float lin(vec2 u){ float z=texture(d,u).r*2.-1.; return 2.*near*far/(far+near-z*(far-near)); }
      float coc(float z){ return clamp((1./focus-1./z)*ap,-1.,1.); }`;this.mCoc=Di(c+"uniform sampler2D t; uniform vec2 px; void main(){ vec3 c=vec3(0.); float w=0.; float k=coc(lin(uv)); for(int i=0;i<4;i++){ vec2 q=uv+px*(vec2(i&1,i>>1)-.5); vec3 s=min(texture(t,q).rgb,vec3(30.)); float l=1./(1.+max(s.r,max(s.g,s.b))*.25); c+=s*l; w+=l; } o=vec4(c/w,k); }",{t:l(null),d:l(null),px:l(new mt),near:l(.1),far:l(100),focus:l(5),ap:l(0)}),this.mQ=Di("uniform sampler2D t; uniform vec2 px; void main(){ vec4 c=vec4(0.); for(int i=0;i<4;i++){ vec4 s=texture(t,uv+px*(vec2(i&1,i>>1)-.5)*1.5); c+=s; } o=c*.25; }",{t:l(null),px:l(new mt)}),this.mDof=Di(`uniform sampler2D t; uniform vec2 px; uniform float R; void main(){ vec4 c=texture(t,uv); float ca=abs(c.a)*R; vec3 s=c.rgb; float n=1.; float mx=ca;
      for(int r=1;r<=4;r++){ float rad=float(r)*R*.25; int N=r*7; for(int i=0;i<N;i++){ float a=(float(i)+float(r)*.5)*6.2831853/float(N); vec4 k=texture(t,uv+vec2(cos(a),sin(a))*rad*px); float sz=abs(k.a)*R; if(k.a>c.a+.02) sz=min(sz,ca*1.6); float m=smoothstep(rad-R*.22,rad+R*.04,sz); s+=k.rgb*m; n+=m; mx=max(mx,sz*m); } } o=vec4(s/n,mx/R); }`,{t:l(null),px:l(new mt),R:l(8)}),this.mFin=Di(c+`uniform sampler2D t, bl, df; uniform float flat_; uniform float bloom, expo, sat, con, vig, grain, seed, dim, warm; uniform bool dof; uniform vec3 lift, gain;
      vec3 rrt(vec3 v){ vec3 a=v*(v+.0245786)-.000090537; vec3 b=v*(.983729*v+.4329510)+.238081; return a/b; }
      vec3 aces(vec3 c){ const mat3 A=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777); const mat3 B=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602); return clamp(B*rrt(A*(c/.6)),0.,1.); }
      float h(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
      void main(){ vec3 c=texture(t,uv).rgb; if(dof){ vec2 e=.6/vec2(textureSize(df,0)); vec4 b=(texture(df,uv+e)+texture(df,uv-e)+texture(df,uv+vec2(e.x,-e.y))+texture(df,uv+vec2(-e.x,e.y)))*.25; float k=abs(coc(lin(uv))); c=mix(c,b.rgb,smoothstep(.05,.30,max(k,b.a*.85))); }
        c+=texture(bl,uv).rgb*bloom; c*=expo; c=c*gain+lift*.01; vec2 q=uv-.5; float v=1.-vig*smoothstep(.12,.72,dot(q,q)*1.6); c*=v; c=mix(aces(c),clamp(c/(1.+max(vec3(0.),c-.82)*.9),0.,1.),flat_);
        c=pow(c,vec3(1./2.2)); float l=dot(c,vec3(.2126,.7152,.0722)); c=mix(vec3(l),c,sat); c=(c-.5)*con+.5; c=mix(c,c*vec3(1.05,1.,.92),warm); c*=1.-dim;
        c+=(h(gl_FragCoord.xy+seed)-.5)*grain; o=vec4(clamp(c,0.,1.),1.); }`,{flat_:l(0),t:l(null),bl:l(null),df:l(null),d:l(null),near:l(.1),far:l(100),focus:l(5),ap:l(0),dof:l(!1),bloom:l(.6),expo:l(1),sat:l(1.06),con:l(1.04),vig:l(.75),grain:l(.028),seed:l(0),dim:l(0),warm:l(0),lift:l(new H),gain:l(new H(1,1,1))}),this.mMix=Di("uniform sampler2D a, b; uniform float k; void main(){ vec3 A=texture(a,uv).rgb, B=texture(b,uv).rgb; o=vec4(mix(A,B,k),1.); }",{a:l(null),b:l(null),k:l(0)}),this.mCopy=Di("uniform sampler2D t; void main(){ o=vec4(texture(t,uv).rgb,1.); }",{t:l(null)})}run(t,e){this.tri.material=t,this.r.setRenderTarget(e),this.r.render(this.sc,this.cam)}draw(t,e,n,i,r){let a=this.r;a.setRenderTarget(this.main),a.setClearColor(0,1),a.clear(),a.render(t,e);let o=this.mFin.uniforms,l=n.bloom??.6,c=this.mPre.uniforms;c.t.value=this.main.texture,c.px.value.set(.5/this.w,.5/this.h),c.thr.value=n.threshold??1,this.run(this.mPre,this.mips[0][0]);for(let d=1;d<this.mips.length;d++){let f=this.mips[d-1][0],v=this.mDown.uniforms;v.t.value=f.texture,v.px.value.set(.5/f.width*2,.5/f.height*2),this.run(this.mDown,this.mips[d][0])}let h=this.mips[this.mips.length-1][0];for(let d=this.mips.length-2;d>=0;d--){let f=this.mUp.uniforms;f.t.value=h.texture,f.b.value=this.mips[d][0].texture,f.px.value.set(.5/h.width,.5/h.height),f.k.value=n.spread??.92,this.run(this.mUp,this.mips[d][1]),h=this.mips[d][1]}let u=(n.aperture||0)>0;if(o.dof.value=u,u){let d=this.mCoc.uniforms;d.t.value=this.main.texture,d.d.value=this.main.depthTexture,d.px.value.set(1/this.w,1/this.h);for(let _ of[d,o])_.near.value=e.near,_.far.value=e.far,_.focus.value=n.focus,_.ap.value=n.aperture;o.d.value=this.main.depthTexture,this.run(this.mCoc,this.half);let f=this.mQ.uniforms;f.t.value=this.half.texture,f.px.value.set(1/this.half.width,1/this.half.height),this.run(this.mQ,this.q1);let v=this.mDof.uniforms;v.t.value=this.q1.texture,v.px.value.set(1/this.q1.width,1/this.q1.height),v.R.value=8*Math.min(this.w,this.h)/1080,this.run(this.mDof,this.q2),o.df.value=this.q2.texture}o.flat_.value=n.flat??0,o.t.value=this.main.texture,o.bl.value=h.texture,o.bloom.value=l*.34,o.expo.value=n.exposure??1,o.sat.value=n.sat??1.06,o.con.value=n.contrast??1.05,o.vig.value=n.vignette??.75,o.grain.value=n.grain??.026,o.warm.value=n.warm??0,o.dim.value=n.dim??0,o.seed.value=r,o.lift.value.fromArray(n.lift||[0,0,0]),o.gain.value.fromArray(n.gain||[1,1,1]),this.run(this.mFin,this.out[i])}present(t=0){if(t<=0)this.mCopy.uniforms.t.value=this.out[0].texture,this.run(this.mCopy,null);else{let e=this.mMix.uniforms;e.a.value=this.out[0].texture,e.b.value=this.out[1].texture,e.k.value=t,this.run(this.mMix,null)}}};var Ye=(s,t,e=34,n={})=>({pos:s.clone?s.clone():St(...s),look:t.clone?t.clone():St(...t),fov:e,shift:n.shift||[0,0],dolly:n.dolly??.07,az:n.az??.05,el:n.el??0,move:n.move,cut:!!n.cut,focus:n.focus,aperture:n.aperture,track:n.track}),Ui=new ds,_a=new ds,kl=new ds;function Nf(s,t){let e=s.pos.clone().sub(s.look);Ui.setFromVector3(e),Ui.radius*=1-s.dolly*t,Ui.theta+=s.az*t,Ui.phi=Math.max(.05,Math.min(Math.PI-.05,Ui.phi-s.el*t));let n=s.look.clone();s.track&&n.addScaledVector(St(...s.track),t);let i=Ui.radius;return{pos:e.setFromSpherical(Ui).add(n),look:n,fov:s.fov,shift:s.shift,focus:s.focus??i,aperture:s.aperture}}function W1(s,t,e){let n=s.look.clone().lerp(t.look,e);_a.setFromVector3(s.pos.clone().sub(s.look)),kl.setFromVector3(t.pos.clone().sub(t.look));let i=kl.theta-_a.theta;for(;i>Math.PI;)i-=2*Math.PI;for(;i<-Math.PI;)i+=2*Math.PI;Ui.set(Be(_a.radius,kl.radius,e),Be(_a.phi,kl.phi,e),_a.theta+i*e);let r=(a,o)=>a===void 0&&o===void 0?void 0:Be(a??o,o??a,e);return{pos:St().setFromSpherical(Ui).add(n),look:n,fov:Be(s.fov,t.fov,e),shift:[Be(s.shift[0],t.shift[0],e),Be(s.shift[1],t.shift[1],e)],focus:r(s.focus,t.focus),aperture:r(s.aperture,t.aperture)}}var Ma=class{constructor(t){this.k=t;for(let e=1;e<t.length;e++){let n=t[e].pose,i=this.endOf(e-1),r=i.pos.distanceTo(i.look),a=n.pos.clone().sub(n.look),o=a.length(),l=r/o;l>.78&&l<1&&i.look.distanceTo(n.look)<o*.3&&n.pos.copy(n.look).add(a.multiplyScalar(l))}}at(t){let e=0;for(;e+1<this.k.length&&t>=this.k[e+1].t;)e++;let n=this.k[e],i=n.end-n.t,r=Nf(n.pose,Ve(Oe((t-n.t)/i)));if(e===0||n.pose.cut)return r;let a=this.k[e-1],o=this.endOf(e-1),l=Math.min(n.pose.move??2,i*.75);return W1(o,r,kn((t-n.t)/l))}endOf(t){let e=this.k[t];return Nf(e.pose,1)}};var cn=(s,t="",e=document.getElementById("ui"))=>{let n=document.createElement("div");return n.className=s,n.innerHTML=t,e.appendChild(n),n.style.opacity=0,n},Sa=s=>String(s??"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;"),Ni=s=>Sa(s).replace(/\*\*(.+?)\*\*/g,"<b>$1</b>").replace(/\n/g,"<br>"),Vl=s=>Ni(s).split("<br>").map(t=>`<span class="ln"><span class="li">${t}</span></span>`).join(""),Ff="http://www.w3.org/2000/svg";function X1(s,t=18){let e=[],n=[],i=0;for(let r of s)n.length&&(i+r[0].length+1>t||n.length>=4)&&(e.push(n),n=[],i=0),n.push(r),i+=r[0].length+1,/[.?!,:;]["')]?$/.test(r[0])&&(e.push(n),n=[],i=0);return n.length&&e.push(n),e}var Gl=class{constructor(t){this.s=t;let e=document.documentElement.style;if(e.setProperty("--acc",t.accentCss),e.setProperty("--warm",t.warmCss||"#ffc36b"),this.scrim=cn("scrim"),this.scrimL=cn("scrimL"),this.glow=cn("ahaglow"),this.svg=document.createElementNS(Ff,"svg"),this.svg.setAttribute("class","wires"),this.svg.setAttribute("viewBox",`0 0 ${ve} ${xe}`),document.getElementById("ui").appendChild(this.svg),this.brand=cn("brand",`<i></i>${Sa(t.brand||"REDDY LINUX")}`),this.dock=cn("dock"),this.credit=cn("credit"),this.items=[],this.tall=!!t.portrait,this.f=this.tall?.55:1,this.caps=this.tall?X1(t.scenes.flatMap(n=>n.beats.flatMap(i=>i.words||[]))).map(n=>({w:n,e:cn("cap",n.map(i=>`<span>${Sa(i[0])}</span>`).join(" ")),t0:n[0][1]-.06})):[],this.caps.forEach((n,i)=>{let r=this.caps[i+1],a=n.w[n.w.length-1][2];n.t1=r?Math.min(r.t0,a+.7):t.total+1}),this.bar=cn("bar",t.scenes.map(()=>"<u><s></s></u>").join("")),this.fill=[...this.bar.querySelectorAll("s")],[...this.bar.querySelectorAll("u")].forEach((n,i)=>{n.style.flexGrow=Math.max(.02,t.scenes[i].end-t.scenes[i].start)}),t.headline){let n=cn("headline",Vl(t.headline.join(`
`))+(t.kicker?`<div class="kick">${Ni(t.kicker)}</div>`:"")),i=t.scenes[0].start+(t.headlineAt??.5);this.items.push({k:"headline",e:n,t0:i,t1:i+(t.headlineFor??4.6),si:0})}t.scenes.forEach((n,i)=>{if(n.title&&!(i===0&&t.headline)){let r=cn("chapter",`<div class="no">${String(n.no).padStart(2,"0")}</div>${Vl(n.title)}`);this.items.push({k:"chapter",e:r,t0:n.start+.35,t1:n.start+3.1,si:i})}for(let r of n.acts){let a=r.until??r.end,o={a:r,t0:r.t,t1:a,si:i};if(r.act==="key"&&this.items.push({k:"key",e:cn("key"+(r.pos?" "+r.pos:""),`<div class="tick"></div>${Vl(r.text)}`),...o}),r.act==="aha"&&this.items.push({k:"aha",e:cn("aha",`<div class="lab"><i></i>${Sa(r.label||"NOW YOU KNOW")}<i></i></div>${Vl(r.text)}`),...o}),r.act==="num"&&this.items.push({k:"num",e:cn("num"+(r.pos?" "+r.pos:""),`<div class="v"></div><div class="l">${Ni(r.label||"")}</div>`),...o}),r.act==="label"||r.act==="pin"&&r.label){let l=document.createElementNS(Ff,"g");l.innerHTML='<path fill="none" stroke-width="2.5"/><circle r="6"/><circle class="hal" r="13" fill="none" stroke-width="2"/>',this.svg.appendChild(l),this.items.push({k:"label",e:cn("label",`<div class="t">${Ni(r.label)}</div>${r.sub?`<div class="s">${Ni(r.sub)}</div>`:""}`),g:l,...o})}r.act==="talk"&&this.items.push({k:"talk",e:cn("talk "+(r.who||"a"),`${r.name?`<div class="n">${Sa(r.name)}</div>`:""}<div class="t">${Ni(r.text)}</div>`),...o}),r.act==="quiz"&&this.items.push({k:"quiz",e:cn("quiz",`<div class="lab"><i></i>TAKE A GUESS<i></i></div><div class="q">${Ni(r.q)}</div><div class="os">${r.options.map((l,c)=>`<div class="o"><em>${"ABC"[c]}</em><span>${Ni(l)}</span></div>`).join("")}</div><svg class="ring" viewBox="0 0 100 100"><circle cx="50" cy="50" r="42"/><circle class="p" cx="50" cy="50" r="42" pathLength="100"/><text x="50" y="53">3</text></svg>`),...o}),r.act==="subscribe"&&this.items.push({k:"sub",e:cn("sub",'<div class="btn"><span class="a">Subscribe</span><span class="b">Subscribed</span></div><svg class="bell" viewBox="0 0 24 24"><path d="M12 22a2.2 2.2 0 0 0 2.2-2h-4.4A2.2 2.2 0 0 0 12 22zm7-6v-5a7 7 0 0 0-5.5-6.8V3.5a1.5 1.5 0 0 0-3 0v.7A7 7 0 0 0 5 11v5l-1.8 1.8a.7.7 0 0 0 .5 1.2h16.6a.7.7 0 0 0 .5-1.2z"/></svg><svg class="ptr" viewBox="0 0 24 24"><path d="M4 2l15 11.2-6.6.7 3.7 7.3-2.7 1.3-3.6-7.3L4 20z"/></svg>'),...o,t1:r.t+6*this.f}),r.act==="list"&&this.items.push({k:"list",e:cn("list",r.items.map(l=>`<div class="r"><i></i><span>${Ni(l)}</span></div>`).join("")),...o})}})}show(t,e){let n=e>.002;return t.__v!==n&&(t.style.display=n?"":"none",t.__v=n),n&&(t.style.opacity=e.toFixed(3)),n}rise(t,e,n,i=.8,r=.09){t.querySelectorAll(".li").forEach((a,o)=>{let l=Df((e-n-o*r)/i);a.style.transform=`translateY(${((1-l)*108).toFixed(2)}%)`})}draw(t,e){let n=this.s,i=n.scenes[e.si],r=0,a=0,o=0,l=1;this.show(this.brand,Dt(t,.2,.8,Se)*.92);let c=[];for(let d of this.items){let{e:f,t0:v,t1:_,a:g}=d;if(t<v-.05||t>_+.6||d.si!==e.si){this.show(f,0),d.g&&(d.g.style.display="none");continue}let p=ya(t,v,_);switch(d.k){case"headline":this.show(f,1-Dt(t,_-.5,.5)),this.rise(f,t,v,1.05,.16),a=Math.max(a,p);{let S=f.querySelector(".kick");S&&(S.style.opacity=Dt(t,v+.75,.7,Se),S.style.transform=`translateY(${((1-Dt(t,v+.75,.7,Se))*18).toFixed(1)}px)`)}break;case"chapter":this.show(f,1-Dt(t,_-.45,.45)),this.rise(f,t,v+.08,.95,.12);{let S=f.querySelector(".no"),M=Dt(t,v,.7,Se);S.style.opacity=M,S.style.transform=`translateX(${((1-M)*-26).toFixed(1)}px)`}a=Math.max(a,p*.95),r=Math.max(r,p*.8);break;case"key":this.show(f,1-Dt(t,_-.4,.4)),this.rise(f,t,v,.85),f.querySelector(".tick").style.transform=`scaleX(${Dt(t,v,.7,Se).toFixed(3)})`,g.pos==="left"?a=Math.max(a,p):r=Math.max(r,p);break;case"aha":this.show(f,1-Dt(t,_-.5,.5)),this.rise(f,t,v+.25,1,.14);{let S=f.querySelector(".lab"),M=Dt(t,v,.9,Se);S.style.opacity=M,S.style.letterSpacing=Be(.62,.34,M).toFixed(3)+"em",S.querySelectorAll("i").forEach(y=>y.style.transform=`scaleX(${M.toFixed(3)})`)}o=Math.max(o,ya(t,v-.15,_,.9,.6));break;case"num":{this.show(f,1-Dt(t,_-.45,.45));let S=Dt(t,v,g.dur||1.5,A=>1-Math.pow(1-Oe(A),4)),M=Be(g.from||0,g.value,S);if(f.querySelector(".v").textContent=(g.prefix||"")+M.toLocaleString("en-US",{minimumFractionDigits:g.dec||0,maximumFractionDigits:g.dec||0})+(g.suffix||""),!d.z){let A=f.querySelector(".v"),C=A.textContent;A.textContent=(g.prefix||"")+g.value.toLocaleString("en-US",{minimumFractionDigits:g.dec||0})+(g.suffix||""),d.z=Math.min(1,(g.width||900)/A.scrollWidth),A.style.fontSize=Math.round(250*d.z)+"px",A.textContent=C}let y=Dt(t,v,.8,Se);f.style.transform=`translateY(${((1-y)*30).toFixed(1)}px)`,f.style.opacity=Math.min(y,1-Dt(t,_-.45,.45)),a=Math.max(a,p);break}case"label":{let S=e.anchor(g.on??g.at_id),M=Math.min(Dt(t,v,.75,Se),1-Dt(t,_-.4,.4));if(!S||!S.ok){this.show(f,0),d.g.style.display="none";break}if(!this.show(f,M)){d.g.style.display="none";break}d.w||(d.w=f.offsetWidth,d.h=f.offsetHeight);let y=g.side||(S.x<ve*.5?"l":"r"),A=g.dx??(y==="r"?120:-120),C=g.dy??-110,R=S.x+A-(y==="l"?d.w:0),D=S.y+C-d.h/2;R=Ss(R,this.tall?40:72,ve-(this.tall?140:72)-d.w),D=Ss(D,this.tall?300:118,xe-(this.tall?700:190)-d.h);for(let X of c)R<X.x+X.w+16&&R+d.w+16>X.x&&D<X.y+X.h+12&&D+d.h+12>X.y&&(D=S.y<X.py?X.y-d.h-14:X.y+X.h+14);c.push({x:R,y:D,w:d.w,h:d.h,py:S.y}),f.style.transform=`translate(${R.toFixed(1)}px,${D.toFixed(1)}px)`,f.classList.toggle("L",y==="l");let T=y==="r"?R-14:R+d.w+14,w=D+d.h/2,U=d.g;U.style.display="",U.style.opacity=Math.min(1,M*1.6);let[B,k,V]=U.children,Z=y==="r"?T-34:T+34,G=Math.hypot(Z-S.x,w-S.y)+34,et=`M${S.x.toFixed(1)} ${S.y.toFixed(1)} L${Z.toFixed(1)} ${w.toFixed(1)} L${T.toFixed(1)} ${w.toFixed(1)}`;B.setAttribute("d",et),B.style.strokeDasharray=G,B.style.strokeDashoffset=G*(1-Dt(t,v-.1,.6,Ve));for(let X of[k,V])X.setAttribute("cx",S.x.toFixed(1)),X.setAttribute("cy",S.y.toFixed(1));break}case"talk":{let S=g.on?e.anchor(g.on):{x:ve/2,y:xe/2,ok:!0},M=Math.min(Dt(t,v,.55,Se),1-Dt(t,_-.35,.35));if(!S||!this.show(f,M))break;d.w||(d.w=f.offsetWidth,d.h=f.offsetHeight);let y=g.tail,A=Ss(y==="left"?S.x+(g.dx??70):y==="right"?S.x-d.w-(g.dx??70):S.x+(g.dx??0)-d.w*(g.ax??.5),this.tall?40:72,ve-(this.tall?140:72)-d.w),C=Ss(y?S.y-d.h/2+(g.dy??0):S.y+(g.dy??-40)-d.h,this.tall?300:118,xe-(this.tall?700:170)-d.h);y&&f.classList.add("t"+y[0]),f.style.transform=`translate(${A.toFixed(1)}px,${(C+(1-M)*22).toFixed(1)}px)`,f.style.setProperty("--tx",Ss(S.x-A,34,d.w-34).toFixed(0)+"px");break}case"quiz":{let S=g.revealT??_-1.2,M=Math.max(v+1.2,S-3);this.show(f,Math.min(Dt(t,v,.5,Se),1-Dt(t,_-.45,.45)));let y=f.querySelector(".lab");y.style.opacity=Dt(t,v,.6,Se);let A=f.querySelector(".q"),C=Dt(t,v+.15,.7,Se);A.style.opacity=C,A.style.transform=`translateY(${((1-C)*26).toFixed(1)}px)`;let R=Dt(t,S,.45,Se);[...f.querySelectorAll(".o")].forEach((U,B)=>{let k=Dt(t,v+.7+B*.28,.6,Se),V=B===g.answer;U.style.opacity=(k*(V?1:1-.68*R)).toFixed(3),U.style.transform=`translateY(${((1-k)*34).toFixed(1)}px) scale(${(1+(V?.06:-.03)*R).toFixed(4)})`,U.classList.toggle("good",V&&t>=S)});let D=f.querySelector(".ring"),T=Ss(S-t,0,3),w=Math.min(Dt(t,M,.3),1-Dt(t,S-.05,.2));D.style.opacity=w.toFixed(3),D.querySelector(".p").style.strokeDashoffset=(100*(1-T/3)).toFixed(2),D.querySelector("text").textContent=Math.max(1,Math.ceil(T)),o=Math.max(o,ya(t,v-.1,_,.7,.6));break}case"list":this.show(f,1-Dt(t,_-.4,.4)),[...f.children].forEach((M,y)=>{let A=g.times?g.times[y]:v+y*.7,C=Dt(t,A,.75,Se);M.style.opacity=C,M.style.transform=`translateX(${((1-C)*-34).toFixed(1)}px)`}),a=Math.max(a,p);break;case"sub":{let S=this.f,M=t-v;this.show(f,Math.min(Dt(M,0,.5*S,Se),1-Dt(M,5.5*S,.5))),f.style.transform=`translate(-50%,${((1-Dt(M,0,.6*S,Se))*(this.tall?-40:60)).toFixed(1)}px)`;let y=1.7*S,A=3.1*S;f.classList.toggle("done",M>=y);let C=f.querySelector(".btn"),R=f.querySelector(".bell"),D=f.querySelector(".ptr"),T=Z=>M>=Z&&M<Z+.16?.94:1;C.style.transform=`scale(${T(y)})`;let w=M-A;R.style.transform=`scale(${T(A)}) rotate(${w>0?(Math.sin(w*22)*20*Math.exp(-w*2.2)).toFixed(2):0}deg)`,R.classList.toggle("on",M>=A);let U=kn((M-.5*S)/(1*S)),B=kn((M-2.2*S)/(.8*S)),k=Be(Be(560,170,U),366,B),V=Be(Be(150,58,U),58,B);D.style.transform=`translate(${k.toFixed(1)}px,${V.toFixed(1)}px) scale(${M>=y&&M<y+.16||M>=A&&M<A+.16?.86:1})`,D.style.opacity=Math.min(1,M*2/S,Math.max(0,(4.6*S-M)*2));break}}}for(let d of this.caps)this.show(d.e,t>=d.t0&&t<d.t1?1:0)&&(r=1,d.e.style.transform=`translate(-50%,0) scale(${(.93+.07*Dt(t,d.t0,.16,Se)).toFixed(4)})`,[...d.e.children].forEach((f,v)=>{let _=d.w[v],g=d.w[v+1];f.className=t>=_[1]-.02&&t<(g?g[1]-.02:_[2]+.5)?"on":""}));this.tall&&(a=Math.max(a,.6)),this.show(this.scrim,r*.96),this.show(this.scrimL,a*.9*(e.scrim??1)),this.show(this.glow,o);let h=i&&i.title&&t>i.start+3?Dt(t,i.start+3,.7,Se)*(1-Dt(t,i.end-.5,.4)):0;if(this.show(this.dock,h*.8)){let d=i.title.replace(/\n/g," ").replace(/\*\*/g,"");this.dock.textContent!==d&&(this.dock.textContent=d)}let u=e.credit;return this.show(this.credit,u?ya(t,i.start+.4,i.end-.1,.8,.4)*.82:0)&&this.credit.textContent!==u&&(this.credit.textContent=u),this.show(this.bar,Dt(t,.6,1)),n.scenes.forEach((d,f)=>{this.fill[f].style.transform=`scaleX(${Oe((t-d.start)/(d.end-d.start)).toFixed(4)})`}),{aha:o}}};var Ea=new H;function Gn(s,t,e,n,i,r){let a=2*Math.PI*i/4,o=Math.max(r-2*i,0),l=Math.PI/4;Ea.copy(t),Ea[n]=0,Ea.normalize();let c=.5*a/(a+o),h=1-Ea.angleTo(s)/l;return Math.sign(Ea[e])===1?h*c:o/(a+o)+c+c*(1-h)}var Le=class s extends Re{constructor(t=1,e=1,n=1,i=2,r=.1){let a=i*2+1;if(r=Math.min(t/2,e/2,n/2,r),super(1,1,1,a,a,a),this.type="RoundedBoxGeometry",this.parameters={width:t,height:e,depth:n,segments:i,radius:r},a===1)return;let o=this.toNonIndexed();this.index=null,this.attributes.position=o.attributes.position,this.attributes.normal=o.attributes.normal,this.attributes.uv=o.attributes.uv;let l=new H,c=new H,h=new H(t,e,n).divideScalar(2).subScalar(r),u=this.attributes.position.array,d=this.attributes.normal.array,f=this.attributes.uv.array,v=u.length/6,_=new H,g=.5/a;for(let p=0,S=0;p<u.length;p+=3,S+=2)switch(l.fromArray(u,p),c.copy(l),c.x-=Math.sign(c.x)*g,c.y-=Math.sign(c.y)*g,c.z-=Math.sign(c.z)*g,c.normalize(),u[p+0]=h.x*Math.sign(l.x)+c.x*r,u[p+1]=h.y*Math.sign(l.y)+c.y*r,u[p+2]=h.z*Math.sign(l.z)+c.z*r,d[p+0]=c.x,d[p+1]=c.y,d[p+2]=c.z,Math.floor(p/v)){case 0:_.set(1,0,0),f[S+0]=Gn(_,c,"z","y",r,n),f[S+1]=1-Gn(_,c,"y","z",r,e);break;case 1:_.set(-1,0,0),f[S+0]=1-Gn(_,c,"z","y",r,n),f[S+1]=1-Gn(_,c,"y","z",r,e);break;case 2:_.set(0,1,0),f[S+0]=1-Gn(_,c,"x","z",r,t),f[S+1]=Gn(_,c,"z","x",r,n);break;case 3:_.set(0,-1,0),f[S+0]=1-Gn(_,c,"x","z",r,t),f[S+1]=1-Gn(_,c,"z","x",r,n);break;case 4:_.set(0,0,1),f[S+0]=1-Gn(_,c,"x","y",r,t),f[S+1]=1-Gn(_,c,"y","x",r,e);break;case 5:_.set(0,0,-1),f[S+0]=Gn(_,c,"x","y",r,t),f[S+1]=1-Gn(_,c,"y","x",r,e);break}}static fromJSON(t){return new s(t.width,t.height,t.depth,t.segments,t.radius)}};var Tn=5,Ji=(s,t)=>{let e=s*Math.PI/180,n=t*Math.PI/180;return St(Math.cos(e)*Math.cos(n),Math.sin(e),-Math.cos(e)*Math.sin(n))},wa=class s{static async create(t,e){let n=new s;n.d=t,n.api=e;let i=n.scene=new ke;i.background=new Et(66055);let[r,a,o,l,c]=await Promise.all([dn("assets/earth/day.jpg"),dn("assets/earth/night.jpg"),dn("assets/earth/height.jpg",!1),dn("assets/earth/water.jpg",!1),dn("assets/earth/clouds.jpg",!1)]);for(let y of[r,a,o,l,c])y.wrapS=We,y.anisotropy=12;let h=Ji(...t.sun||[12,20]).normalize();n.sun=h;let u=n.u={day:{value:r},night:{value:a},height:{value:o},water:{value:l},clouds:{value:c},sun:{value:h},shift:{value:0},lights:{value:t.lights??1},cloudK:{value:t.clouds??.85}},d=new be({uniforms:u,vertexShader:"varying vec2 vU; varying vec3 vN, vW, vT; void main(){ vU=uv; vN=normalize(mat3(modelMatrix)*normal); vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vT=normalize(cross(vec3(0.,1.,0.),vN)+vec3(1e-5)); gl_Position=projectionMatrix*viewMatrix*w; }",fragmentShader:`uniform sampler2D day,night,height,water,clouds; uniform vec3 sun; uniform float shift,lights,cloudK; varying vec2 vU; varying vec3 vN,vW,vT;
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
          c+=vec3(1.,.38,.12)*rim*smoothstep(.22,.0,abs(raw-.02))*.35; gl_FragColor=vec4(c,1.); }`});n.globe=new ct(new cs(Tn,160,110),d),i.add(n.globe);let f=new ct(new cs(Tn*1.16,96,64),new be({side:un,transparent:!0,depthWrite:!1,blending:en,uniforms:{sun:{value:h},R0:{value:Tn}},vertexShader:"varying vec3 vW; void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }",fragmentShader:"uniform vec3 sun; uniform float R0; varying vec3 vW; void main(){ vec3 D=normalize(vW-cameraPosition); float b=dot(-cameraPosition,D); vec3 P=cameraPosition+D*b; float r=length(P)/R0; float h=max(0.,r-1.)/.16; float a=exp(-h*7.5)*step(1.,r)+0.; float l=dot(normalize(P),sun); float k=smoothstep(-.45,.55,l); vec3 c=mix(vec3(.09,.25,.95),vec3(.40,.66,1.),k); c=mix(c,vec3(1.,.45,.2),smoothstep(.25,0.,abs(l+.02))*.35); gl_FragColor=vec4(c*a*(k*1.35+.05),1.); }"}));i.add(f);let v=qe(5),_=5200,g=new Float32Array(_*3),p=new Float32Array(_*3),S=new Float32Array(_);for(let y=0;y<_;y++){let A=v()*2-1,C=v()*6.2832,R=Math.sqrt(1-A*A);g.set([R*Math.cos(C)*180,A*180,R*Math.sin(C)*180],y*3);let D=Math.pow(v(),5)*1.6+.1,T=v();p.set([D*(T<.3?1.1:.9),D*.95,D*(T<.3?.8:1.15)],y*3),S[y]=1.3+Math.pow(v(),8)*3.2}let M=new ze;if(M.setAttribute("position",new Ge(g,3)),M.setAttribute("color",new Ge(p,3)),M.setAttribute("sz",new Ge(S,1)),i.add(new $s(M,new be({transparent:!0,depthWrite:!1,blending:en,uniforms:{k:{value:e.pr}},vertexShader:"attribute float sz; attribute vec3 color; uniform float k; varying vec3 c; void main(){ c=color; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); gl_PointSize=sz*k*1.5; }",fragmentShader:"varying vec3 c; void main(){ float d=length(gl_PointCoord-.5); gl_FragColor=vec4(c*smoothstep(.5,.0,d),1.); }"}))),n.pts={},(t.points||[]).forEach(y=>{n.pts[y.id]={...y,dir:Ji(y.lat,y.lon)}}),t.sats||t.swarm){let y=await e.env("studio");i.environment=y.map,i.environmentIntensity=.35;let A=new ra(16774370,3.4);A.position.copy(h).multiplyScalar(60),i.add(A)}n.sats=(t.sats||[]).map(y=>{let A=n.satellite(y.size||1,t.panels);return i.add(A),n.pts[y.id]={...y,sat:A,dir:Ji(y.lat,y.lon)},n.pts[y.id]}),t.swarm&&n.addSwarm(t.swarm),n.dots=[];for(let y of e.acts.filter(A=>A.act==="dots"))n.addDots(y,typeof y.set=="string"?e.data[y.set]||t[y.set]||[]:y.set);return n.arcs=e.acts.filter(y=>y.act==="arc").map(y=>n.addArc(y)),n.pins=e.acts.filter(y=>y.act==="pin").map(y=>n.addPin(y)),n}satellite(t){let e=new Ie,n=qe(7),[i,r]=me(512,512);r.fillStyle="#c99a3c",r.fillRect(0,0,512,512);for(let v=0;v<900;v++){r.fillStyle=`rgba(${200+n()*55},${150+n()*60},${50+n()*60},.5)`,r.beginPath();let _=n()*512,g=n()*512;for(let p=0;p<4;p++)r.lineTo(_+(n()-.5)*70,g+(n()-.5)*70);r.fill()}let a=new he({map:ye(i),bumpMap:ye(i,!1),bumpScale:6,metalness:1,roughness:.32}),[o,l]=me(1024,384);l.fillStyle="#0a1a44",l.fillRect(0,0,1024,384);for(let v=0;v<1024;v+=64)for(let _=0;_<384;_+=64){let g=n()*22;l.fillStyle=`rgb(${14+g},${34+g},${92+g*1.4})`,l.fillRect(v+3,_+3,58,58),l.fillStyle="rgba(190,210,255,.35)",l.fillRect(v+3,_+22,58,1.6),l.fillRect(v+3,_+42,58,1.6)}let c=new he({map:ye(o),metalness:.55,roughness:.22,clearcoat:1,side:Xe}),h=new Yt({color:13817823,metalness:.8,roughness:.35}),u=new ct(new Le(.34,.34,.46,3,.02),a);e.add(u);for(let v of[-1,1]){let _=new ct(new wn(.012,.012,.16,8),h);_.rotation.z=Math.PI/2,_.position.x=v*.25,e.add(_);for(let g=0;g<2;g++){let p=new ct(new Re(.52,.012,.4),c);p.position.x=v*(.6+g*.545),e.add(p)}}let d=new ct(new cs(.2,32,12,0,Math.PI*2,0,1),new Yt({color:15725303,metalness:.3,roughness:.4,side:Xe}));d.scale.y=.5,d.position.set(0,-.2,0),e.add(d);let f=new ct(new Xi(.03,.1,16),h);return f.position.set(0,-.3,0),e.add(f),e.scale.setScalar(t),e}addSwarm(t){let e=t.n||600,n=t.planes||24,i=new ze,r=new Float32Array(e*3);for(let l=0;l<e;l++)r.set([l%n/n*Math.PI*2,Math.floor(l/n)/Math.ceil(e/n)*Math.PI*2+l%n*.21,(t.incl??53)*Math.PI/180],l*3);i.setAttribute("position",new Ge(r,3));let a={t:{value:0},R:{value:Tn*(1+(t.alt??.09))},k:{value:0},sz:{value:(t.size||1)*5.2*this.api.pr},c:{value:new Et(t.color||"#cfe4ff")},w:{value:t.speed??.035}},o=new $s(i,new be({transparent:!0,depthWrite:!1,blending:en,uniforms:a,vertexShader:"uniform float t,R,sz,w,k; void main(){ float a=position.y+t*w, i=position.z, o=position.x; vec3 p=vec3(cos(a),sin(a)*sin(i),sin(a)*cos(i)); p=vec3(p.x*cos(o)+p.z*sin(o),p.y,-p.x*sin(o)+p.z*cos(o)); vec4 q=viewMatrix*vec4(p*R,1.); gl_Position=projectionMatrix*q; gl_PointSize=sz*k*(9./-q.z+.35); }",fragmentShader:"uniform vec3 c; uniform float k; void main(){ float d=length(gl_PointCoord-.5)*2.; gl_FragColor=vec4((c*pow(max(0.,1.-d),2.)*1.3+vec3(1.)*smoothstep(.4,.1,d)*1.4)*k,1.); }"}));o.frustumCulled=!1,this.scene.add(o),this.sw={u:a,t0:this.api.when("swarm")}}satPos(t,e){return(t.speed?Ji(t.lat,t.lon+t.speed*(e-this.api.T0)):t.dir).clone().multiplyScalar(Tn*(1+(t.alt??.35)))}addDots(t,e){if(!e.length)return;let n=e.length,i=new aa,r=new ce(1,1);i.index=r.index,i.attributes.position=r.attributes.position,i.attributes.uv=r.attributes.uv;let a=new Float32Array(n*3),o=new Float32Array(n),l=new Float32Array(n),c=Ji(...t.from||[20,0]),h=qe(9);e.forEach((f,v)=>{let _=Ji(f[0],f[1]);a.set(_.toArray(),v*3),o[v]=Math.acos(Oe((_.dot(c)+1)/2)*2-1)/Math.PI+h()*.1,l[v]=Math.pow(f[2]||1,.36)}),i.setAttribute("iP",new Ri(a,3)),i.setAttribute("iD",new Ri(o,1)),i.setAttribute("iS",new Ri(l,1)),i.instanceCount=n;let u={t:{value:0},c:{value:new Et(t.color||"#ffc36b")},sz:{value:(t.size||1)*.036},R:{value:Tn*1.006},o:{value:1}},d=new ct(i,new be({uniforms:u,transparent:!0,depthWrite:!1,blending:en,vertexShader:"attribute vec3 iP; attribute float iD,iS; uniform float t,sz,R; varying vec2 q; varying float k; void main(){ q=uv-.5; float a=clamp((t-iD)*5.5,0.,1.); k=a; float pop=1.+1.6*(1.-a)*a*4.*.6; vec3 N=normalize(iP), T=normalize(cross(vec3(0.,1.,0.),N)), B=cross(N,T); vec3 w=N*R+(T*position.x+B*position.y)*sz*iS*4.2*pop*step(.001,a); gl_Position=projectionMatrix*viewMatrix*vec4(w,1.); }",fragmentShader:"uniform vec3 c; uniform float o; varying vec2 q; varying float k; void main(){ float d=length(q)*2.; float core=smoothstep(.27,.17,d), gl=pow(max(0.,1.-d),2.6)*.62; gl_FragColor=vec4((vec3(1.,.94,.84)*core*2.0+c*gl*.9)*k*o,1.); }"}));d.frustumCulled=!1,this.scene.add(d),this.dots.push({a:t,u})}addArc(t){let e=this.pts[t.from],n=this.pts[t.to];if(e.sat||n.sat)return this.addBeam(t,e,n);let i=e.dir,r=n.dir,a=i.angleTo(r),o=120,l=[],c=Math.min(.42,.1+a*.2)*(t.height??1);for(let v=0;v<=o;v++){let _=v/o,g=Math.sin(a)<1e-4?i.clone():i.clone().multiplyScalar(Math.sin((1-_)*a)/Math.sin(a)).addScaledVector(r,Math.sin(_*a)/Math.sin(a));l.push(g.normalize().multiplyScalar(Tn*(1.004+c*Math.sin(Math.PI*_))))}let h=new Hn(l),u={h:{value:0},f:{value:1},c:{value:new Et(t.color||this.api.accent)}},d=new ct(new Jn(h,140,.013*(t.width||1),6),new be({uniforms:u,transparent:!0,depthWrite:!1,blending:en,vertexShader:"varying float x; void main(){ x=uv.x; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",fragmentShader:"uniform float h,f; uniform vec3 c; varying float x; void main(){ if(x>h) discard; float hd=smoothstep(.10,0.,h-x)*step(h,.999); gl_FragColor=vec4((c*(1.15+.5*x)+vec3(1.)*hd*3.2)*f,1.); }"}));this.scene.add(d);let f=this.glow(.34,t.color||this.api.accent);return{a:t,u,cu:h,head:f,m:d}}addBeam(t,e,n){let i=u=>u.sat?this.satPos(u,t.t):u.dir.clone().multiplyScalar(Tn*1.004),r=i(e),a=i(n),o=[];for(let u=0;u<=20;u++)o.push(r.clone().lerp(a,u/20));let l=new Hn(o),c={h:{value:0},f:{value:1},c:{value:new Et(t.color||this.api.accent)}},h=new ct(new Jn(l,40,.008*(t.width||1),6),new be({uniforms:c,transparent:!0,depthWrite:!1,blending:en,vertexShader:"varying float x; void main(){ x=uv.x; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",fragmentShader:"uniform float h,f; uniform vec3 c; varying float x; void main(){ if(x>h) discard; gl_FragColor=vec4((c*1.3+vec3(1.)*smoothstep(.08,0.,h-x)*2.)*f,1.); }"}));return this.scene.add(h),{a:t,u:c,cu:l,head:this.glow(.22,t.color||this.api.accent),m:h}}glow(t,e){let n=new ct(new ce(t,t),new be({transparent:!0,depthWrite:!1,blending:en,uniforms:{c:{value:new Et(e)},k:{value:0}},vertexShader:"varying vec2 q; void main(){ q=uv-.5; vec4 p=modelViewMatrix*vec4(0.,0.,0.,1.); p.xy+=position.xy; gl_Position=projectionMatrix*p; }",fragmentShader:"uniform vec3 c; uniform float k; varying vec2 q; void main(){ float d=length(q)*2.; gl_FragColor=vec4((c*pow(max(0.,1.-d),2.4)*1.6+vec3(1.)*smoothstep(.2,.08,d)*2.)*k,1.); }"}));return this.scene.add(n),n}addPin(t){let e=this.pts[t.on],n=t.color||"#ffffff",i=new ct(new ce(1,1),new be({transparent:!0,depthWrite:!1,side:Xe,blending:en,uniforms:{k:{value:0},c:{value:new Et(n)}},vertexShader:"varying vec2 q; void main(){ q=uv-.5; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",fragmentShader:"uniform float k; uniform vec3 c; varying vec2 q; void main(){ float d=length(q)*2.; float w=.05, r=k*.92; float g=smoothstep(w,0.,abs(d-r))*(1.-k)*2.4; float dot_=smoothstep(.13,.09,d)*step(.0001,k)*2.6; gl_FragColor=vec4(c*(g+dot_),1.); }"}));return i.position.copy(e.dir).multiplyScalar(Tn*1.007),i.lookAt(e.dir.clone().multiplyScalar(Tn*2)),i.scale.setScalar(.62),this.scene.add(i),{a:t,ring:i}}shot(t,e){if(t=typeof t=="string"?{on:t}:t||{},t.sat){let h=this.pts[t.sat],u=this.satPos(h,e?(e.start+e.end)/2:0),d=u.clone().normalize(),f=St(0,1,0).cross(d).normalize(),v=d.clone().cross(f),_=(t.angle??35)*Math.PI/180,g=(t.up??24)*Math.PI/180,p=(t.dist??1)*3.6*(h.size||1);return Ye(u.clone().addScaledVector(f,Math.sin(_)*Math.cos(g)*p).addScaledVector(v,-Math.cos(_)*Math.cos(g)*p).addScaledVector(d,Math.sin(g)*p),u,t.fov??34,{shift:t.shift??[0,0],dolly:t.dolly??.06,az:t.az??.08,move:t.move??2.8,cut:t.cut})}if(t.fit){let h=St();t.fit.forEach(d=>h.add(this.pts[d].dir)),h.normalize();let u=0;t.fit.forEach(d=>u=Math.max(u,h.angleTo(this.pts[d].dir))),t={lat:Math.asin(h.y)*180/Math.PI+(t.tilt??0),lon:Math.atan2(-h.z,h.x)*180/Math.PI,dlat:0,alt:Math.max(.62,Math.sin(u)/Math.tan(.15)*.92+Math.cos(u)-1+(t.pad??.25)),...t}}let n=t.lat??18,i=t.lon??60;t.on&&this.pts[t.on]&&(n=this.pts[t.on].lat,i=this.pts[t.on].lon);let r=t.alt??2.1,a=Ji(n,i),o=t.side??0,l=Ji(n+(t.dlat??-8),i+(t.dlon??0)).multiplyScalar(Tn*(1+r)),c=t.look==="surface"?a.clone().multiplyScalar(Tn*(t.depth??.96)):St();return xe>ve&&l.sub(c).multiplyScalar(1.5).add(c),Ye(l,c,t.fov??30,{shift:t.shift??[xe>ve?0:o*.18,0],dolly:t.dolly??.05,az:t.az??.1,el:t.el??0,move:t.move??2.6,cut:t.cut})}anchor(t){let e=this.pts[t];return e?e.sat?e.sat.position:e.dir.clone().multiplyScalar(Tn*1.01):null}visible(t,e){let n=this.pts[t];if(!n||n.sat)return!0;let i=n.dir.clone().multiplyScalar(Tn);return e.position.clone().sub(i).normalize().dot(n.dir)>.12}update(t){this.u.shift.value=-t*35e-5;for(let e of this.sats||[]){let n=this.satPos(e,t),i=n.clone().normalize(),r=St(0,1,0).cross(i).normalize(),a=r.clone().cross(i);e.sat.position.copy(n),e.sat.quaternion.setFromRotationMatrix(new ge().makeBasis(r,i,a))}this.sw&&(this.sw.u.t.value=t,this.sw.u.k.value=this.sw.t0===void 0?1:Dt(t,this.sw.t0,2.2,Ve));for(let e of this.dots)e.u.t.value=Dt(t,e.a.t,e.a.dur||3.2,n=>Oe(n))*1.35,e.u.o.value=e.a.until?1-Dt(t,e.a.until,.8):1;for(let e of this.arcs){let n=Dt(t,e.a.t,e.a.dur||1.5,Ve);e.u.h.value=n,e.u.f.value=e.a.hold===!1?1-Dt(t,e.a.t+(e.a.dur||1.5)+.6,.9):1,e.m.visible=n>0&&e.u.f.value>0,e.head.visible=n>0&&n<1,e.head.material.uniforms.k.value=Math.min(1,n*8,(1-n)*8),e.head.visible&&e.head.position.copy(e.cu.getPointAt(n))}for(let e of this.pins)e.ring.material.uniforms.k.value=Math.max(0,Math.min(.9999,Dt(t,e.a.t,1.5,Se)))}look(){return{bloom:.75,threshold:.85,exposure:this.d.exposure??1,vignette:.55,sat:1.1,contrast:1.06,grain:.014}}};var yn=.92,ui=.64,fi=2.12,ba=null;function q1(){if(ba)return ba;ba=[];for(let s=0;s<4;s++){let i=qe(40+s*7),[r,a]=me(768,2688),[o,l]=me(768,2688),[c,h]=me(768,2688);a.fillStyle="#07080b",a.fillRect(0,0,768,2688),l.fillStyle="#000",l.fillRect(0,0,768,2688),h.fillStyle="#000",h.fillRect(0,0,768,2688);let u=(p,S,M,y,A,C)=>{l.fillStyle=A,l.fillRect(p,S,M,y),a.fillStyle=A,a.fillRect(p,S,M,y);let R=C?40+Math.floor(i()*215):0;h.fillStyle=`rgb(${R},${R},${R})`,h.fillRect(p-3,S-3,M+6,y+6)},d=0,f=["#46ff9c","#58b6ff","#58b6ff","#ffb54a"];for(;d<42;){let p=d*64,S=i(),M=S<.3?1:S<.72?2:S<.84?1:S<.92?4:1;d+M>42&&(M=1);let y=M*64-5,A=S<.3?"one":S<.72?"disk":S<.84?"switch":S<.92?"blade":"blank",C=a.createLinearGradient(0,p,0,p+y);C.addColorStop(0,"#5a616e"),C.addColorStop(.06,"#393f4a"),C.addColorStop(.9,"#2b3038"),C.addColorStop(1,"#101216"),a.fillStyle=C,fn(a,12,p+2,744,y,5),a.fill(),a.fillStyle="#3a404b",a.fillRect(14,p+8,30,y-12),a.fillRect(724,p+8,30,y-12),a.fillStyle="#0a0b0e";for(let R of[29,739])a.beginPath(),a.arc(R,p+18,5,0,7),a.arc(R,p+y-10,5,0,7),a.fill();if(A==="one"){a.fillStyle="#06070a";for(let R=60;R<558;R+=11)for(let D=0;D<4;D++)a.beginPath(),a.arc(R+D%2*5.5,p+16+D*10.5,3.7,0,7),a.fill();a.fillStyle="#242932",fn(a,572,p+12,140,y-22,4),a.fill();for(let R=0;R<5;R++)i()<.8&&u(584+R*22,p+y/2-5,11,8,f[Math.floor(i()*4)],i()<.8);u(694,p+y/2-6,10,10,"#39a7ff",!1)}if(A==="disk")for(let T=0;T<12;T++){let w=58+T*54,U=a.createLinearGradient(w,0,w+54,0);U.addColorStop(0,"#565e6b"),U.addColorStop(.5,"#363c46"),U.addColorStop(1,"#1a1d23"),a.fillStyle=U,fn(a,w+2,p+10,50,y-18,4),a.fill(),a.fillStyle="#050608";for(let B=0;B<7;B++)fn(a,w+10,p+24+B*9,34,4.6,2),a.fill();a.fillStyle="#4a515e",a.fillRect(w+8,p+y-34,38,5),i()<.93&&u(w+54/2-5,p+y-22,10,7,i()<.52?"#46ff9c":i()<.86?"#5cb8ff":"#ffb54a",i()<.75)}if(A==="switch"){a.fillStyle="#3b424e",a.fillRect(52,p+6,664,y-10);for(let R=0;R<24;R++)for(let D=0;D<2;D++){let T=62+R*24.2+Math.floor(R/6)*8,w=p+13+D*23;a.fillStyle="#020203",a.fillRect(T,w,18,16),a.fillStyle="#8b7a3a",a.fillRect(T+3,w+(D?1:12),12,2.4),i()<.72&&u(T+3,w+(D?17:-5),5,4,"#3dff91",i()<.9),i()<.3&&u(T+11,w+(D?17:-5),5,4,"#ffb02e",!0)}}if(A==="blade")for(let T=0;T<8;T++){let w=56+T*81.5;a.fillStyle="#3a404b",fn(a,w+2,p+10,81.5-5,y-18,6),a.fill(),a.fillStyle="#050608";for(let U=0;U<17;U++)for(let B=0;B<5;B++)a.beginPath(),a.arc(w+14+B*11.5+U%2*5,p+26+U*10,3.6,0,7),a.fill();a.fillStyle="#59616f",fn(a,w+14,p+y-56,81.5-30,9,4),a.fill();for(let U=0;U<3;U++)u(w+16+U*17,p+y-30,9,9,U===2?"#46ff9c":"#5cb8ff",i()<.7)}A==="blank"&&(a.fillStyle="#2a2f37",a.fillRect(52,p+6,664,y-10)),d+=M}let v=ye(r),_=ye(o),g=ye(c,!1);[v,_,g].forEach(p=>{p.anisotropy=4}),ba.push({map:v,em:_,bl:g})}return ba}var Y1=(s,t,e="")=>(s.onBeforeCompile=n=>{n.uniforms.uT=t,n.uniforms.uBl={value:s.userData.bl},n.fragmentShader=n.fragmentShader.replace("#include <common>",`#include <common>
uniform float uT; uniform sampler2D uBl; float hs(float n){ return fract(sin(n)*43758.5453); }`).replace("#include <emissivemap_fragment>",`#include <emissivemap_fragment>
 float bk=texture2D(uBl,vEmissiveMapUv).r; if(bk>.02){ float id=floor(bk*255.+.5); float st=floor(uT*(2.2+4.*hs(id))+id*.37); totalEmissiveRadiance*=mix(.10,1.,step(.36,hs(st*1.37+id))); }${e}`)},s.customProgramCacheKey=()=>"blink"+e.length,s),Ta=class s{static async create(t,e){let n=new s;n.d=t,n.api=e;let i=n.scene=new ke,r=new Et(t.tint||"#0a1220");i.background=r.clone().multiplyScalar(.42),i.fog=new Fr(new Et("#0b1524"),.075);let a=await e.env("warehouse");i.environment=a.map,i.environmentIntensity=t.ambient??.62,n.T={value:0},n.N=t.length||22;let o=q1(),l=qe(3),c=new Ie,h=new Yt({color:987413,metalness:.85,roughness:.42,roughnessMap:je()}),u=new Yt({color:5660009,metalness:.95,roughness:.35}),d=o.map(st=>{let q=new Yt({map:st.map,emissiveMap:st.em,emissive:16777215,emissiveIntensity:3.1,metalness:.55,roughness:.46,bumpMap:null});return q.userData.bl=st.bl,Y1(q,n.T)}),f=new Le(.05,fi,.05,2,.008),v=new Le(1.02,.07,ui-.02,2,.012),_=new Re(1,fi-.06,ui-.03),g=new ce(.54,fi-.14),p=n.N*2,S=new gn(_,new Yt({color:658190,metalness:.6,roughness:.6}),p),M=new gn(f,h,p*2),y=new gn(v,h,p*2),A=new ge,C=0,R=0,D=0;n.racks={},n.slots=[];for(let st of[-1,1])for(let q=0;q<n.N;q++){let nt=-q*ui;A.makeTranslation(st*(yn+.53),fi/2,nt),S.setMatrixAt(C++,A);for(let Ft of[-1,1])A.makeTranslation(st*yn,fi/2,nt+Ft*(ui/2-.032)),M.setMatrixAt(R++,A);A.makeTranslation(st*(yn+.5),fi+.01,nt),y.setMatrixAt(D++,A),A.makeTranslation(st*(yn+.5),.035,nt),y.setMatrixAt(D++,A);let vt=new ct(g,d[Math.floor(l()*4)]);vt.position.set(st*(yn+.016),fi/2,nt),vt.rotation.y=-st*Math.PI/2,vt.receiveShadow=!0,c.add(vt),n.slots.push({side:st,q,z:nt})}S.castShadow=M.castShadow=!0,c.add(S,M,y);let T=n.N*ui+3,w=-n.N*ui/2+1,U=new Yt({color:7041664,metalness:.9,roughness:.45});for(let st of[-.62,.62]){for(let vt of[-.15,.15]){let Ft=new ct(new Re(.02,.07,T),U);Ft.position.set(st+vt,2.46,w),c.add(Ft)}let q=new gn(new Re(.3,.014,.02),U,60);for(let vt=0;vt<60;vt++)A.makeTranslation(st,2.43,1.6-vt*.22),q.setMatrixAt(vt,A);c.add(q);let nt=st<0?["#1c4fae","#1c4fae","#17408c","#2563c9"]:["#c99a1c","#b98712","#d8a927","#8a8f98"];for(let vt=0;vt<16;vt++){let Ft=[],Bt=st+(l()-.5)*.24,$t=2.455+l()*.055;for(let O=2;O>-T;O-=.9)Ft.push(St(Bt+(l()-.5)*.03,$t+(l()-.5)*.014,O));let de=new ct(new Jn(new Hn(Ft),70,.0095+l()*.004,6),new Yt({color:nt[vt%4],roughness:.5}));c.add(de)}}let B=new Pe({color:new Et(5.2,6.1,7.2)}),k=new gn(new Re(.1,.025,1.15),B,9);for(let st=0;st<9;st++)A.makeTranslation(0,2.86,1-st*1.6),k.setMatrixAt(st,A);c.add(k);let V=new ct(new ce(5,T+4),new Yt({color:790035,roughness:.9}));V.rotation.x=Math.PI/2,V.position.set(0,2.9,w),c.add(V);let Z=new ct(new ce(4,3),new Yt({color:658707,roughness:.7}));Z.position.set(0,1.5,-n.N*ui-.1),c.add(Z);{let st=-n.N*ui-.05,q=new Yt({color:9213347,metalness:.9,roughness:.35}),nt=new Yt({color:2109514,metalness:.4,roughness:.12,emissive:1716042,emissiveIntensity:.7});for(let Bt of[-.44,.44]){let $t=new ct(new ce(.8,2.05),nt);$t.position.set(Bt,1.05,st),c.add($t)}for(let Bt of[-.88,0,.88]){let $t=new ct(new Re(.05,2.15,.05),q);$t.position.set(Bt,1.07,st+.02),c.add($t)}let vt=new ct(new Re(1.81,.06,.05),q);vt.position.set(0,2.14,st+.02),c.add(vt);let Ft=new ct(new Re(.34,.12,.03),new Pe({color:new Et(.3,2.6,1.1)}));Ft.position.set(0,2.36,st+.04),c.add(Ft)}i.add(c);let G=new Map,et=st=>(G.has(st)||(st.userData.bl?G.set(st,new be({uniforms:{m:{value:st.map},e:{value:st.emissiveMap},b:{value:st.userData.bl},uT:n.T,fc:{value:i.fog.color}},vertexShader:"varying vec2 q; varying float z; void main(){ q=uv; vec4 p=modelViewMatrix*vec4(position,1.); z=-p.z; gl_Position=projectionMatrix*p; }",fragmentShader:"uniform sampler2D m,e,b; uniform float uT; uniform vec3 fc; varying vec2 q; varying float z; float hs(float n){ return fract(sin(n)*43758.5453); } void main(){ float bk=texture2D(b,q).r, f=1.; if(bk>.02){ float id=floor(bk*255.+.5), st=floor(uT*(2.2+4.*hs(id))+id*.37); f=mix(.10,1.,step(.36,hs(st*1.37+id))); } vec3 c=texture2D(m,q).rgb*.30+texture2D(e,q).rgb*3.1*f; gl_FragColor=vec4(mix(c,fc,1.-exp(-.0056*z*z)),1.); }"})):st.isMeshBasicMaterial?G.set(st,st):G.set(st,new Pe({color:st.color.clone().multiplyScalar(st.metalness>.7?.55:.4),map:st.map||null}))),G.get(st)),X=c.clone(!0);X.scale.y=-1,X.traverse(st=>{st.castShadow=!1,st.material&&(st.material=et(st.material))}),i.add(X);let[ut,ft]=me(1024,1024);ft.fillStyle="#2a2f38",ft.fillRect(0,0,1024,1024);let At=qe(8);for(let st=0;st<5200;st++){let q=34+At()*26;ft.fillStyle=`rgba(${q},${q+3},${q+9},.5)`,ft.fillRect(At()*1024,At()*1024,2+At()*3,2+At()*3)}ft.strokeStyle="#090b0e",ft.lineWidth=7,ft.strokeRect(0,0,1024,1024),ft.strokeStyle="#4a515d",ft.lineWidth=2,ft.strokeRect(7,7,1010,1010);let zt=ye(ut);zt.wrapS=zt.wrapT=We,zt.repeat.set(5/.6,(T+6)/.6),zt.anisotropy=12;let Kt=new Yt({map:zt,metalness:.25,roughness:.34,transparent:!0});Kt.onBeforeCompile=st=>{st.fragmentShader=st.fragmentShader.replace("#include <opaque_fragment>",`float fz=pow(1.-max(dot(normalize(vViewPosition),normal),0.),3.); diffuseColor.a=mix(.93,.52,fz);
#include <opaque_fragment>`)};let re=new ct(new ce(5,T+6),Kt);re.rotation.x=-Math.PI/2,re.position.z=w,re.receiveShadow=!0,i.add(re);for(let st=0;st<3;st++){let q=new De(14412031,st?46:42,8,1.25,.95,1.6);q.position.set(0,2.8,.4-st*4.3),q.target.position.set(0,0,.2-st*4.3),st===0&&(q.castShadow=!0,q.shadow.mapSize.set(1024,1024),q.shadow.bias=-6e-4,q.shadow.radius=5),i.add(q,q.target)}i.add(new na(10468328,1712432,.85));for(let[st,q,nt]of[[-.2,-2.4,6.5],[.1,-8.6,8]]){let vt=new $i(12572927,nt,8,1.5);vt.position.set(st,1.9,q),i.add(vt)}return(t.racks||[]).forEach((st,q)=>{let nt=st.side==="l"?-1:1,vt=-(st.slot??3+q*3)*ui,Ft=new Et(st.color||e.accent),Bt=[];for(let O of[-1,1]){let dt=new ct(new Re(.009,fi-.1,.009),new Pe({color:0}));dt.position.set(nt*(yn-.031),fi/2,vt+O*(ui/2-.03)),i.add(dt),Bt.push(dt);let at=dt.clone();at.position.y*=-1,i.add(at),Bt.push(at)}let $t={p:St(nt*(yn-.42),1.25,vt),i:0,c:Ft},de=n.plate(st.label||st.id,Ft);de.position.set(nt*(yn-.036),fi+.012,vt),de.rotation.y=-nt*Math.PI/2,i.add(de),n.racks[st.id]={...st,side:nt,z:vt,col:Ft,bars:Bt,pl:$t,plate:de,on:e.when("light",st.id)}}),n.pool=[0,1].map(()=>{let st=new $i(16777215,0,2.6,1.6);return i.add(st),st}),n.packets=e.acts.filter(st=>st.act==="packet").map(st=>n.addPacket(st)),n}plate(t,e){let[n,i]=me(1024,128);i.fillStyle="#05070c",fn(i,0,0,1024,128,20),i.fill(),i.font="700 74px Inter",i.fillStyle="#eaf2ff",i.textAlign="center",i.textBaseline="middle";let r=74;for(;i.measureText(t).width>940&&r>24;)r-=2,i.font=`700 ${r}px Inter`;i.fillText(t,512,68);let a=ye(n);return new ct(new ce(.56,.07),new Pe({map:a,color:new Et(.5,.5,.5)}))}addPacket(t){let e=this.racks[t.from],n=this.racks[t.to],i=new Et(t.color||(t.kind==="answer"?"#4dffa6":"#6db8ff")),r=[St(e.side*(yn-.05),1.35,e.z),St(e.side*(yn-.1),2.05,e.z),St(e.side*.6,2.36,Be(e.z,n.z,.1)),St(Be(e.side,n.side,.5)*.58,2.38,Be(e.z,n.z,.5)),St(n.side*.6,2.36,Be(e.z,n.z,.9)),St(n.side*(yn-.1),2.05,n.z),St(n.side*(yn-.05),1.35,n.z)],a=new Hn(r,!1,"centripetal"),o={h:{value:0},c:{value:i},f:{value:1}},l=new ct(new Jn(a,200,.0048,8),new be({transparent:!0,depthWrite:!1,blending:en,uniforms:o,vertexShader:"varying float x; void main(){ x=uv.x; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",fragmentShader:"uniform float h,f; uniform vec3 c; varying float x; void main(){ float d=h-x; if(d<0.) discard; float a=exp(-d*5.5); gl_FragColor=vec4((c*(a*1.9+.10)+vec3(1.)*smoothstep(.018,0.,d)*1.6)*f,1.); }"}));this.scene.add(l);let c={p:St(),i:0,c:i},h=new ct(new ce(.2,.2),new be({transparent:!0,depthWrite:!1,blending:en,uniforms:{c:{value:i}},vertexShader:"varying vec2 q; void main(){ q=uv-.5; vec4 p=modelViewMatrix*vec4(0.,0.,0.,1.); p.xy+=position.xy; gl_Position=projectionMatrix*p; }",fragmentShader:"uniform vec3 c; varying vec2 q; void main(){ float d=length(q)*2.; gl_FragColor=vec4(c*pow(max(0.,1.-d),2.6)*1.5+vec3(1.)*smoothstep(.16,.05,d)*1.6,1.); }"}));return this.scene.add(h),{a:t,cu:a,u:o,m:l,l:c,hd:h}}shot(t){if(t=typeof t=="string"?{on:t}:t||{},t.on&&this.racks[t.on]){let n=this.racks[t.on],i=(t.angle??38)*Math.PI/180,r=t.dist??2.15,a=St(n.side*(yn-.02),t.y??1.42,n.z-.04),o=St(n.side*yn-n.side*Math.cos(i)*Math.min(r,1.72),t.h??1.56,n.z+Math.sin(i)*r);return Ye(o,a,t.fov??40,{shift:t.shift??[0,0],dolly:t.dolly??.1,az:t.az??-.05*n.side,move:t.move??2.9,cut:t.cut,aperture:t.aperture??1.5})}let e=t.z??1.6;return Ye(St(t.x??.05,t.h??1.5,e),St(t.lx??0,t.y??1.36,e-4),t.fov??46,{shift:t.shift??[0,0],dolly:0,az:0,track:[0,0,-(t.walk??1.3)],move:t.move??2.4,cut:t.cut,focus:t.focus??4,aperture:t.aperture??.9})}anchor(t){let e=this.racks[t];return e?St(e.side*(yn-.04),1.72,e.z):null}update(t,e){this.T.value=t;for(let r in this.racks){let a=this.racks[r],o=a.on===void 0?0:Dt(t,a.on,.9,Ve);a.bars.forEach(l=>l.material.color.copy(a.col).multiplyScalar(2.7*o+.02)),a.pl.i=3.4*o,a.plate.material.color.setScalar(.35+1.5*o)}for(let r of this.packets){let a=r.a.dur||1.6,o=Dt(t,r.a.t,a,Ve),l=1-Dt(t,r.a.t+a+.15,.7);r.u.h.value=o,r.u.f.value=l,r.m.visible=o>0&&l>0,r.l.i=o>0&&o<1?1.6*Math.min(1,o*8,(1-o)*8):0,r.hd.visible=r.l.i>0,r.hd.visible&&(r.l.p.copy(r.cu.getPointAt(o)),r.hd.position.copy(r.l.p))}let n=Object.values(this.racks).map(r=>r.pl).concat(this.packets.map(r=>r.l)).filter(r=>r.i>.001),i=e?e.position:St(0,1.5,1.6);n.forEach(r=>{r.s=r.i/(.6+r.p.distanceToSquared(i))}),n.sort((r,a)=>a.s-r.s),this.pool.forEach((r,a)=>{let o=n[a];r.intensity=o?o.i:0,o&&(r.position.copy(o.p),r.color.copy(o.c))})}look(){return{bloom:.62,threshold:1,exposure:this.d.exposure??1.25,vignette:.55,sat:1.04,contrast:1.06,grain:.014}}};function Of(s,t,e,n,i,r){for(let a=0;a<3;a++){let o=t-(2-a)*n*2.9;s.fillStyle=i,s.beginPath(),s.arc(o,e,n,0,7),s.fill(),s.strokeStyle=r,s.lineWidth=n*.16,s.beginPath();let l=n*.36;a===0?(s.moveTo(o-l,e+l*.6),s.lineTo(o+l,e+l*.6)):a===1?s.rect(o-l,e-l,l*2,l*2):(s.moveTo(o-l,e-l),s.lineTo(o+l,e+l),s.moveTo(o+l,e-l),s.lineTo(o-l,e+l)),s.stroke()}}var Z1=["qwertyuiop","asdfghjkl","zxcvbnm"],Wl=class{constructor(t,e,n){this.d=t,this.api=e,this.p=n,[this.c,this.g]=me(n?1080:2048,n?2340:1280),this.t=ye(this.c),this.t.anisotropy=12,this.key=null,this.typ=e.acts.find(i=>i.act==="type"),this.go=e.when("go")??(t.waiting?e.T0-9:void 0),this.ld=e.when("load")}update(t){let e=this.g,n=this.c.width,i=this.c.height,r=this.p,a=this.typ,o=a?a.text:this.d.url||"",l=a?Math.floor(Oe((t-a.t)/(a.dur||1.6))*o.length+1e-6):o.length,c=this.go??1e9,h=this.ld??1e9,u=a&&t<Math.min(c,h),d=Math.floor(t*1.8)%2,f=t>c?Math.min(.92,.92*(1-Math.exp(-(t-c)*.9))):0,v=Dt(t,h,.55,Se),_=[l,u,d,f.toFixed(3),v.toFixed(2),t>a?.t-.4].join();if(_===this.key)return;this.key=_,e.fillStyle="#f6f7fb",e.fillRect(0,0,n,i);let g=r?1:.62,p=r?128:0;if(r){e.fillStyle="#10131a",e.font="700 44px Inter",e.textBaseline="middle",e.textAlign="left",e.fillText("10:24",96,74),e.fillRect(n-176,60,62,30),e.fillStyle="#f6f7fb",e.fillRect(n-170,66,50,18),e.fillStyle="#10131a",e.fillRect(n-170,66,40,18);for(let B=0;B<4;B++)e.fillRect(n-262+B*17,88-B*8,11,6+B*8);e.beginPath(),e.fillStyle="#05060a",e.arc(n/2,72,24,0,7),e.fill(),e.fillStyle="#1b2438",e.beginPath(),e.arc(n/2,72,11,0,7),e.fill()}let S=r?118:74,M=p+(r?26:20),y=r?40:210,A=r?n-80:n-420;e.fillStyle="#e3e6ee",fn(e,y,M,A,S,S/2),e.fill(),(u||t>(a?.t??1e9)-.4&&t<c)&&(e.strokeStyle="#2f7cf6",e.lineWidth=r?6:4,e.stroke()),e.textAlign="left",e.textBaseline="middle";let C=r?54:34;e.font=`500 ${C}px Inter`;let R=o.slice(0,l);e.fillStyle=R?"#10131a":"#8b93a5";let D=y+(r?104:66);e.fillText(R||"Search or type a web address",D,M+S/2+3),e.strokeStyle="#596175",e.lineWidth=r?6:4,e.beginPath(),e.arc(y+(r?54:36),M+S/2-(r?3:2),r?16:10,0,7),e.moveTo(y+(r?66:43),M+S/2+(r?9:6)),e.lineTo(y+(r?78:51),M+S/2+(r?21:13)),e.stroke(),(u&&d&&l>0||u&&l<o.length)&&(e.fillStyle="#2f7cf6",e.fillRect(D+e.measureText(R).width+6,M+S*.24,r?6:4,S*.52));let T=M+S+(r?30:22),w=i-T;f>0&&v<1&&(e.fillStyle="#d6dae4",e.fillRect(0,T-8,n,8),e.fillStyle="#2f7cf6",e.fillRect(0,T-8,n*f,8));let U=this.api.img&&this.api.img[this.d.page];if(v>0){if(e.save(),e.globalAlpha=v,e.beginPath(),e.rect(0,T,n,w),e.clip(),U){let B=U.width,k=U.height,V=n*k/B;e.drawImage(U,0,T,n,V)}else{e.fillStyle="#fff",e.fillRect(0,T,n,w),e.fillStyle="#11151f",e.font=`800 ${r?92:78}px Inter`,e.fillText(this.d.title||"Welcome",r?60:120,T+150),e.fillStyle="#5a6375",e.font=`500 ${r?44:34}px Inter`,Hl(e,this.d.text||"The page you asked for.",n-(r?120:900)).forEach((Z,G)=>e.fillText(Z,r?60:120,T+260+G*(r?64:50)));let B=r?60:120,k=r?n-120:760,V=T+(r?470:390);for(let Z of this.d.fields||[])e.fillStyle="#fff",e.strokeStyle="#9aa4ba",e.lineWidth=r?6:3,fn(e,B,V,k,r?132:88,18),e.fill(),e.stroke(),e.fillStyle="#535c72",e.font=`500 ${r?44:32}px Inter`,e.fillText(Z,B+(r?40:28),V+(r?68:46)),V+=r?162:108;this.d.button&&(e.fillStyle=this.d.color||"#e5484d",fn(e,B,V+12,k,r?144:96,22),e.fill(),e.fillStyle="#fff",e.textAlign="center",e.font=`700 ${r?54:38}px Inter`,e.fillText(this.d.button,B+k/2,V+12+(r?74:50)),e.textAlign="left")}e.restore()}else if(t>c){e.fillStyle="#e8ebf2";for(let B=0;B<7;B++)fn(e,r?60:160,T+90+B*(r?190:120),(n-(r?120:320))*(B%3===2?.6:1),r?120:70,20),e.fill()}if(r&&t<Math.min(c+.25,h)){let B=i-760,k=1-Dt(t,c,.25);e.save(),e.translate(0,(1-k)*760),e.fillStyle="#d3d7e0",e.fillRect(0,B,n,760);let V=u&&a&&t>a.t&&l<o.length?o[l-1]:null;Z1.forEach((G,et)=>{let ft=(n-G.length*106+14)/2;[...G].forEach((At,zt)=>{let Kt=ft+zt*106,re=B+46+et*158,st=At===V;e.fillStyle=st?"#2f7cf6":"#ffffff",e.shadowColor="rgba(0,0,0,.28)",e.shadowOffsetY=4,fn(e,Kt,re,92,128,16),e.fill(),e.shadowColor="transparent",e.shadowOffsetY=0,e.fillStyle=st?"#fff":"#12151d",e.font="500 56px Inter",e.textAlign="center",e.fillText(At,Kt+92/2,re+66)})});let Z=B+46+474;e.textAlign="center";for(let[G,et,X,ut,ft]of[[24,210,"123","#b3b9c7","#12151d"],[252,440,"space","#fff","#12151d"],[710,110,".",V==="."?"#2f7cf6":"#fff",V==="."?"#fff":"#12151d"],[838,218,"go","#2f7cf6","#fff"]])e.fillStyle=ut,fn(e,G,Z,et,128,16),e.fill(),e.fillStyle=ft,e.font="500 48px Inter",e.fillText(X,G+et/2,Z+66);e.textAlign="left",e.restore()}this.t.needsUpdate=!0}},ur=class{constructor(t,e){this.d=t,this.api=e,[this.c,this.g]=me(2048,1280),this.t=ye(this.c),this.t.anisotropy=12,this.key=null,this.fs=t.size||38,this.lh=Math.round(this.fs*1.5),this.ev=e.acts.filter(n=>n.act==="type"||n.act==="out"),this.marks=e.acts.filter(n=>n.act==="mark").map(n=>({...n,rx:n.find&&n.find.length>2&&n.find.startsWith("/")&&n.find.endsWith("/")?new RegExp(n.find.slice(1,-1)):null})),this.pos={}}hit(t,e){return e&&(t.rx?t.rx.test(e):e.includes(t.find))}update(t){let e=this.g,n=2048,i=1280,r=[],a=null;for(let f of this.ev){if(t<f.t)break;if(f.act==="type"){let v=Math.floor(Oe((t-f.t)/(f.dur||1.6))*f.text.length+1e-6);r.push({p:1,s:f.text.slice(0,v)}),a=r.length-1}else{let v=Math.min(f.lines.length,Math.floor((t-f.t)/(f.every||.11))+1);for(let _=0;_<v;_++)r.push({s:f.lines[_]});v===f.lines.length&&(r.push({p:1,s:""}),a=r.length-1)}}r.length||(r.push({p:1,s:""}),a=0);let o=this.marks.map(f=>Dt(t,f.t,.55,Ve).toFixed(2)+(t>(f.until??f.end)?"x":"")),l=r.length+"|"+(a!==null?r[a].s.length:0)+"|"+Math.floor(t*1.7)%2+o.join();if(l===this.key)return;this.key=l,e.fillStyle="#0b0f17",e.fillRect(0,0,n,i),e.fillStyle="#1a2130",e.fillRect(0,0,n,66),Of(e,n-40,33,15,"#2c3650","#aebbd3"),e.fillStyle="#8fa0bd",e.font="500 26px Inter",e.textAlign="center",e.textBaseline="middle",e.fillText(this.d.title||"reddy@linux: ~",n/2,34),e.textAlign="left";let c=Math.floor((i-110)/this.lh),h=Math.max(0,r.length-c),u=f=>`${f?700:400} ${this.fs}px "JetBrains Mono"`,d=this.marks.filter(f=>t>=f.t&&t<=(f.until??f.end));this.pos={},r.slice(h).forEach((f,v)=>{let _=96+this.lh*(v+.5),g=44,p=d.find(S=>this.hit(S,f.s));if(p){let S=Dt(t,p.t,.55,Ve);e.fillStyle=p.good?"rgba(77,255,166,.20)":"rgba(255,195,107,.17)",e.fillRect(24,_-this.lh/2,(n-48)*S,this.lh),e.fillStyle=p.good?"#4dffa6":"#ffc36b",e.fillRect(24,_-this.lh/2,7,this.lh),this.pos[p.find]=[n*.5,_]}e.font=u(1),f.p&&(e.fillStyle="#4dffa6",e.fillText("reddy@linux",g,_),g+=e.measureText("reddy@linux").width,e.fillStyle="#8fa0bd",e.fillText(":",g,_),g+=e.measureText(":").width,e.fillStyle="#6db8ff",e.fillText("~",g,_),g+=e.measureText("~").width,e.fillStyle="#dfe8f7",e.fillText("$ ",g,_),g+=e.measureText("$ ").width),e.font=u(f.p||p),e.fillStyle=f.s.startsWith(";;")?"#7f90ad":p?p.good?"#c9ffe3":"#ffe9c4":"#dfe8f7",e.fillText(f.s,g,_),v+h===a&&Math.floor(t*1.7)%2===0&&(e.fillStyle="#dfe8f7",e.fillRect(g+e.measureText(f.s).width+3,_-this.fs*.56,this.fs*.56,this.fs*1.12))}),this.t.needsUpdate=!0}},Aa=class{constructor(t,e,n){this.d=t,this.pg=e.assets.pages?.[t.page]||{};let i=e.img[t.page],r=this.cw=n?1080:2560,a=this.ch=n?2340:1600;[this.c,this.g]=me(r,a);let o=this.g,l=(t.show||this.pg.url||"").replace(/^https?:\/\//,"").replace(/\/$/,"");o.fillStyle="#dfe3ea",o.fillRect(0,0,r,a),o.textBaseline="middle",n?(o.fillStyle="#f6f7fb",o.fillRect(0,0,r,262),o.fillStyle="#10131a",o.font="700 44px Inter",o.textAlign="left",o.fillText("10:24",96,74),o.fillRect(r-176,60,62,30),o.beginPath(),o.fillStyle="#05060a",o.arc(r/2,72,24,0,7),o.fill(),o.fillStyle="#e3e6ee",fn(o,40,134,r-80,108,54),o.fill(),o.fillStyle="#10131a",hr(o,l,r-200,46,500),o.textAlign="center",o.fillText(l,r/2,190),this.top=262):(Of(o,r-54,48,19,"#c6ccd8","#4a5366"),o.fillStyle="#fff",fn(o,560,16,1440,64,32),o.fill(),o.fillStyle="#3c4556",o.font="500 32px Inter",o.textAlign="center",o.fillText(l,1280,50),this.top=96),i&&(o.fillStyle="#fff",o.fillRect(0,this.top,r,a-this.top),o.drawImage(i,0,this.top,r,i.height*r/i.width)),this.t=ye(this.c),this.t.anisotropy=16}rects(t){let e=(this.pg.marks||[])[t],n=this.cw/this.pg.w;return e?e.map(i=>[i[0]*n,this.top+i[1]*n,i[2]*n,i[3]*n]):[]}update(){}},Xl=class{constructor(t,e){let n=e.img[t.image];[this.c,this.g]=me(2048,1280);let i=Math.max(2048/n.width,1280/n.height);this.g.drawImage(n,(2048-n.width*i)/2,(1280-n.height*i)/2,n.width*i,n.height*i),this.t=ye(this.c)}update(){}};function $1(s){let[t,e]=me(2048,1024),n=qe(21),i=s?[74,47,32]:[150,108,72];e.fillStyle=`rgb(${i})`,e.fillRect(0,0,2048,1024);for(let a=0;a<5;a++){let o=a*205,l=(n()-.5)*16;e.fillStyle=`rgba(${l>0?255:0},${l>0?220:0},${l>0?180:0},${Math.abs(l)/160})`,e.fillRect(0,o,2048,205);for(let c=0;c<150;c++){let h=o+n()*205,u=n()<.5;e.strokeStyle=u?`rgba(255,214,170,${.02+n()*.05})`:`rgba(12,6,3,${.05+n()*.14})`,e.lineWidth=.6+n()*2.2,e.beginPath(),e.moveTo(0,h);let d=.002+n()*.003,f=2+n()*9,v=n()*7;for(let _=0;_<=2048;_+=32)e.lineTo(_,h+Math.sin(_*d+v)*f+Math.sin(_*d*3.1+v)*f*.3);e.stroke()}e.fillStyle="rgba(0,0,0,.45)",e.fillRect(0,o,2048,2.5)}let r=ye(t);return r.wrapS=r.wrapT=We,r.anisotropy=12,r}var Ra=class s{static async create(t,e){let n=new s;n.d=t,n.api=e,n.kind=t.device||"laptop";let i=n.scene=new ke,r=(t.time||"evening")!=="day",a=await e.env(t.room||(r?"lobby":"apartment"));i.environment=a.map,i.environmentIntensity=t.ambient??(r?.42:.8),i.background=a.sky,i.backgroundBlurriness=t.blur??.2,i.backgroundIntensity=t.bg??(r?.34:.7),i.backgroundRotation.y=i.environmentRotation.y=t.turn??2.2,e.img=await wh(e,t);let o=$1(t.wood!=="light"),l=await dn("assets/normals/wood.webp",!1);l.wrapS=l.wrapT=We,l.repeat.set(3,3),o.repeat.set(1.3,1.3);let c=new ct(new ce(26,16),new he({map:o,normalMap:l,normalScale:new mt(.05,.05),roughness:.58,roughnessMap:je(),metalness:0,clearcoat:.12,clearcoatRoughness:.45}));c.rotation.x=-Math.PI/2,c.receiveShadow=!0,i.add(c);let h=new De(r?16767406:16773856,r?95:150,26,.62,.85,1.7);h.position.set(-5.2,6.4,3.6),h.target.position.set(0,.4,0),h.castShadow=!0,h.shadow.mapSize.set(2048,2048),h.shadow.bias=-4e-4,h.shadow.radius=7,h.shadow.camera.near=2,h.shadow.camera.far=18,i.add(h,h.target);let u=new De(10273791,r?9:6,20,.8,1,1.7);return u.position.set(5,3.6,-4.2),u.target.position.set(0,.8,0),i.add(u,u.target),n.scr=n.kind==="paper"?{update(){}}:t.terminal?new ur(t.terminal===!0?t:t.terminal,e):t.page&&!t.url?new Aa(t,e,n.kind==="phone"):t.image?new Xl(t,e):new Wl(t,e,n.kind==="phone"),n.dev=new Ie,i.add(n.dev),await n[n.kind](i,r),n.kind!=="paper"&&n.props(i),n.scr instanceof Aa&&n.marks(),n.night=r,n}screenMat(){let t=this.d.glow??(this.scr instanceof ur?.95:1.22);return new Pe({map:this.scr.t,color:new Et(t,t,t)})}sheen(t,e,n){let i=new ct(Vn(t,e,n,12),new be({transparent:!0,depthWrite:!1,blending:en,vertexShader:"varying vec2 q; varying vec3 n,e; void main(){ q=uv; vec4 p=modelViewMatrix*vec4(position,1.); e=-p.xyz; n=normalMatrix*normal; gl_Position=projectionMatrix*p; }",fragmentShader:"varying vec2 q; varying vec3 n,e; void main(){ float f=pow(1.-abs(dot(normalize(n),normalize(e))),2.4); float d=q.x*.72+q.y; float b=smoothstep(1.02,1.2,d)*smoothstep(1.52,1.32,d)+.5*smoothstep(.72,.8,d)*smoothstep(.94,.88,d); gl_FragColor=vec4(vec3(.82,.9,1.)*b*(.010+f*.24),1.); }"}));i.position.copy(this.surf.position),i.position.z+=.0016,this.surf.parent.add(i)}place(t,e){this.SW=t,this.SH=e,this.surf.updateWorldMatrix(!0,!1),this.o=St(0,0,0).applyMatrix4(this.surf.matrixWorld),this.nx=St(1,0,0).transformDirection(this.surf.matrixWorld),this.ny=St(0,1,0).transformDirection(this.surf.matrixWorld),this.nz=St(0,0,1).transformDirection(this.surf.matrixWorld)}pt(t,e,n=0){return this.o.clone().addScaledVector(this.nx,(t-.5)*this.SW).addScaledVector(this.ny,(.5-e)*this.SH).addScaledVector(this.nz,n)}phone(t){let a=this.dev,o=new Yt({color:9146264,metalness:1,roughness:.24,roughnessMap:je()}),l=new ct(hi(1.5,3.15,.165,.235,.034,16),o);l.castShadow=l.receiveShadow=!0,a.add(l);let c=new ct(Vn(1.5-.035,3.15-.035,.235-.018,16),new he({color:131587,roughness:.1,clearcoat:.6,clearcoatRoughness:.05,envMapIntensity:.5}));c.position.z=.165/2+.0012,a.add(c),this.surf=new ct(Vn(1.5-.11,3.15-.11,.235-.05,16),this.screenMat()),this.surf.position.z=.165/2+.003,a.add(this.surf),this.sheen(1.5-.11,3.15-.11,.235-.05);for(let[d,f,v]of[[1.5/2,.55,.34],[-1.5/2,.72,.2],[-1.5/2,.42,.2]]){let _=new ct(new Le(.03,v,.07,2,.012),o);_.position.set(d,f,0),a.add(_)}let h=new ct(new Le(1,.14,.92,4,.05),new Yt({color:2303533,metalness:.7,roughness:.4}));h.position.set(0,.07,-.12),h.castShadow=h.receiveShadow=!0,t.add(h),a.position.set(0,3.15/2*Math.cos(.16)+.13,-.05),a.rotation.x=-.16,a.updateWorldMatrix(!0,!0),this.place(1.5-.11,3.15-.11),this.fitW=1.6;let u=new De(13623551,6,6,1,1,1.6);u.position.set(0,1.9,.3),u.target.position.set(0,0,2.2),t.add(u,u.target),this.fit=3.15}laptop(t){let i=this.dev,r=new Yt({color:7172732,metalness:.95,roughness:.36,roughnessMap:je()}),a=new ct(hi(5.2,3.55,.13,.16,.03,12),r);a.rotation.x=-Math.PI/2,a.position.y=.085,a.castShadow=a.receiveShadow=!0,i.add(a);let o=new ct(Vn(4.62,1.72,.07),new Yt({color:723983,roughness:.8}));o.rotation.x=-Math.PI/2,o.position.set(0,.1515,-.62),i.add(o);let l=[[14,.2],[14,.29],[14,.29],[13,.29],[12,.29],[9,.29]],c=new Yt({color:1382171,roughness:.62,roughnessMap:je()}),[h,u]=me(2048,762);u.clearRect(0,0,2048,762),u.fillStyle="#e6eeff",u.textAlign="center",u.textBaseline="middle";let d=["esc F1 F2 F3 F4 F5 F6 F7 F8 F9 F10 F11 F12 \u23FB","` 1 2 3 4 5 6 7 8 9 0 - = \u232B","tab Q W E R T Y U I O P [ ] \\","caps A S D F G H J K L ; ' \u23CE","\u21E7 Z X C V B N M , . / \u21E7","ctrl fn super alt _ alt ctrl \u25C2 \u25B8"].map(A=>A.split(" ")),f=-1.44;l.forEach(([A,C],R)=>{let w=Array(A).fill(1);R===1&&(w[13]=1.5),R===2&&(w[0]=1.5),R===3&&(w[0]=1.75,w[12]=1.8),R===4&&(w[0]=2.3,w[11]=2.3),R===5&&(w=[1,1,1,1.25,5,1.25,1,1,1]);let U=w.reduce((V,Z)=>V+Z,0),B=(4.54-.042*(A-1))/U,k=-4.54/2;w.forEach((V,Z)=>{let G=B*V,et=new ct(new Le(G,.045,C-.035,2,.014),c);et.position.set(k+G/2,.172,f+C/2),et.castShadow=!0,i.add(et);let X=d[R][Z];X&&X!=="_"&&(u.font=`500 ${X.length>1?22:34}px Inter`,u.fillText(X,(k+G/2+2.31)/4.62*2048,(f+C/2+1.48)/1.72*762)),k+=G+.042}),f+=C});let v=ye(h),_=new ct(new ce(4.62,1.72),new Pe({map:v,transparent:!0,color:new Et(.9,1,1.25),depthWrite:!1}));_.rotation.x=-Math.PI/2,_.position.set(0,.1955,-.62),i.add(_);let g=new ct(Vn(1.75,1.05,.07),new he({color:6120044,metalness:.7,roughness:.22}));g.rotation.x=-Math.PI/2,g.position.set(0,.152,1.02),i.add(g);let p=new Ie;p.position.set(0,.16,-3.55/2+.03),p.rotation.x=-.3;let S=new ct(hi(5.2,3.5,.075,.16,.025,12),r);S.position.set(0,1.75,0),S.castShadow=!0,p.add(S);let M=new ct(Vn(5.2-.05,3.45,.14,12),new he({color:197380,roughness:.2,clearcoat:.4,envMapIntensity:.35}));M.position.set(0,1.75,.039),p.add(M),this.surf=new ct(Vn(4.96,3.1,.045,6),this.screenMat()),this.surf.position.set(0,1.79,.041),p.add(this.surf),this.sheen(4.96,3.1,.045),i.add(p),i.updateWorldMatrix(!0,!0),this.place(4.96,3.1);let y=new De(11127039,26,7,1,1,1.5);y.position.set(0,2.2,-.9),y.target.position.set(0,0,1.2),t.add(y,y.target),this.fit=3.1,this.fitW=5.3}async paper(t){let e=this.api.img[this.d.image],n=e.width/e.height,i=n>1?5.2/n*1.12:5.2,r=i*n,a=new Qe(e);a.colorSpace=Je,a.anisotropy=16,a.needsUpdate=!0;let o=await dn("assets/normals/paper.webp",!1),l=new ce(r,i,60,60),c=l.attributes.position;for(let g=0;g<c.count;g++){let p=c.getX(g)/r*2,S=c.getY(g)/i*2,M=Math.pow(Math.max(0,p),5)*Math.pow(Math.max(0,-S),3)*.34+Math.pow(Math.max(0,-p),6)*Math.pow(Math.max(0,S),4)*.22+Math.pow(Math.abs(p),8)*.035;c.setZ(g,M)}l.computeVertexNormals(),this.surf=new ct(l,new Yt({map:a,roughness:.92,normalMap:o,normalScale:new mt(.22,.22),side:Xe,envMapIntensity:.7})),this.surf.rotation.set(-Math.PI/2,0,this.d.tilt??.05),this.surf.position.set(0,.012,0),this.surf.castShadow=this.surf.receiveShadow=!0,this.dev.add(this.surf),this.dev.updateWorldMatrix(!0,!0),this.place(r,i),this.fit=i*1.02,this.wide_=r,this.fitW=r;let h=new Ie,u=new ct(new wn(.075,.075,3,6),new Yt({color:14263572,roughness:.42})),d=new ct(new Xi(.075,.3,6),new Yt({color:15124896,roughness:.8})),f=new ct(new Xi(.022,.09,8),new Yt({color:2303275,roughness:.5})),v=new ct(new wn(.079,.079,.2,16),new Yt({color:13225170,metalness:1,roughness:.3})),_=new ct(new wn(.075,.075,.18,16),new Yt({color:14256774,roughness:.85}));d.position.y=1.65,f.position.y=1.77,v.position.y=-1.58,_.position.y=-1.76,h.add(u,d,f,v,_),h.rotation.set(Math.PI/2,0,-.42),h.position.set(r/2+.75,.078,.5),h.traverse(g=>{g.castShadow=!0}),t.add(h)}monitor(t){let i=this.dev,r=new Yt({color:1776930,metalness:.75,roughness:.38,roughnessMap:je()}),a=new ct(hi(7.2+.12,4.5+.12,.16,.09,.025,8),r);a.position.y=4.5/2+1.05,a.castShadow=!0,i.add(a);let o=new ct(Vn(7.2+.08,4.5+.08,.07),new he({color:131587,roughness:.18,clearcoat:1}));o.position.set(0,4.5/2+1.05,.082),i.add(o),this.surf=new ct(Vn(7.2,4.5,.03,4),this.screenMat()),this.surf.position.set(0,4.5/2+1.05,.085),i.add(this.surf),this.sheen(7.2,4.5,.03);let l=new ct(new Le(.7,1.6,.12,3,.04),r);l.position.set(0,.8,-.32),l.castShadow=!0,i.add(l);let c=new ct(new Le(2.5,.08,1.7,3,.035),r);c.position.set(0,.04,-.2),c.castShadow=c.receiveShadow=!0,i.add(c);let h=new ct(hi(3.6,1.15,.1,.08,.02),new Yt({color:2764084,metalness:.5,roughness:.5}));h.rotation.x=-Math.PI/2+.05,h.position.set(-.3,.09,2.25),h.castShadow=!0,i.add(h);let u=new gn(new Le(.2,.05,.19,2,.018),new Yt({color:1382171,roughness:.6}),70),d=new ge;for(let v=0;v<70;v++)d.makeTranslation(-.3-1.56+v%14*.24,.155+(Math.floor(v/14)-2)*0,2.25-.43+Math.floor(v/14)*.215),u.setMatrixAt(v,d);u.castShadow=!0,i.add(u),i.updateWorldMatrix(!0,!0),this.place(7.2,4.5);let f=new De(14674431,40,11,1.1,1,1.5);f.position.set(0,3.2,.4),f.target.position.set(0,0,3.2),t.add(f,f.target),this.fit=4.5,this.fitW=7.4}props(t){let e=this.kind==="phone"?.62:1;if(this.d.props===!1)return;let n=this.kind==="monitor"?4.7:this.kind==="laptop"?3.7:1.95,i=this.kind==="phone"?-1.1:-.4,r=[[0,0],[.46,0],[.5,.05],[.5,1.08],[.47,1.12],[.44,1.08],[.43,.1],[0,.08]].map(v=>new mt(v[0]*e,v[1]*e)),a=new he({color:14278114,roughness:.32,clearcoat:.6,clearcoatRoughness:.2,side:Xe}),o=new ct(new Jr(r,48),a);o.position.set(n,0,i),o.castShadow=o.receiveShadow=!0;let l=new ct(new hs(.3*e,.065*e,12,28,Math.PI),a);l.position.set(n+.5*e,.58*e,i),l.rotation.z=-Math.PI/2,l.castShadow=!0;let c=new ct(new Hr(.43*e,36),new he({color:1838342,roughness:.12,clearcoat:1}));c.rotation.x=-Math.PI/2,c.position.set(n,.95*e,i),t.add(o,l,c);let h=new Ie,u=new ct(new Le(1.5*e,.13*e,2.1*e,3,.03),new Yt({color:1914199,roughness:.65})),d=new ct(new Re(1.45*e,.085*e,2.05*e),new Yt({color:15722971,roughness:.9}));u.position.y=.065*e,d.position.set(.035*e,.065*e,0),h.add(u,d);let f=new ct(new wn(.035*e,.035*e,1.5*e,16),new Yt({color:13159636,metalness:1,roughness:.25}));f.rotation.set(Math.PI/2,0,.35),f.position.set(-.1*e,.165*e,.1),h.add(f),h.position.set(-n*1.04,0,i+.5),h.rotation.y=.32,h.traverse(v=>{v.castShadow=v.receiveShadow=!0}),t.add(h)}marks(){this.hl=[];for(let t of this.api.acts.filter(e=>e.act==="mark")){let e=this.scr.rects(t.n??0),n=0;e.forEach(r=>{n+=r[2]});let i=0;e.forEach(r=>{let a=r[3]*.12,o=new ct(new ce(1,1),new Pe({color:new Et(1,.82,.22),transparent:!0,blending:oa,premultipliedAlpha:!0,depthWrite:!1,toneMapped:!1}));o.visible=!1,this.scene.add(o),this.hl.push({a:t,m:o,r,pad:a,s0:i/n,s1:(i+r[2])/n}),i+=r[2]})}}anchor(t){let e=this.scr;if(e instanceof ur&&e.pos[t])return this.pt(e.pos[t][0]/2048,e.pos[t][1]/1280,.02);if(typeof t=="string"&&t.startsWith("mark")){let n=e.rects?.(+(t.slice(4)||0))?.[0];if(n)return this.pt((n[0]+n[2]/2)/e.cw,n[1]/e.ch,.02)}return t==="top"?this.pt(.5,0,.02):t==="bar"?this.pt(.5,this.kind==="phone"?.09:.05,.02):Array.isArray(t)?this.pt(t[0],t[1],.02):this.pt(.5,.5,.02)}shot(t){t=typeof t=="string"?{view:t}:t||{};let e=t.view||"device",n=this.kind==="phone",i=t.u??.5,r=t.v??.5,a=t.zoom??1;if(t.mark!==void 0&&this.scr.rects){let g=[].concat(t.mark).flatMap(p=>this.scr.rects(p));if(g.length){let p=Math.min(...g.map(R=>R[0])),S=Math.max(...g.map(R=>R[0]+R[2])),M=Math.min(...g.map(R=>R[1])),y=Math.max(...g.map(R=>R[1]+R[3])),A=this.scr.cw,C=this.scr.ch;i=(p+S)/2/A,r=(M+y)/2/C,a=t.zoom??Math.min(3,A*.82/Math.max(A*.2,S-p))}}let o=t.fov??30,l=(xe>ve?Math.max(this.fit,(this.fitW||this.fit)*xe/ve):this.fit)/2/Math.tan(o*Math.PI/360),c,h,u,d;if(this.kind==="paper"){let g={wide:[-20,-50,1.75],device:[-9,-34,1.24],screen:[0,-16,1.12/a]}[e]||[0,-16,1.12/a];c=this.pt(e==="screen"?i:.5,e==="screen"?r:.5),u=t.angle??g[0],d=t.up??g[1],h=Math.max(l,this.wide_/2/Math.tan(o*Math.PI/360)/(ve/xe))*g[2]}else e==="wide"?(c=this.pt(.5,n?.55:.62),h=l*(n?1.55:1.95),u=t.angle??-26,d=t.up??12):e==="screen"||t.mark!==void 0?(c=this.pt(i,r),h=l*(n?1.1:this.kind==="laptop"&&t.mark===void 0?1.3:1.16)/a,u=t.angle??(n?0:-5),d=t.up??1):(c=this.pt(.5,n?.5:.56),h=l*(n?1.22:1.42),u=t.angle??-17,d=t.up??8);t.dist&&(h*=t.dist),u*=Math.PI/180,d*=Math.PI/180;let f=this.nz.clone(),v=Math.asin(f.y)+d,_=St(Math.sin(u)*Math.cos(v),Math.sin(v),Math.cos(u)*Math.cos(v));return Ye(c.clone().addScaledVector(_,h),c,o,{shift:t.shift??(e==="screen"&&this.kind==="laptop"?[.03,-.03]:[0,0]),dolly:t.dolly??(e==="screen"||t.mark!==void 0?.012:.045),az:t.az??(e==="screen"||t.mark!==void 0?0:.07),el:t.el??0,move:t.move??2.3,cut:t.cut,aperture:t.aperture??(e==="screen"||t.mark!==void 0?.5:1.6)})}update(t){this.scr.update(t);for(let e of this.hl||[]){let n=Dt(t,e.a.t,e.a.dur||1.1,Ve),i=Math.max(0,Math.min(1,(n-e.s0)/(e.s1-e.s0)));if(e.m.visible=i>0,!e.m.visible)continue;let r=this.scr.cw,a=this.scr.ch,o=e.r[0]-e.pad,l=(e.r[2]+2*e.pad)*i,c=this.pt((o+l/2)/r,(e.r[1]+e.r[3]/2)/a,.0035);e.m.position.copy(c),e.m.quaternion.copy(this.surf.getWorldQuaternion(new En)),e.m.scale.set(l/r*this.SW,(e.r[3]+2*e.pad)/a*this.SH,1)}}look(){return{bloom:.36,threshold:1.25,exposure:this.d.exposure??1.15,vignette:.6,sat:1.05,contrast:1.05,grain:.014,warm:this.night?.25:.1}}};async function wh(s,t){let e={},n=[t.page,t.image,...t.images||[]].filter(Boolean);for(let i of n){let r=s.assets.pages?.[i]||s.assets.photos?.[i];r&&(e[i]=await new Promise((a,o)=>{let l=new Image;l.onload=()=>a(l),l.onerror=()=>o(new Error("image "+r.src)),l.src=r.src}))}return e}function J1(s){let[t,e]=me(1620,2880),n=Math.max(1620/s.width,2880/s.height);e.filter="blur(48px) brightness(.40) saturate(1.15)",e.drawImage(s,(1620-s.width*n)/2,(2880-s.height*n)/2,s.width*n,s.height*n),e.filter="none";let i=Math.min(1240/s.width,960/s.height),r=s.width*i,a=s.height*i,o=(1620-r)/2,l=1340-a/2;return e.save(),e.shadowColor="rgba(0,0,0,.65)",e.shadowBlur=70,e.shadowOffsetY=28,e.fillStyle="#05070c",e.beginPath(),e.roundRect(o,l,r,a,36),e.fill(),e.restore(),e.save(),e.beginPath(),e.roundRect(o,l,r,a,36),e.clip(),e.drawImage(s,o,l,r,a),e.restore(),t.box=[o/1620,l/2880,r/1620,a/2880],t}var Ca=class s{static async create(t,e){let n=new s;n.lift3=0,n.d=t,n.api=e;let i=n.scene=new ke;i.background=new Et(131846),e.img=await wh(e,t);let r=e.img[t.image],a=e.assets.photos[t.image];if(!r)throw new Error("photo missing: "+t.image);n.box=null,t.fit==="card"&&xe>ve&&(r=J1(r),n.box=r.box),n.box&&(n.lift3=.03);let o=new Qe(r);o.colorSpace=Je,o.anisotropy=12,o.needsUpdate=!0;let l=r.width/r.height;n.H=10,n.W=n.H*l,n.rel=0;let c;if(a.depth&&t.depth!==!1&&!n.box){let h=await new Promise((S,M)=>{let y=new Image;y.onload=()=>S(y),y.onerror=M,y.src=a.depth}),u=420,d=Math.max(40,Math.round(u/l)),f=document.createElement("canvas");f.width=u+1,f.height=d+1;let v=f.getContext("2d",{willReadFrequently:!0});v.filter="blur(1.1px)",v.drawImage(h,0,0,u+1,d+1);let _=v.getImageData(0,0,u+1,d+1).data;c=new ce(1,1,u,d),n.rel=(t.relief??1)*3.4,n.dep=(S,M)=>_[(Math.round(Oe(M)*d)*(u+1)+Math.round(Oe(S)*u))*4]/255;let g=n.D0=n.H/2/Math.tan(17*Math.PI/180),p=c.attributes.position;for(let S=0;S<p.count;S++){let M=p.getX(S)+.5,y=.5-p.getY(S),A=(n.dep(M,y)-.5)*n.rel,C=(g-A)/g;p.setXYZ(S,(M-.5)*n.W*C,(.5-y)*n.H*C,A)}}else n.D0=n.H/2/Math.tan(17*Math.PI/180),n.dep=()=>.5,c=new ce(n.W,n.H);return n.mesh=new ct(c,new Pe({map:o})),i.add(n.mesh),n.asp=l,n}inPic(t,e){let n=this.box;return n?[n[0]+t*n[2],n[1]+e*n[3]]:[t,e]}at(t,e){let n=this.rel?(this.dep(t,e)-.5)*this.rel:0,i=(this.D0-n)/this.D0;return St((t-.5)*this.W*i,(.5-e)*this.H*i,n)}anchor(t){let e=Array.isArray(t)?t:(this.d.spots||{})[t]||[.5,.5];return this.at(...this.inPic(e[0],e[1]))}shot(t){t=typeof t=="string"?{}:t||{};let e=Math.max(1,ve/xe/this.asp),n=Math.max(1.1,t.zoom??1.12)*e,i=this.D0/n,r=this.H/n*(ve/xe)/2,a=this.H/n/2,o=(_,g,p)=>Math.max(-Math.max(0,g-p),Math.min(Math.max(0,g-p),_)),l=t.slide??(this.box?.14:.5),c=.985,[h,u]=this.inPic(t.u??.5,t.v??.5),d=o((h-.5)*this.W,this.W/2*c,r+Math.abs(l)/2),f=o((.5-u)*this.H,this.H/2*c,a),v=St(d-l/2,f,0);return Ye(St(d-l/2-l*(t.parallax??.55),f,i),v,34,{dolly:t.push??.055,az:0,track:[l,0,0],move:t.move??2.6,cut:t.cut,focus:t.near!==void 0?i-(t.near-.5)*this.rel:void 0,aperture:this.rel?t.aperture??0:0,shift:t.shift??[0,0]})}update(){}look(){return{bloom:.18,threshold:1.1,exposure:this.d.exposure??1,vignette:.5,sat:this.d.sat??1.02,contrast:1.03,grain:.014,flat:1}}};var di=1,ql=.1,Bf=.05,Hf=s=>1-.27/s;function K1(s){let n=new Re(s,.62,di,26,10,22),i=n.attributes.position,r=St(),a=St();for(let o=0;o<i.count;o++){r.fromBufferAttribute(i,o),a.set(Math.max(-s/2+.085,Math.min(s/2-.085,r.x)),Math.max(-.62/2+.085,Math.min(.62/2-.085,r.y)),Math.max(-di/2+.085,Math.min(di/2-.085,r.z))),r.sub(a),r.lengthSq()>0&&r.normalize().multiplyScalar(.085),r.add(a);let l=Oe((r.y+.62/2)/.62);if(r.x*=1-.27*l/s,r.z=r.z*(1-.24*l)-.035*l,r.y>.16){let c=1-Math.min(1,(r.x/(s/2*Hf(s)*.96))**2);r.y-=Bf*c*Ve((r.y-.16)/.15)}i.setXYZ(o,r.x,r.y,r.z)}return n.computeVertexNormals(),n}function Q1(s,t,e){let[n,i]=me(512,512);i.clearRect(0,0,512,512),i.fillStyle=t,i.textAlign="center",i.textBaseline="middle";let r=s.length>2?150:s.length>1?230:350;for(i.font=`700 ${r}px Inter`;i.measureText(s).width>440;)r-=6,i.font=`700 ${r}px Inter`;i.fillText(s,256,276);let a=ye(n),o=new ce(e*.6,di*.6,20,1);o.rotateX(-Math.PI/2);let l=o.attributes.position;for(let c=0;c<l.count;c++){let h=l.getX(c),u=1-Math.min(1,(h/(e/2*Hf(e)*.96))**2);l.setY(c,.3125-Bf*u),l.setZ(c,l.getZ(c)-.035)}return new ct(o,new Yt({map:a,transparent:!0,roughness:.6,polygonOffset:!0,polygonOffsetFactor:-4,polygonOffsetUnits:-4}))}var Ia=class s{static async create(t,e){let n=new s;n.d=t,n.api=e;let i=n.scene=new ke,r=await e.env(t.room||"studio");i.environment=r.map,i.environmentIntensity=t.ambient??.3,i.background=new Et(t.back||"#0a0e17"),i.fog=new In(i.background,16,42);let a=t.items||[],o=t.rows||1,l=Math.ceil(a.length/o);n.it=[];let c=await dn("assets/normals/leather.webp",!1);c.wrapS=c.wrapT=We,c.repeat.set(22,22);let h=new ct(new ce(90,60),new Yt({color:t.table||1053725,roughness:.72,normalMap:c,normalScale:new mt(.35,.35)}));h.rotation.x=-Math.PI/2,h.receiveShadow=!0,i.add(h);let u=l*(di+ql)+.34,d=o*(di+ql)+.34;if(n.W0=u,n.D0=d,t.case!==!1){let M=new Yt({color:10133933,metalness:1,roughness:.3,roughnessMap:je()}),y=new Ie,A=new ct(new Le(u+.3,.22,d+.3,4,.08),M);A.position.y=.11,y.add(A);for(let[R,D]of[[u+.3,d/2+.075],[u+.3,-d/2-.075]]){let T=new ct(new Le(R,.62,.15,3,.05),M);T.position.set(0,.33,D),y.add(T)}for(let R of[-u/2-.075,u/2+.075]){let D=new ct(new Le(.15,.62,d+.3,3,.05),M);D.position.set(R,.33,0),y.add(D)}let C=new ct(new ce(u,d),new Yt({color:855828,roughness:.8}));if(C.rotation.x=-Math.PI/2,C.position.y=.225,y.add(C),t.caseText){let[R,D]=me(2048,128);D.fillStyle="#eaf1ff",D.font="700 74px Inter",D.textAlign="center",D.textBaseline="middle",D.letterSpacing="10px",D.fillText(t.caseText,1024,68);let T=new ct(new ce(u*.8,u*.8/16),new Pe({map:ye(R),transparent:!0,opacity:.8}));T.position.set(0,.34,d/2+.1515),y.add(T)}y.traverse(R=>{R.castShadow=R.receiveShadow=!0}),i.add(y)}let f=t.colors||["#e9e5dc"],v=new Et(t.hot||e.accent),_=qe(4);a.forEach((M,y)=>{let A=typeof M=="string"?{text:M}:M,C=Math.floor(y/l),R=Math.min(l,a.length-C*l),D=new Ie,T=new Et(A.color||f[y%f.length]),w=new ct(K1(di),new he({color:T,roughness:.5,roughnessMap:je(),clearcoat:.18,clearcoatRoughness:.45,emissive:v,emissiveIntensity:0}));w.castShadow=w.receiveShadow=!0,D.add(w,Q1(A.text,T.getHSL({}).l>.5?"#161a22":"#f3f6fc",di)),D.home=St((y%l-(R-1)/2)*(di+ql),.56,(C-(o-1)/2)*(di+ql)),D.spin=[(_()-.5)*.9,(_()-.5)*.8],i.add(D),n.it.push({g:D,m:w,o:A,id:A.id||A.text})});let g=e.acts.find(M=>M.act==="drop");n.t0=g?g.t:-99,n.each=g?g.each??Math.min(.24,(g.dur||2.6)/Math.max(1,a.length)):0,n.lights=e.acts.filter(M=>M.act==="light");let p=new De(16772829,135,40,.5,.8,1.75);p.position.set(-7.5,11,6.5),p.castShadow=!0,p.shadow.mapSize.set(2048,2048),p.shadow.bias=-4e-4,p.shadow.radius=6,p.shadow.camera.near=4,p.shadow.camera.far=30,i.add(p,p.target);let S=new De(8368895,62,40,.6,1,1.75);return S.position.set(9,6,-8),i.add(S,S.target),n}anchor(t){let e=this.it.find(n=>n.id===t);return e?e.g.home.clone().add(St(0,.34,0)):t==="case"?St(0,.5,this.D0/2+.15):St(0,.5,0)}shot(t){t=typeof t=="string"?{view:t}:t||{};let e=this.W0+1,n=t.fov??28,i=e/2/Math.tan(n*Math.PI/360)/(ve/xe);if(t.on){let f=this.anchor(t.on),v=t.dist??6.2,_=(t.angle??-24)*Math.PI/180,g=(t.up??34)*Math.PI/180;return Ye(f.clone().add(St(Math.sin(_)*Math.cos(g),Math.sin(g),Math.cos(_)*Math.cos(g)).multiplyScalar(v)),f,n,{dolly:t.dolly??.07,az:t.az??.1,move:t.move??2.2,aperture:t.aperture??1.4,shift:t.shift??[0,0],cut:t.cut})}let r=t.view||"front",[a,o,l]=r==="top"?[0,74,1.12]:r==="left"?[-46,24,.74]:r==="low"?[-22,13,.92]:[-10,36,1.1],c=(t.angle??a)*Math.PI/180,h=(t.up??o)*Math.PI/180,u=i*l*(t.dist??1),d=St(r==="left"?-this.W0*.22:0,.3,0);return Ye(d.clone().add(St(Math.sin(c)*Math.cos(h),Math.sin(h),Math.cos(c)*Math.cos(h)).multiplyScalar(u)),d,n,{dolly:t.dolly??.05,az:t.az??.16,el:t.el??0,move:t.move??2.4,aperture:t.aperture??1.1,shift:t.shift??[0,0],cut:t.cut})}update(t){this.it.forEach((e,n)=>{let i=this.t0+n*this.each,r=.62,a=(t-i)/r,o=a<=0?1:a>=1?0:1-a*a,l=a>1?-Math.exp(-(a-1)*9)*.035*Math.cos((a-1)*14):0;e.g.visible=a>0,e.g.position.copy(e.g.home),e.g.position.y+=o*4.4+l,e.g.rotation.set(e.g.spin[0]*o,e.g.spin[1]*o,0);let c=0;for(let h of this.lights)(h.on===e.id||h.on==="all")&&t>=h.t&&(c=Math.max(c,Math.min(Dt(t,h.t,.4,Se),h.stay?1:1-Dt(t,(h.until??h.end)-.4,.5))));e.m.material.emissiveIntensity=c*.55})}look(){return{bloom:.45,threshold:1,exposure:this.d.exposure??1,vignette:.55,sat:1.05,contrast:1.05,grain:.014}}};function j1(s,t){let[e,n]=me(2048,2048),i=qe(s);n.fillStyle="#20242f",n.fillRect(0,0,2048,2048);let r=[[74,88,132],[96,78,132],[58,108,122],[128,104,74],[70,74,104],[108,72,98]],a=(v,_,g,p,S,M)=>{n.fillStyle=`rgb(${S})`,n.fillRect(v,_,g,p);let y=g*p/M;for(let A=0;A<y;A++){let C=i(),R=.1+i()*.28;n.fillStyle=C<.5?`rgba(255,255,255,${R*.5})`:`rgba(0,0,0,${R})`;let D=i()<.5;n.fillRect(v+i()*g,_+i()*p,D?4+i()*34:1.6,D?1.6:4+i()*34)}n.strokeStyle="rgba(0,0,0,.65)",n.lineWidth=5,n.strokeRect(v,_,g,p),n.strokeStyle="rgba(255,240,210,.20)",n.lineWidth=1.5,n.strokeRect(v+4,_+4,g-8,p-8)},o=60,l=t>16?8:4,c=Math.ceil(t/l),h=300,u=2048-2*o,d=(u-h)/2;for(let v=0;v<2;v++){let _=v?o+d+h:o,g=Math.max(1,Math.ceil(c/2));for(let p=0;p<g;p++)for(let S=0;S<l;S++){let M=u/l,y=d/g,A=o+S*M,C=_+p*y,R=r[v*2%2+(S+p)%2];a(A,C,M,y,R,260),a(A+M*.08,C+y*.1,M*.52,y*.36,r[2],90),a(A+M*.08,C+y*.54,M*.3,y*.36,r[4],150),a(A+M*.66,C+y*.1,M*.26,y*.8,r[5],110)}}for(let v=0;v<6;v++)a(o+v*u/6,o+d,u/6,h,r[v%2?3:4],70);n.strokeStyle="#c9a86a",n.lineWidth=14,n.strokeRect(22,22,2004,2004);let f=ye(e);return f.anisotropy=16,f}function tv(s,t){let[e,n]=me(3072,3072),[i,r]=me(3072,3072),a=qe(s);n.fillStyle=t?"#0b1a1c":"#0d3326",n.fillRect(0,0,3072,3072),r.fillStyle="#404040",r.fillRect(0,0,3072,3072);let o=t?"#17393c":"#1c5a42";for(let h=0;h<24;h++){let u=h%4,d=9+Math.floor(a()*12),f=900+a()*1200,v=15,_=380+a()*900,g=(a()-.5)*900;for(let p=0;p<d;p++){let S=f+(p-d/2)*v,M=850-p*v*.2,y=M-Math.abs(g)*.9-p*v*(g>0?1:-1)*.4,A=(R,D)=>u===0?[R,D]:u===1?[3072-D,R]:u===2?[3072-R,3072-D]:[D,3072-R];for(let[R,D,T]of[[n,6,o],[r,7,"#a8a8a8"]])R.strokeStyle=T,R.lineWidth=D,R.lineJoin="round",R.beginPath(),R.moveTo(...A(S,M+260)),R.lineTo(...A(S,M)),R.lineTo(...A(S+g,y)),R.lineTo(...A(S+g,y-_)),R.stroke();let C=A(S+g,y-_);n.fillStyle="#b99a58",n.beginPath(),n.arc(C[0],C[1],8,0,7),n.fill(),n.fillStyle="#0a0d0c",n.beginPath(),n.arc(C[0],C[1],3.6,0,7),n.fill()}}for(let h=0;h<700;h++){let u=a()*3072,d=a()*3072;Math.abs(u-1536)<780&&Math.abs(d-1536)<780||(n.fillStyle="#a98c50",n.beginPath(),n.arc(u,d,5,0,7),n.fill(),n.fillStyle="#07100d",n.beginPath(),n.arc(u,d,2.4,0,7),n.fill())}n.fillStyle="rgba(235,245,240,.55)",n.font="600 26px Inter";for(let h=0;h<90;h++){let u=a()*2950,d=a()*3e3;Math.abs(u-1536)<850&&Math.abs(d-1536)<850||n.fillText("CRULQ"[Math.floor(a()*5)]+Math.floor(a()*900+10),u,d)}let l=ye(e),c=ye(i,!1);for(let h of[l,c])h.anisotropy=16,h.wrapS=h.wrapT=ks,h.repeat.set(3,3),h.offset.set(-1,-1);return[l,c]}var Pa=class s{static async create(t,e){let n=new s;n.d=t,n.api=e;let i=n.scene=new ke,r=await e.env(t.room||"hall");i.environment=r.map,i.environmentIntensity=t.ambient??.62,i.environmentRotation.y=1.2,i.background=new Et(329483),i.fog=new In(329483,15,38);let a=5+(t.seed||0),o=qe(a),l=t.memory??4,[c,h]=tv(a,t.dark!==!1),u=n.board=new ct(new ce(66,66),new he({map:c,bumpMap:h,bumpScale:1,roughness:.5,metalness:.12,clearcoat:.28,clearcoatRoughness:.35}));u.rotation.x=-Math.PI/2,u.receiveShadow=!0,i.add(u),n.lift={package:new Ie,die:new Ie,memory:new Ie};for(let k in n.lift)i.add(n.lift[k]);let d=l?3:2.6,f=l?7.4:5,v=l?6.2:5;n.pw=f;let _=new ct(new Le(f,.2,v,3,.05),new he({color:998700,roughness:.38,clearcoat:.6}));_.position.y=.16;let g=new Yt({color:12173e3,metalness:1,roughness:.28,roughnessMap:je()});n.lift.package.add(_);for(let[k,V,Z,G]of[[f,.34,0,v/2-.17],[f,.34,0,-v/2+.17],[.34,v-.68,f/2-.17,0],[.34,v-.68,-f/2+.17,0]]){let et=new ct(new Le(k,.13,V,2,.03),g);et.position.set(Z,.32,G),n.lift.package.add(et)}let p=new ct(new Re(l?5.6:2.9,.05,l?4.5:2.9),new he({color:2303535,metalness:.7,roughness:.3}));p.position.y=.285,n.lift.package.add(p);let S=n.die=new ct(new Re(d,.11,d*(l?1.18:1)),[0,1,2,3,4,5].map(k=>k===2?new he({map:j1(a,t.cores||16),metalness:.82,roughness:.24,iridescence:1,iridescenceIOR:1.7,iridescenceThicknessRange:[180,520],clearcoat:.5,emissive:new Et(e.accent),emissiveIntensity:0}):new Yt({color:5264479,metalness:.8,roughness:.35})));S.position.y=.365,n.lift.die.add(S),n.wd=d,n.mems=[];for(let k=0;k<l;k++){let V=k%2?1:-1,Z=Math.ceil(l/2),G=Math.floor(k/2),et=new Ie,X=3.7/Z-.12;for(let ut=0;ut<5;ut++){let ft=new ct(new Re(1.02,.036,X),new he({color:ut===4?3817293:2764087,metalness:.75,roughness:.3,clearcoat:.4,emissive:new Et(e.warm),emissiveIntensity:0}));ft.position.y=.335+ut*.041,ft.userData.l=ut,et.add(ft)}et.position.set(V*2.12,0,(G-(Z-1)/2)*(X+.12)),n.lift.memory.add(et),n.mems.push(et)}let M=240,y=new gn(new Le(.2,.13,.11,2,.02),new Yt({color:10124118,roughness:.6}),M),A=new gn(new Le(.055,.136,.116,2,.015),new Yt({color:14278116,metalness:1,roughness:.25}),M*2),C=new ge,R=new En,D=St(0,1,0),T=0;for(let k=0;k<M;k++){let V=Math.floor(o()*4),Z=(o()-.5)*f*1.35,G=(V%2?v:f)/2+.35+Math.floor(o()*5)*.24,et=V%2?Z:V?G:-G,X=V%2?V===1?G:-G:Z,ut=V%2?Math.PI/2:0;R.setFromAxisAngle(D,ut),C.compose(St(et,.065,X),R,St(1,1,1)),y.setMatrixAt(k,C);for(let ft of[-1,1]){let At=St(ft*.085,0,0).applyQuaternion(R);C.compose(St(et+At.x,.066,X+At.z),R,St(1,1,1)),A.setMatrixAt(T++,C)}}y.castShadow=A.castShadow=!0,i.add(y,A);let w=new gn(new Le(.8,.5,.8,3,.05),new Yt({color:3817031,metalness:.55,roughness:.45}),14);for(let k=0;k<14;k++)C.makeTranslation(-5.6+k%7*1.86,.25,k<7?-v/2-2.5:v/2+2.5),w.setMatrixAt(k,C);w.castShadow=w.receiveShadow=!0,i.add(w);for(let k in n.lift)n.lift[k].traverse(V=>{V.isMesh&&(V.castShadow=V.receiveShadow=!0)});let U=new De(16772829,150,30,.5,.9,1.7);U.position.set(-6,9,5),U.castShadow=!0,U.shadow.mapSize.set(2048,2048),U.shadow.bias=-4e-4,U.shadow.radius=5,i.add(U,U.target);let B=new De(7645439,85,30,.7,1,1.7);return B.position.set(8,5,-7),i.add(B,B.target),n.flows=e.acts.filter(k=>k.act==="flow").map(k=>n.addFlow(k)),n.lights=e.acts.filter(k=>k.act==="light"),n.open=e.acts.filter(k=>k.act==="open"||k.act==="close"),n}addFlow(t){let e=this.spot(t.from),n=this.spot(t.to),i=new Ie,r=t.lanes||14,a=new Et(t.color||this.api.accent),o=[],l=t.from==="memory"||t.to==="memory"?this.mems:[null];for(let h of l)for(let u=0;u<r;u++){let d=(u-(r-1)/2)*.13,f=h?St(h.position.x,.43,h.position.z+d*.55):e.clone().add(St(0,0,d)),v=h?St(Math.sign(h.position.x)*this.wd*.3,.43,h.position.z+d*.55):n.clone().add(St(0,0,d)),_=h&&t.from!=="memory";o.push({p:_?v:f,q:_?f:v,f:(u*7.13+(h?h.position.z*3.7+h.position.x*5.1:0))*12.9898%1+1})}let c=new gn(new ce(.34,.022),new Pe({color:a.clone().multiplyScalar(4),transparent:!0,blending:en,depthWrite:!1}),o.length*3);return c.rotation.set(0,0,0),c.frustumCulled=!1,i.add(c),this.scene.add(i),{a:t,ms:o,im:c}}spot(t){let e=n=>this.lift[n]?this.lift[n].position.y:0;return t==="die"?St(0,.43+e("die"),0):t==="memory"?this.mems[0]?this.mems[this.mems.length>1?1:0].position.clone().add(St(0,.53+e("memory"),0)):St(1.8,.4,0):t==="package"?St(this.pw/2-.5,.4+e("package"),1.7):t==="power"?St(-1.88,.5,this.mems.length?5.6:5):t==="board"?St(5.4,.02,3.2):Array.isArray(t)?St(t[0],.43,t[1]):St(0,.43,0)}anchor(t){return this.spot(t)}shot(t){t=typeof t=="string"?{view:t}:t||{};let e=t.view||(t.on?"part":"whole"),n={whole:[-28,34,15.5,30],wide:[-36,24,21,32],top:[0,78,17,30],macro:[-34,17,5.2,28],part:[-26,32,7.4,28]}[e]||[-28,34,15.5,30],i=t.on?this.spot(t.on):St(0,.35,0),r=(t.angle??n[0])*Math.PI/180,a=(t.up??n[1])*Math.PI/180,o=(t.dist??1)*n[2]*(xe>ve?1.65:1);return Ye(i.clone().add(St(Math.sin(r)*Math.cos(a),Math.sin(a),Math.cos(r)*Math.cos(a)).multiplyScalar(o)),i,t.fov??n[3],{dolly:t.dolly??.08,az:t.az??.14,el:t.el??0,move:t.move??2.4,shift:t.shift??[0,0],aperture:t.aperture??(e==="macro"?1.6:e==="part"?1.1:.7),cut:t.cut})}update(t){let e=0;for(let o of this.open){let l=Dt(t,o.t,o.dur||2,kn);e=o.act==="open"?Be(e,1,l):Be(e,0,l)}this.lift.package.position.y=e*1.1,this.lift.die.position.y=e*2.9,this.lift.memory.position.y=e*2;let n=o=>{let l=0;for(let c of this.lights)c.on===o&&t>=c.t&&(l=Math.max(l,Math.min(Dt(t,c.t,.6,Se),1-Dt(t,c.until-.5,.5))));return l};this.die.material[2].emissiveIntensity=n("die")*.42;let i=n("memory");this.mems.forEach(o=>o.children.forEach(l=>{l.material.emissiveIntensity=i*(.25+.12*l.userData.l)}));let r=new ge,a=new En().setFromEuler(new Cn(-Math.PI/2,0,0));for(let o of this.flows){let l=Math.min(Dt(t,o.a.t,.5),1-Dt(t,o.a.until-.5,.5));if(o.im.visible=l>0,o.im.material.opacity=l,!l)continue;let c=0;for(let h of o.ms)for(let u=0;u<3;u++){let d=((t-o.a.t)*(o.a.speed||.8)+h.f+u/3)%1;r.compose(h.p.clone().lerp(h.q,d).setY(.45+this.lift.die.position.y*.5),a,St(Math.min(1,d*6,(1-d)*6),1,1)),o.im.setMatrixAt(c++,r)}o.im.instanceMatrix.needsUpdate=!0}}look(){return{bloom:.55,threshold:1,exposure:this.d.exposure??1.15,vignette:.6,sat:1.06,contrast:1.07,grain:.014}}};var zf={metal:s=>new he({color:s||"#b9bfca",metalness:1,roughness:.3,roughnessMap:je(),clearcoat:.2}),copper:()=>new he({color:"#c77a45",metalness:1,roughness:.26,roughnessMap:je()}),gold:()=>new he({color:"#d9ae5a",metalness:1,roughness:.24,roughnessMap:je()}),glass:s=>new he({color:s||"#bfe0ff",metalness:.1,roughness:.06,transparent:!0,opacity:.34,clearcoat:1,clearcoatRoughness:.03,side:Xe}),plastic:s=>new he({color:s||"#e9edf3",roughness:.42,clearcoat:.35,clearcoatRoughness:.3}),rubber:s=>new Yt({color:s||"#22262e",roughness:.82,roughnessMap:je()}),carbon:()=>{let[s,t]=me(1024,640),e=qe(3);t.fillStyle="#17191d",t.fillRect(0,0,1024,640);for(let n=0;n<26e3;n++){let i=14+e()*60;t.fillStyle=`rgba(${i},${i},${i+4},.8)`,t.beginPath(),t.arc(e()*1024,e()*640,.8+e()*2.8,0,7),t.fill()}return new Yt({map:ye(s),roughness:.78,metalness:.25})},crystal:s=>{let[t,e]=me(1024,640),n=qe(8),i=new Et(s||"#7f8cff").getHSL({});for(let r=0;r<1500;r++){let a=n()*1024,o=n()*640,l=14+n()*46;e.fillStyle=`hsl(${i.h*360+n()*26-13},${40+n()*35}%,${26+n()*34}%)`,e.beginPath();for(let c=0;c<6;c++)e.lineTo(a+Math.cos(c*1.05+n()*.5)*l,o+Math.sin(c*1.05+n()*.5)*l);e.fill()}return new he({map:ye(t),roughness:.3,metalness:.35,clearcoat:.7})},pixels:()=>{let[s,t]=me(1536,960);t.fillStyle="#05060a",t.fillRect(0,0,1536,960);for(let n=0;n<960;n+=16)for(let i=0;i<1536;i+=24)["#ff4c4c","#4cff88","#4c8cff"].forEach((r,a)=>{t.fillStyle=r,t.fillRect(i+3+a*7,n+3,4.6,10)});let e=ye(s);return new Yt({map:e,emissiveMap:e,emissive:16777215,emissiveIntensity:.7,roughness:.4})},circuit:s=>{let[t,e]=me(1536,960),n=qe(5);e.fillStyle=s||"#0f3a2c",e.fillRect(0,0,1536,960),e.strokeStyle="rgba(220,190,110,.75)",e.lineWidth=3;for(let i=0;i<120;i++){let r=n()*1536,a=n()*960;e.beginPath(),e.moveTo(r,a);for(let o=0;o<4;o++){let l=Math.floor(n()*8)*Math.PI/4,c=30+n()*130;r+=Math.cos(l)*c,a+=Math.sin(l)*c,e.lineTo(r,a)}e.stroke(),e.fillStyle="#d9b763",e.beginPath(),e.arc(r,a,6,0,7),e.fill()}return new he({map:ye(t),roughness:.42,metalness:.2,clearcoat:.5})},light:s=>new Pe({color:new Et(s||"#fff4dc").multiplyScalar(1.6)})},La=class s{static async create(t,e){let n=new s;n.d=t,n.api=e;let i=n.scene=new ke,r=await e.env(t.room||"hall");i.environment=r.map,i.environmentIntensity=t.ambient??.75,i.environmentRotation.y=.8,i.background=new Et(t.back||"#0a0f18"),i.fog=new In(i.background,18,46);let a=t.layers,o=a.length,l=t.w||5.4,c=t.d||3.5;n.w=l,n.dp=c;let h=.02;n.L=[];let u=await dn("assets/normals/leather.webp",!1);u.wrapS=u.wrapT=We,u.repeat.set(20,20);let d=new ct(new ce(90,70),new he({color:856603,roughness:.5,normalMap:u,normalScale:new mt(.18,.18),clearcoat:.35,clearcoatRoughness:.4}));d.rotation.x=-Math.PI/2,d.receiveShadow=!0,i.add(d),[...a].reverse().forEach((_,g)=>{let p=(_.h||1)*.22,S=(zf[_.look]||zf.plastic)(_.color);S.emissive=S.emissive||new Et(0);let M=new ct(hi(l,c,p,t.round??.28,Math.min(.03,p*.3),10),S),y=M.geometry.attributes.position,A=M.geometry.attributes.uv;for(let C=0;C<y.count;C++)A.setXY(C,y.getX(C)/l+.5,y.getY(C)/c+.5);M.rotation.x=-Math.PI/2,M.castShadow=_.look!=="glass",M.receiveShadow=!0,h+=p/2,n.L.push({id:_.id,g:M,y0:h,i:g,m:S,base:S.emissive.clone(),ei:S.emissiveIntensity??1}),h+=p/2+.012,i.add(M)}),n.top=h,n.gap=t.gap??Math.min(1.25,5.2/o);let f=new De(16773344,190,40,.5,.9,1.7);f.position.set(-7,12,6),f.castShadow=!0,f.shadow.mapSize.set(2048,2048),f.shadow.bias=-5e-4,f.shadow.radius=6,i.add(f,f.target);let v=new De(8368895,130,40,.7,1,1.7);return v.position.set(9,6,-8),i.add(v,v.target),n.ops=e.acts.filter(_=>_.act==="open"||_.act==="close"),n.lights=e.acts.filter(_=>_.act==="light"),n.hot=new Et(t.hot||e.accent),n.t=0,n}opened(t){let e=this.d.opened?1:0;for(let n of this.ops){let i=Dt(t,n.t,n.dur||2.4,kn);e=Be(e,n.act==="open"?1:0,i)}return e}at(t,e){return t.y0+t.i*this.gap*e}anchor(t){let e=this.L.find(n=>n.id===t);return e?St(this.w/2-.25,this.at(e,this.opened(this.t)),this.dp/2-.2):St(0,1,0)}shot(t,e){t=typeof t=="string"?{view:t}:t||{};let n=e?e.end:0,i=this.opened(n),r=this.top+(this.L.length-1)*this.gap*i,a=t.on&&this.L.find(f=>f.id===t.on),o=t.view||(a?"part":"whole"),l={whole:[-32,20,1],wide:[-40,14,1.35],top:[0,62,1.1],part:[-24,24,.62]}[o]||[-32,20,1],c=a?St(0,this.at(a,i),0):St(0,r/2,0),h=Math.max(r*1.35,this.w*1.5)/Math.tan(15*Math.PI/180)/2*l[2]*(t.dist??1)*(xe>ve?1.3:1),u=(t.angle??l[0])*Math.PI/180,d=(t.up??l[1])*Math.PI/180;return Ye(c.clone().add(St(Math.sin(u)*Math.cos(d),Math.sin(d),Math.cos(u)*Math.cos(d)).multiplyScalar(h)),c,30,{dolly:t.dolly??.05,az:t.az??.16,move:t.move??2.6,shift:t.shift??[0,0],aperture:t.aperture??.35,cut:t.cut})}update(t){this.t=t;let e=this.opened(t);for(let n of this.L){n.g.position.y=this.at(n,e);let i=0;for(let r of this.lights)(r.on===n.id||r.on==="all")&&t>=r.t&&(i=Math.max(i,Math.min(Dt(t,r.t,.5,Se),1-Dt(t,r.until-.45,.45))));n.m.isMeshBasicMaterial||(n.m.emissiveMap?n.m.emissiveIntensity=n.ei*(1+i*1.4):(n.m.emissive.copy(this.hot),n.m.emissiveIntensity=i*.5))}}look(){return{bloom:.5,threshold:1,exposure:this.d.exposure??1.12,vignette:.55,sat:1.05,contrast:1.06,grain:.014}}};var Da=class s{static async create(t,e){let n=new s;n.d=t,n.api=e;let i=n.scene=new ke,r=await e.env(t.room||"hall");i.environment=r.map,i.environmentIntensity=t.ambient??.8,i.background=new Et(t.back||"#0a0f18"),i.fog=new In(i.background,20,48);let a=t.items,o=a.length,l=t.max||Math.max(...a.map(y=>y.value)),c=2.6,h=n.H=5.2,u=.72;n.n=o,n.P=c;let d=[e.accent,e.warm,new Et("#5eead4"),new Et("#f48fb1"),new Et("#a78bfa")],f=await dn("assets/normals/leather.webp",!1);f.wrapS=f.wrapT=We,f.repeat.set(20,20);let v=new ct(new ce(90,70),new he({color:856603,roughness:.42,normalMap:f,normalScale:new mt(.12,.12),clearcoat:.5,clearcoatRoughness:.3}));v.rotation.x=-Math.PI/2,v.receiveShadow=!0,i.add(v);let _=new ct(new Le(o*c+.4,.46,2.5,4,.1),new he({color:2764601,metalness:.85,roughness:.34,roughnessMap:je()}));_.position.y=.23,_.castShadow=_.receiveShadow=!0,i.add(_);let g=new he({color:14478335,roughness:.04,metalness:0,transparent:!0,opacity:.16,clearcoat:1,side:Xe,depthWrite:!1}),p=new Yt({color:12896980,metalness:1,roughness:.22});n.it=a.map((y,A)=>{let C=(A-(o-1)/2)*c,R=y.color?new Et(y.color):d[A%d.length].clone();{let Z=R.getHSL({});R.setHSL(Z.h,Math.min(1,Z.s*1.15),Math.min(.46,Z.l))}let D=new ct(new wn(u,u,h,48,1,!0),g);D.position.set(C,.46+h/2,0),D.renderOrder=3,i.add(D);for(let Z of[.52,.46+h]){let G=new ct(new hs(u+.01,.05,12,48),p);G.rotation.x=Math.PI/2,G.position.set(C,Z,0),G.castShadow=!0,i.add(G)}let T=new he({color:R,emissive:R,emissiveIntensity:.16,roughness:.18,clearcoat:.8}),w=new ct(new wn(u-.07,u-.07,1,48),T);w.position.x=C,w.castShadow=!0,i.add(w);let U=new $i(R,0,5,1.6);U.position.set(C,1,1.4),i.add(U);let[B,k]=me(1024,224);k.fillStyle="#eef4ff",k.textAlign="center",k.textBaseline="middle",hr(k,y.label,960,104,700),k.fillText(y.label,512,116);let V=new ct(new ce(c*.92,c*.92*224/1024),new Pe({map:ye(B),transparent:!0}));return V.position.set(C,.24,1.256),V.scale.setScalar(.92),i.add(V),{q:y,x:C,l:w,m:T,pl:U,f:Oe(y.value/l)*(h-.35)}});let S=new De(16773344,170,40,.55,.9,1.7);S.position.set(-7,12,7),S.castShadow=!0,S.shadow.mapSize.set(2048,2048),S.shadow.bias=-5e-4,S.shadow.radius=6,i.add(S,S.target);let M=new De(8368895,130,40,.7,1,1.7);return M.position.set(9,7,-8),i.add(M,M.target),n.gr=e.acts.filter(y=>y.act==="grow"),n.t=0,n}level(t,e){let n=this.gr.find(r=>r.on===t.q.id)||this.gr.find(r=>!r.on);if(!n)return t.f;let i=n.on?0:this.it.indexOf(t);return t.f*Dt(e,n.t+i*(n.each??.35),n.dur||2.2,r=>1-Math.pow(1-Oe(r),3))}anchor(t){let e=this.it.find(n=>n.q.id===t);return e?St(e.x,.52+this.level(e,this.t)+.1,.5):St(0,3,0)}shot(t){t=typeof t=="string"?{view:t}:t||{};let e=t.on&&this.it.find(u=>u.q.id===t.on),n=this.n*this.P+1.6,i=Math.max(n/(ve/xe),7.4)/2/Math.tan(15*Math.PI/180),r=t.view||"front",a={front:[-12,9,1.02],left:[-38,12,.95],low:[-20,3,.9],wide:[-26,16,1.35]}[r]||[-12,9,1.02],o=e?St(e.x,.5+e.f*.62,0):St(0,3.05,0),l=(t.angle??a[0])*Math.PI/180,c=(t.up??a[1])*Math.PI/180,h=i*(e?.58:a[2])*(t.dist??1);return Ye(o.clone().add(St(Math.sin(l)*Math.cos(c),Math.sin(c),Math.cos(l)*Math.cos(c)).multiplyScalar(h)),o,30,{dolly:t.dolly??.05,az:t.az??.14,move:t.move??2.4,shift:t.shift??[0,0],aperture:t.aperture??.5,cut:t.cut})}update(t){this.t=t;for(let e of this.it){let n=Math.max(.001,this.level(e,t));e.l.scale.y=n,e.l.position.y=.5+n/2,e.l.visible=n>.01,e.pl.intensity=1.6*Oe(n),e.pl.position.y=.5+n*.6}}look(){return{bloom:.55,threshold:.95,exposure:this.d.exposure??1.1,vignette:.55,sat:1.06,contrast:1.05,grain:.014}}};var bh={cookie:'<path d="M12 2a10 10 0 1 0 10 10 4 4 0 0 1-5-5 4 4 0 0 1-5-5" /> <path d="M8.5 8.5v.01" /> <path d="M16 15.5v.01" /> <path d="M12 12v.01" /> <path d="M11 17v.01" /> <path d="M7 14v.01" />',server:'<rect width="20" height="8" x="2" y="2" rx="2" ry="2" /> <rect width="20" height="8" x="2" y="14" rx="2" ry="2" /> <line x1="6" x2="6.01" y1="6" y2="6" /> <line x1="6" x2="6.01" y1="18" y2="18" />',smartphone:'<rect x="6" y="2" width="12" height="20" rx="2" ry="2" /> <path d="M12 18h.01" />',laptop:'<path d="M18 5a2 2 0 0 1 2 2v8.526a2 2 0 0 0 .212.897l1.068 2.127a1 1 0 0 1-.9 1.45H3.62a1 1 0 0 1-.9-1.45l1.068-2.127A2 2 0 0 0 4 15.526V7a2 2 0 0 1 2-2z" /> <path d="M20.054 15.987H3.946" />',monitor:'<rect width="20" height="14" x="2" y="3" rx="2" /> <line x1="8" x2="16" y1="21" y2="21" /> <line x1="12" x2="12" y1="17" y2="21" />',globe:'<circle cx="12" cy="12" r="10" /> <path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20" /> <path d="M2 12h20" />',cloud:'<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9" />',database:'<ellipse cx="12" cy="5" rx="9" ry="3" /> <path d="M3 5v14a9 3 0 0 0 18 0V5" /> <path d="M3 12a9 3 0 0 0 18 0" />',lock:'<rect width="18" height="11" x="3" y="11" rx="2" ry="2" /> <path d="M7 11V7a5 5 0 0 1 10 0v4" />',"lock-open":'<rect width="18" height="11" x="3" y="11" rx="2" ry="2" /> <path d="M7 11V7a5 5 0 0 1 9.9-1" />',"key-round":'<path d="M2.586 17.414A2 2 0 0 0 2 18.828V21a1 1 0 0 0 1 1h3a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h1a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h.172a2 2 0 0 0 1.414-.586l.814-.814a6.5 6.5 0 1 0-4-4z" /> <circle cx="16.5" cy="7.5" r=".5" fill="currentColor" />',shield:'<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z" />',"shield-check":'<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z" /> <path d="m9 12 2 2 4-4" />',cpu:'<path d="M12 20v2" /> <path d="M12 2v2" /> <path d="M17 20v2" /> <path d="M17 2v2" /> <path d="M2 12h2" /> <path d="M2 17h2" /> <path d="M2 7h2" /> <path d="M20 12h2" /> <path d="M20 17h2" /> <path d="M20 7h2" /> <path d="M7 20v2" /> <path d="M7 2v2" /> <rect x="4" y="4" width="16" height="16" rx="2" /> <rect x="8" y="8" width="8" height="8" rx="1" />',"memory-stick":'<path d="M12 12v-2" /> <path d="M12 18v-2" /> <path d="M16 12v-2" /> <path d="M16 18v-2" /> <path d="M2 11h1.5" /> <path d="M20 18v-2" /> <path d="M20.5 11H22" /> <path d="M4 18v-2" /> <path d="M8 12v-2" /> <path d="M8 18v-2" /> <rect x="2" y="6" width="20" height="10" rx="2" />',"hard-drive":'<path d="M10 16h.01" /> <path d="M2.212 11.577a2 2 0 0 0-.212.896V18a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-5.527a2 2 0 0 0-.212-.896L18.55 5.11A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z" /> <path d="M21.946 12.013H2.054" /> <path d="M6 16h.01" />',wifi:'<path d="M12 20h.01" /> <path d="M2 8.82a15 15 0 0 1 20 0" /> <path d="M5 12.859a10 10 0 0 1 14 0" /> <path d="M8.5 16.429a5 5 0 0 1 7 0" />',satellite:'<path d="m13.5 6.5-3.148-3.148a1.205 1.205 0 0 0-1.704 0L6.352 5.648a1.205 1.205 0 0 0 0 1.704L9.5 10.5" /> <path d="M16.5 7.5 19 5" /> <path d="m17.5 10.5 3.148 3.148a1.205 1.205 0 0 1 0 1.704l-2.296 2.296a1.205 1.205 0 0 1-1.704 0L13.5 14.5" /> <path d="M9 21a6 6 0 0 0-6-6" /> <path d="M9.352 10.648a1.205 1.205 0 0 0 0 1.704l2.296 2.296a1.205 1.205 0 0 0 1.704 0l4.296-4.296a1.205 1.205 0 0 0 0-1.704l-2.296-2.296a1.205 1.205 0 0 0-1.704 0z" />',"satellite-dish":'<path d="M18 12a6 6 0 0 0-6-6" /> <path d="M2.824 10.459a8 8 0 0 0 10.717 10.717c.558-.276.623-1.012.183-1.452l-9.448-9.448c-.44-.44-1.176-.375-1.452.183" /> <path d="M22 12A10 10 0 0 0 12 2" /> <path d="m9 15 4-4" />',"radio-tower":'<path d="M4.9 16.1C1 12.2 1 5.8 4.9 1.9" /> <path d="M7.8 4.7a6.14 6.14 0 0 0-.8 7.5" /> <circle cx="12" cy="9" r="2" /> <path d="M16.2 4.8c2 2 2.26 5.11.8 7.47" /> <path d="M19.1 1.9a9.96 9.96 0 0 1 0 14.1" /> <path d="M9.5 18h5" /> <path d="m8 22 4-11 4 11" />',router:'<rect width="20" height="8" x="2" y="14" rx="2" /> <path d="M6.01 18H6" /> <path d="M10.01 18H10" /> <path d="M15 10v4" /> <path d="M17.84 7.17a4 4 0 0 0-5.66 0" /> <path d="M20.66 4.34a8 8 0 0 0-11.31 0" />',network:'<rect x="16" y="16" width="6" height="6" rx="1" /> <rect x="2" y="16" width="6" height="6" rx="1" /> <rect x="9" y="2" width="6" height="6" rx="1" /> <path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3" /> <path d="M12 12V8" />',"battery-charging":'<path d="m11 7-3 5h4l-3 5" /> <path d="M14.856 6H16a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-2.935" /> <path d="M22 14v-4" /> <path d="M5.14 18H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h2.936" />',"battery-low":'<path d="M22 14v-4" /> <path d="M6 14v-4" /> <rect x="2" y="6" width="16" height="12" rx="2" />',zap:'<path d="M15.914 4a1.5 1.5 0 0 0-2.474-1.561l-9 9A1.5 1.5 0 0 0 5.5 14h4.002a.5.5 0 0 1 .471.666L8.086 20a1.5 1.5 0 0 0 2.475 1.56l9-9A1.5 1.5 0 0 0 18.5 10h-3.997a.5.5 0 0 1-.472-.667z" />',sun:'<circle cx="12" cy="12" r="4" /> <path d="M12 2v2" /> <path d="M12 20v2" /> <path d="m4.93 4.93 1.41 1.41" /> <path d="m17.66 17.66 1.41 1.41" /> <path d="M2 12h2" /> <path d="M20 12h2" /> <path d="m6.34 17.66-1.41 1.41" /> <path d="m19.07 4.93-1.41 1.41" />',moon:'<path d="M20.985 12.486a9 9 0 1 1-9.473-9.472c.405-.022.617.46.402.803a6 6 0 0 0 8.268 8.268c.344-.215.825-.004.803.401" />',clock:'<circle cx="12" cy="12" r="10" /> <path d="M12 6v6l4 2" />',timer:'<line x1="10" x2="14" y1="2" y2="2" /> <line x1="12" x2="15" y1="14" y2="11" /> <circle cx="12" cy="14" r="8" />',hourglass:'<path d="M5 22h14" /> <path d="M5 2h14" /> <path d="M17 22v-4.172a2 2 0 0 0-.586-1.414L12 12l-4.414 4.414A2 2 0 0 0 7 17.828V22" /> <path d="M7 2v4.172a2 2 0 0 0 .586 1.414L12 12l4.414-4.414A2 2 0 0 0 17 6.172V2" />',"file-text":'<path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z" /> <path d="M14 2v5a1 1 0 0 0 1 1h5" /> <path d="M10 9H8" /> <path d="M16 13H8" /> <path d="M16 17H8" />',folder:'<path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z" />',code:'<path d="m16 18 6-6-6-6" /> <path d="m8 6-6 6 6 6" />',terminal:'<path d="M12 19h8" /> <path d="m4 17 6-6-6-6" />',bug:'<path d="M12 20v-9" /> <path d="M14 7a4 4 0 0 1 4 4v3a6 6 0 0 1-12 0v-3a4 4 0 0 1 4-4z" /> <path d="M14.12 3.88 16 2" /> <path d="M21 21a4 4 0 0 0-3.81-4" /> <path d="M21 5a4 4 0 0 1-3.55 3.97" /> <path d="M22 13h-4" /> <path d="M3 21a4 4 0 0 1 3.81-4" /> <path d="M3 5a4 4 0 0 0 3.55 3.97" /> <path d="M6 13H2" /> <path d="m8 2 1.88 1.88" /> <path d="M9 7.13V6a3 3 0 1 1 6 0v1.13" />',user:'<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2" /> <circle cx="12" cy="7" r="4" />',users:'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2" /> <path d="M16 3.128a4 4 0 0 1 0 7.744" /> <path d="M22 21v-2a4 4 0 0 0-3-3.87" /> <circle cx="9" cy="7" r="4" />',"building-2":'<path d="M10 12h4" /> <path d="M10 8h4" /> <path d="M14 21v-3a2 2 0 0 0-4 0v3" /> <path d="M6 10H4a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-2" /> <path d="M6 21V5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v16" />',factory:'<path d="M12 16h.01" /> <path d="M16 16h.01" /> <path d="M3 19a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V8.5a.5.5 0 0 0-.769-.422l-4.462 2.844A.5.5 0 0 1 15 10.5v-2a.5.5 0 0 0-.769-.422L9.77 10.922A.5.5 0 0 1 9 10.5V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2z" /> <path d="M8 16h.01" />',car:'<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2" /> <circle cx="7" cy="17" r="2" /> <path d="M9 17h6" /> <circle cx="17" cy="17" r="2" />',plane:'<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2" />',rocket:'<path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5" /> <path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09" /> <path d="M9 12a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.4 22.4 0 0 1-4 2z" /> <path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 .05 5 .05" />',camera:'<path d="M13.997 4a2 2 0 0 1 1.76 1.05l.486.9A2 2 0 0 0 18.003 7H20a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2h1.997a2 2 0 0 0 1.759-1.048l.489-.904A2 2 0 0 1 10.004 4z" /> <circle cx="12" cy="13" r="3" />',"map-pin":'<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0" /> <circle cx="12" cy="10" r="3" />',map:'<path d="M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z" /> <path d="M15 5.764v15" /> <path d="M9 3.236v15" />',search:'<path d="m21 21-4.34-4.34" /> <circle cx="11" cy="11" r="8" />',mail:'<path d="m22 7-8.991 5.727a2 2 0 0 1-2.009 0L2 7" /> <rect x="2" y="4" width="20" height="16" rx="2" />',"message-circle":'<path d="M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719" />',phone:'<path d="M13.832 16.568a1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 1.233 14 14 0 0 0 6.392 6.384" />',package:'<path d="M11 21.73a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73z" /> <path d="M12 22V12" /> <polyline points="3.29 7 12 12 20.71 7" /> <path d="m7.5 4.27 9 5.15" />',truck:'<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2" /> <path d="M15 18H9" /> <path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14" /> <circle cx="17" cy="18" r="2" /> <circle cx="7" cy="18" r="2" />',"credit-card":'<rect width="20" height="14" x="2" y="5" rx="2" /> <line x1="2" x2="22" y1="10" y2="10" /> <path d="M6 14h2" />',coins:'<path d="M13.744 17.736a6 6 0 1 1-7.48-7.48" /> <path d="M15 6h1v4" /> <path d="m6.134 14.768.866-.5 2 3.464" /> <circle cx="16" cy="8" r="6" />',banknote:'<rect width="20" height="12" x="2" y="6" rx="2" /> <circle cx="12" cy="12" r="2" /> <path d="M6 12h.01M18 12h.01" />',"chart-line":'<path d="M3 3v16a2 2 0 0 0 2 2h16" /> <path d="m19 9-5 5-4-4-3 3" />',"chart-column":'<path d="M3 3v16a2 2 0 0 0 2 2h16" /> <path d="M18 17V9" /> <path d="M13 17V5" /> <path d="M8 17v-3" />',brain:'<path d="M12 18V5" /> <path d="M15 13a4.17 4.17 0 0 1-3-4 4.17 4.17 0 0 1-3 4" /> <path d="M17.707 6.294A3 3 0 1 0 12 5a3 3 0 1 0-5.707 1.294" /> <path d="M17.996 5.125a4 4 0 0 1 2.526 5.77" /> <path d="M18 18a4 4 0 0 0 2-7.465" /> <path d="M19.967 17.482a4 4 0 1 1-7.967.517 4 4 0 1 1-7.967-.517" /> <path d="M6 18a4 4 0 0 1-2-7.465" /> <path d="M6.004 5.125a4 4 0 0 0-2.526 5.77" />',bot:'<path d="M12 8V4H8" /> <rect width="16" height="12" x="4" y="8" rx="2" /> <path d="M2 14h2" /> <path d="M20 14h2" /> <path d="M15 13v2" /> <path d="M9 13v2" />',eye:'<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0" /> <circle cx="12" cy="12" r="3" />',ear:'<path d="M6 8.5a6.5 6.5 0 1 1 13 0c0 6-6 6-6 10a3.5 3.5 0 1 1-7 0" /> <path d="M15 8.5a2.5 2.5 0 0 0-5 0v1a2 2 0 1 1 0 4" />',mic:'<path d="M12 19v3" /> <path d="M19 10v2a7 7 0 0 1-14 0v-2" /> <rect x="9" y="2" width="6" height="13" rx="3" />',music:'<path d="M21 16V3a1 1 0 0 0-1.28-.96l-10 2.917a1 1 0 0 0-.72.96V19" /> <circle cx="18" cy="16" r="3" /> <circle cx="6" cy="19" r="3" />',image:'<rect width="18" height="18" x="3" y="3" rx="2" ry="2" /> <circle cx="9" cy="9" r="2" /> <path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21" />',video:'<path d="m16 13 5.223 3.482a.5.5 0 0 0 .777-.416V7.87a.5.5 0 0 0-.752-.432L16 10.5" /> <rect x="2" y="6" width="14" height="12" rx="2" />',"gamepad-2":'<line x1="6" x2="10" y1="11" y2="11" /> <line x1="8" x2="8" y1="9" y2="13" /> <line x1="15" x2="15.01" y1="12" y2="12" /> <line x1="18" x2="18.01" y1="10" y2="10" /> <path d="M17.32 5H6.68a4 4 0 0 0-3.978 3.59l-.017.152C2.604 9.416 2 14.456 2 16a3 3 0 0 0 3 3c1 0 1.5-.5 2-1l1.414-1.414A2 2 0 0 1 9.828 16h4.344a2 2 0 0 1 1.414.586L17 18c.5.5 1 1 2 1a3 3 0 0 0 3-3c0-1.545-.604-6.584-.685-7.258q-.01-.075-.017-.151A4 4 0 0 0 17.32 5" />',thermometer:'<path d="M14 4v10.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0" />',droplets:'<path d="M7 16.3c2.2 0 4-1.83 4-4.05 0-1.16-.57-2.26-1.71-3.19S7.29 6.75 7 5.3c-.29 1.45-1.14 2.84-2.29 3.76S3 11.1 3 12.25c0 2.22 1.8 4.05 4 4.05" /> <path d="M12.56 6.6A11 11 0 0 0 14 3.02c.5 2.5 2 4.9 4 6.5s3 3.5 3 5.5a6.98 6.98 0 0 1-11.91 4.97" />',wind:'<path d="M12.8 19.6A2 2 0 1 0 14 16H2" /> <path d="M17.5 8a2.5 2.5 0 1 1 2 4H2" /> <path d="M9.8 4.4A2 2 0 1 1 11 8H2" />',flame:'<path d="M12 3q1 4 4 6.5t3 5.5a1 1 0 0 1-14 0 5 5 0 0 1 1-3 1 1 0 0 0 5 0c0-2-1.5-3-1.5-5q0-2 2.5-4" />',leaf:'<path d="M11 20a10 10 0 0 0 10-10 25.9 25.9 0 0 0-1.04-7.281 1 1 0 0 0-1.755-.325C15.833 5.5 13 5.5 9.8 6.1A7 7 0 0 0 11 20" /> <path d="M2 21a5 5 0 0 1 2.911-4.544C7.613 15.212 8.351 15.24 11 13" />',atom:'<circle cx="12" cy="12" r="1" /> <path d="M20.2 20.2c2.04-2.03.02-7.36-4.5-11.9-4.54-4.52-9.87-6.54-11.9-4.5-2.04 2.03-.02 7.36 4.5 11.9 4.54 4.52 9.87 6.54 11.9 4.5" /> <path d="M15.7 15.7c4.52-4.54 6.54-9.87 4.5-11.9-2.03-2.04-7.36-.02-11.9 4.5-4.52 4.54-6.54 9.87-4.5 11.9 2.03 2.04 7.36.02 11.9-4.5" />',magnet:'<path d="m12 15 4 4" /> <path d="M2.352 10.648a1.205 1.205 0 0 0 0 1.704l2.296 2.296a1.205 1.205 0 0 0 1.704 0l6.029-6.029a1 1 0 1 1 3 3l-6.029 6.029a1.205 1.205 0 0 0 0 1.704l2.296 2.296a1.205 1.205 0 0 0 1.704 0l6.365-6.367A1 1 0 0 0 8.716 4.282z" /> <path d="m5 8 4 4" />',microscope:'<path d="M6 18h8" /> <path d="M3 22h18" /> <path d="M14 22a7 7 0 1 0 0-14h-1" /> <path d="M9 14h2" /> <path d="M9 12a2 2 0 0 1-2-2V6h6v4a2 2 0 0 1-2 2Z" /> <path d="M12 6V3a1 1 0 0 0-1-1H9a1 1 0 0 0-1 1v3" />',telescope:'<path d="m10.065 12.493-6.18 1.318a.934.934 0 0 1-1.108-.702l-.537-2.15a1.07 1.07 0 0 1 .691-1.265l13.504-4.44" /> <path d="m13.56 11.747 4.332-.924" /> <path d="m16 21-3.105-6.21" /> <path d="M16.485 5.94a2 2 0 0 1 1.455-2.425l1.09-.272a1 1 0 0 1 1.212.727l1.515 6.06a1 1 0 0 1-.727 1.213l-1.09.272a2 2 0 0 1-2.425-1.455z" /> <path d="m6.158 8.633 1.114 4.456" /> <path d="m8 21 3.105-6.21" /> <circle cx="12" cy="13" r="2" />',"book-open":'<path d="M12 5v16" /> <path d="M20.001 19A2 2 0 0 0 22 17V5a2 2 0 0 0-1.999-2L16 3.002A5 5 0 0 0 12 5a5 5 0 0 0-4-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 1.999 2H8a5 5 0 0 1 4 2 5 5 0 0 1 4-2z" />',"graduation-cap":'<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z" /> <path d="M22 10v6" /> <path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5" />',heart:'<path d="M2 9.5a5.5 5.5 0 0 1 9.591-3.676.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5l-5.492 5.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5" />',hand:'<path d="M18 11V6a2 2 0 0 0-2-2 2 2 0 0 0-2 2" /> <path d="M14 10V4a2 2 0 0 0-2-2 2 2 0 0 0-2 2v2" /> <path d="M10 10.5V6a2 2 0 0 0-2-2 2 2 0 0 0-2 2v8" /> <path d="M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15" />',pointer:'<path d="M22 14a8 8 0 0 1-8 8" /> <path d="M18 11v-1a2 2 0 0 0-2-2 2 2 0 0 0-2 2" /> <path d="M14 10V9a2 2 0 0 0-2-2 2 2 0 0 0-2 2v1" /> <path d="M10 9.5V4a2 2 0 0 0-2-2 2 2 0 0 0-2 2v10" /> <path d="M18 11a2 2 0 1 1 4 0v3a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15" />',"mouse-pointer-click":'<path d="M14 4.1 12 6" /> <path d="m5.1 8-2.9-.8" /> <path d="m6 12-1.9 2" /> <path d="M7.2 2.2 8 5.1" /> <path d="M9.037 9.69a.498.498 0 0 1 .653-.653l11 4.5a.5.5 0 0 1-.074.949l-4.349 1.041a1 1 0 0 0-.74.739l-1.04 4.35a.5.5 0 0 1-.95.074z" />',fingerprint:'<path d="M12 10a2 2 0 0 0-2 2c0 1.02-.1 2.51-.26 4" /> <path d="M14 13.12c0 2.38 0 6.38-1 8.88" /> <path d="M17.29 21.02c.12-.6.43-2.3.5-3.02" /> <path d="M2 12a10 10 0 0 1 18-6" /> <path d="M2 16h.01" /> <path d="M21.8 16c.2-2 .131-5.354 0-6" /> <path d="M5 19.5C5.5 18 6 15 6 12a6 6 0 0 1 .34-2" /> <path d="M8.65 22c.21-.66.45-1.32.57-2" /> <path d="M9 6.8a6 6 0 0 1 9 5.2v2" />',"qr-code":'<rect width="5" height="5" x="3" y="3" rx="1" /> <rect width="5" height="5" x="16" y="3" rx="1" /> <rect width="5" height="5" x="3" y="16" rx="1" /> <path d="M21 16h-3a2 2 0 0 0-2 2v3" /> <path d="M21 21v.01" /> <path d="M12 7v3a2 2 0 0 1-2 2H7" /> <path d="M3 12h.01" /> <path d="M12 3h.01" /> <path d="M12 16v.01" /> <path d="M16 12h1" /> <path d="M21 12v.01" /> <path d="M12 21v-1" />',barcode:'<path d="M3 5v14" /> <path d="M8 5v14" /> <path d="M12 5v14" /> <path d="M17 5v14" /> <path d="M21 5v14" />',"scan-line":'<path d="M3 7V5a2 2 0 0 1 2-2h2" /> <path d="M17 3h2a2 2 0 0 1 2 2v2" /> <path d="M21 17v2a2 2 0 0 1-2 2h-2" /> <path d="M7 21H5a2 2 0 0 1-2-2v-2" /> <path d="M7 12h10" />',usb:'<circle cx="10" cy="7" r="1" /> <circle cx="4" cy="20" r="1" /> <path d="M4.7 19.3 19 5" /> <path d="m21 3-3 1 2 2Z" /> <path d="M9.26 7.68 5 12l2 5" /> <path d="m10 14 5 2 3.5-3.5" /> <path d="m18 12 1-1 1 1-1 1Z" />',plug:'<path d="M12 22v-5" /> <path d="M15 8V2" /> <path d="M17 8a1 1 0 0 1 1 1v4a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V9a1 1 0 0 1 1-1z" /> <path d="M9 8V2" />',power:'<path d="M12 2v10" /> <path d="M18.4 6.6a9 9 0 1 1-12.77.04" />',settings:'<path d="M9.671 4.136a2.34 2.34 0 0 1 4.659 0 2.34 2.34 0 0 0 3.319 1.915 2.34 2.34 0 0 1 2.33 4.033 2.34 2.34 0 0 0 0 3.831 2.34 2.34 0 0 1-2.33 4.033 2.34 2.34 0 0 0-3.319 1.915 2.34 2.34 0 0 1-4.659 0 2.34 2.34 0 0 0-3.32-1.915 2.34 2.34 0 0 1-2.33-4.033 2.34 2.34 0 0 0 0-3.831A2.34 2.34 0 0 1 6.35 6.051a2.34 2.34 0 0 0 3.319-1.915" /> <circle cx="12" cy="12" r="3" />',wrench:'<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.106-3.105c.32-.322.863-.22.983.218a6 6 0 0 1-8.259 7.057l-7.91 7.91a1 1 0 0 1-2.999-3l7.91-7.91a6 6 0 0 1 7.057-8.259c.438.12.54.662.219.984z" />',hammer:'<path d="m15 12-9.373 9.373a1 1 0 0 1-3.001-3L12 9" /> <path d="m18 15 4-4" /> <path d="m21.5 11.5-1.914-1.914A2 2 0 0 1 19 8.172v-.344a2 2 0 0 0-.586-1.414l-1.657-1.657A6 6 0 0 0 12.516 3H9l1.243 1.243A6 6 0 0 1 12 8.485V10l2 2h1.172a2 2 0 0 1 1.414.586L18.5 14.5" />',layers:'<path d="M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83z" /> <path d="M2 12a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 12" /> <path d="M2 17a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 17" />',boxes:'<path d="M2.97 12.92A2 2 0 0 0 2 14.63v3.24a2 2 0 0 0 .97 1.71l3 1.8a2 2 0 0 0 2.06 0L12 19v-5.5l-5-3z" /> <path d="m7 16.5-4.74-2.85" /> <path d="m7 16.5 5-3" /> <path d="M7 16.5v5.17" /> <path d="M12 13.5V19l3.97 2.38a2 2 0 0 0 2.06 0l3-1.8a2 2 0 0 0 .97-1.71v-3.24a2 2 0 0 0-.97-1.71L17 10.5z" /> <path d="m17 16.5-5-3" /> <path d="m17 16.5 4.74-2.85" /> <path d="M17 16.5v5.17" /> <path d="M7.97 4.42A2 2 0 0 0 7 6.13v4.37l5 3 5-3V6.13a2 2 0 0 0-.97-1.71l-3-1.8a2 2 0 0 0-2.06 0z" /> <path d="M12 8 7.26 5.15" /> <path d="m12 8 4.74-2.85" /> <path d="M12 13.5V8" />',box:'<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z" /> <path d="m3.3 7 8.7 5 8.7-5" /> <path d="M12 22V12" />',"git-branch":'<path d="M15 6a9 9 0 0 0-9 9V3" /> <circle cx="18" cy="6" r="3" /> <circle cx="6" cy="18" r="3" />',workflow:'<rect width="8" height="8" x="3" y="3" rx="2" /> <path d="M7 11v4a2 2 0 0 0 2 2h4" /> <rect width="8" height="8" x="13" y="13" rx="2" />',repeat:'<path d="m17 2 4 4-4 4" /> <path d="M3 11v-1a4 4 0 0 1 4-4h14" /> <path d="m7 22-4-4 4-4" /> <path d="M21 13v1a4 4 0 0 1-4 4H3" />',"refresh-cw":'<path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8" /> <path d="M21 3v5h-5" /> <path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16" /> <path d="M8 16H3v5" />',"arrow-right":'<path d="M5 12h14" /> <path d="m12 5 7 7-7 7" />',check:'<path d="M20 6 9 17l-5-5" />',x:'<path d="M18 6 6 18" /> <path d="m6 6 12 12" />',"triangle-alert":'<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3" /> <path d="M12 9v4" /> <path d="M12 17h.01" />',"circle-help":'<circle cx="12" cy="12" r="10" /> <path d="M9 9.5a3 2.5 0 0 1 6 0c0 2-2 2-3 3.5" /> <path d="M12 17h.01" />',lightbulb:'<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5" /> <path d="M9 18h6" /> <path d="M10 22h4" />',star:'<path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.12 2.12 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.12 2.12 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.12 2.12 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.12 2.12 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.12 2.12 0 0 0 1.597-1.16z" />',flag:'<path d="M4 22V4a1 1 0 0 1 .4-.8A6 6 0 0 1 8 2c3 0 5 2 7.333 2q2 0 3.067-.8A1 1 0 0 1 20 4v10a1 1 0 0 1-.4.8A6 6 0 0 1 16 16c-3 0-5-2-8-2a6 6 0 0 0-4 1.528" />',target:'<circle cx="12" cy="12" r="10" /> <circle cx="12" cy="12" r="6" /> <circle cx="12" cy="12" r="2" />',trophy:'<path d="M10 14.66V17a1 1 0 0 1-1 1 2 2 0 0 0-2 2v2" /> <path d="M14 14.66V17a1 1 0 0 0 1 1 2 2 0 0 1 2 2v2" /> <path d="M17.916 10H19.5A2.5 2.5 0 0 0 22 7.5V5a1 1 0 0 0-1-1h-3" /> <path d="M4 22h16" /> <path d="M6 9a6 6 0 0 0 12 0V3a1 1 0 0 0-1-1H7a1 1 0 0 0-1 1z" /> <path d="M6.084 10H4.5A2.5 2.5 0 0 1 2 7.5V5a1 1 0 0 1 1-1h3" />',store:'<path d="M15 21v-5a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v5" /> <path d="M17.774 10.31a1.12 1.12 0 0 0-1.549 0 2.5 2.5 0 0 1-3.451 0 1.12 1.12 0 0 0-1.548 0 2.5 2.5 0 0 1-3.452 0 1.12 1.12 0 0 0-1.549 0 2.5 2.5 0 0 1-3.77-3.248l2.889-4.184A2 2 0 0 1 7 2h10a2 2 0 0 1 1.653.873l2.895 4.192a2.5 2.5 0 0 1-3.774 3.244" /> <path d="M4 10.95V19a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8.05" />',"shopping-cart":'<path d="m2.05 2.05 1.099-.028a1 1 0 0 1 1.008.815l2.69 14.347A1 1 0 0 0 7.83 18H18" /> <path d="M4.563 5h16.435a1 1 0 0 1 .981 1.204l-1.026 6.226A2 2 0 0 1 18.962 14H6.25" /> <circle cx="18" cy="20" r="2" /> <circle cx="8" cy="20" r="2" />',house:'<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8" /> <path d="M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z" />',bed:'<path d="M2 4v16" /> <path d="M2 8h18a2 2 0 0 1 2 2v10" /> <path d="M2 17h20" /> <path d="M6 8v9" />',watch:'<path d="M12 10v2.2l1.6 1" /> <path d="m16.13 7.66-.81-4.05a2 2 0 0 0-2-1.61h-2.68a2 2 0 0 0-2 1.61l-.78 4.05" /> <path d="m7.88 16.36.8 4a2 2 0 0 0 2 1.61h2.72a2 2 0 0 0 2-1.61l.81-4.05" /> <circle cx="12" cy="12" r="6" />',tv:'<path d="m17 2-5 5-5-5" /> <rect width="20" height="15" x="2" y="7" rx="2" />',radio:'<path d="M16.247 7.761a6 6 0 0 1 0 8.478" /> <path d="M19.075 4.933a10 10 0 0 1 0 14.134" /> <path d="M4.925 19.067a10 10 0 0 1 0-14.134" /> <path d="M7.753 16.239a6 6 0 0 1 0-8.478" /> <circle cx="12" cy="12" r="2" />',bluetooth:'<path d="m7 7 10 10-5 5V2l5 5L7 17" />',nfc:'<path d="M6 8.32a7.43 7.43 0 0 1 0 7.36" /> <path d="M9.46 6.21a11.76 11.76 0 0 1 0 11.58" /> <path d="M12.91 4.1a15.91 15.91 0 0 1 .01 15.8" /> <path d="M16.37 2a20.16 20.16 0 0 1 0 20" />',ship:'<path d="M12 2v2" /> <path d="M12 9.189V13" /> <path d="M19 12V6a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v6" /> <path d="M19.38 19A11.6 11.6 0 0 0 21 13l-8.188-3.639a2 2 0 0 0-1.624 0L3 13.001a11.6 11.6 0 0 0 2.81 7.76" /> <path d="M2 20c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1s1.2 1 2.5 1c2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1" />',cable:'<path d="M17 19a1 1 0 0 1-1-1v-2a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2a1 1 0 0 1-1 1z" /> <path d="M17 21v-2" /> <path d="M19 14V6.5a1 1 0 0 0-7 0v11a1 1 0 0 1-7 0V10" /> <path d="M21 21v-2" /> <path d="M3 5V3" /> <path d="M4 10a2 2 0 0 1-2-2V6a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2a2 2 0 0 1-2 2z" /> <path d="M7 5V3" />',waves:'<path d="M2 12q2.5 2 5 0t5 0 5 0 5 0" /> <path d="M2 19q2.5 2 5 0t5 0 5 0 5 0" /> <path d="M2 5q2.5 2 5 0t5 0 5 0 5 0" />',mountain:'<path d="M9.895 2.553a1 1 0 0 0-1.777-.021l-.061.135-6 17A1 1 0 0 0 3 21h18a1 1 0 0 0 .942-1.336l-5-14a1 1 0 0 0-1.717-.296l-1.208 1.993a1 1 0 0 1-1.752-.067z" />',trees:'<path d="M10 10v.2A3 3 0 0 1 8.9 16H5a3 3 0 0 1-1-5.8V10a3 3 0 0 1 6 0" /> <path d="M7 16v6" /> <path d="M13 19v3" /> <path d="M12 19h8.3a1 1 0 0 0 .7-1.7L18 14h.3a1 1 0 0 0 .7-1.7L16 9h.2a1 1 0 0 0 .8-1.7L13 3l-1.4 1.5" />'};async function kf(s,t,e){let n=bh[s]||bh.box,i=new Image;return i.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${e}" height="${e}" viewBox="0 0 24 24" fill="none" stroke="${t}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">${n}</svg>`),await i.decode(),i}var Es=3,Fi=2,Ua=class s{static async create(t,e){let n=new s;n.d=t,n.api=e;let i=n.scene=new ke,r=await e.env(t.room||"city");i.environment=r.map,i.environmentIntensity=t.ambient??.8,i.background=new Et(t.back||"#070b14"),i.fog=new In(i.background,18,44);let a=await dn("assets/normals/leather.webp",!1);a.wrapS=a.wrapT=We,a.repeat.set(24,24),n.world=new Ie,i.add(n.world);let o=t.items,l=o.length,c=t.layout||"row",h={};if(c==="row")o.forEach((p,S)=>{h[p.id]=St((S-(l-1)/2)*3.75,1.35,-Math.pow(Math.abs(S-(l-1)/2),1.5)*.34)});else if(c==="vs")o.forEach((p,S)=>{h[p.id]=St((S-(l-1)/2)*5.2,1.35,0)});else if(c==="loop")o.forEach((p,S)=>{let M=S/l*Math.PI*2-Math.PI/2,y=1.6+l*.78;h[p.id]=St(Math.cos(M)*y,1.35,Math.sin(M)*y*.86+.5)});else{let p={};o.forEach(M=>{(p[M.level||0]=p[M.level||0]||[]).push(M)});let S=Object.keys(p).map(Number).sort((M,y)=>M-y);S.forEach((M,y)=>p[M].forEach((A,C)=>{h[A.id]=St((C-(p[M].length-1)/2)*3.7,1.35+(S.length-1-y)*2.55,-(S.length-1-y)*.9)}))}n.pos=h;let u=Object.values(h);n.min=u[0].clone(),n.max=u[0].clone(),u.forEach(p=>{n.min.min(p),n.max.max(p)}),n.c=n.min.clone().add(n.max).multiplyScalar(.5),n.c.y-=.1;let d={};e.acts.filter(p=>p.act==="show").forEach(p=>{(Array.isArray(p.on)?p.on:[p.on]).forEach((S,M)=>{d[S]=p.t+M*(p.each??.28)})}),n.lights=e.acts.filter(p=>p.act==="light"),n.marks=e.acts.filter(p=>p.act==="cross"||p.act==="tick"),n.it=await Promise.all(o.map(async(p,S)=>{let M=new Et(p.color||e.accent),y="#"+M.getHexString(),A=new Ie,[C,R]=me(1536,1024),D=R.createLinearGradient(0,0,1536,1024);D.addColorStop(0,"#1d2740"),D.addColorStop(1,"#0d1322"),R.fillStyle=D,R.fillRect(0,0,1536,1024);let T=R.createRadialGradient(330,300,20,330,300,620);T.addColorStop(0,y+"66"),T.addColorStop(1,y+"00"),R.fillStyle=T,R.fillRect(0,0,1536,1024),R.fillStyle=y+"30",R.beginPath(),R.arc(300,296,178,0,7),R.fill(),R.lineWidth=6,R.strokeStyle=y,R.stroke(),R.drawImage(await kf(p.icon,"#ffffff",220),190,186),R.fillStyle="#fff",R.textBaseline="alphabetic";let w=hr(R,p.title,1290,148,700,"Figtree",84);R.font=`700 ${w}px Figtree`,R.fillText(p.title,118,p.sub?700:790),p.sub&&(R.fillStyle="#b9c9e6",R.font="500 68px Inter",Hl(R,p.sub,1300).slice(0,2).forEach((X,ut)=>R.fillText(X,118,812+ut*86)));let U=ye(C);U.anisotropy=16;let B=new he({color:2568780,metalness:.5,roughness:.2,clearcoat:1,emissive:M,emissiveIntensity:.12}),k=new ct(hi(Es,Fi,.17,.2,.035,12),B);k.castShadow=!0,A.add(k);let V=new ct(Vn(Es-.06,Fi-.06,.17,12),new he({map:U,emissiveMap:U,emissive:16777215,emissiveIntensity:.55,roughness:.26,metalness:.1,clearcoat:.7,clearcoatRoughness:.12}));V.position.z=.0866,A.add(V);let Z=h[p.id];A.position.copy(Z),c==="row"&&(A.rotation.y=-Z.x*.035),n.world.add(A);let G=new ct(new Re(Es*.5,.06,.5),new Yt({color:3818068,metalness:.9,roughness:.3}));G.position.set(0,-Fi/2-.03,0),(c!=="tree"||Z.y<1.5)&&A.add(G);let et={};for(let X of n.marks.filter(ut=>ut.on===p.id)){let[ut,ft]=me(256,256);ft.fillStyle=X.act==="cross"?"#ff5d5d":"#35d98a",ft.beginPath(),ft.arc(128,128,118,0,7),ft.fill(),ft.drawImage(await kf(X.act==="cross"?"x":"check","#ffffff",170),43,43);let At=new ct(new ce(.72,.72),new Pe({map:ye(ut),transparent:!0}));At.position.set(Es/2-.12,Fi/2-.1,.2),At.name="mark",A.add(At),et.k=At,et.a=X}return{q:p,g:A,edge:B,face:V,t0:d[p.id],home:Z,m:et}})),n.mir=n.world.clone(!0),n.mir.scale.y=-1;{let p=[];n.mir.traverse(S=>{S.name==="mark"&&p.push(S)}),p.forEach(S=>S.parent.remove(S))}i.add(n.mir),n.mirIt=n.mir.children.slice();let f=new ct(new ce(90,60),new he({color:659226,roughness:.35,normalMap:a,normalScale:new mt(.08,.08),transparent:!0,opacity:.87,clearcoat:.3}));f.rotation.x=-Math.PI/2,f.position.y=.28,f.receiveShadow=!0,i.add(f),n.links=[];let v=t.links===!0||t.links===void 0&&c!=="vs"?c==="tree"?[]:o.slice(1).map((p,S)=>[o[S].id,p.id]).concat(c==="loop"?[[o[l-1].id,o[0].id]]:[]):t.links||[];for(let[p,S]of v)n.addLink(p,S);let _=new De(16773088,150,40,.6,.9,1.7);_.position.set(-6,11,9),_.castShadow=!0,_.shadow.mapSize.set(2048,2048),_.shadow.bias=-5e-4,_.shadow.radius=6,i.add(_,_.target);let g=new De(7317759,60,40,.8,1,1.7);return g.position.set(8,6,-9),i.add(g,g.target),n}addLink(t,e){let n=this.pos[t],i=this.pos[e],r=i.x-n.x,a=i.y-n.y,o=Math.abs(a)>1,l=this.d.layout==="loop",c=o?n.clone().add(St(0,-Math.sign(-a)*Fi/2*1,0)).setY(n.y+Math.sign(a)*Fi/2):l?n.clone().lerp(i,.3):n.clone().add(St(Math.sign(r)*Es/2,0,0)),h=o?i.clone().setY(i.y-Math.sign(a)*Fi/2):l?n.clone().lerp(i,.7):i.clone().add(St(-Math.sign(r)*Es/2,0,0)),u=c.clone().add(h).multiplyScalar(.5),d=new Hn([c,u,h]),f=this.api.acts.find(g=>g.act==="link"&&g.from===t&&g.to===e)||this.api.acts.find(g=>g.act==="link"&&!g.from),v={h:{value:0},t:{value:0},c:{value:new Et(this.api.accent)}},_=new ct(new Jn(d,40,.035,10),new be({transparent:!0,uniforms:v,vertexShader:"varying float x; void main(){ x=uv.x; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",fragmentShader:"uniform float h,t; uniform vec3 c; varying float x; void main(){ if(x>h) discard; float k=fract(t*.7-x*1.0); gl_FragColor=vec4(c*(.45+2.6*pow(k,7.)),1.); }"}));this.scene.add(_),this.links.push({a:t,b:e,act:f,u:v,t:_})}anchor(t){let e=this.pos[t];return e?e.clone().add(St(0,Fi/2,.1)):St(0,2,0)}shot(t){t=typeof t=="string"?{view:t}:t||{};let e=t.on?(Array.isArray(t.on)?t.on:[t.on]).map(f=>this.pos[f]):null,n=e?e.reduce((f,v)=>f.min(v),e[0].clone()):this.min,i=e?e.reduce((f,v)=>f.max(v),e[0].clone()):this.max,r=n.clone().add(i).multiplyScalar(.5),a=i.x-n.x+Es+(e?2.2:1.6),o=i.y-n.y+Fi+(e?1.5:2.2),l=Math.max(a/(ve/xe),o)/2/Math.tan(15*Math.PI/180)*(t.dist??1)+(i.z-n.z)*.4,c=t.view||"front",h={front:[-9,7],left:[-34,9],low:[-16,2],high:[-14,24]}[c]||[-9,7],u=(t.angle??h[0])*Math.PI/180,d=(t.up??h[1])*Math.PI/180;return Ye(r.clone().add(St(Math.sin(u)*Math.cos(d),Math.sin(d),Math.cos(u)*Math.cos(d)).multiplyScalar(l)),r,30,{dolly:t.dolly??.05,az:t.az??.13,move:t.move??2.2,shift:t.shift??[0,0],aperture:t.aperture??.45,cut:t.cut})}update(t){this.it.forEach((e,n)=>{let i=e.t0===void 0?1:Dt(t,e.t0,.95,kn),r=this.mirIt[n];e.g.visible=r.visible=i>.001,e.g.position.set(e.home.x,e.home.y-(1-i)*2.6,e.home.z),e.k=i;let a=0;for(let o of this.lights)(o.on===e.q.id||o.on==="all")&&t>=o.t&&(a=Math.max(a,Math.min(Dt(t,o.t,.45,Se),1-Dt(t,o.until-.45,.45))));if(e.edge.emissiveIntensity=.12+a*2.2,e.face.material.emissiveIntensity=.55+a*.35,r.position.copy(e.g.position),e.m.k){let o=Dt(t,e.m.a.t,.45,l=>l>=1?1:1+2.2*Math.pow(l-1,3)+1.2*Math.pow(l-1,2));e.m.k.scale.setScalar(Math.max(.001,o)),e.m.k.visible=o>.01}});for(let e of this.links){let n=this.it.find(a=>a.q.id===e.a),i=this.it.find(a=>a.q.id===e.b),r=e.act?e.act.t:Math.max(n.t0??-9,i.t0??-9)+.7;e.u.h.value=Dt(t,r,.7,Ve),e.u.t.value=t,e.t.visible=e.u.h.value>0}}look(){return{bloom:.55,threshold:.95,exposure:this.d.exposure??1.12,vignette:.6,sat:1.05,contrast:1.05,grain:.014}}};var ev={earth:wa,datacenter:Ta,desk:Ra,photo:Ca,keys:Ia,chip:Pa,layers:La,compare:Da,cards:Ua},Wn,Jl,Nn,Vf,Zl=1,fr=new Map,Th=new Map;async function nv(s){if(Th.has(s))return Th.get(s);let t=new Bl().loadAsync(`assets/hdri/${s}.exr`).then(e=>{e.mapping=js;let n=new or(Wn),i=n.fromEquirectangular(e);return n.dispose(),i.texture.__keep=1,{map:i.texture,sky:e}});return Th.set(s,t),t}async function Na(s){if(fr.has(s))return fr.get(s);let t=Nn.scenes[s],e=ev[t.set];if(!e)throw new Error("unknown set "+t.set);let n={env:nv,acts:t.acts,beats:t.beats,T0:t.start,T1:t.end,accent:new Et(Nn.accentCss),warm:new Et(Nn.warmCss),data:Nn.data||{},assets:Nn.assets||{},pr:Zl,renderer:Wn,when:(a,o)=>{let l=t.acts.find(c=>c.act===a&&(o===void 0||c.on===o));return l?l.t:void 0}},i=await e.create(t.data||{},n);i.cam=new on(34,ve/xe,i.near||.05,i.far||400);let r=[];t.beats.forEach((a,o)=>{let l=o+1<t.beats.length?t.beats[o+1].start:t.end+.4,c=a.shot,h=i.shot(c,a,o,t.beats.length),u=a.start;if(c&&c.from){let d=c.hold??1.6,f=i.shot(typeof c.from=="string"?{view:c.from}:c.from,a,o,t.beats.length);f.dolly*=.6,f.az*=.5,r.push({t:u,end:u+d,pose:f}),u+=d}r.push({t:u,end:l,pose:h})}),i.rig=new Ma(r),fr.set(s,i);for(let a of[...fr.keys()])fr.size>3&&a<s-1&&fr.delete(a);return i}function $l(s,t,e,n){let i=s.rig.at(t),r=s.cam;r.position.copy(i.pos),r.up.set(0,1,0),r.lookAt(i.look),r.fov=i.fov;let a=i.shift[1]+(xe>ve?s.lift3??s.d?.lift??.07:0);i.shift[0]||a?r.setViewOffset(ve,xe,-i.shift[0]*ve,a*xe,ve,xe):r.clearViewOffset(),r.updateProjectionMatrix(),r.updateMatrixWorld(),s.update(t,r);let o={...s.look(t),...s.d&&s.d.look};return o.focus=i.focus??o.focus??r.position.distanceTo(i.look),o.aperture=i.aperture??o.aperture??0,o.dim=Math.max(o.dim||0,n.dim||0),s.d&&s.d.dofOff&&(o.aperture=0),Jl.draw(s.scene,r,o,e,t*61.7%97),r}var Yl=new H;function iv(s,t){return e=>{let n=s.anchor&&s.anchor(e);return n?(Yl.copy(n).project(t),{x:(Yl.x*.5+.5)*ve,y:(-.5*Yl.y+.5)*xe,ok:Yl.z<1&&(!s.visible||s.visible(e,t))}):null}}window.setup=async s=>{Nn=s,Zl=window.devicePixelRatio||1,s.portrait&&(Lf(1080,1920),document.documentElement.classList.add("portrait")),await Promise.all(["400 20px Inter","500 20px Inter","600 20px Inter","700 20px Inter","800 20px Inter","600 20px Figtree","700 20px Figtree","800 20px Figtree",'400 20px "JetBrains Mono"','700 20px "JetBrains Mono"'].map(n=>document.fonts.load(n))),Wn=new Fl({canvas:document.getElementById("c"),antialias:!1,powerPreference:"high-performance"}),Wn.setPixelRatio(1);let t=Math.round(ve*Zl),e=Math.round(xe*Zl);return Wn.setSize(t,e,!1),Wn.toneMapping=Kn,Wn.outputColorSpace=hn,Wn.shadowMap.enabled=!0,Wn.shadowMap.type=Go,Wn.info.autoReset=!0,Jl=new zl(Wn,t,e),Vf=new Gl(s),!0};var dr=.7;window.frame=async(s,t={})=>{let e=Nn.scenes,n=0;for(;n+1<e.length&&s>=e[n+1].start;)n++;let i=e[n],r=M=>e[M]&&e[M].enter==="cut",a=n,o=-1,l=0;n+1<e.length&&!r(n+1)&&s>e[n+1].start-dr/2?(o=n+1,l=Ve((s-(e[n+1].start-dr/2))/dr)):n>0&&!r(n)&&s<i.start+dr/2&&(a=n-1,o=n,l=Ve((s-(i.start-dr/2))/dr));let c=await Na(a),h=n===a?c:await Na(o),u=o>=0?await Na(o):null,d=M=>{let y=0;for(let A of M.acts)(A.act==="aha"||A.act==="quiz")&&(y=Math.max(y,(A.act==="quiz"?.72:.3)*Math.min(Dt(s,A.t-.2,.9),1-Dt(s,(A.until??A.end)-.5,.6))));return y},v=$l(c,s,0,{dim:d(e[a])});if(u){let M=$l(u,s,1,{dim:d(e[o])});h===u&&(v=M)}Jl.present(u?l:0);let _=Nn.portrait?0:Dt(s,Nn.total-1,.9),g=Nn.portrait?0:1-Dt(s,0,.8);document.getElementById("c").style.opacity=(1-Math.max(_,g)).toFixed(3),document.getElementById("ui").style.opacity=(1-_).toFixed(3),t.clean||Vf.draw(s,{si:n,anchor:iv(h,v),credit:i.credit,scrim:h.scrim}),document.getElementById("ui").style.display=t.clean?"none":"";let p=Wn.getContext(),S=new Uint8Array(4);return p.readPixels(0,0,1,1,p.RGBA,p.UNSIGNED_BYTE,S),!0};window.thumb=async()=>{let s=Nn.thumb,t=(s.scene||1)-1,e=Nn.scenes[t],n=e.beats[(s.beat||1)-1],i=s.beat?n.start+(n.end-n.start)*(s.at??.8):e.start+(e.end-e.start)*(s.at??.8),r=await Na(t);if(s.shot){let f=r.rig;r.rig=new Ma([{t:i-1,end:i+1,pose:r.shot({...s.shot,dolly:0,az:0})}]),$l(r,i,0,{}),r.rig=f}else $l(r,i,0,{});Jl.present(0),document.getElementById("c").style.opacity=1;let a=document.getElementById("ui");a.style.display="",a.style.opacity=1,[...a.children].forEach(f=>{f.style.display="none"});let o=document.createElement("div");o.className="thumb "+(s.side||"left"),o.innerHTML=`<div class="g"></div><div class="x">${s.text.map(f=>`<div><span>${f.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/\*\*(.+?)\*\*/g,"<b>$1</b>")}</span></div>`).join("")}</div>`,o.style.position="absolute",a.appendChild(o);let l=[...o.querySelectorAll("span")],c=s.width||900,h=0,u=l.map(f=>{f.style.fontSize="100px";let v=Math.min(s.max||560,100*c/f.offsetWidth);return h+=v*.92,v}),d=Math.min(1,900/h);return l.forEach((f,v)=>{f.style.fontSize=Math.round(u[v]*d)+"px"}),!0};window.path=async s=>{let t=Nn.scenes,e=[];for(let n of s){let i=0;for(;i+1<t.length&&n>=t[i+1].start;)i++;let r=await Na(i),a=r.rig.at(n);e.push([i,...a.pos.toArray(),...a.look.toArray(),a.fov])}return e};window.ENGINE=2;})();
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
