import shutil
import os

src_dir = r"C:\Users\bhavi\.gemini\antigravity\brain\6fb89349-5192-48ac-a9ea-5117c7607833"
dest_dir = r"C:\Users\bhavi\.gemini\antigravity\scratch\datapulse-ai\presentation"

os.makedirs(dest_dir, exist_ok=True)

# Find the images
arch_img = None
wire_img = None

for file in os.listdir(src_dir):
    if file.startswith("architecture_diagram") and file.endswith(".png"):
        arch_img = os.path.join(src_dir, file)
    if file.startswith("wireframe_mockup") and file.endswith(".png"):
        wire_img = os.path.join(src_dir, file)

if arch_img:
    shutil.copy(arch_img, os.path.join(dest_dir, "architecture_diagram.png"))
    print(f"Copied {arch_img} to destination as architecture_diagram.png")
else:
    print("Architecture diagram not found in src_dir")

if wire_img:
    shutil.copy(wire_img, os.path.join(dest_dir, "wireframe_mockup.png"))
    print(f"Copied {wire_img} to destination as wireframe_mockup.png")
else:
    print("Wireframe mockup not found in src_dir")
