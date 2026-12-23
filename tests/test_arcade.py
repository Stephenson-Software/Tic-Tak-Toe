import asyncio
from unittest.mock import MagicMock

import pytest

import arcade
import tictactoe


@pytest.fixture
def reached(monkeypatch):
    milestones = []
    monkeypatch.setattr(tictactoe.arcade, "reached", milestones.append)
    monkeypatch.setattr(tictactoe.sys, "platform", "linux")

    async def noSleep(seconds):
        pass

    monkeypatch.setattr(tictactoe.asyncio, "sleep", noSleep)
    return milestones


def makeGame():
    game = tictactoe.TicTacToe()
    game.graphik = MagicMock()
    return game


def test_theFirstMoveIsAnnouncedWhenACellIsTaken(reached):
    game = makeGame()
    assert reached == []
    asyncio.run(game.topLeft())
    assert reached == ["first-move"]


@pytest.mark.parametrize("screen,milestones", [
    ("playerWin", ["first-game", "first-win"]),
    ("computerWin", ["first-game"]),
    ("tie", ["first-game"]),
])
def test_eachEndingIsAnnounced(reached, screen, milestones):
    game = makeGame()
    game.moves = 0  # the end screen's loop does not start
    asyncio.run(getattr(game, screen)())
    assert reached == milestones


def test_theDesktopAnnouncesNothing(monkeypatch):
    monkeypatch.setattr(arcade.sys, "platform", "linux")
    arcade.reached("first-move")


def test_theBrowserDispatchesOnThePageAndNeverRaises(monkeypatch):
    window = MagicMock()
    monkeypatch.setattr(arcade.sys, "platform", "emscripten")
    monkeypatch.setitem(arcade.sys.modules, "platform", MagicMock(window=window))
    arcade.reached("first-move")
    window.eval.assert_called_once_with(
        'window.dispatchEvent(new CustomEvent("arcade:reached", {detail: "first-move"}))')
    window.eval.side_effect = RuntimeError("no page")
    arcade.reached("first-move")
