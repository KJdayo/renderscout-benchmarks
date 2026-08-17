# workflows/

`sdxl_bench_v1.json` をここに置く(初回検証時にComfyUIから "Save (API Format)" でエクスポート)。

要件: SDXL base + refiner / 1024×1024 / batch 100 / シード固定 / カスタムノード不使用(全プロバイダで再現可能にするため)。
一度固定したらバージョンを変えない。変える場合は v2 として別ファイルにし、過去結果と混ぜない。
