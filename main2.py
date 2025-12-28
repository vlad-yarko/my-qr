import qrcode
from PIL import Image

# Data to encode
data = "https://art-line-mukachevo.vercel.app"

# Create QR with high error correction
qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

qr.add_data(data)
qr.make(fit=True)

qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGBA")

# Open logo image
logo = Image.open("logo.png").convert("RGBA")

# Resize logo (important!)
qr_width, qr_height = qr_img.size
logo_size = qr_width // 4   # logo = 1/4 of QR size
logo = logo.resize((logo_size, logo_size))

# Calculate position (center)
pos = (
    (qr_width - logo_size) // 2,
    (qr_height - logo_size) // 2
)

# Paste logo into QR
qr_img.paste(logo, pos, mask=logo)

# Save result
qr_img.save("qr_with_logo.png")
