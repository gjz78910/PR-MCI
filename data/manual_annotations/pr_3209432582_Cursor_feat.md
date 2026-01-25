# PR Annotation: 3209432582

## 📊 PR Metadata

- **PR ID:** 3209432582
- **PR Number:** #322
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/aldinokemal/go-whatsapp-web-multidevice/pull/322

## 📈 Code Change Statistics

- **Files Changed:** 29
  - Source files: 17
  - Test files: 0
  - Doc files: 2
  - Config files: 10
- **Lines:** +588 / -476 (total churn: 1064)
- **File types:** .zip:8|.yml:5|.exe:3|.json:2|.yaml:2

---

## 📝 PR Title

```
feat: migrating to goreleaser
```

## 📄 PR Description (Body)

```
## Context

- Resolving issue https://github.com/aldinokemal/go-whatsapp-web-multidevice/issues/155
```

---

## 📁 Files Changed

.github/workflows/release-windows.yml|.github/workflows/release-linux.yml|.github/workflows/release-mac.yml|.github/workflows/release.yml|.goreleaser.yml|dist/config.yaml|dist/metadata.json|dist/default_darwin_amd64_v1/darwin-amd64|dist/default_darwin_arm64/darwin-arm64|dist/default_linux_amd64_v1/linux-amd64|dist/default_linux_arm64/linux-arm64|dist/default_windows_amd64_v1/windows-amd64.exe|dist/default_windows_arm64/windows-arm64.exe|src/validations/send_validation.go|dist/artifacts.json|dist/checksums.txt|dist/default_linux_386/linux-386|dist/default_windows_386/windows-386.exe|dist/whatsapp_6.2.0-SNAPSHOT-828286e_darwin_amd64.zip|dist/whatsapp_6.2.0-SNAPSHOT-828286e_darwin_arm64.zip|dist/whatsapp_6.2.0-SNAPSHOT-828286e_linux_386.zip|dist/whatsapp_6.2.0-SNAPSHOT-828286e_linux_amd64.zip|dist/whatsapp_6.2.0-SNAPSHOT-828286e_linux_arm64.zip|dist/whatsapp_6.2.0-SNAPSHOT-828286e_windows_386.zip|dist/whatsapp_6.2.0-SNAPSHOT-828286e_windows_amd64.zip|dist/whatsapp_6.2.0-SNAPSHOT-828286e_windows_arm64.zip|.gitignore|.github/workflows/build-docker-image.yaml|readme.md

---

## 🔧 Code Patches (Full Diffs)

@@ -9,7 +9,8 @@ on:
       - '*'
 
 jobs:
-  release-windows:
+  # Build & release Windows 64-bit binary (existing behaviour)
+  release-windows-amd64:
     if: startsWith(github.ref, 'refs/tags/v')
     runs-on: windows-latest
     environment: production
@@ -19,12 +20,36 @@ jobs:
         uses: actions/setup-go@v5
         with:
           go-version: '1.24'
-      - name: Golang build
+      - name: Golang build (amd64)
         run: |
           cd src && go build -o windows-amd64.exe
-      - name: Deploy artifact to release ${{ github.ref_name }}
+      - name: Deploy artifact to release ${{ github.ref_name }} (amd64)
         uses: AButler/upload-release-assets@v3.0
         with:
           files: 'src/windows-amd64.exe'
           repo-token: ${{ secrets.GITHUB_TOKEN }}
           release-tag: ${{ github.ref_name }}
+
+  # New: Build & release Windows 32-bit (x86) binary to address Issue #155
+  release-windows-386:
+    if: startsWith(github.ref, 'refs/tags/v')
+    runs-on: ubuntu-latest # cross-compile is fine on Linux runners and is faster
+    environment: production
+    steps:
+      - uses: actions/checkout@v4
+      - name: Golang Installation
+        uses: actions/setup-go@v5
+        with:
+          go-version: '1.24'
+      - name: Golang build (386)
+        env:
+          GOOS: windows
+          GOARCH: 386
+        run: |
+          cd src && go build -o windows-386.exe
+      - name: Deploy artifact to release ${{ github.ref_name }} (386)
+        uses: AButler/upload-release-assets@v3.0
+        with:
+          files: 'src/windows-386.exe'
+          repo-token: ${{ secrets.GITHUB_TOKEN }}
+          release-tag: ${{ github.ref_name }}
---FILE---
@@ -1,50 +0,0 @@
-name: Release Linux Version
-
-on:
-  workflow_dispatch:
-  push:
-    tags:
-      - 'v[0-9]+.[0-9]+.[0-9]+'
-    branches-ignore:
-      - '*'
-
-jobs:
-  release-linux-amd64:
-    if: startsWith(github.ref, 'refs/tags/v')
-    runs-on: ubuntu-latest
-    environment: production
-    steps:
-      - uses: actions/checkout@v4
-      - name: Golang Installation
-        uses: actions/setup-go@v5
-        with:
-          go-version: '1.24'
-      - name: Golang build
-        run: |
-          cd src && go build -o linux-amd64
-      - name: Deploy artifact to release ${{ github.ref_name }}
-        uses: AButler/upload-release-assets@v3.0
-        with:
-          files: 'src/linux-amd64'
-          repo-token: ${{ secrets.GITHUB_TOKEN }}
-          release-tag: ${{ github.ref_name }}
-
-  release-linux-arm64:
-    if: startsWith(github.ref, 'refs/tags/v')
-    runs-on: [ARM64]
-    environment: production
-    steps:
-      - uses: actions/checkout@v4
-      - name: Golang Installation
-        uses: actions/setup-go@v5
-        with:
-          go-version: '1.24'
-      - name: Golang build
-        run: |
-          cd src && go build -o linux-arm64
-      - name: Deploy artifact to release ${{ github.ref_name }}
-        uses: AButler/upload-release-assets@v3.0
-        with:
-          files: 'src/linux-arm64'
-          repo-token: ${{ secrets.GITHUB_TOKEN }}
-          release-tag: ${{ github.ref_name }}
\ No newline at end of file
---FILE---
@@ -1,30 +0,0 @@
-name: Release Mac Version
-
-on:
-  workflow_dispatch:
-  push:
-    tags:
-      - 'v[0-9]+.[0-9]+.[0-9]+'
-    branches-ignore:
-      - '*'
-
-jobs:
-  release-macos:
-    if: startsWith(github.ref, 'refs/tags/v')
-    runs-on: macos-latest
-    environment: production
-    steps:
-      - uses: actions/checkout@v4
-      - name: Golang Installation
-        uses: actions/setup-go@v5
-        with:
-          go-version: '1.24'
-      - name: Golang build
-        run: |
-          cd src && go build -o darwin-amd64
-      - name: Deploy artifact to release ${{ github.ref_name }}
-        uses: AButler/upload-release-assets@v3.0
-        with:
-          files: 'src/darwin-amd64'
-          repo-token: ${{ secrets.GITHUB_TOKEN }}
-          release-tag: ${{ github.ref_name }}
---FILE---
@@ -1,55 +0,0 @@
-name: Release Windows Version
-
-on:
-  workflow_dispatch:
-  push:
-    tags:
-      - 'v[0-9]+.[0-9]+.[0-9]+'
-    branches-ignore:
-      - '*'
-
-jobs:
-  # Build & release Windows 64-bit binary (existing behaviour)
-  release-windows-amd64:
-    if: startsWith(github.ref, 'refs/tags/v')
-    runs-on: windows-latest
-    environment: production
-    steps:
-      - uses: actions/checkout@v4
-      - name: Golang Installation
-        uses: actions/setup-go@v5
-        with:
-          go-version: '1.24'
-      - name: Golang build (amd64)
-        run: |
-          cd src && go build -o windows-amd64.exe
-      - name: Deploy artifact to release ${{ github.ref_name }} (amd64)
-        uses: AButler/upload-release-assets@v3.0
-        with:
-          files: 'src/windows-amd64.exe'
-          repo-token: ${{ secrets.GITHUB_TOKEN }}
-          release-tag: ${{ github.ref_name }}
-
-  # New: Build & release Windows 32-bit (x86) binary to address Issue #155
-  release-windows-386:
-    if: startsWith(github.ref, 'refs/tags/v')
-    runs-on: ubuntu-latest # cross-compile is fine on Linux runners and is faster
-    environment: production
-    steps:
-      - uses: actions/checkout@v4
-      - name: Golang Installation
-        uses: actions/setup-go@v5
-        with:
-          go-version: '1.24'
-      - name: Golang build (386)
-        env:
-          GOOS: windows
-          GOARCH: 386
-        run: |
-          cd src && go build -o windows-386.exe
-      - name: Deploy artifact to release ${{ github.ref_name }} (386)
-        uses: AButler/upload-release-assets@v3.0
-        with:
-          files: 'src/windows-386.exe'
-          repo-token: ${{ secrets.GITHUB_TOKEN }}
-          release-tag: ${{ github.ref_name }}
---FILE---
@@ -0,0 +1,32 @@
+name: Release
+
+on:
+  workflow_dispatch:
+  push:
+    tags:
+      - 'v[0-9]+.[0-9]+.[0-9]+'
+
+jobs:
+  goreleaser:
+    if: startsWith(github.ref, 'refs/tags/v')
+    runs-on: ubuntu-latest
+    permissions:
+      contents: write    # allow GoReleaser to upload assets
+    steps:
+      - uses: actions/checkout@v4
+
+      - name: Set up Go
+        uses: actions/setup-go@v5
+        with:
+          go-version: '1.24'
+
+      - name: Install GoReleaser
+        uses: goreleaser/goreleaser-action@v5
+        with:
+          version: latest
+          install-only: true
+
+      - name: Run GoReleaser
+        env:
+          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
+        run: goreleaser release --clean --timeout 60m
\ No newline at end of file
---FILE---
@@ -0,0 +1,39 @@
+project_name: whatsapp
+
+builds:
+  - id: default
+    # The root of the Go module containing main.go
+    main: ./src
+    goos:
+      - windows
+      - linux
+      - darwin
+    goarch:
+      - amd64   # 64-bit
+      - arm64   # Apple Silicon & Linux arm64
+      - 386     # 32-bit Windows (issue #155)
+    # Output executable name pattern
+    ldflags: -s -w
+    # Name artifacts per OS/Arch similar to previous manual build names
+    binary: "{{ .Os }}-{{ .Arch }}"
+
+archives:
+  - id: binaries
+    builds:
+      - default
+    format: zip
+    name_template: "{{ .ProjectName }}_{{ .Version }}_{{ .Os }}_{{ .Arch }}"
+    replacements:
+      windows: windows
+      darwin: macOS
+      linux: linux
+
+checksum:
+  name_template: "checksums.txt"
+
+release:
+  github:
+    owner: "{{ .Env.REPO_OWNER | default `aldinokemal` }}"
+    name: "{{ .Env.REPO_NAME | default `go-whatsapp-web-multidevice` }}"
+    draft: false
+    prerelease: false
\ No newline at end of file
---FILE---
@@ -23,17 +23,13 @@ archives:
       - default
     format: zip
     name_template: "{{ .ProjectName }}_{{ .Version }}_{{ .Os }}_{{ .Arch }}"
-    replacements:
-      windows: windows
-      darwin: macOS
-      linux: linux
 
 checksum:
   name_template: "checksums.txt"
 
 release:
+  draft: false
+  prerelease: false
   github:
-    owner: "{{ .Env.REPO_OWNER | default `aldinokemal` }}"
-    name: "{{ .Env.REPO_NAME | default `go-whatsapp-web-multidevice` }}"
-    draft: false
-    prerelease: false
\ No newline at end of file
+    owner: "aldinokemal"
+    name: "go-whatsapp-web-multidevice"
\ No newline at end of file
---FILE---
@@ -0,0 +1,118 @@
+project_name: whatsapp
+release:
+  github:
+    owner: aldinokemal
+    name: go-whatsapp-web-multidevice
+  prerelease: "false"
+  name_template: '{{.Tag}}'
+builds:
+  - id: default
+    goos:
+      - windows
+      - linux
+      - darwin
+    goarch:
+      - amd64
+      - arm64
+      - "386"
+    goarm:
+      - "6"
+    gomips:
+      - hardfloat
+    goamd64:
+      - v1
+    targets:
+      - windows_amd64_v1
+      - windows_arm64
+      - windows_386
+      - linux_amd64_v1
+      - linux_arm64
+      - linux_386
+      - darwin_amd64_v1
+      - darwin_arm64
+    dir: .
+    main: ./src
+    binary: '{{ .Os }}-{{ .Arch }}'
+    builder: go
+    gobinary: go
+    command: build
+    ldflags:
+      - -s -w
+archives:
+  - id: binaries
+    builds:
+      - default
+    name_template: '{{ .ProjectName }}_{{ .Version }}_{{ .Os }}_{{ .Arch }}'
+    format: zip
+    files:
+      - src: license*
+      - src: LICENSE*
+      - src: readme*
+      - src: README*
+      - src: changelog*
+      - src: CHANGELOG*
+snapshot:
+  name_template: '{{ .Version }}-SNAPSHOT-{{ .ShortCommit }}'
+checksum:
+  name_template: checksums.txt
+  algorithm: sha256
+changelog:
+  format: '{{ .SHA }}: {{ .Message }} ({{ with .AuthorUsername }}@{{ . }}{{ else }}{{ .AuthorName }} <{{ .AuthorEmail }}>{{ end }})'
+dist: dist
+env_files:
+  github_token: ~/.config/goreleaser/github_token
+  gitlab_token: ~/.config/goreleaser/gitlab_token
+  gitea_token: ~/.config/goreleaser/gitea_token
+source:
+  name_template: '{{ .ProjectName }}-{{ .Version }}'
+  format: tar.gz
+gomod:
+  gobinary: go
+announce:
+  twitter:
+    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
+  mastodon:
+    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
+    server: ""
+  reddit:
+    title_template: '{{ .ProjectName }} {{ .Tag }} is out!'
+    url_template: '{{ .ReleaseURL }}'
+  slack:
+    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
+    username: GoReleaser
+  discord:
+    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
+    author: GoReleaser
+    color: "3888754"
+    icon_url: https://goreleaser.com/static/avatar.png
+  teams:
+    title_template: '{{ .ProjectName }} {{ .Tag }} is out!'
+    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
+    color: '#2D313E'
+    icon_url: https://goreleaser.com/static/avatar.png
+  smtp:
+    subject_template: '{{ .ProjectName }} {{ .Tag }} is out!'
+    body_template: 'You can view details from: {{ .ReleaseURL }}'
+  mattermost:
+    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
+    title_template: '{{ .ProjectName }} {{ .Tag }} is out!'
+    username: GoReleaser
+  linkedin:
+    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
+  telegram:
+    message_template: '{{ mdv2escape .ProjectName }} {{ mdv2escape .Tag }} is out{{ mdv2escape "!" }} Check it out at {{ mdv2escape .ReleaseURL }}'
+    parse_mode: MarkdownV2
+  webhook:
+    message_template: '{ "message": "{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}"}'
+    content_type: application/json; charset=utf-8
+  opencollective:
+    title_template: '{{ .Tag }}'
+    message_template: '{{ .ProjectName }} {{ .Tag }} is out!<br/>Check it out at <a href="{{ .ReleaseURL }}">{{ .ReleaseURL }}</a>'
+  bluesky:
+    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
+git:
+  tag_sort: -version:refname
+github_urls:
+  download: https://github.com
+gitlab_urls:
+  download: https://gitlab.com
---FILE---
@@ -0,0 +1 @@
+{"project_name":"whatsapp","tag":"v6.2.0","previous_tag":"v6.1.2","version":"6.2.0-SNAPSHOT-a9d3470","commit":"a9d34700536a2a89088806c00d96fbde08a079a9","date":"2025-07-07T13:25:46.144612632Z","runtime":{"goos":"linux","goarch":"amd64"}}
\ No newline at end of file
---FILE---
@@ -1 +1 @@
-{"project_name":"whatsapp","tag":"v6.2.0","previous_tag":"v6.1.2","version":"6.2.0-SNAPSHOT-a9d3470","commit":"a9d34700536a2a89088806c00d96fbde08a079a9","date":"2025-07-07T13:25:46.144612632Z","runtime":{"goos":"linux","goarch":"amd64"}}
\ No newline at end of file
+{"project_name":"whatsapp","tag":"v6.2.0","previous_tag":"v6.1.2","version":"6.2.0-SNAPSHOT-e59ec61","commit":"e59ec61c135cea65f966577f929283c82cdb6593","date":"2025-07-07T13:26:37.563923491Z","runtime":{"goos":"linux","goarch":"amd64"}}
\ No newline at end of file
---FILE---
@@ -2,8 +2,8 @@ project_name: whatsapp
 
 builds:
   - id: default
-    # The root of the Go module containing main.go
-    main: ./src
+    dir: ./src
+    main: .
     goos:
       - windows
       - linux
---FILE---
@@ -30,8 +30,8 @@ builds:
       - linux_386
       - darwin_amd64_v1
       - darwin_arm64
-    dir: .
-    main: ./src
+    dir: ./src
+    main: .
     binary: '{{ .Os }}-{{ .Arch }}'
     builder: go
     gobinary: go
---FILE---
@@ -1 +1 @@
-{"project_name":"whatsapp","tag":"v6.2.0","previous_tag":"v6.1.2","version":"6.2.0-SNAPSHOT-e59ec61","commit":"e59ec61c135cea65f966577f929283c82cdb6593","date":"2025-07-07T13:26:37.563923491Z","runtime":{"goos":"linux","goarch":"amd64"}}
\ No newline at end of file
+{"project_name":"whatsapp","tag":"v6.2.0","previous_tag":"v6.1.2","version":"6.2.0-SNAPSHOT-fca67c8","commit":"fca67c8e8f58f03a8e4e8cc497e01de025e9335a","date":"2025-07-07T13:29:51.866862262Z","runtime":{"goos":"linux","goarch":"amd64"}}
\ No newline at end of file
---FILE---
@@ -1 +1 @@
-{"project_name":"whatsapp","tag":"v6.2.0","previous_tag":"v6.1.2","version":"6.2.0-SNAPSHOT-fca67c8","commit":"fca67c8e8f58f03a8e4e8cc497e01de025e9335a","date":"2025-07-07T13:29:51.866862262Z","runtime":{"goos":"linux","goarch":"amd64"}}
\ No newline at end of file
+{"project_name":"whatsapp","tag":"v6.2.0","previous_tag":"v6.1.2","version":"6.2.0-SNAPSHOT-e8dfc0b","commit":"e8dfc0baf697c4dc8e60d7aa5fb6832b6628076d","date":"2025-07-07T13:31:46.768949327Z","runtime":{"goos":"linux","goarch":"amd64"}}
\ No newline at end of file
---FILE---
@@ -13,6 +13,9 @@ import (
 	"github.com/go-ozzo/ozzo-validation/v4/is"
 )
 
+// maxDuration represents the maximum allowed duration in seconds (uint32 max).
+const maxDuration int64 = 4294967295
+
 func ValidateSendMessage(ctx context.Context, request domainSend.MessageRequest) error {
 	err := validation.ValidateStructWithContext(ctx, &request,
 		validation.Field(&request.Phone, validation.Required),
@@ -24,7 +27,7 @@ func ValidateSendMessage(ctx context.Context, request domainSend.MessageRequest)
 	}
 
 	// Custom validation for optional Duration
-	if request.Duration != nil && (*request.Duration < 0 || *request.Duration > 4294967295) {
+	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
 		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
 	}
 	return nil
@@ -67,7 +70,7 @@ func ValidateSendImage(ctx context.Context, request domainSend.ImageRequest) err
 	}
 
 	// Validate duration
-	if request.Duration != nil && (*request.Duration < 0 || *request.Duration > 4294967295) {
+	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
 		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
 	}
 
@@ -89,7 +92,7 @@ func ValidateSendFile(ctx context.Context, request domainSend.FileRequest) error
 		return pkgError.ValidationError(fmt.Sprintf("max file upload is %s, please upload in cloud and send via text if your file is higher than %s", maxSizeString, maxSizeString))
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || *request.Duration > 4294967295) {
+	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
 		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
 	}
 
@@ -141,7 +144,7 @@ func ValidateSendVideo(ctx context.Context, request domainSend.VideoRequest) err
 		}
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || *request.Duration > 4294967295) {
+	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
 		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
 	}
 
@@ -159,7 +162,7 @@ func ValidateSendContact(ctx context.Context, request domainSend.ContactRequest)
 		return pkgError.ValidationError(err.Error())
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || *request.Duration > 4294967295) {
+	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
 		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
 	}
 
@@ -177,7 +180,7 @@ func ValidateSendLink(ctx context.Context, request domainSend.LinkRequest) error
 		return pkgError.ValidationError(err.Error())
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || *request.Duration > 4294967295) {
+	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
 		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
 	}
 
@@ -195,7 +198,7 @@ func ValidateSendLocation(ctx context.Context, request domainSend.LocationReques
 		return pkgError.ValidationError(err.Error())
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || *request.Duration > 4294967295) {
+	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
 		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
 	}
 
@@ -265,7 +268,7 @@ func ValidateSendAudio(ctx context.Context, request domainSend.AudioRequest) err
 		}
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || *request.Duration > 4294967295) {
+	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
 		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
 	}
 
@@ -293,7 +296,7 @@ func ValidateSendPoll(ctx context.Context, request domainSend.PollRequest) error
 		return pkgError.ValidationError(err.Error())
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || *request.Duration > 4294967295) {
+	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
 		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
 	}
 
---FILE---
@@ -0,0 +1 @@
+[{"name":"metadata.json","path":"dist/metadata.json","internal_type":30,"type":"Metadata"},{"name":"linux-amd64","path":"dist/default_linux_amd64_v1/linux-amd64","goos":"linux","goarch":"amd64","goamd64":"v1","internal_type":4,"type":"Binary","extra":{"Binary":"linux-amd64","Ext":"","ID":"default"}},{"name":"windows-amd64.exe","path":"dist/default_windows_amd64_v1/windows-amd64.exe","goos":"windows","goarch":"amd64","goamd64":"v1","internal_type":4,"type":"Binary","extra":{"Binary":"windows-amd64","Ext":".exe","ID":"default"}},{"name":"windows-arm64.exe","path":"dist/default_windows_arm64/windows-arm64.exe","goos":"windows","goarch":"arm64","internal_type":4,"type":"Binary","extra":{"Binary":"windows-arm64","Ext":".exe","ID":"default"}},{"name":"windows-386.exe","path":"dist/default_windows_386/windows-386.exe","goos":"windows","goarch":"386","internal_type":4,"type":"Binary","extra":{"Binary":"windows-386","Ext":".exe","ID":"default"}},{"name":"linux-arm64","path":"dist/default_linux_arm64/linux-arm64","goos":"linux","goarch":"arm64","internal_type":4,"type":"Binary","extra":{"Binary":"linux-arm64","Ext":"","ID":"default"}},{"name":"darwin-arm64","path":"dist/default_darwin_arm64/darwin-arm64","goos":"darwin","goarch":"arm64","internal_type":4,"type":"Binary","extra":{"Binary":"darwin-arm64","Ext":"","ID":"default"}},{"name":"linux-386","path":"dist/default_linux_386/linux-386","goos":"linux","goarch":"386","internal_type":4,"type":"Binary","extra":{"Binary":"linux-386","Ext":"","ID":"default"}},{"name":"darwin-amd64","path":"dist/default_darwin_amd64_v1/darwin-amd64","goos":"darwin","goarch":"amd64","goamd64":"v1","internal_type":4,"type":"Binary","extra":{"Binary":"darwin-amd64","Ext":"","ID":"default"}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_linux_386.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_linux_386.zip","goos":"linux","goarch":"386","internal_type":1,"type":"Archive","extra":{"Binaries":["linux-386"],"Checksum":"sha256:086698ebbc36c0cb19cce1338c54050f29f3a1bc928801791b8d049aac466472","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_darwin_amd64.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_darwin_amd64.zip","goos":"darwin","goarch":"amd64","goamd64":"v1","internal_type":1,"type":"Archive","extra":{"Binaries":["darwin-amd64"],"Checksum":"sha256:95ce97e30fe9fe033309e0e040734566ed7561df9f3de4060600e4f8a7118bb6","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_windows_amd64.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_windows_amd64.zip","goos":"windows","goarch":"amd64","goamd64":"v1","internal_type":1,"type":"Archive","extra":{"Binaries":["windows-amd64.exe"],"Checksum":"sha256:a1498242e020d56a468c95fce6ac450ec7bdf230e519ee272ef7de85cead145e","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_linux_amd64.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_linux_amd64.zip","goos":"linux","goarch":"amd64","goamd64":"v1","internal_type":1,"type":"Archive","extra":{"Binaries":["linux-amd64"],"Checksum":"sha256:26c203fd1737bd9bc66ab470224e2a3a0c3d09658fbbce49b760a58d3139a684","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_windows_arm64.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_windows_arm64.zip","goos":"windows","goarch":"arm64","internal_type":1,"type":"Archive","extra":{"Binaries":["windows-arm64.exe"],"Checksum":"sha256:f92c2e32b74e6687601e65f7947a033551335a4e7b2ce023be3b9ac693e5512b","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_windows_386.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_windows_386.zip","goos":"windows","goarch":"386","internal_type":1,"type":"Archive","extra":{"Binaries":["windows-386.exe"],"Checksum":"sha256:dd59a8b48e8d4bce4290e0bd83f75069a5df4a6ef54f05d910a27923e5363a3d","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_darwin_arm64.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_darwin_arm64.zip","goos":"darwin","goarch":"arm64","internal_type":1,"type":"Archive","extra":{"Binaries":["darwin-arm64"],"Checksum":"sha256:d153db6429b61ca42309ff2df637edc006f31cd6ef2d8d724fec122c1f9d3133","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_linux_arm64.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_linux_arm64.zip","goos":"linux","goarch":"arm64","internal_type":1,"type":"Archive","extra":{"Binaries":["linux-arm64"],"Checksum":"sha256:894c18c57be60915c53ca2c401b5e8c1c2f5f8e5eda7a66f24be60cdc701b804","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"checksums.txt","path":"dist/checksums.txt","internal_type":12,"type":"Checksum","extra":{}}]
\ No newline at end of file
---FILE---
@@ -0,0 +1,8 @@
+95ce97e30fe9fe033309e0e040734566ed7561df9f3de4060600e4f8a7118bb6  whatsapp_6.2.0-SNAPSHOT-828286e_darwin_amd64.zip
+d153db6429b61ca42309ff2df637edc006f31cd6ef2d8d724fec122c1f9d3133  whatsapp_6.2.0-SNAPSHOT-828286e_darwin_arm64.zip
+086698ebbc36c0cb19cce1338c54050f29f3a1bc928801791b8d049aac466472  whatsapp_6.2.0-SNAPSHOT-828286e_linux_386.zip
+26c203fd1737bd9bc66ab470224e2a3a0c3d09658fbbce49b760a58d3139a684  whatsapp_6.2.0-SNAPSHOT-828286e_linux_amd64.zip
+894c18c57be60915c53ca2c401b5e8c1c2f5f8e5eda7a66f24be60cdc701b804  whatsapp_6.2.0-SNAPSHOT-828286e_linux_arm64.zip
+dd59a8b48e8d4bce4290e0bd83f75069a5df4a6ef54f05d910a27923e5363a3d  whatsapp_6.2.0-SNAPSHOT-828286e_windows_386.zip
+a1498242e020d56a468c95fce6ac450ec7bdf230e519ee272ef7de85cead145e  whatsapp_6.2.0-SNAPSHOT-828286e_windows_amd64.zip
+f92c2e32b74e6687601e65f7947a033551335a4e7b2ce023be3b9ac693e5512b  whatsapp_6.2.0-SNAPSHOT-828286e_windows_arm64.zip
---FILE---
@@ -1 +1 @@
-{"project_name":"whatsapp","tag":"v6.2.0","previous_tag":"v6.1.2","version":"6.2.0-SNAPSHOT-e8dfc0b","commit":"e8dfc0baf697c4dc8e60d7aa5fb6832b6628076d","date":"2025-07-07T13:31:46.768949327Z","runtime":{"goos":"linux","goarch":"amd64"}}
\ No newline at end of file
+{"project_name":"whatsapp","tag":"v6.2.0","previous_tag":"v6.1.2","version":"6.2.0-SNAPSHOT-828286e","commit":"828286e57fbbf2abe582adb17cb92755fa1cb267","date":"2025-07-07T13:42:22.191615073Z","runtime":{"goos":"linux","goarch":"amd64"}}
\ No newline at end of file
---FILE---
@@ -9,4 +9,5 @@ main.exe
 src/pkged.go
 storages
 .env
-bin
\ No newline at end of file
+bin
+dist
\ No newline at end of file
---FILE---
@@ -9,9 +9,9 @@ builds:
       - linux
       - darwin
     goarch:
-      - amd64   # 64-bit
-      - arm64   # Apple Silicon & Linux arm64
-      - 386     # 32-bit Windows (issue #155)
+      - "amd64"   # 64-bit
+      - "arm64"   # Apple Silicon & Linux arm64
+      - "386"     # 32-bit Windows (issue #155)
     # Output executable name pattern
     ldflags: -s -w
     # Name artifacts per OS/Arch similar to previous manual build names
@@ -29,7 +29,6 @@ checksum:
 
 release:
   draft: false
-  prerelease: false
   github:
     owner: "aldinokemal"
     name: "go-whatsapp-web-multidevice"
\ No newline at end of file
---FILE---
@@ -1 +0,0 @@
-[{"name":"metadata.json","path":"dist/metadata.json","internal_type":30,"type":"Metadata"},{"name":"linux-amd64","path":"dist/default_linux_amd64_v1/linux-amd64","goos":"linux","goarch":"amd64","goamd64":"v1","internal_type":4,"type":"Binary","extra":{"Binary":"linux-amd64","Ext":"","ID":"default"}},{"name":"windows-amd64.exe","path":"dist/default_windows_amd64_v1/windows-amd64.exe","goos":"windows","goarch":"amd64","goamd64":"v1","internal_type":4,"type":"Binary","extra":{"Binary":"windows-amd64","Ext":".exe","ID":"default"}},{"name":"windows-arm64.exe","path":"dist/default_windows_arm64/windows-arm64.exe","goos":"windows","goarch":"arm64","internal_type":4,"type":"Binary","extra":{"Binary":"windows-arm64","Ext":".exe","ID":"default"}},{"name":"windows-386.exe","path":"dist/default_windows_386/windows-386.exe","goos":"windows","goarch":"386","internal_type":4,"type":"Binary","extra":{"Binary":"windows-386","Ext":".exe","ID":"default"}},{"name":"linux-arm64","path":"dist/default_linux_arm64/linux-arm64","goos":"linux","goarch":"arm64","internal_type":4,"type":"Binary","extra":{"Binary":"linux-arm64","Ext":"","ID":"default"}},{"name":"darwin-arm64","path":"dist/default_darwin_arm64/darwin-arm64","goos":"darwin","goarch":"arm64","internal_type":4,"type":"Binary","extra":{"Binary":"darwin-arm64","Ext":"","ID":"default"}},{"name":"linux-386","path":"dist/default_linux_386/linux-386","goos":"linux","goarch":"386","internal_type":4,"type":"Binary","extra":{"Binary":"linux-386","Ext":"","ID":"default"}},{"name":"darwin-amd64","path":"dist/default_darwin_amd64_v1/darwin-amd64","goos":"darwin","goarch":"amd64","goamd64":"v1","internal_type":4,"type":"Binary","extra":{"Binary":"darwin-amd64","Ext":"","ID":"default"}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_linux_386.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_linux_386.zip","goos":"linux","goarch":"386","internal_type":1,"type":"Archive","extra":{"Binaries":["linux-386"],"Checksum":"sha256:086698ebbc36c0cb19cce1338c54050f29f3a1bc928801791b8d049aac466472","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_darwin_amd64.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_darwin_amd64.zip","goos":"darwin","goarch":"amd64","goamd64":"v1","internal_type":1,"type":"Archive","extra":{"Binaries":["darwin-amd64"],"Checksum":"sha256:95ce97e30fe9fe033309e0e040734566ed7561df9f3de4060600e4f8a7118bb6","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_windows_amd64.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_windows_amd64.zip","goos":"windows","goarch":"amd64","goamd64":"v1","internal_type":1,"type":"Archive","extra":{"Binaries":["windows-amd64.exe"],"Checksum":"sha256:a1498242e020d56a468c95fce6ac450ec7bdf230e519ee272ef7de85cead145e","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_linux_amd64.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_linux_amd64.zip","goos":"linux","goarch":"amd64","goamd64":"v1","internal_type":1,"type":"Archive","extra":{"Binaries":["linux-amd64"],"Checksum":"sha256:26c203fd1737bd9bc66ab470224e2a3a0c3d09658fbbce49b760a58d3139a684","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_windows_arm64.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_windows_arm64.zip","goos":"windows","goarch":"arm64","internal_type":1,"type":"Archive","extra":{"Binaries":["windows-arm64.exe"],"Checksum":"sha256:f92c2e32b74e6687601e65f7947a033551335a4e7b2ce023be3b9ac693e5512b","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_windows_386.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_windows_386.zip","goos":"windows","goarch":"386","internal_type":1,"type":"Archive","extra":{"Binaries":["windows-386.exe"],"Checksum":"sha256:dd59a8b48e8d4bce4290e0bd83f75069a5df4a6ef54f05d910a27923e5363a3d","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_darwin_arm64.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_darwin_arm64.zip","goos":"darwin","goarch":"arm64","internal_type":1,"type":"Archive","extra":{"Binaries":["darwin-arm64"],"Checksum":"sha256:d153db6429b61ca42309ff2df637edc006f31cd6ef2d8d724fec122c1f9d3133","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"whatsapp_6.2.0-SNAPSHOT-828286e_linux_arm64.zip","path":"dist/whatsapp_6.2.0-SNAPSHOT-828286e_linux_arm64.zip","goos":"linux","goarch":"arm64","internal_type":1,"type":"Archive","extra":{"Binaries":["linux-arm64"],"Checksum":"sha256:894c18c57be60915c53ca2c401b5e8c1c2f5f8e5eda7a66f24be60cdc701b804","Format":"zip","ID":"binaries","Replaces":null,"WrappedIn":""}},{"name":"checksums.txt","path":"dist/checksums.txt","internal_type":12,"type":"Checksum","extra":{}}]
\ No newline at end of file
---FILE---
@@ -1,8 +0,0 @@
-95ce97e30fe9fe033309e0e040734566ed7561df9f3de4060600e4f8a7118bb6  whatsapp_6.2.0-SNAPSHOT-828286e_darwin_amd64.zip
-d153db6429b61ca42309ff2df637edc006f31cd6ef2d8d724fec122c1f9d3133  whatsapp_6.2.0-SNAPSHOT-828286e_darwin_arm64.zip
-086698ebbc36c0cb19cce1338c54050f29f3a1bc928801791b8d049aac466472  whatsapp_6.2.0-SNAPSHOT-828286e_linux_386.zip
-26c203fd1737bd9bc66ab470224e2a3a0c3d09658fbbce49b760a58d3139a684  whatsapp_6.2.0-SNAPSHOT-828286e_linux_amd64.zip
-894c18c57be60915c53ca2c401b5e8c1c2f5f8e5eda7a66f24be60cdc701b804  whatsapp_6.2.0-SNAPSHOT-828286e_linux_arm64.zip
-dd59a8b48e8d4bce4290e0bd83f75069a5df4a6ef54f05d910a27923e5363a3d  whatsapp_6.2.0-SNAPSHOT-828286e_windows_386.zip
-a1498242e020d56a468c95fce6ac450ec7bdf230e519ee272ef7de85cead145e  whatsapp_6.2.0-SNAPSHOT-828286e_windows_amd64.zip
-f92c2e32b74e6687601e65f7947a033551335a4e7b2ce023be3b9ac693e5512b  whatsapp_6.2.0-SNAPSHOT-828286e_windows_arm64.zip
---FILE---
@@ -1,118 +0,0 @@
-project_name: whatsapp
-release:
-  github:
-    owner: aldinokemal
-    name: go-whatsapp-web-multidevice
-  prerelease: "false"
-  name_template: '{{.Tag}}'
-builds:
-  - id: default
-    goos:
-      - windows
-      - linux
-      - darwin
-    goarch:
-      - amd64
-      - arm64
-      - "386"
-    goarm:
-      - "6"
-    gomips:
-      - hardfloat
-    goamd64:
-      - v1
-    targets:
-      - windows_amd64_v1
-      - windows_arm64
-      - windows_386
-      - linux_amd64_v1
-      - linux_arm64
-      - linux_386
-      - darwin_amd64_v1
-      - darwin_arm64
-    dir: ./src
-    main: .
-    binary: '{{ .Os }}-{{ .Arch }}'
-    builder: go
-    gobinary: go
-    command: build
-    ldflags:
-      - -s -w
-archives:
-  - id: binaries
-    builds:
-      - default
-    name_template: '{{ .ProjectName }}_{{ .Version }}_{{ .Os }}_{{ .Arch }}'
-    format: zip
-    files:
-      - src: license*
-      - src: LICENSE*
-      - src: readme*
-      - src: README*
-      - src: changelog*
-      - src: CHANGELOG*
-snapshot:
-  name_template: '{{ .Version }}-SNAPSHOT-{{ .ShortCommit }}'
-checksum:
-  name_template: checksums.txt
-  algorithm: sha256
-changelog:
-  format: '{{ .SHA }}: {{ .Message }} ({{ with .AuthorUsername }}@{{ . }}{{ else }}{{ .AuthorName }} <{{ .AuthorEmail }}>{{ end }})'
-dist: dist
-env_files:
-  github_token: ~/.config/goreleaser/github_token
-  gitlab_token: ~/.config/goreleaser/gitlab_token
-  gitea_token: ~/.config/goreleaser/gitea_token
-source:
-  name_template: '{{ .ProjectName }}-{{ .Version }}'
-  format: tar.gz
-gomod:
-  gobinary: go
-announce:
-  twitter:
-    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
-  mastodon:
-    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
-    server: ""
-  reddit:
-    title_template: '{{ .ProjectName }} {{ .Tag }} is out!'
-    url_template: '{{ .ReleaseURL }}'
-  slack:
-    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
-    username: GoReleaser
-  discord:
-    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
-    author: GoReleaser
-    color: "3888754"
-    icon_url: https://goreleaser.com/static/avatar.png
-  teams:
-    title_template: '{{ .ProjectName }} {{ .Tag }} is out!'
-    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
-    color: '#2D313E'
-    icon_url: https://goreleaser.com/static/avatar.png
-  smtp:
-    subject_template: '{{ .ProjectName }} {{ .Tag }} is out!'
-    body_template: 'You can view details from: {{ .ReleaseURL }}'
-  mattermost:
-    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
-    title_template: '{{ .ProjectName }} {{ .Tag }} is out!'
-    username: GoReleaser
-  linkedin:
-    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
-  telegram:
-    message_template: '{{ mdv2escape .ProjectName }} {{ mdv2escape .Tag }} is out{{ mdv2escape "!" }} Check it out at {{ mdv2escape .ReleaseURL }}'
-    parse_mode: MarkdownV2
-  webhook:
-    message_template: '{ "message": "{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}"}'
-    content_type: application/json; charset=utf-8
-  opencollective:
-    title_template: '{{ .Tag }}'
-    message_template: '{{ .ProjectName }} {{ .Tag }} is out!<br/>Check it out at <a href="{{ .ReleaseURL }}">{{ .ReleaseURL }}</a>'
-  bluesky:
-    message_template: '{{ .ProjectName }} {{ .Tag }} is out! Check it out at {{ .ReleaseURL }}'
-git:
-  tag_sort: -version:refname
-github_urls:
-  download: https://github.com
-gitlab_urls:
-  download: https://gitlab.com
---FILE---
@@ -1 +0,0 @@
-{"project_name":"whatsapp","tag":"v6.2.0","previous_tag":"v6.1.2","version":"6.2.0-SNAPSHOT-828286e","commit":"828286e57fbbf2abe582adb17cb92755fa1cb267","date":"2025-07-07T13:42:22.191615073Z","runtime":{"goos":"linux","goarch":"amd64"}}
\ No newline at end of file
---FILE---
@@ -28,5 +28,5 @@ jobs:
 
       - name: Run GoReleaser
         env:
-          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
+          GITHUB_TOKEN: ${{ secrets.GH_TOKEN }}
         run: goreleaser release --clean --timeout 60m
\ No newline at end of file
---FILE---
@@ -2,11 +2,6 @@ name: Build Docker Image
 
 on:
   workflow_dispatch:
-  push:
-    tags:
-      - 'v[0-9]+.[0-9]+.[0-9]+'
-    branches-ignore:
-      - '*'
 
 jobs:
   build-and-push-amd:
---FILE---
@@ -7,11 +7,136 @@ on:
       - 'v[0-9]+.[0-9]+.[0-9]+'
 
 jobs:
-  goreleaser:
+  build-linux-windows:
     if: startsWith(github.ref, 'refs/tags/v')
     runs-on: ubuntu-latest
     permissions:
-      contents: write    # allow GoReleaser to upload assets
+      contents: write
+    steps:
+      - uses: actions/checkout@v4
+
+      - name: Set up Go
+        uses: actions/setup-go@v5
+        with:
+          go-version: '1.24'
+
+      - name: Install cross-compilation toolchains
+        run: |
+          sudo apt-get update
+          sudo apt-get install -y \
+            gcc-aarch64-linux-gnu \
+            gcc-mingw-w64 \
+            libc6-dev-i386-cross \
+            gcc-i686-linux-gnu
+
+      - name: Install GoReleaser
+        uses: goreleaser/goreleaser-action@v5
+        with:
+          version: latest
+          install-only: true
+
+      - name: Create Linux/Windows GoReleaser config
+        run: |
+          cat > /tmp/.goreleaser-linux-windows.yml << 'EOF'
+          project_name: whatsapp
+          
+          builds:
+            - id: linux-amd64
+              dir: ./src
+              main: .
+              env:
+                - CGO_ENABLED=1
+                - CC=gcc
+              goos:
+                - linux
+              goarch:
+                - amd64
+              ldflags: -s -w
+              binary: "{{ .Os }}-{{ .Arch }}"
+              
+            - id: linux-arm64
+              dir: ./src
+              main: .
+              env:
+                - CGO_ENABLED=1
+                - CC=aarch64-linux-gnu-gcc
+              goos:
+                - linux
+              goarch:
+                - arm64
+              ldflags: -s -w
+              binary: "{{ .Os }}-{{ .Arch }}"
+              
+            - id: linux-386
+              dir: ./src
+              main: .
+              env:
+                - CGO_ENABLED=1
+                - CC=i686-linux-gnu-gcc
+              goos:
+                - linux
+              goarch:
+                - "386"
+              ldflags: -s -w
+              binary: "{{ .Os }}-{{ .Arch }}"
+              
+            - id: windows-amd64
+              dir: ./src
+              main: .
+              env:
+                - CGO_ENABLED=1
+                - CC=x86_64-w64-mingw32-gcc
+              goos:
+                - windows
+              goarch:
+                - amd64
+              ldflags: -s -w
+              binary: "{{ .Os }}-{{ .Arch }}"
+              
+            - id: windows-386
+              dir: ./src
+              main: .
+              env:
+                - CGO_ENABLED=1
+                - CC=i686-w64-mingw32-gcc
+              goos:
+                - windows
+              goarch:
+                - "386"
+              ldflags: -s -w
+              binary: "{{ .Os }}-{{ .Arch }}"
+          
+          archives:
+            - id: binaries
+              builds:
+                - linux-amd64
+                - linux-arm64
+                - linux-386
+                - windows-amd64
+                - windows-386
+              format: zip
+              name_template: "{{ .ProjectName }}_{{ .Version }}_{{ .Os }}_{{ .Arch }}"
+          
+          checksum:
+            name_template: "checksums.txt"
+          
+          release:
+            draft: false
+            github:
+              owner: "aldinokemal"
+              name: "go-whatsapp-web-multidevice"
+          EOF
+
+      - name: Run GoReleaser for Linux/Windows
+        env:
+          GITHUB_TOKEN: ${{ secrets.GH_TOKEN }}
+        run: goreleaser release --config /tmp/.goreleaser-linux-windows.yml --clean --timeout 60m --skip-validate
+
+  build-macos:
+    if: startsWith(github.ref, 'refs/tags/v')
+    runs-on: macos-latest
+    permissions:
+      contents: write
     steps:
       - uses: actions/checkout@v4
 
@@ -26,7 +151,55 @@ jobs:
           version: latest
           install-only: true
 
-      - name: Run GoReleaser
+      - name: Create macOS GoReleaser config
+        run: |
+          cat > /tmp/.goreleaser-macos.yml << 'EOF'
+          project_name: whatsapp
+          
+          builds:
+            - id: darwin-amd64
+              dir: ./src
+              main: .
+              env:
+                - CGO_ENABLED=1
+              goos:
+                - darwin
+              goarch:
+                - amd64
+              ldflags: -s -w
+              binary: "{{ .Os }}-{{ .Arch }}"
+              
+            - id: darwin-arm64
+              dir: ./src
+              main: .
+              env:
+                - CGO_ENABLED=1
+              goos:
+                - darwin
+              goarch:
+                - arm64
+              ldflags: -s -w
+              binary: "{{ .Os }}-{{ .Arch }}"
+          
+          archives:
+            - id: binaries
+              builds:
+                - darwin-amd64
+                - darwin-arm64
+              format: zip
+              name_template: "{{ .ProjectName }}_{{ .Version }}_{{ .Os }}_{{ .Arch }}"
+          
+          checksum:
+            name_template: "checksums-macos.txt"
+          
+          release:
+            draft: false
+            github:
+              owner: "aldinokemal"
+              name: "go-whatsapp-web-multidevice"
+          EOF
+
+      - name: Run GoReleaser for macOS
         env:
           GITHUB_TOKEN: ${{ secrets.GH_TOKEN }}
-        run: goreleaser release --clean --timeout 60m
\ No newline at end of file
+        run: goreleaser release --config /tmp/.goreleaser-macos.yml --timeout 60m --skip-validate
\ No newline at end of file
---FILE---
@@ -1,26 +1,108 @@
 project_name: whatsapp
 
 builds:
-  - id: default
+  # Linux builds (native and cross-compile)
+  - id: linux-amd64
     dir: ./src
     main: .
+    env:
+      - CGO_ENABLED=1
+      - CC=gcc
     goos:
-      - windows
       - linux
+    goarch:
+      - amd64
+    ldflags: -s -w
+    binary: "{{ .Os }}-{{ .Arch }}"
+    
+  - id: linux-arm64
+    dir: ./src
+    main: .
+    env:
+      - CGO_ENABLED=1
+      - CC=aarch64-linux-gnu-gcc
+    goos:
+      - linux
+    goarch:
+      - arm64
+    ldflags: -s -w
+    binary: "{{ .Os }}-{{ .Arch }}"
+    
+  - id: linux-386
+    dir: ./src
+    main: .
+    env:
+      - CGO_ENABLED=1
+      - CC=gcc
+    goos:
+      - linux
+    goarch:
+      - "386"
+    ldflags: -s -w
+    binary: "{{ .Os }}-{{ .Arch }}"
+    
+  # Windows builds
+  - id: windows-amd64
+    dir: ./src
+    main: .
+    env:
+      - CGO_ENABLED=1
+      - CC=x86_64-w64-mingw32-gcc
+    goos:
+      - windows
+    goarch:
+      - amd64
+    ldflags: -s -w
+    binary: "{{ .Os }}-{{ .Arch }}"
+    
+  - id: windows-386
+    dir: ./src
+    main: .
+    env:
+      - CGO_ENABLED=1
+      - CC=i686-w64-mingw32-gcc
+    goos:
+      - windows
+    goarch:
+      - "386"
+    ldflags: -s -w
+    binary: "{{ .Os }}-{{ .Arch }}"
+    
+  # macOS builds (will only work on macOS runners)
+  - id: darwin-amd64
+    dir: ./src
+    main: .
+    env:
+      - CGO_ENABLED=1
+    goos:
+      - darwin
+    goarch:
+      - amd64
+    ldflags: -s -w
+    binary: "{{ .Os }}-{{ .Arch }}"
+    
+  - id: darwin-arm64
+    dir: ./src
+    main: .
+    env:
+      - CGO_ENABLED=1
+    goos:
       - darwin
     goarch:
-      - "amd64"   # 64-bit
-      - "arm64"   # Apple Silicon & Linux arm64
-      - "386"     # 32-bit Windows (issue #155)
-    # Output executable name pattern
+      - arm64
     ldflags: -s -w
-    # Name artifacts per OS/Arch similar to previous manual build names
     binary: "{{ .Os }}-{{ .Arch }}"
 
 archives:
   - id: binaries
     builds:
-      - default
+      - linux-amd64
+      - linux-arm64
+      - linux-386
+      - windows-amd64
+      - windows-386
+      - darwin-amd64
+      - darwin-arm64
     format: zip
     name_template: "{{ .ProjectName }}_{{ .Version }}_{{ .Os }}_{{ .Arch }}"
 
---FILE---
@@ -14,9 +14,7 @@ Your support helps ensure the library stays maintained and receives regular upda
 ___
 
 ![release version](https://img.shields.io/github/v/release/aldinokemal/go-whatsapp-web-multidevice)
-
 ![Build Image](https://github.com/aldinokemal/go-whatsapp-web-multidevice/actions/workflows/build-docker-image.yaml/badge.svg)
-
 ![release windows](https://github.com/aldinokemal/go-whatsapp-web-multidevice/actions/workflows/release-windows.yml/badge.svg)
 ![release linux](https://github.com/aldinokemal/go-whatsapp-web-multidevice/actions/workflows/release-linux.yml/badge.svg)
 ![release macos](https://github.com/aldinokemal/go-whatsapp-web-multidevice/actions/workflows/release-mac.yml/badge.svg)
@@ -36,39 +34,41 @@ Download:
 ## Breaking Changes
 
 - `v6`
-    - For REST mode, you need to run `<binary> rest` instead of `<binary>`
-        - for example: `./whatsapp rest` instead of ~~./whatsapp~~
-    - For MCP mode, you need to run `<binary> mcp`
-        - for example: `./whatsapp mcp`
-
+  - For REST mode, you need to run `<binary> rest` instead of `<binary>`
+    - for example: `./whatsapp rest` instead of ~~./whatsapp~~
+  - For MCP mode, you need to run `<binary> mcp`
+    - for example: `./whatsapp mcp`
+- `v7`
+  - Starting version 7.x we are using goreleaser to build the binary, so you can download the binary from [release](https://github.com/aldinokemal/go-whatsapp-web-multidevice/releases/latest)
+  
 ## Feature
 
 - Send WhatsApp message via http API, [docs/openapi.yml](./docs/openapi.yaml) for more details
 - **MCP (Model Context Protocol) Server Support** - Integrate with AI agents and tools using standardized protocol
 - Mention someone
-    - `@phoneNumber`
-    - example: `Hello @628974812XXXX, @628974812XXXX`
+  - `@phoneNumber`
+  - example: `Hello @628974812XXXX, @628974812XXXX`
 - Post Whatsapp Status
 - Compress image before send
 - Compress video before send
 - Change OS name become your app (it's the device name when connect via mobile)
-    - `--os=Chrome` or `--os=MyApplication`
+  - `--os=Chrome` or `--os=MyApplication`
 - Basic Auth (able to add multi credentials)
-    - `--basic-auth=kemal:secret,toni:password,userName:secretPassword`, or you can simplify
-    - `-b=kemal:secret,toni:password,userName:secretPassword`
+  - `--basic-auth=kemal:secret,toni:password,userName:secretPassword`, or you can simplify
+  - `-b=kemal:secret,toni:password,userName:secretPassword`
 - Customizable port and debug mode
-    - `--port 8000`
-    - `--debug true`
+  - `--port 8000`
+  - `--debug true`
 - Auto reply message
-    - `--autoreply="Don't reply this message"`
+  - `--autoreply="Don't reply this message"`
 - Webhook for received message
-    - `--webhook="http://yourwebhook.site/handler"`, or you can simplify
-    - `-w="http://yourwebhook.site/handler"`
+  - `--webhook="http://yourwebhook.site/handler"`, or you can simplify
+  - `-w="http://yourwebhook.site/handler"`
 - Webhook Secret
   Our webhook will be sent to you with an HMAC header and a sha256 default key `secret`.
 
   You may modify this by using the option below:
-    - `--webhook-secret="secret"`
+  - `--webhook-secret="secret"`
 
 ## Configuration
 
@@ -130,14 +130,14 @@ Note: Command-line flags will override any values set in environment variables o
 ### Dependencies (without docker)
 
 - Mac OS:
-    - `brew install ffmpeg`
-    - `export CGO_CFLAGS_ALLOW="-Xpreprocessor"`
+  - `brew install ffmpeg`
+  - `export CGO_CFLAGS_ALLOW="-Xpreprocessor"`
 - Linux:
-    - `sudo apt update`
-    - `sudo apt install ffmpeg`
+  - `sudo apt update`
+  - `sudo apt install ffmpeg`
 - Windows (not recomended, prefer using [WSL](https://docs.microsoft.com/en-us/windows/wsl/install)):
-    - install ffmpeg, [download here](https://www.ffmpeg.org/download.html#build-windows)
-    - add to ffmpeg to [environment variable](https://www.google.com/search?q=windows+add+to+environment+path)
+  - install ffmpeg, [download here](https://www.ffmpeg.org/download.html#build-windows)
+  - add to ffmpeg to [environment variable](https://www.google.com/search?q=windows+add+to+environment+path)
 
 ## How to use
 
---FILE---
@@ -2,6 +2,11 @@ name: Build Docker Image
 
 on:
   workflow_dispatch:
+  push:
+    tags:
+      - 'v[0-9]+.[0-9]+.[0-9]+'
+    branches-ignore:
+      - '*'
 
 jobs:
   build-and-push-amd:
---FILE---
@@ -8,7 +8,7 @@ on:
 
 jobs:
   build-linux-windows:
-    if: startsWith(github.ref, 'refs/tags/v')
+    if: github.event_name == 'push' && startsWith(github.ref, 'refs/tags/v')
     runs-on: ubuntu-latest
     permissions:
       contents: write
@@ -133,7 +133,7 @@ jobs:
         run: goreleaser release --config /tmp/.goreleaser-linux-windows.yml --clean --timeout 60m --skip-validate
 
   build-macos:
-    if: startsWith(github.ref, 'refs/tags/v')
+    if: github.event_name == 'push' && startsWith(github.ref, 'refs/tags/v')
     runs-on: macos-latest
     permissions:
       contents: write
---FILE---
@@ -1,116 +0,0 @@
-project_name: whatsapp
-
-builds:
-  # Linux builds (native and cross-compile)
-  - id: linux-amd64
-    dir: ./src
-    main: .
-    env:
-      - CGO_ENABLED=1
-      - CC=gcc
-    goos:
-      - linux
-    goarch:
-      - amd64
-    ldflags: -s -w
-    binary: "{{ .Os }}-{{ .Arch }}"
-    
-  - id: linux-arm64
-    dir: ./src
-    main: .
-    env:
-      - CGO_ENABLED=1
-      - CC=aarch64-linux-gnu-gcc
-    goos:
-      - linux
-    goarch:
-      - arm64
-    ldflags: -s -w
-    binary: "{{ .Os }}-{{ .Arch }}"
-    
-  - id: linux-386
-    dir: ./src
-    main: .
-    env:
-      - CGO_ENABLED=1
-      - CC=gcc
-    goos:
-      - linux
-    goarch:
-      - "386"
-    ldflags: -s -w
-    binary: "{{ .Os }}-{{ .Arch }}"
-    
-  # Windows builds
-  - id: windows-amd64
-    dir: ./src
-    main: .
-    env:
-      - CGO_ENABLED=1
-      - CC=x86_64-w64-mingw32-gcc
-    goos:
-      - windows
-    goarch:
-      - amd64
-    ldflags: -s -w
-    binary: "{{ .Os }}-{{ .Arch }}"
-    
-  - id: windows-386
-    dir: ./src
-    main: .
-    env:
-      - CGO_ENABLED=1
-      - CC=i686-w64-mingw32-gcc
-    goos:
-      - windows
-    goarch:
-      - "386"
-    ldflags: -s -w
-    binary: "{{ .Os }}-{{ .Arch }}"
-    
-  # macOS builds (will only work on macOS runners)
-  - id: darwin-amd64
-    dir: ./src
-    main: .
-    env:
-      - CGO_ENABLED=1
-    goos:
-      - darwin
-    goarch:
-      - amd64
-    ldflags: -s -w
-    binary: "{{ .Os }}-{{ .Arch }}"
-    
-  - id: darwin-arm64
-    dir: ./src
-    main: .
-    env:
-      - CGO_ENABLED=1
-    goos:
-      - darwin
-    goarch:
-      - arm64
-    ldflags: -s -w
-    binary: "{{ .Os }}-{{ .Arch }}"
-
-archives:
-  - id: binaries
-    builds:
-      - linux-amd64
-      - linux-arm64
-      - linux-386
-      - windows-amd64
-      - windows-386
-      - darwin-amd64
-      - darwin-arm64
-    format: zip
-    name_template: "{{ .ProjectName }}_{{ .Version }}_{{ .Os }}_{{ .Arch }}"
-
-checksum:
-  name_template: "checksums.txt"
-
-release:
-  draft: false
-  github:
-    owner: "aldinokemal"
-    name: "go-whatsapp-web-multidevice"
\ No newline at end of file
---FILE---
@@ -16,6 +16,19 @@ import (
 // maxDuration represents the maximum allowed duration in seconds (uint32 max).
 const maxDuration int64 = 4294967295
 
+// validateDuration validates that the duration pointer is nil or within acceptable bounds.
+func validateDuration(dur *int) error {
+	if dur == nil {
+		return nil
+	}
+	if *dur < 0 || int64(*dur) > int64(maxDuration) {
+		return pkgError.ValidationError(
+			fmt.Sprintf("duration must be between 0 and %d seconds (0 means no expiry)", maxDuration),
+		)
+	}
+	return nil
+}
+
 func ValidateSendMessage(ctx context.Context, request domainSend.MessageRequest) error {
 	err := validation.ValidateStructWithContext(ctx, &request,
 		validation.Field(&request.Phone, validation.Required),
@@ -27,8 +40,8 @@ func ValidateSendMessage(ctx context.Context, request domainSend.MessageRequest)
 	}
 
 	// Custom validation for optional Duration
-	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
-		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
+	if err := validateDuration(request.Duration); err != nil {
+		return err
 	}
 	return nil
 }
@@ -70,8 +83,8 @@ func ValidateSendImage(ctx context.Context, request domainSend.ImageRequest) err
 	}
 
 	// Validate duration
-	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
-		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
+	if err := validateDuration(request.Duration); err != nil {
+		return err
 	}
 
 	return nil
@@ -92,8 +105,8 @@ func ValidateSendFile(ctx context.Context, request domainSend.FileRequest) error
 		return pkgError.ValidationError(fmt.Sprintf("max file upload is %s, please upload in cloud and send via text if your file is higher than %s", maxSizeString, maxSizeString))
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
-		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
+	if err := validateDuration(request.Duration); err != nil {
+		return err
 	}
 
 	return nil
@@ -144,8 +157,8 @@ func ValidateSendVideo(ctx context.Context, request domainSend.VideoRequest) err
 		}
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
-		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
+	if err := validateDuration(request.Duration); err != nil {
+		return err
 	}
 
 	return nil
@@ -162,8 +175,8 @@ func ValidateSendContact(ctx context.Context, request domainSend.ContactRequest)
 		return pkgError.ValidationError(err.Error())
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
-		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
+	if err := validateDuration(request.Duration); err != nil {
+		return err
 	}
 
 	return nil
@@ -180,8 +193,8 @@ func ValidateSendLink(ctx context.Context, request domainSend.LinkRequest) error
 		return pkgError.ValidationError(err.Error())
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
-		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
+	if err := validateDuration(request.Duration); err != nil {
+		return err
 	}
 
 	return nil
@@ -198,8 +211,8 @@ func ValidateSendLocation(ctx context.Context, request domainSend.LocationReques
 		return pkgError.ValidationError(err.Error())
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
-		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
+	if err := validateDuration(request.Duration); err != nil {
+		return err
 	}
 
 	return nil
@@ -268,8 +281,8 @@ func ValidateSendAudio(ctx context.Context, request domainSend.AudioRequest) err
 		}
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
-		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
+	if err := validateDuration(request.Duration); err != nil {
+		return err
 	}
 
 	return nil
@@ -296,8 +309,8 @@ func ValidateSendPoll(ctx context.Context, request domainSend.PollRequest) error
 		return pkgError.ValidationError(err.Error())
 	}
 
-	if request.Duration != nil && (*request.Duration < 0 || int64(*request.Duration) > maxDuration) {
-		return pkgError.ValidationError("duration must be between 0 and 4294967295 seconds (0 means no expiry)")
+	if err := validateDuration(request.Duration); err != nil {
+		return err
 	}
 
 	// validate options should be unique each other
---FILE---
@@ -129,7 +129,7 @@ jobs:
 
       - name: Run GoReleaser for Linux/Windows
         env:
-          GITHUB_TOKEN: ${{ secrets.GH_TOKEN }}
+          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
         run: goreleaser release --config /tmp/.goreleaser-linux-windows.yml --clean --timeout 60m --skip-validate
 
   build-macos:
@@ -201,5 +201,5 @@ jobs:
 
       - name: Run GoReleaser for macOS
         env:
-          GITHUB_TOKEN: ${{ secrets.GH_TOKEN }}
+          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
         run: goreleaser release --config /tmp/.goreleaser-macos.yml --timeout 60m --skip-validate
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** medium

**Notes (brief reason):** Description only references an issue without explaining the goreleaser migration, workflow changes, or 386 build additions that were implemented.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** medium

**Notes (brief reason):** Description is minimal and doesn't describe the migration work, new goreleaser config, workflow restructuring, or 32-bit build support that was added.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Description contains only "## Context - Resolving issue #155" without describing the goreleaser migration, new release workflow, .goreleaser.yml configuration, removal of old manual build workflows, or addition of 386 architecture support, making it an incomplete description.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [x] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

Description contains only a context section referencing issue #155 without describing the actual changes: migration to goreleaser with new release.yml workflow, addition of .goreleaser.yml configuration, removal of old manual build workflows, and addition of 386 architecture support for 32-bit Windows builds.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
