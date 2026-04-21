"""
命令模式（Command）- Python 最小可运行示例。
场景：遥控器把“请求”封装为命令对象，支持解耦调用方与接收者，并演示撤销。
运行: python3 remote_control.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod


class Command(ABC):
    @abstractmethod
    def execute(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def undo(self) -> None:
        raise NotImplementedError


class NoCommand(Command):
    def execute(self) -> None:
        pass

    def undo(self) -> None:
        pass


class Light:
    def __init__(self, location: str) -> None:
        self.location = location

    def on(self) -> None:
        print(f"{self.location} light is ON")

    def off(self) -> None:
        print(f"{self.location} light is OFF")


class LightOnCommand(Command):
    def __init__(self, light: Light) -> None:
        self._light = light

    def execute(self) -> None:
        self._light.on()

    def undo(self) -> None:
        self._light.off()


class LightOffCommand(Command):
    def __init__(self, light: Light) -> None:
        self._light = light

    def execute(self) -> None:
        self._light.off()

    def undo(self) -> None:
        self._light.on()


class SimpleRemoteControl:
    def __init__(self) -> None:
        self._slot: Command = NoCommand()
        self._last_command: Command = NoCommand()

    def set_command(self, command: Command) -> None:
        self._slot = command

    def button_was_pressed(self) -> None:
        self._slot.execute()
        self._last_command = self._slot

    def undo_button_was_pressed(self) -> None:
        self._last_command.undo()


def main() -> None:
    remote = SimpleRemoteControl()
    living_room_light = Light("Living Room")

    light_on = LightOnCommand(living_room_light)
    light_off = LightOffCommand(living_room_light)

    remote.set_command(light_on)
    remote.button_was_pressed()

    remote.set_command(light_off)
    remote.button_was_pressed()

    print("Undo last command:")
    remote.undo_button_was_pressed()


if __name__ == "__main__":
    main()
