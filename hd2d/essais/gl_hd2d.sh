W=$(mktemp -d); cd $W; cp ~/boulon-banc/sfsrc/sfall/artifacts/scripting/headers/*.h .
cat > gl_hd2d.ssl <<'S'
/* Essai HD-2D : carte, heure, fusee, et un combat (hd2d.ini, [Essai]). */
#include "sfall.h"
#define INI(x) get_ini_setting("hd2d.ini|Essai|" + x)
#define INISTR(x) get_ini_string("hd2d.ini|Essai|" + x)
procedure start;
variable step := 0;
variable tour := 0;
variable foes;
variable beast; variable home;
procedure arm(variable who, variable pid) begin
   variable w;
   w := create_object_sid(pid, 0, 0, -1);
   add_obj_to_inven(who, w);
   if ((pid == 25) or (pid == 26) or (pid == 27) or (pid == 159)) then add_mult_objs_to_inven(who, create_object_sid(pid, 0, 0, -1), 9);
   else set_weapon_ammo_count(w, 300);
   wield_obj_critter(who, w);
   set_ini_setting("hd2d.ini|Essai|Trace" + step + "_" + pid, "" + obj_pid(w) + " porte " + obj_carrying_pid_obj(who, pid) + " main " + (critter_inven_obj(who, 1) == w) + " main2 " + (critter_inven_obj(who, 2) == w) + " nom " + obj_name(who));
end
procedure foe(variable pid, variable dx, variable dy) begin
   variable o;
   if (INI("Ennemi") > 0) then o := create_object_sid(INI("Ennemi"), 0, 0, -1); else o := create_object_sid(16777216 + 187, 0, 0, -1);
   critter_attempt_placement(o, tile_num(dude_obj) + (dy - INI("Pres")) * 200 - dx, INI("Etage"));
   metarule3(107, o, 10, 0);
   critter_add_trait(o, 1, 6, 90);
   if (INI("Sage") == 0) then critter_add_trait(o, 1, 5, INI("Esprit"));
   if (INI("Ennemi") <= 0) then call arm(o, pid); else if (INI("EnnemiArme") > 0) then call arm(o, INI("EnnemiArme"));
   return o;
end
procedure start begin
   variable m; variable h; variable c; variable o;
   if (game_loaded) then begin
      set_global_script_type(0);
      set_global_script_repeat(1);
      step := 0;
   end
   step := step + 1;
   m := INI("Carte");
   if (m <= 0) then return;
   if (step == 3) then begin
      h := INI("Heure");
      if (h >= 0) then game_time_advance(((h * 100 + 2400 - game_time_hour) % 2400) / 100 * 36000);
      load_map(m, 0);
   end
   if (step == 9) then begin
      c := INI("Case");
      if (c > 0) then move_to(dude_obj, c, INI("Etage"));
      if (INI("Fusee") > 0) then create_object_sid(205, INI("Fusee"), 0, -1);
      if (INI("Combat") > 0) then begin
         set_critter_stat(dude_obj, 7, 600);
         critter_heal(dude_obj, 900);
         metarule3(107, dude_obj, 10, 0);
         if (INI("Suite") != 0) then begin
            foes := string_split(INISTR("Suite"), "-");
            for (h := 0; h < len_array(foes); h++) begin
               o := create_object_sid(atoi(foes[h]), 0, 0, -1);
               if ((obj_item_subtype(o) == 3) and (get_weapon_ammo_count(o) > 0)) then add_obj_to_inven(dude_obj, o); else add_mult_objs_to_inven(dude_obj, o, 3);
            end
         end
         call arm(dude_obj, INI("Combat"));
      end
   end
   /* une bete ou un tireur qui refait le meme geste : Bete (prototype), BeteArme, Geste (1 marcher, 2 courir, sinon le numero de l'animation) */
   if ((step == 12) and (INI("Bete") > 0)) then begin
      if (INI("Bete") == 1) then beast := dude_obj;
      else begin
         beast := create_object_sid(INI("Bete"), 0, 0, -1);
         critter_attempt_placement(beast, tile_num(dude_obj) + INI("Ecart"), INI("Etage"));
      end
      home := tile_num(beast);
      set_ini_setting("hd2d.ini|Essai|TraceBete", "" + obj_name(beast) + " case " + home + " etage " + elevation(beast) + " joueur " + tile_num(dude_obj) + " etage " + elevation(dude_obj));
      if (INI("BeteArme") > 0) then call arm(beast, INI("BeteArme"));
   end
   if ((step > 20) and (step % 20 == 1) and (INI("Seul") > 0)) then begin      /* cacher tout le monde, sauf celui qu'on regarde */
      foreach (o in list_as_array(0)) if ((o != beast) and (elevation(o) == elevation(dude_obj))) then set_obj_visibility(o, 1);
   end
   if ((step > 30) and (step % 40 == 0) and (INI("Bete") > 0)) then begin
      h := INI("Geste");
      if (h > 2) then begin anim(beast, 1000, (step / 40) % 6); reg_anim_func(2, beast); reg_anim_func(1, 1); reg_anim_animate(beast, h, -1); reg_anim_func(3, 0); end
      else if (tile_num(beast) == home) then animate_move_obj_to_tile(beast, home + 6, h - 1);
      else animate_move_obj_to_tile(beast, home, h - 1);
   end
   if ((step == 60) and (INI("Combat") > 0)) then begin
      foes := temp_array(5, 0); fix_array(foes);
      foes[0] := foe(INI("Arme1"), 0, 5);
      foes[1] := foe(INI("Arme2"), -1, 6);
      foes[2] := foe(INI("Arme3"), 1, 7);
      for (h := 0; h < 3; h++) attack_setup(foes[h], dude_obj);
   end
end
S
~/boulon-banc/soif/deps/sslc/build/bin/sslc -q -p -O2 gl_hd2d.ssl -o gl_hd2d.int; ls -la gl_hd2d.int && cp gl_hd2d.int /mnt/e/hd2d-essai/
