from typing import List

import pandas as pd
from pandas.util.version import Version

from src import config
from src.api import CurseForgeAPI
from src.schemas.data import GetModsByIdsListRequestBody, Mod


def compatibility_check2(
    mods: List[Mod],
    mod_ids: List[int],
) -> pd.DataFrame:
    rows, slugs = [], set()
    for mod in mods:
        slugs.add(mod.slug)
        for v in mod.latestFilesIndexes:
            rows.append({
                "slug": mod.slug,
                "mod_loader": v.modLoader.name,
                "game_version": Version(v.gameVersion),
                "present": True,
            })

    if len(slugs) != len(mod_ids):
        raise LookupError("All mods not founded!")

    if not rows:
        return pd.DataFrame(columns=["mod_loader", "game_version", "compatibility_pct"])

    tidy = pd.DataFrame(rows)
    table = tidy.pivot_table(
        index=["mod_loader", "game_version"],
        columns="slug",
        values="present",
        aggfunc="any",
        fill_value=False,
    )

    missing = slugs - set(table.columns)
    for s in missing:
        table[s] = False
    table = table.reindex(sorted(table.columns), axis=1)

    out = table.copy()
    out["compatibility_pct"] = out.sum(axis=1) / len(mod_ids) * 100
    out = out.reset_index()
    out.sort_values(
        by=["compatibility_pct", "game_version", "mod_loader"],
        ascending=[True, True, False],
        inplace=True,
        ignore_index=True,
    )
    return out


def main():
    cf = CurseForgeAPI(config.api_key)
    mod_ids = [
        248787,
        533942,
        250398,
        324717,
        238222,
        60089,
        535489,
    ]
    mods = cf.mods.get_mods(GetModsByIdsListRequestBody(mod_ids)).data

    df = compatibility_check2(mods, mod_ids)
    print(df)
    print(df[df["compatibility_pct"] == 100])
    print(df[df["game_version"] == Version("1.21.10")])
    print(df.iloc[-1])


if __name__ == '__main__':
    main()
