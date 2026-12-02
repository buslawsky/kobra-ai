import json
from pathlib import Path
from typing import Any
DATA_FILE=Path("tasks.json")
def load_tasks(path:Path=DATA_FILE)->list[dict[str,Any]]:
    if not path.exists(): return []
    try: data=json.loads(path.read_text(encoding="utf-8"))
    except (OSError,json.JSONDecodeError) as exc: raise RuntimeError(f"Cannot load {path}") from exc
    if not isinstance(data,list): raise ValueError("task data must be a list")
    return data
def save_tasks(tasks:list[dict[str,Any]],path:Path=DATA_FILE)->None:
    path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_suffix(path.suffix+".tmp")
    temp.write_text(json.dumps(tasks,indent=2),encoding="utf-8")
    temp.replace(path)
def add_task(tasks:list[dict[str,Any]],title:str,priority:int)->None:
    clean=title.strip()
    if not clean: raise ValueError("title is required")
    if priority not in (1,2,3): raise ValueError("priority must be 1, 2, or 3")
    next_id=max((row["id"] for row in tasks),default=0)+1
    tasks.append({"id":next_id,"title":clean,"priority":priority,"done":False})
def show(tasks:list[dict[str,Any]])->None:
    for row in sorted(tasks,key=lambda x:(-x["priority"],x["id"])):
        print(f"[{ 'x' if row['done'] else ' ' }] {row['title']}")
def main()->None:
    tasks=load_tasks(); show(tasks)
    title=input("New task, blank to quit: ").strip()
    if title: add_task(tasks,title,2); save_tasks(tasks)
if __name__=="__main__": main()
