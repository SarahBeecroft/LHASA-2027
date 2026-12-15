#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
expected=33c7b13b43c9bad8167252fc869f4e7b9b60443577703751761d83165c48cb9d
mkdir -p .acm-local
if [[ $# -gt 0 ]]; then
  archive="$1"
else
  archive=.acm-local/acmart-primary.zip
  curl --fail --location --retry 2 'https://portalparts.acm.org/hippo/latex_templates/acmart-primary.zip' -o "$archive"
fi
printf '%s  %s\n' "$expected" "$archive" | sha256sum -c -
unzip -oq "$archive" -d .acm-local
src=.acm-local/acmart-primary
for f in acmart.cls ACM-Reference-Format.bst acm-jdslogo.png acmauthoryear.bbx acmauthoryear.cbx acmdatamodel.dbx acmnumeric.bbx acmnumeric.cbx; do
  cp "$src/$f" .
done
printf '%s\n' 'ACM v2.22 staged. Example: .acm-local/acmart-primary/samples/acmmanuscript.tex'
