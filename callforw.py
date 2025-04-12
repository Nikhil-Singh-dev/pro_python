import qrcode

# USSD code jo call forwarding set karta hai
def call_forwarding(diller):
    return "*21*" + diller + "#"

    
diller_number = "8604325848"
use_code = call_forwarding(diller_number)


# QR code object banayein
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

# Data add karein
qr.add_data(use_code)
qr.make(fit=True)

# Image generate karein
img = qr.make_image(fill='black', back_color='white')

# Image save karein
img.save("call_forwarding_qr.png")
