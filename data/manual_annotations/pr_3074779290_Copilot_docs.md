# PR Annotation: 3074779290

## 📊 PR Metadata

- **PR ID:** 3074779290
- **PR Number:** #115736
- **Agent:** GitHub Copilot
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/dotnet/runtime/pull/115736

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
[Failed] Port System.Text documentation for .NET 8.0 APIs
```

## 📄 PR Description (Body)

```
Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress.

Original issue description:

> Below is the list of APIs that still show up as undocumented in dotnet-api-docs and were introduced in .NET 8.0.

> 

> Full porting instructions can be found in the [main issue](https://github.com/dotnet/runtime/issues/88561).

> 

> This task needs to be finished before the RC2 snap (September 18th).

> 

> | Summary  | Parameters | TypeParameters | ReturnValue | API                                                                                                                                                                                                                                                                                     |

> |----------|------------|----------------|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

> | Missing  | NA         | NA             | NA          | [T:System.Text.Ascii](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                                                                                    |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.Equals(System.ReadOnlySpan{System.Byte},System.ReadOnlySpan{System.Byte})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                          |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.Equals(System.ReadOnlySpan{System.Char},System.ReadOnlySpan{System.Char})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                          |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.Equals(System.ReadOnlySpan{System.Byte},System.ReadOnlySpan{System.Char})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                          |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.Equals(System.ReadOnlySpan{System.Char},System.ReadOnlySpan{System.Byte})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                          |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.EqualsIgnoreCase(System.ReadOnlySpan{System.Char},System.ReadOnlySpan{System.Char})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.EqualsIgnoreCase(System.ReadOnlySpan{System.Byte},System.ReadOnlySpan{System.Byte})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.EqualsIgnoreCase(System.ReadOnlySpan{System.Byte},System.ReadOnlySpan{System.Char})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.EqualsIgnoreCase(System.ReadOnlySpan{System.Char},System.ReadOnlySpan{System.Byte})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.FromUtf16(System.ReadOnlySpan{System.Char},System.Span{System.Byte},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                 |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.IsValid(System.Byte)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                                                               |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.IsValid(System.Char)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                                                               |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.IsValid(System.ReadOnlySpan{System.Byte})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                                          |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.IsValid(System.ReadOnlySpan{System.Char})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                                          |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.ToLower(System.ReadOnlySpan{System.Char},System.Span{System.Char},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                   |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.ToLower(System.ReadOnlySpan{System.Char},System.Span{System.Byte},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                   |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.ToLower(System.ReadOnlySpan{System.Byte},System.Span{System.Byte},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                   |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.ToLower(System.ReadOnlySpan{System.Byte},System.Span{System.Char},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                   |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.ToLowerInPlace(System.Span{System.Byte},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                             |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.ToLowerInPlace(System.Span{System.Char},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                             |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.ToUpper(System.ReadOnlySpan{System.Char},System.Span{System.Char},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                   |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.ToUpper(System.ReadOnlySpan{System.Char},System.Span{System.Byte},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                   |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.ToUpper(System.ReadOnlySpan{System.Byte},System.Span{System.Byte},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                   |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.ToUpper(System.ReadOnlySpan{System.Byte},System.Span{System.Char},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                   |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.ToUpperInPlace(System.Span{System.Byte},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                             |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.ToUpperInPlace(System.Span{System.Char},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                             |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.ToUtf16(System.ReadOnlySpan{System.Byte},System.Span{System.Char},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                   |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.Trim(System.ReadOnlySpan{System.Byte})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                                             |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.Trim(System.ReadOnlySpan{System.Char})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                                             |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.TrimEnd(System.ReadOnlySpan{System.Byte})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                                          |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.TrimEnd(System.ReadOnlySpan{System.Char})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                                          |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.TrimStart(System.ReadOnlySpan{System.Byte})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                                        |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Ascii.TrimStart(System.ReadOnlySpan{System.Char})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Ascii.xml)                                                                                                                                        |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.ASCIIEncoding.TryGetBytes(System.ReadOnlySpan{System.Char},System.Span{System.Byte},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/ASCIIEncoding.xml)                                                                               |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.ASCIIEncoding.TryGetChars(System.ReadOnlySpan{System.Byte},System.Span{System.Char},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/ASCIIEncoding.xml)                                                                               |

> | Missing  | NA         | NA             | NA          | [T:System.Text.CompositeFormat](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/CompositeFormat.xml)                                                                                                                                                                |

> | Missing  | NA         | NA             | NA          | [P:System.Text.CompositeFormat.Format](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/CompositeFormat.xml)                                                                                                                                                         |

> | Missing  | NA         | NA             | NA          | [P:System.Text.CompositeFormat.MinimumArgumentCount](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/CompositeFormat.xml)                                                                                                                                           |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.CompositeFormat.Parse(System.String)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/CompositeFormat.xml)                                                                                                                                           |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Encoding.TryGetBytes(System.ReadOnlySpan{System.Char},System.Span{System.Byte},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Encoding.xml)                                                                                         |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Encoding.TryGetChars(System.ReadOnlySpan{System.Byte},System.Span{System.Char},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Encoding.xml)                                                                                         |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Rune.System#IUtf8SpanFormattable#TryFormat(System.Span{System.Byte},System.Int32@,System.ReadOnlySpan{System.Char},System.IFormatProvider)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/Rune.xml)                                                |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.StringBuilder.AppendFormat(System.IFormatProvider,System.Text.CompositeFormat,System.ReadOnlySpan{System.Object})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/StringBuilder.xml)                                                                |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.StringBuilder.AppendFormat(System.IFormatProvider,System.Text.CompositeFormat,System.Object[])](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/StringBuilder.xml)                                                                                   |

> | Missing  | Missing    | Missing        | Missing     | [M:System.Text.StringBuilder.AppendFormat3(System.IFormatProvider,System.Text.CompositeFormat,0,1,2)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/StringBuilder.xml)                                                                                            |

> | Missing  | Missing    | Missing        | Missing     | [M:System.Text.StringBuilder.AppendFormat2(System.IFormatProvider,System.Text.CompositeFormat,0,1)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/StringBuilder.xml)                                                                                              |

> | Missing  | Missing    | Missing        | Missing     | [M:System.Text.StringBuilder.AppendFormat1(System.IFormatProvider,System.Text.CompositeFormat,0)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/StringBuilder.xml)                                                                                                |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.UTF8Encoding.TryGetBytes(System.ReadOnlySpan{System.Char},System.Span{System.Byte},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/UTF8Encoding.xml)                                                                                 |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.UTF8Encoding.TryGetChars(System.ReadOnlySpan{System.Byte},System.Span{System.Char},System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text/UTF8Encoding.xml)                                                                                 |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Unicode.Utf8.TryWrite(System.Span{System.Byte},System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler@,System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8.xml)                                                         |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Unicode.Utf8.TryWrite(System.Span{System.Byte},System.IFormatProvider,System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler@,System.Int32@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8.xml)                                  |

> | Missing  | Missing    | NA             | NA          | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.#ctor(System.Int32,System.Int32,System.Span{System.Byte},System.IFormatProvider,System.Boolean@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml) |

> | Missing  | Missing    | NA             | NA          | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.#ctor(System.Int32,System.Int32,System.Span{System.Byte},System.Boolean@)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                        |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.AppendFormatted(System.ReadOnlySpan{System.Char})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                                                |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.AppendFormatted(System.String)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                                                                   |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.AppendFormatted(System.Object,System.Int32,System.String)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                                        |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.AppendFormatted(System.ReadOnlySpan{System.Byte},System.Int32,System.String)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                     |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.AppendFormatted(System.ReadOnlySpan{System.Char},System.Int32,System.String)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                     |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.AppendFormatted(System.String,System.Int32,System.String)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                                        |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.AppendFormatted(System.ReadOnlySpan{System.Byte})](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                                                |

> | Missing  | Missing    | Missing        | Missing     | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.AppendFormatted1(0)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                                                                              |

> | Missing  | Missing    | Missing        | Missing     | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.AppendFormatted1(0,System.Int32)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                                                                 |

> | Missing  | Missing    | Missing        | Missing     | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.AppendFormatted1(0,System.String)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                                                                |

> | Missing  | Missing    | Missing        | Missing     | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.AppendFormatted1(0,System.Int32,System.String)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                                                   |

> | Missing  | Missing    | NA             | Missing     | [M:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler.AppendLiteral(System.String)](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                                                                     |

> | Missing  | NA         | NA             | NA          | [T:System.Text.Unicode.Utf8.TryWriteInterpolatedStringHandler](https://github.com/dotnet/dotnet-api-docs/blob/main/xml/System.Text.Unicode/Utf8+TryWriteInterpolatedStringHandler.xml)                                                                                                  |


Fixes #88576.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

(File list not available)

---

## 🔧 Code Patches (Full Diffs)

Task: docs. Files: src/0, tests/0, docs/0, config/0. Scope: 0 files, +0/-0 lines.

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description starts with placeholder text and includes original issue details, but no documentation changes were made.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR marked as "[Failed]" with placeholder description and original issue content, yet zero documentation files were changed.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** Both annotators agree this is a placeholder description for documentation work that wasn't completed, with no actual documentation changes present.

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

The PR description uses boilerplate placeholder text stating "I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress", and includes the original issue description with a list of APIs needing documentation, but no documentation files were changed (zero files changed). The title also indicates "[Failed]" status.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
