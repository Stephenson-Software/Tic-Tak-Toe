# Play milestones for arcade. The browser build (pygbag) tells its page how far a player got with
# an "arcade:reached" event, which arcade counts without saying who. Nothing is sent from here,
# nothing listens anywhere but arcade, and the desktop game does nothing.
import json
import sys


def reached(milestone):
    if sys.platform != "emscripten":
        return
    try:
        import platform  # pygbag's, not the standard library's

        platform.window.eval(
            'window.dispatchEvent(new CustomEvent("arcade:reached", {detail: %s}))'
            % json.dumps(milestone)
        )
    except Exception:
        # a lost count is acceptable; a stopped game is not
        pass
