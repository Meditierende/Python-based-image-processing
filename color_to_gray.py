
#一个简短的Python程序，用于将输入图像（可能是彩色的）转换为灰度PNG图像。

from PIL import Image
import sys
import os

if len(sys.argv) == 2:
    input_file = sys.argv[1]
    path_without_ext, ext = os.path.splitext(input_file)
    input_filename = os.path.basename(path_without_ext)
    out_file = input_filename + '_BW.png'

    try:
        in_image = Image.open(input_file)
    except IOError as e:
        print (e)
        sys.exit(1)
    except:
        print ("读取文件时出现意外错误", file)
        sys.exit(1)

    out_image = in_image.convert("L");

    try:
        # 写入图像
        out_image.save(out_file, "PNG")
    except IOError as e:
        print (e)
    except:
        print ("写入文件时出现意外错误", file)
    
else:
    print ("Usage: color_to_gray.py <input_file>")
