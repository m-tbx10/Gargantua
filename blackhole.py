import math

image_width = 400
image_height = 200
step_size = 0.1
maximum_steps = 500

viewport_width = 0.6
viewport_height = viewport_width * (image_height/image_width)

pixel_delta_u = viewport_width / image_width
pixel_delta_v = viewport_height / image_height

viewport_upper_left_x = -viewport_width / 2
viewport_upper_left_y = -viewport_height / 2
pixel00loc_x = viewport_upper_left_x + 0.5 * (pixel_delta_u)
pixel00loc_y = viewport_upper_left_y + 0.5 * (pixel_delta_v)

big_circle = 20

def ray(dir_x, dir_y, dir_z):
    dot_x = 10
    dot_y = 0
    dot_z = 0
    for i in range(maximum_steps):
        dot_x += step_size * dir_x
        dot_y += step_size * dir_y
        dot_z += step_size * dir_z
        distance = math.sqrt(dot_x**2 + dot_y**2 + dot_z**2)
        if distance < 1:
            return "#"
        if distance > big_circle:
            if ((math.floor(dir_y * 20) + math.floor(dir_z * 20)) % 2) == 0:
                return "-"
            else:
                return "+"
    return "Ran out of steps"

with open("image.ppm", "w") as f:
    f.write(f"P3\n{image_width} {image_height}\n255\n")

    for j in range(image_height):
        for i in range(image_width):
            pixel_center_u = pixel00loc_x + (i * pixel_delta_u)
            pixel_center_v = pixel00loc_y + (j * pixel_delta_v)
            ray_result = ray(-1, pixel_center_u, pixel_center_v)
            if ray_result == "#":
                f.write("0 0 0\n")
            if ray_result == "+":
                f.write("255 255 255\n")
            if ray_result == "-":
                f.write("128 128 128\n")