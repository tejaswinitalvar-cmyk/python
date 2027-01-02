# QR Code Generator using python programming language 

import qrcode

print("===== QR CODE GENERATOR =====")

data = input("Enter text or website URL: ")

if data.strip():
    qr = qrcode.make(data)

    filename = "my_qrcode.png"
    qr.save(filename)

    print("QR Code generated successfully!")
    print("Saved as:", filename)
else:
    print("Please enter valid text!")
  
