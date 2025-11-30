import taichi as ti

#==========Backend==============

def try_arch(backend):
    try:
        ti.init(arch = backend , default_fp=ti.f64)
        return True
    except:
        return False
    
#Try CUDA first
if try_arch(ti.cuda):
    print("using cuda backend")

#try OpnesGL
elif try_arch(ti.opengl):
    print("using OpenGL backend")

#try vulkan
elif try_arch(ti.vulkan):
    print("using vulkan backend")

#Fallbakc to CPU
else:
    ti.init(arch=ti.cpu , default_fp=ti.f64)
    print("using CPU backend")

#====================================
from Mandelbrot_color import color_map
#resolution
W , H = 900 , 900
# Rgb buffer
pixels = ti.Vector.field(3 , dtype=ti.f64 , shape=(W , H))


@ti.kernel
def render(xmin:ti.f64 , xmax:ti.f64 , ymin:ti.f64 , ymax:ti.f64 , max_iter:ti.i32):

    for i , j in pixels:
        # Map pixel to complex plane
        x = xmin + (xmax - xmin) * (i / W) #re
        y = ymin + (ymax - ymin) * (j / H) # im

        z_re = 0.0
        z_im = 0.0
        it = 0

        while it < max_iter and z_re * z_re + z_im * z_im <=4:
            new_re = z_re * z_re - z_im * z_im + x
            new_im = 2 * z_re * z_im + y
            z_re = new_re
            z_im = new_im
            it += 1
        
        t = it / max_iter    #normalized iteration count
        pixels[i , j] = color_map(t)    #apply color map



xmin , xmax = -2.0 , 1.0
ymin,  ymax = -1.5 , 1.5
max_iter = 100

gui = ti.GUI("Mondelbrot Model" , res=(W , H))

while gui.running:

    for e  in gui.get_events():
        #Zoom in (Left click)
        if e.key == gui.LMB and e.type == ti.GUI.PRESS:
            mx , my = gui.get_cursor_pos()
            cx = xmin + mx * (xmax - xmin)
            cy = ymin + my * (ymax - ymin)

            dx = (xmax - xmin) * 0.5 
            dy = (ymax - ymin) * 0.5

            xmin , xmax = cx - dx / 2 , cx + dx /2
            ymin , ymax = cy - dy /2 , cy + dy /2 
            max_iter += 50

        #Zoom out (Right click)
        if e.key == gui.RMB and e.type == ti.GUI.PRESS:
            mx , my = gui.get_cursor_pos()
            cx = xmin + mx * (xmax - xmin)
            cy = ymin + my * (ymax - ymin)

            dx = (xmax - xmin) * 2.0
            dy = (ymax - ymin) * 2.0

            xmin , xmax = cx - dx /2 , cx + dx /2
            ymin , ymax = cy - dy /2 , cy + dy /2
            max_iter = max(100 , max_iter - 50)

    render(xmin , xmax , ymin , ymax , max_iter)
    gui.set_image(pixels)
    gui.show()