from pathlib import Path


SKILLS = Path(__file__).resolve().parents[3] / 'plugins/wf/skills'
INTERVIEW = (SKILLS / 'interview/SKILL.md').read_text()
IDEA = (SKILLS / 'idea/SKILL.md').read_text()
GRILL = (SKILLS / 'design/playbooks/grill.md').read_text()


def test_interview_is_standalone_and_reassesses_unanswered_questions():
    assert 'name: interview' in INTERVIEW
    assert 'sub-agent with a fresh context window' in INTERVIEW
    assert '`research`' not in INTERVIEW and '`challenge`' not in INTERVIEW
    assert 'Reassess unanswered questions' in INTERVIEW
    assert 'Never interpret silence as agreement' in INTERVIEW
    assert 'whole unresolved frontier in one round' in INTERVIEW


def test_callers_supply_investigation_instruments():
    assert '`interview` skill' in IDEA and '`research`' in IDEA
    assert '`challenge`' not in IDEA
    assert all(f'`{skill}`' in GRILL for skill in ('interview', 'research', 'challenge'))
    assert 'Ask one ready question at a time' in GRILL
    assert 'checklist-backed Feature Assumption' in GRILL
    assert '## Closing sweep' in GRILL


def test_idea_template_has_modified_date_and_intent_sections():
    template = (SKILLS / 'idea/templates/idea.template.md').read_text()
    assert 'templates/idea.template.md' in IDEA
    assert 'ideas/<idea-slug>/idea.md' in IDEA
    assert 'Last modified: {{YYYY-MM-DD}}' in template
    assert 'Author:' not in template and 'Status:' not in template
    assert [line for line in template.splitlines() if line.startswith('## ')] == [
        '## Problem',
        '## Proposed outcome',
        '## Affected users and systems',
        '## Constraints',
        '## Open questions',
    ]
