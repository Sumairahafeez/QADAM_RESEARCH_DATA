#!/usr/bin/env bash
# Download the two open embedding models into research_paper/models/<id>/ with resumable curl,
# pinned to the commit recorded in models/<id>/REVISION. Only the files sentence-transformers
# needs are fetched (no ONNX/OpenVINO/TF copies). Free, no account needed.
#   bash scripts/download_models.sh                # both models, one after the other
#   bash scripts/download_models.sh <hf id> ...     # only these (run two in parallel to save time)
set -euo pipefail
cd "$(dirname "$0")/.."
ids=("$@"); [ ${#ids[@]} -eq 0 ] && ids=(intfloat/multilingual-e5-small sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2)
for id in "${ids[@]}"; do
  dir="models/$id"; mkdir -p "$dir"
  meta=$(curl -sfL --retry 5 "https://huggingface.co/api/models/$id")
  sha=$(printf '%s' "$meta" | python -c "import sys,json;print(json.load(sys.stdin)['sha'])" | tr -d '\r')
  echo "$sha" > "$dir/REVISION"
  files=$(printf '%s' "$meta" | python -c "
import sys,json
want=('config.json','model.safetensors','tokenizer.json','tokenizer_config.json','special_tokens_map.json',
      'modules.json','sentence_bert_config.json','config_sentence_transformers.json','1_Pooling/config.json',
      'sentencepiece.bpe.model')
print('\n'.join(s['rfilename'] for s in json.load(sys.stdin)['siblings'] if s['rfilename'] in want))" | tr -d '\r')
  for f in $files; do
    mkdir -p "$dir/$(dirname "$f")"
    echo "  $id@${sha:0:8} $f"
    for i in 1 2 3 4 5 6 7 8; do
      curl -sfL -C - --retry 5 --speed-time 60 --speed-limit 1000 -o "$dir/$f" \
        "https://huggingface.co/$id/resolve/$sha/$f" && break || { echo "    retry $i"; sleep 5; }
    done
  done
  touch "$dir/.complete"
done
echo done
