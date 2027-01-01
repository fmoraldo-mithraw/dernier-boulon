using System.Linq; using OFFalloutEditor;
/// The suits of Vault 47: those of the thirteen with a 47 on the back (Fabien), drawn at every build from the player's own files by tools/combinaison.py.
/// They take two places of the game's list of creature pictures that no map, no prototype, no armor, no script and no mod of the Restoration Project uses (never add a line to that list, see notes/dessins.md).
static class Suits{
 public const string Man="nmjmpb", Woman="nmprmb"; public const int ManSlot=136, WomanSlot=137;
 /// The suit of Vault 48: its people keep the numberless pictures of the game (nmvalt, nfvalt), and wear the number when they stand and walk, in the pose of the minigun, which these two pictures do not have. No place of the list is taken.
 public const int Pose=9; public static readonly string[] Plain48={"nmvalt","nfvalt"}; public static MapObject Of48(MapObject o){ string art=Town.Art(o).ToLowerInvariant(); if(Plain48.Any(art.Contains)&&(o.Fid>>12&15)==0) o.Fid|=Pose<<12; return o; }
 public static void Check(){ Slots.Check(Man,ManSlot); Slots.Check(Woman,WomanSlot); Wear.Check(); }
 /// A map already visited keeps the people it was saved with: when one comes in, the plain suits of our own vault are changed for the new ones. The weapon in hand and the pose stay.
 public static string Mend(int plainMan,int plainWoman)=>"procedure bo_suits begin\n   variable list; variable n := 0; variable who; variable look;\n   list := list_as_array(0);\n   while (n < len_array(list)) do begin\n      who := get_array(list, n);\n      look := obj_art_fid(who) bwand 4095;\n      if (((look == "+plainMan+") or (look == "+plainWoman+")) and ((critter_state(who) bwand 1) == 0)) then begin\n         if (look == "+plainMan+") then look := "+ManSlot+";\n         else look := "+WomanSlot+";\n         metarule3(107, who, 16777216 + look, 0);\n      end\n      n := n + 1;\n   end\nend\n";
}
