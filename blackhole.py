import math
from vec3 import Vec3, unit_vector, cross

strength = 0.5

image_width = 400
image_height = 200
step_size = 0.1
maximum_steps = 500

viewport_width = 1.2
viewport_height = viewport_width * (image_height/image_width)

focal_length = 1.0
camera_center = Vec3(0, 0, 10)

viewport_u = Vec3(viewport_width, 0, 0)
viewport_v = Vec3(0, -viewport_height, 0)

pixel_delta_u = viewport_u / image_width
pixel_delta_v = viewport_v / image_height

viewport_upper_left = camera_center - Vec3(0, 0, focal_length) - viewport_u / 2 - viewport_v / 2
pixel00loc = viewport_upper_left + 0.5 * (pixel_delta_u + pixel_delta_v)


big_circle = 20

def ray(origin, direction):
    position = Vec3(origin.x(), origin.y(), origin.z())   # fresh copy
    distance = position.length()
    direction = unit_vector(direction)
    h2 = cross(position, direction).length_squared()
    for i in range(maximum_steps):
        gravity = 1.5 * (h2 / distance**4)
        to_hole = unit_vector(-position)
        direction += to_hole * step_size * gravity
        position += step_size * direction
        distance = position.length()
        if distance < 1:
            return "#"
        if distance > big_circle:
            if ((math.floor(direction.x() * 20) + math.floor(direction.y() * 20)) % 2) == 0:
                return "-"
            else:
                return "+"
    return "Ran out of steps"

with open("image.ppm", "w") as f:
    f.write(f"P3\n{image_width} {image_height}\n255\n")

    for j in range(image_height):
        print(f"\rScanlines remaining: {image_height - j} ", end="", flush=True)
        for i in range(image_width):
            pixel_center = pixel00loc + (i * pixel_delta_u) + (j * pixel_delta_v)
            direction = pixel_center - camera_center
            ray_result = ray(camera_center, direction)
            if ray_result == "#":
                f.write("0 0 0\n")
            if ray_result == "+":
                f.write("255 255 255\n")
            if ray_result == "-":
                f.write("128 128 128\n")