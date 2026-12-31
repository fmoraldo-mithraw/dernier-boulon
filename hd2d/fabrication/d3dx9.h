// Le peu de d3dx9 dont sfall se sert, pris dans d3dx9_43.dll a l'execution (aucun kit DirectX a installer).
#pragma once
#include <windows.h>
#include <d3d9.h>
typedef LPCSTR D3DXHANDLE;
#define D3DX_DEFAULT ((UINT)-1)
#define D3DXIFF_PNG 3
#undef DrawTextA_
struct ID3DXBuffer : public IUnknown {
	virtual LPVOID __stdcall GetBufferPointer() = 0;
	virtual DWORD __stdcall GetBufferSize() = 0;
};
typedef ID3DXBuffer* LPD3DXBUFFER;
struct ID3DXEffect : public IUnknown {
	virtual void __stdcall GetDesc_() = 0;
	virtual void __stdcall GetParameterDesc_() = 0;
	virtual void __stdcall GetTechniqueDesc_() = 0;
	virtual void __stdcall GetPassDesc_() = 0;
	virtual void __stdcall GetFunctionDesc_() = 0;
	virtual void __stdcall GetParameter_() = 0;
	virtual D3DXHANDLE __stdcall GetParameterByName(D3DXHANDLE parent, LPCSTR name) = 0;
	virtual void __stdcall GetParameterBySemantic_() = 0;
	virtual void __stdcall GetParameterElement_() = 0;
	virtual void __stdcall GetTechnique_() = 0;
	virtual void __stdcall GetTechniqueByName_() = 0;
	virtual void __stdcall GetPass_() = 0;
	virtual void __stdcall GetPassByName_() = 0;
	virtual void __stdcall GetFunction_() = 0;
	virtual void __stdcall GetFunctionByName_() = 0;
	virtual void __stdcall GetAnnotation_() = 0;
	virtual void __stdcall GetAnnotationByName_() = 0;
	virtual void __stdcall SetValue_() = 0;
	virtual void __stdcall GetValue_() = 0;
	virtual void __stdcall SetBool_() = 0;
	virtual void __stdcall GetBool_() = 0;
	virtual void __stdcall SetBoolArray_() = 0;
	virtual void __stdcall GetBoolArray_() = 0;
	virtual HRESULT __stdcall SetInt(D3DXHANDLE h, INT n) = 0;
	virtual void __stdcall GetInt_() = 0;
	virtual void __stdcall SetIntArray_() = 0;
	virtual void __stdcall GetIntArray_() = 0;
	virtual HRESULT __stdcall SetFloat(D3DXHANDLE h, FLOAT f) = 0;
	virtual void __stdcall GetFloat_() = 0;
	virtual HRESULT __stdcall SetFloatArray(D3DXHANDLE h, const FLOAT* f, UINT count) = 0;
	virtual void __stdcall GetFloatArray_() = 0;
	virtual void __stdcall SetVector_() = 0;
	virtual void __stdcall GetVector_() = 0;
	virtual void __stdcall SetVectorArray_() = 0;
	virtual void __stdcall GetVectorArray_() = 0;
	virtual void __stdcall SetMatrix_() = 0;
	virtual void __stdcall GetMatrix_() = 0;
	virtual void __stdcall SetMatrixArray_() = 0;
	virtual void __stdcall GetMatrixArray_() = 0;
	virtual void __stdcall SetMatrixPointerArray_() = 0;
	virtual void __stdcall GetMatrixPointerArray_() = 0;
	virtual void __stdcall SetMatrixTranspose_() = 0;
	virtual void __stdcall GetMatrixTranspose_() = 0;
	virtual void __stdcall SetMatrixTransposeArray_() = 0;
	virtual void __stdcall GetMatrixTransposeArray_() = 0;
	virtual void __stdcall SetMatrixTransposePointerArray_() = 0;
	virtual void __stdcall GetMatrixTransposePointerArray_() = 0;
	virtual void __stdcall SetString_() = 0;
	virtual HRESULT __stdcall GetString(D3DXHANDLE h, LPCSTR* s) = 0;
	virtual HRESULT __stdcall SetTexture(D3DXHANDLE h, IDirect3DBaseTexture9* t) = 0;
	virtual HRESULT __stdcall GetTexture(D3DXHANDLE h, IDirect3DBaseTexture9** t) = 0;
	virtual void __stdcall GetPixelShader_() = 0;
	virtual void __stdcall GetVertexShader_() = 0;
	virtual void __stdcall SetArrayRange_() = 0;
	virtual void __stdcall GetPool_() = 0;
	virtual HRESULT __stdcall SetTechnique(D3DXHANDLE h) = 0;
	virtual void __stdcall GetCurrentTechnique_() = 0;
	virtual void __stdcall ValidateTechnique_() = 0;
	virtual void __stdcall FindNextValidTechnique_() = 0;
	virtual void __stdcall IsParameterUsed_() = 0;
	virtual HRESULT __stdcall Begin(UINT* passes, DWORD flags) = 0;
	virtual HRESULT __stdcall BeginPass(UINT pass) = 0;
	virtual HRESULT __stdcall CommitChanges() = 0;
	virtual HRESULT __stdcall EndPass() = 0;
	virtual HRESULT __stdcall End() = 0;
	virtual void __stdcall GetDevice_() = 0;
	virtual HRESULT __stdcall OnLostDevice() = 0;
	virtual HRESULT __stdcall OnResetDevice() = 0;
};
typedef ID3DXEffect* LPD3DXEFFECT;
struct ID3DXFont : public IUnknown {
	virtual void __stdcall GetDevice_() = 0;
	virtual void __stdcall GetDescA_() = 0;
	virtual void __stdcall GetDescW_() = 0;
	virtual void __stdcall GetTextMetricsA_() = 0;
	virtual void __stdcall GetTextMetricsW_() = 0;
	virtual void __stdcall GetDC_() = 0;
	virtual void __stdcall GetGlyphData_() = 0;
	virtual void __stdcall PreloadCharacters_() = 0;
	virtual void __stdcall PreloadGlyphs_() = 0;
	virtual void __stdcall PreloadTextA_() = 0;
	virtual void __stdcall PreloadTextW_() = 0;
	virtual INT __stdcall DrawTextA(void* sprite, LPCSTR s, INT n, RECT* r, DWORD f, D3DCOLOR c) = 0;
	virtual void __stdcall DrawTextW_() = 0;
	virtual HRESULT __stdcall OnLostDevice() = 0;
	virtual HRESULT __stdcall OnResetDevice() = 0;
};
typedef ID3DXFont* LPD3DXFONT;
inline FARPROC D3dxProc(const char* name) { static HMODULE dll = LoadLibraryA("d3dx9_43.dll"); return dll ? GetProcAddress(dll, name) : nullptr; }
inline HRESULT D3DXCreateBuffer(DWORD size, ID3DXBuffer** b) { typedef HRESULT (__stdcall *Fn)(DWORD size, ID3DXBuffer** b); static Fn fn = (Fn)D3dxProc("D3DXCreateBuffer"); return fn ? fn(size, b) : E_FAIL; }
inline HRESULT D3DXCreateEffect(IDirect3DDevice9* d, LPCVOID data, UINT len, const void* def, void* inc, DWORD flags, void* pool, ID3DXEffect** e, ID3DXBuffer** err) { typedef HRESULT (__stdcall *Fn)(IDirect3DDevice9* d, LPCVOID data, UINT len, const void* def, void* inc, DWORD flags, void* pool, ID3DXEffect** e, ID3DXBuffer** err); static Fn fn = (Fn)D3dxProc("D3DXCreateEffect"); return fn ? fn(d, data, len, def, inc, flags, pool, e, err) : E_FAIL; }
inline HRESULT D3DXCreateEffectFromFileA(IDirect3DDevice9* d, LPCSTR f, const void* def, void* inc, DWORD flags, void* pool, ID3DXEffect** e, ID3DXBuffer** err) { typedef HRESULT (__stdcall *Fn)(IDirect3DDevice9* d, LPCSTR f, const void* def, void* inc, DWORD flags, void* pool, ID3DXEffect** e, ID3DXBuffer** err); static Fn fn = (Fn)D3dxProc("D3DXCreateEffectFromFileA"); return fn ? fn(d, f, def, inc, flags, pool, e, err) : E_FAIL; }
inline HRESULT D3DXCreateFontA(IDirect3DDevice9* d, INT h, UINT w, UINT weight, UINT mips, BOOL it, DWORD cs, DWORD op, DWORD q, DWORD pitch, LPCSTR face, ID3DXFont** f) { typedef HRESULT (__stdcall *Fn)(IDirect3DDevice9* d, INT h, UINT w, UINT weight, UINT mips, BOOL it, DWORD cs, DWORD op, DWORD q, DWORD pitch, LPCSTR face, ID3DXFont** f); static Fn fn = (Fn)D3dxProc("D3DXCreateFontA"); return fn ? fn(d, h, w, weight, mips, it, cs, op, q, pitch, face, f) : E_FAIL; }
inline HRESULT D3DXCreateTextureFromFileA(IDirect3DDevice9* d, LPCSTR f, IDirect3DTexture9** t) { typedef HRESULT (__stdcall *Fn)(IDirect3DDevice9* d, LPCSTR f, IDirect3DTexture9** t); static Fn fn = (Fn)D3dxProc("D3DXCreateTextureFromFileA"); return fn ? fn(d, f, t) : E_FAIL; }
inline HRESULT D3DXCreateTextureFromFileExA(IDirect3DDevice9* d, LPCSTR f, UINT w, UINT h, UINT mips, DWORD usage, D3DFORMAT fmt, D3DPOOL pool, DWORD filter, DWORD mip, D3DCOLOR key, void* info, PALETTEENTRY* pal, IDirect3DTexture9** t) { typedef HRESULT (__stdcall *Fn)(IDirect3DDevice9* d, LPCSTR f, UINT w, UINT h, UINT mips, DWORD usage, D3DFORMAT fmt, D3DPOOL pool, DWORD filter, DWORD mip, D3DCOLOR key, void* info, PALETTEENTRY* pal, IDirect3DTexture9** t); static Fn fn = (Fn)D3dxProc("D3DXCreateTextureFromFileExA"); return fn ? fn(d, f, w, h, mips, usage, fmt, pool, filter, mip, key, info, pal, t) : E_FAIL; }
inline HRESULT D3DXSaveSurfaceToFileInMemory(ID3DXBuffer** b, int fmt, IDirect3DSurface9* s, const PALETTEENTRY* pal, const RECT* r) { typedef HRESULT (__stdcall *Fn)(ID3DXBuffer** b, int fmt, IDirect3DSurface9* s, const PALETTEENTRY* pal, const RECT* r); static Fn fn = (Fn)D3dxProc("D3DXSaveSurfaceToFileInMemory"); return fn ? fn(b, fmt, s, pal, r) : E_FAIL; }
#define D3DXCreateEffectFromFile D3DXCreateEffectFromFileA
