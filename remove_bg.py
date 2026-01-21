from rembg import remove
from PIL import Image
input_path = "abc.jpeg"
out_path = "abc.png"
inp = Image.open(input_path)
output = remove(inp)
output.save(out_path)
Image.open(out_path)