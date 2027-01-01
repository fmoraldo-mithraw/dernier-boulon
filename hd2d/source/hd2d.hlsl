// HD-2D : eclairage de la carte. Repere du sol : X a droite, Y vers le bas de l'ecran, Z la hauteur ; vue de haut a 25,7 degres.
#define S 0.4330127
#define C 0.9013878
sampler s0 : register(s0); sampler s1 : register(s1); sampler s2 : register(s2); sampler s3 : register(s3);
float4 res : register(c0);      // 1/l, 1/h, l, h
float4 view : register(c1);     // origine de la carte a l'ecran, taille de la carte en pixels du jeu
float4 box : register(c2);      // coin et taille du plan des obstacles
float4 a : register(c3); float4 b : register(c4); float4 c : register(c5); float4 d : register(c6);

void vs(float4 p : POSITION, float2 t : TEXCOORD0, out float4 o : POSITION, out float2 u : TEXCOORD0) { o = p; u = t; }

float4 Id(float2 u) { return tex2Dlod(s0, float4(u, 0, 0)); }
float Num(float4 i) { return floor(i.r * 255 + .5) * 256 + floor(i.g * 255 + .5); }
float3 Pal(float i) { return tex2Dlod(s1, float4((floor(i * 255 + .5) + .5) / 256, .5, 0, 0)).bgr * 4; } // sfall range sa palette a l'envers, sur 64 niveaux
float Noise(float2 p) { return frac(52.9829189 * frac(dot(p, float2(.06711056, .00583715)))); }

struct Two { float4 p : COLOR0; float4 n : COLOR1; };
// s0 numeros, s1 palette, s2 objets
Two decode(float2 u : TEXCOORD0) {
	Two o;
	float4 i = Id(u); float n = Num(i);
	float4 t = tex2Dlod(s2, float4((n + .5) / 8192, .5, 0, 0));          // pente, ligne, nature
	float2 w = u * view.zw - .5 - view.xy;          // au pixel de l'ecran, plus fin que celui du jeu
	float fy = t.y + t.x * w.x; float3 p, m, g;
	if (t.z > 3.5) p = float3(w.x, (w.y + 96) / S, 96 / C);
	else if (t.z > 1.5 && w.y <= fy) p = float3(w.x, fy / S, (fy - w.y) / C);
	else p = float3(w.x, w.y / S, 0);
	float l = dot(Pal(i.b), float3(.3, .6, .1)), v[4];
	float2 q[4] = { float2(1, 0), float2(-1, 0), float2(0, 1), float2(0, -1) };
	[unroll] for (int k = 0; k < 4; k++) { float4 j = Id(u + q[k] / view.zw); v[k] = abs(Num(j) - n) < .5 ? dot(Pal(j.b), float3(.3, .6, .1)) : l; }
	float2 gr = float2(v[0] - v[1], v[2] - v[3]) * 1.5;
	if (t.z < 1.5 || t.z > 3.5 || (p.z <= 0 && !(t.w > .01 && t.w < .04))) m = float3(-gr.x, -gr.y, 1);
	else if (t.z > 2.5) {
		float3 along = t.x < 0 ? float3(.866, -.5, 0) : t.x > 0 ? float3(.5, .866, 0) : float3(1, 0, 0);
		m = (t.x < 0 ? float3(.5, .866, 0) : t.x > 0 ? float3(-.866, .5, 0) : float3(0, 1, 0)) - along * gr.x + float3(0, 0, gr.y);
		if (t.w > .05) m = m * .3 + float3(0, 0, 1);      // un comptoir : eclaire par le dessus
	} else {
		float side = 0;
		[unroll] for (int e = 2; e < 9; e += 3) side += (abs(Num(Id(u - float2(e, 0) / view.zw)) - n) < .5) - (abs(Num(Id(u + float2(e, 0) / view.zw)) - n) < .5);
		m = float3(side * .35 - gr.x, 1, .3 + gr.y);
	}
	o.p = float4(p, t.z + 1 + t.w); o.n = float4(normalize(m), 1);
	return o;
}

// ---- obstacles vus de dessus : r hauteur, g toit
float2 Hgt(float2 g, sampler hm) { return tex2Dlod(hm, float4((g - box.xy) / box.zw, 0, 0)).rg; }
float Trace(float3 p, float3 dir, float len, int n, float roof, float j, sampler hm) {
	float s = 1;
	[loop] for (int i = 0; i < n; i++) {
		float3 q = p + dir * (len * (i + j) / n); float2 h = Hgt(q.xy, hm);
		s = min(s, 1 - smoothstep(2, 10, h.r * 128 - q.z));
		if (roof > .5 && h.g > .5 && q.z > 97 && q.z < 114) s = 0;
	}
	return s;
}

// s0 numeros, s1 palette, s2 place, s3 relief, s4 obstacles ; a soleil, b sa couleur, c ciel, d rebond (w : force de ce qui brille)
sampler s4 : register(s4);
float4 base(float2 u : TEXCOORD0) : COLOR {
	float4 i = Id(u), P = tex2Dlod(s2, float4(u, 0, 0)); float3 n = tex2Dlod(s3, float4(u, 0, 0)).xyz, p = P.xyz;
	float3 al = pow(abs(Pal(i.b)), 2.2); float j = Noise(u * res.zw); bool obj = P.w > 2.5 && P.w < 3.5;
	float3 lit = lerp(d.rgb, c.rgb, .5 + .5 * n.z); float2 h = Hgt(p.xy, s4); float ao = 1;
	[unroll] for (int k = 0; k < 6; k++) { float an = k * 1.047 + j; ao -= .09 * smoothstep(0, 30, Hgt(p.xy + float2(cos(an), sin(an)) * (9 + 7 * (k % 3)), s4).r * 128 - p.z); }
	if (!obj) lit *= max(ao, .4);
	if (h.g > .5 && p.z < 96) lit *= .7;
	float nd = dot(n, a.xyz); if (obj) nd = (nd + .4) / 1.4;
	bool own = obj && frac(P.w) > .01 && frac(P.w) < .04;      // le dinosaure : pas d'ombre de lui sur lui
	if (p.z < 60 && !own) nd *= 1 - tex2Dlod(s4, float4((p.xy - box.xy) / box.zw, 0, 0)).b * saturate(1.5 - p.z / 40);   // sous un arbre, dans l'ombre du dinosaure
	[branch] if (own) lit += b.rgb * max(nd, 0); else if (nd > 0) lit += b.rgb * nd * Trace(p + n * (obj ? 13 : P.w > 3.5 && P.w < 4.5 ? 15 : 7) + float3(0, 0, 1), a.xyz, min(260, (124 - min(p.z, 120)) / max(a.z, .1)), 32, 1, j, s4);
	float3 r = al * lit; if (i.b * 255 > 228.5 && i.b * 255 < 254.5) r += al * d.w;
	float g = frac(P.w); float3 q = Pal(i.b);          // un tir : le dessin eclaire au lieu d'etre eclaire
	if (g > .2 && g < .5) r = max(r, al * (g > .36 ? 3.5 : 2) * (g > .3 ? smoothstep(.3, .6, max(q.r, max(q.g, q.b))) : smoothstep(.7, .85, min(q.r, q.g + .15))));
	return float4(r, 1);
}

// une lampe : a place et portee, b couleur, w : 1 si elle eclaire vers le bas ; c.x brume
float4 lamp(float2 u : TEXCOORD0) : COLOR {
	float4 i = Id(u), P = tex2Dlod(s2, float4(u, 0, 0)); float3 n = tex2Dlod(s3, float4(u, 0, 0)).xyz, p = P.xyz, r = 0;
	float3 v = a.xyz - p; float d2 = dot(v, v), R = a.w; bool obj = P.w > 2.5 && P.w < 3.5; float j = Noise(u * res.zw);
	float3 rd = float3(0, -C, -S); float t = dot(v, rd), h = max(length(v - rd * t), 7);
	r = b.rgb * c.x * ((atan(-t / h) + 1.5708) / h) * exp(-h / (R * .3));
	if (c.y > .5 && P.w > 4.5) r = 0;      // une lampe sous un toit ferme
	[branch] if (d2 < R * R) {
		float di = sqrt(d2); v /= di; float k = dot(n, v); k = obj ? (k + .45) / 1.45 : (k + .08) / 1.08;
		float f = 1 - d2 / (R * R); f = f * f / (1 + d2 / 2600); if (b.w > .5) f *= smoothstep(-.12, .5, v.z) * 1.5;
		if (obj && frac(P.w) > .05 && frac(P.w) < .3) k *= .3;      // une torche, un tireur : leur propre feu les touche, et leur dessin en montre deja le reflet
		if (k > 0) { float3 o = p + n * (obj ? 13 : P.w > 3.5 && P.w < 4.5 ? 15 : 7) + float3(0, 0, 1), e = a.xyz - o; float m = length(e); r += pow(abs(Pal(i.b)), 2.2) * b.rgb * f * k * (obj && frac(P.w) > .01 && frac(P.w) < .04 ? 1 : Trace(o, e / m, m * .93, 18, 0, j, s4)); }
	}
	return float4(r, 0);
}

// flammes et braises : t.xy dans la tache, col.rgb couleur, col.w profondeur ; s2 place
void vsf(float4 p : POSITION, float2 t : TEXCOORD0, float4 k : TEXCOORD1, out float4 o : POSITION, out float2 u : TEXCOORD0, out float4 v : TEXCOORD1) { o = p; u = t; v = k; }
float4 flame(float2 t : TEXCOORD0, float4 k : TEXCOORD1, float2 at : VPOS) : COLOR {
	float4 P = tex2Dlod(s2, float4((at + .5) * res.xy, 0, 0));
	clip(P.w > 2.5 ? k.w + 14 - P.y : 1);      // cachee par ce qui est devant
	return float4(k.rgb * pow(saturate(1 - length(t)), 1.6), 0);
}

float4 down(float2 u : TEXCOORD0) : COLOR { // a.x seuil
	float3 r = 0; [unroll] for (int x = -1; x < 2; x++) [unroll] for (int y = -1; y < 2; y++) r += min(tex2D(s0, u + float2(x, y) * res.xy).rgb, 12) * (x == 0 ? 2 : 1) * (y == 0 ? 2 : 1);
	r /= 16; float m = max(r.r, max(r.g, r.b)); return float4(r * (a.x > 0 ? smoothstep(a.x, a.x * 2.5, m) : 1), 1);
}
float4 up(float2 u : TEXCOORD0) : COLOR {
	float3 r = 0; [unroll] for (int x = -1; x < 2; x++) [unroll] for (int y = -1; y < 2; y++) r += tex2D(s0, u + float2(x, y) * res.xy).rgb * (x == 0 ? 2 : 1) * (y == 0 ? 2 : 1);
	return float4(r / 16, 1);
}
// s1 place ; a.x rayon en pixels, a.y profondeur nette (la ou est le joueur), a.z hauteur de l'ecran au sol
float4 blur(float2 u : TEXCOORD0) : COLOR {
	float4 P = tex2Dlod(s1, float4(u, 0, 0)); float r = a.x * smoothstep(.2, .62, abs(P.y - a.y) / a.z); float3 s = tex2Dlod(s0, float4(u, 0, 0)).rgb; float w = 1;
	[loop] for (int i = 1; i < 32; i++) { float an = i * 2.39996, q = sqrt(i / 32.0); float3 v = tex2Dlod(s0, float4(u + float2(cos(an), sin(an)) * q * r * res.xy, 0, 0)).rgb; float k = 1 + min(dot(v, .33), 4) * 1.5; s += v * k; w += k; }
	return float4(s / w, 1);
}
// s0 numeros, s1 image, s2 halo ; a teinte et exposition, b ombres et force du halo, c.x couleurs
float3 Tone(float2 u) {
	float3 r = tex2D(s1, u).rgb + tex2D(s2, u).rgb * b.w; r *= a.rgb * a.w;
	r = (r * (2.51 * r + .03)) / (r * (2.43 * r + .59) + .14); r = pow(saturate(r), 1 / 2.2);
	r = lerp(dot(r, float3(.3, .6, .1)), r, c.x) + b.rgb * (1 - r); float2 q = u - .5; r *= 1 - dot(q, q) * .5;
	return saturate(r + (Noise(u * res.zw) - .5) * .012);
}
float4 final(float2 u : TEXCOORD0) : COLOR {
	clip(Id(u).a - .5);     // interface, textes et curseur : on n'y touche pas
	return float4(Tone(u), 1);
}
// le petit ecran des dialogues : la meme lumiere que la carte, en gardant les reflets de la vitre ; s3 palette, s4 ce que le jeu y montre ; d place dans la carte
float4 talk(float2 u : TEXCOORD0) : COLOR {
	float2 q = d.xy + u * d.zw; float i = Id(q).b;
	float3 was = tex2Dlod(s3, float4((floor(i * 255 + .5) + .5) / 256, .5, 0, 0)).bgr * 4, now = tex2Dlod(s4, float4(u, 0, 0)).rgb, lit = Tone(q);
	float same = 1 - smoothstep(.01, .12, length(now - was));
	float3 k = clamp((dot(lit, .33) + .03) / (dot(was, .33) + .03), .2, 2.5);
	return float4(lerp(saturate(now * k), lit, same), 1);
}
