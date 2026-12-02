from PIL import Image
im=Image.open('fig-16-baby-loss.png')
print(im.size)
im.crop((0,90,370,250)).resize((740,320)).save('c_loss1.png')
im.crop((350,90,720,250)).resize((740,320)).save('c_loss2.png')
im.crop((20,360,700,520)).resize((1400,280)).save('c_loss4.png')
