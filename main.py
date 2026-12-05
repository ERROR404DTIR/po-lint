import sys,ast
from pathlib import Path
def lint(t):
 e=[];entries=[];cur=None;field=None
 for n,l in enumerate(t.splitlines(),1):
  s=l.strip()
  if s.startswith("msgid "):
   if cur:entries.append(cur)
   try:cur=[ast.literal_eval(s[6:]),"",n]
   except Exception:e.append(f"{n}: invalid msgid");cur=["","",n]
   field=0
  elif s.startswith("msgstr "):
   try:cur[1]=ast.literal_eval(s[7:])
   except Exception:e.append(f"{n}: invalid msgstr")
   field=1
  elif s.startswith('"') and cur and field is not None:
   try:cur[field]+=ast.literal_eval(s)
   except Exception:e.append(f"{n}: bad continuation")
 if cur:entries.append(cur)
 seen=set()
 for msg,tr,n in entries:
  if msg in seen:e.append(f"{n}: duplicate {msg!r}")
  seen.add(msg)
  if msg and not tr:e.append(f"{n}: untranslated {msg!r}")
 return e
if __name__=="__main__":
 try:e=lint(Path(sys.argv[1]).read_text());print("\n".join(e) if e else "No catalog issues.")
 except Exception as x:print(x);raise SystemExit(2)
 raise SystemExit(bool(e))