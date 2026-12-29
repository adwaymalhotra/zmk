#!/usr/bin/env python3
"""Migrated Keymap Generation Script using the new pure generator architecture."""

import os
import sys

# Add config directory to python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from generator import *
bt = bt_sel

# Standard modifier strings
ALT = "LALT"
SFT = "LSHFT"
CTL = "LCTL"
GUI = "LGUI"
CTL_GUI = CtxKey([CTL, GUI])
GUI_CTL = CtxKey([GUI, CTL])

# Modifier wrapper helpers
S = lambda key: f"LS({key})"
C = lambda key: f"LC({key})"
A = lambda key: f"LA({key})"
G = lambda key: f"LG({key})"

# Home Row Mod Call Helpers
SL = lambda key: hrm_l(SFT, key)
CL = lambda key: hrm_l(CTL_GUI, key)
AL = lambda key: hrm_l(ALT, key)
ML = lambda key: hrm_l(GUI_CTL, key)
SR = lambda key: hrm_r(SFT, key)
CR = lambda key: hrm_r(CTL_GUI, key)
AR = lambda key: hrm_r(ALT, key)
MR = lambda key: hrm_r(GUI_CTL, key)

# Default Behavior Config
Node(
    name="&sk",
    properties=[Prop.int("release-after-ms", 1000), Prop.flag("quick-release")],
    has_label=False,
    is_callable=False,
    section="overrides",
)

Node(
    name="&lt",
    properties=[
        Prop.int("tapping-term-ms", "TAPPING_TERM"),
        Prop.int("quick-tap-ms", "QUICK_TAP_MS"),
        Prop.str("flavor", "hold-preferred"),
    ],
    has_label=False,
    is_callable=False,
    section="overrides",
)

Node(
    name="&mt",
    properties=[
        Prop.int("tapping-term-ms", "TAPPING_TERM"),
        Prop.int("quick-tap-ms", "QUICK_TAP_MS"),
        Prop.str("flavor", "hold-preferred"),
    ],
    has_label=False,
    is_callable=False,
    section="overrides",
)

Node(
    name="&caps_word",
    properties=[
        Prop.positions("continue-list", ["UNDERSCORE", "MINUS", "BACKSPACE", "DELETE"]),
        Prop.delete("ignore-modifiers"),
    ],  # fmt: skip
    has_label=False,
    is_callable=False,
    section="overrides",
)

# Macros
uc_deg = Macro("uc_deg", ["RALT", "O", "O"])
uc_gbp = Macro("uc_gbp", ["RALT", S("L"), "EQL"])
uc_eur = Macro("uc_eur", ["RALT", "C", "EQL"])
uc_rup = Macro("uc_rup", ["RALT", "R", "EQL"])

vi_sav = Macro("vi_sav", ["ESC", "COLON", "W", "RET"], wait_ms=20)
find = Macro("find", [C("F")])
pre_wor = Macro("pre_wor", [C("LEFT")])
nex_wor = Macro("nex_wor", [C("RIGHT")])
pre_tab = Macro("pre_tab", [C(S("TAB"))])
nex_tab = Macro("nex_tab", [C("TAB")])
pre_dsk = Macro("pre_dsk", [C(G("LEFT"))])
nex_dsk = Macro("nex_dsk", [C(G("RIGHT"))])
cut = Macro("cut", [C("X")])
copy = Macro("copy", [C("C")])
paste = Macro("paste", [C("V")])
half_dn = Macro("half_dn", [C("D")])
half_up = Macro("half_up", [C("U")])

# Layout Dependent keys
hash = CtxKey(["GB_HASH", "RA(N3)"])
dqt = CtxKey(["GB_DQT", "DQT"])
at = CtxKey(["GB_AT", "AT"])
bslh = CtxKey(["GB_BSLH", "BSLH"])
del_wor = CtxKey([C("BSPC"), A("BSPC")])

# Mod Morphs
bsdel = ModMorph("bsdel", "BACKSPACE", "DELETE", mods=[ALT, GUI_CTL, SFT])
dlr_gbp = ModMorph("dlr_gbp", "DLLR", uc_gbp, mods=["LSFT", "RSFT"])
amps_eur = ModMorph("amps_eur", "AMPS", uc_eur, mods=["LSFT", "RSFT"])
star_rup = ModMorph("star_rup", "STAR", uc_rup, mods=["LSFT", "RSFT"])
dot_col = ModMorph("dot_col", "DOT", "COLON", mods=[SFT])
com_sem = ModMorph("com_sem", "COMMA", "SEMICOLON", mods=[SFT])
sqt_dqt = ModMorph("sqt_dqt", "SQT", dqt, mods=[SFT])
lpar_lt = ModMorph("lpar_lt", "LPAR", "LT", mods=[SFT])
rpar_gt = ModMorph("rpar_gt", "RPAR", "GT", mods=[SFT])

# NumMorphs
eql_left = NumMorph("eql_left", "EQUAL", "LEFT", mods=[GUI_CTL, ALT])
n4_down = NumMorph("n4_down", "N4", "DOWN", mods=[GUI_CTL, ALT])
n5_up = NumMorph("n5_up", "N5", "UP", mods=[GUI_CTL, ALT])
n6_right = NumMorph("n6_right", "N6", "RIGHT", mods=[GUI_CTL, ALT])
n0_ret = NumMorph("n0_ret", "N0", "RET", mods=[GUI_CTL, ALT])
n7_pgdn = NumMorph("n7_pgdn", "N7", "PG_DN", mods=[GUI_CTL, ALT])
n8_pgup = NumMorph("n8_pgup", "N8", "PG_UP", mods=[GUI_CTL, ALT])
dot_home = NumMorph("dot_home", "DOT", "HOME", mods=[GUI_CTL, ALT])
n9_end = NumMorph("n9_end", "N9", "END", mods=[GUI_CTL, ALT])

# Tri States
alt_tab = TriState(
    "alt_tab",
    start=kt_on(ALT),
    tap="TAB",
    end=kt_off(ALT),
    ignored_positions=["LT3"],
)
ctl_tab = TriState(
    "ctl_tab",
    start=kt_on(CTL),
    tap="TAB",
    end=kt_off(CTL),
    ignored_positions=["LT3"],
)
gui_tab = TriState(
    "gui_tab",
    start=kt_on(GUI),
    tap="TAB",
    end=kt_off(GUI),
    ignored_positions=["LT3"],
)
win_switch = CtxKey([alt_tab, gui_tab])

# Layers
graphite = CtxLayer("Graphite")
qwerty = CtxLayer("Qwerty")
nav = CtxLayer("Nav")
sym = CtxLayer("Sym")
fn = CtxLayer("Fn")
fn2 = CtxLayer("FnDirect")
sys = CtxLayer("sys")

# Thumb Configurations
thumbs = (
    [lt(fn2, "TAB"), mt(ALT, "GRAVE"), mt(GUI_CTL, "ESC"), mo(nav), SFT],
    [thm(CTL_GUI, "SPACE"), mo(sym), mt(CTL_GUI, "RET"), mt(ALT, "DELETE"), lt(fn2, "BSPC")],
)

# Keyboards
limoncello = Keyboard(
    name="limoncello",
    max_cols=5,
    layout=[
        ["LT4", "LT3", "LT2", "LT1", "LT0", "RT0", "RT1", "RT2", "RT3", "RT4"],
        ["LM4", "LM3", "LM2", "LM1", "LM0", "RM0", "RM1", "RM2", "RM3", "RM4"],
        ["LB4", "LB3", "LB2", "LB1", "LB0", "RB0", "RB1", "RB2", "RB3", "RB4"],
        ["LH0", "LH4", "LH1", "LH3", "LH2", "RH4", "RH0", "RH2", "RH3", "RH1"],
    ],  # fmt: skip
    thumbs=(
        [mt(ALT, "GRAVE"), CTL_GUI, mt(GUI_CTL, "ESC"), lt(nav, "TAB"), SFT],
        ["SPACE", lt(sym, "RET"), CTL_GUI, lt(fn2, "BSPC"), mt(ALT, "FSLH")],
    ),
)

tbk = Keyboard(
    name="tbk",
    max_cols=6,
    thumbs=thumbs,
    layout=[
        ["LT5", "LT4", "LT3", "LT2", "LT1", "LT0", "RT0", "RT1", "RT2", "RT3", "RT4", "RT5"],
        ["LM5", "LM4", "LM3", "LM2", "LM1", "LM0", "RM0", "RM1", "RM2", "RM3", "RM4", "RM5"],
        ["LB5", "LB4", "LB3", "LB2", "LB1", "LB0", "RB0", "RB1", "RB2", "RB3", "RB4", "RB5"],
        [                     "LH1", "LH0", "LH2", "RH2", "RH0", "RH1"                     ],
    ], # fmt: skip
)

totem = Keyboard(
    name="totem",
    max_cols=6,
    thumbs=thumbs,
    layout=[
        [       "LT4", "LT3", "LT2", "LT1",      "LT0", "RT0", "RT1", "RT2", "RT3", "RT4"       ],
        [       "LM4", "LM3", "LM2", "LM1",      "LM0", "RM0", "RM1", "RM2", "RM3", "RM4"       ],
        ["LB5", "LB4", "LB3", "LB2", "LB1",      "LB0", "RB0", "RB1", "RB2", "RB3", "RB4", "RB5"],
        [                 "LH2", "LH1", "LH0", "RH0", "RH1", "RH2"                              ],
    ], # fmt: skip
)

cygnus = Keyboard(
    name="cygnus",
    max_cols=5,
    thumbs=thumbs,
    layout=[
        ["LT4", "LT3", "LT2", "LT1", "LT0",        "RT0", "RT1", "RT2", "RT3", "RT4"],
        ["LM4", "LM3", "LM2", "LM1", "LM0",        "RM0", "RM1", "RM2", "RM3", "RM4"],
        ["LB4", "LB3", "LB2", "LB1", "LB0",        "RB0", "RB1", "RB2", "RB3", "RB4"],
        [                  "LH2", "LH1", "LH0", "RH0", "RH1", "RH2"                 ],
    ], # fmt: skip
)

discworld = Keyboard(
    name="discworld",
    max_cols=5,
    thumbs=thumbs,
    layout=[
        ["LT4", "LT3", "LT2", "LT1", "LT0",      "RT0", "RT1", "RT2", "RT3", "RT4"],
        ["LM4", "LM3", "LM2", "LM1", "LM0",      "RM0", "RM1", "RM2", "RM3", "RM4"],
        ["LB4", "LB3", "LB2", "LB1", "LB0",      "RB0", "RB1", "RB2", "RB3", "RB4"],
        [                        "LH1", "LH0", "RH0", "RH1"                       ],
    ], # fmt: skip
)

endgame = Keyboard(
    name="endgame",
    max_cols=5,
    thumbs=thumbs,
    layout=[
        ["LT4", "LT3", "LT2", "LT1", "LT0", "RT0", "RT1", "RT2", "RT3", "RT4"],
        ["LM4", "LM3", "LM2", "LM1", "LM0", "RM0", "RM1", "RM2", "RM3", "RM4"],
        ["LB4", "LB3", "LB2", "LB1", "LB0", "RB0", "RB1", "RB2", "RB3", "RB4"],
        ["LH2",               "LH1", "LH0", "RH0", "RH1",               "RH2"],
    ], # fmt: skip
)

atreus = Keyboard(
    name="atreus",
    max_cols=5,
    thumbs=thumbs,
    layout=[
        ["LT4", "LT3", "LT2", "LT1", "LT0",               "RT0", "RT1", "RT2", "RT3", "RT4"],
        ["LM4", "LM3", "LM2", "LM1", "LM0",               "RM0", "RM1", "RM2", "RM3", "RM4"],
        ["LB4", "LB3", "LB2", "LB1", "LB0",               "RB0", "RB1", "RB2", "RB3", "RB4"],
        ["LH5", "LH4", "LH3", "LH2", "LH1", "LH0", "RH0", "RH1", "RH2", "RH3", "RH4", "RH5"],
    ], # fmt: skip
)

pica40 = Keyboard(
    name="pica40",
    max_cols=5,
    thumbs=thumbs,
    layout=[
        [       "LT4", "LT3", "LT2", "LT1", "LT0",       "RT0", "RT1", "RT2", "RT3", "RT4"       ],
        ["LM5", "LM4", "LM3", "LM2", "LM1", "LM0",       "RM0", "RM1", "RM2", "RM3", "RM4", "RM5"],
        ["LB5", "LB4", "LB3", "LB2", "LB1", "LB0",       "RB0", "RB1", "RB2", "RB3", "RB4", "RB5"],
        [                         "LH2", "LH1", "LH0", "RH0", "RH1", "RH2"                       ],
    ], # fmt: skip
)

# fmt: off
graphite.init(
    rows=[
        ([lt(fn2, "TAB")  , "B", "L", "D", "W", "Z"], [sqt_dqt, "F", "O"    , "U"    , "J"    , lt(fn2, "BSPC")]),
        (["ESC"           , "N", "R", "T", "S", "G"], ["Y"    , "H", "A"    , "E"    , "I"    , "FSLH"]),
        ([mt(ALT, "GRAVE"), "Q", "X", "M", "C", "V"], ["K"    , "P", dot_col, "MINUS", com_sem, mt(ALT, "RET")]),
    ],  
)

qwerty.init(
    rows=[
        ([lt(fn2, "TAB")  , "Q", "W", "E", "R", "T"], ["Y", "U", "I"    , "O"  , "P"   , lt(fn2, "BSPC")]),
        (["ESC"           , "A", "S", "D", "F", "G"], ["H", "J", "K"    , "L"  , "SEMI", sqt_dqt]),
        ([mt(ALT, "GRAVE"), "Z", "X", "C", "V", "B"], ["N", "M", "COMMA", "DOT", "FSLH", mt(ALT, "RET")]),
    ],  
)

nav.init(
    rows=[
        ([win_switch, S("TAB"),   pre_tab,     nex_tab,     "PRCNT"], [dot_home, n7_pgdn, n8_pgup, n9_end,   "FSLH"]),
        ([sk(SFT),    sk(ALT),    sk(GUI_CTL), sk(CTL_GUI), "STAR"],  [eql_left, n4_down, n5_up,   n6_right, n0_ret]),
        ([vi_sav,     key_repeat, "TAB",       "ESC",       "QMARK"], ["MINUS",  "N1",    "N2",    "N3",     "PLUS"]),
    ],  
    transparent_thumbs=True,
)

sym.init(
    rows=[
        (["GRAVE",    "LT",   "LBKT",     "RBKT",     "GT"],    ["HOME",  "PG_DN", "PG_UP", "END",   sk("RALT")]),
        ([SL("EXCL"), AL(at), ML("LPAR"), CL("RPAR"), hash],    ["LEFT",  "DOWN",  "UP",    "RIGHT", "RET"]),
        (["AMPS",     "DLLR", "LBRC",     "RBRC",     "CARET"], [del_wor, "BSPC",  "DEL",   "INS",   bslh]),
    ],  
    transparent_thumbs=True,
)

fn.init(
    rows=[
        (["F1",    "F2",    "F3",        "F4",        "F5"],  ["F6",   "F7",       "F8",       "F9",     "F10"]),
        ([sk(SFT), sk(ALT), sk(GUI_CTL), sk(CTL_GUI), "F11"], ["F12",  "C_VOL_DN", "C_VOL_UP", "C_MUTE", "C_PP"]),
        ([none,    mo(sys), none,        none,        none],  ["CAPS", "C_BRI_DN", "C_BRI_UP", mo(sys),  "PSCRN"]),
    ],  
    condition=[nav, sym],
    transparent_thumbs=True,
)

# A copy of the fn layer to allow unconditional activation.
fn2.inherit(fn, condition=None)

sys.init(
    rows=[
        ([bt(0),      bt(1),      bt(2), bt(3), bt_clr()],   [bt_clr_all(), none, none, none, tog("Graphite_1")]),
        ([out("BLE"), out("USB"), none,  none,  sys_reset],  [sys_reset,    none, none, none, tog("Qwerty_0")]),
        ([none ,      none,       none,  none,  bootloader], [bootloader,   none, none, none, tog("Qwerty_1")]),
    ],
    transparent_thumbs=True,
)
# fmt: on

# Combos
Combo("degree", uc_deg, ["LT4", "LM4"])
Combo("bootloader", bootloader, ["LT0", "LT1", "RT1", "RT0"])
Combo("reset", sys_reset, ["LT0", "RT0"])

# Mod Layer Combos
base_layers = [graphite, qwerty]

ModLayerCombo(CTL_GUI, nav, ["LH1", "LM1"], layers=base_layers)
ModLayerCombo(GUI_CTL, nav, ["LH1", "LM2"], layers=base_layers)
ModLayerCombo(ALT, nav, ["LH1", "LM3"], layers=base_layers)
ModLayerCombo(SFT, nav, ["LH1", "LM4"], layers=base_layers)

ModLayerCombo([GUI_CTL, CTL_GUI], nav, ["LH1", "LM2", "LM1"], layers=base_layers)
ModLayerCombo([GUI_CTL, ALT], nav, ["LH1", "LM2", "LM3"], layers=base_layers)
ModLayerCombo([GUI_CTL, SFT], nav, ["LH1", "LM2", "LM4"], layers=base_layers)
ModLayerCombo([CTL_GUI, ALT], nav, ["LH1", "LM1", "LM3"], layers=base_layers)
ModLayerCombo([CTL_GUI, SFT], nav, ["LH1", "LM1", "LM4"], layers=base_layers)

ModLayerCombo(CTL_GUI, sym, ["RH1", "LM1"], layers=base_layers)
ModLayerCombo(GUI_CTL, sym, ["RH1", "LM2"], layers=base_layers)
ModLayerCombo(ALT, sym, ["RH1", "LM3"], layers=base_layers)
ModLayerCombo(SFT, sym, ["RH1", "LM4"], layers=base_layers)

ModLayerCombo([GUI_CTL, CTL_GUI], sym, ["RH1", "LM2", "LM1"], layers=base_layers)
ModLayerCombo([GUI_CTL, ALT], sym, ["RH1", "LM2", "LM3"], layers=base_layers)
ModLayerCombo([GUI_CTL, SFT], sym, ["RH1", "LM2", "LM4"], layers=base_layers)
ModLayerCombo([CTL_GUI, ALT], sym, ["RH1", "LM1", "LM3"], layers=base_layers)
ModLayerCombo([CTL_GUI, SFT], sym, ["RH1", "LM1", "LM4"], layers=base_layers)

if __name__ == "__main__":
  output_directory = os.path.dirname(os.path.abspath(__file__))
  KeymapGenerator(
      keyboards=[
          limoncello,
          tbk,
          totem,
          cygnus,
          discworld,
          endgame,
          atreus,
          pica40,
      ]
  ).generate_all(output_directory)
