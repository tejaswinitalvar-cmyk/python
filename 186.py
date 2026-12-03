# QR Code Generator using python programming language 

import qrcode

print("Welcome to QR Code Generator!")

data = input("Enter text or website URL: ")

if data.strip():
    qr = qrcode.make(data)
    filename = "my_qrcode.png"
    qr.save(filename)

    print("\nQR Code generated successfully!")
    print("Saved as:", filename)
else:
    print("Please enter some text or URL!")
  
