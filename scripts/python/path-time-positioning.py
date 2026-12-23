#!/usr/bin/env python3
"""Read-only deterministic path-time positioning engine."""
import sys

sys.dont_write_bytecode = True

import argparse
import json
import os
import re
import stat
import subprocess
from pathlib import Path

_ENGINE_HOME = Path(__file__).resolve()
_HERE = str(_ENGINE_HOME.parent)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from script_interface_cli import add_version_argument, configure_parser, read_version, version_text
import declaration_reader

SCRIPT_NAME = "path-time-positioning.py"
FACT_SLUG = "path-time-positioning"

PREFIX = "file://"
EXIT_CODES_FACT = {"ok": "0", "locator-failure": "1", "input-error": "2"}
TOP_LEVEL_KEYS = ("fact", "kind", "statement", "consumers", "former_carriers")
STATEMENT_KEYS = (
    "actions",
    "time_input_categories",
    "result_categories",
    "workspace_observations",
    "canonical_form_tokens",
    "exit_codes",
)
STATEMENT_LIST_KEYS = (
    "actions",
    "time_input_categories",
    "result_categories",
    "workspace_observations",
)
CANONICAL_FORM_TOKENS = {
    "scheme_prefix": "file://",
    "filepath_hash_separator": "@",
}

EXIT_OK = 0
EXIT_LOCATOR_FAILURE = 1
EXIT_INPUT_ERROR = 2

HEX_LOWER = set("0123456789abcdef")

MSG_MISSING_PREFIX = "missing scheme prefix 'file://'"
MSG_MISSING_AT = "missing '@' separator"
MSG_EMPTY_FILEPATH = "empty filepath component"
MSG_EMPTY_HASH = "empty hash component"
MSG_SELECTOR = "selector is not part of a file coordinate"
MSG_UNSUPPORTED_TEMPORAL = "unsupported temporal expression"
MSG_NON_CANONICAL_TEMPORAL = "non-canonical temporal component"

MSG_ABSOLUTE_PATH = "absolute path"
MSG_LEADING_DOT_SLASH = "leading './'"
MSG_DOT_SEGMENT = "'.' segment"
MSG_DOTDOT_SEGMENT = "'..' segment"
MSG_EMPTY_PATH_SEGMENT = "empty path segment"
MSG_TRAILING_SLASH = "trailing slash"
MSG_BACKSLASH = "backslash in path"
MSG_NUL_PATH = "NUL character in path"
MSG_CONTROL_PATH = "control character in path"

MSG_COMMIT_LENGTH = "commit id length does not match repository object format"
MSG_AMBIGUOUS_ABBREV = "ambiguous abbreviated commit"
MSG_REVISION_NOT_COMMIT = "revision does not resolve to a commit"
MSG_ANNOTATED_TAG_PEEL = "annotated tag does not peel to a commit"

MSG_PATH_ABSENT = "path absent from commit tree"
MSG_NOT_A_FILE = "path is not a regular file blob"
MSG_OBJECT_MISSING = "required git object missing"
MSG_NOT_A_GIT_REPO = "repository path is not a git repository"
MSG_UNREADABLE = "repository or object is unreadable"


class UsageError(Exception):
    pass


class LocatorFailure(Exception):
    def __init__(self, result, message):
        Exception.__init__(self, message)
        self.result = result
        self.message = message


class EnvironmentResult(Exception):
    def __init__(self, result, message):
        Exception.__init__(self, message)
        self.result = result
        self.message = message


class ParsedLocator:
    __slots__ = ("filepath", "hash", "input_category")

    def __init__(self, filepath, hash_token, input_category):
        self.filepath = filepath
        self.hash = hash_token
        self.input_category = input_category


class RepoContext:
    __slots__ = ("path", "bare", "object_format", "full_len", "worktree", "head_commit")

    def __init__(self, path, bare, object_format, full_len, worktree, head_commit):
        self.path = path
        self.bare = bare
        self.object_format = object_format
        self.full_len = full_len
        self.worktree = worktree
        self.head_commit = head_commit


VALUE_OPTIONS = ("--action", "--locator", "--structured", "--repo", "--format")
HELP_FLAGS = ("-h", "--help")


def _scan_argv(argv):
    seen = {"action": [], "locator": [], "structured": [], "repo": [], "format": []}
    flags = {"help": False, "version": False}
    tokens = list(argv)
    index = 0
    while index < len(tokens):
        token = tokens[index]
        if token == "--":
            index += 1
            if index < len(tokens):
                raise UsageError("unrecognized option: %s" % tokens[index])
            continue
        if token in HELP_FLAGS:
            flags["help"] = True
            index += 1
            continue
        if token == "--version":
            flags["version"] = True
            index += 1
            continue
        if token.startswith("--"):
            name, has_eq, attached = token.partition("=")
            if name not in VALUE_OPTIONS:
                raise UsageError("unrecognized option: %s" % token)
            if has_eq:
                value = attached
                index += 1
            else:
                if index + 1 >= len(tokens):
                    raise UsageError("option %s requires a value" % name)
                value = tokens[index + 1]
                index += 2
            seen[name[2:]].append(value)
            continue
        raise UsageError("unrecognized option: %s" % token)
    return seen, flags


def _validate_matrix(seen):
    action_option_domain = ("parse", "format", "resolve", "check")
    actions = seen["action"]
    if not actions:
        raise UsageError("missing required option: --action")
    if len(actions) > 1:
        raise UsageError("option --action may be given once")
    action = actions[0]
    if action not in action_option_domain:
        raise UsageError("invalid choice for --action: %s" % action)
    formats = seen["format"]
    if len(formats) > 1:
        raise UsageError("option --format may be given once")
    output_format = formats[0] if formats else "text"
    if output_format not in ("text", "json"):
        raise UsageError("invalid choice for --format: %s" % output_format)
    if len(seen["repo"]) > 1:
        raise UsageError("option --repo may be given once")
    repo = seen["repo"][0] if seen["repo"] else None
    locators = list(seen["locator"])
    structured = list(seen["structured"])
    if action == "parse":
        if structured:
            raise UsageError("option --structured is not allowed for action parse")
        if repo is not None:
            raise UsageError("option --repo is not allowed for action parse")
        if not locators:
            raise UsageError("missing required option: --locator")
        if len(locators) > 1:
            raise UsageError("option --locator may be given once for action parse")
        structured_value = None
    elif action == "format":
        if locators:
            raise UsageError("option --locator is not allowed for action format")
        if repo is not None:
            raise UsageError("option --repo is not allowed for action format")
        if not structured:
            raise UsageError("missing required option: --structured")
        if len(structured) > 1:
            raise UsageError("option --structured may be given once for action format")
        structured_value = structured[0]
    elif action == "resolve":
        if repo is None or repo == "":
            raise UsageError("missing required option: --repo")
        if len(locators) > 1:
            raise UsageError("option --locator may be given once for action resolve")
        if len(structured) > 1:
            raise UsageError("option --structured may be given once for action resolve")
        if len(locators) + len(structured) == 0:
            raise UsageError("missing required option: --locator")
        if len(locators) == 1 and len(structured) == 1:
            raise UsageError("action resolve accepts either --locator or --structured, not both")
        structured_value = structured[0] if structured else None
    else:
        if structured:
            raise UsageError("option --structured is not allowed for action check")
        if repo is None or repo == "":
            raise UsageError("missing required option: --repo")
        if not locators:
            raise UsageError("check requires at least one --locator")
        structured_value = None
    return {
        "action": action,
        "locators": locators,
        "structured": structured_value,
        "repo": repo,
        "output_format": output_format,
    }


def _build_help_parser():
    parser = argparse.ArgumentParser(
        prog=SCRIPT_NAME,
        description=(
            "Read-only deterministic file space-time coordinate engine: parse, format, "
            "resolve and check file://<filepath>@<hash> locators against explicit Git repositories."
        ),
        add_help=True,
    )
    configure_parser(
        parser,
        effects=(
            "none - reads the path-time-positioning declaration fact and the target "
            "Git object store read-only; writes nothing and opens no network connection"
        ),
        codes="0 success; 1 locator-level failure; 2 usage, input or environment error",
    )
    parser.add_argument(
        "--action", metavar="{parse,format,resolve,check}",
        help="closed action: parse, format, resolve or check",
    )
    parser.add_argument(
        "--locator", metavar="TEXT", action="append",
        help="text locator file://<filepath>@<hash> (repeatable for check)",
    )
    parser.add_argument(
        "--structured", metavar="JSON",
        help="structured file coordinate value as one JSON object {filepath, hash} (format and resolve)",
    )
    parser.add_argument(
        "--repo", metavar="PATH",
        help="explicit Git repository path (required for resolve and check)",
    )
    parser.add_argument(
        "--format", metavar="{text,json}", default="text",
        help="output format: text or json (default: text)",
    )
    add_version_argument(parser)
    return parser


def _engine_repo():
    root = Path(declaration_reader.find_repo(_ENGINE_HOME))
    if root.name == ".specify":
        root = root.parent
    return root


def _version_line():
    name = Path(sys.argv[0]).name if sys.argv and sys.argv[0] else SCRIPT_NAME
    try:
        version = read_version(_engine_repo())
    except Exception:
        version = None
    if version:
        return "%s %s" % (name, version)
    return version_text(name, _ENGINE_HOME.parent)


def _error_detail(error):
    detail = getattr(error, "detail", None)
    text = str(detail if detail else error)
    try:
        root = str(_engine_repo())
    except Exception:
        root = ""
    if root and root in text:
        text = text.replace(root + os.sep, "").replace(root, ".")
    return text


def _validate_fact_body(body):
    if not isinstance(body, dict):
        return "fact body is not a mapping"
    for key in TOP_LEVEL_KEYS:
        if key not in body:
            return "missing required key %r" % key
    if set(body) != set(TOP_LEVEL_KEYS):
        return "fact top-level keys do not match the declared schema"
    if body["fact"] != FACT_SLUG:
        return "fact name mismatch"
    if body["kind"] != "mapping":
        return "fact kind is not mapping"
    consumers = body["consumers"]
    if not isinstance(consumers, list) or not consumers or not all(
            isinstance(item, str) and item.strip() for item in consumers):
        return "consumers is not a non-empty list of strings"
    if not isinstance(body["former_carriers"], list):
        return "former_carriers is not a list"
    statement = body["statement"]
    if not isinstance(statement, dict):
        return "statement is not a mapping"
    if set(statement) != set(STATEMENT_KEYS) or len(statement) != len(STATEMENT_KEYS):
        return "statement keys do not match the declared schema"
    for key in STATEMENT_LIST_KEYS:
        value = statement[key]
        if not isinstance(value, list) or not all(
                isinstance(item, str) and item.strip() for item in value):
            return "statement.%s is not a list of strings" % key
        if not value:
            return "statement.%s is not a non-empty list" % key
        if len(value) != len(set(value)):
            return "statement.%s contains duplicate members" % key
    tokens = statement["canonical_form_tokens"]
    if not isinstance(tokens, dict):
        return "statement.canonical_form_tokens is not a mapping"
    if set(tokens) != set(CANONICAL_FORM_TOKENS):
        return "statement.canonical_form_tokens keys do not match"
    for key, expected in CANONICAL_FORM_TOKENS.items():
        if not isinstance(tokens[key], str) or tokens[key] != expected:
            return "statement.canonical_form_tokens does not equal the protocol scalar constants"
    exit_codes = statement["exit_codes"]
    if not isinstance(exit_codes, dict):
        return "statement.exit_codes is not a mapping"
    if set(exit_codes) != set(EXIT_CODES_FACT):
        return "statement.exit_codes keys do not match"
    for key, expected in EXIT_CODES_FACT.items():
        value = exit_codes[key]
        if isinstance(value, bool) or not isinstance(value, (str, int)):
            return "statement.exit_codes does not equal the protocol scalar constants"
        if str(value) != expected:
            return "statement.exit_codes does not equal the protocol scalar constants"
    return None


def _require_fact():
    try:
        fact = declaration_reader.load_fact(str(_engine_repo()), FACT_SLUG)
    except Exception as error:
        raise UsageError(
            "declaration fact %r is unusable: %s" % (FACT_SLUG, _error_detail(error)))
    body = fact.get("body") if isinstance(fact, dict) else None
    detail = _validate_fact_body(body)
    if detail is not None:
        raise UsageError(
            "declaration fact %r is unusable: %s" % (FACT_SLUG, detail))
    return body["statement"]


def _require_member(vocab, vocabulary, member):
    if member not in vocab[vocabulary]:
        raise UsageError(
            "declaration fact %r is unusable: %s member %r is not declared"
            % (FACT_SLUG, vocabulary, member))

def _check_path_safety(path):
    if path.startswith("/"):
        raise LocatorFailure("unsafe-path", MSG_ABSOLUTE_PATH)
    if path.startswith("./"):
        raise LocatorFailure("unsafe-path", MSG_LEADING_DOT_SLASH)
    segments = path.split("/")
    if "." in segments:
        raise LocatorFailure("unsafe-path", MSG_DOT_SEGMENT)
    if ".." in segments:
        raise LocatorFailure("unsafe-path", MSG_DOTDOT_SEGMENT)
    if path.endswith("/"):
        raise LocatorFailure("unsafe-path", MSG_TRAILING_SLASH)
    if "" in segments:
        raise LocatorFailure("unsafe-path", MSG_EMPTY_PATH_SEGMENT)
    if "\\" in path:
        raise LocatorFailure("unsafe-path", MSG_BACKSLASH)
    if "\x00" in path:
        raise LocatorFailure("unsafe-path", MSG_NUL_PATH)
    for char in path:
        code = ord(char)
        if code < 0x20 or code == 0x7F or 0xD800 <= code <= 0xDFFF:
            raise LocatorFailure("unsafe-path", MSG_CONTROL_PATH)


def _validate_time_token(token):
    if "#" in token or "[" in token:
        raise LocatorFailure("invalid-locator", MSG_SELECTOR)
    if ":" in token or "{" in token or "}" in token:
        raise LocatorFailure("invalid-locator", MSG_UNSUPPORTED_TEMPORAL)
    if ".." in token or "@{" in token or "//" in token:
        raise LocatorFailure("invalid-locator", MSG_UNSUPPORTED_TEMPORAL)
    if token.startswith("-") or token.startswith("/") or token.endswith("/"):
        raise LocatorFailure("invalid-locator", MSG_UNSUPPORTED_TEMPORAL)
    if token.endswith(".lock"):
        raise LocatorFailure("invalid-locator", MSG_UNSUPPORTED_TEMPORAL)
    for char in token:
        code = ord(char)
        if code < 0x20 or code == 0x7F or 0xD800 <= code <= 0xDFFF or char.isspace():
            raise LocatorFailure("invalid-locator", MSG_UNSUPPORTED_TEMPORAL)
        if char in "~^?*]\\":
            raise LocatorFailure("invalid-locator", MSG_UNSUPPORTED_TEMPORAL)


def _classify_time(token):
    if len(token) in (40, 64) and all(char in HEX_LOWER for char in token):
        return "full-commit"
    if len(token) >= 4 and all(char in HEX_LOWER for char in token):
        return "abbreviated-commit"
    return "mutable-ref"


def _parse_locator(text):
    if not text.startswith(PREFIX):
        raise LocatorFailure("invalid-locator", MSG_MISSING_PREFIX)
    rest = text[len(PREFIX):]
    at = rest.rfind("@")
    if at < 0:
        raise LocatorFailure("invalid-locator", MSG_MISSING_AT)
    filepath = rest[:at]
    hash_token = rest[at + 1:]
    if filepath == "":
        raise LocatorFailure("invalid-locator", MSG_EMPTY_FILEPATH)
    if hash_token == "":
        raise LocatorFailure("invalid-locator", MSG_EMPTY_HASH)
    _check_path_safety(filepath)
    _validate_time_token(hash_token)
    category = _classify_time(hash_token)
    return ParsedLocator(filepath, hash_token, category)


def _is_canonical_commit_shape(token):
    return len(token) in (40, 64) and all(char in HEX_LOWER for char in token)


def _format_structured(obj):
    filepath = obj["filepath"]
    hash_token = obj["hash"]
    if filepath == "":
        raise LocatorFailure("invalid-locator", MSG_EMPTY_FILEPATH)
    if hash_token == "":
        raise LocatorFailure("invalid-locator", MSG_EMPTY_HASH)
    _check_path_safety(filepath)
    if "#" in hash_token or "[" in hash_token:
        raise LocatorFailure("invalid-locator", MSG_SELECTOR)
    if not _is_canonical_commit_shape(hash_token):
        raise LocatorFailure("invalid-locator", MSG_NON_CANONICAL_TEMPORAL)
    return "%s%s@%s" % (PREFIX, filepath, hash_token)


def _malformed(detail):
    raise UsageError("malformed structured input: %s" % detail)


def _load_structured(raw, action):
    try:
        obj = json.loads(raw)
    except Exception:
        _malformed("invalid JSON")
    if not isinstance(obj, dict):
        _malformed("not a JSON object")
    allowed = ("filepath", "hash")
    for key in obj:
        if key not in allowed:
            _malformed("unknown key '%s'" % key)
    for key in allowed:
        if key not in obj:
            _malformed("missing key '%s'" % key)
    if not isinstance(obj["filepath"], str):
        _malformed("filepath must be a string")
    if not isinstance(obj["hash"], str):
        _malformed("hash must be a string")
    return obj


def _parsed_from_structured(obj):
    filepath = obj["filepath"]
    hash_token = obj["hash"]
    if filepath == "":
        raise LocatorFailure("invalid-locator", MSG_EMPTY_FILEPATH)
    if hash_token == "":
        raise LocatorFailure("invalid-locator", MSG_EMPTY_HASH)
    _check_path_safety(filepath)
    _validate_time_token(hash_token)
    category = _classify_time(hash_token)
    return ParsedLocator(filepath, hash_token, category)


def _git_env():
    env = dict(os.environ)
    for key in (
            "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
            "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR", "GIT_NAMESPACE",
            "GIT_CEILING_DIRECTORIES"):
        env.pop(key, None)
    env["GIT_OPTIONAL_LOCKS"] = "0"
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["LC_ALL"] = "C"
    env["GIT_NO_LAZY_FETCH"] = "1"
    return env


def _git_run(repo_path, args, global_flags=()):
    command = ["git", "--no-optional-locks"]
    command.extend(global_flags)
    command.extend(["-C", str(repo_path)])
    command.extend(args)
    try:
        return subprocess.run(
            command, stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            env=_git_env(), shell=False, timeout=60)
    except subprocess.TimeoutExpired:
        raise EnvironmentResult("unreadable", MSG_UNREADABLE)
    except OSError:
        raise EnvironmentResult("unreadable", MSG_UNREADABLE)


def _is_permission_error(proc):
    text = proc.stderr.decode("utf-8", "replace").lower()
    return "permission denied" in text or "operation not permitted" in text


def _run_git(ctx, args, global_flags=()):
    proc = _git_run(ctx.path, args, global_flags)
    if _is_permission_error(proc):
        raise EnvironmentResult("unreadable", MSG_UNREADABLE)
    return proc


def _dir_listable(path):
    try:
        os.listdir(path)
        return True
    except OSError:
        return False


def _file_openable(path):
    try:
        with open(path, "rb"):
            return True
    except OSError:
        return False


def _git_metadata_unreadable(repo_path):
    dot_git = Path(repo_path) / ".git"
    if os.path.lexists(dot_git):
        if dot_git.is_dir():
            if not _dir_listable(dot_git):
                return True
            head = dot_git / "HEAD"
            if os.path.lexists(head) and not _file_openable(head):
                return True
            objects = dot_git / "objects"
            if os.path.lexists(objects) and not _dir_listable(objects):
                return True
            return False
        if dot_git.is_file():
            try:
                pointer = dot_git.read_text(encoding="utf-8", errors="surrogateescape")
            except OSError:
                return True
            line = pointer.strip().splitlines()[0] if pointer.strip() else ""
            if not line.startswith("gitdir:"):
                return False
            target_text = line[len("gitdir:"):].strip()
            if not target_text:
                return False
            gitdir = Path(target_text)
            if not gitdir.is_absolute():
                gitdir = Path(repo_path) / gitdir
            if not os.path.lexists(gitdir):
                return False
            if not _dir_listable(gitdir):
                return True
            common = gitdir
            commondir_file = gitdir / "commondir"
            if os.path.lexists(commondir_file):
                try:
                    common_text = commondir_file.read_text(
                        encoding="utf-8", errors="surrogateescape").strip()
                except OSError:
                    return True
                if common_text:
                    common = Path(common_text)
                    if not common.is_absolute():
                        common = gitdir / common
            objects = common / "objects"
            if os.path.lexists(objects) and not _dir_listable(objects):
                return True
            return False
        return False
    head = Path(repo_path) / "HEAD"
    objects = Path(repo_path) / "objects"
    if os.path.lexists(head) and os.path.lexists(objects):
        if not _file_openable(head) or not _dir_listable(objects):
            return True
    return False


def _not_a_repo_error(repo_path):
    if _git_metadata_unreadable(repo_path):
        return EnvironmentResult("unreadable", MSG_UNREADABLE)
    return EnvironmentResult("not-a-git-repo", MSG_NOT_A_GIT_REPO)


def _open_repo(repo_arg):
    path = Path(repo_arg)
    try:
        status = os.stat(path)
    except OSError:
        raise EnvironmentResult("not-a-git-repo", MSG_NOT_A_GIT_REPO)
    if not stat.S_ISDIR(status.st_mode):
        raise EnvironmentResult("not-a-git-repo", MSG_NOT_A_GIT_REPO)
    try:
        os.listdir(path)
    except OSError:
        raise EnvironmentResult("unreadable", MSG_UNREADABLE)
    proc = _git_run(path, ["rev-parse", "--is-bare-repository"])
    if proc.returncode != 0:
        if _is_permission_error(proc):
            raise EnvironmentResult("unreadable", MSG_UNREADABLE)
        raise _not_a_repo_error(path)
    bare = proc.stdout.decode("utf-8", "replace").strip() == "true"
    proc_fmt = _git_run(path, ["rev-parse", "--show-object-format"])
    if proc_fmt.returncode != 0:
        if _is_permission_error(proc_fmt):
            raise EnvironmentResult("unreadable", MSG_UNREADABLE)
        raise _not_a_repo_error(path)
    object_format = proc_fmt.stdout.decode("utf-8", "replace").strip()
    if object_format == "sha1":
        full_len = 40
    elif object_format == "sha256":
        full_len = 64
    else:
        raise EnvironmentResult("unreadable", MSG_UNREADABLE)
    worktree = None
    if not bare:
        proc_top = _git_run(path, ["rev-parse", "--show-toplevel"])
        if proc_top.returncode != 0:
            if _is_permission_error(proc_top):
                raise EnvironmentResult("unreadable", MSG_UNREADABLE)
            raise _not_a_repo_error(path)
        top = proc_top.stdout.decode("utf-8", "surrogateescape").rstrip("\n")
        if not top:
            raise _not_a_repo_error(path)
        try:
            is_root = Path(repo_arg).resolve() == Path(top).resolve()
        except (OSError, RuntimeError):
            is_root = False
        if not is_root:
            raise EnvironmentResult("not-a-git-repo", MSG_NOT_A_GIT_REPO)
        path = Path(top)
        worktree = top
        proc_index = _git_run(path, ["rev-parse", "--git-path", "index"])
        if proc_index.returncode == 0:
            index_rel = proc_index.stdout.decode(
                "utf-8", "surrogateescape").rstrip("\n")
            if index_rel:
                index_path = Path(index_rel)
                if not index_path.is_absolute():
                    index_path = path / index_path
                if os.path.lexists(index_path) and not _file_openable(index_path):
                    raise EnvironmentResult("unreadable", MSG_UNREADABLE)
    head_commit = None
    proc_head = _git_run(path, ["rev-parse", "--verify", "--end-of-options", "HEAD^{commit}"])
    if proc_head.returncode == 0:
        candidate = proc_head.stdout.decode("utf-8", "replace").strip()
        if candidate and len(candidate) == full_len and all(char in HEX_LOWER for char in candidate):
            head_commit = candidate
    elif _is_permission_error(proc_head):
        raise EnvironmentResult("unreadable", MSG_UNREADABLE)
    return RepoContext(path, bare, object_format, full_len, worktree, head_commit)


def _tag_chain_missing_object(ctx, oid):
    current = oid
    for _ in range(100):
        probe = _run_git(ctx, ["cat-file", "-t", current])
        if probe.returncode != 0:
            return True
        kind = probe.stdout.decode("utf-8", "replace").strip()
        if kind == "commit":
            return False
        if kind != "tag":
            return False
        body = _run_git(ctx, ["cat-file", "tag", current])
        if body.returncode != 0:
            return True
        target = None
        for line in body.stdout.split(b"\n"):
            if line.startswith(b"object "):
                target = line[len(b"object "):].strip().decode("ascii", "replace")
                break
            if line == b"":
                break
        if not target:
            return False
        if len(target) != ctx.full_len or not all(
                char in HEX_LOWER for char in target):
            return False
        current = target
    return False


def _resolve_commit(ctx, token, category):
    if category == "full-commit":
        if len(token) != ctx.full_len:
            raise LocatorFailure("revision-unresolvable", MSG_COMMIT_LENGTH)
        proc = _run_git(ctx, ["cat-file", "-t", token])
        if proc.returncode != 0:
            raise LocatorFailure("object-missing", MSG_OBJECT_MISSING)
        obj_type = proc.stdout.decode("utf-8", "replace").strip()
        if obj_type == "commit":
            return token
        if obj_type == "tag":
            peel = _run_git(
                ctx, ["rev-parse", "--verify", "--end-of-options", "%s^{commit}" % token])
            if peel.returncode == 0 and peel.stdout.strip():
                return peel.stdout.decode("utf-8", "replace").strip().lower()
            if _tag_chain_missing_object(ctx, token):
                raise LocatorFailure("object-missing", MSG_OBJECT_MISSING)
            raise LocatorFailure("revision-unresolvable", MSG_ANNOTATED_TAG_PEEL)
        raise LocatorFailure("revision-unresolvable", MSG_REVISION_NOT_COMMIT)
    if category == "abbreviated-commit":
        if len(token) >= ctx.full_len:
            raise LocatorFailure("revision-unresolvable", MSG_REVISION_NOT_COMMIT)
        proc = _run_git(ctx, ["rev-parse", "--disambiguate=%s" % token])
        if proc.returncode != 0:
            raise LocatorFailure("revision-unresolvable", MSG_REVISION_NOT_COMMIT)
        candidates = [
            line.strip() for line in proc.stdout.decode("utf-8", "replace").splitlines()
            if line.strip()
        ]
        if len(candidates) > 1:
            raise LocatorFailure("revision-unresolvable", MSG_AMBIGUOUS_ABBREV)
        if not candidates:
            raise LocatorFailure("revision-unresolvable", MSG_REVISION_NOT_COMMIT)
        oid = candidates[0]
        if len(oid) != ctx.full_len or not all(char in HEX_LOWER for char in oid):
            raise LocatorFailure("revision-unresolvable", MSG_REVISION_NOT_COMMIT)
        type_proc = _run_git(ctx, ["cat-file", "-t", oid])
        if type_proc.returncode != 0:
            raise LocatorFailure("object-missing", MSG_OBJECT_MISSING)
        obj_type = type_proc.stdout.decode("utf-8", "replace").strip()
        if obj_type == "commit":
            return oid
        if obj_type == "tag":
            peel = _run_git(
                ctx, ["rev-parse", "--verify", "--end-of-options", "%s^{commit}" % oid])
            if peel.returncode == 0 and peel.stdout.strip():
                return peel.stdout.decode("utf-8", "replace").strip().lower()
            if _tag_chain_missing_object(ctx, oid):
                raise LocatorFailure("object-missing", MSG_OBJECT_MISSING)
            raise LocatorFailure("revision-unresolvable", MSG_ANNOTATED_TAG_PEEL)
        raise LocatorFailure("revision-unresolvable", MSG_REVISION_NOT_COMMIT)
    proc = _run_git(ctx, ["rev-parse", "--verify", "--symbolic-full-name", token])
    if proc.returncode != 0:
        raise LocatorFailure("revision-unresolvable", MSG_REVISION_NOT_COMMIT)
    full_ref = proc.stdout.decode("utf-8", "replace").strip()
    if not full_ref:
        raise LocatorFailure("revision-unresolvable", MSG_REVISION_NOT_COMMIT)
    peel = _run_git(
        ctx, ["rev-parse", "--verify", "--end-of-options", "%s^{commit}" % full_ref])
    if peel.returncode == 0 and peel.stdout.strip():
        commit = peel.stdout.decode("utf-8", "replace").strip().lower()
        if len(commit) == ctx.full_len and all(char in HEX_LOWER for char in commit):
            return commit
        raise LocatorFailure("revision-unresolvable", MSG_REVISION_NOT_COMMIT)
    direct = _run_git(ctx, ["rev-parse", "--verify", "--end-of-options", full_ref])
    if direct.returncode == 0 and direct.stdout.strip():
        obj = direct.stdout.decode("utf-8", "replace").strip()
        type_proc = _run_git(ctx, ["cat-file", "-t", obj])
        if type_proc.returncode != 0:
            raise LocatorFailure("object-missing", MSG_OBJECT_MISSING)
        obj_type = type_proc.stdout.decode("utf-8", "replace").strip()
        if obj_type == "commit":
            if len(obj) == ctx.full_len and all(char in HEX_LOWER for char in obj):
                return obj
            raise LocatorFailure("revision-unresolvable", MSG_REVISION_NOT_COMMIT)
        if obj_type == "tag":
            if _tag_chain_missing_object(ctx, obj):
                raise LocatorFailure("object-missing", MSG_OBJECT_MISSING)
            raise LocatorFailure("revision-unresolvable", MSG_ANNOTATED_TAG_PEEL)
    raise LocatorFailure("revision-unresolvable", MSG_REVISION_NOT_COMMIT)


def _lookup_path(ctx, commit, path):
    proc = _run_git(
        ctx, ["ls-tree", "-z", commit, "--", path], global_flags=("--literal-pathspecs",))
    if proc.returncode != 0:
        raise LocatorFailure("object-missing", MSG_OBJECT_MISSING)
    target = path.encode("utf-8")
    matched = None
    for record in proc.stdout.split(b"\x00"):
        if not record or b"\t" not in record:
            continue
        meta, record_path = record.split(b"\t", 1)
        if record_path == target:
            matched = meta
            break
    if matched is None:
        raise LocatorFailure("path-absent", MSG_PATH_ABSENT)
    fields = matched.decode("ascii", "replace").split()
    if len(fields) < 3:
        raise LocatorFailure("path-absent", MSG_PATH_ABSENT)
    mode = fields[0]
    obj_type = fields[1]
    oid = fields[2]
    if mode not in ("100644", "100755") or obj_type != "blob":
        raise LocatorFailure("not-a-file", MSG_NOT_A_FILE)
    return oid


def _read_blob(ctx, blob_oid):
    proc = _run_git(ctx, ["cat-file", "blob", blob_oid])
    if proc.returncode != 0:
        raise LocatorFailure("object-missing", MSG_OBJECT_MISSING)
    return proc.stdout


def _observe_workspace(ctx, parsed, commit, blob_oid, blob_bytes):
    if ctx.bare or not ctx.worktree:
        return "not-applicable"
    if parsed.input_category != "mutable-ref":
        return "not-applicable"
    if ctx.head_commit is None or commit != ctx.head_commit:
        return "not-applicable"
    parts = parsed.filepath.split("/")
    current = Path(ctx.worktree)
    for component in parts[:-1]:
        current = current / component
        try:
            status = os.lstat(current)
        except FileNotFoundError:
            return "absent"
        except OSError:
            return "dirty"
        if stat.S_ISLNK(status.st_mode) or not stat.S_ISDIR(status.st_mode):
            return "dirty"
    leaf = current / parts[-1]
    try:
        status = os.lstat(leaf)
    except FileNotFoundError:
        return "absent"
    except OSError:
        return "dirty"
    if not stat.S_ISREG(status.st_mode):
        return "dirty"
    try:
        data = leaf.read_bytes()
    except OSError:
        return "dirty"
    if data != blob_bytes:
        return "dirty"
    proc = _git_run(
        Path(ctx.worktree), ["ls-files", "-s", "-z", "--", parsed.filepath],
        global_flags=("--literal-pathspecs",))
    if proc.returncode != 0:
        if _is_permission_error(proc):
            raise EnvironmentResult("unreadable", MSG_UNREADABLE)
        return "dirty"
    target = parsed.filepath.encode("utf-8")
    entries = []
    for record in proc.stdout.split(b"\x00"):
        if not record or b"\t" not in record:
            continue
        meta, record_path = record.split(b"\t", 1)
        if record_path != target:
            continue
        fields = meta.decode("ascii", "replace").split()
        if len(fields) >= 3:
            entries.append((fields[0], fields[1], fields[2]))
    if len(entries) == 1 and entries[0][1] == blob_oid:
        return "clean"
    return "dirty"


def _resolve_parsed(ctx, parsed):
    commit = _resolve_commit(ctx, parsed.hash, parsed.input_category)
    blob_oid = _lookup_path(ctx, commit, parsed.filepath)
    blob_bytes = _read_blob(ctx, blob_oid)
    observation = _observe_workspace(ctx, parsed, commit, blob_oid, blob_bytes)
    return {
        "hash": parsed.hash,
        "input_category": parsed.input_category,
        "commit": commit,
        "filepath": parsed.filepath,
        "blob": blob_oid,
        "workspace_observation": observation,
    }

def _write_stdout(text):
    stream = getattr(sys.stdout, "buffer", None)
    if stream is not None:
        stream.write(text.encode("utf-8", errors="backslashreplace"))
        stream.flush()
    else:
        try:
            sys.stdout.write(text)
        except UnicodeEncodeError:
            sys.stdout.write(
                text.encode("utf-8", errors="backslashreplace").decode("ascii"))
        sys.stdout.flush()


def _write_stderr(text):
    stream = getattr(sys.stderr, "buffer", None)
    if stream is not None:
        stream.write(text.encode("utf-8", "replace"))
        stream.flush()
    else:
        sys.stderr.write(text)
        sys.stderr.flush()


def _fail(message):
    _write_stderr("path-time-positioning: %s\n" % message)
    return EXIT_INPUT_ERROR


def _write_output(config, payload, text_lines):
    if config["output_format"] == "json":
        line = json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n"
        _write_stdout(line)
    else:
        _write_stdout("\n".join(text_lines) + "\n")


def _emit_environment_result(config, action, failure):
    _require_member(config["vocab"], "result_categories", failure.result)
    payload = {
        "schema_version": 1,
        "action": action,
        "result": failure.result,
        "message": failure.message,
    }
    _write_output(
        config, payload,
        ["%s: %s: %s" % (action, failure.result, failure.message)])
    return EXIT_INPUT_ERROR


def _cmd_parse(config):
    vocab = config["vocab"]
    locator = config["locators"][0]
    try:
        parsed = _parse_locator(locator)
    except LocatorFailure as failure:
        _require_member(vocab, "result_categories", failure.result)
        payload = {
            "schema_version": 1,
            "action": "parse",
            "locator": locator,
            "result": failure.result,
            "message": failure.message,
        }
        _write_output(
            config, payload,
            ["parse: %s: %s" % (failure.result, failure.message)])
        return EXIT_LOCATOR_FAILURE
    _require_member(vocab, "time_input_categories", parsed.input_category)
    payload = {
        "schema_version": 1,
        "action": "parse",
        "locator": locator,
        "filepath": parsed.filepath,
        "hash": parsed.hash,
        "input_category": parsed.input_category,
    }
    line = "parse: filepath=%s hash=%s input_category=%s" % (
        parsed.filepath, parsed.hash, parsed.input_category)
    _write_output(config, payload, [line])
    return EXIT_OK


def _cmd_format(config):
    vocab = config["vocab"]
    obj = _load_structured(config["structured"], "format")
    try:
        locator = _format_structured(obj)
    except LocatorFailure as failure:
        _require_member(vocab, "result_categories", failure.result)
        payload = {
            "schema_version": 1,
            "action": "format",
            "result": failure.result,
            "message": failure.message,
        }
        _write_output(
            config, payload,
            ["format: %s: %s" % (failure.result, failure.message)])
        return EXIT_LOCATOR_FAILURE
    payload = {"schema_version": 1, "action": "format", "locator": locator}
    _write_output(config, payload, ["format: %s" % locator])
    return EXIT_OK


def _resolve_failure_payload(result, message, input_form, locator):
    if input_form == "text":
        return {
            "schema_version": 1,
            "action": "resolve",
            "result": result,
            "input_form": "text",
            "locator": locator,
            "message": message,
        }
    return {
        "schema_version": 1,
        "action": "resolve",
        "result": result,
        "input_form": "structured",
        "message": message,
    }


def _resolve_success_payload(input_form, locator, data):
    payload = {
        "schema_version": 1,
        "action": "resolve",
        "result": "resolved",
        "input_form": input_form,
    }
    if input_form == "text":
        payload["locator"] = locator
    payload["filepath"] = data["filepath"]
    payload["hash"] = data["hash"]
    payload["commit"] = data["commit"]
    payload["blob"] = data["blob"]
    payload["workspace_observation"] = data["workspace_observation"]
    payload["input_category"] = data["input_category"]
    return payload


def _resolve_text_line(data):
    return (
        "resolve: resolved commit=%s input_category=%s filepath=%s hash=%s blob=%s "
        "workspace_observation=%s" % (
            data["commit"], data["input_category"], data["filepath"], data["hash"],
            data["blob"], data["workspace_observation"],
        )
    )


def _cmd_resolve(config):
    vocab = config["vocab"]
    structured_obj = None
    if config["structured"] is not None:
        structured_obj = _load_structured(config["structured"], "resolve")
    try:
        ctx = _open_repo(config["repo"])
    except EnvironmentResult as failure:
        return _emit_environment_result(config, "resolve", failure)
    input_form = "structured" if structured_obj is not None else "text"
    locator = config["locators"][0] if input_form == "text" else None
    try:
        if structured_obj is not None:
            parsed = _parsed_from_structured(structured_obj)
        else:
            parsed = _parse_locator(locator)
        data = _resolve_parsed(ctx, parsed)
    except LocatorFailure as failure:
        _require_member(vocab, "result_categories", failure.result)
        payload = _resolve_failure_payload(
            failure.result, failure.message, input_form, locator)
        _write_output(
            config, payload,
            ["resolve: %s: %s" % (failure.result, failure.message)])
        return EXIT_LOCATOR_FAILURE
    except EnvironmentResult as failure:
        return _emit_environment_result(config, "resolve", failure)
    _require_member(vocab, "result_categories", "resolved")
    _require_member(vocab, "time_input_categories", data["input_category"])
    _require_member(vocab, "workspace_observations", data["workspace_observation"])
    payload = _resolve_success_payload(input_form, locator, data)
    _write_output(config, payload, [_resolve_text_line(data)])
    return EXIT_OK


def _check_success_item(index, locator, data):
    return {
        "index": index,
        "locator": locator,
        "result": "resolved",
        "input_category": data["input_category"],
        "filepath": data["filepath"],
        "hash": data["hash"],
        "commit": data["commit"],
        "blob": data["blob"],
        "workspace_observation": data["workspace_observation"],
    }


def _cmd_check(config):
    vocab = config["vocab"]
    try:
        ctx = _open_repo(config["repo"])
    except EnvironmentResult as failure:
        return _emit_environment_result(config, "check", failure)
    results = []
    for index, locator in enumerate(config["locators"]):
        try:
            parsed = _parse_locator(locator)
            data = _resolve_parsed(ctx, parsed)
        except LocatorFailure as failure:
            _require_member(vocab, "result_categories", failure.result)
            results.append({
                "index": index,
                "locator": locator,
                "result": failure.result,
                "message": failure.message,
            })
            continue
        except EnvironmentResult as failure:
            return _emit_environment_result(config, "check", failure)
        _require_member(vocab, "result_categories", "resolved")
        _require_member(vocab, "time_input_categories", data["input_category"])
        _require_member(vocab, "workspace_observations", data["workspace_observation"])
        results.append(_check_success_item(index, locator, data))
    resolved_count = sum(1 for item in results if item["result"] == "resolved")
    failed_count = len(results) - resolved_count
    summary = {
        "total": len(results),
        "resolved": resolved_count,
        "failed": failed_count,
    }
    payload = {
        "schema_version": 1,
        "action": "check",
        "results": results,
        "summary": summary,
    }
    lines = []
    for item in results:
        if item["result"] == "resolved":
            lines.append(
                "check[%d]: resolved commit=%s input_category=%s filepath=%s hash=%s blob=%s "
                "workspace_observation=%s" % (
                    item["index"], item["commit"], item["input_category"],
                    item["filepath"], item["hash"], item["blob"],
                    item["workspace_observation"],
                )
            )
        else:
            lines.append(
                "check[%d]: %s: %s" % (item["index"], item["result"], item["message"]))
    lines.append(
        "check summary: total=%d resolved=%d failed=%d" % (
            len(results), resolved_count, failed_count))
    _write_output(config, payload, lines)
    if failed_count:
        return EXIT_LOCATOR_FAILURE
    return EXIT_OK


def _dispatch(config):
    action = config["action"]
    _require_member(config["vocab"], "actions", action)
    if action == "parse":
        return _cmd_parse(config)
    if action == "format":
        return _cmd_format(config)
    if action == "resolve":
        return _cmd_resolve(config)
    return _cmd_check(config)


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    try:
        seen, flags = _scan_argv(args)
    except UsageError as error:
        return _fail(str(error))
    if flags["help"]:
        _write_stdout(_build_help_parser().format_help())
        return EXIT_OK
    if flags["version"]:
        _write_stdout(_version_line() + "\n")
        return EXIT_OK
    try:
        config = _validate_matrix(seen)
        config["vocab"] = _require_fact()
        return _dispatch(config)
    except UsageError as error:
        return _fail(str(error))
    except EnvironmentResult as failure:
        return _fail(failure.message)
    except LocatorFailure as failure:
        return _fail(failure.message)
    except Exception:
        return _fail("internal error")


if __name__ == "__main__":
    sys.exit(main())



