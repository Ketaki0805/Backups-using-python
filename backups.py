import shutil
import datetime
import os

from fontTools.misc.textTools import deHexStr


def backup_files(source,destination):
    today=datetime.date.today()
    backup_file=os.path.join(destination,f"backup_{today}.gz.tar")
    shutil.make_archive(backup_file,'gztar',source)

source=r"C:\Users\DELL\Pictures\Screenshots"
destination=r"C:\Users\DELL\PycharmProjects\PythonProject\CP5639\week 1\backups"
backup_files(source,destination)