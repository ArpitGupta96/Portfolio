from PIL import Image

# Open the image
img = Image.open('Gemini_Generated_Image_uio330uio330uio3.png')

# Get dimensions
width, height = img.size

# Calculate half dimensions
half_width = width // 2
half_height = height // 2

# Crop top-left quadrant
top_left = img.crop((0, 0, half_width, half_height))
top_left.save('image1.png')

# Crop top-right quadrant
top_right = img.crop((half_width, 0, width, half_height))
top_right.save('image2.png')

# Crop bottom-left quadrant
bottom_left = img.crop((0, half_height, half_width, height))
bottom_left.save('image3.png')

# Crop bottom-right quadrant
bottom_right = img.crop((half_width, half_height, width, height))
bottom_right.save('image4.png')

print("Image cropped into 4 parts: image1.png, image2.png, image3.png, image4.png")