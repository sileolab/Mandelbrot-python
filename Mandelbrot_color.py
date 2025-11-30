import taichi as ti 

#color palette storage (RGB flout 64)
color_field = ti.Vector.field(3 , dtype=ti.f64 , shape=16)

#base color list used for gradient interpolation
colors_list = [
    ti.Vector([15/255,  15/255,  68/255]),
    ti.Vector([30/255,   9/255, 114/255]),
    ti.Vector([9/255,    1/255,  47/255]),
    ti.Vector([4/255,    4/255,  73/255]),
    ti.Vector([0/255,    7/255, 100/255]),
    ti.Vector([12/255,  44/255, 138/255]),
    ti.Vector([24/255,  82/255, 177/255]),
    ti.Vector([57/255, 125/255, 209/255]),
    ti.Vector([134/255,181/255,229/255]),
    ti.Vector([211/255,236/255,248/255]),
    ti.Vector([241/255,233/255,191/255]),
    ti.Vector([248/255,201/255, 95/255]),
    ti.Vector([255/255,170/255,  0/255]),
    ti.Vector([204/255,128/255,  0/255]),
    ti.Vector([120/255, 70/255, 20/255]),
    ti.Vector([15/255,  15/255, 45/255])
]

# transfer python color list into taichi field
for i , col in enumerate(colors_list):
    color_field[i] = col


@ti.func
def color_map(t: ti.f64):
    n = len(colors_list)
    t_scaled = t * n
    idx = int(t_scaled)
    f = t_scaled - idx   #fractional position between idx  and idx +1

    idx_next = min(idx + 1 , n)

    #Linear interpolation between tow colors
    c = (1 - f) * color_field[idx] + f * color_field[idx_next]
    return c