#!/usr/bin/env python3
"""Incrementally export new completed Woogles games to local GCG files."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

DEFAULT_USERNAME = "boshvark"
LOCAL_TZ = ZoneInfo("America/New_York")
WOOGLES_API_BASE = "https://woogles.io/api"
LEAGUE_SLUG_OVERRIDES = {
    "nwl": "NWL",
    "csw": "CSW",
}


def call_api(service: str, method: str, payload: dict) -> dict:
    """Invoke a Woogles ConnectRPC JSON endpoint with retry backoff."""
    url = f"{WOOGLES_API_BASE}/{service}/{method}"
    body = json.dumps(payload).encode("utf-8")
    for attempt in range(8):
        req = urllib.request.Request(
            url,
            data=body,
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code in (429, 500, 502, 503, 504):
                wait_secs = min(30, 2 * (attempt + 1))
                print(
                    f"  [retry {attempt + 1}] HTTP {exc.code} on {method}; sleeping {wait_secs}s.",
                    flush=True,
                )
                time.sleep(wait_secs)
                continue
            raise
        except urllib.error.URLError as exc:
            wait_secs = min(30, 2 * (attempt + 1))
            print(
                f"  [retry {attempt + 1}] URLError {exc} on {method}; sleeping {wait_secs}s.",
                flush=True,
            )
            time.sleep(wait_secs)
    raise RuntimeError(f"Woogles API request failed after retries: {service}/{method}.")


def collect_existing_game_ids(woogles_dir: str) -> set[str]:
    """Scan local GCG files under woogles_dir and return all known game IDs."""
    existing_ids: set[str] = set()
    if not os.path.isdir(woogles_dir):
        return existing_ids

    header_pattern = re.compile(r"^#id\s+io\.woogles\s+(\S+)", re.MULTILINE)
    for root, _, files in os.walk(woogles_dir):
        for fname in files:
            if not fname.endswith(".gcg"):
                continue
            existing_ids.add(fname[:-4].split("-")[-1])
            fpath = os.path.join(root, fname)
            with open(fpath, "r", encoding="utf-8", errors="ignore") as fh:
                head = "".join(fh.readline() for _ in range(15))
            match = header_pattern.search(head)
            if match:
                existing_ids.add(match.group(1))
    return existing_ids


def fetch_new_games(
    username: str,
    existing_ids: set[str],
    full_scan: bool,
) -> list[dict]:
    """Fetch completed games from GetRecentGames that are not saved locally."""
    new_games: list[dict] = []
    seen_ids: set[str] = set()
    offset = 0
    page_size = 50

    while True:
        res = call_api(
            "game_service.GameMetadataService",
            "GetRecentGames",
            {"username": username, "numGames": page_size, "offset": offset},
        )
        batch = res.get("game_info", [])
        if not batch:
            break

        added_from_page = 0
        new_unsaved_in_page = 0
        for game in batch:
            gid = game["game_id"]
            if gid in seen_ids:
                continue
            seen_ids.add(gid)
            added_from_page += 1
            if gid not in existing_ids:
                new_games.append(game)
                new_unsaved_in_page += 1

        if added_from_page == 0:
            break
        if not full_scan and new_unsaved_in_page == 0:
            break

        offset += len(batch)
        time.sleep(0.5)

    return new_games


def extract_user_id(games: list[dict], username: str) -> str:
    """Find the Woogles user_id matching username from game player metadata."""
    target = username.lower()
    for game in games:
        for player in game.get("players", []):
            if player.get("nickname", "").lower() == target and player.get("user_id"):
                return player["user_id"]
    raise RuntimeError(f"Could not determine user_id for username {username!r}.")


def league_folder_code(game: dict) -> str:
    """Derive the short league code used in League/ folder names."""
    slug = (game.get("league_slug") or "").strip().lower()
    if slug in LEAGUE_SLUG_OVERRIDES:
        return LEAGUE_SLUG_OVERRIDES[slug]
    if slug:
        return slug.upper()
    name = (game.get("league_name") or "LEAGUE").strip()
    return re.sub(r"[^A-Za-z0-9]+", "", name) or "LEAGUE"


def resolve_league_seasons(
    league_games: list[dict],
    user_id: str,
) -> dict[str, tuple[str, int, str]]:
    """Map each new league game_id to (league_code, season_number, start_date)."""
    needed_by_league: dict[str, set[str]] = {}
    code_by_league: dict[str, str] = {}
    for game in league_games:
        lid = game["league_id"]
        needed_by_league.setdefault(lid, set()).add(game["game_id"])
        code_by_league[lid] = league_folder_code(game)

    resolved: dict[str, tuple[str, int, str]] = {}
    for league_id, needed_ids in needed_by_league.items():
        remaining = set(needed_ids)
        league_code = code_by_league[league_id]
        seasons = call_api(
            "league_service.LeagueService",
            "GetAllSeasons",
            {"league_id": league_id},
        ).get("seasons", [])
        time.sleep(0.3)

        for season in seasons:
            if not remaining:
                break
            psg = call_api(
                "league_service.LeagueService",
                "GetPlayerSeasonGames",
                {"season_id": season["uuid"], "user_id": user_id},
            )
            time.sleep(0.3)
            season_games = psg.get("games", [])
            if not season_games:
                continue

            start_dt = datetime.fromisoformat(
                season["start_date"].replace("Z", "+00:00")
            )
            start_date_str = start_dt.astimezone(LOCAL_TZ).strftime("%Y-%m-%d")
            season_num = int(season["season_number"])
            for sgame in season_games:
                gid = sgame["game_id"]
                if gid in remaining:
                    resolved[gid] = (league_code, season_num, start_date_str)
                    remaining.remove(gid)

    return resolved


def sanitize_segment(value: str) -> str:
    """Sanitize a string for safe use as a single path segment."""
    cleaned = re.sub(r"[^A-Za-z0-9_.-]+", "-", value.strip()).strip("-")
    return cleaned or "unknown"


def make_filename(game: dict) -> str:
    """Format a game filename as YYYY-MM-DD-player1-player2-game_id.gcg."""
    lu_dt = datetime.fromisoformat(game["last_update"].replace("Z", "+00:00"))
    date_str = lu_dt.astimezone(LOCAL_TZ).strftime("%Y-%m-%d")
    players = game["players"]
    first_player = next((p for p in players if p.get("first")), players[0])
    second_player = next((p for p in players if not p.get("first")), players[1])
    p1 = sanitize_segment(first_player["nickname"])
    p2 = sanitize_segment(second_player["nickname"])
    return f"{date_str}-{p1}-{p2}-{game['game_id']}.gcg"


def resolve_destination_rel_dir(
    game: dict,
    league_map: dict[str, tuple[str, int, str]],
) -> str | None:
    """Determine the relative directory under Woogles/ for a game, or None if unrecognized."""
    gid = game["game_id"]
    if game.get("league_id"):
        if gid not in league_map:
            return None
        league_code, season_num, start_date_str = league_map[gid]
        return os.path.join("League", f"{start_date_str}-{league_code}-{season_num:03d}")

    if game.get("tournament_id"):
        created_dt = datetime.fromisoformat(game["created_at"].replace("Z", "+00:00"))
        created_date = created_dt.astimezone(LOCAL_TZ).strftime("%Y-%m-%d")
        tname = game.get("tournament_name") or game.get("tournament_slug") or game["tournament_id"]
        return os.path.join("Tournament", f"{created_date}-{sanitize_segment(tname)}")

    mode = game.get("game_request", {}).get("game_mode", "")
    tc = game.get("time_control_name", "")
    if mode == "CORRESPONDENCE" or tc == "corres":
        return "Correspondence"
    if tc == "rapid":
        return "Rapid"
    if tc == "regular":
        return "Regular"
    return None


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    parser = argparse.ArgumentParser(
        description="Sync newly completed Woogles games into local GCG files."
    )
    parser.add_argument(
        "--username",
        default=DEFAULT_USERNAME,
        help=f"Woogles username to sync (default: {DEFAULT_USERNAME}).",
    )
    parser.add_argument(
        "--woogles-dir",
        default=os.path.join(repo_root, "Woogles"),
        help="Path to the local Woogles games directory.",
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="Scan the entire game history instead of stopping on already-saved pages.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Report new games without downloading GCG files or writing to disk.",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=1.2,
        help="Seconds to sleep between GetGCG requests (default: 1.2).",
    )
    parser.add_argument(
        "--summary-file",
        default="",
        help="Optional path to write a plain-text export summary for commit messages.",
    )
    return parser.parse_args()


def main() -> int:
    """Run the Woogles game synchronization."""
    args = parse_args()
    existing_ids = collect_existing_game_ids(args.woogles_dir)
    print(f"Found {len(existing_ids)} existing game IDs in {args.woogles_dir}.", flush=True)

    new_games = fetch_new_games(args.username, existing_ids, args.full)
    if not new_games:
        print("No new completed games found.", flush=True)
        return 0

    print(f"Found {len(new_games)} new completed game(s).", flush=True)

    league_games = [g for g in new_games if g.get("league_id")]
    league_map: dict[str, tuple[str, int, str]] = {}
    if league_games:
        user_id = extract_user_id(new_games, args.username)
        league_map = resolve_league_seasons(league_games, user_id)

    plan: list[tuple[dict, str, str]] = []
    unrecognized: list[dict] = []
    for game in new_games:
        rel_dir = resolve_destination_rel_dir(game, league_map)
        if rel_dir is None:
            unrecognized.append(game)
            continue
        fname = make_filename(game)
        plan.append((game, rel_dir, fname))

    if args.dry_run:
        for game, rel_dir, fname in plan:
            print(f"  [dry-run] {os.path.join(rel_dir, fname)}", flush=True)
        if unrecognized:
            print(
                f"WARNING: {len(unrecognized)} game(s) could not be classified:",
                flush=True,
            )
            for game in unrecognized:
                print(
                    f"  {game['game_id']} tc={game.get('time_control_name')!r} "
                    f"mode={game.get('game_request', {}).get('game_mode')!r} "
                    f"league={game.get('league_id')!r}",
                    flush=True,
                )
            return 2
        return 0

    counts_by_dir: dict[str, int] = {}
    for idx, (game, rel_dir, fname) in enumerate(plan, start=1):
        gid = game["game_id"]
        gcg_res = call_api(
            "game_service.GameMetadataService",
            "GetGCG",
            {"game_id": gid},
        )
        gcg_text = gcg_res.get("gcg", "")
        if not gcg_text:
            raise RuntimeError(f"Empty GCG returned for game {gid}.")

        dest_dir = os.path.join(args.woogles_dir, rel_dir)
        os.makedirs(dest_dir, exist_ok=True)
        dest_path = os.path.join(dest_dir, fname)
        with open(dest_path, "w", encoding="utf-8") as fh:
            fh.write(gcg_text)

        counts_by_dir[rel_dir] = counts_by_dir.get(rel_dir, 0) + 1
        print(f"  [{idx}/{len(plan)}] Saved {os.path.join(rel_dir, fname)}.", flush=True)
        if idx < len(plan):
            time.sleep(args.delay)

    total_exported = len(plan)
    summary_lines = [
        f"Export {total_exported} new Woogles {'game' if total_exported == 1 else 'games'}.",
        "",
        "Directories updated:",
    ]
    for rel_dir in sorted(counts_by_dir):
        cnt = counts_by_dir[rel_dir]
        noun = "game" if cnt == 1 else "games"
        summary_lines.append(f"- Woogles/{rel_dir}: {cnt} {noun}.")

    summary_text = "\n".join(summary_lines) + "\n"
    print("\n" + summary_text, flush=True)

    if args.summary_file:
        with open(args.summary_file, "w", encoding="utf-8") as fh:
            fh.write(summary_text)

    if unrecognized:
        print(
            f"WARNING: {len(unrecognized)} game(s) could not be classified and were skipped:",
            flush=True,
        )
        for game in unrecognized:
            print(
                f"  {game['game_id']} tc={game.get('time_control_name')!r} "
                f"mode={game.get('game_request', {}).get('game_mode')!r} "
                f"league={game.get('league_id')!r}",
                flush=True,
            )
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
