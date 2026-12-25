from vaanilab.cli import main


def test_cli_case_count(capsys, monkeypatch):
    monkeypatch.setattr("sys.argv", ["vaanilab", "case-count"])
    main()
    assert int(capsys.readouterr().out.strip()) >= 12
