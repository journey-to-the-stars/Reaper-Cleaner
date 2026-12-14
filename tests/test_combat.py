import math
from types import SimpleNamespace

import pygame
import pytest

from src.controller.game_controller import GameController
from src.controller.input_handler import InputHandler
from src.model.player import Player


def test_dash_stops_at_wall_and_protects():
    player = Player(100, 100)
    controls = InputHandler()
    controls.get_movement = lambda: (1, 0)
    controls.dash_pressed = True
    wall = pygame.Rect(190, 0, 32, 200)
    player.update(0.14, controls, [wall])
    assert player.rect.right == wall.left
    player.take_damage(10)
    assert player.hp == player.max_hp
    player.update(0.1, controls, [])
    assert player.rect.right == wall.left + 35
    player.take_damage(10)
    assert player.hp == player.max_hp - 10


def test_stationary_dash_follows_cursor():
    player = Player(100, 100)
    player.angle = -90
    controls = InputHandler()
    controls.get_movement = lambda: (0, 0)
    controls.dash_pressed = True
    player.update(0.1, controls, [])
    assert player.rect.center == (100, 4)


def test_grimoire_spread_faces_cursor():
    player = Player(0, 0)
    player.angle = 90
    player.grimoir_just_fired = True
    game = SimpleNamespace(player=player, projectiles=pygame.sprite.Group())
    GameController._check_grimoir_fire(game)
    assert [math.degrees(p.angle) for p in game.projectiles] == pytest.approx([75, 90, 105])
