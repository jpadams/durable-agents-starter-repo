"""write_env: replace existing or commented-out keys, append missing ones, keep the rest."""

from sre_agent.setup_cli import write_env


def test_write_env_replaces_and_appends(tmp_path):
    env = tmp_path / ".env"
    env.write_text("OPENAI_API_KEY=sk-x\n# DAPR_APP_ID=\nDAPR_API_TOKEN=old\n# other comment\n")
    write_env(env, {"DAPR_APP_ID": "a", "DAPR_API_TOKEN": "t", "DAPR_HTTP_ENDPOINT": "h"})
    assert env.read_text().splitlines() == [
        "OPENAI_API_KEY=sk-x",
        "DAPR_APP_ID=a",
        "DAPR_API_TOKEN=t",
        "# other comment",
        "DAPR_HTTP_ENDPOINT=h",
    ]
