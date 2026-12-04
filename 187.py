# Image Resizer using python programming language 

from PIL import Image

print("Welcome to Image Resizer!")

filename = input("Enter image filename: ")

try:
    image = Image.open(filename)

    width = int(input("Enter new width: "))
    height = int(input("Enter new height: "))

    if width <= 0 or height <= 0:
        print("Please enter positive dimensions!")
    else:
        resized_image = image.resize((width, height))
        resized_image.save("resized_image.png")

        print("\nImage resized successfully!")
        print("New Width:", width)
        print("New Height:", height)
        print("Saved as: resized_image.png")

except FileNotFoundError:
    print("Image file not found!")

except Exception:
    print("Unable to resize this image!")
  
