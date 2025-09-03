from io import TextIOWrapper
from datetime import datetime
import os

from utils.classes import Pair, Color
from itertools import product
from logging import Logger

logger = Logger(__file__)

def from_file(filepath: str):
    ppmfile = open(filepath, 'r')
    lines = iter(ppmfile.readlines())
    def next_line(): 
        line = next(lines, None)
        return line.rstrip() if line else None

    current_line = next_line()
    def skip_comments():
        nonlocal current_line
        while current_line and '#' in current_line:
            current_line = next_line()

    skip_comments()
    if current_line != 'P3':
        raise SyntaxError(f"'{filepath}' has an incorrect format: 'P3' field is missing")
    
    current_line = next_line()
    skip_comments()
    dimensions = current_line.split(' ')
    if len(dimensions) != 2:
        raise SyntaxError(f"'{filepath}' has an incorrect format: '{current_line}' does not contain image dimentions")
    
    width, height = int(dimensions[0]), int(dimensions[1])
    ppmimg = PPMImage(width=width, height=height, filename=os.path.basename(filepath))
    
    current_line = next_line()

    pixel_index = 0
    while True:
        current_line = next_line()
        if not current_line: break
        skip_comments()
        rgbvecs = current_line.split(' ')
        if len(rgbvecs) % 3 > 0:
            raise SyntaxError(f"'{filepath}' has an incorrect format: cannot convert f'{current_line} to a rgb pixel sequence")
        for i in range(len(rgbvecs) // 3):
            rgb = [int(col) for col in rgbvecs[i*3:i*3+3]]
            x = pixel_index % width 
            y = pixel_index // height 
            ppmimg.write_color(Color(rgb[0], rgb[1], rgb[2]), Pair(x, y))
            pixel_index += 1 
    
    return ppmimg


class PPMImage:
    def __init__(self, width: int = 256, height: int = 256, filename: str | None = None):
        self._width:  int  = width
        self._height: int  = height
        self._comments: list = []
        self._pixel_grid = [[Color(0, 0, 0) for _ in range(self._height)] for _ in range(self._width)]

        self._filename: str = filename or f"image_{datetime.now():%m_%d_%H_%M}"
        self._file: TextIOWrapper | None = None
    

    def _open_ppm_file(self):
        self._file = open(f'{self._filename}.ppm', 'w')
        logger.info(f"File '{self._filename}.ppm' opened/created")


    def _close_ppm_file(self):
        if not self._file:
            raise ValueError(f"PPMCreator('{self._filename}.ppm'): No file was opened!")
        self._file.close()
        self._file = None
   

    def _write_ppm_file(self, generator):
        self._open_ppm_file()
        self._append_header()
        generator()
        self._close_ppm_file()


    def _append_header(self):
        if not self._file:
            raise ValueError(f"PPMCreator('{self._filename}.ppm'): No file was opened!")

        self._file.write('P3\n')
        self._file.writelines(self._comments)
        self._file.write(f'{self._width} {self._height}\n')
        self._file.write('255\n')


    def _append_pixel_grid(self):
        if not self._file:
            raise ValueError(f"PPMCreator('{self._filename}.ppm'): No file was opened!") 
        
        for x in range(self._width):
            row = self._pixel_grid[x]
            self._file.write(f"{' '.join([str(rgb) for rgb in row])}\n")

    
    def write_color(self, rgb: Color, xy: Pair):
        self._pixel_grid[xy.x()][xy.y()] = rgb
            

    def insert_comment(self, comment: str):
        self._comments.append('# '+comment)
    
    def save_image(self):
        self._open_ppm_file()
        self._append_header()
        self._append_pixel_grid()
        self._close_ppm_file()
    
    def generate_rgb_gradient(self):
        def generator():
            for (x, y) in product(range(min(self._width, self._height)), repeat=2):
                self.write_color(Color(x, 0, y), Pair(x, y))
            self._append_pixel_grid()
        
        self._write_ppm_file(generator)
        print(f"PPMCreator('{self._filename}.ppm'): Gradient generated!")


    def show(self):
        for line in self._pixel_grid[::6]:
            print(f"{'█'.join([pixel.as_ansii() for pixel in line[::2]])}")

if __name__ == "__main__":
    ppmimg = from_file('gradient.ppm')
    ppmimg.show() 
