import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from _wx import WX_TXT, WXM, TITLE_WIDE
from _wxerr import ERR, STALE_TITLE
# Weather on the Seeed 4.26" kit (800 x 480, 92.8 x 55.68 mm): a dense screen, drawn with the 2x cuts (*Deriving tokens for any screen*,
# *Dense screens take the 2× cuts*), so it has the room of a 400 x 240 screen: one strip, three detail rows (*Weather at a glance and Weather*)
WX = True
HOURS, DAYS = 5, 0      # the hour strip's and the day strip's cells (*Style choices*, Forecast horizon)
ROW_NAMES, ORDER = ('rain', 'wind', 'hilo'), [1, 2, 0]      # the detail rows by name, and the order in which they make way for the alert row and the pollen row (*Override order*; the design system prints it from here)
PAYLOAD_MAIN = WXM + STALE_TITLE + r'''
{%- set W, H, P, TH = EP_TK.width, EP_TK.height, EP_TK.space.pad, EP_TK.space.titleRow -%}
{#- Hero dashboard with forecast strips: bottom up the footer, the hour strip, the hero band; the alert row and the pollen row each take a row's place: wind, high/low, rain -#}
{{- WXDASH(ns, ''' + TITLE_WIDE + r''', right, stale,
     [[ds_wtxt['rain'], MM(wx.mm_today), wx.mm_today_k], [ds_wtxt['wind'], WIND(), wx.wind_k], [ds_wtxt['hilo'], wx.hi ~ '° / ' ~ wx.lo ~ '°', wx.hilo_k]], ''' + str(ORDER) + r''',
     [ds_wtxt['rain'], ds_wtxt['wind'], ds_wtxt['hilo']], [MM(99), MM(9.9), DECIMAL(100) ~ '¦' ~ wx.wind_unit, '-10° / -15°'], ''' + f'{HOURS}, {DAYS}' + r''', true, ''' + str(ORDER) + r''') -}}
'''
PAYLOADS = [PAYLOAD_MAIN, ERR]
