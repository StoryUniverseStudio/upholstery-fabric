"""Rebuilds Upholstery fabric.blend. Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

The materials use no pictures. The weave is worked out yarn by yarn. Change the settings in LOOKS. Don't edit the .blend file by hand.
"""
import bpy, os
NAME = 'Upholstery fabric'
#        name: yarn one, yarn two, fleck
LOOKS = {'Green woven fabric': ((.014, .062, .036), (.006, .030, .020), (.080, .120, .070)),
         'Navy woven fabric': ((.014, .024, .080), (.007, .010, .032), (.090, .100, .160)),
         'Burgundy woven fabric': ((.095, .013, .022), (.040, .006, .012), (.170, .070, .060)),
         'Charcoal woven fabric': ((.040, .040, .043), (.014, .014, .016), (.130, .130, .130)),
         'Grey woven fabric': ((.200, .200, .205), (.095, .097, .102), (.360, .360, .350)),
         'Brown woven fabric': ((.125, .078, .046), (.045, .026, .016), (.260, .185, .115))}
ATTRIBUTES = ('wear', 'cavity', 'grime', 'damp')
SETTINGS = (('Yarn one', 'Color', (.014, .062, .036, 1)), ('Yarn two', 'Color', (.006, .03, .02, 1)), ('Fleck', 'Color', (.08, .12, .07, 1)), ('Flecks', 'Float', .25), ('Fuzz', 'Float', .4), ('Pilling', 'Float', .2), ('Stains', 'Float', .15), ('Fading', 'Float', .2))


class Shade:   # short names for shader nodes
    def __init__(self, t): self.t, self.n = t, 0
    def N(self, kind, **k):
        n = self.t.nodes.new(kind); n.location = ((self.n % 14) * 190, -(self.n // 14) * 330); self.n += 1; [setattr(n, a, b) for a, b in k.items()]; return n
    def put(self, v, s): self.t.links.new(v, s) if hasattr(v, 'links') else setattr(s, 'default_value', v)
    def m(self, op, *a, clamp=False):
        n = self.N('ShaderNodeMath', operation=op, use_clamp=clamp); [self.put(v, n.inputs[i]) for i, v in enumerate(a)]; return n.outputs[0]
    def add(self, *a): return a[0] if len(a) == 1 else self.m('ADD', a[0], self.add(*a[1:]))
    def mul(self, *a): return a[0] if len(a) == 1 else self.m('MULTIPLY', a[0], self.mul(*a[1:]))
    def cl(self, v): return self.m('ADD', v, 0., clamp=True)
    def ramp(self, v, a, b, lo=0., hi=1.): n = self.N('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); [self.put(x, n.inputs[i]) for i, x in enumerate((v, a, b, lo, hi))]; return n.outputs[0]
    def at(self, p, scale): n = self.N('ShaderNodeVectorMath', operation='MULTIPLY'); self.put(p, n.inputs[0]); n.inputs[1].default_value = scale if isinstance(scale, tuple) else (scale,) * 3; return n.outputs[0]
    def noise(self, p, scale, detail=3., rough=.55): n = self.N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.; n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough; self.put(self.at(p, scale), n.inputs['Vector']); return n.outputs[0]
    def cells(self, p, scale, feature='F1'): n = self.N('ShaderNodeTexVoronoi', feature=feature); n.inputs['Scale'].default_value = 1.; self.put(self.at(p, scale), n.inputs['Vector']); return n
    def mix(self, f, a, b, kind='MIX'):
        n = self.N('ShaderNodeMix', data_type='RGBA', blend_type=kind); self.put(f, n.inputs[0]); c = [s for s in n.inputs if s.type == 'RGBA']; [self.put(v if hasattr(v, 'links') else (*v, 1.), s) for v, s in zip((a, b), c)]; return next(o for o in n.outputs if o.type == 'RGBA')


def group():
    g = bpy.data.node_groups.new(NAME, 'ShaderNodeTree'); I = g.interface
    for n, t, d in SETTINGS:
        s = I.new_socket(n, in_out='INPUT', socket_type='NodeSocket' + t); s.default_value = d
        if t == 'Float': s.min_value, s.max_value, s.subtype = 0., 1., 'FACTOR'
    for n, t in (('Colour', 'Color'), ('Roughness', 'Float'), ('Normal', 'Vector')): I.new_socket(n, in_out='OUTPUT', socket_type='NodeSocket' + t)
    q = Shade(g); gi = q.N('NodeGroupInput').outputs; out = q.N('NodeGroupOutput'); at = {a: q.N('ShaderNodeAttribute', attribute_name=a).outputs['Fac'] for a in ATTRIBUTES}
    uv = q.N('ShaderNodeUVMap', uv_map='UVMap').outputs[0]; ob = q.N('ShaderNodeObjectInfo').outputs['Random']; pick = lambda k: q.m('FRACT', q.mul(ob, k)); part = lambda a, b: q.mul(q.add(a, -.5), b)
    x = q.N('ShaderNodeSeparateXYZ'); q.put(uv, x.inputs[0]); u, v = x.outputs[0], x.outputs[1]
    def vec(*a): n = q.N('ShaderNodeCombineXYZ'); [q.put(w, n.inputs[i]) for i, w in enumerate(a)]; return n.outputs[0]
    p = vec(q.add(u, q.mul(ob, 37.)), q.add(v, q.mul(ob, 13.)), q.mul(ob, 11.))
    # two sets of yarns, 1.3 mm apart, going over and under each other
    K = 1 / .0013; wob = lambda k: part(q.noise(p, k, 2.), .00045); a, b = q.mul(q.add(u, wob((60., 260., 1.))), K), q.mul(q.add(v, wob((260., 60., 3.))), K); i, j = q.m('FLOOR', a), q.m('FLOOR', b); over = q.m('GREATER_THAN', q.m('FLOORED_MODULO', q.add(i, j), 2.), .5); hump = lambda w: q.m('ABSOLUTE', q.m('SINE', q.mul(w, 3.14159)))
    warp = q.mul(q.m('POWER', hump(a), .6), q.add(.35, q.mul(hump(b), .65))); weft = q.mul(q.m('POWER', hump(b), .6), q.add(.35, q.mul(hump(a), .65))); pickw = lambda x, y: q.add(q.mul(over, x), q.mul(q.add(1., q.mul(over, -1.)), y)); weave = pickw(warp, weft)
    def rand(k, o): n = q.N('ShaderNodeTexWhiteNoise', noise_dimensions='2D'); q.put(vec(k, o, 0.), n.inputs['Vector']); return n.outputs[0]
    streak = pickw(rand(i, 3.), rand(j, 7.)); slub = q.ramp(pickw(q.noise(vec(q.mul(i, 7.31), q.mul(v, 170.), 3.), 1., 2.), q.noise(vec(q.mul(u, 170.), q.mul(j, 7.31), 9.), 1., 2.)), .54, .70); fibre = pickw(q.noise(p, (9000., 1500., 1.), 2.), q.noise(p, (1500., 9000., 1.), 2.))
    wide, mid, fine = q.noise(p, 4., 3.), q.noise(p, 45., 4., .6), q.noise(p, 2600., 2.); pill = q.mul(q.ramp(q.cells(p, 210.).outputs['Distance'], .20, .06), q.ramp(q.add(q.noise(p, 14., 2.), q.mul(at['wear'], .25)), .56, .68), gi['Pilling'])
    col = q.mix(pickw(q.mul(streak, .55), q.add(.45, q.mul(streak, .55))), gi['Yarn one'], gi['Yarn two']); col = q.mix(q.mul(slub, gi['Flecks'], q.add(1.1, part(fibre, 2.4))), col, gi['Fleck']); col = q.mix(q.cl(q.add(.75, q.mul(weave, -1.15))), col, q.mix(.75, gi['Yarn two'], (.0, .0, .0))); col = q.mix(q.cl(q.mul(part(fibre, 1.), .9)), col, gi['Fleck'])
    fade = q.N('ShaderNodeHueSaturation'); fade.inputs['Hue'].default_value = .5; q.put(q.add(1., q.mul(gi['Fading'], q.ramp(wide, .35, .7), -.4)), fade.inputs['Saturation']); q.put(q.add(1., q.mul(gi['Fading'], q.ramp(wide, .35, .7), .5), q.mul(at['wear'], .18), part(mid, .15)), fade.inputs['Value']); q.put(col, fade.inputs['Color']); col = fade.outputs[0]
    edge = q.noise(p, 7., 5., .55); pool = q.mul(q.ramp(edge, .60, .64), q.ramp(q.noise(p, 2.1, 1.), .48, .60), gi['Stains']); col = q.mix(q.mul(pool, .6), col, q.mix(.5, gi['Yarn two'], (.05, .034, .02))); col = q.mix(q.mul(pill, .5), col, gi['Fleck']); dirt = q.cl(q.add(q.mul(at['cavity'], .7), q.mul(at['grime'], q.add(.3, q.mul(mid, .8))))); col = q.mix(q.mul(dirt, .8), col, (.045, .038, .030)); col = q.mix(q.mul(at['damp'], .6), col, (0., 0., 0.))
    flat = q.add(1., q.mul(at['wear'], -.45)); high = q.add(q.mul(weave, flat, .00042), q.mul(fibre, .00011), q.mul(fine, gi['Fuzz'], .00006), q.mul(pill, .0006)); n = q.N('ShaderNodeBump'); n.inputs['Strength'].default_value = .9; n.inputs['Distance'].default_value = 1.; q.put(high, n.inputs['Height'])
    for i_, w in enumerate((col, q.cl(q.add(.86, q.mul(at['wear'], -.12), q.mul(at['damp'], -.3))), n.outputs[0])): q.put(w, out.inputs[i_])
    return g


def build():
    g = group()
    for name, vals in LOOKS.items():
        m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; bs = t.nodes['Principled BSDF']; n = t.nodes.new('ShaderNodeGroup'); n.node_tree = g; n.name = n.label = NAME; n.location = (-320, 200); m.diffuse_color = (*vals[0], 1)
        for s, w in zip(n.inputs, vals): s.default_value = (*w, 1) if isinstance(w, tuple) else w
        for s, d in zip(n.outputs, ('Base Color', 'Roughness', 'Normal')): t.links.new(s, bs.inputs[d])
        bs.inputs['Sheen Weight'].default_value = .06; bs.inputs['Sheen Roughness'].default_value = .45; bs.inputs['Specular IOR Level'].default_value = .25
        m.asset_mark(); m.use_fake_user = True


if __name__ == '__main__':
    HERE = os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); build(); bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(os.environ.get('OUT', os.path.dirname(HERE)), NAME + '.blend'), compress=True)
