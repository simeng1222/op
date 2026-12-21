import pathlib
import re

PATH = pathlib.Path('index.html')
CSS_ANCHOR = '/* ==========================================================================\n   照片气泡 / 悄悄话'
HTML_PATTERN = re.compile(r'(?P<fig>    </figure>\n)(?P<section>  </section>\n\n  <footer class="footer">)')

CSS = r'''/* ==========================================================================
   最后一页的秘密：星尘蛋糕入口
   ========================================================================== */
.secret-portal{
  position:relative;display:flex;align-items:center;gap:16px;
  width:min(100%,460px);margin:36px auto 0;padding:16px 18px;
  border-radius:18px;border:1px solid rgba(234,215,173,.26);
  color:#f5ead4;text-align:left;text-decoration:none;overflow:hidden;
  background:
    radial-gradient(circle at 17% 22%,rgba(255,248,226,.88) 0 1px,transparent 1.5px),
    radial-gradient(circle at 73% 27%,rgba(203,225,255,.62) 0 1px,transparent 1.5px),
    radial-gradient(circle at 87% 74%,rgba(255,244,214,.62) 0 1px,transparent 1.5px),
    radial-gradient(circle at 61% 82%,rgba(255,244,214,.45) 0 .8px,transparent 1.2px),
    radial-gradient(ellipse at 84% 4%,rgba(235,208,152,.18) 0%,rgba(235,208,152,0) 62%),
    linear-gradient(135deg,#070c17 0%,#0b1423 56%,#101b2c 100%);
  box-shadow:0 16px 38px rgba(34,47,58,.18),inset 0 1px 0 rgba(255,255,255,.06);
  transition:transform .35s ease,box-shadow .35s ease,border-color .35s ease;
  -webkit-tap-highlight-color:transparent;
}
html.anim .secret-portal.reveal{
  transition:opacity .8s cubic-bezier(.2,.7,.2,1),transform .8s cubic-bezier(.2,.7,.2,1),box-shadow .35s ease,border-color .35s ease;
}
.secret-portal::after{
  content:"";position:absolute;inset:0;z-index:0;pointer-events:none;
  background:radial-gradient(circle at 74% 50%,rgba(224,199,148,.09) 0%,rgba(224,199,148,0) 60%);
}
.secret-portal>*{position:relative;z-index:1;}
.secret-portal:hover,
html.anim .secret-portal.reveal.in:hover{
  transform:translateY(-3px);
  border-color:rgba(243,223,180,.48);
  box-shadow:0 22px 50px rgba(34,47,58,.24),inset 0 1px 0 rgba(255,255,255,.08);
}
.secret-portal:focus-visible{outline:2px solid rgba(168,195,207,.85);outline-offset:4px;}
.portal-icon{
  flex:none;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;
  color:#ead4a4;border:1px solid rgba(234,213,170,.34);
  background:radial-gradient(circle at 42% 30%,rgba(250,232,190,.15),rgba(250,232,190,.03) 70%);
  box-shadow:inset 0 0 0 4px rgba(8,14,26,.35);
}
.portal-icon svg{display:block;width:28px;height:28px;}
.portal-copy{display:flex;flex-direction:column;min-width:0;}
.portal-kicker{font-family:var(--font-sans);font-size:10.5px;line-height:1.4;letter-spacing:.2em;color:rgba(231,215,181,.62);}
.portal-title{margin-top:4px;font-family:var(--font-serif);font-size:clamp(18px,3.6vw,21px);font-weight:700;line-height:1.45;letter-spacing:.08em;color:#f7eedb;}
.portal-sub{margin-top:4px;font-family:var(--font-hand);font-size:clamp(12.5px,2.6vw,14px);line-height:1.65;letter-spacing:.04em;color:rgba(232,221,203,.72);}
.portal-arrow{
  flex:none;margin-left:auto;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;
  color:#edd7a9;border:1px solid rgba(235,214,170,.34);background:rgba(234,212,170,.05);
  transition:transform .32s ease,background-color .32s ease,border-color .32s ease;
}
.portal-arrow svg{display:block;width:17px;height:17px;}
.secret-portal:hover .portal-arrow{transform:translateX(3px);background:rgba(235,216,177,.12);border-color:rgba(242,223,183,.56);}
@media (max-width:480px){
  .secret-portal{gap:13px;margin-top:30px;padding:14px;border-radius:16px;}
  .portal-icon{width:45px;height:45px;}
  .portal-icon svg{width:24px;height:24px;}
  .portal-kicker{font-size:10px;letter-spacing:.16em;}
  .portal-title{font-size:18px;letter-spacing:.06em;}
  .portal-sub{font-size:12.5px;}
  .portal-arrow{width:32px;height:32px;}
}

'''

HTML = r'''    <a class="secret-portal reveal" href="cake.html" aria-label="推开这扇小门，进入星尘生日蛋糕">
      <span class="portal-icon" aria-hidden="true">
        <svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M15 41V24c0-5.5 4.1-10 9-10s9 4.5 9 10v17"/>
          <path d="M9 41h30"/>
          <path d="M24 18.5l1.7 4.1 4.2 1.7-4.2 1.7L24 30l-1.7-4-4.2-1.7 4.2-1.7z" fill="currentColor" stroke="none"/>
          <circle cx="18.5" cy="33.5" r="1" fill="currentColor" stroke="none" opacity=".8"/>
          <circle cx="29.5" cy="37" r="1.1" fill="currentColor" stroke="none" opacity=".65"/>
        </svg>
      </span>
      <span class="portal-copy">
        <span class="portal-kicker">最后一页的秘密</span>
        <span class="portal-title">轻轻推开这扇小门</span>
        <span class="portal-sub">门后，是只为你亮起的星尘</span>
      </span>
      <span class="portal-arrow" aria-hidden="true">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>
      </span>
    </a>'''


def main():
    data = PATH.read_bytes()
    text = data.decode('utf-8')
    eol = '\r\n' if '\r\n' in text else '\n'
    lf = text.replace('\r\n', '\n')

    if 'class="secret-portal reveal"' in lf:
        print('The homepage already contains the stardust portal. Nothing to do.')
        return

    if CSS_ANCHOR not in lf:
        raise SystemExit('CSS insertion point was not found in index.html')
    if lf.count(CSS_ANCHOR) != 1:
        raise SystemExit('CSS insertion point is not unique in index.html')
    lf = lf.replace(CSS_ANCHOR, CSS + CSS_ANCHOR, 1)

    if len(HTML_PATTERN.findall(lf)) != 1:
        raise SystemExit('Finale insertion point was not found exactly once in index.html')
    lf = HTML_PATTERN.sub(lambda m: m.group('fig') + HTML + '\n' + m.group('section'), lf, count=1)

    if 'class="secret-portal reveal"' not in lf:
        raise SystemExit('Portal was not inserted')
    if eol == '\r\n':
        lf = lf.replace('\n', '\r\n')
    PATH.write_bytes(lf.encode('utf-8'))
    print('Added the stardust portal to index.html')


if __name__ == '__main__':
    main()
