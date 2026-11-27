init -100 python in gui:

    def scale(n):
        return int(n)

init 100 python in gui:

    if not renpy.mobile:
        from store import config

        # 预构建的 gui 位图已随工程入库（对齐 VN2《雾线》：不再在启动时
        # 跑 gui7 生成器重切切片）。生成器重跑会按当前缩略图尺寸重切槽位底板，
        # 与入库 PNG 尺寸不符时触发 subsurface 越界崩溃，故这里停用。
        # generate_gui(p)
        # _gui_images()

        _skip_backup = True
