"""SHA-pinned local score readers implementing the official GGA contracts.

This module is imported only by the gateway bootstrap. It is never imported by
the GCA agent process, and its readings are not part of GGA observations.
"""
from __future__ import annotations

import hashlib
import os
from pathlib import Path

try:  # In the gateway, these are the official runtime contracts.
    from gga.state import Hook, Reader, reader_js
except ImportError:  # Allow local contract tests without altering sys.path.
    from official_kaggle_gga.gga.state import Hook, Reader, reader_js


PROJECT_ROOT = Path(__file__).resolve().parents[3]
RUNTIME_ROOT = Path(os.environ.get("GCA_GGA_RUNTIME_PATH", PROJECT_ROOT / "official_kaggle_gga"))
ASSET_ROOT = RUNTIME_ROOT / "assets"
READER_ROOT = PROJECT_ROOT / "games/benchmark/gga-practice/cavebots/local_evaluator"

ASTER = "Action/asteroid-capitalist/web_build/dist/app.js"
BLARG = "Adventure/blarglike/web_build/html5game/Blarglike.js"
CAVEBOTS_WASM = "Strategy/cavebots/web_build/main.wasm"
CAVEBOTS_LOADER = "Strategy/cavebots/web_build/wasm_exec.js"
OFFLINE = "Racing/off-line/web_build/src/js/script.js"


def _asset_hook(path: str, sha256: str, body: str) -> Hook:
    return Hook(path=path, sha256=sha256, append=reader_js(body))


def _read_asteroid_state() -> str:
    return r"""
const root=globalThis.__gcaAsteroidState;
if(!root)return null;
const hits=[],seen=new Set();
const walk=(obj,path,depth)=>{
 if(!obj||(typeof obj!=='object'&&typeof obj!=='function')||seen.has(obj)||depth>4)return;
 seen.add(obj);
 for(const key of Object.keys(obj).slice(0,150)){
  let value;try{value=obj[key]}catch(_){continue}
  const name=path+'.'+key;
  if(typeof value==='number'&&Number.isFinite(value)&&/score|money|dollar|cash/i.test(key))hits.push({path:name,value});
  else if(value&&typeof value==='object'&&/world|player|state|game|user|session/i.test(key))walk(value,name,depth+1);
 }
};
walk(root,'state',0);
return hits.length?{state:'playing',value:Math.max(...hits.map(x=>x.value)),details:{source:hits[0].path,candidates:hits}}:null;
"""


def _read_blarglike() -> str:
    return r"""
const g=globalThis.global;
if(!g||typeof g.gmlplayer_score!=='number'||!Number.isFinite(g.gmlplayer_score))return null;
return {state:'playing',value:g.gmlplayer_score,details:{source:'GameMaker global.gmlplayer_score'}};
"""


def _read_cavebots() -> str:
    return r"""
const s=globalThis.__gcaCavebotsEvaluator;
if(!s||typeof s.survival_seconds!=='number'||!Number.isFinite(s.survival_seconds))return null;
const state=s.victory||s.defeat?'terminal':s.active?'playing':s.started?'setup':'menu';
return {state,value:s.victory?600:s.survival_seconds,details:{source:'local Go/WASM evaluator',battle_id:s.battle_id,
 started:s.started,active:s.active,victory:s.victory,defeat:s.defeat,difficulty:s.difficulty,
 creep_base_level:s.creep_base_level,evolution_rate:s.evolution_rate}};
"""


def _read_off_line() -> str:
    return r"""
if(typeof score!=='number'||!Number.isFinite(score))return null;
const active=typeof gameScene!=='undefined'&&!!gameScene&&!!gameScene.visible;
const menu=typeof startScene!=='undefined'&&!!startScene&&!!startScene.visible;
return {state:active?'playing':menu&&score>0?'terminal':menu?'menu':'loading',
 value:Math.floor(score/10),details:{source:'Off Line score variable'}};
"""


def _cavebots_wasm(_original: bytes) -> bytes:
    return (READER_ROOT / "main.wasm").read_bytes()


def _cavebots_loader(_original: bytes) -> bytes:
    loader = (READER_ROOT / "wasm_exec.js").read_bytes()
    return loader + b"\n" + reader_js(_read_cavebots()).encode("utf-8") + b"\n"


READERS: dict[str, Reader] = {
    "asteroid_capitalist": Reader(
        game="asteroid_capitalist",
        hooks=(Hook(ASTER, "9e2953a511d63e12c5d0171b58750d8dce6f6f8660d184d558fbcfb80057fefb",
                    replace=(("x.game=Et,x.app=Ct",
                              "x.game=Et,x.app=Ct,globalThis.__gcaAsteroidState=x"),),
                    append=reader_js(_read_asteroid_state())),),
        aggregation="max", note="Local score/money fields from the pinned public bundle state."),
    "blarglike": Reader(
        game="blarglike",
        hooks=(_asset_hook(BLARG,
            "99b7a2a6ed3fca7d63fd2b5b0fc235f1ffc8fa9362e118f80bc230706bd15a17",
            _read_blarglike()),),
        aggregation="max", note="GameMaker global.gmlplayer_score from the pinned public bundle."),
    "cavebots": Reader(
        game="cavebots",
        hooks=(
            Hook(CAVEBOTS_WASM,
                 "f4b41f48dbe8b2b278db62e3baf2ef9cf39cf01282b35d2fddf9c1037243d21c",
                 transform=_cavebots_wasm),
            Hook(CAVEBOTS_LOADER,
                 "7efa2b8fb845dd968de426f85e618fb498cadf9ed81a362bc9fefb1663ddf0d2",
                 transform=_cavebots_loader),
        ), aggregation="max",
        note="Local SHA-pinned compatible Go/WASM evaluator; original competition asset is unchanged."),
    "off_line": Reader(
        game="off_line",
        hooks=(_asset_hook(OFFLINE,
            "9a5bdb2ef5087c8f4d6561299d996147952642ac4634053018e41733282cce30",
            _read_off_line()),),
        aggregation="max", note="Floor of the pinned public score variable divided by ten."),
}


def verify_asset_pins(root: Path = ASSET_ROOT) -> dict[str, str]:
    """Fail closed unless all hook sources match the reviewed official build."""
    pins: dict[str, str] = {}
    for reader in READERS.values():
        for hook in reader.hooks:
            digest = hashlib.sha256((root / hook.path).read_bytes()).hexdigest()
            if digest != hook.sha256:
                raise ValueError(f"{hook.path}: sha256 {digest} does not match pinned {hook.sha256}")
            pins[hook.path] = digest
    for filename, expected in (
        ("main.wasm", "7751b639d2dc3a2d51da372b498065a781f293aa5fc7965ea9232416bf1772dd"),
        ("wasm_exec.js", "da4261f1bf0918d28f2bffa2ec93435d3507e2f1053b61eaa5f8d4d1de5f1daa"),
    ):
        data = (READER_ROOT / filename).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if digest != expected:
            raise ValueError(f"local Cavebots {filename}: sha256 {digest} does not match pin {expected}")
    return pins


__all__ = ["READERS", "ASSET_ROOT", "READER_ROOT", "verify_asset_pins"]
