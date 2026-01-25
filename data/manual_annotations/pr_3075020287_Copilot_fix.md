# PR Annotation: 3075020287

## 📊 PR Metadata

- **PR ID:** 3075020287
- **PR Number:** #851
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/licensee/licensee/pull/851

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
[Failed] Multiple licensed project
```

## 📄 PR Description (Body)

```
Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress.

Original issue description:

> ### Describe the bug
> 
> When a LICENSE contains multiple licenses for different aspects of a project, the program should detect the first license as the primary license. However, what appears to happen is very different. The following license is for `tor`, which is licensed as a 3-clause BSD license. However, there are parts of the code that are re-used from other places, which have other licenses, and are indicated below the 3-clause BSD license. 
> 
> This license is detected as CC-BY-SA-4.0 as a result:
> 
> ```
>                     This file contains the license for Tor,
>         a free software project to provide anonymity on the Internet.
> 
>         It also lists the licenses for other components used by Tor.
> 
>        For more information about Tor, see https://www.torproject.org/.
> 
>              If you got this file as a part of a larger bundle,
>         there may be other license terms that you should be aware of.
> 
> ===============================================================================
> Tor is distributed under the "3-clause BSD" license, a commonly used
> software license that means Tor is both free software and open source:
> 
> Copyright (c) 2001-2004, Roger Dingledine
> Copyright (c) 2004-2006, Roger Dingledine, Nick Mathewson
> Copyright (c) 2007-2019, The Tor Project, Inc.
> 
> Redistribution and use in source and binary forms, with or without
> modification, are permitted provided that the following conditions are
> met:
> 
>     * Redistributions of source code must retain the above copyright
> notice, this list of conditions and the following disclaimer.
> 
>     * Redistributions in binary form must reproduce the above
> copyright notice, this list of conditions and the following disclaimer
> in the documentation and/or other materials provided with the
> distribution.
> 
>     * Neither the names of the copyright owners nor the names of its
> contributors may be used to endorse or promote products derived from
> this software without specific prior written permission.
> 
> THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
> "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
> LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
> A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
> OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
> SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
> LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
> DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
> THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
> (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
> OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
> ===============================================================================
> src/ext/strlcat.c and src/ext/strlcpy.c by Todd C. Miller are licensed
> under the following license:
> 
>  * Copyright (c) 1998 Todd C. Miller <Todd.Miller@courtesan.com>
>  * All rights reserved.
>  *
>  * Redistribution and use in source and binary forms, with or without
>  * modification, are permitted provided that the following conditions
>  * are met:
>  * 1. Redistributions of source code must retain the above copyright
>  *    notice, this list of conditions and the following disclaimer.
>  * 2. Redistributions in binary form must reproduce the above copyright
>  *    notice, this list of conditions and the following disclaimer in the
>  *    documentation and/or other materials provided with the distribution.
>  * 3. The name of the author may not be used to endorse or promote products
>  *    derived from this software without specific prior written permission.
>  *
>  * THIS SOFTWARE IS PROVIDED ``AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES,
>  * INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY
>  * AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED.  IN NO EVENT SHALL
>  * THE AUTHOR BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL,
>  * EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO,
>  * PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS;
>  * OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY,
>  * WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR
>  * OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF
>  * ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
> ===============================================================================
> src/ext/tor_queue.h is licensed under the following license:
> 
>  * Copyright (c) 1991, 1993
>  *      The Regents of the University of California.  All rights reserved.
>  *
>  * Redistribution and use in source and binary forms, with or without
>  * modification, are permitted provided that the following conditions
>  * are met:
>  * 1. Redistributions of source code must retain the above copyright
>  *    notice, this list of conditions and the following disclaimer.
>  * 2. Redistributions in binary form must reproduce the above copyright
>  *    notice, this list of conditions and the following disclaimer in the
>  *    documentation and/or other materials provided with the distribution.
>  * 3. Neither the name of the University nor the names of its contributors
>  *    may be used to endorse or promote products derived from this software
>  *    without specific prior written permission.
>  *
>  * THIS SOFTWARE IS PROVIDED BY THE REGENTS AND CONTRIBUTORS ``AS IS'' AND
>  * ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
>  * IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
>  * ARE DISCLAIMED.  IN NO EVENT SHALL THE REGENTS OR CONTRIBUTORS BE LIABLE
>  * FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
>  * DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS
>  * OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION)
>  * HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
>  * LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY
>  * OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF
>  * SUCH DAMAGE.
> 
> ===============================================================================
> src/ext/csiphash.c is licensed under the following license:
> 
>  Copyright (c) 2013  Marek Majkowski <marek@popcount.org>
> 
>  Permission is hereby granted, free of charge, to any person obtaining a copy
>  of this software and associated documentation files (the "Software"), to deal
>  in the Software without restriction, including without limitation the rights
>  to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
>  copies of the Software, and to permit persons to whom the Software is
>  furnished to do so, subject to the following conditions:
> 
>  The above copyright notice and this permission notice shall be included in
>  all copies or substantial portions of the Software.
> 
>  THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
>  IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
>  FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
>  AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
>  LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
>  OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
>  THE SOFTWARE.
> ===============================================================================
> Trunnel is distributed under this license:
> 
> Copyright 2014  The Tor Project, Inc.
> 
> Redistribution and use in source and binary forms, with or without
> modification, are permitted provided that the following conditions are
> met:
> 
>     * Redistributions of source code must retain the above copyright
> notice, this list of conditions and the following disclaimer.
> 
>     * Redistributions in binary form must reproduce the above
> copyright notice, this list of conditions and the following disclaimer
> in the documentation and/or other materials provided with the
> distribution.
> 
>     * Neither the names of the copyright owners nor the names of its
> contributors may be used to endorse or promote products derived from
> this software without specific prior written permission.
> 
> THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
> "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
> LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
> A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
> OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
> SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
> LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
> DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
> THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
> (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
> OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
> 
> ===============================================================================
> getdelim.c is distributed under this license:
> 
>  Copyright (c) 2011 The NetBSD Foundation, Inc.
>  All rights reserved.
> 
>  This code is derived from software contributed to The NetBSD Foundation
>  by Christos Zoulas.
> 
>  Redistribution and use in source and binary forms, with or without
>  modification, are permitted provided that the following conditions
>  are met:
>  1. Redistributions of source code must retain the above copyright
>     notice, this list of conditions and the following disclaimer.
>  2. Redistributions in binary form must reproduce the above copyright
>     notice, this list of conditions and the following disclaimer in the
>     documentation and/or other materials provided with the distribution.
> 
>  THIS SOFTWARE IS PROVIDED BY THE NETBSD FOUNDATION, INC. AND CONTRIBUTORS
>  ``AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED
>  TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR
>  PURPOSE ARE DISCLAIMED.  IN NO EVENT SHALL THE FOUNDATION OR CONTRIBUTORS
>  BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
>  CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
>  SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
>  INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
>  CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
>  ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
>  POSSIBILITY OF SUCH DAMAGE.
> 
> ===============================================================================
> src/config/geoip and src/config/geoip6:
> 
> These files are based on the IPFire Location Database. For more
> information, see https://location.ipfire.org/.
> 
> The data is distributed under a creative commons "BY-SA 4.0" license.
> 
> Find the full license terms at:
>      https://creativecommons.org/licenses/by-sa/4.0/
> 
> ===============================================================================
> m4/pc_from_ucontext.m4 is available under the following license.  Note that
> it is *not* built into the Tor software.
> 
> Copyright (c) 2005, Google Inc.
> All rights reserved.
> 
> Redistribution and use in source and binary forms, with or without
> modification, are permitted provided that the following conditions are
> met:
> 
>     * Redistributions of source code must retain the above copyright
> notice, this list of conditions and the following disclaimer.
>     * Redistributions in binary form must reproduce the above
> copyright notice, this list of conditions and the following disclaimer
> in the documentation and/or other materials provided with the
> distribution.
>     * Neither the name of Google Inc. nor the names of its
> contributors may be used to endorse or promote products derived from
> this software without specific prior written permission.
> 
> THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
> "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
> LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
> A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
> OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
> SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
> LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
> DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
> THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
> (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
> OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
> 
> ===============================================================================
> m4/pkg.m4 is available under the following license.  Note that
> it is *not* built into the Tor software.
> 
> pkg.m4 - Macros to locate and utilise pkg-config.            -*- Autoconf -*-
> serial 1 (pkg-config-0.24)
> 
> Copyright © 2004 Scott James Remnant <scott@netsplit.com>.
> 
> This program is free software; you can redistribute it and/or modify
> it under the terms of the GNU General Public License as published by
> the Free Software Foundation; either version 2 of the License, or
> (at your option) any later version.
> 
> This program is distributed in the hope that it will be useful, but
> WITHOUT ANY WARRANTY; without even the implied warranty of
> MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
> General Public License for more details.
> 
> You should have received a copy of the GNU General Public License
> along with this program; if not, write to the Free Software
> Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.
> 
> As a special exception to the GNU General Public License, if you
> distribute this file as part of a program that contains a
> configuration script generated by Autoconf, you may include it under
> the same distribution terms that you use for the rest of that program.
> ===============================================================================
> src/ext/readpassphrase.[ch] are distributed under this license:
> 
>   Copyright (c) 2000-2002, 2007 Todd C. Miller <Todd.Miller@courtesan.com>
> 
>   Permission to use, copy, modify, and distribute this software for any
>   purpose with or without fee is hereby granted, provided that the above
>   copyright notice and this permission notice appear in all copies.
> 
>   THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
>   WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
>   MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
>   ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
>   WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
>   ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
>   OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.
> 
>   Sponsored in part by the Defense Advanced Research Projects
>   Agency (DARPA) and Air Force Research Laboratory, Air Force
>   Materiel Command, USAF, under agreement number F39502-99-1-0512.
> 
> ===============================================================================
> src/ext/mulodi4.c is distributed under this license:
> 
>      =========================================================================
>      compiler_rt License
>      =========================================================================
> 
>      The compiler_rt library is dual licensed under both the
>      University of Illinois "BSD-Like" license and the MIT license.
>      As a user of this code you may choose to use it under either
>      license.  As a contributor, you agree to allow your code to be
>      used under both.
> 
>      Full text of the relevant licenses is included below.
> 
>      =========================================================================
> 
>      University of Illinois/NCSA
>      Open Source License
> 
>      Copyright (c) 2009-2016 by the contributors listed in CREDITS.TXT
> 
>      All rights reserved.
> 
>      Developed by:
> 
>          LLVM Team
> 
>          University of Illinois at Urbana-Champaign
> 
>          http://llvm.org
> 
>      Permission is hereby granted, free of charge, to any person
>      obtaining a copy of this software and associated documentation
>      files (the "Software"), to deal with the Software without
>      restriction, including without limitation the rights to use,
>      copy, modify, merge, publish, distribute, sublicense, and/or sell
>      copies of the Software, and to permit persons to whom the
>      Software is furnished to do so, subject to the following
>      conditions:
> 
>          * Redistributions of source code must retain the above
>            copyright notice, this list of conditions and the following
>            disclaimers.
> 
>          * Redistributions in binary form must reproduce the above
>            copyright notice, this list of conditions and the following
>            disclaimers in the documentation and/or other materials
>            provided with the distribution.
> 
>          * Neither the names of the LLVM Team, University of Illinois
>            at Urbana-Champaign, nor the names of its contributors may
>            be used to endorse or promote products derived from this
>            Software without specific prior written permission.
> 
>      THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
>      EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES
>      OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
>      NONINFRINGEMENT.  IN NO EVENT SHALL THE CONTRIBUTORS OR COPYRIGHT
>      HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
>      WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
>      FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
>      OTHER DEALINGS WITH THE SOFTWARE.
> 
>      =========================================================================
> 
>      Copyright (c) 2009-2015 by the contributors listed in CREDITS.TXT
> 
>      Permission is hereby granted, free of charge, to any person
>      obtaining a copy of this software and associated documentation
>      files (the "Software"), to deal in the Software without
>      restriction, including without limitation the rights to use,
>      copy, modify, merge, publish, distribute, sublicense, and/or sell
>      copies of the Software, and to permit persons to whom the
>      Software is furnished to do so, subject to the following
>      conditions:
> 
>      The above copyright notice and this permission notice shall be
>      included in all copies or substantial portions of the Software.
> 
>      THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
>      EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES
>      OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
>      NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT
>      HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
>      WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
>      FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
>      OTHER DEALINGS IN THE SOFTWARE.
> 
>      =========================================================================
>      Copyrights and Licenses for Third Party Software Distributed with LLVM:
>      =========================================================================
> 
>      The LLVM software contains code written by third parties.  Such
>      software will have its own individual LICENSE.TXT file in the
>      directory in which it appears.  This file will describe the
>      copyrights, license, and restrictions which apply to that code.
> 
>      The disclaimer of warranty in the University of Illinois Open
>      Source License applies to all code in the LLVM Distribution, and
>      nothing in any of the other licenses gives permission to use the
>      names of the LLVM Team or the University of Illinois to endorse
>      or promote products derived from this Software.
> 
> ===============================================================================
> If you got Tor as a static binary with OpenSSL included, then you should know:
>  "This product includes software developed by the OpenSSL Project
>  for use in the OpenSSL Toolkit (http://www.openssl.org/)"
> ===============================================================================
> ```
> 
> ### Expected behavior
> 
> I would expect that the program would detect the first license, and report that. If I remove the licenses that follow the 3-clause BSD, it is detected as such. A secondary option would be to detect the separators, and stop attempting to match after them.
> 
> ### Additional context
> 
> This is a common format for license descriptions, required by the Debian project.


Fixes #830.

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

**Notes (brief reason):** Description uses placeholder text stating work will begin, but no bug fix changes were implemented.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR marked as "[Failed]" with boilerplate placeholder text and original issue description, yet zero files were changed to fix the bug.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** Both annotators agree the description is a placeholder that doesn't describe any actual changes, with no bug fix work completed.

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

The description uses boilerplate placeholder text stating "I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress", includes the original issue description about license detection bugs, but no bug fix changes were made (zero files changed).

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
