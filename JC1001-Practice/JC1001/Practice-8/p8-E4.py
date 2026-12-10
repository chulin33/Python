import os,shutil

def copy_file():
  os.mkdir("../abdn")  #../代表上一级，也就是建在JC1001里，并且要进入到Practice-8里用代码运行
  src=os.getcwd()+"/test1.txt"
  dest="../abdn"
  shutil.copy(src,dest)
  os.chdir(dest)
  print(os.listdir())

copy_file()