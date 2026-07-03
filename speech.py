from PIL import Image, ImageFilter
def space_image():
 a = input("enter the image")
 if a == "Accretion":
   b = Image.open('D:\Python_programs\Space Chatbot\Accretion disk.jpg')
   display(b)
   
 elif a == "cosmic":
    b = Image.open('D:\Python_programs\Space Chatbot\Cosmiceffect.jpg')
    display(b)

 elif a == "DopplerEffect":
   b= Image.open('D:\Python_programs\Space Chatbot\DopplerEffect.jpg')
   display(b)

 elif a == "Geostationary":
   b =Image.open('D:\Python_programs\Space Chatbot\GeostationaryOrbit.jpg')
   display(b)

 elif a == "Gravitywork":
   b = Image.open('D:\Python_programs\Space Chatbot\Gravitywork.jpg')
   display(b)

 elif a == "humanspaceexplore":
   b = Image.open('D:\Python_programs\Space Chatbot\Humanspaceexplore.jpg')
   display(b)

 elif a == "cosmic":
   b = Image.open('D:\Python_programs\Space Chatbot\Lightspeedcosmic.jpg')
   display(b)
   
 else:
    print('no images are found')



