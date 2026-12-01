# anat_rec.py (exec'd inside the editor): per-frame recorder of the driver (UEFN) and the visible (MetaHuman) skeleton + state.
# AR.start(label, pvars=[...], avars=[...], bvars=[...]) / AR.stop() -> Saved/UE59Work/anat/rec/<label>.json
# Rows: t, capsule xyz/yaw, vel, mode, crouch, montage, per bone world pos for D (driver) and V (visible), hand/foot rotations (quat).
import unreal as u, json, os
BONES = ['root', 'pelvis', 'spine_03', 'spine_05', 'neck_01', 'head', 'clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r', 'lowerarm_l', 'lowerarm_r',
         'hand_l', 'hand_r', 'middle_01_l', 'middle_01_r', 'middle_03_l', 'middle_03_r', 'thigh_l', 'thigh_r', 'calf_l', 'calf_r', 'foot_l', 'foot_r', 'ball_l', 'ball_r',
         'ik_foot_l', 'ik_foot_r', 'ik_hand_l', 'ik_hand_r']
ROTB = ['hand_l', 'hand_r', 'foot_l', 'foot_r', 'pelvis', 'spine_05', 'head', 'lowerarm_l', 'lowerarm_r']
class _AR:
    h = None; rows = None
    def start(self, label, pvars=(), avars=(), bvars=(), cvars=()):
        self.stop(); self.label = label; self.cv = list(cvars); self.rows = []; self.pv = list(pvars); self.av = list(avars); self.bv = list(bvars); self.err = None
        self.h = u.register_slate_post_tick_callback(self.tick)
    def tick(self, dt):
        try:
            w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world()
            if not w: return
            p = u.GameplayStatics.get_player_pawn(w, 0)
            if not p: return
            D = p.get_editor_property('mesh'); V = [c for c in p.get_components_by_class(u.SkeletalMeshComponent) if c.get_name() == 'Manny'][0]
            cm = p.get_editor_property('character_movement'); l = p.get_actor_location(); v = p.get_velocity(); m = p.get_current_montage()
            r = {'t': u.GameplayStatics.get_time_seconds(w), 'dt': dt, 'c': [l.x, l.y, l.z], 'yaw': p.get_actor_rotation().yaw, 'v': [v.x, v.y, v.z],
                 'mode': str(cm.get_editor_property('movement_mode')).split('.')[-1].split(':')[0], 'cr': bool(cm.is_crouching()), 'mont': m.get_name() if m else '',
                 'hh': p.get_editor_property('capsule_component').get_scaled_capsule_half_height()}
            ai0 = D.get_anim_instance(); r['mpos'] = ai0.montage_get_position(m) if m else -1.0
            ct = D.get_world_transform(); r['ct'] = [ct.translation.x, ct.translation.y, ct.translation.z, ct.rotation.x, ct.rotation.y, ct.rotation.z, ct.rotation.w]
            for tag, comp in (('D', D), ('V', V)):
                o = {}
                for b in BONES:
                    if tag == 'V' and b.startswith('ik_'): continue
                    q = comp.get_socket_location(b); o[b] = [round(q.x, 2), round(q.y, 2), round(q.z, 2)]
                r[tag] = o; ro = {}
                for b in ROTB:
                    q = comp.get_socket_quaternion(b); ro[b] = [round(q.x, 4), round(q.y, 4), round(q.z, 4), round(q.w, 4)]
                r[tag + 'r'] = ro
            pcm = u.GameplayStatics.get_player_camera_manager(w, 0)
            if pcm:
                cl = pcm.get_camera_location(); cr = pcm.get_camera_rotation(); r['cam'] = [cl.x, cl.y, cl.z, cr.pitch, cr.yaw, cr.roll, pcm.get_fov_angle()]
            if getattr(self, 'cv', None):
                cc = [c for c in p.get_components_by_class(u.ActorComponent) if c.get_name() == 'SphCamera']
                if cc: r['cv'] = {k: self._g(cc[0], k) for k in self.cv}
            if self.pv: r['p'] = {k: self._g(p, k) for k in self.pv}
            if self.av:
                ai = D.get_anim_instance(); r['a'] = {k: self._g(ai, k) for k in self.av}
            if self.bv:
                bi = V.get_anim_instance(); r['b'] = {k: self._g(bi, k) for k in self.bv}
            self.rows.append(r)
        except Exception as e:
            self.err = repr(e)
    def _g(self, o, k):
        try:
            x = o.get_editor_property(k)
            if isinstance(x, (int, float, bool, str)): return x
            if isinstance(x, u.Vector): return [x.x, x.y, x.z]
            if isinstance(x, u.Rotator): return [x.roll, x.pitch, x.yaw]
            return x.get_name() if hasattr(x, 'get_name') else str(x)[-60:]
        except Exception as e: return 'ERR'
    def stop(self):
        if self.h is not None:
            u.unregister_slate_post_tick_callback(self.h); self.h = None
            d = u.Paths.project_saved_dir() + 'UE59Work/anat/rec/'; os.makedirs(d, exist_ok=True)
            json.dump({'label': self.label, 'err': self.err, 'rows': self.rows}, open(d + self.label + '.json', 'w'))
            return len(self.rows), self.err
import builtins
if getattr(builtins, 'AR', None): builtins.AR.stop()
builtins.AR = _AR()
