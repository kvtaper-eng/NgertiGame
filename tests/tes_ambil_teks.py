"""Teks di script call & komentar event harus ikut ditinjau, apa pun bahasanya; kode biasa tidak."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import penerjemah as p

daftar = [
    {"code": 355, "parameters": ['$gameMessage.add("You found a key");']},
    {"code": 355, "parameters": ['this.showBanner("The door is locked")']},
    {"code": 355, "parameters": ['$gameVariables.setValue(1, $gameParty.gold() + 5);']},
    {"code": 108, "parameters": ["보물 상자를 열었다"]},
    {"code": 108, "parameters": ["Quest updated: find the old man"]},
    {"code": 108, "parameters": ["<NoPause>"]},
    {"code": 356, "parameters": ["ShowPicture hero happy"]},
]
hasil, tinjau = [], []
p.mv_daftar_list(daftar, "list", hasil, "Map001.json", tinjau)
jalur = [e["path"].split("/")[1] + ":" + e["kind"] for e in tinjau]
assert jalur == ["0:script_aman", "1:script_manual", "3:komentar", "4:komentar"], jalur
print("LULUS")
