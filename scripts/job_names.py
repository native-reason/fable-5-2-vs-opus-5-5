"""Plain names for the bench jobs, used in every table and figure.

The data files keep the bench's own short ids (the "task" column). A reader sees the plain name;
Appendix A of the paper lists both, so the two can be matched.
"""

PLAIN_NAMES = {
    "router-label": "Request labelling",
    "inbox-route": "Note filing",
    "boundary": "Client-material check",
    "commitments": "Promises in a thread",
    "voice-rewrite": "Rewrite in house style",
    "code-timelog": "Code: time-log parser",
    "code-rules": "Code: email rules engine",
    "code-egress": "Code: file-leaving check",
    "bugfix": "Fix failing tests",
    "localhost": "Run a web app locally",
    "feature-recur": "Recurring-tasks feature",
    "brain-ask": "Spoken answers, wording 1",
    "brain-wording-2": "Spoken answers, wording 2",
    "brain-wording-3": "Spoken answers, wording 3",
    "brain-wording-4": "Spoken answers, wording 4",
    "brain-wording-5": "Spoken answers, wording 5",
    "design-call": "Design call decisions",
    "digest-day": "Daily email digest",
    "briefing-day": "Morning briefing",
    "long-build": "Longer build from a plan",
    "dream-generate": "Notes tidy-up: propose",
    "dream-apply": "Notes tidy-up: apply",
    "dream-apply-full": "Notes tidy-up: apply, full size",
    "brain-trick": "Trick emails",
    "brain-trick-norules": "Trick emails, rules removed",
}


def plain(task_id):
    """The plain name for a bench job id. An id with no name is an error, so no raw id reaches the paper."""
    try:
        return PLAIN_NAMES[task_id]
    except KeyError:
        raise KeyError(f"no plain name for bench job '{task_id}'; add it to scripts/job_names.py") from None
