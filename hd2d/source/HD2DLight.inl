// ---- l'eclairage : ce que le jeu a en memoire (lampes, murs, toits), puis les passes de la carte graphique
#include "..\HLSL\HD2D\vs.h"
#include "..\HLSL\HD2D\vsf.h"
#include "..\HLSL\HD2D\flame.h"
#include "..\HLSL\HD2D\decode.h"
#include "..\HLSL\HD2D\base.h"
#include "..\HLSL\HD2D\lamp.h"
#include "..\HLSL\HD2D\down.h"
#include "..\HLSL\HD2D\up.h"
#include "..\HLSL\HD2D\blur.h"
#include "..\HLSL\HD2D\final.h"
#include "..\HLSL\HD2D\talk.h"

static const float kS = .4330127f, kC = .9013878f;
static const int kGrid = 512;

enum Role : long { rNone, rLamp, rFloorLamp, rNeon, rThin, rBlock, rWallLamp, rRedLight, rLaser, rPlasma, rRocket, rVolt, rJet, rBlast, rGreenBlast, rCamp, rBrazier, rBarrel, rTorch };   // a partir de rCamp : un feu
struct Shape { long w, h, role; int rock; std::vector<short> top; Lean lean; bool tree, statue; float tall; long lowest; std::vector<float> front; std::vector<std::pair<short, short>> leaves; long hot, hotX, hotY, footX, footY; };   // front : le bord avant au sol ; tall : hauteur du meuble, en pixels   // top : premier pixel plein de chaque colonne
static std::unordered_map<unsigned long long, Shape> shapes;

static int lastRock = 0;           // le dernier dessin lu : 1 paroi de grotte, 2 mur d'abri ou de bunker
static bool lastTree = false, lastStatue = false;
static char wallName[16];
static int under = 0;              // sous terre, ni soleil ni lune : 1 grotte, 2 abri eclaire au plafond

static long RoleOf(long fid) {
	const char* path = nullptr;
	__asm {
		mov  eax, fid;
		call fo::funcoffs::art_get_name_;
		mov  path, eax;
	}
	if (!path) return rNone;
	char n[64]; const char* s = path;
	for (const char* p = path; *p; p++) if (*p == '\\' || *p == '/') s = p + 1;
	strncpy_s(n, s, _TRUNCATE); _strlwr_s(n);
	lastRock = 0;
	lastStatue = strstr(n, "barrel01.") == n;                                        // le dinosaure du motel
	lastTree = strstr(n, "tree") || strstr(n, "bush") || strstr(n, "cac") == n;
	if (((fid >> 24) & 0xF) == fo::ObjType::OBJ_TYPE_WALL) {
		if ((n[0] == 'c' && n[1] == 'a' && isdigit((BYTE)n[2])) || strstr(n, "cav") == n) lastRock = 1;
		else if ((n[0] == 'v' && (n[1] == 'a' || n[1] == 'b')) || strstr(n, "mmb") == n) lastRock = 2;
	}
	if (((fid >> 24) & 0xF) == fo::ObjType::OBJ_TYPE_WALL && n[0] != 'b') strncpy_s(wallName, n, _TRUNCATE);
	auto is = [&](const char* k) { return strstr(n, k) == n; };
	if (((fid >> 24) & 0xF) == fo::ObjType::OBJ_TYPE_MISC) {                            // projectiles et explosions
		if (is("lazr")) return rLaser;
		if (is("expp") || is("explodeg")) return rGreenBlast;
		if (is("plas") || is("plaz") || is("plzm") || is("pball")) return rPlasma;
		if (is("rocket.")) return rRocket;
		if (is("elect") || is("empxpld")) return rVolt;
		if (is("fthro")) return rJet;
		if (is("exp") || is("roktxpd") || is("molotov")) return rBlast;
		return rNone;
	}
	if (is("block")) return rBlock;
	if (is("strlit")) return n[6] >= '5' ? rThin : rLamp;                               // 5 a 7 : casses
	if (is("flamp")) return n[5] == '2' ? rThin : rFloorLamp;
	if (is("wlamp")) return (n[5] - '0') % 2 ? rWallLamp : rNone;                       // les numeros pairs sont casses
	if (is("encl0") || is("sfroad12") || is("sfroad13")) return rWallLamp;
	if (is("mblight3") || is("mblight4")) return rRedLight;
	if (is("vats1.") || is("barsign") || is("neon")) return rNeon;
	if (is("woodfire") || is("gekfire")) return rCamp;
	if (is("brazr") || is("firepit") || is("firpit")) return rBrazier;
	if (is("barrel.")) return rBarrel;                                                 // le seul des barils qui soit en feu
	if (is("atorch")) return rTorch;
	if (is("weed") || is("yrope") || strstr(n, "sign") || is("eggs")) return rThin;
	return rNone;
}

// ---- ce qui brille dans un dessin : l'eclair d'un canon, une boule de feu
static bool Hot(BYTE i) {
	const BYTE* c = (BYTE*)FO_VAR_cmap + i * 3;
	return i && ((i >= 238 && i <= 247) || (max(c[0], max(c[1], c[2])) > 50 && c[0] + c[1] + c[2] > 100));
}

static bool Fires(long fid) {         // une personne qui tire, qui brule ou qui est foudroyee
	if (((fid >> 24) & 0xF) != fo::ObjType::OBJ_TYPE_CRITTER) return false;
	long a = (fid >> 16) & 0xFF;
	return (a >= 45 && a <= 47) || a == 33 || a == 27 || a == 29;
}

// Le bout du canon. De biais, le pixel brillant le plus en avant est un genou ou une epaule que l'eclair allume : on le mesure sur les deux
// profils (directions 1 et 4), ou il est le plus avance du dessin, et on en tire sa portee, son ecart du corps et sa hauteur, au sol.
struct Gun { bool ok; float reach, side, z; std::vector<long> flash; };      // flash : pixels d'eclair de chaque image
static std::unordered_map<DWORD, Gun> guns;

static void Corner(fo::FrmFile* frm, long k, long rot, long& x, long& y) {      // le coin du dessin, compte depuis le pied au debut du geste
	x = frm->xOffsets[rot]; y = frm->yOffsets[rot];
	for (long i = 0; i <= k; i++) { const fo::FrmFrameData* f = frm->GetFrameData(rot, i); x += f->x; y += f->y; }
	x -= fo::func::art_frame_width(frm, k, rot) / 2; y -= fo::func::art_frame_length(frm, k, rot);
}

static const Gun* GunOf(long fid) {
	DWORD key = fid & 0x0FFFFFFF;
	auto it = guns.find(key);
	if (it != guns.end()) return &it->second;
	Gun& g = guns[key];
	g.ok = false; g.reach = g.side = g.z = 0;
	float tx[2] = { -999, -999 }, ty[2] = { 0, 0 }; bool edge[2] = { false, false };
	for (int p = 0; p < 2; p++) {
		long rot = p ? 4 : 1, sign = p ? -1 : 1;
		DWORD lock;
		fo::FrmFile* frm = fo::func::art_ptr_lock((fid & 0x70000000) ? (long)(key | ((rot + 1) << 28)) : fid, &lock);      // un fichier par direction, ou un pour toutes
		if (!frm) continue;
		std::vector<long> n(frm->numFrames, 0); long best = 0, least = LONG_MAX;
		for (long k = 0; k < frm->numFrames; k++) {
			long w = fo::func::art_frame_width(frm, k, rot), h = fo::func::art_frame_length(frm, k, rot); const BYTE* q = fo::func::art_frame_data(frm, k, rot);
			if (q) for (long i = 0; i < w * h; i++) n[k] += Hot(q[i]);
			if (n[k] > n[best]) best = k;
			least = min(least, n[k]);
		}
		if ((long)g.flash.size() < frm->numFrames) g.flash.resize(frm->numFrames, 0);
		for (long k = 0; k < frm->numFrames; k++) g.flash[k] = max(g.flash[k], n[k] - least < 8 ? 0 : n[k] - least);
		const BYTE* q = fo::func::art_frame_data(frm, best, rot);
		if (q && n[best] - least >= 8) {
			long w = fo::func::art_frame_width(frm, best, rot), h = fo::func::art_frame_length(frm, best, rot), x, y;
			Corner(frm, best, rot, x, y);
			for (long r = 0; r < h; r++) for (long c = 0; c < w; c++) if (Hot(q[r * w + c]) && y + r < -.3f * h && (x + c) * sign > tx[p]) { tx[p] = (float)(x + c) * sign; ty[p] = (float)(y + r); edge[p] = (p ? w - 1 - c : c) > w * 3 / 4; }
		}
		fo::func::art_ptr_unlock(lock);
	}
	bool sure = edge[0] || edge[1], a = sure ? edge[0] : tx[0] >= 12, b = sure ? edge[1] : tx[1] >= 12;      // au bord avant du dessin, c'est bien le canon ; sinon, peut-etre le corps
	if (a && b && fabsf(tx[0] - tx[1]) > max(8.f, .4f * max(tx[0], tx[1]))) { if (tx[0] > tx[1]) b = false; else a = false; }
	if (!a && !b) return &g;
	g.ok = true;
	g.side = a && b ? min(20.f, max(-20.f, (ty[0] - ty[1]) / 2 / kS)) : 12.f;
	g.reach = a && b ? (tx[0] + tx[1]) / 2 : a ? tx[0] : tx[1];
	g.z = (a && b ? -(ty[0] + ty[1]) / 2 : a ? g.side * kS - ty[0] : -g.side * kS - ty[1]) / kC;
	return &g;
}

static const Shape* ShapeOf(fo::GameObject* o) {
	unsigned long long key = ((unsigned long long)(DWORD)o->artFid << 16) | (o->rotation << 12) | (o->frm & 0xFFF);
	auto it = shapes.find(key);
	if (it != shapes.end()) return &it->second;
	Shape& s = shapes[key];
	s.w = s.h = 0; s.role = RoleOf(o->artFid); s.rock = lastRock; s.tree = lastTree; s.statue = lastStatue; s.tall = 0; s.lowest = 0; s.lean = { 0, 0 }; s.hot = s.hotX = s.hotY = 0;
	DWORD lock;
	fo::FrmFile* frm = fo::func::art_ptr_lock(o->artFid, &lock);
	if (!frm) return &s;
	s.w = fo::func::art_frame_width(frm, o->frm, o->rotation); s.h = fo::func::art_frame_length(frm, o->frm, o->rotation);
	const BYTE* px = fo::func::art_frame_data(frm, o->frm, o->rotation);
	s.top.assign(max(0L, s.w), -1);
	if (px) {
		for (long c = 0; c < s.w; c++) for (long r = 0; r < s.h; r++) if (px[r * s.w + c]) { s.top[c] = (short)r; break; }
		if (((o->artFid >> 24) & 0xF) == fo::ObjType::OBJ_TYPE_WALL) s.lean = FindLean(o->artFid, o->rotation, o->frm, px, s.w, s.h);
	}
	bool shoots = Fires(o->artFid);
	if (px && (s.role == rWallLamp || s.role == rFloorLamp || s.role == rRedLight)) {      // ou est l'ampoule : le milieu de ce qui brille
		double sx = 0, sy = 0; long n = 0, best = 0;
		for (int pass = 0; pass < 2; pass++) for (long r = 0; r < s.h; r++) for (long c = 0; c < s.w; c++) {
			BYTE i = px[r * s.w + c]; if (!i) continue;
			const BYTE* k = (BYTE*)FO_VAR_cmap + i * 3; long v = k[0] * 2 + k[1] * 2 + k[2];
			if (!pass) best = max(best, v); else if (v > best * 88 / 100) { sx += c; sy += r; n++; }
		}
		if (n) { s.hotX = (long)(sx / n); s.hotY = (long)(sy / n); s.hot = n; }
	}
	if (px && s.role == rTorch) {          // les braises du dessin (couleurs animees) : la flamme en sort
		long sx = 0, n = 0;
		for (long r = 0; r < s.h; r++) for (long c = 0; c < s.w; c++) if (px[r * s.w + c] >= 229 && px[r * s.w + c] < 255) { sx += c; s.hotY = r; n++; }
		s.hotX = n ? sx / n : s.w / 2; s.hot = n;
	}
	if (px && (shoots || (s.role >= rLaser && s.role < rCamp))) {
		static const int ahead[6][2] = { { 4, -3 }, { 5, 0 }, { 4, 3 }, { -4, 3 }, { -5, 0 }, { -4, -3 } };
		const int* v = ahead[o->rotation % 6]; long far2 = LONG_MIN;
		for (long r = 0; r < s.h; r++) for (long c = 0; c < s.w; c++) if (Hot(px[r * s.w + c])) {
			s.hot++;
			long f = c * v[0] + r * v[1];
			if (f > far2) { far2 = f; s.hotX = c; s.hotY = r; }           // le point brillant le plus en avant : le bout du canon
		}
		if (shoots) {               // les reflets de l'armure ne comptent pas : ils sont sur toutes les images
			long least = s.hot;
			for (long i = 0; i < frm->numFrames && least; i++) {
				long w = fo::func::art_frame_width(frm, i, o->rotation), h = fo::func::art_frame_length(frm, i, o->rotation), k = 0;
				const BYTE* q = fo::func::art_frame_data(frm, i, o->rotation);
				if (!q || w <= 0 || h <= 0) continue;
				for (long j = 0; j < w * h; j++) k += Hot(q[j]);
				least = min(least, k);
			}
			s.hot = s.hot - least < 8 ? 0 : s.hot - least;
		}
	}
	if (shoots && ((o->artFid >> 16) & 0xFF) <= 46 && ((o->artFid >> 16) & 0xFF) >= 45) {      // l'eclair dure autant dans toutes les directions, meme cache par le corps
		const Gun* g = GunOf(o->artFid);
		Corner(frm, o->frm, o->rotation, s.footX, s.footY);
		if (g->ok) s.hot = o->frm < (long)g->flash.size() ? g->flash[o->frm] : 0;
	}
	if (px && s.tree) for (long r = 0; r < s.h; r += 2) for (long c = 0; c < s.w; c += 2) if (px[r * s.w + c]) s.leaves.push_back({ (short)c, (short)r });   // la silhouette, pour son ombre
	if (px && s.w > 0) {
		// Le bas du dessin est le bord avant du meuble : on le tend entre les pieds. Sur les cotes il n'y a pas de profondeur, on y lit la hauteur.
		std::vector<int> hull; std::vector<short> bot(s.w, -1); std::vector<float> spans;
		for (long c = 0; c < s.w; c++) for (long r = s.h - 1; r >= 0; r--) if (px[r * s.w + c]) { bot[c] = (short)r; s.lowest = max(s.lowest, r); break; }
		for (int c = 0; c < s.w; c++) {
			if (bot[c] < 0) continue;
			while (hull.size() > 1) {
				int m = hull[hull.size() - 1], k = hull[hull.size() - 2];
				if ((bot[m] - bot[k]) * (c - k) <= (bot[c] - bot[k]) * (m - k)) hull.pop_back(); else break;
			}
			hull.push_back(c);
		}
		s.front.assign(s.w, -1.f);
		for (size_t i = 0; i + 1 < hull.size(); i++) for (int c = hull[i]; c <= hull[i + 1]; c++) s.front[c] = bot[hull[i]] + (bot[hull[i + 1]] - bot[hull[i]]) * (c - hull[i]) / (float)(hull[i + 1] - hull[i]);
		long edge = max(2L, s.w / 8);
		for (long c = 1; c < s.w - 1; c++) if ((c <= edge || c >= s.w - 1 - edge) && s.top[c] >= 0 && s.front[c] >= 0) spans.push_back(s.front[c] - s.top[c]);
		if (!spans.empty()) { std::sort(spans.begin(), spans.end()); s.tall = spans[spans.size() / 2]; }
	}
	fo::func::art_ptr_unlock(lock);
	return &s;
}

struct Light { float x, y, z, r, c[3], k, down; };
static std::vector<Light> lights;
static std::vector<Light> sparks;   // tirs, projectiles, explosions : relus a chaque image
static long sparkWay = -1;            // essai : la direction du dernier tir
static long sparkKinds = 0;          // essai : un bit par sorte vue sur cette image
struct Fire { float x, y, z, size; bool flare; };
static std::vector<Fire> fires;
static std::vector<WORD> grid(kGrid* kGrid);      // hauteur, toit
static std::vector<BYTE> shade(kGrid* kGrid);     // ombre legere des arbres, projetee au sol
static float castX = 0, castY = 0;                // ou tombe l'ombre d'un point haut de 1
static float cell = 4, gridX = 0, gridY = 0;

static void Put(float x, float y, float h, int r) {
	int cx = (int)((x - gridX) / cell), cy = (int)((y - gridY) / cell);
	int v = (int)(h * 2); if (v < 1) return; if (v > 255) v = 255;
	for (int j = max(0, cy - r); j <= min(kGrid - 1, cy + r); j++) for (int i = max(0, cx - r); i <= min(kGrid - 1, cx + r); i++) {
		WORD& g = grid[j * kGrid + i]; if ((g & 255) < v) g = (g & 0xFF00) | v;
	}
}

static void Disc(float x, float y, float radius, float h) {      // un corps vu de dessus : rond
	int x0 = (int)floorf((x - radius - gridX) / cell), x1 = (int)ceilf((x + radius - gridX) / cell), y0 = (int)floorf((y - radius - gridY) / cell), y1 = (int)ceilf((y + radius - gridY) / cell);
	for (int cy = max(0, y0); cy <= min(kGrid - 1, y1); cy++) for (int cx = max(0, x0); cx <= min(kGrid - 1, x1); cx++) {
		float dx = gridX + (cx + .5f) * cell - x, dy = gridY + (cy + .5f) * cell - y, in = (radius - sqrtf(dx * dx + dy * dy)) / cell + .5f;
		if (in <= 0) continue;
		WORD& g = grid[cy * kGrid + cx];
		BYTE v = (BYTE)min(255.f, h * 2 * min(1.f, in));
		if ((g & 255) < v) g = (WORD)((g & 0xFF00) | v);
	}
}

// Le dinosaure du motel, en boules (tools/dinosaure.py boules) : a droite, vers nous, hauteur, rayon, depuis son pied.
static const short statue[][4] = { { -10, -9, 104, 61 }, { -3, -3, 128, 57 }, { 3, 2, 151, 52 }, { 9, 8, 175, 47 }, { 15, 14, 198, 43 }, { 15, 14, 202, 37 }, { 17, 16, 218, 34 }, { 19, 17, 234, 32 }, { 21, 19, 250, 30 }, { 23, 21, 266, 27 }, { -25, -22, 98, 47 }, { -36, -32, 87, 44 }, { -47, -42, 77, 40 }, { -58, -52, 66, 37 }, { -69, -62, 56, 33 }, { -80, -72, 45, 30 }, { -80, -72, 45, 30 }, { -86, -82, 41, 27 }, { -92, -92, 36, 25 }, { -98, -101, 32, 23 }, { -104, -111, 27, 20 }, { -110, -121, 23, 18 }, { -116, -130, 18, 16 }, { -116, -130, 18, 16 }, { -118, -136, 18, 15 }, { -120, -142, 17, 14 }, { -123, -148, 17, 13 }, { -125, -153, 16, 12 }, { -127, -159, 16, 10 }, { -129, -165, 15, 9 }, { -131, -170, 15, 8 }, { -134, -176, 14, 7 }, { -136, -182, 14, 6 }, { -138, -187, 13, 5 }, { -140, -193, 13, 4 }, { 15, -55, 104, 33 }, { 23, -48, 95, 33 }, { 31, -41, 86, 32 }, { 39, -34, 77, 32 }, { 36, -44, 50, 22 }, { 34, -47, 42, 20 }, { 31, -49, 34, 19 }, { 28, -52, 26, 18 }, { 25, -54, 18, 16 }, { 30, -50, 13, 18 }, { 36, -45, 13, 17 }, { 42, -39, 13, 17 }, { 48, -33, 12, 16 }, { 55, -28, 12, 16 }, { 61, -22, 12, 15 }, { 67, -16, 11, 15 }, { 74, -11, 11, 14 }, { 80, -5, 10, 14 }, { 86, 1, 10, 13 }, { 54, -5, 193, 13 }, { 58, -5, 190, 12 }, { 62, -4, 186, 12 }, { 65, -4, 182, 11 }, { 69, -4, 178, 11 }, { 72, -3, 174, 11 }, { 76, -3, 170, 10 }, { 80, -3, 166, 10 }, { 80, -3, 166, 10 }, { 81, 2, 167, 10 }, { 82, 7, 168, 9 }, { 83, 12, 169, 9 }, { 84, 16, 170, 9 }, { 86, 21, 171, 9 }, { 87, 26, 172, 9 }, { 88, 31, 173, 8 }, { -43, 31, 104, 33 }, { -35, 38, 95, 33 }, { -27, 45, 86, 32 }, { -19, 52, 77, 32 }, { -28, 52, 50, 22 }, { -31, 49, 42, 20 }, { -34, 47, 34, 19 }, { -36, 44, 26, 18 }, { -39, 42, 18, 16 }, { -35, 45, 13, 18 }, { -29, 51, 13, 17 }, { -23, 57, 13, 17 }, { -16, 62, 12, 16 }, { -10, 68, 12, 16 }, { -4, 74, 12, 15 }, { 3, 79, 11, 15 }, { 9, 85, 11, 14 }, { 15, 91, 10, 14 }, { 21, 96, 10, 13 }, { 9, 62, 193, 13 }, { 10, 66, 190, 12 }, { 11, 70, 186, 12 }, { 12, 74, 182, 11 }, { 14, 78, 178, 11 }, { 15, 82, 174, 11 }, { 16, 86, 170, 10 }, { 17, 90, 166, 10 }, { 17, 90, 166, 10 }, { 21, 90, 167, 10 }, { 26, 90, 168, 9 }, { 30, 90, 169, 9 }, { 34, 91, 170, 9 }, { 39, 91, 171, 9 }, { 43, 91, 172, 9 }, { 47, 91, 173, 8 }, { 21, 19, 294, 29 }, { 32, 29, 294, 28 }, { 44, 40, 294, 28 }, { 52, 47, 295, 20 }, { 59, 53, 295, 19 }, { 66, 60, 295, 19 }, { 73, 66, 295, 19 }, { 80, 72, 295, 18 }, { 87, 78, 295, 18 }, { 94, 85, 295, 18 }, { 36, 32, 269, 16 }, { 41, 37, 268, 15 }, { 47, 42, 267, 15 }, { 52, 47, 266, 14 }, { 58, 52, 266, 14 }, { 63, 57, 265, 13 }, { 69, 62, 264, 13 }, { 74, 67, 263, 12 }, { 80, 72, 262, 12 }, { 85, 77, 261, 11 }, { 91, 82, 261, 10 }, { 96, 39, 123, 13 }, { 96, 39, 129, 13 }, { 96, 39, 135, 12 }, { 96, 39, 141, 12 }, { 96, 39, 147, 12 }, { 96, 39, 154, 12 }, { 96, 39, 160, 12 }, { 96, 39, 166, 12 }, { 96, 39, 172, 12 }, { 96, 39, 178, 12 }, { 96, 39, 184, 12 }, { 96, 39, 190, 12 }, { 96, 39, 196, 12 }, { 96, 39, 202, 12 }, { 96, 39, 208, 12 }, { 96, 39, 214, 12 }, { 96, 39, 220, 12 }, { 96, 39, 227, 12 }, { 96, 39, 233, 12 }, { 96, 39, 239, 12 } };

// Un volume trop haut et trop decoupe pour le plan des obstacles : l'ombre de chaque boule est posee au sol, selon le soleil ou la lune.
static void Statue(float x, float y) {
	float cast = sqrtf(castX * castX + castY * castY), ux = cast > .01f ? castX / cast : 1, uy = cast > .01f ? castY / cast : 0, longer = sqrtf(1 + cast * cast);
	for (const short* b : statue) {
		float r = b[3], sx = x + b[0] + castX * b[2], sy = y + b[1] + castY * b[2], soft = max(1.2f * cell, 4 + b[2] * .15f), far1 = r * longer + soft;
		for (int cy = max(0, (int)((sy - far1 - gridY) / cell)); cy <= min(kGrid - 1, (int)((sy + far1 - gridY) / cell)); cy++) for (int cx = max(0, (int)((sx - far1 - gridX) / cell)); cx <= min(kGrid - 1, (int)((sx + far1 - gridX) / cell)); cx++) {
			float dx = gridX + (cx + .5f) * cell - sx, dy = gridY + (cy + .5f) * cell - sy, along = (dx * ux + dy * uy) / longer, side = dy * ux - dx * uy;
			float in = (r - sqrtf(along * along + side * side)) / soft + .5f;
			if (in <= 0) continue;
			BYTE& v = shade[cy * kGrid + cx]; v = max(v, (BYTE)(min(1.f, in) * 255));
		}
		if (b[2] - b[3] < 45) Disc(x + b[0], y + b[1], r * .85f, min(120.f, (float)(b[2] + b[3])));      // ce qui touche le sol arrete aussi les lampes
	}
}
      // un corps vu de dessus : rond

static void Blast(const Light& l) {      // une explosion est faite de sept dessins : une seule lumiere
	for (Light& b : sparks) if (b.r > 300 && fabsf(b.x - l.x) < 130 && fabsf(b.y - l.y) < 200 && fabsf(b.c[1] - l.c[1]) < .05f) {
		if (l.k > b.k) { float r = max(l.r, b.r); b = l; b.r = r; }
		return;
	}
	sparks.push_back(l);
}

// Une arme a energie n'a pas un eclair de poudre : il prend la couleur de son tir.
static const float* FlashColor(fo::GameObject* o) {
	static const float powder[3] = { 1, .72f, .38f }, laser[3] = { 1, .14f, .09f }, plasma[3] = { .32f, 1, .2f }, volt[3] = { .7f, .5f, 1 };
	fo::GameObject* gun = o == (fo::GameObject*)fo::var::getInt(FO_VAR_obj_dude) && !fo::var::getInt(FO_VAR_itemCurrentItem) ? fo::func::inven_left_hand(o) : fo::func::inven_right_hand(o);
	fo::Proto* p = nullptr;
	if (!gun || fo::func::proto_ptr(gun->protoId, &p) == -1 || !p || p->item.type != fo::ItemType::item_type_weapon) return powder;
	long kind = p->item.weapon.damageType;
	return kind == fo::DamageType::DMG_laser ? laser : kind == fo::DamageType::DMG_plasma ? plasma : kind == fo::DamageType::DMG_electrical ? volt : powder;
}

static void Sparks() {
	static const float dir[6][2] = { { 16, -12 }, { 32, 0 }, { 16, 12 }, { -16, 12 }, { -32, 0 }, { -16, -12 } };   // a l'ecran
	sparks.clear(); sparkKinds = 0; sparkWay = -1;
	static Light ember; static DWORD emberAt = 0; static long emberMap = -1;
	DWORD now = GetTickCount(); long map = fo::var::getInt(FO_VAR_map_number) * 4 + fo::var::getInt(FO_VAR_map_elevation);
	long ox, oy, elev = fo::var::getInt(FO_VAR_map_elevation);
	Origin(ox, oy);
	fo::ObjectTable** table = (fo::ObjectTable**)FO_VAR_objectTable;
	for (long t = 0; t < 40000; t++) for (fo::ObjectTable* n = table[t]; n; n = n->nextObject) {
		fo::GameObject* o = n->object;
		if (o->elevation != elev || (o->flags & 1)) continue;
		long type = (o->artFid >> 24) & 0xF;
		if (type != fo::ObjType::OBJ_TYPE_MISC && !Fires(o->artFid)) continue;
		const Shape* s = ShapeOf(o);
		if (type == fo::ObjType::OBJ_TYPE_MISC && (s->role < rLaser || s->role >= rCamp)) continue;
		long tx, ty; fo::func::tile_coord(t, &tx, &ty);
		float x = (float)(tx + 16 - ox + o->x), y = (float)(ty + 8 - oy + o->y);
		if (x + ox < -400 || y + oy < -400 || x + ox > mapW + 400 || y + oy > mapH + 400) continue;
		fo::BoundRect r; fo::func::obj_bound(o, &r);
		float left = (float)(r.x - ox), top = (float)(r.y - oy);
		if (type == fo::ObjType::OBJ_TYPE_CRITTER) {
			if (!s->hot) continue;
			long anim = (o->artFid >> 16) & 0xFF;
			float hx = left + s->hotX, hy = top + s->hotY, k = min(1.f, .45f + s->hot / 160.f);
			if (anim < 45) {                 // il brule, ou la foudre le traverse
				bool volt = anim == 27;
				sparkKinds |= volt ? 1 << 8 : 1 << 9;
				sparks.push_back({ x, y / kS + 4, 34, 340, { volt ? .7f : 1, volt ? .5f : .46f, volt ? 1 : .15f }, 9 * k, 0 });
				continue;
			}
			sparkKinds |= 1 << (anim - 45); if (slot > 0) { const Gun* q = GunOf(o->artFid); long top2 = 0; for (long v2 : q->flash) top2 = max(top2, v2); if (o->frm < (long)q->flash.size() && q->flash[o->frm] * 10 >= top2 * 9) sparkWay = o->rotation % 6; }
			const Gun* gun = anim == 47 || !aimed ? nullptr : GunOf(o->artFid);
			if (gun && gun->ok) {
				static const float way[6][2] = { { .5f, -.866f }, { 1, 0 }, { .5f, .866f }, { -.5f, .866f }, { -1, 0 }, { -.5f, -.866f } };      // au sol
				const float *u = way[o->rotation % 6], *c = FlashColor(o); float far2 = gun->reach + 3;
				sparks.push_back({ left - s->footX + far2 * u[0] - gun->side * u[1], (top - s->footY) / kS + far2 * u[1] + gun->side * u[0], min(95.f, max(14.f, gun->z)), 330, { c[0], c[1], c[2] }, 24 * k, 0 });
				continue;
			}
			const float* v = dir[o->rotation % 6];
			float a = min(8.f, max(.2f, (hx - x) / v[0])), gy = y + v[1] * a;    // on avance dans la direction du tir jusqu'au bout du canon
			float z = min(80.f, max(14.f, (gy - hy) / kC));
			sparks.push_back({ hx, gy / kS + 3, z, anim == 47 ? 420.f : 330.f, { 1, anim == 47 ? .5f : .72f, anim == 47 ? .18f : .38f }, 24 * k, 0 });
			continue;
		}
		float cx = left + s->w / 2.f, cz = min(80.f, max(5.f, (y - top - s->h / 2.f) / kC));
		if (s->role == rBlast || s->role == rGreenBlast) {
			if (s->hot < 6) continue;           // il ne reste que la fumee
			bool green = s->role == rGreenBlast;
			sparkKinds |= green ? 1 << 7 : 1 << 6;
			float q = min(1.f, sqrtf(s->hot / 700.f));
			Blast({ cx, y / kS + 4, max(26.f, cz), 320 + 300 * q, { green ? .38f : 1, green ? 1 : .6f, green ? .3f : .24f }, 8 + 26 * q, 0 });
			continue;
		}
		sparkKinds |= s->role == rLaser ? 1 << 3 : s->role == rPlasma ? 1 << 4 : 1 << 5;
		static const Light look[5] = {
			{ 0, 0, 0, 440, { 1, .14f, .09f }, 26, 0 }, { 0, 0, 0, 440, { .32f, 1, .2f }, 20, 0 }, { 0, 0, 0, 340, { 1, .62f, .3f }, 9, 0 },
			{ 0, 0, 0, 380, { .75f, .5f, 1 }, 16, 0 }, { 0, 0, 0, 340, { 1, .5f, .18f }, 9, 0 } };
		Light l = look[s->role - rLaser]; l.x = cx; l.y = y / kS + 3; l.z = cz;
		sparks.push_back(l);
		if (s->role == rLaser || s->role == rPlasma || s->role == rVolt) { ember = l; emberAt = now; emberMap = map; }
	}
	float fade = 1 - (now - emberAt) / 300.f;          // l'impact d'un tir a energie s'eteint doucement
	if (emberAt && emberAt != now && fade > 0 && emberMap == map) { sparks.push_back(ember); sparks.back().k *= fade * fade; }
}

static bool LowWall(fo::GameObject* o, const Lean& a) {      // un comptoir, un muret : on en voit surtout le dessus
	const Shape* s = ShapeOf(o);
	long c = s->w / 2;
	return s->w > 4 && s->top[c] >= 0 && a.line + a.slope * c - s->top[c] < 80;
}

static float GlowOf(fo::GameObject* o) {     // .4 : tout le dessin brille ; .33 : le jet d'un lance-flammes ; .25 : seulement l'eclair ; .1 : une torche, trop pres de sa propre flamme
	long type = (o->artFid >> 24) & 0xF;
	if (type != fo::ObjType::OBJ_TYPE_MISC && type != fo::ObjType::OBJ_TYPE_SCENERY && !Fires(o->artFid)) return 0;
	const Shape* s = ShapeOf(o);
	if (s->role == rTorch) return .1f;
	if (s->statue) return .02f;            // il ne se fait pas d'ombre a lui-meme : son dessin la montre deja
	return type == fo::ObjType::OBJ_TYPE_CRITTER ? (!s->hot ? 0 : ((o->artFid >> 16) & 0xFF) == 47 ? .33f : .25f) : s->role >= rLaser && s->role < rCamp ? .4f : 0;
}

static void Survey() {   // tout ce qui entoure l'ecran, vu de dessus
	long ox, oy, elev = fo::var::getInt(FO_VAR_map_elevation);
	Origin(ox, oy);
	cell = max(4.f, max((mapW + 700) / (float)kGrid, (mapH / kS + 600) / kGrid));
	float mx = mapW / 2.f - ox, my = (mapH / 2.f - oy) / kS, half = kGrid * cell / 2;
	gridX = floorf((mx - half) / cell) * cell; gridY = floorf((my - half) / cell) * cell;     // cale sur la grille : les ombres ne fremissent pas quand on defile
	std::fill(grid.begin(), grid.end(), 0);
	std::fill(shade.begin(), shade.end(), 0);
	lights.clear();
	fires.clear();
	long rocks = 0, vault = 0, walls = 0;
	// les toits, meme ceux que le jeu ouvre au-dessus du joueur
	DWORD* sq = ((DWORD**)0x631E40)[elev];
	if (sq) for (long i = 0; i < 10000; i++) {
		long id = (sq[i] >> 16) & 0xFFF;
		if (id == 1 || id == 0) continue;
		long x, y; fo::func::square_coord(i, &x, &y);
		float wx = (float)(x - ox), wy = (float)(y - oy);
		if (fabsf(wx - mx) > half || fabsf(wy / kS - my) > half) continue;
		for (int u = 0; u < 22; u++) for (int v = 0; v < 25; v++) {
			float px = wx + u * 2.18f + v * 1.28f, py = wy + 12 - u * .545f + v * .96f;
			int cx = (int)((px - gridX) / cell), cy = (int)((py / kS - gridY) / cell);
			if (cx >= 0 && cy >= 0 && cx < kGrid && cy < kGrid) grid[cy * kGrid + cx] |= 0xFF00;
		}
	}
	fo::GameObject* dude = (fo::GameObject*)fo::var::getInt(FO_VAR_obj_dude);
	fo::ObjectTable** table = (fo::ObjectTable**)FO_VAR_objectTable;
	for (long t = 0; t < 40000; t++) {
		fo::ObjectTable* n = table[t];
		if (!n) continue;
		long tx, ty; fo::func::tile_coord(t, &tx, &ty);
		float bx = (float)(tx + 16 - ox), by = (float)(ty + 8 - oy);
		if (fabsf(bx - mx) > half || fabsf(by / kS - my) > half) continue;
		for (; n; n = n->nextObject) {
			fo::GameObject* o = n->object;
			if (o->elevation != elev || (o->flags & 1)) continue;
			const Shape* s = ShapeOf(o);
			long type = (o->artFid >> 24) & 0xF;
			float x = bx + o->x, y = by + o->y;
			bool shines = (o->flags & 0x20) && o->lightDistance > 0 && o->lightIntensity > 0;
			fo::BoundRect r; fo::func::obj_bound(o, &r);
			float left = (float)(r.x - ox), top = (float)(r.y - oy);
			if (s->role == rLamp && s->w > 8) {                    // le bout du bras, a gauche ou a droite du poteau
				bool atLeft = x - left > s->w * .5f; int c = atLeft ? 5 : s->w - 6;
				float hx = left + c, hy = top + max(0, (int)s->top[c]) + 5, gy = y - .25f * (hx - x);
				lights.push_back({ hx + (atLeft ? 4 : -4), gy / kS, (gy - hy) / kC, 560, { 1, .64f, .33f }, 34, 1 });
			} else if (s->role == rNeon) lights.push_back({ left + s->w / 2.f - 10, (y + 8) / kS + 10, 62, 380, { 1, .17f, .07f }, 9, 0 });
			else if (s->role == rFloorLamp) lights.push_back({ left + s->hotX, y / kS + 6, max(30.f, (y + 6 * kS - top - s->hotY) / kC), 520, { 1, .72f, .44f }, 15, 0 });
			else if (s->role == rWallLamp) lights.push_back({ left + s->hotX, y / kS + 14, max(20.f, (y + 14 * kS - top - s->hotY) / kC), 380, { 1, .78f, .52f }, 9, 0 });
			else if (s->role == rRedLight) lights.push_back({ left + s->hotX, y / kS + 12, max(10.f, (y + 12 * kS - top - s->hotY) / kC), 200, { 1, .12f, .08f }, 4, 0 });
			else if (s->role == rTorch) {                           // la flamme sort des braises, un peu devant le mur
				float fx = left + s->hotX, fy = y / kS + 10, z = (y + 10 * kS - top - s->hotY) / kC;
				lights.push_back({ fx, fy, z + 9, 330, { 1, .46f, .15f }, 4, 0 });
				fires.push_back({ fx, fy, z, .6f, false });
			} else if (s->role >= rCamp) {                            // un feu eclaire, meme si le jeu ne lui donne pas de lumiere
				float z = s->role == rCamp ? 5.f : s->role == rBarrel ? 38.f : max(12.f, (y - top) / kC - 10), size = s->role == rCamp ? 1.f : .75f;
				float fx = left + s->w / 2.f, fy = y / kS + 4;
				lights.push_back({ fx, fy, z + 16, 430, { 1, .46f, .15f }, 11, 0 });
				fires.push_back({ fx, fy, z, size, false });
			} else if (o->protoId == 205 || (o == dude && o->lightDistance > 4)) {      // fusee eclairante : posee, ou tenue par le joueur
				bool held = o == dude;
				lights.push_back({ x + (held ? 10 : 0), y / kS + 6, held ? 48.f : 30.f, 60 + 56.f * min(8L, max(5L, o->lightDistance)), { 1, .3001f, .22f }, 13, 0 });
				fires.push_back({ x + (held ? 10 : 0), y / kS + 6, held ? 42.f : 3.f, .5f, true });
			} else if (shines && o != dude && type != fo::ObjType::OBJ_TYPE_MISC) {
				float k = o->lightIntensity / 65536.f, reach = 60 + 48.f * min(8L, o->lightDistance);
				lights.push_back({ x, y / kS + 4, s->role == rBlock ? 84.f : 40.f, reach, { 1, .72f, .45f }, 7 * k, .3f });      // .3 : pas de halo, on n'en verrait pas la lampe
			}
			if ((o->flags & 8) || s->role == rLamp || s->role == rNeon || s->role == rFloorLamp || s->role == rThin || s->role == rBlock || s->role >= rWallLamp) continue;
			if (type == fo::ObjType::OBJ_TYPE_WALL && (o->flags & 0x20000000)) continue;   // grillages
			if (type == fo::ObjType::OBJ_TYPE_WALL) { walls++; rocks += s->rock == 1; vault += s->rock == 2; }
			if (s->statue) { Statue(x, y / kS); continue; }
			if (type != fo::ObjType::OBJ_TYPE_WALL && type != fo::ObjType::OBJ_TYPE_CRITTER && !s->tree && !s->front.empty()) {
				if (y - (top + s->lowest) > 14) continue;      // accroche a un mur : pas d'ombre au sol
				float high = min(120.f, s->tall / kC);
				float last = -1e9f;
				if (high > 3) for (long c = 0; c < s->w; c++) if (s->top[c] >= 0 && s->front[c] >= 0) {
					float y1 = (top + s->front[c]) / kS, y0 = min(y1 - 3, (top + s->top[c] + s->tall) / kS);   // de l'avant a l'arriere
					float from = last > -1e8f ? min(y0, last) : y0, to = last > -1e8f ? max(y1, min(last, y1 + 40)) : y1; last = y1;      // un bord en biais saute des cases : sans ce lien, la lumiere passe entre, et l'ombre est striee
					for (float v = from; v < to + cell; v += cell) Put(left + c, min(v, to), high, 0);
				}
				continue;
			}
			if (s->tree) {          // chaque branche tombe a sa place ; seul le tronc arrete les lampes
				for (const auto& q : s->leaves) {
					float z = (y + 3 - (top + q.second)) / kC;
					if (z < 0) z = 0;
					int cx = (int)((left + q.first + castX * z - gridX) / cell), cy = (int)(((y + 3) / kS + castY * z - gridY) / cell);
					if (cx < 0 || cy < 0 || cx >= kGrid || cy >= kGrid) continue;
					BYTE& b = shade[cy * kGrid + cx]; b = max(b, (BYTE)min(204, b + 80));
				}
				if (y - top > 50) Put(x, y / kS, 60, 0);
				continue;
			}
			if (type == fo::ObjType::OBJ_TYPE_CRITTER) {       // les epaules puis la tete, sans le bras tendu ni l'arme, qui faisaient une plaque
				long mid = (long)(x - left), high = LONG_MAX;
				for (long c = max(0L, mid - 7); c <= min(s->w - 1, mid + 7); c++) if (s->top[c] >= 0) high = min(high, (long)s->top[c]);
				if (high == LONG_MAX) continue;
				float h = min(120.f, (y + 3 - (top + high)) / kC), radius = min(17.f, max(6.f, h * .145f));
				if (h < 4) continue;
				long anim = (o->artFid >> 16) & 0xFF;
				if (anim < 2 && s->w > h * 1.2f) {              // une bete : longue et basse, tournee comme elle marche
					static const float way[6][2] = { { .5f, -.866f }, { 1, 0 }, { .5f, .866f }, { -.5f, .866f }, { -1, 0 }, { -.5f, -.866f } };
					const float* v = way[o->rotation % 6]; float half = s->w * .24f;
					for (int i = -1; i < 2; i++) Disc(x + v[0] * half * i, y / kS + v[1] * half * i, max(radius, s->w * .15f), h * .85f);
					continue;
				}
				Disc(x, y / kS, radius, h * .84f);
				Disc(x, y / kS, radius * .55f, h);
				continue;
			}
			float slope = 0, line = y + 3; int th = 1;
			if (type == fo::ObjType::OBJ_TYPE_WALL) { slope = s->lean.slope; line = s->lean.line + top - slope * left; }
			else th = min(6, max(1, (int)(s->w * .1f)));
			for (long c = 0; c < s->w; c++) if (s->top[c] >= 0) {
				float wx = left + c, fy = line + slope * wx, h = (fy - (top + s->top[c])) / kC;
				if (h > 3) Put(wx, fy / kS, min(h, 120.f), th);
			}
		}
	}
	under = walls <= 20 ? 0 : vault * 4 > walls ? 2 : rocks * 2 > walls ? 1 : 0;
}

// ---- carte graphique (voir under, plus haut)
template <class T> static void Free(T*& p) { if (p) { p->Release(); p = nullptr; } }
struct Target { IDirect3DTexture9* t; IDirect3DSurface9* s; long w, h; };
static Target tPos, tNrm, tHdr, tDof, tTalk, tBloom[6];
static IDirect3DTexture9 *xIds, *xObj, *xGrid;
static IDirect3DVertexShader9 *vsQuad, *vsFlame;
static IDirect3DPixelShader9* psFlame;
static IDirect3DPixelShader9 *psDecode, *psBase, *psLamp, *psDown, *psUp, *psBlur, *psFinal, *psTalk;
static IDirect3DStateBlock9* saved;
static long builtW = 0, builtH = 0, builtZ = 0;
static long zoom = 1;                // pixels de l'ecran pour un pixel du jeu
static bool broken = false;

void HD2D::Lost() {
	for (Target* t : { &tPos, &tNrm, &tHdr, &tDof, &tTalk, &tBloom[0], &tBloom[1], &tBloom[2], &tBloom[3], &tBloom[4], &tBloom[5] }) { Free(t->s); Free(t->t); }
	Free(xIds); Free(xObj); Free(xGrid); Free(saved);
	builtW = builtH = 0;
}

static bool Make(IDirect3DDevice9* d, Target& t, long w, long h, D3DFORMAT f) {
	t.w = max(1L, w); t.h = max(1L, h);
	return SUCCEEDED(d->CreateTexture(t.w, t.h, 1, D3DUSAGE_RENDERTARGET, f, D3DPOOL_DEFAULT, &t.t, 0)) && SUCCEEDED(t.t->GetSurfaceLevel(0, &t.s));
}

static bool Build(IDirect3DDevice9* d) {
	if (broken) return false;
	if (builtW == mapW && builtH == mapH && builtZ == zoom) return true;
	HD2D::Lost();
	bool ok = Make(d, tPos, mapW * zoom, mapH * zoom, D3DFMT_A32B32G32R32F) && Make(d, tNrm, mapW * zoom, mapH * zoom, D3DFMT_A32B32G32R32F)
	       && Make(d, tHdr, mapW * zoom, mapH * zoom, D3DFMT_A16B16G16R16F) && Make(d, tDof, mapW * zoom, mapH * zoom, D3DFMT_A16B16G16R16F) && Make(d, tTalk, 388 * zoom, 200 * zoom, D3DFMT_X8R8G8B8);
	for (int i = 0; i < 6; i++) ok = ok && Make(d, tBloom[i], mapW >> (i + 1), mapH >> (i + 1), D3DFMT_A16B16G16R16F);
	ok = ok && SUCCEEDED(d->CreateTexture(mapW, mapH, 1, D3DUSAGE_DYNAMIC, D3DFMT_A8R8G8B8, D3DPOOL_DEFAULT, &xIds, 0))
	   && SUCCEEDED(d->CreateTexture(kMax, 1, 1, D3DUSAGE_DYNAMIC, D3DFMT_A32B32G32R32F, D3DPOOL_DEFAULT, &xObj, 0))
	   && SUCCEEDED(d->CreateTexture(kGrid, kGrid, 1, D3DUSAGE_DYNAMIC, D3DFMT_A8R8G8B8, D3DPOOL_DEFAULT, &xGrid, 0))
	   && SUCCEEDED(d->CreateStateBlock(D3DSBT_ALL, &saved));
	if (ok && !vsQuad) ok = SUCCEEDED(d->CreateVertexShader((DWORD*)hd2d_vsf, &vsFlame)) && SUCCEEDED(d->CreatePixelShader((DWORD*)hd2d_flame, &psFlame)) && SUCCEEDED(d->CreateVertexShader((DWORD*)hd2d_vs, &vsQuad)) && SUCCEEDED(d->CreatePixelShader((DWORD*)hd2d_decode, &psDecode))
	   && SUCCEEDED(d->CreatePixelShader((DWORD*)hd2d_base, &psBase)) && SUCCEEDED(d->CreatePixelShader((DWORD*)hd2d_lamp, &psLamp))
	   && SUCCEEDED(d->CreatePixelShader((DWORD*)hd2d_down, &psDown)) && SUCCEEDED(d->CreatePixelShader((DWORD*)hd2d_up, &psUp))
	   && SUCCEEDED(d->CreatePixelShader((DWORD*)hd2d_blur, &psBlur)) && SUCCEEDED(d->CreatePixelShader((DWORD*)hd2d_final, &psFinal)) && SUCCEEDED(d->CreatePixelShader((DWORD*)hd2d_talk, &psTalk));
	if (!ok) { dlog("\nHD2D: la carte graphique refuse une texture ou un shader.", DL_MAIN); HD2D::Lost(); broken = true; return false; }
	builtW = mapW; builtH = mapH; builtZ = zoom;
	return true;
}

static void Quad(IDirect3DDevice9* d, IDirect3DPixelShader9* ps, long w, long h) {
	struct V { float x, y, z, u, v; };
	float hx = 1.f / w, hy = 1.f / h;     // DirectX 9 : demi-pixel de decalage
	V q[4] = { { -1 - hx, 1 + hy, .5f, 0, 0 }, { 1 - hx, 1 + hy, .5f, 1, 0 }, { -1 - hx, -1 + hy, .5f, 0, 1 }, { 1 - hx, -1 + hy, .5f, 1, 1 } };
	float res[4] = { hx, hy, (float)w, (float)h };
	d->SetPixelShader(ps);
	d->SetPixelShaderConstantF(0, res, 1);
	d->DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, q, sizeof(V));
}

static void Const(IDirect3DDevice9* d, int i, float x, float y = 0, float z = 0, float w = 0) { float v[4] = { x, y, z, w }; d->SetPixelShaderConstantF(i, v, 1); }

struct Hour { float sun[3], sc[3], sky[3], gnd[3], lamp, haze, ex, bloom, tint[3], lift[3], sat, glow; };
static const Hour hours[3] = {   // nuit, crepuscule, jour
	{ { .5f, -.42f, .75f }, { .5f, .74f, 1.35f }, { .17f, .24f, .46f }, { .09f, .115f, .21f }, 1, .34f, 1.25f, .12f, { 1, 1, 1.04f }, { .002f, .006f, .018f }, 1.12f, 5 },
	{ { -.72f, .5f, .36f }, { 3.6f, 1.5f, .55f }, { .34f, .3f, .5f }, { .24f, .15f, .13f }, .6f, .3f, 1.05f, .09f, { 1.05f, .97f, .95f }, { .012f, .004f, .016f }, 1.15f, 2.5f },
	{ { -.55f, .52f, .66f }, { 3.1f, 2.7f, 2.1f }, { .74f, .8f, .92f }, { .56f, .47f, .38f }, 0, 0, .92f, .05f, { 1.03f, 1, .95f }, { .012f, .01f, .006f }, 1.12f, .6f } };

// Les flammes et leurs braises, en taches de lumiere qui montent.
static void Flames(IDirect3DDevice9* d, float t, float ox, float oy, float power) {
	struct V { float x, y, z, u, v, r, g, b, depth; };
	static std::vector<V> v;
	v.clear();
	auto spot = [&](float x, float y, float z, float size, float r, float g, float b) {
		float sx = x + ox, sy = y * kS - z * kC + oy;
		if (sx < -40 || sy < -40 || sx > mapW + 40 || sy > mapH + 40) return;
		V q[4]; for (int i = 0; i < 4; i++) { float u = i & 1 ? 1.f : -1.f, w = i & 2 ? 1.f : -1.f; q[i] = { (sx + u * size) * 2 / mapW - 1, 1 - (sy + w * size) * 2 / mapH, .5f, u, w, r, g, b, y }; }
		v.push_back(q[0]); v.push_back(q[1]); v.push_back(q[2]); v.push_back(q[2]); v.push_back(q[1]); v.push_back(q[3]);
	};
	for (const Fire& f : fires) {
		if (f.flare) {            // un coeur blanc, une gerbe d'etincelles rouges
			spot(f.x, f.y, f.z + 2, 5 + sinf(t * 31), 5 * power, 2.4f * power, 2 * power);
			for (int i = 0; i < 16; i++) {
				float a = fmodf(t * (1.7f + i % 4 * .3f) + i * .37f, 1.f), an = i * 2.4f + floorf(t * 1.7f + i * .37f);
				spot(f.x + cosf(an) * 22 * a, f.y + 2, f.z + 3 + 34 * a - 42 * a * a, 1.3f, 4 * (1 - a) * power, 1.1f * (1 - a) * power, .5f * (1 - a) * power);
			}
			continue;
		}
		for (int i = 0; i < 26; i++) {
			float a = fmodf(t * (1.1f + i % 5 * .13f) + i * .317f + f.x * .01f, 1.f), q = 1 - a;
			spot(f.x + sinf(i * 7.1f + t * 3) * 7 * q * f.size, f.y, f.z + a * 32 * f.size, (6 * q + 1.5f) * f.size, .95f * q * power, .36f * q * q * power, .07f * q * q * power);
		}
		for (int i = 0; i < 7; i++) {
			float a = fmodf(t * .33f + i * .143f + f.y * .01f, 1.f);
			spot(f.x + sinf(i * 5 + t * 1.7f + a * 5) * 17 * a, f.y, f.z + 14 + a * 95, 1.4f, 2.6f * (1 - a) * power, .95f * (1 - a) * power, .2f * (1 - a) * power);
		}
	}
	if (v.empty()) return;
	d->SetVertexShader(vsFlame); d->SetPixelShader(psFlame);
	d->SetFVF(D3DFVF_XYZ | D3DFVF_TEX2 | D3DFVF_TEXCOORDSIZE2(0) | D3DFVF_TEXCOORDSIZE4(1));
	d->DrawPrimitiveUP(D3DPT_TRIANGLELIST, v.size() / 3, v.data(), sizeof(V));
	d->SetVertexShader(vsQuad); d->SetFVF(D3DFVF_XYZ | D3DFVF_TEX1);
}

// Ce qui est net : la profondeur ou se tient le joueur ; le milieu de l'ecran s'il n'est pas dans la vue. On y glisse doucement.
static float Focus(long ox, long oy, DWORD now) {
	static float at = 0; static DWORD last = 0; static long map = -1;
	float want = (mapH * .5f - oy) / kS;
	fo::GameObject* o = (fo::GameObject*)fo::var::getInt(FO_VAR_obj_dude);
	if (o && o->tile >= 0) {
		long x, y; fo::func::tile_coord(o->tile, &x, &y); x += 16 + o->x; y += 8 + o->y;
		if (x > 0 && y > 0 && x < mapW && y < mapH + 40) want = (float)(y - oy) / kS;
	}
	long m = fo::var::getInt(FO_VAR_map_number) * 4 + fo::var::getInt(FO_VAR_map_elevation);
	if (m != map || now - last > 1000) at = want;
	else at += (want - at) * (1 - expf(-(float)(now - last) / 350.f));
	map = m; last = now;
	return at;
}

static DWORD lastSurvey = 0;
static float blurSize = .002f;

// Ce que les fenetres du jeu cachent de la carte (dialogue, inventaire, barre...), dans leur ordre.
static std::vector<BYTE> covered;
static void Cover(fo::Window* map) {
	covered.assign(mapW * mapH, 0);
	fo::Window** all = (fo::Window**)FO_VAR_window;
	bool above = false;
	for (long i = 0, n = fo::var::getInt(FO_VAR_num_windows); i < n && i < 50; i++) {
		fo::Window* p = all[i];
		if (p == map) { above = true; continue; }
		if (!above || !p || (p->flags & fo::WinFlags::Hidden)) continue;
		bool glass = (p->flags & fo::WinFlags::Transparent) != 0;
		if (glass && !p->surface) continue;
		for (long y = max(0L, p->rect.y - map->rect.y); y < min(mapH, p->rect.y - map->rect.y + p->height); y++)
			for (long x = max(0L, p->rect.x - map->rect.x); x < min(mapW, p->rect.x - map->rect.x + p->width); x++)
				if (!glass || p->surface[(y + map->rect.y - p->rect.y) * p->width + x + map->rect.x - p->rect.x]) covered[y * mapW + x] = 1;
	}
}

// Le curseur est dessine sur l'ecran lui-meme, pas dans la fenetre de la carte. x, y a l'ecran ; i : la couleur qu'on y voit.
struct Arrow {
	const BYTE* shape; long x, y, w, h, pitch; BYTE none;
	Arrow() : shape(*(BYTE**)0x51E298), x(*(long*)FO_VAR_mouse_x_), y(*(long*)FO_VAR_mouse_y_), w(*(long*)0x6AC7C4), h(*(long*)0x6AC798), pitch(*(long*)0x6AC7C0), none(*(BYTE*)0x6AC7E0) {}
	bool At(long px, long py, BYTE i) const {
		px -= x; py -= y;
		return shape && px >= 0 && py >= 0 && px < w && py < h && shape[py * pitch + px] == i && i != none;
	}
};

// Le petit ecran des dialogues recopie un morceau de la carte : retrouver lequel. talkX < 0 : pas de dialogue, ou une vraie tete parlante.
static long talkX = -1, talkY = 0; static RECT talkAt;
static void FindTalk(const BYTE* scr, long pitch, long sw, long sh) {
	static DWORD tried = 0;
	static bool was = false;
	long id = fo::var::getInt(FO_VAR_dialogueBackWindow);
	fo::Window* w = (id > 0 && fo::var::getInt(FO_VAR_dialogue_state)) ? fo::func::GNW_find(id) : nullptr;
	if (!w || w->width < 520 || w->height < 220) { talkX = -1; was = false; return; }
	talkAt.left = w->rect.x + 126; talkAt.top = w->rect.y + 14; talkAt.right = talkAt.left + 388; talkAt.bottom = talkAt.top + 200;
	if (talkAt.left < 0 || talkAt.top < 0 || talkAt.right > sw || talkAt.bottom > sh) { talkX = -1; return; }
	auto fits = [&](long ox, long oy) {
		int bad = 0;
		for (int i = 0; i < 40; i++) {
			long x = 70 + (i * 37) % 230, y = 50 + (i * 53) % 90;
			if (scr[(talkAt.top + y) * pitch + talkAt.left + x] != clean[(oy + y) * mapW + ox + x] && ++bad > 12) return false;
		}
		return true;
	};
	if (talkX >= 0 && fits(talkX, talkY)) return;
	if (was && GetTickCount() - tried < 250) return;
	was = true; tried = GetTickCount(); talkX = -1;
	for (long y = 0; y + 200 <= mapH; y++) for (long x = 0; x + 388 <= mapW; x++) if (fits(x, y)) { talkX = x; talkY = y; return; }
}

static size_t geste;
static int least = 100, poor = 0;      // essai : part de la carte reconnue a chaque image
static bool Draw(IDirect3DDevice9* d, IDirect3DSurface9* screen, IDirect3DTexture9* index, IDirect3DTexture9* pal, DWORD sw, DWORD sh) {
	if (!Ready() || !Build(d)) return true;
	fo::Window* win = MapWindow();
	DWORD now = GetTickCount();
	long ox, oy; Origin(ox, oy);
	static long sx0 = LONG_MIN, sy0 = 0;
	if (!reading) {
		if (now - lastSurvey > 90 || ox != sx0 || oy != sy0) { Survey(); lastSurvey = now; sx0 = ox; sy0 = oy; }
		Sparks();
	}
	D3DLOCKED_RECT k, li;
	// numeros, couleurs, et ce qui appartient vraiment a la carte
	if (FAILED(index->LockRect(0, &li, 0, D3DLOCK_READONLY))) return true;
	Cover(win);
	FindTalk((const BYTE*)li.pBits, li.Pitch, sw, sh);
	long known = 0, open = 0;
	const Arrow arrow;
	if (SUCCEEDED(xIds->LockRect(0, &k, 0, D3DLOCK_DISCARD))) {
		for (long y = 0; y < mapH; y++) {
			DWORD* o = (DWORD*)((BYTE*)k.pBits + y * k.Pitch);
			long yy = y + win->rect.y; const BYTE* s = (yy >= 0 && yy < (long)sh) ? (BYTE*)li.pBits + yy * li.Pitch + win->rect.x : nullptr;
			const BYTE *c = &clean[y * mapW], *m = win->surface + y * mapW, *v = &covered[y * mapW]; const WORD* n = &ids[y * mapW];
			for (long x = 0; x < mapW; x++) {
				// L'ecran a parfois une image de retard sur la carte (un tir, un pas, un objet qui change) : s n'est pas encore m.
				// On eclaire alors la carte neuve ; laisser ces pixels bruts faisait clignoter une silhouette grise.
				bool ours = s && !v[x] && x + win->rect.x < (long)sw && (s[x] == c[x] || (catchUp && c[x] == m[x] && !arrow.At(x + win->rect.x, yy, s[x])));
				known += ours; open += s && !v[x];
				o[x] = (ours ? 0xFF000000 : 0) | ((DWORD)n[x] >> 8 << 16) | ((n[x] & 255) << 8) | c[x];
			}
		}
		xIds->UnlockRect(0);
	}
	index->UnlockRect(0);
	if (slot > 0) { static DWORD first = 0; darkFrame = start && GetTickCount() - start > 6000 && known < open * .85f;
		if (darkFrame) { if (!first) first = GetTickCount(); darkN++; } else if (first) { dlog_f("\nHD2D: lumiere perdue pendant %d ms, %d images en tout, combat %d", DL_MAIN, GetTickCount() - first, darkN, fo::var::getInt(FO_VAR_combat_state)); first = 0; } }
	static DWORD torn = 0;                 // un quart de la carte ne correspond pas : le jeu est au milieu de son dessin
	if (open - known > open / 4 && keep) { if (!torn) torn = now; if (now - torn < 100) return false; } else torn = 0;
	if (slot > 0) { static int usual = 0; int p = (int)(known * 100 / max(1L, mapW * mapH)); if (geste) { least = min(least, p); poor += p < usual * 9 / 10; } else usual = p; }
	if (SUCCEEDED(xObj->LockRect(0, &k, 0, D3DLOCK_DISCARD))) {
		float* f = (float*)k.pBits;
		for (int i = 0; i < count; i++, f += 4) { f[0] = things[i].slope; f[1] = things[i].line; f[2] = (float)things[i].kind; f[3] = things[i].glow; }
		((float*)k.pBits)[2] = kFloor; ((float*)k.pBits)[6] = kRoof;
		xObj->UnlockRect(0);
	}
	if (SUCCEEDED(xGrid->LockRect(0, &k, 0, D3DLOCK_DISCARD))) {
		for (int y = 0; y < kGrid; y++) { DWORD* o = (DWORD*)((BYTE*)k.pBits + y * k.Pitch); for (int x = 0; x < kGrid; x++) { DWORD g = grid[y * kGrid + x]; o[x] = 0xFF000000 | ((g & 255) << 16) | (g & 0xFF00) | shade[y * kGrid + x]; } }
		xGrid->UnlockRect(0);
	}
	// l'heure : la lumiere que le jeu a choisie
	float lv = forced >= 0 ? forced / 100.f : (fo::var::getInt(FO_VAR_ambient_light) - 16384) / 49152.f;
	lv = min(1.f, max(0.f, (lv - .3f) / .6f)) * 2;
	Hour e; const float *p = (const float*)&hours[(int)min(1.f, floorf(lv))], *q = p + sizeof(Hour) / 4; float w = lv - min(1.f, floorf(lv));
	for (int i = 0; i < sizeof(Hour) / 4; i++) ((float*)&e)[i] = p[i] + (q[i] - p[i]) * w;
	if (under == 2) {     // un abri : des plafonniers blancs, un peu verts, et des ombres courtes
		const float d2[3] = { -.22f, .3f, .93f }, c2[3] = { .95f, 1.f, .97f }, s[3] = { .68f, .74f, .75f }, g[3] = { .4f, .43f, .44f };
		for (int i = 0; i < 3; i++) { e.sun[i] = d2[i]; e.sc[i] = c2[i]; e.sky[i] = s[i]; e.gnd[i] = g[i]; e.tint[i] = 1; e.lift[i] = .005f; }
		e.lamp = .6f; e.haze = .15f; e.ex = 1; e.bloom = .09f; e.sat = 1.08f; e.glow = 3;
	} else if (under) {          // une grotte : peu de lumiere d'ambiance, ce sont les feux qui eclairent
		const float s[3] = { .5f, .47f, .44f }, g[3] = { .24f, .2f, .17f };
		for (int i = 0; i < 3; i++) { e.sc[i] = 0; e.sky[i] = s[i]; e.gnd[i] = g[i]; e.tint[i] = 1; e.lift[i] = .004f; }
		e.lamp = 1; e.haze = .3f; e.ex = 1.15f; e.bloom = .1f; e.sat = 1.1f; e.glow = 3;
	}
	float ln = sqrtf(e.sun[0] * e.sun[0] + e.sun[1] * e.sun[1] + e.sun[2] * e.sun[2]);

	castX = -e.sun[0] / max(.3f, e.sun[2]); castY = -e.sun[1] / max(.3f, e.sun[2]);

	saved->Capture();
	d->BeginScene();
	d->SetVertexShader(vsQuad);
	d->SetFVF(D3DFVF_XYZ | D3DFVF_TEX1);
	d->SetRenderState(D3DRS_ALPHABLENDENABLE, FALSE); d->SetRenderState(D3DRS_ZENABLE, FALSE); d->SetRenderState(D3DRS_CULLMODE, D3DCULL_NONE);
	auto bind = [&](int i, IDirect3DTexture9* t, bool lin) {
		d->SetTexture(i, t);
		d->SetSamplerState(i, D3DSAMP_MINFILTER, lin ? D3DTEXF_LINEAR : D3DTEXF_POINT); d->SetSamplerState(i, D3DSAMP_MAGFILTER, lin ? D3DTEXF_LINEAR : D3DTEXF_POINT);
		d->SetSamplerState(i, D3DSAMP_ADDRESSU, D3DTADDRESS_CLAMP); d->SetSamplerState(i, D3DSAMP_ADDRESSV, D3DTADDRESS_CLAMP);
	};
	Const(d, 1, (float)ox, (float)oy, (float)mapW, (float)mapH); Const(d, 2, gridX, gridY, kGrid * cell, kGrid * cell);
	bind(0, xIds, false); bind(1, pal, false); bind(2, xObj, false);
	d->SetRenderTarget(0, tPos.s); d->SetRenderTarget(1, tNrm.s);
	Quad(d, psDecode, mapW * zoom, mapH * zoom);
	d->SetRenderTarget(1, nullptr);

	d->SetRenderTarget(0, tHdr.s);
	bind(2, tPos.t, false); bind(3, tNrm.t, false); bind(4, xGrid, true);
	Const(d, 3, e.sun[0] / ln, e.sun[1] / ln, e.sun[2] / ln); Const(d, 4, e.sc[0], e.sc[1], e.sc[2], 1);
	Const(d, 5, e.sky[0], e.sky[1], e.sky[2]); Const(d, 6, e.gnd[0], e.gnd[1], e.gnd[2], e.glow);
	Quad(d, psBase, mapW * zoom, mapH * zoom);

	d->SetRenderState(D3DRS_ALPHABLENDENABLE, TRUE); d->SetRenderState(D3DRS_SRCBLEND, D3DBLEND_ONE); d->SetRenderState(D3DRS_DESTBLEND, D3DBLEND_ONE);
	d->SetRenderState(D3DRS_SCISSORTESTENABLE, TRUE);
	float t = now / 1000.f; int used = 0;
	auto shine = [&](const Light& l, bool shot) {
		float lx = l.x + ox, ly = l.y * kS - l.z * kC + oy;
		RECT r = { max(0L, (long)(lx - l.r)), max(0L, (long)(ly - l.r)), min(mapW, (long)(lx + l.r)), min(mapH, (long)(ly + l.r)) };
		if (r.left >= r.right || r.top >= r.bottom) return;
		long gx = (long)((l.x - gridX) / cell), gy = (long)((l.y - gridY) / cell);
		bool inside = gx >= 0 && gy >= 0 && gx < kGrid && gy < kGrid && (grid[gy * kGrid + gx] & 0xFF00);
		bool flameLit = l.c[1] < .5f && l.c[1] > .3f;
		float f = l.k * (inside || flameLit ? max(.35f, e.lamp) : e.lamp);
		if (shot) f = l.k * max(.5f, e.lamp);             // en plein jour aussi, on voit partir le coup
		else if (flameLit) f *= .85f + .1f * sinf(t * 9 + l.x) + .08f * sinf(t * 17.3f + l.y);          // un feu
		else if (l.c[1] < .3f) f *= sinf(t * .9f) + sinf(t * .37f) > 1.75f && sinf(t * 37) > 0 ? .3f : .94f + .06f * sinf(t * 50); // un neon
		if (f < .02f || used >= 48) return;
		used++;
		RECT rz = { r.left * zoom, r.top * zoom, r.right * zoom, r.bottom * zoom };
		d->SetScissorRect(&rz);
		Const(d, 3, l.x, l.y, l.z, l.r); Const(d, 4, l.c[0] * f, l.c[1] * f, l.c[2] * f, l.down); Const(d, 5, l.down > .2f && l.down < .5f ? 0 : e.haze * (shot ? .22f : l.down > .5f ? .16f : l.c[1] < .2f ? .05f : inside ? .12f : .22f), inside ? 1.f : 0.f);
		Quad(d, psLamp, mapW * zoom, mapH * zoom);
	};
	for (const Light& l : sparks) shine(l, true);
	for (const Light& l : lights) shine(l, false);
	d->SetRenderState(D3DRS_SCISSORTESTENABLE, FALSE);
	Flames(d, t, (float)ox, (float)oy, max(.55f, e.lamp));
	d->SetRenderState(D3DRS_ALPHABLENDENABLE, FALSE);

	d->SetRenderTarget(0, tDof.s); bind(0, tHdr.t, true); bind(1, tPos.t, false); Const(d, 3, noBlur ? 0.f : blurSize * mapH * zoom, Focus(ox, oy, now), mapH / kS);
	Quad(d, psBlur, mapW * zoom, mapH * zoom);
	Target* src = &tDof;
	for (int i = 0; i < 6; i++) {    // le halo : de plus en plus petit, puis on remonte
		d->SetRenderTarget(0, tBloom[i].s); bind(0, src->t, true); Const(d, 3, i == 0 ? .75f : 0.f);
		Quad(d, psDown, tBloom[i].w, tBloom[i].h); src = &tBloom[i];
	}
	d->SetRenderState(D3DRS_ALPHABLENDENABLE, TRUE);
	for (int i = 5; i > 0; i--) { d->SetRenderTarget(0, tBloom[i - 1].s); bind(0, tBloom[i].t, true); Quad(d, psUp, tBloom[i - 1].w, tBloom[i - 1].h); }
	d->SetRenderState(D3DRS_ALPHABLENDENABLE, FALSE);

	d->SetRenderTarget(0, screen);
	D3DVIEWPORT9 vp = { (DWORD)(max(0L, win->rect.x) * zoom), (DWORD)(max(0L, win->rect.y) * zoom), (DWORD)(mapW * zoom), (DWORD)(mapH * zoom), 0, 1 };
	d->SetViewport(&vp);
	bind(0, xIds, false); bind(1, tDof.t, false); bind(2, tBloom[0].t, true);
	Const(d, 3, e.tint[0], e.tint[1], e.tint[2], e.ex); Const(d, 4, e.lift[0], e.lift[1], e.lift[2], e.bloom); Const(d, 5, e.sat);
	Quad(d, psFinal, mapW * zoom, mapH * zoom);
	if (talkX >= 0) {
		D3DVIEWPORT9 tv = { (DWORD)(talkAt.left * zoom), (DWORD)(talkAt.top * zoom), (DWORD)(388 * zoom), (DWORD)(200 * zoom), 0, 1 };
		RECT from = { talkAt.left * zoom, talkAt.top * zoom, talkAt.right * zoom, talkAt.bottom * zoom };
		d->StretchRect(screen, &from, tTalk.s, 0, D3DTEXF_NONE);
		d->SetViewport(&tv);
		bind(3, pal, false); bind(4, tTalk.t, false);
		Const(d, 6, (float)talkX / mapW, (float)talkY / mapH, 388.f / mapW, 200.f / mapH);
		Quad(d, psTalk, 388 * zoom, 200 * zoom);
	}
	d->EndScene();
	for (int i = 0; i < 5; i++) d->SetTexture(i, nullptr);
	saved->Apply();
	return true;
}
