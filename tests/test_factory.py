import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from software_factory.cli import scaffold

def test_scaffold(tmp_path):
    created = scaffold(tmp_path)
    assert (tmp_path/"factory/roles/architect.md").exists()
    assert (tmp_path/"factory/verify.py").exists()
    assert len(created) > 10

def test_scaffold_refuses_overwrite(tmp_path):
    scaffold(tmp_path)
    try:
        scaffold(tmp_path); assert False
    except FileExistsError:
        pass

def test_example_plan_valid(tmp_path):
    scaffold(tmp_path)
    sys.path.insert(0, str(tmp_path/"factory"))
    import decompose
    plan=json.loads((tmp_path/"factory/end-states/example-plan.json").read_text())
    assert decompose.validate_plan(plan)==[]
    assert decompose.topo_sort(plan["tickets"])==["T1","T2"]

def test_prompts_exist():
    root=Path(__file__).resolve().parent.parent
    for f in ["MUSE.md","CLAUDE.md","AGENTS.md","GROK.md"]:
        assert "end state" in (root/"prompts"/f).read_text()

def test_full_team_roster(tmp_path):
    created=scaffold(tmp_path)
    for role in ["research","product-manager","designer","architect","delivery","intake","frontend-builder","backend-builder","ai-builder","data-builder","qa","evals","security","devops-sre","support-feedback","planner","verifier","reviewer","merger"]:
        assert (tmp_path/f"factory/roles/{role}.md").exists(), role
    for tpl in ["research-brief","product-plan","design-brief","handoff","eval-plan","security-review","release","incident-feedback"]:
        assert (tmp_path/f"factory/templates/{tpl}.md").exists(), tpl
    sys.path.insert(0,str(tmp_path/"factory")); import roster
    assert roster.check(tmp_path/"factory")==[]
    assert len(created)>35
