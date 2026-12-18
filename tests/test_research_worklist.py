from tools.research import worklist


def test_index_theses_newest_date_wins():
    assert worklist.index_theses(
        [
            "AAPL-2026-06-01.md",
            "AAPL-2026-07-10.md",
            "BRK.B-2026-07-01.md",
            "README.md",
            "verdicts.log",
        ]
    ) == {"AAPL": "2026-07-10", "BRK.B": "2026-07-01"}


def test_list_theses_reads_a_directory(tmp_path):
    (tmp_path / "AAPL-2026-06-01.md").write_text("x")
    (tmp_path / "AAPL-2026-07-10.md").write_text("x")
    (tmp_path / "README.md").write_text("not a thesis")
    assert worklist.list_theses(tmp_path) == {"AAPL": "2026-07-10"}


def test_list_theses_missing_dir_is_empty(tmp_path):
    assert worklist.list_theses(tmp_path / "nope") == {}


def test_newest_verdict_lines_skips_comments_and_short_lines():
    lines = [
        "# a comment line with plenty of fields in it",
        "  # indented comment",
        "garbage",
        "2026-07-01 STNE UNPROVEN conditions=6",
    ]
    assert worklist.newest_verdict_lines(lines) == {
        "STNE": ("2026-07-01", "2026-07-01 STNE UNPROVEN conditions=6")
    }


def test_newest_verdict_lines_later_line_wins_a_date_tie():
    lines = [
        "2026-07-01 PEGA FLAWED first",
        "2026-07-01 PEGA FLAWED second",
    ]
    assert worklist.newest_verdict_lines(lines)["PEGA"][1].endswith("second")


def test_newest_verdict_lines_newest_date_wins_regardless_of_order():
    lines = [
        "2026-08-03 CHKP FLAWED newer",
        "2026-07-26 CHKP FLAWED older",
    ]
    assert worklist.newest_verdict_lines(lines)["CHKP"] == (
        "2026-08-03",
        "2026-08-03 CHKP FLAWED newer",
    )


def test_due_reopens_includes_today_and_overdue_excludes_future():
    newest = {
        "NICE": ("2026-07-27", "2026-07-27 NICE UNPROVEN reopen=2026-08-05:q2-print"),
        "OLD": ("2026-06-20", "2026-06-20 OLD UNPROVEN reopen=2026-07-01:print"),
        "INTU": ("2026-07-30", "2026-07-30 INTU UNPROVEN reopen=2026-08-20:fy27-guide"),
    }
    assert worklist.due_reopens(newest, "2026-08-05") == [
        ("OLD", "2026-07-01", "print", "2026-06-20"),
        ("NICE", "2026-08-05", "q2-print", "2026-07-27"),
    ]


def test_due_reopens_excludes_event_triggers():
    newest = {"GFI": ("2026-07-01", "2026-07-01 GFI UNPROVEN reopen=event:tarkwa-renewal")}
    assert worklist.due_reopens(newest, "2026-08-05") == []


def test_due_reopens_ignores_lines_with_no_trigger():
    newest = {"CSU": ("2026-07-10", "2026-07-10 CSU UNPROVEN conditions=6 refuted=0")}
    assert worklist.due_reopens(newest, "2026-08-05") == []


def test_due_reopens_sorted_by_date_then_ticker():
    newest = {
        "PAYC": ("2026-07-30", "2026-07-30 PAYC UNPROVEN reopen=2026-08-05:b"),
        "NICE": ("2026-07-27", "2026-07-27 NICE UNPROVEN reopen=2026-08-05:a"),
        "PRIM": ("2026-07-30", "2026-07-30 PRIM UNPROVEN reopen=2026-08-04:c"),
    }
    assert [r[0] for r in worklist.due_reopens(newest, "2026-08-05")] == [
        "PRIM",
        "NICE",
        "PAYC",
    ]


def test_open_event_triggers_lists_events_sorted_by_ticker():
    newest = {
        "TSLA": ("2026-07-27", "2026-07-27 TSLA FLAWED reopen=event:robotaxi-miles"),
        "GFI": ("2026-07-27", "2026-07-27 GFI UNPROVEN reopen=event:tarkwa-renewal"),
        "NICE": ("2026-07-27", "2026-07-27 NICE UNPROVEN reopen=2026-08-05:q2-print"),
        "CSU": ("2026-07-10", "2026-07-10 CSU UNPROVEN conditions=6 refuted=0"),
    }
    assert worklist.open_event_triggers(newest) == [
        ("GFI", "tarkwa-renewal", "2026-07-27"),
        ("TSLA", "robotaxi-miles", "2026-07-27"),
    ]


def test_open_event_triggers_only_newest_line_counts():
    """A re-research retires the old event trigger via newest_verdict_lines;
    what reaches open_event_triggers is already one line per ticker."""
    lines = [
        "2026-07-01 GFI UNPROVEN reopen=event:tarkwa-renewal",
        "2026-08-01 GFI SOUND conditions=4 refuted=0",
    ]
    assert worklist.open_event_triggers(worklist.newest_verdict_lines(lines)) == []


def test_unresearched_preserves_screen_order():
    theses = {"ADBE": "2026-07-26", "GDDY": "2026-08-03"}
    assert worklist.unresearched(["GDDY", "LDOS", "ADBE", "CI"], theses) == ["LDOS", "CI"]


def test_worklists_are_disjoint_when_the_thesis_is_named_correctly(tmp_path):
    """A reopen ticker has a thesis, so it is not un-researched -- but that
    holds only through the FILENAME, which is why this drives list_theses over
    a real directory instead of a hand-built index. A misnamed file (`-v2`,
    lowercase) breaks the property, and build() then dedupes: see
    test_build_counts_a_ticker_in_both_lists_once_under_max."""
    (tmp_path / "NICE-2026-07-27.md").write_text("x")
    (tmp_path / "NICE-2026-07-27-v2.md").write_text("misnamed sibling, unindexed")
    newest = {"NICE": ("2026-07-27", "2026-07-27 NICE UNPROVEN reopen=2026-08-05:q2-print")}
    new = worklist.unresearched(["NICE", "LDOS"], worklist.list_theses(tmp_path))
    reopens = {r[0] for r in worklist.due_reopens(newest, "2026-08-05")}
    assert reopens == {"NICE"}
    assert new == ["LDOS"]
    assert set(new).isdisjoint(reopens)


def test_build_events_outside_the_max_cap(tmp_path):
    """--max caps dispatchable names only; the event verification list must
    never lose a row to it."""
    (tmp_path / "GFI-2026-07-27.md").write_text("x")
    (tmp_path / "NICE-2026-07-27.md").write_text("x")
    (tmp_path / "verdicts.log").write_text(
        "2026-07-27 GFI UNPROVEN reopen=event:tarkwa-renewal\n"
        "2026-07-27 NICE UNPROVEN reopen=2026-08-05:q2-print\n"
    )
    doc = worklist.build("unused.db", tmp_path, "2026-08-10", "reopen", max_n=1)
    assert doc["reopens"][0][0] == "NICE"
    assert doc["events"] == [("GFI", "tarkwa-renewal", "2026-07-27")]
    assert doc["dropped"] == []


def test_format_worklist_events_open_but_nothing_due(tmp_path):
    (tmp_path / "GFI-2026-07-27.md").write_text("x")
    (tmp_path / "verdicts.log").write_text("2026-07-27 GFI UNPROVEN reopen=event:tarkwa-renewal\n")
    doc = worklist.build("unused.db", tmp_path, "2026-08-10", "reopen", max_n=None)
    out = "\n".join(worklist.format_worklist(doc))
    assert "GFI  event:tarkwa-renewal  (thesis 2026-07-27)" in out
    assert "nothing auto-due" in out
    assert "VERIFIED" in out


def test_reopen_field_re_matches_event_and_dated():
    assert worklist.REOPEN_FIELD_RE.search("x reopen=event:slug").group(1) == "event"
    assert worklist.REOPEN_FIELD_RE.search("x reopen=2026-08-05:slug").group(1) == "2026-08-05"
    assert worklist.REOPEN_DATED_RE.search("x reopen=event:slug") is None


# --- D. requested names (open research-request issues) ---------------------

ISSUE_BODY = "### Ticker\n\nktb\n\n### Why this one?\n\nCheap denim. See the 10-K.\n"


def _issue(
    number, title="Research: TICKER", body=ISSUE_BODY, login="alice", created="2026-10-30T18:00:00Z"
):
    return {
        "number": number,
        "title": title,
        "body": body,
        "author": {"login": login},
        "createdAt": created,
    }


def test_form_field_reads_the_section_and_treats_no_response_as_absent():
    assert worklist.form_field(ISSUE_BODY, "Ticker") == "ktb"
    assert worklist.form_field(ISSUE_BODY, "Why this one?") == "Cheap denim. See the 10-K."
    assert (
        worklist.form_field(
            "### Ticker\n\nKTB\n\n### Why this one?\n\n_No response_\n", "Why this one?"
        )
        is None
    )
    assert worklist.form_field("free text, no form", "Ticker") is None


def test_parse_requests_prefers_the_form_field_over_the_title_and_uppercases():
    reqs, invalid = worklist.parse_requests([_issue(7, title="Research: WRONG")])
    assert invalid == []
    assert reqs == [
        {
            "ticker": "KTB",
            "number": 7,
            "author": "alice",
            "opened": "2026-10-30",
            "why": "Cheap denim. See the 10-K.",
            "duplicates": [],
        }
    ]


def test_parse_requests_falls_back_to_the_title_when_the_body_has_no_form():
    reqs, invalid = worklist.parse_requests([_issue(3, title="Research: brk.b", body="just prose")])
    assert [r["ticker"] for r in reqs] == ["BRK.B"]
    assert reqs[0]["why"] is None
    assert invalid == []


def test_parse_requests_rejects_garbage_and_the_untouched_placeholder():
    reqs, invalid = worklist.parse_requests(
        [
            _issue(1, body="### Ticker\n\nTICKER\n"),  # placeholder left as-is
            _issue(2, body="### Ticker\n\nnot a ticker!!\n"),
            _issue(4, title="hello", body=""),
        ]
    )
    assert reqs == []
    assert invalid == [
        {"number": 1, "raw": "TICKER"},
        {"number": 2, "raw": "not a ticker!!"},
        {"number": 4, "raw": "hello"},
    ]


def test_parse_requests_dedupes_a_ticker_keeping_the_oldest_issue():
    reqs, _ = worklist.parse_requests(
        [
            _issue(9, created="2026-10-30T18:00:00Z"),
            _issue(5, created="2026-10-29T18:00:00Z", login="bob"),
            _issue(11, created="2026-10-31T01:00:00Z"),
        ]
    )
    assert len(reqs) == 1
    assert reqs[0]["number"] == 5
    assert reqs[0]["author"] == "bob"
    assert reqs[0]["duplicates"] == [9, 11]


def test_parse_requests_opened_is_the_phoenix_date():
    """01:00Z on the 31st is still the 30th in Phoenix."""
    reqs, _ = worklist.parse_requests([_issue(1, created="2026-10-31T01:00:00Z")])
    assert reqs[0]["opened"] == "2026-10-30"


def test_parse_requests_sorted_by_issue_number():
    reqs, _ = worklist.parse_requests(
        [
            _issue(8, body="### Ticker\n\nZZZ\n"),
            _issue(2, body="### Ticker\n\nAAA\n"),
        ]
    )
    assert [r["number"] for r in reqs] == [2, 8]


def test_split_requests_separates_already_researched_names():
    reqs, _ = worklist.parse_requests(
        [_issue(1, body="### Ticker\n\nKTB\n"), _issue(2, body="### Ticker\n\nAAPL\n")]
    )
    new, done = worklist.split_requests(reqs, {"AAPL": "2026-07-10"})
    assert [r["ticker"] for r in new] == ["KTB"]
    assert [(r["ticker"], r["thesis_date"]) for r in done] == [("AAPL", "2026-07-10")]


def test_call_field_keeps_label_position_and_reopen_parsing():
    """The dashboard reads the label as the third field and the sweep finds
    reopen= by regex, so call= must sit after the label."""
    line = "2026-07-27 NICE UNPROVEN call=BUY conditions=5 reopen=2026-08-05:q2-print (BUY at $1)"
    newest = worklist.newest_verdict_lines([line])
    assert newest["NICE"][1].split()[2] == "UNPROVEN"
    assert worklist.due_reopens(newest, "2026-08-10") == [
        ("NICE", "2026-08-05", "q2-print", "2026-07-27")
    ]


# --- relevance gate: a due PASS reopen dispatches only while the name matters --


def _newest(*lines):
    return worklist.newest_verdict_lines(lines)


def test_split_reopens_keeps_held_screened_requested_and_buy():
    newest = _newest(
        "2026-09-01 HLD UNPROVEN call=PASS reopen=2026-11-01:q3",
        "2026-09-01 SCR UNPROVEN call=PASS reopen=2026-11-01:q3",
        "2026-09-01 REQ UNPROVEN call=PASS reopen=2026-11-01:q3",
        "2026-09-01 BUY SOUND call=BUY reopen=2026-11-01:q3",
        "2026-09-01 OLD UNPROVEN conditions=3 reopen=2026-11-01:q3",
        "2026-09-01 GONE UNPROVEN call=PASS reopen=2026-11-01:q3",
    )
    due = worklist.due_reopens(newest, "2026-12-16")
    live, dormant = worklist.split_reopens(
        due, newest, held={"HLD"}, on_screen={"SCR"}, requested={"REQ"}
    )
    assert [r[0] for r in live] == ["BUY", "HLD", "OLD", "REQ", "SCR"]
    assert [r[0] for r in dormant] == ["GONE"]


def test_reopen_is_live_treats_a_missing_call_as_live():
    """Lines older than the call= field carry no call; unknown is not PASS."""
    line = "2026-07-01 OLD UNPROVEN conditions=3 reopen=2026-08-01:q2"
    assert worklist.reopen_is_live("OLD", line, set(), set())
    assert worklist.call_of(line) is None
    assert worklist.call_of("2026-07-01 X SOUND call=PASS conditions=1") == "PASS"


def _research(tmp_path, *lines):
    research = tmp_path / "research"
    research.mkdir()
    for line in lines:
        (research / f"{line.split()[1]}-{line.split()[0]}.md").write_text("x")
    (research / "verdicts.log").write_text("".join(f"{ln}\n" for ln in lines))
    return research


def _portfolio(tmp_path, *symbols, options=()):
    import sqlite3

    path = tmp_path / "portfolio.db"
    conn = sqlite3.connect(path)
    conn.executescript(
        "CREATE TABLE positions (symbol TEXT, quantity TEXT);"
        "CREATE VIEW v_latest_positions AS SELECT symbol, quantity FROM positions;"
        "CREATE TABLE opts (underlying TEXT, quantity REAL);"
        "CREATE VIEW v_latest_option_positions AS SELECT underlying, quantity FROM opts;"
    )
    conn.executemany("INSERT INTO positions VALUES (?, '2')", [(s,) for s in symbols])
    conn.execute("INSERT INTO positions VALUES ('SOLD', '0')")
    conn.executemany("INSERT INTO opts VALUES (?, -1)", [(s,) for s in options])
    conn.commit()
    conn.close()
    return str(path)


def test_read_held_counts_equity_and_option_legs_but_not_zero_lots(tmp_path):
    held, err = worklist.read_held(_portfolio(tmp_path, "AAA", options=("PUT",)))
    assert err is None
    assert held == {"AAA", "PUT"}


def test_read_held_missing_db_is_an_error_not_empty(tmp_path):
    held, err = worklist.read_held(str(tmp_path / "nope.db"))
    assert held == set() and err == "FileNotFoundError"


def test_build_parks_dormant_pass_reopens_outside_the_max_cap(tmp_path, monkeypatch):
    research = _research(
        tmp_path,
        "2026-09-01 HLD UNPROVEN call=PASS reopen=2026-11-01:q3",
        "2026-09-01 GONE UNPROVEN call=PASS reopen=2026-11-02:q3",
        "2026-09-01 SCR UNPROVEN call=PASS reopen=2026-11-03:q3",
    )
    monkeypatch.setattr(worklist, "read_candidates", lambda db: (["SCR"], "2026-12-16", None))
    doc = worklist.build(
        "stocks.db",
        research,
        "2026-12-16",
        "reopen",
        max_n=1,
        portfolio_db=_portfolio(tmp_path, "HLD"),
        scorer_db=_scorer(tmp_path, {}),
    )
    assert [r[0] for r in doc["reopens"]] == ["HLD"]
    assert doc["dropped"] == ["SCR"]
    assert [r[0] for r in doc["dormant"]] == ["GONE"]
    assert doc["errors"] == []
    out = "\n".join(worklist.format_worklist(doc))
    assert "dormant" in out and "GONE" in out


def test_build_blind_gate_keeps_every_reopen_live(tmp_path, monkeypatch):
    """An unreadable portfolio must never park a held name: all stay live,
    and the ! line makes the worklist INCOMPLETE."""
    research = _research(tmp_path, "2026-09-01 GONE UNPROVEN call=PASS reopen=2026-11-02:q3")
    monkeypatch.setattr(worklist, "read_candidates", lambda db: ([], "2026-12-16", None))
    doc = worklist.build(
        "stocks.db",
        research,
        "2026-12-16",
        "reopen",
        max_n=None,
        portfolio_db=str(tmp_path / "missing.db"),
        scorer_db=_scorer(tmp_path, {}),
    )
    assert [r[0] for r in doc["reopens"]] == ["GONE"]
    assert doc["dormant"] == []
    assert any("portfolio.db" in e for e in doc["errors"])


def test_build_skips_the_gate_reads_when_no_due_reopen_is_a_pass(tmp_path, monkeypatch):
    research = _research(tmp_path, "2026-09-01 BUY SOUND call=BUY reopen=2026-11-02:q3")

    def boom(db):
        raise AssertionError("gate must not read the screen")

    monkeypatch.setattr(worklist, "read_candidates", boom)
    doc = worklist.build("stocks.db", research, "2026-12-16", "reopen", max_n=None)
    assert [r[0] for r in doc["reopens"]] == ["BUY"] and doc["errors"] == []


def test_build_a_request_revives_a_dormant_reopen(tmp_path, monkeypatch):
    research = _research(tmp_path, "2026-09-01 GONE UNPROVEN call=PASS reopen=2026-11-02:q3")
    monkeypatch.setattr(worklist, "read_candidates", lambda db: ([], "2026-12-16", None))
    monkeypatch.setattr(
        worklist,
        "read_requests",
        lambda repo=None: ([_issue(7, "Research: GONE", body="")], None),
    )
    doc = worklist.build(
        "stocks.db",
        research,
        "2026-12-16",
        "all",
        max_n=None,
        portfolio_db=_portfolio(tmp_path),
        scorer_db=_scorer(tmp_path, {}),
    )
    assert [r[0] for r in doc["reopens"]] == ["GONE"]
    assert doc["dormant"] == []
    (done,) = doc["requested_done"]
    assert done["ticker"] == "GONE" and done["reopen_due"] is True
    out = "\n".join(worklist.format_worklist(doc))
    assert "reopen due" in out


# --- triage.log: a checked-not-fired trigger rolls forward -------------------


def test_rolled_forward_applies_only_to_the_current_thesis():
    newest = _newest(
        "2026-09-01 SYK UNPROVEN call=PASS reopen=2026-11-01:q3",
        "2026-10-01 NEW UNPROVEN call=PASS reopen=2026-11-01:q3",
    )
    triage = [
        "# header",
        "2026-12-16 SYK thesis=2026-09-01 trigger=2026-11-01:q3 not-fired next=2027-02-05 evidence=x",
        "2026-12-16 NEW thesis=2026-08-01 trigger=2026-11-01:q3 not-fired next=2027-02-05 evidence=x",
        "garbage line",
    ]
    rolled = worklist.rolled_forward(newest, triage)
    assert rolled == {"SYK": "2027-02-05"}
    assert worklist.due_reopens(newest, "2026-12-16", rolled) == [
        ("NEW", "2026-11-01", "q3", "2026-10-01")
    ]
    assert worklist.due_reopens(newest, "2027-02-05", rolled)[1] == (
        "SYK",
        "2027-02-05",
        "q3",
        "2026-09-01",
    )


def test_rolled_forward_newest_check_wins():
    newest = _newest("2026-09-01 SYK UNPROVEN call=PASS reopen=2026-11-01:q3")
    triage = [
        "2027-02-06 SYK thesis=2026-09-01 trigger=2027-02-05:q3 not-fired next=2027-05-01 evidence=y",
        "2026-12-16 SYK thesis=2026-09-01 trigger=2026-11-01:q3 not-fired next=2027-02-05 evidence=x",
    ]
    assert worklist.rolled_forward(newest, triage) == {"SYK": "2027-05-01"}


def test_build_reads_triage_log_and_marks_rolled_rows(tmp_path):
    research = _research(tmp_path, "2026-09-01 SYK UNPROVEN conditions=3 reopen=2026-11-01:q3")
    (research / "triage.log").write_text(
        "2026-11-02 SYK thesis=2026-09-01 trigger=2026-11-01:q3 not-fired next=2026-12-01 evidence=x\n"
    )
    doc = worklist.build("unused.db", research, "2026-12-16", "reopen", max_n=None)
    assert doc["reopens"] == [("SYK", "2026-12-01", "q3", "2026-09-01")]
    assert doc["rolled"] == {"SYK": "2026-12-01"}
    assert "rolled" in "\n".join(worklist.format_worklist(doc))


# --- screen revival: a PASS name counts as back only if it re-entered --------


def test_revived_on_screen_needs_an_entry_after_the_thesis():
    newest = _newest(
        "2026-09-01 STAY UNPROVEN call=PASS reopen=2026-11-01:q3",
        "2026-09-01 BACK UNPROVEN call=PASS reopen=2026-11-01:q3",
        "2026-09-01 NOREC UNPROVEN call=PASS reopen=2026-11-01:q3",
    )
    entries = {"STAY": "2026-08-20", "BACK": "2026-10-15"}
    revived = worklist.revived_on_screen({"STAY", "BACK", "NOREC", "NEW"}, entries, newest)
    # NOREC: on screen with no recorded entry (the ledger lags) -- unknown is live.
    assert revived == {"BACK", "NOREC", "NEW"}


def test_reopen_reason_ranks_held_over_screen():
    line = "2026-09-01 X UNPROVEN call=PASS reopen=2026-11-01:q3"
    assert worklist.reopen_reason("X", line, {"X"}, {"X"}) == "held"
    assert worklist.reopen_reason("X", line, set(), {"X"}) == "screen"
    assert worklist.reopen_reason("X", line, set(), set(), {"X"}) == "requested"
    assert worklist.reopen_reason("X", line, set(), set()) is None
    buy = "2026-09-01 X SOUND call=BUY reopen=2026-11-01:q3"
    assert worklist.reopen_reason("X", buy, set(), {"X"}) == "call"


def _scorer(tmp_path, entries):
    import sqlite3

    path = tmp_path / "scorer.db"
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE t (symbol TEXT, entry_date TEXT)")
    conn.execute("CREATE VIEW v_candidate_quality_trend AS SELECT symbol, entry_date FROM t")
    conn.executemany("INSERT INTO t VALUES (?, ?)", list(entries.items()))
    conn.commit()
    conn.close()
    return str(path)


def test_build_splits_screen_pass_reopens_into_check_first(tmp_path, monkeypatch):
    research = _research(
        tmp_path,
        "2026-09-01 HLD UNPROVEN call=PASS reopen=2026-11-01:q3",
        "2026-09-01 BACK UNPROVEN call=PASS reopen=2026-11-02:q3",
        "2026-09-01 STAY UNPROVEN call=PASS reopen=2026-11-03:q3",
    )
    monkeypatch.setattr(
        worklist, "read_candidates", lambda db: (["BACK", "STAY"], "2026-12-16", None)
    )
    doc = worklist.build(
        "stocks.db",
        research,
        "2026-12-16",
        "reopen",
        max_n=None,
        portfolio_db=_portfolio(tmp_path, "HLD"),
        scorer_db=_scorer(tmp_path, {"BACK": "2026-10-15", "STAY": "2026-08-20"}),
    )
    assert [r[0] for r in doc["reopens"]] == ["HLD", "BACK"]
    assert doc["check_first"] == ["BACK"]
    assert [r[0] for r in doc["dormant"]] == ["STAY"]
    out = "\n".join(worklist.format_worklist(doc))
    assert "check-first" in out
    # Only full runs count toward the total; BACK is a cheap check.
    assert "1 name(s) to research" in out


def test_build_unreadable_scorer_parks_nothing(tmp_path, monkeypatch):
    research = _research(tmp_path, "2026-09-01 STAY UNPROVEN call=PASS reopen=2026-11-03:q3")
    monkeypatch.setattr(worklist, "read_candidates", lambda db: (["STAY"], "2026-12-16", None))
    doc = worklist.build(
        "stocks.db",
        research,
        "2026-12-16",
        "reopen",
        max_n=None,
        portfolio_db=_portfolio(tmp_path),
        scorer_db=str(tmp_path / "missing.db"),
    )
    assert [r[0] for r in doc["reopens"]] == ["STAY"] and doc["dormant"] == []
    assert any("scorer.db" in e for e in doc["errors"])
