import sys, shutil
from gradio_client import Client, handle_file
img, prompt, out, dur = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
neg = "knife, cutting, sliced, cut in half, cross-section, burger interior, opened burger, lifted bun, cheese strings, cheese web, pink meat, rare meat, red meat, raw meat, undercooked, bare hands, skin-colored hands, second burger, two burgers, extra burger, static, frozen, blurry, text, subtitles, watermark, logo, extra burgers, duplicate, deformed hands, extra fingers, cartoon, painting, low quality, jpeg artifacts"
c = Client('zerogpu-aoti/wan2-2-fp8da-aoti-faster', verbose=False)
v, seed = c.predict(handle_file(img), prompt, 6, neg, dur, 1, 1, 42, True, api_name="/generate_video")
p = v['video'] if isinstance(v, dict) else v
shutil.copy(p, out); print("OK", out, seed)
