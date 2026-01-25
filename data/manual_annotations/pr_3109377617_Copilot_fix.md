# PR Annotation: 3109377617

## 📊 PR Metadata

- **PR ID:** 3109377617
- **PR Number:** #3065
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/Azure/azure-storage-azcopy/pull/3065

## 📈 Code Change Statistics

- **Files Changed:** 0
  - Source files: 0
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +0 / -0 (total churn: 0)
- **File types:** N/A

---

## 📝 PR Title

```
[Failed] Obscure Error
```

## 📄 PR Description (Body)

```
Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress.

Original issue description:

> I have used AzCopy for many many many months now without any issue.  Unfortunately, today, I was met with the following:
> 
> ```
> Standard output (stdout):
> 
> INFO: Scanning...
> INFO: Any empty folders will not be processed, because source and/or destination doesn't have full folder support
> 
> Job 5b59ca4b-d171-4943-791b-42ee3eb890f3 has started
> Log file is located at: C:\local\UserProfile\.azcopy\5b59ca4b-d171-4943-791b-42ee3eb890f3.log
> 
> 
> 0.0 %, 0 Done, 0 Failed, 26 Pending, 0 Skipped, 26 Total, 
> 79.1 %, 0 Done, 0 Failed, 26 Pending, 0 Skipped, 26 Total, 2-sec Throughput (Mb/s): 4.5432
> INFO: Could not read destination length. If the destination is write-only, use --check-length=false on the command line.
> 79.1 %, 0 Done, 0 Failed, 26 Pending, 0 Skipped, 26 Total, 2-sec Throughput (Mb/s): 4.5432
> 100.0 %, 4 Done, 0 Failed, 22 Pending, 0 Skipped, 26 Total,                               
> 100.0 %, 7 Done, 0 Failed, 19 Pending, 0 Skipped, 26 Total, 
> 100.0 %, 9 Done, 0 Failed, 17 Pending, 0 Skipped, 26 Total, 
> 100.0 %, 12 Done, 0 Failed, 14 Pending, 0 Skipped, 26 Total, 
> 
> Standard error (stderr):
> 
> Exception 0xc0000005 0x0 0x234fe88c970 0x7ff802d5a395
> PC=0x7ff802d5a395
> 
> syscall.Syscall9(0x7ff81dd12e80, 0x9, 0x234fc3d5c70, 0x1, 0x0, 0x0, 0x0, 0x1, 0x0, 0xc0000069b8, ...)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/syscall_windows.go:356 +0xf2
> syscall.(*Proc).Call(0xc00006e600, 0xc0047d31d0, 0x9, 0x9, 0x3e4, 0x0, 0x0, 0xf7c7ce)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/syscall/dll_windows.go:198 +0x7fd
> github.com/Azure/azure-pipeline-go/pipeline.glob..func1.2(0x1, 0xc0031ff000, 0x3e3)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-pipeline-go@v0.2.3/pipeline/defaultlog_windows.go:50 +0x12d
> github.com/Azure/azure-pipeline-go/pipeline.forceLog(0x3, 0xc0031ff000, 0x3e3)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-pipeline-go@v0.2.3/pipeline/defaultlog_windows.go:25 +0xae
> github.com/Azure/azure-pipeline-go/pipeline.ForceLog(0x3, 0xc0031fe400, 0x3e1)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-pipeline-go@v0.2.3/pipeline/defaultlog.go:13 +0x65
> github.com/Azure/azure-storage-azcopy/v10/ste.NewRequestLogPolicyFactory.func1.1(0x1461b80, 0xc000269260, 0xc0014d8c00, 0x10, 0x1, 0x0, 0xc0003366e0)
> 	/home/vsts/work/1/s/ste/xferLogPolicy.go:156 +0x78e
> github.com/Azure/azure-pipeline-go/pipeline.PolicyFunc.Do(0xc002449720, 0x1461b80, 0xc000269260, 0xc0014d8c00, 0xc000336780, 0xb5c60213c7eb0042, 0x1a719c8, 0x30009)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-pipeline-go@v0.2.3/pipeline/core.go:43 +0x4b
> github.com/Azure/azure-storage-azcopy/v10/ste.NewVersionPolicyFactory.func1.1(0x1461b80, 0xc000269260, 0xc0014d8c00, 0x2030009, 0x20, 0x1437270, 0x745e1b)
> 	/home/vsts/work/1/s/ste/mgr-JobPartMgr.go:83 +0x1c9
> github.com/Azure/azure-pipeline-go/pipeline.PolicyFunc.Do(0xc0009cdf50, 0x1461b80, 0xc000269260, 0xc0014d8c00, 0xc00139ebe8, 0x789c06, 0xc0005bdc00, 0x76)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-pipeline-go@v0.2.3/pipeline/core.go:43 +0x4b
> github.com/Azure/azure-storage-blob-go/azblob.responderPolicy.Do(0x1451e00, 0xc0009cdf50, 0xc0022e0580, 0x1461b80, 0xc000269260, 0xc0014d8c00, 0x234fdc93df8, 0x10, 0x10, 0x234fc910108)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-storage-blob-go@v0.13.1-0.20210823171415-e7932f52ad61/azblob/zz_generated_responder_policy.go:33 +0x5a
> github.com/Azure/azure-storage-blob-go/azblob.anonymousCredentialPolicy.Do(...)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-storage-blob-go@v0.13.1-0.20210823171415-e7932f52ad61/azblob/zc_credential_anonymous.go:54
> github.com/Azure/azure-storage-azcopy/v10/ste.(*retryNotificationPolicy).Do(0xc0011d92c0, 0x1461b80, 0xc000269260, 0xc0014d8c00, 0x0, 0xc000269270, 0x1348878, 0xc00139ed68)
> 	/home/vsts/work/1/s/ste/xferRetryNotificationPolicy.go:59 +0x62
> github.com/Azure/azure-pipeline-go/pipeline.PolicyFunc.Do(0xc0011d9300, 0x1461b80, 0xc000269260, 0xc0014d8c00, 0xc000269260, 0xc0011d9440, 0xc000000001, 0x0)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-pipeline-go@v0.2.3/pipeline/core.go:43 +0x4b
> github.com/Azure/azure-storage-azcopy/v10/ste.NewBlobXferRetryPolicyFactory.func1.1(0x1461b10, 0xc000370280, 0xc0014d8b00, 0x10, 0x114f920, 0x64492d747301, 0xc000336580)
> 	/home/vsts/work/1/s/ste/xferRetrypolicy.go:384 +0x762
> github.com/Azure/azure-pipeline-go/pipeline.PolicyFunc.Do(0xc002449770, 0x1461b10, 0xc000370280, 0xc0014d8b00, 0xc000336638, 0x20, 0x143725a, 0xc00139f0f8)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-pipeline-go@v0.2.3/pipeline/core.go:43 +0x4b
> github.com/Azure/azure-storage-blob-go/azblob.NewUniqueRequestIDPolicyFactory.func1.1(0x1461b10, 0xc000370280, 0xc0014d8b00, 0x10, 0x114f920, 0x73ee01, 0xc000336580)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-storage-blob-go@v0.13.1-0.20210823171415-e7932f52ad61/azblob/zc_policy_unique_request_id.go:22 +0xd4
> github.com/Azure/azure-pipeline-go/pipeline.PolicyFunc.Do(0xc0009cdf80, 0x1461b10, 0xc000370280, 0xc0014d8b00, 0xc000336620, 0x36, 0xc0009a66c0, 0xc00139f1b0)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-pipeline-go@v0.2.3/pipeline/core.go:43 +0x4b
> github.com/Azure/azure-storage-blob-go/azblob.NewTelemetryPolicyFactory.func1.1(0x1461b10, 0xc000370280, 0xc0014d8b00, 0x1, 0x0, 0x1, 0xc0005c8500)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-storage-blob-go@v0.13.1-0.20210823171415-e7932f52ad61/azblob/zc_policy_telemetry.go:34 +0x169
> github.com/Azure/azure-pipeline-go/pipeline.PolicyFunc.Do(0xc0009d0db0, 0x1461b10, 0xc000370280, 0xc0014d8b00, 0xc0009d0db0, 0x0, 0xc00139f280, 0x73eebf)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-pipeline-go@v0.2.3/pipeline/core.go:43 +0x4b
> github.com/Azure/azure-pipeline-go/pipeline.(*pipeline).Do(0xc000370180, 0x1461b10, 0xc000370280, 0x1451f00, 0xc0022e0580, 0xc0014d8b00, 0x1f, 0xc000001527, 0x4c, 0x0)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-pipeline-go@v0.2.3/pipeline/core.go:129 +0x88
> github.com/Azure/azure-storage-blob-go/azblob.blobClient.GetProperties(0xc000001500, 0x5, 0x0, 0x0, 0x0, 0xc000001508, 0x1f, 0xc000001527, 0x4c, 0x0, ...)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-storage-blob-go@v0.13.1-0.20210823171415-e7932f52ad61/azblob/zz_generated_blob.go:1009 +0x405
> github.com/Azure/azure-storage-blob-go/azblob.BlobURL.GetProperties(0xc000001500, 0x5, 0x0, 0x0, 0x0, 0xc000001508, 0x1f, 0xc000001527, 0x4c, 0x0, ...)
> 	/home/vsts/go/pkg/mod/github.com/!azure/azure-storage-blob-go@v0.13.1-0.20210823171415-e7932f52ad61/azblob/url_blob.go:188 +0x17f
> github.com/Azure/azure-storage-azcopy/v10/ste.(*blockBlobUploader).GetDestinationLength(0xc00027ef00, 0x14693f8, 0xc00027ef00, 0x0)
> 	/home/vsts/work/1/s/ste/sender-blockBlobFromLocal.go:168 +0x148
> github.com/Azure/azure-storage-azcopy/v10/ste.epilogueWithCleanupSendToRemote(0x1472030, 0xc0003683f0, 0x14693f8, 0xc00027ef00, 0x1461f38, 0xc00029e300)
> 	/home/vsts/work/1/s/ste/xfer-anyToRemote-file.go:527 +0x4c4
> github.com/Azure/azure-storage-azcopy/v10/ste.anyToRemote_file.func1()
> 	/home/vsts/work/1/s/ste/xfer-anyToRemote-file.go:338 +0x5e
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobPartTransferMgr).runActionAfterLastChunk(...)
> 	/home/vsts/work/1/s/ste/mgr-JobPartTransferMgr.go:551
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobPartTransferMgr).ReportChunkDone(0xc0003683f0, 0xc00035d220, 0x94, 0x0, 0x93b, 0xc0002a1078, 0xc0002a107c, 0x13)
> 	/home/vsts/work/1/s/ste/mgr-JobPartTransferMgr.go:538 +0x116
> github.com/Azure/azure-storage-azcopy/v10/ste.createChunkFunc.func1(0x10)
> 	/home/vsts/work/1/s/ste/sender.go:181 +0x288
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).chunkProcessor(0xc000372000, 0x10)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:435 +0xdf
> created by github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).poolSizer
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:364 +0x67d
> 
> goroutine 1 [select (no cases)]:
> github.com/Azure/azure-storage-azcopy/v10/common.(*lifecycleMgr).SurrenderControl(0xc0002a4070)
> 	/home/vsts/work/1/s/common/lifecyleMgr.go:330 +0x27
> github.com/Azure/azure-storage-azcopy/v10/cmd.init.2.func2(0xc000359680, 0xc00007d4a0, 0x2, 0x5)
> 	/home/vsts/work/1/s/cmd/copy.go:1802 +0x222
> github.com/spf13/cobra.(*Command).execute(0xc000359680, 0xc00007d450, 0x5, 0x5, 0xc000359680, 0xc00007d450)
> 	/home/vsts/go/pkg/mod/github.com/spf13/cobra@v1.2.1/command.go:860 +0x2c2
> github.com/spf13/cobra.(*Command).ExecuteC(0x1a39e20, 0xf390b83eee421b79, 0x0, 0x1a47c60)
> 	/home/vsts/go/pkg/mod/github.com/spf13/cobra@v1.2.1/command.go:974 +0x375
> github.com/spf13/cobra.(*Command).Execute(...)
> 	/home/vsts/go/pkg/mod/github.com/spf13/cobra@v1.2.1/command.go:902
> github.com/Azure/azure-storage-azcopy/v10/cmd.Execute(0xc00002d5a0, 0x1c, 0xc00002d5a0, 0x1c, 0xc00002b290, 0x22, 0x7fffffff)
> 	/home/vsts/work/1/s/cmd/root.go:165 +0xfa
> main.main()
> 	/home/vsts/work/1/s/main.go:82 +0x397
> 
> goroutine 6 [select]:
> go.opencensus.io/stats/view.(*worker).start(0xc0000b8200)
> 	/home/vsts/go/pkg/mod/go.opencensus.io@v0.23.0/stats/view/worker.go:276 +0xd4
> created by go.opencensus.io/stats/view.init.0
> 	/home/vsts/go/pkg/mod/go.opencensus.io@v0.23.0/stats/view/worker.go:34 +0x72
> 
> goroutine 7 [chan receive]:
> github.com/Azure/azure-storage-azcopy/v10/common.(*lifecycleMgr).processOutputMessage(0xc0002a4070)
> 	/home/vsts/work/1/s/common/lifecyleMgr.go:341 +0x94
> created by github.com/Azure/azure-storage-azcopy/v10/common.glob..func1
> 	/home/vsts/work/1/s/common/lifecyleMgr.go:35 +0x1a7
> 
> goroutine 8 [syscall, locked to thread]:
> syscall.Syscall6(0x7ff81d1441b0, 0x5, 0xe74, 0xc0005b4000, 0x1000, 0xc000073b3c, 0x0, 0x0, 0x0, 0x0, ...)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/syscall_windows.go:343 +0xf2
> syscall.ReadFile(0xe74, 0xc0005b4000, 0x1000, 0x1000, 0xc000073b3c, 0x0, 0x7ffff800000, 0x2)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/syscall/zsyscall_windows.go:1006 +0x105
> syscall.Read(0xe74, 0xc0005b4000, 0x1000, 0x1000, 0x0, 0x0, 0x0)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/syscall/syscall_windows.go:369 +0x6f
> internal/poll.(*FD).Read(0xc0000b4000, 0xc0005b4000, 0x1000, 0x1000, 0x0, 0x0, 0x0)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/internal/poll/fd_windows.go:427 +0x225
> os.(*File).read(...)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/os/file_posix.go:31
> os.(*File).Read(0xc000006018, 0xc0005b4000, 0x1000, 0x1000, 0x0, 0x144ece0, 0xc00006c070)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/os/file.go:117 +0x85
> bufio.(*Reader).fill(0xc000073f70)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/bufio/bufio.go:101 +0x10d
> bufio.(*Reader).ReadSlice(0xc000073f70, 0xc00006c00a, 0xc00006c600, 0x0, 0x1000, 0x144ece0, 0xc00006c070)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/bufio/bufio.go:360 +0x45
> bufio.(*Reader).collectFragments(0xc000073f70, 0xc0005b400a, 0x0, 0x0, 0x0, 0xc0005b4000, 0x0, 0x1000, 0x0, 0x144ece0, ...)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/bufio/bufio.go:435 +0x85
> bufio.(*Reader).ReadString(0xc000073f70, 0x29f39020a, 0x1a46e80, 0x0, 0x144ece0, 0xc00006c070)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/bufio/bufio.go:483 +0x53
> github.com/Azure/azure-storage-azcopy/v10/common.(*lifecycleMgr).watchInputs(0xc0002a4070)
> 	/home/vsts/work/1/s/common/lifecyleMgr.go:112 +0x185
> created by github.com/Azure/azure-storage-azcopy/v10/common.glob..func1
> 	/home/vsts/work/1/s/common/lifecyleMgr.go:38 +0x1c9
> 
> goroutine 9 [sleep]:
> time.Sleep(0x4a817c800)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> main.configureGC.func1()
> 	/home/vsts/work/1/s/main.go:91 +0x37
> created by main.configureGC
> 	/home/vsts/work/1/s/main.go:90 +0x3c
> 
> goroutine 11 [select]:
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).slicePoolPruneLoop(0xc000372000)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:755 +0xfb
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:210 +0x765
> 
> goroutine 12 [chan receive]:
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).scheduleJobParts(0xc000372000)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:271 +0x94
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:214 +0x78a
> 
> goroutine 13 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x0)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 14 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x1)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 15 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x2)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 16 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x3)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 34 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x4)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 35 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x5)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 36 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x6)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 37 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x7)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 38 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x8)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 39 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x9)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 40 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0xa)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 41 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0xb)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 42 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0xc)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 43 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0xd)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 44 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0xe)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 45 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0xf)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 46 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x10)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 47 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x11)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 48 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x12)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 49 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x13)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 50 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x14)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 51 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x15)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 52 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x16)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 53 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x17)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 54 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x18)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 55 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x19)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 56 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x1a)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 57 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x1b)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 58 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x1c)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 59 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x1d)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 60 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x1e)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 61 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x1f)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 62 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x20)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 63 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x21)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 64 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x22)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 65 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x23)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 66 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x24)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 67 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x25)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 68 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x26)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 69 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x27)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 70 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x28)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 71 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x29)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 72 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x2a)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 73 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x2b)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 74 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x2c)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 75 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x2d)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 76 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x2e)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 77 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x2f)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 78 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x30)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 79 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x31)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 80 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x32)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 81 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x33)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 82 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x34)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 83 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x35)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 84 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x36)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 85 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x37)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 86 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x38)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 87 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x39)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 88 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x3a)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 89 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x3b)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 90 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x3c)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 91 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x3d)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 92 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x3e)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> goroutine 93 [sleep]:
> time.Sleep(0x989680)
> 	/opt/hostedtoolcache/go/1.16.0/x64/src/runtime/time.go:193 +0xe5
> github.com/Azure/azure-storage-azcopy/v10/ste.(*jobsAdmin).transferProcessor(0xc000372000, 0x3f)
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:481 +0xf6
> created by github.com/Azure/azure-storage-azcopy/v10/ste.initJobsAdmin
> 	/home/vsts/work/1/s/ste/JobsAdmin.go:221 +0x7bd
> 
> ```
> 
> Help :)


Fixes #3031.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

(File list not available)

---

## 🔧 Code Patches (Full Diffs)

Task: fix. Files: src/0, tests/0, docs/0, config/0. Scope: 0 files, +0/-0 lines.

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description claims to fix an issue but zero files were changed, making this a phantom PR with no actual code modifications.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description references fixing issue #3031 yet no code changes exist, indicating a placeholder PR without implementation.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** Both annotators agree the PR claims to address a bug fix but contains zero code changes, representing a phantom PR scenario.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [ ] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [x] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

The PR description states it will fix issue #3031 and includes a detailed error report, but the code statistics show 0 files changed with 0 lines added or removed, indicating no actual code modifications were made.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
