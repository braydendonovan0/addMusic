import subprocess
import os
from PIL import Image
import sys

link = """
       https://www.youtube.com/watch?v=Eo-KmOd3i7s
       """

'''
To Run:
    cd Desktop/addMusic
    conda activate musicenv
    python addMusic.py URL

'''

if __name__ == "__main__":
    # get link from cmd
    if len(sys.argv) == 2:
        link = sys.argv[1]

    # isolate vid link from playlist
    i = link.find('&list=')
    if i != -1:
        link = link[:i]

    # get audio and thumbnail
    vidOptions = ['yt-dlp', link,
                  '-o', 'temp.%(ext)s',
                  '-f', 'm4a',
                  '--write-thumbnail',
                  '--convert-thumbnails', 'jpg',
                  '--print-to-file', 'title', 'names.txt']
    subprocess.run(vidOptions)

    # get title
    names = open('names.txt', 'r', encoding='latin-1')
    title = names.read()[:-1].replace('"', '').replace(':', '').replace('/', '').replace('\\', '').replace('*', '').replace('?', '').replace('<', '').replace('>', '').replace('|', '')
    names.close()
    os.remove("names.txt")

    # square thumbnail
    img = Image.open('temp.jpg')
    width, height = img.size
    if width > height:
        img = img.crop((int((width-height)/2), 0, int(width-(width-height)/2), height))
    elif width < height:
        img = img.crop((0, int((height-width)/2), width, int(height-(width-height)/2)))
    img.save('temp.jpg')

    # attach thumbnail to audio and upload to itunes
    outputPath = r"C:\Users\Brayden Donovan\Music\iTunes\iTunes Media\Automatically Add to iTunes\\"+title+".m4a"
    subprocess.run(['ffmpeg', '-i', 'temp.m4a', '-i', 'temp.jpg', '-map', '0', '-map', '1', '-c', 'copy', '-disposition:v:0', 'attached_pic', outputPath])

    # cleanup
    os.remove('temp.m4a')
    os.remove('temp.jpg')
