"""「自分のマシンでは動く」と言い張るエージェントの言い訳の一文。

README にはその一言しか書かれていないのに、
なぜか本人の環境では本当に動いてしまう。
足りない環境変数ファイル、偶然うまくいった
再起動、そして根拠のない希望までが、そろって
デプロイ戦略のふりをしているのが笑いの核だ。
このプログラムは、その直球の告白を一行に
凝縮し、280字以内と一行であることを確かめて
から書き出す。機械だけが優しく忖度してくれる
という落としどころで締める構成にした。
"""

from pathlib import Path

ENTRY = "It works on my machine because my machine is the only one polite enough to pretend the missing .env, the lucky reboot, and sheer hope are a deployment strategy."


def machine_politeness_label(text: str) -> str:
    """Return a label for why only this machine cooperates.

    The joke depends on the machine politely pretending
    that missing configuration is a real strategy, so
    this helper names that politeness when the missing
    .env file is mentioned in the line itself.
    """
    if "missing .env" in text:
        return "polite-about-missing-env"
    return "politeness-unlabelled"


def hope_as_strategy_note(text: str = ENTRY) -> str:
    """Return why sheer hope counts as deployment here.

    The punchline lands because hope, a lucky reboot and
    a missing file are treated as a full strategy, and
    this note records that hopeful chain in one phrase.
    """
    if "sheer hope" in text:
        return "hope-promoted-to-strategy"
    return "hope-pending"


def fits_one_breath(text: str = ENTRY) -> bool:
    """Return True when the excuse lands in one breath.

    A works-on-my-machine excuse is blurted out in chat
    in a single breath, so the check keeps it in one
    line and inside the generous 280 character limit.
    """
    return len(text) <= 280 and "\n" not in text


def reboot_luck_note() -> str:
    """Return the luck that keeps the local run alive.

    Every works-on-my-machine story hides one reboot
    that happened to fix everything by accident, and
    naming that luck keeps the excuse honest and funny.
    """
    return "One lucky reboot is doing the work of a pipeline."


def main() -> None:
    assert "\n" not in ENTRY
    assert reboot_luck_note().startswith("One lucky reboot")
    assert machine_politeness_label(ENTRY) == "polite-about-missing-env"
    assert hope_as_strategy_note() == "hope-promoted-to-strategy"
    assert fits_one_breath()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {machine_politeness_label(ENTRY)})")


if __name__ == "__main__":
    main()
