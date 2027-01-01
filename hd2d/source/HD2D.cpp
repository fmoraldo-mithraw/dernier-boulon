/* HD-2D : le jeu dessine sa carte comme d'habitude ; on note a chaque dessin quel pixel appartient a quoi, et ou cela se trouve. */
#include <unordered_map>
#include <vector>
#include <d3d9.h>
#include "..\main.h"
#include "..\FalloutEngine\Fallout2.h"
#include "Graphics.h"
#include "ExtraSaveSlots.h"
#include "HD2D.h"
#include "..\InputFuncs.h"

namespace sfall
{

static bool active = false;      // le rendu est en marche
static int forced = -1;          // lumiere : -1 selon l'heure du jeu, sinon de 0 (nuit) a 100 (jour)
static int debugView = 0;        // 1 : nature de chaque pixel
static int blurKey = 0;           // avec ou sans flou : 0 pour Ctrl et la touche du rendu (F9, F8 et F5 sont prises par fo2tweaks)
static bool noBlur = false;
static int toggleKey = 0x57;      // F11 (code DirectInput)
static const char* ini = ".\\hd2d.ini";

// ---- essai
static int slot = 0;
static bool slotDone = false;
static bool loaded = false;
static std::vector<DWORD> photos;
static size_t photo = 0;
static DWORD start = 0;
static char folder[MAX_PATH];
bool HD2D::Essai() { return slot > 0; }

// ---- ce que l'on sait de chaque pixel de la carte
enum Kind : long { kFloor = 0, kFlat = 1, kStand = 2, kWall = 3, kRoof = 4 };
struct Thing { fo::GameObject* obj; long kind; float x, y, slope, line, glow; };   // en pixels de la carte, sans le defilement
static const int kMax = 8192, kFirst = 2;                                    // 0 : sol, 1 : toit
static Thing things[kMax];
static int count = kFirst;
static std::unordered_map<fo::GameObject*, int> slots;
static std::vector<WORD> ids;
static std::vector<BYTE> clean;   // la carte avant les contours, les textes et le curseur
static long mapW = 0, mapH = 0;

static bool drawn = false;

static fo::Window* MapWindow() { return fo::func::GNW_find(fo::var::getInt(FO_VAR_display_win)); }

static bool Ready() {
	fo::Window* w = MapWindow();
	if (!w || !w->surface) return false;
	if (w->width != mapW || w->height != mapH) {
		mapW = w->width; mapH = w->height;
		ids.assign(mapW * mapH, 0); clean.assign(mapW * mapH, 0);
	}
	return true;
}

static void Origin(long& x, long& y) { fo::func::tile_coord(20100, &x, &y); }

static bool Clip(fo::BoundRect* r, long& l, long& t, long& rr, long& b) {
	l = max(0L, r->x); t = max(0L, r->y); rr = min(mapW - 1, r->offx); b = min(mapH - 1, r->offy);
	return l <= rr && t <= b;
}

// ---- la ligne de pied d'un mur : -1/4 le long de x, 3/4 le long de y
struct Lean { float slope, line; };
static std::unordered_map<unsigned long long, Lean> leans;

static Lean FindLean(long fid, long rot, long frame, const BYTE* px, long w, long h) {
	unsigned long long key = ((unsigned long long)(DWORD)fid << 16) | (rot << 12) | (frame & 0xFFF);
	auto it = leans.find(key);
	if (it != leans.end()) return it->second;
	std::vector<int> xs, ys;
	for (long c = 0; c < w; c++) for (long r = h - 1; r >= 0; r--) if (px[r * w + c]) { xs.push_back(c); ys.push_back(r); break; }
	Lean a = { 0.f, (float)h };
	size_t n = xs.size();
	if (n >= 5) {
		double mx = 0, my = 0, u = 0, v = 0;
		for (size_t i = 0; i < n; i++) { mx += xs[i]; my += ys[i]; }
		mx /= n; my /= n;
		for (size_t i = 0; i < n; i++) { u += (xs[i] - mx) * (ys[i] - my); v += (xs[i] - mx) * (xs[i] - mx); }
		double m = u / v;
		a.slope = (m < -.1) ? -.25f : (m > .3) ? .75f : 0.f;
		std::vector<float> d(n);
		for (size_t i = 0; i < n; i++) d[i] = ys[i] - a.slope * xs[i];
		std::sort(d.begin(), d.end());
		a.line = d[n * 6 / 10] + 1;
	}
	return leans[key] = a;
}

static bool needFull = false;

static int SlotOf(fo::GameObject* o) {
	auto it = slots.find(o);
	if (it != slots.end()) return it->second;
	if (count >= kMax) return -1;          // jamais vu : une image complete repart de zero (BeforeFloor)
	things[count].obj = o;
	return slots[o] = count++;
}

static long post = 0;                  // apres les toits : contours, textes, curseur
static long nCall, nPass, nArt, nClip;   // controle
static DWORD lastFlags;
static ULONGLONG nAll, nGone;

static float GlowOf(fo::GameObject* o);
static bool LowWall(fo::GameObject* o, const Lean& a);

static void __fastcall RecObject(fo::GameObject* o, fo::BoundRect* rect) {
	nCall++;
	lastFlags = o->flags;
	if (post || !active || !Ready() || o->tile < 0 || (o->flags & 0xF4001)) return;   // cache ou translucide (0x8000 : jamais translucide)
	nPass++;
	DWORD lock;
	fo::FrmFile* frm = fo::func::art_ptr_lock(o->artFid, &lock);
	if (!frm) return;
	nArt++;
	long w = fo::func::art_frame_width(frm, o->frm, o->rotation), h = fo::func::art_frame_length(frm, o->frm, o->rotation);
	const BYTE* px = fo::func::art_frame_data(frm, o->frm, o->rotation);
	long l, t, r, b, ox, oy, tx, ty;
	if (px && w > 0 && h > 0 && Clip(rect, l, t, r, b)) {
		nClip++;
		long vx0 = max(l, o->sx), vx1 = min(r, o->sx + w - 1), vy0 = max(t, o->sy), vy1 = min(b, o->sy + h - 1);
		int id = vx0 <= vx1 && vy0 <= vy1 ? SlotOf(o) : -1;      // hors de l'ecran, ou trop d'objets
		if (id < 0) { fo::func::art_ptr_unlock(lock); return; }
		Thing& th = things[id];
		Origin(ox, oy);
		fo::func::tile_coord(o->tile, &tx, &ty);
		long type = (o->artFid >> 24) & 0xF;
		th.x = (float)(tx + 16 + o->x - ox); th.y = (float)(ty + 8 + o->y - oy); th.slope = 0; th.line = th.y + 3;
		th.kind = (o->flags & 8) ? kFlat : kStand; th.glow = GlowOf(o);
		if (type == fo::ObjType::OBJ_TYPE_WALL) {
			Lean a = FindLean(o->artFid, o->rotation, o->frm, px, w, h);
			th.kind = kWall; th.slope = a.slope; th.line = a.line + (o->sy - oy) - a.slope * (o->sx - ox);
			th.glow = LowWall(o, a) ? .1f : 0;
		}
		long x0 = max(l, o->sx), x1 = min(r, o->sx + w - 1), y0 = max(t, o->sy), y1 = min(b, o->sy + h - 1);
		const BYTE* drawnBy = MapWindow()->surface;
		for (long y = y0; y <= y1; y++) {
			const BYTE* s = px + (y - o->sy) * w - o->sx;
			WORD* d = &ids[y * mapW];
			if (drawnBy && type != fo::ObjType::OBJ_TYPE_CRITTER) {      // un mur que le jeu efface autour du joueur : ce pixel montre ce qui est derriere
				const BYTE* now = drawnBy + y * mapW;
				for (long x = x0; x <= x1; x++) if (s[x]) { nAll++; if (now[x] == s[x]) d[x] = (WORD)id; else nGone++; }
			} else for (long x = x0; x <= x1; x++) if (s[x]) d[x] = (WORD)id;
		}
	}
	fo::func::art_ptr_unlock(lock);
}

static void __stdcall RecRoof(long fid, long sx, long sy, fo::BoundRect* rect) {
	if (!active || !Ready()) return;
	DWORD lock;
	fo::FrmFile* frm = fo::func::art_ptr_lock(fid, &lock);
	if (!frm) return;
	long w = fo::func::art_frame_width(frm, 0, 0), h = fo::func::art_frame_length(frm, 0, 0), l, t, r, b;
	const BYTE* px = fo::func::art_frame_data(frm, 0, 0);
	if (px && Clip(rect, l, t, r, b)) {
		for (long y = max(t, sy); y <= min(b, sy + h - 1); y++)
			for (long x = max(l, sx); x <= min(r, sx + w - 1); x++) if (px[(y - sy) * w + x - sx]) ids[y * mapW + x] = 1;
	}
	fo::func::art_ptr_unlock(lock);
}

static bool aimed = true;                // essai : 0 pour l'ancienne place de l'eclair
static DWORD lastLoop = 0; static int slide = 0;      // essai : pousser la vue pendant les animations, comme la souris au bord de l'ecran
static bool darkFrame = false; static int darkN = 0;   // essai : une image ou la carte perd sa lumiere
static long seenX = LONG_MIN, seenY = 0;   // la vue de la derniere image complete

static void __fastcall BeforeFloor(fo::BoundRect* rect) {
	long l, t, r, b;
	if (!active || !Ready() || !Clip(rect, l, t, r, b)) return;
	if (l == 0 && t == 0 && r == mapW - 1 && b == mapH - 1) { Origin(seenX, seenY); slots.clear(); count = kFirst; }   // tout sera redessine : on oublie les objets d'avant
	for (long y = t; y <= b; y++) std::memset(&ids[y * mapW + l], 0, (r - l + 1) * 2);
}

static void __fastcall BeforePostRoof(fo::BoundRect* rect) {
	drawn = loaded || slot <= 0;
	long l, t, r, b;
	if (!active || !Ready() || !Clip(rect, l, t, r, b)) return;
	const BYTE* s = MapWindow()->surface;
	for (long y = t; y <= b; y++) std::memcpy(&clean[y * mapW + l], s + y * mapW + l, r - l + 1);
}

// Le defilement deplace l'image sans la redessiner : des que la vue a bouge, on refait tout, une seule fois.
static void AfterMove() {
	if (!active || !drawn || !Ready()) return;
	long x, y;
	Origin(x, y);
	if (x == seenX && y == seenY && !needFull) return;
	needFull = false;
	seenX = x; seenY = y;
	__asm call fo::funcoffs::tile_refresh_display_;
}

static long reading = 0, loading = 0;
static bool keep = true;               // essai : 0 pour revoir le scintillement
static int held = 0;
static bool catchUp = true;              // essai : 0 pour retrouver l'ancien rendu, qui perdait la lumiere en combat
bool HD2D::Hold() {
	static DWORD since = 0;
	static bool busy = false;
	if (busy) return true;                 // l'image que notre propre rattrapage envoie a l'ecran
	if (!active || !drawn || loading || !keep) { since = 0; return false; }
	fo::Window* w = MapWindow();
	if (!w || (w->flags & 8)) { since = 0; return false; }        // carte cachee
	long x, y;
	Origin(x, y);
	if (x == seenX && y == seenY) { since = 0; return false; }
	if (catchUp && !reading) {             // en combat, le jeu recentre la vue puis anime sans repasser par EachLoop : tout redessiner ici, sinon seul
		busy = true;                       // le rectangle du personnage anime est reconnu et le reste de l'ecran perd sa lumiere
		AfterMove();
		busy = false; since = 0;
		return false;
	}
	DWORD now = GetTickCount();
	if (!since) since = now;
	if (now - since > 150) return false;       // jamais longtemps : un menu ou un film peut etre par-dessus
	held++;
	return true;
}

// ---- accroches : on prolonge ce qui est deja en place (sfall ou le patch haute resolution)
static DWORD oFloor, oPost, oObj, oRoof, oAmbient, oMenu, oLoad;
static long full = 0;             // 65536 : le jeu dessine sans ombrage, c'est nous qui eclairons

static bool Chain(DWORD addr, void* func, DWORD& old) {
	if (*(BYTE*)addr != 0xE8) { dlog_f("\nHD2D: pas d'appel en %x", DL_MAIN, addr); return false; }
	old = addr + 5 + *(long*)(addr + 1);
	HookCall(addr, func);
	return true;
}

// Accroche une fonction du moteur a son entree : attrape tous les appels, y compris ceux du patch haute resolution.
static bool Detour(DWORD addr, void* func, int len, const char* first, DWORD& old) {
	if (*(BYTE*)addr == 0xE9) {          // deja detournee (patch haute resolution) : on passe devant, puis on lui rend la main
		old = addr + 5 + *(long*)(addr + 1);
		MakeJump(addr, func);
		return true;
	}
	if (std::memcmp((void*)addr, first, 4)) { dlog_f("\nHD2D: fonction deja changee en %x", DL_MAIN, addr); return false; }
	BYTE* t = (BYTE*)VirtualAlloc(0, 32, MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE);
	if (!t) return false;
	std::memcpy(t, (void*)addr, len);
	t[len] = 0xE9;
	*(long*)(t + len + 1) = (addr + len) - ((DWORD)t + len + 5);
	old = (DWORD)t;
	MakeJump(addr, func);
	return true;
}

// Pendant une lecture de fichier, le jeu rafraichit l'ecran (le curseur d'attente tourne). Lire un dessin a ce moment-la derange celui
// qu'il est en train de charger : il ne le trouve plus et plante (obj_insert). On compte donc ces moments, et on ne lui demande rien.
static DWORD oCache, oMapFile, oSlot;
static __declspec(naked) void CacheHook() {
	__asm {
		inc  reading;
		call dword ptr [oCache];
		dec  reading;
		retn;
	}
}
static __declspec(naked) void MapFileHook() {
	__asm {
		inc  loading;
		call dword ptr [oMapFile];
		dec  loading;
		retn;
	}
}
static __declspec(naked) void SlotHook() {
	__asm {
		inc  loading;
		call dword ptr [oSlot];
		dec  loading;
		retn;
	}
}

static __declspec(naked) void FloorHook() {
	__asm {
		pushad;
		mov ecx, eax;
		call BeforeFloor;
		popad;
		jmp dword ptr [oFloor];
	}
}
static __declspec(naked) void PostHook() {
	__asm {
		pushad;
		mov ecx, eax;
		call BeforePostRoof;
		popad;
		mov  post, 1;
		call dword ptr [oPost];
		mov  post, 0;
		retn;
	}
}
static __declspec(naked) void ObjHook() {
	__asm {
		push eax;
		push edx;
		cmp  full, 0;
		je   normal;
		mov  ebx, full;
	normal:
		call dword ptr [oObj];
		pop  edx;
		pop eax;
		pushad;
		mov ecx, eax;
		call RecObject;
		popad;
		retn;
	}
}
static DWORD roofRet;
static __declspec(naked) void RoofHook() { // eax fid, edx x, ebx y, ecx rect, pile : lumiere
	__asm {
		pop  roofRet;
		cmp  full, 0;
		je   normal;
		mov  dword ptr [esp], 65536;
	normal:
		xchg dword ptr [esp], esi; // garde la lumiere dans esi le temps d'empiler
		push eax;
		push edx;
		push ebx;
		push ecx;
		push esi;
		mov  esi, [esp + 20];
		call dword ptr [oRoof]; // retire la lumiere de la pile
		pop  ecx;
		pop ebx;
		pop edx;
		pop eax;
		add  esp, 4;
		pushad;
		push ecx;
		push ebx;
		push edx;
		push eax;
		call RecRoof;
		popad;
		jmp  roofRet;
	}
}
static __declspec(naked) void AmbientHook() {
	__asm {
		cmp  full, 0;
		je   normal;
		mov  eax, full;
		retn;
	normal:
		jmp dword ptr [oAmbient];
	}
}

static long __stdcall MenuChoice() {
	if (slotDone || slot <= 0) return -1;
	slotDone = true;
	ExtraSaveSlots::SetSaveSlot(slot - 1, (slot - 1) % 10);   // sfall range les parties par pages de dix
	fo::var::setInt(FO_VAR_quick_done) = 1;
	return 2; // charger une partie
}
static __declspec(naked) void MenuHook() {
	__asm {
		push ecx;
		push edx;
		call MenuChoice;
		pop  edx;
		pop ecx;
		cmp  eax, -1;
		jne  done;
		jmp dword ptr [oMenu];
	done:
		retn;
	}
}
static __declspec(naked) void LoadHook() {
	__asm {
		cmp  slot, 0;
		je   normal;
		cmp  loaded, 0;
		jne  normal;
		mov  loaded, 1;
		mov  eax, 2; // chargement rapide : sans fenetre de choix
	normal:
		jmp dword ptr [oLoad];
	}
}

// ---- photos
static void Photo(IDirect3DDevice9* dev, IDirect3DSurface9* s, DWORD w, DWORD h) {
	IDirect3DSurface9* m = nullptr;
	if (FAILED(dev->CreateOffscreenPlainSurface(w, h, D3DFMT_X8R8G8B8, D3DPOOL_SYSTEMMEM, &m, 0))) return;
	D3DLOCKED_RECT lr;
	if (SUCCEEDED(dev->GetRenderTargetData(s, m)) && SUCCEEDED(m->LockRect(&lr, 0, D3DLOCK_READONLY))) {
		char path[MAX_PATH + 16];
		sprintf_s(path, "%s%u.bmp", folder, (unsigned)photo);
		FILE* f = nullptr;
		if (!fopen_s(&f, path, "wb")) {
			BITMAPFILEHEADER fh = { 0x4D42, 54 + w * h * 4, 0, 0, 54 };
			BITMAPINFOHEADER ih = { 40, (LONG)w, -(LONG)h, 1, 32, BI_RGB };
			fwrite(&fh, 14, 1, f); fwrite(&ih, 40, 1, f);
			for (DWORD y = 0; y < h; y++) fwrite((BYTE*)lr.pBits + y * lr.Pitch, 4, w, f);
			fclose(f);
		}
		m->UnlockRect();
	}
	m->Release();
}

// ---- vue de controle
static IDirect3DSurface9* paint = nullptr;
static DWORD frames = 0, msTotal = 0;

static void Debug(IDirect3DDevice9* dev, IDirect3DSurface9* screen, IDirect3DTexture9* index, DWORD w, DWORD h) {
	static const DWORD color[5] = { 0x505050, 0x909030, 0xE07030, 0x3080E0, 0x903090 };
	if (!Ready()) return;
	fo::Window* win = MapWindow();
	IDirect3DSurface9* m = nullptr;
	D3DLOCKED_RECT lr, li;
	if (FAILED(dev->CreateOffscreenPlainSurface(w, h, D3DFMT_X8R8G8B8, D3DPOOL_SYSTEMMEM, &m, 0))) return;
	dev->GetRenderTargetData(screen, m);
	if (SUCCEEDED(index->LockRect(0, &li, 0, D3DLOCK_READONLY))) {
		m->LockRect(&lr, 0, 0);
		for (long y = 0; y < mapH; y++) {
			long sy = y + win->rect.y; if (sy < 0 || sy >= (long)h) continue;
			for (long x = 0; x < mapW; x++) {
				long sx = x + win->rect.x; if (sx < 0 || sx >= (long)w) continue;
				BYTE v = win->surface[y * mapW + x];
				if (((BYTE*)li.pBits)[sy * li.Pitch + sx] != v || clean[y * mapW + x] != v) continue;   // interface, texte ou curseur
				int id = ids[y * mapW + x];
				DWORD c = color[id == 0 ? kFloor : id == 1 ? kRoof : things[id].kind], &p = ((DWORD*)((BYTE*)lr.pBits + sy * lr.Pitch))[sx];
				p = ((p >> 1) & 0x7F7F7F) + ((c >> 1) & 0x7F7F7F);
			}
		}
		m->UnlockRect(); index->UnlockRect(0);
		POINT o = { 0, 0 };
		IDirect3DSurface9* d = nullptr;
		if (SUCCEEDED(dev->CreateRenderTarget(w, h, D3DFMT_X8R8G8B8, D3DMULTISAMPLE_NONE, 0, FALSE, &d, 0))) { d->Release(); }
		IDirect3DSurface9* v = nullptr;
		if (SUCCEEDED(dev->CreateOffscreenPlainSurface(w, h, D3DFMT_X8R8G8B8, D3DPOOL_DEFAULT, &v, 0))) {
			dev->UpdateSurface(m, 0, v, &o); dev->StretchRect(v, 0, screen, 0, D3DTEXF_NONE); v->Release();
		}
	}
	m->Release();
}

#include "HD2DLight.inl"

static bool early; static int fight; static long seen; static DWORD overAt, foughtAt; static int litFrames;
static DWORD lastDraw = 0, drawTime = 0, drawCount = 0;

static bool OnMap() {             // la carte est-elle a l'ecran ? (ni au menu, ni sur la carte du monde)
	fo::Window* w = MapWindow();
	if (!w || (w->flags & 8)) return false;
	return true;
}

static bool film = false;
static bool sharp = true;             // hd2d.ini, Fin : 0 pour calculer la lumiere avant l'agrandissement (plus leger)
static double spent = 0; static int spentN = 0;
static void Wait(IDirect3DDevice9* dev) {      // essai : attendre que la carte graphique ait fini, pour mesurer
	IDirect3DQuery9* q = nullptr;
	if (FAILED(dev->CreateQuery(D3DQUERYTYPE_EVENT, &q))) return;
	q->Issue(D3DISSUE_END); while (q->GetData(nullptr, 0, D3DGETDATA_FLUSH) == S_FALSE) {} q->Release();
}

// Dessine-t-on directement a la taille de l'ecran ? Oui si l'agrandissement est entier, sans effet plein ecran d'un script.
DWORD HD2D::Scale(DWORD gameW, DWORD gameH, DWORD w, DWORD h, bool shaders) {
	if (!active || debugView || shaders || !sharp || w % gameW || h % gameH || w / gameW != h / gameH) return 0;
	return w / gameW > 4 ? 0 : w / gameW;
}

bool HD2D::Apply(IDirect3DDevice9* dev, IDirect3DSurface9* screen, IDirect3DTexture9* index, IDirect3DTexture9* pal, DWORD w, DWORD h, DWORD scale) {
	zoom = scale;
	lastDraw = GetTickCount();
	if (active && drawn && debugView == 1) Debug(dev, screen, index, w, h);
	else if (active && !loading && drawn && OnMap()) {
		LARGE_INTEGER a, b, f; if (slot > 0) { Wait(dev); QueryPerformanceCounter(&a); }
		if (!Draw(dev, screen, index, pal, w, h)) { held++; return false; }
		drawCount++;
		if (slot > 0 && start && sparkWay >= 0) { static long done = 0; if (!(done & (1 << sparkWay))) { done |= 1 << sparkWay; size_t k2 = photo; photo = 300 + sparkWay; Photo(dev, screen, w * scale, h * scale); photo = k2; } }
		if (slot > 0 && darkFrame) { static int n = 0; if (n < 10) { size_t k2 = photo; photo = 500 + n++; Photo(dev, screen, w * scale, h * scale); photo = k2; } }
		if (slot > 0) { Wait(dev); QueryPerformanceCounter(&b); QueryPerformanceFrequency(&f); if (drawCount > 60) { spent += (b.QuadPart - a.QuadPart) * 1000. / f.QuadPart; spentN++; } }
	}
	if (slot > 0 && fight && drawn && loaded) {      // essai : une photo par sorte de tir, puis on s'arrete quand le combat est fini
		if (sparks.size()) litFrames++;
		for (const Light& l : sparks) if (l.r > 540) sparkKinds |= 1 << 12;      // une explosion a son maximum
		if (sparkKinds & 0x18) { static int n[2] = { 0, 0 }, seen2[2] = { 0, 0 }; int p = sparkKinds & 8 ? 0 : 1; if (seen2[p]++ % 4 == 0 && n[p] < 8) { size_t k2 = photo; photo = 700 + p * 10 + n[p]++; Photo(dev, screen, w * scale, h * scale); photo = k2; } if (slide == 2 && n[0] >= 8 && n[1] >= 8) TerminateProcess(GetCurrentProcess(), 0); }      // un laser (700) ou un plasma (710) en vol
		if (active && (sparkKinds & ~seen)) {
			size_t keep = photo; photo = 100 + litFrames; Photo(dev, screen, w * scale, h * scale); photo = keep;
			dlog_f("\nHD2D: tir photographie %d, sortes %x, %d lumieres", DL_MAIN, 100 + litFrames, sparkKinds, (int)sparks.size());
			seen |= sparkKinds;
		}
		static DWORD slid = 0; static int step = 0;
		if (slide == 1 && foughtAt && !overAt && lastLoop && slid != lastLoop && GetTickCount() - lastLoop > 500) {
			slid = lastLoop; step++;
			long pas = step & 1 ? 1 : -1;
			__asm { mov edx, 0
				mov eax, pas
				call fo::funcoffs::map_scroll_
			}
			dlog_f("\nHD2D: vue poussee pendant une animation", DL_MAIN);
		}
		if (overAt && GetTickCount() - overAt > 2500) { photo = 0; Photo(dev, screen, w * scale, h * scale); TerminateProcess(GetCurrentProcess(), 0); }
	}
	if (slot > 0) {
		if (!loaded || !drawn) { start = 0; return true; }   // on compte a partir de la premiere carte dessinee
		if (!start) { start = GetTickCount(); FILETIME a, b2, c, e2, n; GetProcessTimes(GetCurrentProcess(), &a, &b2, &c, &e2); GetSystemTimeAsFileTime(&n);
			dlog_f("\nHD2D: premiere carte apres %d ms", DL_MAIN, (int)((*(ULONGLONG*)&n - *(ULONGLONG*)&a) / 10000)); }
		if (photo < photos.size() && GetTickCount() - start >= photos[photo]) {
			Photo(dev, screen, w * scale, h * scale);
			dlog_f("\nHD2D: photo %d, %d objets, carte %dx%d ; appels %d, retenus %d, dessins %d, visibles %d, drapeaux %x", DL_MAIN, (int)photo, (int)slots.size(), mapW, mapH, nCall, nPass, nArt, nClip, lastFlags);
			{ char p[300]; sprintf_s(p, "%splan%d.raw", folder, (int)photo); FILE* f = nullptr; if (!fopen_s(&f, p, "wb")) { float q[5] = { gridX, gridY, cell, castX, castY }; fwrite(q, 4, 5, f); fwrite(grid.data(), 2, grid.size(), f); fwrite(shade.data(), 1, shade.size(), f); long c[4] = { mapW, mapH, (long)lights.size(), under }; fwrite(c, 4, 4, f); fclose(f); } }
			dlog_f("\nHD2D: %d microsecondes par image, agrandissement %d", DL_MAIN, spentN ? (int)(spent * 1000 / spentN) : 0, zoom);
			dlog_f("\nHD2D: %d images sans lumiere", DL_MAIN, darkN);
			dlog_f("\nHD2D: %d pixels effaces sur dix mille", DL_MAIN, nAll ? (int)(nGone * 10000 / nAll) : 0);
			dlog_f("\nHD2D: images retenues %d ; part eclairee au plus bas %d pour cent, %d images sous les neuf dixiemes", DL_MAIN, held, least, poor);
			dlog_f("\nHD2D: cadre du dialogue %d,%d ; mur %s, sous terre %d ; %d lampes, lumiere du jeu %d, %d images dessinees", DL_MAIN, talkX, talkY, wallName, under, (int)lights.size(), fo::var::getInt(FO_VAR_ambient_light), drawCount);
			if (++photo == photos.size()) TerminateProcess(GetCurrentProcess(), 0);
		}
	}
	return true;
}

void HD2D::Shown(IDirect3DDevice9* dev, IDirect3DSurface9* back, DWORD w, DWORD h) {
	static bool done = false;
	if (slot > 0 && !loaded && film) {          // essai : photographier l'intro, puis la passer avec Echap
		static DWORD first = GetTickCount(), last = 0; static int n = 0; DWORD t = GetTickCount() - first;
		if (n < 3 && t > 2500u + n * 2500u) { size_t k = photo; photo = 800 + n++; Photo(dev, back, w, h); photo = k; }
		if (n == 3 && t - last > 700) { last = t; TapKey(1); dlog_f("\nHD2D: Echap a %d ms", DL_MAIN, t); }
	}
	if (slot <= 0 || done || !start || photo + 1 != photos.size() || GetTickCount() - start < photos[photo] - 300) return;
	done = true; size_t keep2 = photo; photo = 999; Photo(dev, back, w, h); photo = keep2;
	dlog_f("\nHD2D: ecran %d x %d, carte %d x %d, mode %d", DL_MAIN, w, h, mapW, mapH, Graphics::mode);
}

// ---- la touche, et les gestes de l'essai
static std::vector<std::pair<DWORD, int>> gestes;   // instant, touche (0 : basculer le rendu)
// geste : voir HD2DLight.inl

static void Say(const char* fr, const char* en) {        // un mot dans la fenetre des messages
	static int french = -1;
	if (french < 0) { char l[32]; GetPrivateProfileStringA("system", "language", "english", l, 32, ".\\fallout2.cfg"); french = !_stricmp(l, "french"); }
	fo::func::display_print(french ? fr : en);
}

static void ToggleBlur() {
	noBlur = !noBlur;
	WritePrivateProfileStringA("HD2D", "SansFlou", noBlur ? "1" : "0", ini);      // garde pour la prochaine fois
	Say(noBlur ? "Flou d\xE9sactiv\xE9." : "Flou activ\xE9.", noBlur ? "Blur off." : "Blur on.");
}

static void Toggle() {
	active = !active;
	full = active ? 65536 : 0;
	__asm call fo::funcoffs::tile_refresh_display_;
}

// essai : parler a la personne la plus proche qui a un dialogue
static void TalkNearest() {
	fo::GameObject *d = (fo::GameObject*)fo::var::getInt(FO_VAR_obj_dude), *best = nullptr;
	fo::ObjectTable** table = (fo::ObjectTable**)FO_VAR_objectTable; long near2 = 40;
	for (long t = 0; t < 40000; t++) for (fo::ObjectTable* n = table[t]; n; n = n->nextObject) {
		fo::GameObject* o = n->object;
		if (o == d || o->elevation != d->elevation || o->IsNotCritter() || o->scriptId == -1 || (o->flags & 1) || o->critter.teamNum == 0) continue;
		long k = max(labs(o->tile / 200 - d->tile / 200), labs(o->tile % 200 - d->tile % 200));
		if (k < near2) { near2 = k; best = o; }
	}
	dlog_f("\nHD2D: parle a %x, a %d cases", DL_MAIN, best ? best->protoId : 0, near2);
	if (best) __asm {
		mov  edx, best;
		mov  eax, d;
		call fo::funcoffs::action_talk_to_;
	}
}

// essai : jouer un combat entier a la place du joueur, et photographier chaque sorte de tir la premiere fois
static int turns = 0, shotsFired = 0, arms = 0, suite[16]; static DWORD wait = 0;
static void Fight() {
	static DWORD last = 0; static long lastPoints = -1; static bool mine = false;
	DWORD now = GetTickCount(); long state = fo::var::getInt(FO_VAR_combat_state);
	fo::GameObject* d = (fo::GameObject*)fo::var::getInt(FO_VAR_obj_dude);
	if (state & 1) { if (!foughtAt) { foughtAt = now; dlog("\nHD2D: combat commence", DL_MAIN); } overAt = 0; } else if (foughtAt && !overAt) { overAt = now; dlog_f("\nHD2D: combat fini, %d tours du joueur, %d coups, %d images avec un tir, sortes %x, %d images sans lumiere", DL_MAIN, turns, shotsFired, litFrames, seen, darkN); }
	if (!(state & 1) || now - last < 150 || now < wait) return;
	last = now;
	if ((fo::GameObject*)fo::var::getInt(FO_VAR_combat_turn_obj) != d) { mine = false; return; }
	static fo::GameObject* me = nullptr; static int mineTurns = 0;
	if (!me) me = d;
	if (d != me && mineTurns <= arms) { TapKey(57); return; }          // les compagnons passent leur tour tant que le joueur essaie ses armes
	long busy; __asm { mov eax, d
		call fo::funcoffs::anim_busy_
		mov busy, eax
	}
	if (busy) return;
	static fo::GameObject* whose = nullptr;
	if (d != whose || d->critter.movePoints > lastPoints) mine = false;      // un nouveau tour : les points sont revenus
	whose = d;
	if (!mine && d == me) {
		if (d->critter.health < 100) d->critter.health = 160;
		if (mineTurns < arms) {
			fo::GameObject* gun = nullptr; long hand = fo::var::getInt(FO_VAR_itemCurrentItem);
			for (long i = 0; i < d->invenSize; i++) if (d->invenTable[i].object->protoId == suite[mineTurns]) gun = d->invenTable[i].object;
			dlog_f("\nHD2D: arme %d %s", DL_MAIN, suite[mineTurns], gun ? "en main" : "absente");
			if (gun) {
				__asm {
					mov  ebx, hand
					mov  edx, gun
					mov  eax, d
					call fo::funcoffs::inven_wield_
				}
				fo::func::intface_update_items(0, -1, -1);
			}
			wait = now + 900;
		}
		mineTurns++;
	}
	if (!mine) { mine = true; turns++; lastPoints = 99; dlog_f("\nHD2D: tour %d, %d points de vie", DL_MAIN, turns, d->critter.health); }
	fo::GameObject* best = nullptr; long near2 = 99, alive = 0;
	fo::ObjectTable** table = (fo::ObjectTable**)FO_VAR_objectTable;
	for (long t = 0; t < 40000; t++) for (fo::ObjectTable* n = table[t]; n; n = n->nextObject) {
		fo::GameObject* o = n->object;
		if (o == d || o->elevation != d->elevation || o->IsNotCritter() || (o->flags & 1) || (o->critter.damageFlags & 0x80) || o->critter.teamNum != 90) continue;
		long k = max(labs(o->tile / 200 - d->tile / 200), labs(o->tile % 200 - d->tile % 200));
		alive++;
		if (k < near2) { near2 = k; best = o; }
	}
	dlog_f(" [%d ennemis, a %d, pv %d, points %d, dessin %x]", DL_MAIN, alive, near2, best ? best->critter.health : 0, d->critter.movePoints, d->artFid);
	if (!best) {                    // Entree : finir le combat ; si le jeu refuse, Espace : tour suivant
		static bool asked = false;
		if (!asked) for (long t = 0; t < 40000; t++) for (fo::ObjectTable* n = table[t]; n; n = n->nextObject) {
			fo::GameObject* o = n->object;
			if (o != d && o->elevation == d->elevation && !o->IsNotCritter() && !(o->critter.damageFlags & 0x80) && (o->critter.combatState & 1 || o->critter.whoHitMe)) dlog_f("\nHD2D: encore en combat %x equipe %d etat %x pv %d", DL_MAIN, o->protoId, o->critter.teamNum, o->critter.combatState, o->critter.health);
		}
		TapKey(asked ? 57 : 28); asked = !asked; wait = now + 600; return;
	}
	long points = d->critter.movePoints;
	if (now < wait) { mine = d == me; return; }
	if (points == lastPoints || points < 3) { lastPoints = 0; TapKey(57); wait = now + 400; return; }   // Espace : finir le tour
	lastPoints = points; shotsFired++;
	__asm { mov eax, best
		call fo::funcoffs::combat_attack_this_
	}
}

static void EachLoop() {
	lastLoop = GetTickCount();
	if (slot > 0) { static DWORD was = 0; DWORD t = GetTickCount(); if (was && start && t - was > 400) dlog_f("\nHD2D: attente de %d ms", DL_MAIN, t - was); was = t; }
	if (fight && loaded && drawn) Fight();
	AfterMove();
	if ((active || slot > 0) && drawCount && GetTickCount() - lastDraw > 32) Graphics::Redraw();   // les flammes et les neons bougent
	static bool pressed = false;
	bool down = KeyDown(toggleKey);
	bool ctrl = KeyDown(0x80000000 | VK_CONTROL) != 0;      // les deux touches Ctrl
	if (down && !pressed) { if (ctrl && !blurKey) { if (active && drawn) ToggleBlur(); } else Toggle(); }
	pressed = down;
	static bool pressed2 = false;
	down = blurKey && KeyDown(blurKey);
	if (down && !pressed2 && active && drawn) ToggleBlur();
	pressed2 = down;
	if (slot > 0 && start && geste < gestes.size() && GetTickCount() - start >= gestes[geste].first) {
		int key = gestes[geste++].second;
		if (key == 900) TalkNearest();
		else if (key == 901) ToggleBlur();
		else if (key < 0) forced = -key - 1;        // essai : -1 la nuit, -101 le jour
		else if (key) TapKey(key);
		else Toggle();
	}
}

// ---- en essai : dire ou le jeu a plante, et le fermer
static LONG CALLBACK Crash(EXCEPTION_POINTERS* e) {
	if (e->ExceptionRecord->ExceptionCode != EXCEPTION_ACCESS_VIOLATION && e->ExceptionRecord->ExceptionCode != EXCEPTION_ILLEGAL_INSTRUCTION
	    && e->ExceptionRecord->ExceptionCode != EXCEPTION_PRIV_INSTRUCTION && e->ExceptionRecord->ExceptionCode != EXCEPTION_STACK_OVERFLOW) return EXCEPTION_CONTINUE_SEARCH;
	static bool busy = false;
	if (busy) return EXCEPTION_CONTINUE_SEARCH;   // nos propres lectures ci-dessous
	busy = true;
	FILE* f = nullptr;
	if (!fopen_s(&f, ".\\plantage.txt", "w")) {
		CONTEXT* c = e->ContextRecord;
		HMODULE self = nullptr;
		GetModuleHandleExA(GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS | GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT, (LPCSTR)&Crash, &self);
		DWORD base = (DWORD)self, end = base + ((IMAGE_NT_HEADERS*)(base + ((IMAGE_DOS_HEADER*)base)->e_lfanew))->OptionalHeader.SizeOfImage;
		fprintf(f, "code %x eip %x base %x acces %x eax %x ebx %x ecx %x edx %x esi %x edi %x\n", e->ExceptionRecord->ExceptionCode, c->Eip, base,
		        e->ExceptionRecord->NumberParameters > 1 ? (DWORD)e->ExceptionRecord->ExceptionInformation[1] : 0, c->Eax, c->Ebx, c->Ecx, c->Edx, c->Esi, c->Edi);
		DWORD* s = (DWORD*)c->Esp;
		for (int i = 0, n = 0; i < 400 && n < 24 && !IsBadReadPtr(s + i, 4); i++) {
			DWORD v = s[i];
			if ((v > base && v < end) || (v > 0x410000 && v < 0x4FE000)) { if (!IsBadReadPtr((void*)(v - 5), 5) && (*(BYTE*)(v - 5) == 0xE8 || *(BYTE*)(v - 2) == 0xFF || *(BYTE*)(v - 6) == 0xFF)) { fprintf(f, "pile %x\n", v); n++; } }
		}
		fclose(f);
	}
	TerminateProcess(GetCurrentProcess(), 99);
	return EXCEPTION_CONTINUE_SEARCH;
}

// En essai : si rien n'est dessine au bout de 20 s, noter ou le jeu attend, puis le fermer.
static HANDLE mainThread;
static DWORD WINAPI Watch(LPVOID) {
	Sleep(40000);
	if (drawn) return 0;
	CONTEXT c = { CONTEXT_CONTROL | CONTEXT_INTEGER };
	SuspendThread(mainThread);
	GetThreadContext(mainThread, &c);
	EXCEPTION_RECORD rec = { EXCEPTION_ACCESS_VIOLATION };
	EXCEPTION_POINTERS e = { &rec, &c };
	Crash(&e);
	return 0;
}

// ---- en essai : aucune fenetre a l'ecran, ni souris ni focus pris a celui qui se sert du PC
static HWND WINAPI HiddenWindow(DWORD ex, LPCSTR c, LPCSTR n, DWORD style, int x, int y, int w, int h, HWND p, HMENU m, HINSTANCE i, LPVOID l) {
	return CreateWindowExW(ex | WS_EX_NOACTIVATE | WS_EX_TOOLWINDOW, L"HD2DEssai", L"HD2D", WS_POPUP, -4000, 0, w, h, 0, 0, GetModuleHandleA(0), 0);
}

static int WINAPI Said(HWND, LPCSTR text, LPCSTR, UINT) {
	FILE* f = nullptr;
	if (!fopen_s(&f, ".\\message.txt", "w")) { fprintf(f, "%s", text ? text : ""); fclose(f); }
	return 1;
}

static HANDLE WINAPI Alone(LPSECURITY_ATTRIBUTES, BOOL, LPCSTR) {      // le jeu refuse un deuxieme exemplaire : ici, un verrou sans nom
	HANDLE h = CreateMutexW(0, FALSE, 0); SetLastError(0); return h;
}

static void Discreet() {
	WNDCLASSW k = { 0, DefWindowProcW, 0, 0, GetModuleHandleA(0) }; k.lpszClassName = L"HD2DEssai"; RegisterClassW(&k);
	HMODULE u = GetModuleHandleA("user32.dll");
	struct { const char* name; BYTE args; } mute[] = { { "ClipCursor", 4 }, { "SetCursorPos", 8 }, { "SetForegroundWindow", 4 }, { "SetFocus", 4 }, { "ShowWindow", 8 }, { "SetWindowPos", 28 }, { "SetWindowPlacement", 8 }, { "MoveWindow", 24 } };
	for (auto& f : mute) {
		DWORD a = (DWORD)GetProcAddress(u, f.name);
		if (!a) continue;
		const BYTE code[8] = { 0xB8, 1, 0, 0, 0, 0xC2, f.args, 0 };      // repondre oui, sans rien faire
		for (int i = 0; i < 8; i++) SafeWrite8(a + i, code[i]);
	}
	MakeJump((DWORD)GetProcAddress(u, "CreateWindowExA"), HiddenWindow);
	MakeJump((DWORD)GetProcAddress(u, "MessageBoxA"), Said);
	SafeWrite32(0x6C01D8, (DWORD)Alone);
}

void HD2D::init() {
	active = GetPrivateProfileIntA("HD2D", "Actif", 0, ini) != 0;
	debugView = GetPrivateProfileIntA("HD2D", "Controle", 0, ini);
	slot = GetPrivateProfileIntA("Essai", "Partie", 0, ini);
	GetPrivateProfileStringA("Essai", "Dossier", ".\\vue", folder, MAX_PATH, ini);
	if (slot > 0) {
		AddVectoredExceptionHandler(1, Crash);
		Discreet();
		DuplicateHandle(GetCurrentProcess(), GetCurrentThread(), GetCurrentProcess(), &mainThread, 0, FALSE, DUPLICATE_SAME_ACCESS);
		CloseHandle(CreateThread(0, 0, Watch, 0, 0, 0));
		fo::var::setInt(FO_VAR_GNW95_isActive) = 1;
		SafeWrite8(fo::funcoffs::GNW95_lost_focus_, 0xC3);   // ne jamais attendre le focus
	}
	fight = GetPrivateProfileIntA("Essai", "Combat", 0, ini);
	keep = GetPrivateProfileIntA("Essai", "Retenir", 1, ini) != 0;
	sharp = GetPrivateProfileIntA("HD2D", "Fin", 1, ini) != 0;
	film = GetPrivateProfileIntA("Essai", "Film", 0, ini) != 0;
	catchUp = GetPrivateProfileIntA("Essai", "Rattraper", 1, ini) != 0; aimed = GetPrivateProfileIntA("Essai", "Canon", 1, ini) != 0; slide = GetPrivateProfileIntA("Essai", "Glisse", 0, ini);
	early = GetPrivateProfileIntA("Essai", "Tot", 0, ini) != 0;       // dessiner des le menu, comme dans une vraie partie
	char list[256];
	GetPrivateProfileStringA("Essai", "Suite", "", list, 256, ini);
	for (char *c = nullptr, *p = strtok_s(list, "-", &c); p && arms < 16; p = strtok_s(nullptr, "-", &c)) suite[arms++] = atoi(p);
	GetPrivateProfileStringA("Essai", "Photos", "8000", list, 256, ini);
	for (char *c = nullptr, *p = strtok_s(list, ",", &c); p; p = strtok_s(nullptr, ",", &c)) photos.push_back(atoi(p));
	GetPrivateProfileStringA("Essai", "Gestes", "", list, 256, ini);   // instant:touche
	for (char *c = nullptr, *p = strtok_s(list, ",", &c); p; p = strtok_s(nullptr, ",", &c)) if (char* q = strchr(p, ':')) gestes.push_back({ (DWORD)atoi(p), atoi(q + 1) });
	if (!Graphics::mode) return;
	toggleKey = GetPrivateProfileIntA("HD2D", "Touche", toggleKey, ini);
	OnInputLoop() += EachLoop;
	blurKey = GetPrivateProfileIntA("HD2D", "ToucheFlou", blurKey, ini);
	noBlur = GetPrivateProfileIntA("HD2D", "SansFlou", 0, ini) != 0;
	forced = GetPrivateProfileIntA("HD2D", "Lumiere", -1, ini);
	blurSize = GetPrivateProfileIntA("HD2D", "Flou", 2, ini) / 1000.f;
	full = active ? 65536 : 0;
	bool ok = Detour(0x4B2944, FloorHook, 8, "\x53\x51\x56\x57", oFloor) & Detour(0x4897EC, PostHook, 6, "\x53\x51\x56\x83", oPost)
	        & Detour(0x4B24E0, RoofHook, 9, "\x56\x57\x55\x81", oRoof) & Chain(0x4B3282, AmbientHook, oAmbient);
	ok = Detour(0x41FDE8, CacheHook, 6, "\x56\x57\x55\x83", oCache) & Detour(0x482B74, MapFileHook, 6, "\x53\x51\x52\x56", oMapFile)
	   & Detour(0x47DC68, SlotHook, 6, "\x53\x51\x52\x56", oSlot) & ok;
	ok = Detour(0x48F1B0, ObjHook, 10, "\x51\x56\x57\x55", oObj) && ok;
	if (slot > 0) ok = Chain(0x480A28, MenuHook, oMenu) & Chain(0x480B77, LoadHook, oLoad) & ok;
	dlog_f("\nHD2D: %s", DL_MAIN, ok ? "pret" : "accroches manquantes");
}

}
