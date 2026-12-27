# Make the teammate's setup command install on Ubuntu's own Python

## Goal
AI Teammate's build step gets past its setup command on GitHub's Ubuntu runner, and the agent's user can run `python -m pytest` with the system Python.

**A person has to make this edit.** AI Teammate's rules forbid it to change files under `.github/`, and it reads this setting from `main` only, so its build step would still run the broken command. The whole change is this line in `.github/ai-teammate.yml`:

```yaml
setup: sudo python3 -m pip install --break-system-packages --ignore-installed -e '.[test]'
```

## Done when
Run lines 1 to 5 from the top of the repo, on a throwaway machine: a fresh GitHub Ubuntu runner, or an `ubuntu:26.04` container with `sudo`, `python3-pip`, `python-is-python3` and `python3-typing-extensions`. "The setup command" is the text after `setup:`.

1. The old command, run first, exits non-zero with `Cannot uninstall typing_extensions 4.15.0`. This shows the machine has the problem.
2. The setup command then exits 0, and its output has no `Cannot uninstall`.
3. As another user without sudo, `python -m pytest -q` passes all 5 tests, and `python -c "import typing_extensions; print(typing_extensions.__file__)"` prints a path under `/usr/local/lib/`. So the install is system-wide.
4. Debian's own copy is still there: `dpkg -V python3-typing-extensions` prints nothing.
5. Running the setup command a second time also exits 0.
6. Failure halfway: with `--index-url http://127.0.0.1:9/ --retries 0` added on a fresh machine, the setup command exits non-zero. A failed install is not hidden.
7. `git diff main -- .github/` shows one changed line, the `setup:` line.
8. After the merge, the next AI Teammate build run gets past its setup command.

## Files
- `.github/ai-teammate.yml`: add `--ignore-installed` to the `setup:` line. Nothing else in the file changes.

## Not included
- The other settings, the workflows, `pyproject.toml`, the code and the tests. CI and Evals use `actions/setup-python`, not Debian's Python.
- A new automatic test for the setup line: the brief asks for this one line only.
- Pinning the indirect packages. They are as open as before.
- Old page, at the same time, one event, edit after create, every key: this is one command on a new machine, with no screen or stored data.

## The way you chose
Add `--ignore-installed`. Debian's `typing_extensions` has no `RECORD` file, so pip can't uninstall it, and a dependency needs a newer version. With this option pip doesn't try to uninstall. It puts its copies under `/usr/local/lib`, which Python reads before Debian's folder.

The cost: pip also installs newer copies of packages Debian already has, such as `requests`, `urllib3`, `PyYAML` and `packaging`. Every program that uses the system Python on that machine then sees those. That is acceptable on a runner that is thrown away after the job.

Rejected:
- `--ignore-installed typing_extensions`: the option takes no package name; it applies to the whole command. A separate first command for that one package would work today, but break again when another Debian package needs a newer version.
- A virtual environment: `python -m pytest` with the system Python wouldn't see it, and the brief asks for a system-wide install.
- Removing Debian's package with `apt`: other system packages depend on it.

Security: the command already ran as root with packages from PyPI. The option adds no new source, input or secret. It does install more packages as root, all of them already dependencies of this project.

Tried while planning, on the runner (Ubuntu 26.04, Python 3.14.4, pip 25.1.1), without root and into a temporary folder: the new options installed with exit code 0 twice, all 5 tests passed, and the evals met every floor. pip also printed a warning that `walinuxagent` wants `passlib`; it didn't stop the install. Not tried: the real command with sudo, and the old error itself. Lines 1 to 6 cover those.

Assumptions, because nobody could be asked:
- **Assumption:** a person edits the line by hand after approving this plan.
- **Assumption:** the runner is thrown away after each job, so newer system-wide copies harm nothing.
- **Assumption:** the `passlib` warning can be ignored, because nothing here uses `walinuxagent`.
