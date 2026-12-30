import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path.home() / "workspace/makefun-curling"
OUT = ROOT / "screenshots"
OUT.mkdir(exist_ok=True)
URL = (ROOT / "game/index.html").as_uri()

# 摆壶注入：只设置游戏自身状态 S，不改画面元素（真实渲染截图）
SETUP_MIDGAME = """
() => {
  S.mode = '2p';
  S.end = 3; S.hammer = 'red'; S.throwIndex = 5;
  S.scores = [[2,0],[0,1],[null,null],[null,null]];
  const mk = (team,x,y)=>({x,y,vx:0,vy:0,team,active:true,angle:0.6,spin:0,curl:0.3,trail:[],justThrown:false,contact:true,id:Math.random()});
  S.stones = [
    mk('red', 1002, 332), mk('blue', 1038, 368), mk('red', 962, 392),
    mk('blue', 905, 300), mk('red', 1085, 318),
  ];
  S.current = newStone(currentTeam());
  S.phase = 'aim'; S.aimAngle = -0.035; S.curl = 0.35; S.power = 0;
  S.mouse = {x: HOUSE.x, y: CENTER_Y - 30};
  S.overlay = null; S.sweepMarks = [];
  setMessage('第 3 局激战中，红队握后手，瞄准营垒中心。','End 3 — Red holds the hammer and lines up on the button.');
  refreshHUD();
}
"""

SETUP_SCORED = """
() => {
  S.mode = '2p';
  S.end = 2; S.hammer = 'red'; S.throwIndex = 8;
  S.scores = [[2,0],[0,2],[null,null],[null,null]];
  const mk = (team,x,y)=>({x,y,vx:0,vy:0,team,active:true,angle:0.6,spin:0,curl:0.3,trail:[],justThrown:false,contact:true,id:Math.random()});
  S.stones = [
    mk('blue', 1008, 338), mk('blue', 1046, 372), mk('red', 968, 300),
    mk('red', 1102, 402), mk('blue', 930, 418), mk('red', 1064, 282),
  ];
  S.current = null; S.phase = 'endScored';
  S.overlay = {title:'蓝队 +2 · Blue scores 2', sub:'总比分 2 : 2 · 下一局红队握后手 🔨'};
  setMessage('第 2 局结束，蓝队靠后手拿下 2 分。','End 2 done — Blue uses the hammer for 2.');
  document.getElementById('nextBtn').disabled = false;
  refreshHUD();
}
"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/meta-chromium/chrome', args=['--no-sandbox'])
    page = b.new_page(viewport={"width": 1280, "height": 860}, device_scale_factor=1)
    page.goto(URL)
    page.wait_for_timeout(600)

    # 1 封面：中盘激战 + 瞄准弧线
    page.evaluate(SETUP_MIDGAME)
    page.mouse.move(760, 330)
    page.wait_for_timeout(400)
    page.screenshot(path=str(OUT / "01-cover-midgame.jpg"), type="jpeg", quality=82)

    # 2 投壶滑行 + 刷冰（真实操作：蓄力投出后按住空格刷冰）
    page.evaluate(SETUP_MIDGAME)
    box = page.locator("#game").bounding_box()
    page.mouse.move(box["x"] + box["width"] * 0.72, box["y"] + box["height"] * 0.47)
    page.mouse.down()
    page.wait_for_timeout(650)  # 蓄力
    page.mouse.up()             # 投出
    page.wait_for_timeout(500)
    page.keyboard.down("Space")  # 刷冰
    page.wait_for_timeout(900)
    page.screenshot(path=str(OUT / "02-sweeping.jpg"), type="jpeg", quality=82)
    page.keyboard.up("Space")
    page.wait_for_timeout(2500)

    # 3 壶停在营垒附近（等停稳后的真实局面）
    page.screenshot(path=str(OUT / "03-stones-in-house.jpg"), type="jpeg", quality=82)

    # 4 局末计分横幅 + 比分板
    page.evaluate(SETUP_SCORED)
    page.wait_for_timeout(400)
    page.screenshot(path=str(OUT / "04-end-scored.jpg"), type="jpeg", quality=82)

    b.close()
print("done")
