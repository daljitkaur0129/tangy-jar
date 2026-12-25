"""Small 3D models of every piece for the website"""
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); from kit import *
clear(); m, N, L = nodes('v'); a = N.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; L.new(a.outputs[0], N['Principled BSDF'].inputs[0])
P = {'mango': mango_chunk(9), 'lemon': lemon_wedge(14), 'green': chilli(0.95, 0.105, 0.28, nu=16, nv=9), 'red': chilli(0.86, 0.15, 0.2, '#a5140d', '#7c0c08', nu=16, nv=10), 'garlic': clove(12, 11), 'carrot': carrot(5), 'gobhi': gobhi(3), 'turnip': turnip(9), 'grated': shred(4), 'amla': amla(14, 24), 'rawmango': raw_mango(22, 26), 'wholelemon': lemon(20, 24), 'lemonhalf': lemon_half(26, 54), 'bulb': bulb(24, 45), 'bigcarrot': big_carrot(30, 14)}
for k, v in P.items(): put(mesh(k, *outward(v), m), name=k)
bpy.ops.export_scene.gltf(filepath=__import__('os').path.abspath('out/pieces.glb'), export_format='GLB', export_vertex_color='ACTIVE' , export_all_vertex_colors=False, export_materials='NONE', export_texcoords=False, export_yup=True)
