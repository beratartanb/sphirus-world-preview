# c_outfit18.py (in memory; run by w_save18b before the pawn save): round 18 reference outfits 6-8 in the BP_HybridA_Player CDO tables.
#  6 "01 / evde sabah"     : olive rib tank + brown lounge shorts, barefoot
#  7 "02 / veranda"        : burgundy tank + open cream linen shirt (GR_Outer) + denim shorts + brown slip-ons (GR_Feet)
#  8 "03 / aksam rahatligi": oatmeal off-shoulder knit + olive lounge pants + cream socks (GR_Feet)
import unreal as u
D18 = '/Game/Sphirus/CharacterLab/B127_20261127/Garments/'; L18 = lambda n: u.load_asset(D18 + n) if n else None
c18 = u.get_default_object(u.load_asset('/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player').generated_class())
def tab(k, n=6): return list(c18.get_editor_property(k))[:n]
top = tab('GR_OutfitTop'); low = tab('GR_OutfitLow'); body = tab('GR_OutfitBody'); belt = tab('GR_OutfitBelt'); under = tab('GR_OutfitUnder')
top += [L18('SKM_Sph_S8Tank_Olive_B127'), L18('SKM_Sph_S8Tank_Burgundy_B127'), L18('SKM_Sph_KnitTop_B127')]
low += [L18('SKM_Sph_CuffedShorts_Brown_B127'), L18('SKM_Sph_CuffedShorts_Denim_B127'), L18('SKM_Sph_LoungePants_B127')]
body += [body[0], body[0], body[0]]; belt += [False, False, False]; under += [False, False, False]
outer = [None] * 7 + [L18('SKM_Sph_Shirt_B127'), None]; feet = [None] * 7 + [L18('SKM_Sph_SlipOns_B127'), L18('SKM_Sph_Socks_B127')]
for k, v in (('GR_OutfitTop', top), ('GR_OutfitLow', low), ('GR_OutfitBody', body), ('GR_OutfitBelt', belt), ('GR_OutfitUnder', under), ('GR_OutfitOuter', outer), ('GR_OutfitFeet', feet)):
    c18.set_editor_property(k, v)
print('OUTFIT18 tables', {k: len(c18.get_editor_property(k)) for k in ('GR_OutfitTop', 'GR_OutfitLow', 'GR_OutfitOuter', 'GR_OutfitFeet')}, [x.get_name() if x else None for x in c18.get_editor_property('GR_OutfitOuter')][-2:])
