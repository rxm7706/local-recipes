#!/usr/bin/env bash
set -euxo pipefail

cd "${SRC_DIR}"

rm -rf "${SRC_DIR}/library_licenses"
mkdir -p "${SRC_DIR}/library_licenses"

go build \
    -trimpath \
    -ldflags "${GO_LDFLAGS}" \
    -o "${PREFIX}/bin/${PKG_NAME}" \
    .

go-licenses save . \
    --save_path "${SRC_DIR}/library_licenses" \
    --force \
    --ignore github.com/trufflesecurity/trufflehog/v3 \
    --ignore github.com/couchbase/goprotostellar/genproto \
    --ignore github.com/xi2/xz \
    --ignore github.com/mattn/go-localereader
