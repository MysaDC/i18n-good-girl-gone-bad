# Keep the original art, feedback sounds and actions. The original English
# labels are part of the PNGs, so the Chinese buttons use their blank edges.
init offset = 20

# Keep each character's hue while giving light names enough contrast on
# both the translucent dialogue box and the pink history screen.
init python hide:
    for person, ink in (
            (a, "#bc1a68"), (j, "#ae0078"), (n, "#006981"),
            (w, "#a4440b"), (mate, "#a4440b"), (g, "#885002"), (bbc, "#885002"),
            (eth, "#366262"), (dog, "#9f4721"), (dam, "#3c713b"),
            (tg, "#a64f0e"), (sh, "#a64f0e"), (ry, "#006e3d"),
            (girl, "#75419f"), (jo, "#75419f"), (no, "#935419"),
            (mk, "#845610"), (dan, "#006d58"), (danny, "#006d58"),
            (kv, "#a74c00"), (tdog, "#9b5337"), (frank, "#975036")):
        person.who_args["color"] = ink

define zh_keycap = Frame(Composite((42, 56),
    (0, 0), Crop((55, 381, 20, 56), "gui/start_idle.png"),
    (20, 0), Crop((199, 381, 22, 56), "gui/start_idle.png")), 17, 14, 21, 18)
define zh_keycap_hot = Frame(Composite((42, 56),
    (0, 0), Crop((55, 381, 20, 56), "gui/start_hoover.png"),
    (20, 0), Crop((199, 381, 22, 56), "gui/start_hoover.png")), 17, 14, 21, 18)

style zh_menu_button is button:
    xysize (178, 50)
    padding (4, 0, 8, 5)
    background zh_keycap
    hover_background zh_keycap_hot
    selected_background zh_keycap_hot
    insensitive_background zh_keycap
    hover_sound "sfx/click.wav"
    activate_sound "sfx/click2.wav"

style zh_menu_button_text is default:
    align (0.5, 0.5)
    text_align 0.5
    size 22
    bold True
    color "#9b235e"
    hover_color "#ffffff"
    selected_color "#ffffff"
    insensitive_color "#ab95a0"

style zh_start_button is zh_menu_button:
    xysize (190, 64)
    activate_sound "sfx/ahh.mp3"

style zh_start_button_text is zh_menu_button_text:
    size 27

style zh_support_button is zh_menu_button:
    xysize (205, 48)

style zh_support_button_text is zh_menu_button_text:
    size 19

style zh_secondary_button is zh_menu_button:
    xysize (156, 46)

style zh_secondary_button_text is zh_menu_button_text:
    size 21

screen navigation():
    if main_menu:
        text "乖乖女学坏记" style "default" pos (54, 316) anchor (0.0, 0.0) size 30 bold True kerning 5.0 color "#fff" outlines [(2, "#a31958", 0, 3)]
        hbox:
            style "hbox"
            pos (52, 381)
            spacing 18
            textbutton "开始游戏" style "zh_start_button" action Start()
            textbutton "读取存档" style "zh_start_button" activate_sound "sfx/click2.wav" action ShowMenu("load")
        vbox:
            style "vbox"
            pos (52, 478)
            spacing 8
            textbutton "游戏设置" style "zh_secondary_button" action ShowMenu("preferences")
            textbutton "关于游戏" style "zh_secondary_button" action ShowMenu("about")
            if renpy.variant("pc"):
                textbutton "操作帮助" style "zh_secondary_button" action ShowMenu("help")
                textbutton "退出游戏" style "zh_secondary_button" action Quit(confirm=not main_menu)
        textbutton "Patreon 赞助" style "zh_support_button" pos (1055, 607) ysize 60 action OpenURL("https://www.patreon.com/Evakiss")
    else:
        use zh_sidebar

screen navigation2():
    use zh_sidebar

screen zh_sidebar():
    add Crop((0, 140, 282, 126), "gui/gmloadscreen.png") pos (0, 0)
    for key, name in (("history", "历史记录"), ("save", "保存游戏"), ("load", "读取存档"), ("preferences", "游戏设置"), ("help", "操作帮助"), ("about", "关于游戏")):
        if renpy.get_screen(key):
            text name pos (137, 62) anchor (0.5, 0.5) size 36 bold True color "#fff" outlines [(2, "#ac2469", 0, 2)]
    vbox:
        style "vbox"
        pos (50, 160)
        spacing 8
        textbutton "历史记录" style "zh_menu_button" action ShowMenu("history")
        textbutton "保存游戏" style "zh_menu_button" action ShowMenu("save")
        textbutton "读取存档" style "zh_menu_button" action ShowMenu("load")
        if renpy.variant("pc"):
            textbutton "游戏设置" style "zh_menu_button" action ShowMenu("preferences")
        if _in_replay:
            textbutton "结束回放" style "zh_menu_button" action EndReplay(confirm=True)
        elif main_menu:
            textbutton "关于游戏" style "zh_menu_button" action ShowMenu("about")
        else:
            textbutton "主菜单" style "zh_menu_button" action MainMenu()
        if renpy.variant("pc"):
            textbutton "操作帮助" style "zh_menu_button" action ShowMenu("help")
        textbutton "退出游戏" style "zh_menu_button" action Quit(confirm=not main_menu)
    textbutton "返回" style "zh_menu_button" pos (50, 639) action Return()
    textbutton "Patreon 赞助" style "zh_support_button" pos (35, 577) action OpenURL("https://www.patreon.com/Evakiss")

# The dialogue area uses the width of the pale original text box, keeping the
# last line clear of the quick menu. The name box must also fit the longer names.
style namebox:
    pos (176, -7)
    xsize 360
    ysize 46

style say_label:
    size 25
    bold True
    outlines [(1, "#ffffffe5", 0, 0)]

style say_dialogue:
    pos (184, 36)
    xsize 912
    size 23
    color "#302633"
    line_spacing 0
    language "unicode"
    layout "greedy"

style history_window:
    ysize 96

style game_menu_vscrollbar:
    base_bar "#ffe9f5"
    thumb "#a01c56"
    hover_thumb "#781444"

style notify_frame:
    xpos 140

style skip_frame:
    xpos 140

# Noto Sans SC includes the normal-size triangle, but not U+25B8.
screen skip_indicator():
    zorder 100
    style_prefix "skip"
    frame:
        hbox:
            spacing 6
            text "快进中"
            for delay in (0.0, 0.2, 0.4):
                text "▶" at delayed_blink(delay, 1.0) style "skip_triangle" size 13 yalign 0.5

style history_name_text:
    size 21
    bold True
    outlines [(1, "#fff7fb", 0, 0)]

style history_text:
    size 21
    language "unicode"
    layout "greedy"

style gui_button_text:
    idle_color "#673451"
    hover_color "#a00055"
    selected_color "#8a124f"

style gui_label_text:
    color "#8d184f"

style hyperlink_text:
    color "#8e135c"
    hover_color "#620932"

style pref_label_text:
    color "#871343"
    size 24
    bold True

style slider_slider:
    base_bar "#ffeafa"
    thumb Solid("#9e2059", xsize=16)
    hover_thumb Solid("#72113c", xsize=16)
    ysize 24

style radio_button:
    foreground None
    selected_foreground Solid("#a91b5c", xysize=(5, 22), yalign=0.5)

style check_button:
    foreground None
    selected_foreground Solid("#a91b5c", xysize=(5, 22), yalign=0.5)

style page_label_text:
    color "#831841"
    hover_color "#ac0b57"

style page_button_text:
    size 21
    idle_color "#773355"
    selected_color "#a00055"
    hover_color "#ba0461"
    selected_bold True

define zh_slot = Composite((276, 206),
    (0, 0), Solid("#fff3f9"),
    (10, 10), Solid("#f4d9e7", xysize=(256, 144)))
define zh_slot_hot = Composite((276, 206),
    (0, 0), Solid("#bd2666"),
    (3, 3), Solid("#fff9fc", xysize=(270, 200)),
    (10, 10), Solid("#f6c4df", xysize=(256, 144)))

style slot_button:
    idle_background zh_slot
    insensitive_background zh_slot
    hover_background zh_slot_hot

style slot_time_text:
    size 16
    idle_color "#553046"
    hover_color "#a90052"
    insensitive_color "#79586a"
    yoffset 5

style confirm_frame:
    background Frame(Composite((12, 12),
        (0, 0), Solid("#9b235e"),
        (3, 3), Solid("#fff8fc", xysize=(6, 6))), 5, 5)

style confirm_prompt_text:
    color "#482239"

style confirm_button:
    xysize (110, 48)
    padding (4, 0, 8, 5)
    background zh_keycap
    hover_background zh_keycap_hot

style confirm_button_text:
    align (0.5, 0.5)
    size 22
    bold True
    idle_color "#8d174e"
    hover_color "#fff"

style choice_button:
    xsize 834
    padding (45, 6)

style choice_button_text:
    size 22
    language "unicode"

screen choice(items):
    style_prefix "choice"
    vbox:
        ypos 284
        spacing (8 if len(items) > 5 else 17)
        for i in items:
            textbutton i.caption action i.action

style zh_quick_button is button:
    xysize (76, 29)
    padding (0, 0)
    background "#f7edf5ed"
    hover_background "#bd226e"
    selected_background "#982557"
    hover_sound "sfx/click.wav"
    activate_sound "sfx/click_text.wav"

style zh_quick_button_text is default:
    size 18
    align (0.5, 0.5)
    color "#471d33"
    hover_color "#fff"
    selected_color "#fff"
    insensitive_color "#8b7680"

style zh_corner_button is zh_quick_button:
    xysize (92, 34)
    activate_sound "sfx/more_click.wav"

style zh_corner_button_text is zh_quick_button_text:
    size 19
    bold True

screen more:
    zorder 5
    textbutton "状态" style "zh_corner_button" pos (12, 677) action ShowMenu("more2")
    textbutton "菜单" style "zh_corner_button" pos (1176, 677) action ShowMenu("save")
    hbox:
        style_prefix "zh_quick"
        xalign 0.5
        yalign 1.0
        spacing 6
        textbutton "快进" action Skip() alternate Skip(fast=True, confirm=True)
        textbutton "回退" action Rollback()
        textbutton "自动" action Preference("auto-forward", "toggle")
        textbutton "快存" action QuickSave()
        textbutton "快读" action QuickLoad()

# Replace the ink on each ribbon without covering the ends or the shield tip.
screen zh_ribbon(cx, cy, title, paper="#f4e3c3", edge="#806453"):
    add Solid(edge, xysize=(68, 21)) xcenter cx ycenter cy
    add Solid(paper, xysize=(66, 19)) xcenter cx ycenter cy
    text title xcenter cx ycenter cy color "#35202b" bold True size 16

screen good():
    add Crop((16, 16, 113, 102), "icons.png") pos (16, 16)
    text "[good]" xcenter 73 ycenter 57 font "CooperBlackStd.otf" size 27 color "#18399a"
    use zh_ribbon(73, 93, "乖巧")

screen bad():
    add Crop((1154, 16, 110, 102), "icons.png") pos (1154, 16)
    text "[bad]" xcenter 1208 ycenter 57 font "CooperBlackStd.otf" size 27 color "#ffdfdf" outlines [(1, "#840000", 0, 0)]
    use zh_ribbon(1208, 93, "叛逆", "#dfb2ad", "#562126")

screen more2():
    tag menu
    use good
    use bad
    add "gui/more_info.png"
    text "[money]" xcenter 131 ycenter 533 font "CooperBlackStd.otf" size 26 color "#005326"
    text "[fame]" xcenter 248 ycenter 533 font "CooperBlackStd.otf" size 26 color "#790143"
    use zh_ribbon(131, 567, "金钱")
    use zh_ribbon(248, 567, "名气")
    textbutton "返回" style "zh_menu_button" pos (108, 610) xsize 164 activate_sound "sfx/more_click_off.wav" action Return()
