from quantumswe.schemas import NormalizedIssue


def test_issue_normalization_handles_key_drift():
    raw = {
        "Index": 100,
        "Project Name": "qiskit",
        "Project Link": "https://github.com/Qiskit/qiskit",
        "Task Type": "Bug Fix",
        "Fix Commit": "abc",
        "Fix Files": [
            {"file name": "foo.py", "1ines": [[1, 3]]},
            {"file_name": "bar.py", "lines": [[4, 5]]},
        ],
        "Issue Link": "https://github.com/issue/1",
        "Issue Title": "Bug title",
        "Issue Description": "Bug body",
    }
    normalized = NormalizedIssue.from_raw(raw).to_dict()
    assert normalized["fix_files"][0]["file_name"] == "foo.py"
    assert normalized["fix_files"][0]["lines"] == [[1, 3]]
    assert normalized["fix_files"][1]["file_name"] == "bar.py"
