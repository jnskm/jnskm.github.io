---
task: site-fixes
chunk: 13c ruby-compression
version: V01
description: A6 and A7 fixes in compress_images.rb and watch_images.rb
status: done
created: "2026-12-23 11:35:50 PST"
started: "2026-12-23 11:35:50 PST"
finished: "2026-12-23 11:37:52 PST"
produced_by: workflow agent (implementer), claude-sonnet-5-6; tools Bash; session, run and agent IDs not available
inputs: |
  scripts/compress_images.rb at cca2280, sha256 06409f17fb3f8836782a1c0e29c2565289531ec926088f10c4a290aeafd888be
  scripts/watch_images.rb at cca2280, sha256 5c30cd216dd763ddac3502c1b45ae5e7d65a7d328f7cd79a24a18ad641ba3ce5
  work/site-fixes/13-contracts-V01.md, sha256 784f934f3aa049b952f28d921d2c95029e08ad108dd576b19fa98334f2941ef8, commit 0a7ea62
method: Read the contract and both scripts, edited by exact string replacement, wrote a test with mocked Net::HTTP that runs copies of the scripts in a temporary folder, ran it on the new code and on cca2280.
verification: The test below, run by the implementer. No independent review.
limits: |
  No call to the real TinyPNG service; the reply shapes are mocked.
  A save made while the compressor is running on the same file is not handled by the watcher: the recorded mtime is read after the run. The compressor also writes over such a save if it lands before the write (this overwrite exists at cca2280).
  compress_images.rb exits 0 when a file fails (unchanged), so the watcher cannot tell success from failure.
  An existing backup with identical content is reused, not duplicated.
supersedes: none
---

## VERDICT UP FRONT
Contract 13c items 1 to 4 implemented; 24 changed lines in the two scripts, test file 45 lines. New code: 6 of 6 checks pass. cca2280: 4 fail, 2 pass. Not committed.

## Test on the new code: `ruby work/site-fixes/test_compress_ruby.rb` (exit 0)
```
PASS resize reply body is written
PASS no second download after resize
PASS failed resize keeps compressed image
PASS each original kept once: ["ORIG1", "ORIG2", "ORIG3"]
PASS watcher: 1 save(s), 1 compression(s)
PASS watcher: 2 save(s), 2 compression(s)
```

## Test on cca2280: `ruby work/site-fixes/test_compress_ruby.rb /private/tmp/claude-501/s/897870615757/scratchpad/base13c` (exit 1)
The two scripts were written there with `git show cca2280:scripts/<name>`.
"No second download" passes on cca2280 because its JSON parse of the resize reply raises before any download.
```
FAIL resize reply body is written
PASS no second download after resize
PASS failed resize keeps compressed image
FAIL each original kept once: ["ORIG1"]
FAIL watcher: 1 save(s), 4 compression(s)
FAIL watcher: 2 save(s), 8 compression(s)
```

## git diff --stat
```
 scripts/compress_images.rb | 21 ++++++++++++++-------
 scripts/watch_images.rb    |  3 ++-
 2 files changed, 16 insertions(+), 8 deletions(-)
```

## git diff
```diff
diff --git a/scripts/compress_images.rb b/scripts/compress_images.rb
index 4f5216b..8712975 100755
--- a/scripts/compress_images.rb
+++ b/scripts/compress_images.rb
@@ -53,6 +53,8 @@ def compress_image(image_path, resize_width: nil, resize_height: nil)
     result = JSON.parse(response.body)
     output_url = result['output']['url']
     
+    resized = nil
+    
     # Apply resize if requested (for book/album covers)
     if resize_width && resize_height
       # For resizing, we need to make a POST request to the output URL
@@ -73,7 +75,7 @@ def compress_image(image_path, resize_width: nil, resize_height: nil)
       
       resize_response = resize_http.request(resize_request)
       if resize_response.code == '200'
-        output_url = JSON.parse(resize_response.body)['output']['url']
+        resized = resize_response  # the reply body is the resized image
       else
         puts "  ⚠ Warning: Resize failed (#{resize_response.code}): #{resize_response.body}"
         puts "  Using compressed image without resize"
@@ -81,16 +83,21 @@ def compress_image(image_path, resize_width: nil, resize_height: nil)
     end
     
     # Download the compressed (and optionally resized) image
-    download_uri = URI(output_url)
-    download_request = Net::HTTP::Get.new(download_uri.path)
-    download_request.basic_auth('api', TINYPNG_API_KEY)
-    
-    download_response = http.request(download_request)
+    download_response = resized
+    unless download_response
+      download_request = Net::HTTP::Get.new(URI(output_url).path)
+      download_request.basic_auth('api', TINYPNG_API_KEY)
+      download_response = http.request(download_request)
+    end
     
     if download_response.code == '200'
       # Create backup of original
       backup_path = "#{image_path}.backup"
-      FileUtils.cp(image_path, backup_path)
+      number = 1
+      while File.exist?(backup_path) && !FileUtils.identical?(backup_path, image_path)
+        backup_path = "#{image_path}.#{number += 1}.backup"
+      end
+      FileUtils.cp(image_path, backup_path) unless File.exist?(backup_path)
       
       # Replace original with compressed version
       File.binwrite(image_path, download_response.body)
diff --git a/scripts/watch_images.rb b/scripts/watch_images.rb
index ff829cf..78b9efd 100755
--- a/scripts/watch_images.rb
+++ b/scripts/watch_images.rb
@@ -66,7 +66,8 @@ loop do
           if (Time.now - mtime) < 5
             puts "[#{Time.now.strftime('%H:%M:%S')}] Detected: #{File.basename(image_path)}"
             compress_single_image(image_path, COMPRESS_SCRIPT)
-            processed_files[file_key] = mtime
+            # Record the mtime after compression, so the script's own write is not detected
+            processed_files[file_key] = File.mtime(image_path)
             puts ""
           end
         end
```
