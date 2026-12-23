"""Диагностика одноразового контейнера, контролируемый отказ и повторный запуск."""
import argparse
import subprocess
import uuid


def command(args, *, inputs=None, expected=0):
    result = subprocess.run(["docker", *args], input=inputs.encode("utf-8") if inputs is not None else None,
        capture_output=True, timeout=90)
    print("$ docker", " ".join(args))
    output = result.stdout.decode("utf-8", errors="replace")
    print(output, end="")
    print(result.stderr.decode("utf-8", errors="replace"), end="")
    print("Exit code:", result.returncode)
    if result.returncode != expected:
        raise RuntimeError(f"Expected code {expected}, got {result.returncode}")
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image")
    args = parser.parse_args()
    name = "pz9-diag-" + uuid.uuid4().hex[:8]
    command(["create", "-i", "--name", name, args.image])
    try:
        output = command(["start", "-a", "-i", name], inputs="0\n")
        if "Главное меню" not in output:
            raise RuntimeError("Application menu is missing")
        command(["ps", "-a", "--filter", f"name={name}"])
        state = command(["inspect", "--format", "{{.State.Status}} {{.State.ExitCode}}", name])
        if state.strip() != "exited 0":
            raise RuntimeError(f"Unexpected state: {state}")
        command(["logs", name])
        command(["run", "--rm", "--entrypoint", "python", args.image, "-c", "raise SystemExit(7)"], expected=7)
        command(["start", "-a", "-i", name], inputs="0\n")
        command(["inspect", "--format", "{{.Config.User}} {{.State.ExitCode}}", name])
    finally:
        command(["rm", "-f", name])
    print("Diagnostics and recovery: PASS")


if __name__ == "__main__":
    main()
