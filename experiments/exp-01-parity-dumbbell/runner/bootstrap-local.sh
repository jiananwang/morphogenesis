#!/usr/bin/env bash
set -euo pipefail

MAVEN_VERSION=3.9.9
MAVEN_SHA512=a555254d6b53d267965a3404ecb14e53c3827c09c3b94b5678835887ab404556bfaf78dcfe03ba76fa2508649dca8531c74bca4d5846513522404d48e8c4ac8b
TEMURIN_VERSION=21.0.13.1+2
TEMURIN_SHA256=bb8a93f9ae6e7a693b2b721e85dbeff26ae1a77447985a8d7afcdd9c7cf6222e
TEMURIN_URL='https://github.com/adoptium/temurin21-binaries/releases/download/jdk-21.0.13.1%2B2/OpenJDK21U-jdk_x64_linux_hotspot_21.0.13.1_2.tar.gz'
TOOLS_DIR=${TOOLS_DIR:-${XDG_CACHE_HOME:-${HOME}/.cache}/morphogenesis-exp01}

mkdir -p "$TOOLS_DIR"

download_if_missing() {
  local file=$1 url=$2
  if [[ ! -f "$file" ]]; then
    curl -fL --retry 2 -o "$file.part" "$url"
    mv "$file.part" "$file"
  fi
}

verify_hash() {
  local file=$1 algorithm=$2 expected=$3 actual
  case "$algorithm" in
    sha256) actual=$(sha256sum "$file" | cut -d ' ' -f 1) ;;
    sha512) actual=$(sha512sum "$file" | cut -d ' ' -f 1) ;;
    *) printf 'Unsupported digest: %s\n' "$algorithm" >&2; return 2 ;;
  esac
  if [[ "$actual" != "$expected" ]]; then
    printf 'Digest mismatch for %s\nexpected: %s\nactual:   %s\n' "$file" "$expected" "$actual" >&2
    return 1
  fi
}

maven_archive="$TOOLS_DIR/apache-maven-${MAVEN_VERSION}-bin.tar.gz"
download_if_missing "$maven_archive" "https://archive.apache.org/dist/maven/maven-3/${MAVEN_VERSION}/binaries/apache-maven-${MAVEN_VERSION}-bin.tar.gz"
verify_hash "$maven_archive" sha512 "$MAVEN_SHA512"
if [[ ! -x "$TOOLS_DIR/apache-maven-${MAVEN_VERSION}/bin/mvn" ]]; then
  tar -xzf "$maven_archive" -C "$TOOLS_DIR"
fi

jdk_archive="$TOOLS_DIR/temurin21-jdk.tar.gz"
download_if_missing "$jdk_archive" "$TEMURIN_URL"
verify_hash "$jdk_archive" sha256 "$TEMURIN_SHA256"
jdk_home="$TOOLS_DIR/jdk-${TEMURIN_VERSION}"
if [[ ! -x "$jdk_home/bin/javac" ]]; then
  tar -xzf "$jdk_archive" -C "$TOOLS_DIR"
fi

python_bin=${PYTHON_BIN:-python3}
if ! "$python_bin" -c 'import importlib.metadata as m, jsonschema, fqdn, isoduration, jsonpointer, rfc3339_validator, rfc3987, uri_template, webcolors; assert m.version("jsonschema") == "4.26.0"; jsonschema.FormatChecker()' >/dev/null 2>&1; then
  python_env="$TOOLS_DIR/python-env"
  if [[ ! -x "$python_env/bin/python" ]]; then
    "$python_bin" -m venv "$python_env"
  fi
  python_bin="$python_env/bin/python"
  "$python_bin" -m pip install 'jsonschema[format]==4.26.0'
fi
"$python_bin" -c 'import importlib.metadata as m; print("jsonschema[format]=" + m.version("jsonschema"))'

JAVA_HOME="$jdk_home" PATH="$jdk_home/bin:$PATH" "$jdk_home/bin/java" -version
JAVA_HOME="$jdk_home" PATH="$jdk_home/bin:$PATH" "$jdk_home/bin/javac" -version
JAVA_HOME="$jdk_home" PATH="$jdk_home/bin:$PATH" "$TOOLS_DIR/apache-maven-${MAVEN_VERSION}/bin/mvn" -version
printf '\nUse these tool paths for the run:\n'
printf 'export JAVA_HOME=%q\n' "$jdk_home"
printf 'export PATH=%q/bin:%q/bin:$PATH\n' "$jdk_home" "$TOOLS_DIR/apache-maven-${MAVEN_VERSION}"
printf 'export PYTHON_BIN=%q\n' "$python_bin"
