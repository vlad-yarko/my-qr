import qrcode

# The data you want to encode
data = "https://art-line-mukachevo.vercel.app"

# Create QR code object
qr = qrcode.QRCode(
    version=1,  # controls size, 1 is small, 40 is large
    # error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,  # size of each box in pixels
    border=4,  # thickness of the border
)

qr.add_data(data)
qr.make(fit=True)

# Create an image
img = qr.make_image(fill_color="black", back_color="white")

# Save to file
img.save("my_qr_code1.png")
