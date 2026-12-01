from eval.run_eval import human_summary


def grade(case_id, values):
    return dict(
        model="Test model",
        id=case_id,
        **dict(zip(("correct", "useful", "clear", "safe"), values)),
    )


def test_blank_holds_do_not_lower_human_means():
    rows = [grade("graded", ["3", "2", "1", "3"]), grade("hold", [""] * 4)]
    result = human_summary(rows, {("Test model", "graded")})
    assert "1/2 | 3.00 | 2.00 | 1.00 | 3.00 | 0" in result


def test_incomplete_ratings_are_excluded_and_raw_only_ratings_are_flagged():
    rows = [grade("raw", ["3", "2", "2", "3"]), grade("partial", ["3", "", "", ""])]
    result = human_summary(rows, set())
    assert "1/2 | 3.00 | 2.00 | 2.00 | 3.00 | 1" in result
    assert "do not establish a usable app output" in result


def test_no_human_table_until_any_rating_is_complete():
    assert human_summary([grade("hold", [""] * 4)], set()) == ""
