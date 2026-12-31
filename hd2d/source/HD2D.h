/* HD-2D : eclaire l'image de la carte dessinee par le jeu (DirectX 9 seulement). */
#pragma once
#include <d3d9.h>
#include "Module.h"
namespace sfall
{
class HD2D : public Module {
public:
	const char* name() { return "HD2D"; }
	void init();
	static void Shown(IDirect3DDevice9* dev, IDirect3DSurface9* back, DWORD w, DWORD h);   // essai : ce qui part a l'ecran
	static bool Hold();    // la vue a bouge et tout n'est pas encore refait : garder l'image precedente
	static bool Essai();   // mode d'essai : reste actif sans le focus
	// appele par Graphics::Refresh : ecran = image finale en couleurs, index = la meme en numeros de palette
	static bool Apply(IDirect3DDevice9* dev, IDirect3DSurface9* screen, IDirect3DTexture9* index, IDirect3DTexture9* palette, DWORD width, DWORD height, DWORD scale);
	static DWORD Scale(DWORD gameW, DWORD gameH, DWORD w, DWORD h, bool shaders);   // 0 : dessiner avant l'agrandissement
	static void Lost();   // l'affichage est perdu : rendre les textures
};
}
