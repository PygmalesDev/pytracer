from utils.classes import Color, Pair, Point3, Vector3, Ray3
from ppm.ppmcreator import PPMImage

aspect_ratio = 16.0 / 9.0 
image_width = 400 

image_height = int(image_width / aspect_ratio)
image_height = image_height if image_height > 1 else 1

viewport_height = 2.0
viewport_width = viewport_height * (image_width/image_height)

focal_length = 1.0 
camera_center = Point3(0, 0, 0)

viewport_u = Vector3(viewport_width, 0, 0)
viewport_v = Vector3(0, -viewport_height, 0)

pixel_delta_u = viewport_u / image_width
pixel_delta_v = viewport_v / image_height

viewport_upper_left = (camera_center - Vector3(0, 0, focal_length) 
                        - viewport_u/2 - viewport_v/2)

pixel00_loc = viewport_upper_left + 0.5 * (pixel_delta_u + pixel_delta_v)

def ray_color(ray: Ray3):
    unit = ray.direction().normalized()
    a = 0.5*(unit['y'] + 1.0)
    return (1.0-a)*Color(1.0, 1.0, 1.0) + a*Color(0.5, 0.7, 1.0)

ppmimg = PPMImage(image_width, image_height, "raytracer")
for i in range(image_height):
    for j in range(image_width):
        pixel_center = pixel00_loc + (i * pixel_delta_u) + (j * pixel_delta_v)
        ray_direction = pixel_center - camera_center
        ray = Ray3(camera_center, ray_direction)
        ppmimg.write_color(ray_color(ray), Pair(j, i))

ppmimg.save_image()
ppmimg.show()



