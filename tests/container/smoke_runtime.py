"""Проверка настоящего CLI в рабочем образе, с контролем вывода и кода выхода."""
import argparse
import subprocess
import sys


def docker_run(image, inputs):
    return subprocess.run(
        ["docker", "run", "--rm", "-i", image],
        input=("\n".join(inputs) + "\n").encode("utf-8"),
        capture_output=True, timeout=60,
    )


def check_run(image, inputs, expected):
    result = docker_run(image, inputs)
    output = result.stdout.decode("utf-8", errors="replace")
    print(output)
    if result.stderr:
        print(result.stderr.decode("utf-8", errors="replace"), file=sys.stderr)
    if result.returncode:
        raise RuntimeError(f"Container exit code: {result.returncode}")
    missing = [line for line in expected if line not in output]
    if missing:
        raise RuntimeError(f"Missing expected output: {missing}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", help="Локальное имя или точный digest образа")
    args = parser.parse_args()
    user = subprocess.run(
        ["docker", "run", "--rm", "--entrypoint", "id", args.image, "-u"],
        text=True, capture_output=True, timeout=60, check=True,
    )
    if user.stdout.strip() != "10001":
        raise RuntimeError(f"Unexpected UID: {user.stdout.strip()}")
    print("Non-root UID:", user.stdout.strip())
    check_run(args.image, ["0"], ["Главное меню", "0. Выход"])
    # TC-E2E-01: перехват, продажа, общий инвентарь и разведка.
    inputs = ["3", "raid", "7", "5", "10", "1", "железо", "3", "n", "exit",
              "2", "sell", "железо", "2", "exit", "3", "exit",
              "1", "72", "34", "разведка", "0"]
    check_run(args.image, inputs, [
        "Победа! Потери: 3 юнитов.",
        "Валюта: 1050 монет",
        "Ресурсы: {'Дерево': 10, 'Еда': 50, 'Железо': 1}",
        "Данные: {'enemy_troops': 150, 'type': 'пехота', 'camp': True}",
    ])
    print("Runtime smoke: PASS")


if __name__ == "__main__":
    main()
