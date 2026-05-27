# Hand-drawn style SVG illustrations (sketch lines + soft watercolor fills)

INK = "#3d3428"
SK = "2.2"
SKL = "1.6"

def wrap(inner: str, bg: str = "#FFF8EE") -> str:
    return (
        f'<svg viewBox="0 0 400 280" xmlns="http://www.w3.org/2000/svg" '
        f'aria-hidden="true">'
        f'<rect width="400" height="280" fill="{bg}"/>'
        f'<rect width="400" height="280" fill="#F5E6D0" opacity="0.28"/>'
        f'<path d="M20 40 Q80 35 120 42 M300 60 Q350 55 380 62" fill="none" '
        f'stroke="#3d3428" stroke-width="0.8" opacity="0.12"/>'
        f'<g stroke-linecap="round" stroke-linejoin="round">{inner}</g></svg>'
    )


def svg_orange():
    return wrap("""
  <path d="M30 215 Q120 205 200 218 Q280 232 370 210 L370 280 L30 280Z" fill="#C8E6B8" stroke="{ink}" stroke-width="{skl}" opacity=".85"/>
  <path d="M95 195 Q140 188 165 200" fill="none" stroke="{ink}" stroke-width="{skl}" opacity=".4"/>
  <ellipse cx="138" cy="158" rx="48" ry="54" fill="#E8D4B5" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M118 128 Q122 108 142 102 Q158 98 168 118" fill="#F5E8D8" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="128" cy="122" r="3.5" fill="{ink}"/><circle cx="148" cy="122" r="3.5" fill="{ink}"/>
  <path d="M132 134 Q140 140 152 136" fill="none" stroke="{ink}" stroke-width="1.8"/>
  <path d="M248 168 Q275 155 298 172 Q310 188 292 198 Q268 208 252 192Z" fill="#FFB84D" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M278 182 Q295 175 308 188 Q315 200 300 208" fill="#FF9F3A" stroke="{ink}" stroke-width="{skl}" opacity=".9"/>
  <ellipse cx="305" cy="198" rx="14" ry="11" fill="#FFF8F0" stroke="{ink}" stroke-width="{skl}"/>
  <path d="M220 205 Q235 198 248 208" fill="none" stroke="{ink}" stroke-width="{skl}" opacity=".35"/>
""".format(ink=INK, sk=SK, skl=SKL))


def svg_teddy():
    return wrap("""
  <ellipse cx="172" cy="158" rx="58" ry="68" fill="#E8D4B5" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="148" cy="108" r="24" fill="#D4BC96" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="198" cy="108" r="24" fill="#D4BC96" stroke="{ink}" stroke-width="{sk}"/>
  <ellipse cx="172" cy="138" rx="38" ry="32" fill="#F5E8D8" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="160" cy="132" r="4" fill="{ink}"/><circle cx="184" cy="132" r="4" fill="{ink}"/>
  <path d="M168 148 Q172 154 180 148" fill="none" stroke="{ink}" stroke-width="1.8"/>
  <ellipse cx="268" cy="172" rx="32" ry="42" fill="#F8C4D8" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="268" cy="148" r="20" fill="#F8C4D8" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M255 165 Q268 172 282 165" fill="none" stroke="{ink}" stroke-width="{skl}"/>
""".format(ink=INK, sk=SK, skl=SKL), "#FFF5F8")


def svg_flowers():
    return wrap("""
  <path d="M0 210 Q80 198 200 208 Q320 218 400 202 L400 280 L0 280Z" fill="#B8D9A8" stroke="{ink}" stroke-width="{skl}"/>
  <path d="M118 155 L122 215" stroke="#5A8F4A" stroke-width="3.5" stroke-linecap="round"/>
  <path d="M105 118 Q118 88 138 92 Q155 98 148 125 Q135 145 112 132 Q98 118 105 118Z" fill="#F08080" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="122" cy="108" r="14" fill="#FFE566" stroke="{ink}" stroke-width="{skl}"/>
  <path d="M278 162 L282 218" stroke="#5A8F4A" stroke-width="3.5" stroke-linecap="round"/>
  <path d="M262 128 Q278 98 298 108 Q312 125 300 145 Q285 158 268 142 Q258 128 262 128Z" fill="#FFE566" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="282" cy="118" r="12" fill="#FF9F5A" stroke="{ink}" stroke-width="{skl}"/>
  <path d="M188 48 Q205 72 198 95 Q192 78 188 48Z" fill="#FFF9C4" stroke="{ink}" stroke-width="{skl}" opacity=".9"/>
  <circle cx="198" cy="58" r="18" fill="#FFF3B0" stroke="{ink}" stroke-width="{skl}"/>
""".format(ink=INK, sk=SK, skl=SKL), "#F5FBF2")


def svg_milk():
    return wrap("""
  <path d="M72 168 Q200 158 328 168 L330 182 Q200 192 70 182Z" fill="#D4C4A8" stroke="{ink}" stroke-width="{sk}"/>
  <ellipse cx="200" cy="178" rx="92" ry="28" fill="#FFFDF8" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M155 178 Q200 188 245 178" fill="none" stroke="#E8E0D5" stroke-width="1.5" opacity=".8"/>
  <ellipse cx="158" cy="142" rx="38" ry="44" fill="#E8D0B0" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="146" cy="128" r="5" fill="{ink}"/><circle cx="170" cy="128" r="5" fill="{ink}"/>
  <ellipse cx="288" cy="125" rx="42" ry="52" fill="#F5D0D8" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M268 108 Q288 95 308 108" fill="none" stroke="{ink}" stroke-width="{skl}"/>
""".format(ink=INK, sk=SK, skl=SKL), "#F8F6FF")


def svg_chick():
    return wrap("""
  <ellipse cx="200" cy="175" rx="44" ry="50" fill="#FFE97A" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M178 138 Q195 118 218 128 Q228 145 212 158 Q195 165 178 152 Q172 145 178 138Z" fill="#FFE97A" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="192" cy="138" r="4.5" fill="{ink}"/>
  <path d="M208 142 L222 150 L208 152Z" fill="#FF9F5A" stroke="{ink}" stroke-width="{skl}"/>
  <path d="M85 125 Q110 95 145 108" fill="none" stroke="#8BC48A" stroke-width="2.5" stroke-dasharray="4 3"/>
  <path d="M300 140 Q320 110 350 125" fill="none" stroke="#8BC48A" stroke-width="2" opacity=".6"/>
""".format(ink=INK, sk=SK, skl=SKL), "#FFFBEB")


def svg_elephant():
    return wrap("""
  <ellipse cx="200" cy="185" rx="72" ry="58" fill="#C8D4E8" stroke="{ink}" stroke-width="{sk}"/>
  <ellipse cx="200" cy="132" rx="48" ry="42" fill="#C8D4E8" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M158 148 Q118 185 128 208 Q135 215 145 200" fill="none" stroke="#B0BEC8" stroke-width="16" stroke-linecap="round"/>
  <path d="M158 148 Q118 185 128 208" fill="none" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="182" cy="125" r="5" fill="{ink}"/>
  <path d="M305 135 Q325 118 335 138 Q338 155 322 162 Q308 158 305 135Z" fill="#F5A0B0" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M318 148 L328 218" stroke="#8BC48A" stroke-width="2.5"/>
""".format(ink=INK, sk=SK, skl=SKL), "#F2F5FC")


def svg_rice():
    return wrap("""
  <path d="M0 205 Q100 195 200 202 Q300 210 400 198 L400 280 L0 280Z" fill="#B5D9A8" stroke="{ink}" stroke-width="{skl}"/>
  <ellipse cx="200" cy="178" rx="82" ry="28" fill="#FFFDF5" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M165 178 Q200 168 235 178" fill="none" stroke="#E8DCC8" stroke-width="1.5"/>
  <ellipse cx="200" cy="105" rx="36" ry="42" fill="#FFDCC8" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="190" cy="96" r="4" fill="{ink}"/>
  <path d="M55 115 Q75 85 105 95" fill="none" stroke="#FFD93D" stroke-width="2.5"/>
""".format(ink=INK, sk=SK, skl=SKL), "#FFF9F2")


def svg_dress():
    return wrap("""
  <path d="M198 72 Q228 95 242 178 Q200 188 158 178 Q172 95 198 72Z" fill="#F5B8D0" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M185 100 L215 100" fill="none" stroke="#E890A8" stroke-width="1.5" opacity=".6"/>
  <ellipse cx="128" cy="205" rx="32" ry="38" fill="#E8D4B5" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="118" cy="192" r="6" fill="{ink}"/>
  <path d="M95 220 Q128 200 160 225" fill="none" stroke="{ink}" stroke-width="{skl}" opacity=".3"/>
""".format(ink=INK, sk=SK, skl=SKL), "#FFF5F8")


def svg_tree():
    return wrap("""
  <path d="M188 148 L192 248 L208 248 L212 148Z" fill="#A08060" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M200 95 Q145 75 118 115 Q95 155 125 175 Q155 185 200 165 Q245 185 275 165 Q305 145 282 105 Q255 70 200 95Z" fill="#8FCC8F" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M165 110 Q200 90 235 108" fill="none" stroke="#6AAF6A" stroke-width="1.5" opacity=".5"/>
  <ellipse cx="305" cy="205" rx="28" ry="38" fill="#FFDCC8" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="298" cy="192" r="5" fill="{ink}"/>
""".format(ink=INK, sk=SK, skl=SKL), "#F0F8EE")


def svg_bubbles():
    return wrap("""
  <ellipse cx="200" cy="205" rx="52" ry="62" fill="#FFD9A8" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="188" cy="188" r="5" fill="{ink}"/><circle cx="212" cy="188" r="5" fill="{ink}"/>
  <path d="M192 202 Q200 210 210 202" fill="none" stroke="{ink}" stroke-width="1.8"/>
  <circle cx="145" cy="98" r="26" fill="#FFF" fill-opacity=".75" stroke="{ink}" stroke-width="{skl}"/>
  <circle cx="205" cy="78" r="34" fill="#FFF" fill-opacity=".65" stroke="{ink}" stroke-width="{skl}"/>
  <circle cx="268" cy="108" r="22" fill="#FFF" fill-opacity=".7" stroke="{ink}" stroke-width="{skl}"/>
  <path d="M150 95 Q158 88 165 95" fill="none" stroke="#B8E0FF" stroke-width="1.2" opacity=".8"/>
""".format(ink=INK, sk=SK, skl=SKL), "#EEF6FF")


def svg_blanket():
    return wrap("""
  <path d="M55 128 Q200 108 345 128 L350 228 Q200 248 50 228Z" fill="#A8D4F5" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M70 145 Q200 125 330 145" fill="none" stroke="#88B8E8" stroke-width="1.5" opacity=".5"/>
  <ellipse cx="200" cy="165" rx="42" ry="38" fill="#E8D4B5" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="188" cy="155" r="5" fill="{ink}"/><circle cx="212" cy="155" r="5" fill="{ink}"/>
""".format(ink=INK, sk=SK, skl=SKL), "#FFF8EE")


def svg_broom():
    return wrap("""
  <path d="M0 215 Q200 205 400 218 L400 280 L0 280Z" fill="#E0DCD5" stroke="{ink}" stroke-width="{skl}"/>
  <path d="M88 58 L92 198" stroke="#8D6E55" stroke-width="5" stroke-linecap="round"/>
  <path d="M48 205 Q85 195 118 205 L98 62 Q78 58 48 205Z" fill="#FFE566" stroke="{ink}" stroke-width="{sk}"/>
  <ellipse cx="285" cy="175" rx="32" ry="40" fill="#FFDCC8" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="278" cy="162" r="5" fill="{ink}"/>
  <circle cx="325" cy="218" r="7" fill="#D4C4B0" stroke="{ink}" stroke-width="1"/>
""".format(ink=INK, sk=SK, skl=SKL), "#FAF8F5")


def svg_seed():
    return wrap("""
  <ellipse cx="200" cy="225" rx="125" ry="32" fill="#B89878" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M198 188 Q202 128 208 72" stroke="#5A9B52" stroke-width="3.5" fill="none" stroke-linecap="round"/>
  <path d="M208 72 Q225 55 218 88 Q210 95 208 72Z" fill="#9FD49F" stroke="{ink}" stroke-width="{sk}"/>
  <ellipse cx="162" cy="175" rx="38" ry="42" fill="#FFCCAA" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="152" cy="162" r="5" fill="{ink}"/>
  <circle cx="218" cy="205" r="7" fill="#6D4C35" stroke="{ink}" stroke-width="1"/>
""".format(ink=INK, sk=SK, skl=SKL), "#F5FAF0")


def svg_paint():
    return wrap("""
  <path d="M95 48 Q200 38 305 48 L310 198 Q200 208 90 198Z" fill="#FFFDF8" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="148" cy="92" r="26" fill="#FFE97A" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M175 108 Q210 98 245 115 Q230 128 200 122 Q170 128 175 108Z" fill="#A8D4F5" stroke="{ink}" stroke-width="{skl}"/>
  <ellipse cx="185" cy="195" rx="48" ry="52" fill="#E8D4B5" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M288 118 L292 178" stroke="#8D6E55" stroke-width="4" stroke-linecap="round"/>
  <ellipse cx="295" cy="108" rx="8" ry="12" fill="#E85D5D" stroke="{ink}" stroke-width="1"/>
""".format(ink=INK, sk=SK, skl=SKL), "#FFF6EB")


def svg_turtle():
    return wrap("""
  <ellipse cx="200" cy="175" rx="58" ry="42" fill="#9FD49F" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M168 165 Q200 145 232 165 Q228 188 200 195 Q172 188 168 165Z" fill="#B8E0B8" stroke="{ink}" stroke-width="{skl}"/>
  <ellipse cx="118" cy="125" rx="28" ry="22" fill="#FFE0B8" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="108" cy="118" r="4" fill="{ink}"/>
  <path d="M285 95 Q305 75 325 88" fill="none" stroke="#FFB84D" stroke-width="2" opacity=".7"/>
""".format(ink=INK, sk=SK, skl=SKL), "#FFFBF0")


def svg_mom_sick():
    return wrap("""
  <path d="M75 145 Q200 135 325 145 L330 245 Q200 255 70 245Z" fill="#F8C8DC" stroke="{ink}" stroke-width="{sk}"/>
  <ellipse cx="200" cy="168" rx="55" ry="28" fill="#FFE8EE" stroke="{ink}" stroke-width="{skl}"/>
  <ellipse cx="118" cy="205" rx="28" ry="32" fill="#FFDCC8" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M255 172 L258 212 Q268 218 275 205" fill="#E3F2FD" stroke="{ink}" stroke-width="{skl}"/>
  <ellipse cx="268" cy="198" rx="14" ry="10" fill="#D4E8FF" stroke="{ink}" stroke-width="1"/>
""".format(ink=INK, sk=SK, skl=SKL), "#FDF2F6")


def svg_cat_milk():
    return wrap("""
  <path d="M165 195 Q155 175 175 168 Q195 162 205 178 Q212 195 188 205 Q168 208 165 195Z" fill="#FFB84D" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M168 172 L162 158 M198 172 L205 158" stroke="{ink}" stroke-width="2"/>
  <circle cx="178" cy="182" r="4" fill="{ink}"/>
  <ellipse cx="302" cy="192" rx="30" ry="38" fill="#FFDCC8" stroke="{ink}" stroke-width="{sk}"/>
  <ellipse cx="325" cy="215" rx="26" ry="14" fill="#FFFDF8" stroke="{ink}" stroke-width="{sk}"/>
""".format(ink=INK, sk=SK, skl=SKL), "#FFF6EB")


def svg_grandma():
    return wrap("""
  <path d="M118 128 Q145 95 168 128 Q155 175 118 175 Q95 155 118 128Z" fill="#E0D4CC" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M232 128 Q258 95 282 128 Q268 175 232 175 Q208 155 232 128Z" fill="#E0D4CC" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M108 128 Q118 118 128 128" fill="none" stroke="{ink}" stroke-width="1.5" opacity=".4"/>
  <path d="M272 128 Q282 118 292 128" fill="none" stroke="{ink}" stroke-width="1.5" opacity=".4"/>
  <ellipse cx="118" cy="205" rx="32" ry="36" fill="#FFDCC8" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M95 215 Q118 200 140 218" fill="none" stroke="{ink}" stroke-width="{skl}"/>
""".format(ink=INK, sk=SK, skl=SKL), "#F8F2FA")


def svg_shoes():
    return wrap("""
  <ellipse cx="200" cy="205" rx="42" ry="52" fill="#E8D4B5" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="188" cy="188" r="5" fill="{ink}"/>
  <path d="M155 232 Q168 218 185 232 Q188 245 168 248 Q148 245 155 232Z" fill="#F5B0C8" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M215 232 Q228 218 245 232 Q248 245 228 248 Q208 245 215 232Z" fill="#F5B0C8" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M162 225 L172 215 M238 225 L248 215" fill="none" stroke="{ink}" stroke-width="1.5"/>
""".format(ink=INK, sk=SK, skl=SKL), "#F2F8F0")


def svg_eating():
    return wrap("""
  <ellipse cx="200" cy="178" rx="48" ry="52" fill="#FFD9A8" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="188" cy="165" r="5" fill="{ink}"/><circle cx="212" cy="165" r="5" fill="{ink}"/>
  <ellipse cx="200" cy="225" rx="72" ry="28" fill="#FFFDF5" stroke="{ink}" stroke-width="{sk}"/>
  <ellipse cx="200" cy="218" rx="52" ry="16" fill="#F5E6C8" stroke="{ink}" stroke-width="{skl}"/>
  <path d="M288 138 L295 188" stroke="#B0BEC5" stroke-width="3" stroke-linecap="round" transform="rotate(15 288 138)"/>
""".format(ink=INK, sk=SK, skl=SKL), "#FFFDE8")


def svg_growth():
    return wrap("""
  <path d="M295 55 Q325 45 340 75 Q335 105 305 95 Q285 78 295 55Z" fill="#FFF3B0" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M305 95 L308 55" fill="none" stroke="#FFD93D" stroke-width="1.5" opacity=".5"/>
  <ellipse cx="158" cy="195" rx="36" ry="44" fill="#FFDCC8" stroke="{ink}" stroke-width="{sk}"/>
  <circle cx="148" cy="182" r="5" fill="{ink}"/>
  <ellipse cx="285" cy="175" rx="48" ry="58" fill="#F8C8DC" stroke="{ink}" stroke-width="{sk}"/>
  <path d="M200 95 L215 145 L235 125 L248 165" fill="none" stroke="#FFD93D" stroke-width="2.5" stroke-linecap="round"/>
""".format(ink=INK, sk=SK, skl=SKL), "#EEF8FC")


SVGS = [
    svg_orange, svg_teddy, svg_flowers, svg_milk, svg_chick, svg_elephant,
    svg_rice, svg_dress, svg_tree, svg_bubbles, svg_blanket, svg_broom,
    svg_seed, svg_paint, svg_turtle, svg_mom_sick, svg_cat_milk, svg_grandma,
    svg_shoes, svg_eating, svg_growth,
]
