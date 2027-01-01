using System; using System.IO; using System.Linq; using System.Collections.Generic; using System.Text; using System.Text.RegularExpressions; using OFFalloutEditor;
/// Doors, wells, consoles, signs: the scripts of what one uses.
public static partial class Make {
 /// Walks a few steps now and then, never far from where it started (local variable 0).
 const string Wander="procedure map_enter_p_proc begin\n   add_timer_event(self_obj, 10 * random(3, 15), 1);\nend\nprocedure timed_event_p_proc begin\n   if ((elevation(self_obj) == elevation(dude_obj)) and (combat_is_initialized == 0) and ((critter_state(self_obj) bwand 1) == 0)) then begin\n      if (local_var(0) == 0) then set_local_var(0, tile_num(self_obj));\n      reg_anim_func(2, self_obj);\n      reg_anim_func(1, 1);\n      if (tile_distance(tile_num(self_obj), local_var(0)) > 2) then reg_anim_obj_move_to_tile(self_obj, local_var(0), -1);\n      else reg_anim_obj_move_to_tile(self_obj, tile_num_in_direction(tile_num(self_obj), random(0, 5), random(1, 2)), -1);\n      reg_anim_func(3, 0);\n   end\n   add_timer_event(self_obj, 10 * random(8, 30), 1);\nend\n";
 static string Stroll(bool fights)=>(fights?"":Wander)+"procedure damage_p_proc begin\n   if (source_obj == dude_obj) then set_map_var(6, 1);\nend\n"+(fights?"procedure critter_p_proc begin\n   if (map_var(6) == 1) then begin\n      if (obj_can_see_obj(self_obj, dude_obj)) then attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);\n   end\nend\n":"");
 static void Things(){
  Raw("BOTRAPP","Trappe de l'abri",0,null,@"
procedure start;
procedure use_p_proc;
procedure use_skill_on_p_proc;
procedure description_p_proc;

procedure start begin
end

// GVAR 684 : 0 inconnue, 1 a explorer, 2 ouverte, 3 Basile sait.
procedure use_p_proc begin
   if (global_var(684) < 2) then begin
      script_overrides;
      if (global_var(684) == 0) then set_global_var(684, 1);
      display_msg(message_str(NAME, 101));
   end
end

procedure use_skill_on_p_proc begin
   if (global_var(684) < 2) then begin
      if ((action_being_used == 9) or (action_being_used == 13)) then begin
         script_overrides;
         if (is_success(roll_vs_skill(dude_obj, action_being_used, -30))) then begin
            set_global_var(684, 2);
            give_exp_points(110);
            display_msg(message_str(NAME, 102));
         end else display_msg(message_str(NAME, 103));
      end
   end
end

procedure description_p_proc begin
   script_overrides;
   display_msg(message_str(NAME, 100));
end
","Un puits cerclé d'acier bleu et jaune, avec une échelle. Sur le bord, le numéro 47 a été gratté, repeint, puis gratté de nouveau.¦A shaft ringed with blue and yellow steel, with a ladder. On the rim, the number 47 has been scratched off, painted back, and scratched off again.","Une grille ferme le puits, et elle est verrouillée de l'intérieur. Il y a un interphone, contre la paroi.¦A grate closes the shaft, locked from the inside. There's an intercom on the wall.","La serrure cède, avec un petit bruit vexé.¦The lock gives way with an offended little click.","La serrure tient bon. En dessous, quelqu'un tousse discrètement.¦The lock holds. Somebody below coughs discreetly.");
  Raw("BOPUITS","Puits du village",0,null,@"
procedure start;
procedure use_p_proc;
procedure use_obj_on_p_proc;
procedure use_skill_on_p_proc;
procedure description_p_proc;

procedure start begin
end

procedure use_p_proc begin
   script_overrides;
   if (global_var(677) == 1) then display_msg(message_str(NAME, 102));
   else display_msg(message_str(NAME, 101));
end

// La fiole du docteur Corbin.
procedure use_obj_on_p_proc begin
   variable what;
   what := obj_being_used_with;
   if (obj_pid(what) == {FIOLE}) then begin
      script_overrides;
      rm_obj_from_inven(dude_obj, what);
      destroy_object(what);
      set_global_var(677, 1);
      if (global_var(686) < 2) then set_global_var(686, 2);
      set_global_var(0, global_var(0) - 50);
      display_msg(message_str(NAME, 103));
   end
end

procedure description_p_proc begin
   script_overrides;
   display_msg(message_str(NAME, 100));
   if ((global_var(686) == 1) and (get_sfall_global_int(""bocapteu"") == 0)) then display_msg(message_str(NAME, 104));
end

// Le capteur de Corbin, au fond du puits : on le bricole ici, et Corbin y croit ensuite.
procedure use_skill_on_p_proc begin
   variable today;
   if ((action_being_used == 13) and (global_var(686) == 1) and (get_sfall_global_int(""bocapteu"") == 0)) then begin
      script_overrides;
      today := game_time / 864000;
      if (get_sfall_global_int(""bocaptjo"") == today + 1) then display_msg(message_str(NAME, 107));
      else if (is_success(roll_vs_skill(dude_obj, 13, -10))) then begin
         set_sfall_global(""bocapteu"", 1);
         display_msg(message_str(NAME, 105));
      end
      else begin
         set_sfall_global(""bocaptjo"", today + 1);
         display_msg(message_str(NAME, 106));
      end
   end
end
".Replace("{FIOLE}",Dsl.Items["FIOLE"].ToString()),"Le puits de Dernier Boulon. Quelqu'un a gravé \"Bonne eau\" sur la margelle, et quelqu'un d'autre a ajouté \"Bof\".¦Last Bolt's well. Someone has carved \"Good water\" on the rim. Someone else has carved \"Meh\".","L'eau est fraîche. Elle laisse un arrière-goût de métal, et une drôle de bonne humeur.¦The water is cool, with an aftertaste of metal and good cheer.","Tu bois. Tout va bien, et tout ira toujours bien. Tu te demandes pourquoi tu étais en colère, et bientôt tu ne te le demandes même plus.¦You drink. Everything is fine. Everything will always be fine. You wonder why you were angry, then why you were wondering.","Tu vides la fiole dans le puits. L'eau devient bleue pendant une seconde, puis redevient de l'eau. Un oiseau se pose sur la margelle, et il oublie de repartir.¦You empty the vial. The water turns blue for a second, then turns back into water. A bird lands on the rim and forgets to leave.","Au fond, sous l'eau, une petite lumière rouge clignote. Ce doit être le capteur dont Corbin a parlé. En s'y connaissant un peu en réparation, on pourrait lui faire dire autre chose.¦At the bottom, under the water, a little red light is blinking. That must be the sensor Corbin mentioned. Somebody with a knack for repairs could make it say something else.","Tu remontes le capteur au bout de sa chaîne, tu croises deux fils, et la lumière passe au vert. Corbin croira que la fiole est dans le puits.¦You haul the sensor up on its chain and cross two wires, and the light turns green. Corbin will believe the vial is in the well.","Le capteur te glisse des mains et retombe au fond. La lumière est toujours rouge. L'eau est trop trouble, maintenant : tu réessaieras demain.¦The sensor slips out of your hands and drops back to the bottom. The light is still red. The water's too muddy now: try again tomorrow.","L'eau est encore trouble. Il faut attendre demain.¦The water is still muddy. Wait until tomorrow.");
  Raw("BOARCHI","Armoire des archives",0,null,@"
procedure start;
procedure use_p_proc;
procedure use_skill_on_p_proc;
procedure description_p_proc;

procedure start begin
end

// Variable de carte 8 : l'armoire est ouverte.
procedure use_p_proc begin
   if (map_var(8) == 0) then begin
      if (obj_is_carrying_obj_pid(dude_obj, {CLE}) > 0) then begin
         set_map_var(8, 1);
         set_global_var(670, 1);
         display_msg(message_str(NAME, 102));
      end else begin
         script_overrides;
         display_msg(message_str(NAME, 101));
      end
   end
end

procedure use_skill_on_p_proc begin
   if ((map_var(8) == 0) and (action_being_used == 9)) then begin
      script_overrides;
      if (is_success(roll_vs_skill(dude_obj, 9, -20))) then begin
         set_map_var(8, 1);
         set_global_var(670, 1);
         give_exp_points(80);
         display_msg(message_str(NAME, 102));
      end else display_msg(message_str(NAME, 103));
   end
end

procedure description_p_proc begin
   script_overrides;
   display_msg(message_str(NAME, 100));
end
".Replace("{CLE}",Dsl.Items["CLE"].ToString()),"Une armoire fermée à clé. L'étiquette dit : \"Il n'y a rien ici. Merci de ne pas insister.\"¦A locked cabinet. The label says: \"Nothing. Please don't insist.\"","C'est fermé à clé.¦It's locked.","L'armoire s'ouvre. A l'intérieur, il y a beaucoup de poussière et un seul dossier.¦The cabinet opens. There's a lot of dust and a single file.","Le crochet glisse. Cette serrure en a vu d'autres.¦The pick slips. This lock has seen worse.");
  Raw("BOCALEN","Planning des Imprevus",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\n"+Looks(100),"Le planning : \"Lundi, Dernier Boulon (rats). Mardi, Vis-à-Vis côté impair, payé par le côté pair. Mercredi, l'inverse. Jeudi, réunion. Vendredi, incendie (reporté, pluie).\"¦The schedule: \"Monday, Last Bolt (rats). Tuesday, Loggerheads, Odd side, paid by the Even side. Wednesday, vice versa. Thursday, meeting. Friday, fire (postponed, rain).\"");
  Raw("BOAFFIC","Affiches de Vis-a-Vis",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\nprocedure description_p_proc begin\n   script_overrides;\n   if (tile_num(self_obj) < 20800) then display_msg(message_str(NAME, 100));\n   else display_msg(message_str(NAME, 101));\nend\n","Côté pair. L'affiche dit : \"ILS NOUS HAISSENT. SOYONS PLUS FORTS QU'EUX.\"¦Even side. The poster says: \"THEY HATE US. LET US BE STRONGER THAN THEM.\"","Côté impair. L'affiche dit : \"ILS NOUS HAISSENT. SOYONS PLUS FORTS QU'EUX.\" C'est la même écriture.¦Odd side. The poster says: \"THEY HATE US. LET US BE STRONGER THAN THEM.\" The handwriting is the same.");
  Raw("BOCHAPO","Caisses de chapeaux",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\n"+Looks(100),"Des caisses, jusqu'au plafond : \"Vault-Tec. Chapeaux de fête coniques, x 4 000\".¦Crates, up to the ceiling: \"Vault-Tec. Conical party hats, x 4,000\".");
  Raw("BOCROIX","Tombes de Bonne-Entente",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\nprocedure description_p_proc begin\n   script_overrides;\n   display_msg(message_str(NAME, 100 + (tile_num(self_obj) % 7)));\nend\n","\"Berthe. Elle chantait faux et fort.\"¦\"Bertha. She sang loud, and off-key.\"","\"Petit Paul. Il avait trouvé le micro.\"¦\"Little Paul. He was the one who found the microphone.\"","\"Ignace. Me devait douze dollars. C'est oublié.\"¦\"Ignatius. Owed me twelve dollars. Forgiven.\"","\"Clémence. Faisait le pain.\"¦\"Clemence. Made the bread.\"","\"Le vieux Tom. Il laissait sa porte ouverte.\"¦\"Old Tom. Never locked his door.\"","\"Léonie et Jules. On n'a pas voulu les séparer.\"¦\"Leonie and Jules. Didn't seem right to part them.\"","\"Augustine. M'appelait son ami.\"¦\"Augustine. Used to call me her friend.\"");
  Raw("BOTROU","Trous des Rivets",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\nprocedure description_p_proc begin\n   script_overrides;\n   if ((global_var(654) == 5) or (global_var(654) == 3)) then display_msg(message_str(NAME, 103));\n   else display_msg(message_str(NAME, 100 + (tile_num(self_obj) % 3)));\nend\n","\"Raymond. Parti trop tôt.\" Le trou est vide. Raymond est parti deux fois.¦\"Raymond. Gone too soon.\" The hole is empty. Raymond left twice.","\"Ici repose Tobias.\" Non.¦\"Here lies Tobias.\" No, he doesn't.","\"A notre mère, pour toujours.\" Il y a des traces de brouette.¦\"To our mother, forever.\" There are wheelbarrow tracks.","La terre est bien tassée. Il y a vraiment quelqu'un dessous, et Anselme a l'air content.¦The earth is packed down. There's somebody under it, and Anselme looks pleased.");
  Raw("BOTOMBE","Tombes de Bonne-Entente",0,null,@"
procedure start;
procedure use_p_proc;
procedure use_obj_on_p_proc;
procedure description_p_proc;

procedure start begin
end

procedure use_p_proc begin
   script_overrides;
   display_msg(message_str(NAME, 101));
end

procedure use_obj_on_p_proc begin
   script_overrides;
   if (obj_pid(obj_being_used_with) == 289) then begin
      set_global_var(0, global_var(0) - 5);
      display_msg(message_str(NAME, 102));
   end else display_msg(message_str(NAME, 101));
end

procedure description_p_proc begin
   script_overrides;
   display_msg(message_str(NAME, 100));
end
","La terre est tassée avec soin. Quelqu'un vient y balayer les feuilles.¦The earth has been carefully packed down. Somebody comes here to sweep the leaves.","Tu regardes la tombe. Elle ne te demande aucun service, ce qui est rare, par ici.¦You look at the grave. It asks nothing of you, which is rare.","Tu donnes deux coups de pelle. En dessous, il y a exactement ce à quoi tu pensais. Tu rebouches le trou en sifflotant, pour te donner une contenance.¦You dig for a minute. Underneath is exactly what you thought. You fill the hole back in and whistle a little, to look natural.");
 }
}
