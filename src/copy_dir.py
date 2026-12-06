import os
import shutil
import logging

logger = logging.getLogger(__name__)

def copy_dir(src, dst):
    logger.info("Entering copy_dir: %s -> %s", src, dst)
    if os.path.exists(dst):
        shutil.rmtree(dst, ignore_errors=True)
        logger.info("Deleted %s", dst)
    copy_dir_recursive(src, dst)
    logger.info("Exiting copy_dir: %s -> %s", src, dst)

def copy_dir_recursive(src, dst):
    logger.info("Entering copy_dir_recursive: %s -> %s", src, dst)
    os.mkdir(dst)
    logger.info("Created directory %s", dst)
    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dst_path = os.path.join(dst, item)
        if os.path.isfile(src_path):
            shutil.copy(src_path, dst_path)
            logger.info("Copied file %s to %s", src_path, dst_path)
        else:
            copy_dir_recursive(src_path, dst_path)
            logger.info("Copied directory %s to %s", src_path, dst_path)
    logger.info("Exiting copy_dir_recursive: %s -> %s", src, dst)