"""Builds and renders a 3D animation from a JSON plan, with Blender only (no generative video).

Run:  blender -b -P escena.py -- plan.json salida/ [--cuadro N] [--muestra]
  --cuadro N  renders only frame N to salida/cuadro-N.png (cover, quick check)
  --muestra   half resolution, for fast drafts
The plan format is documented in ../SKILL.md («Plan»)."""
import bpy, json, math, os, sys

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if len(argv) < 2:
    sys.exit("uso: blender -b -P escena.py -- plan.json salida/ [--cuadro N] [--muestra]")
plan = json.load(open(argv[0], encoding="utf-8"))
out = os.path.abspath(argv[1]); os.makedirs(out, exist_ok=True)
cuadro = int(argv[argv.index("--cuadro") + 1]) if "--cuadro" in argv else None
muestra = "--muestra" in argv


def rgb(h, a=1.0):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [a]   # sRGB → linear


# ---------- scene ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
fps = int(plan.get("fps", 30)); sc.render.fps = fps
sc.frame_start, sc.frame_end = 1, max(1, round(float(plan.get("segundos", 8)) * fps))
vertical = plan.get("formato", "vertical") == "vertical"
sc.render.resolution_x, sc.render.resolution_y = (1080, 1920) if vertical else (1920, 1080)
sc.render.resolution_percentage = 50 if muestra else 100
for eng in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
    try:
        sc.render.engine = eng; break
    except TypeError:
        pass
try:
    sc.view_settings.view_transform = "Standard"   # flat, faithful colors for a toon look
except TypeError:
    pass

mundo = bpy.data.worlds.new("Fondo"); sc.world = mundo; mundo.use_nodes = True
bg = mundo.node_tree.nodes.get("Background")
bg.inputs[0].default_value = rgb(plan.get("fondo", "#1b1035")); bg.inputs[1].default_value = 1.0


def material(nombre, color, toon=True, tipo=None, brillo=6.0):
    """tipo: toon (cel shading) · pbr · metal · vidrio · neon (emits light). `toon` kept for old plans."""
    tipo = tipo or ("toon" if toon else "pbr")
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    salida = nt.nodes.new("ShaderNodeOutputMaterial")
    if tipo == "neon":
        emi = nt.nodes.new("ShaderNodeEmission"); emi.inputs[0].default_value = rgb(color); emi.inputs[1].default_value = float(brillo)
        nt.links.new(emi.outputs[0], salida.inputs[0]); return m
    if tipo in ("metal", "vidrio"):
        p = nt.nodes.new("ShaderNodeBsdfPrincipled"); p.inputs["Base Color"].default_value = rgb(color)
        if tipo == "metal":
            p.inputs["Metallic"].default_value = 1.0; p.inputs["Roughness"].default_value = 0.22
        else:
            for k in ("Transmission Weight", "Transmission"):
                if k in p.inputs: p.inputs[k].default_value = 1.0; break
            p.inputs["Roughness"].default_value = 0.04; p.inputs["IOR"].default_value = 1.45
        nt.links.new(p.outputs[0], salida.inputs[0]); return m
    if tipo == "toon":   # cel shading: diffuse → shader-to-RGB → 3-step ramp tinted with the color
        dif = nt.nodes.new("ShaderNodeBsdfDiffuse"); s2r = nt.nodes.new("ShaderNodeShaderToRGB")
        rampa = nt.nodes.new("ShaderNodeValToRGB"); rampa.color_ramp.interpolation = "CONSTANT"
        base = rgb(color); sombra = [c * 0.45 for c in base[:3]] + [1]; luz = [min(1, c * 1.25 + 0.05) for c in base[:3]] + [1]
        e = rampa.color_ramp.elements; e[0].position, e[0].color = 0.0, sombra; e[1].position, e[1].color = 0.35, base
        e.new(0.8).color = luz
        emi = nt.nodes.new("ShaderNodeEmission")
        nt.links.new(dif.outputs[0], s2r.inputs[0]); nt.links.new(s2r.outputs[0], rampa.inputs[0])
        nt.links.new(rampa.outputs[0], emi.inputs[0]); nt.links.new(emi.outputs[0], salida.inputs[0])
    else:
        p = nt.nodes.new("ShaderNodeBsdfPrincipled"); p.inputs["Base Color"].default_value = rgb(color)
        p.inputs["Roughness"].default_value = 0.45; nt.links.new(p.outputs[0], salida.inputs[0])
    return m


PRIM = {"cubo": lambda: bpy.ops.mesh.primitive_cube_add(size=1),
        "esfera": lambda: bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, segments=48, ring_count=24),
        "cilindro": lambda: bpy.ops.mesh.primitive_cylinder_add(radius=0.5, depth=1, vertices=48),
        "cono": lambda: bpy.ops.mesh.primitive_cone_add(radius1=0.5, depth=1, vertices=48),
        "toro": lambda: bpy.ops.mesh.primitive_torus_add(major_radius=0.5, minor_radius=0.15),
        "plano": lambda: bpy.ops.mesh.primitive_plane_add(size=1)}


def clave(ob, k, t):
    f = 1 + round(float(k.get("t", 0)) * fps)
    for prop, attr in (("pos", "location"), ("escala", "scale"), ("rot", "rotation_euler")):
        if prop in k:
            v = k[prop]
            setattr(ob, attr, [math.radians(x) for x in v] if prop == "rot" else v)
            ob.keyframe_insert(attr, frame=f)


def suavizar(ob):   # ease-in-out on every key
    ad = ob.animation_data
    if not ad or not ad.action:
        return
    curvas = getattr(ad.action, "fcurves", None)
    if curvas is None:   # Blender 5 layered actions
        curvas = [fc for l in ad.action.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
    for fc in curvas:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"; kp.easing = "AUTO"


paleta = plan.get("paleta") or ["#ff3d5a", "#ff9f1c", "#2ec4b6", "#f7f7ff"]
for i, o in enumerate(plan.get("objetos", [])):
    if o.get("tipo") == "toro" and o.get("grosor"):   # thin neon rings: minor radius relative to a 0.5 major radius
        bpy.ops.mesh.primitive_torus_add(major_radius=0.5, minor_radius=float(o["grosor"]), major_segments=96, minor_segments=24)
    else:
        PRIM.get(o.get("tipo", "cubo"), PRIM["cubo"])()
    ob = bpy.context.active_object; ob.name = o.get("nombre", f"obj{i}")
    ob.location = o.get("pos", [0, 0, 0]); ob.scale = o.get("escala", [1, 1, 1])
    ob.rotation_euler = [math.radians(x) for x in o.get("rot", [0, 0, 0])]
    if o.get("suave", True) and o.get("tipo") in ("esfera", "cilindro", "cono", "toro"):
        bpy.ops.object.shade_smooth()
    if o.get("bisel") and o.get("tipo") == "cubo":
        b = ob.modifiers.new("Bisel", "BEVEL"); b.width = float(o["bisel"]); b.segments = 3
    ob.data.materials.append(material(ob.name, o.get("color", paleta[i % len(paleta)]), o.get("toon", True), o.get("material"), o.get("brillo", 6.0)))
    if o.get("padre") and o["padre"] in bpy.data.objects:   # follows its parent (e.g. a logo glued to a moving screen)
        pa = bpy.data.objects[o["padre"]]; ob.parent = pa; ob.matrix_parent_inverse = pa.matrix_world.inverted()
    for k in o.get("anim", []):
        clave(ob, k, fps)
    suavizar(ob)

for i, t in enumerate(plan.get("texto", [])):
    bpy.ops.object.text_add(location=t.get("pos", [0, 0, 2]))
    ob = bpy.context.active_object; ob.data.body = t["cuerpo"]; ob.data.align_x = "CENTER"
    ob.data.size = float(t.get("tam", 0.6)); ob.data.extrude = float(t.get("grosor", 0.05))
    ob.rotation_euler = [math.radians(x) for x in t.get("rot", [90, 0, 0])]
    ob.data.materials.append(material(f"texto{i}", t.get("color", "#ffffff"), True, t.get("material"), t.get("brillo", 4.0)))
    for k in t.get("anim", []):
        clave(ob, k, fps)
    suavizar(ob)

# ---------- optional reflective floor ----------
if plan.get("suelo"):
    sl = plan["suelo"]; bpy.ops.mesh.primitive_plane_add(size=float(sl.get("tam", 60)), location=(0, 0, float(sl.get("z", -0.85))))
    piso = bpy.context.active_object; piso.name = "Suelo"
    mp = bpy.data.materials.new("Suelo"); mp.use_nodes = True; pb = mp.node_tree.nodes.get("Principled BSDF")
    pb.inputs["Base Color"].default_value = rgb(sl.get("color", "#08070d")); pb.inputs["Roughness"].default_value = float(sl.get("rugosidad", 0.12))
    piso.data.materials.append(mp)

# ---------- render options: realistic look, raytraced reflections, motion blur ----------
ro = plan.get("render", {})
if ro.get("realista"):
    for vt in ("AgX", "Filmic"):
        try:
            sc.view_settings.view_transform = vt; break
        except TypeError:
            pass
    try:
        sc.view_settings.look = ro.get("look", "AgX - Medium High Contrast")
    except TypeError:
        pass
if hasattr(sc, "eevee"):
    for attr in ("use_raytracing", "use_ssr"):
        if hasattr(sc.eevee, attr): setattr(sc.eevee, attr, bool(ro.get("reflejos", True)))
    if hasattr(sc.eevee, "taa_render_samples"): sc.eevee.taa_render_samples = int(ro.get("muestras", 48))
sc.render.use_motion_blur = bool(ro.get("motion_blur", False))

# ---------- three-point lighting ----------
for nombre, pos, energia in (("Clave", (4, -4, 6), 900), ("Relleno", (-5, -3, 3), 300), ("Contra", (0, 5, 5), 600)):
    bpy.ops.object.light_add(type="AREA", location=pos); luz = bpy.context.active_object
    luz.name = nombre; luz.data.energy = energia * float(plan.get("luz", 1.0)); luz.data.size = 4
    if hasattr(luz, "visible_glossy"): luz.visible_glossy = False   # no light panels mirrored on glossy floors
    c = luz.constraints.new("TRACK_TO"); c.track_axis, c.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
    bpy.ops.object.empty_add(location=(0, 0, 0)); c.target = bpy.context.active_object

# ---------- camera: keyed shots + a target the camera always looks at ----------
cam_plan = plan.get("camara", {}).get("planos") or [{"t": 0, "pos": [0, -9, 3], "mira": [0, 0, 1], "lente": 50}]
bpy.ops.object.empty_add(location=cam_plan[0].get("mira", [0, 0, 0])); mira = bpy.context.active_object; mira.name = "Mira"
bpy.ops.object.camera_add(location=cam_plan[0]["pos"]); cam = bpy.context.active_object; sc.camera = cam
tr = cam.constraints.new("TRACK_TO"); tr.target = mira; tr.track_axis, tr.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
for p in cam_plan:
    f = 1 + round(float(p.get("t", 0)) * fps)
    cam.location = p["pos"]; cam.keyframe_insert("location", frame=f)
    mira.location = p.get("mira", [0, 0, 0]); mira.keyframe_insert("location", frame=f)
    cam.data.lens = float(p.get("lente", 50)); cam.data.keyframe_insert("lens", frame=f)
for ob in (cam, mira):
    suavizar(ob)
if plan.get("camara", {}).get("desenfoque"):   # depth of field focused on the look-at target
    cam.data.dof.use_dof = True; cam.data.dof.focus_object = mira; cam.data.dof.aperture_fstop = float(plan["camara"]["desenfoque"])

# ---------- render ----------
if cuadro is not None:
    sc.frame_set(cuadro); sc.render.image_settings.file_format = "PNG"
    sc.render.filepath = os.path.join(out, f"cuadro-{cuadro}.png"); bpy.ops.render.render(write_still=True)
else:
    sc.render.image_settings.file_format = "PNG"
    sc.render.filepath = os.path.join(out, "cuadros", "f_"); bpy.ops.render.render(animation=True)
print("LISTO", out)
