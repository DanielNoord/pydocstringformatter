from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import git

from pydocstringformatter._testutils.primer.const import DIFF_OUTPUT
from pydocstringformatter._testutils.primer.packages import PACKAGES, PackageToPrime


def run_program(package: PackageToPrime) -> None:
    """Run the program in write mode over a package."""
    subprocess.run(
        [sys.executable, "-m", "pydocstringformatter", "-w"]
        + package.paths_to_lint
        + package.arguments,
        cwd=Path(__file__).parent.parent.parent,
        stdout=subprocess.DEVNULL,
        check=True,
    )


def create_diff(package: PackageToPrime) -> str:
    """Create a readable diff between the staged files and the working tree."""
    output = ""
    for diff in git.Repo(package.clone_directory).index.diff(None, create_patch=True):
        output += f"{package.url}/blob/{package.branch}/{diff.b_path}\n"
        output += f"```diff\n{diff.diff.decode()}```\n\n"
    return output


def run_prepare() -> None:
    """Prepare everything for the primer to be run.

    This clones all packages that need to be 'primed' and
    does any other necessary setup.
    """
    for package in PACKAGES.values():
        package.lazy_clone()

    print("## Preparation of primer successful!")


def run_step_one() -> None:
    """Run program over all packages in write mode.

    Runs the program in write mode over all packages that need
    to be 'primed'. This should be run when the local repository
    is checked out to upstream/main.

    The result is staged and the original files are restored, so
    that step two starts with the same files.
    """
    for package in PACKAGES.values():
        run_program(package)

        repo = git.Repo(package.clone_directory)
        repo.git.add("--update")
        repo.git.restore("--worktree", "--source=HEAD", ".")

    print("## Step one of primer successful!")


def run_step_two() -> None:
    """Run program over all packages and store the diff.

    This reiterates over all packages that need to be 'primed',
    runs the program in write mode and stores the difference
    from the result of step one to file.
    """
    final_output = ""
    for name, package in PACKAGES.items():
        run_program(package)

        if diff := create_diff(package):
            final_output += f"**{name}:**\n\n{diff}"

    with open(DIFF_OUTPUT, "w", encoding="utf-8") as file:
        file.write(final_output)

    print("## Step two of primer successful!")


def run_primer() -> None:
    """Run the primer test."""
    args = sys.argv[1:]

    if "--prepare" in args:
        run_prepare()
    elif "--step-one" in args:
        run_step_one()
    elif "--step-two" in args:
        run_step_two()


if __name__ == "__main__":
    run_primer()
