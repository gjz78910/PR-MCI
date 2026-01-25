# PR Annotation: 3113594144

## 📊 PR Metadata

- **PR ID:** 3113594144
- **PR Number:** #1193
- **Agent:** OpenAI Codex
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/OpenHFT/Chronicle-Wire/pull/1193

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 2
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +128 / -130 (total churn: 258)
- **File types:** .java:2

---

## 📝 PR Title

```
Codex/improve javadoc for yamltokeniser class
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

src/main/java/net/openhft/chronicle/wire/YamlWire.java|src/main/java/net/openhft/chronicle/wire/YamlTokeniser.java

---

## 🔧 Code Patches (Full Diffs)

@@ -2487,3 +2487,4 @@ public void rollbackIfNotComplete() {
         writeContext.rollbackIfNotComplete();
     }
 }
+
---FILE---
@@ -30,18 +30,22 @@
 import java.util.Set;
 
 /**
- * A tokenizer for YAML documents. The YamlTokeniser class is responsible for
- * converting a raw YAML input into individual tokens, each representing
- * a distinct construct or symbol in YAML. This class is integral to
- * processes such as parsing or tokenization of YAML documents.
+ * Tokeniser for YAML documents.
+ * Converts a raw YAML stream into a sequence of {@link YamlToken tokens},
+ * each representing a distinct construct or symbol.
+ * It is used internally by {@link YamlWire} to drive the parsing process.
  */
 @SuppressWarnings({"this-escape","deprecation"})
 public class YamlTokeniser {
 
-    /** Represents an undefined or invalid indentation. */
+    /**
+     * Represents an undefined or invalid indentation.
+     */
     static final int NO_INDENT = -1;
 
-    /** Set of YAML tokens that don't contain any associated text content. */
+    /**
+     * Set of YAML tokens that contain no textual content.
+     */
     static final Set<YamlToken> NO_TEXT = EnumSet.of(
             YamlToken.SEQUENCE_START,
             YamlToken.SEQUENCE_ENTRY,
@@ -51,46 +55,79 @@ public class YamlTokeniser {
             YamlToken.MAPPING_END,
             YamlToken.DIRECTIVES_END);
 
-    /** A pool of StringBuilders to improve efficiency and reduce memory overhead. */
+    /**
+     * A thread-local pool of {@link StringBuilder} instances for efficient
+     * string manipulation during tokenisation.
+     */
     static final ScopedResourcePool<StringBuilder> SBP = StringBuilderPool.createThreadLocal(1);
 
-    /** Stack to manage contextual information during tokenization. */
+    /**
+     * A stack of {@link YTContext} objects describing the current nesting of
+     * YAML structures.
+     */
     protected final List<YTContext> contexts = new ArrayList<>();
 
-    /** The input source containing the raw YAML content. */
+    /**
+     * The {@link BytesIn} providing the raw YAML input stream.
+     */
     private final BytesIn<?> in;
 
-    /** A pool of reusable context objects to manage YAML structures. */
+    /**
+     * Pool of reusable {@link YTContext} instances to reduce allocations.
+     */
     private final List<YTContext> freeContexts = new ArrayList<>();
 
-    /** List of tokens that have been identified but not yet processed. */
+    /**
+     * Tokens that have been pushed back and will be returned before further
+     * parsing the input.
+     */
     private final List<YamlToken> pushed = new ArrayList<>();
 
-    /** Temporary bytes buffer. */
+    /**
+     * Temporary buffer, often used for accumulating literal block content.
+     */
     Bytes<?> temp = null;
 
-    /** Position marker for the start of a line. */
+    /**
+     * Byte offset marking the start of the current line in {@link #in}.
+     */
     long lineStart;
 
-    /** Position marker for the start of a block. */
+    /**
+     * Byte offset for the start of the textual content of the current scalar.
+     */
     long blockStart;
 
-    /** Position marker for the end of a block. */
+    /**
+     * Byte offset for the end of the textual content of the current scalar.
+     */
     long blockEnd;
 
-    /** Current depth of flow structures, like lists or maps. */
+    /**
+     * Tracks the nesting depth of flow style collections ({@code {...}} or
+     * {@code [...]}).
+     */
     int flowDepth = Integer.MAX_VALUE;
 
-    /** Character used to denote quoting in a block. */
+    /**
+     * Quote character if the current scalar was quoted; {@code 0} otherwise.
+     */
     char blockQuote = 0;
 
-    /** Flag to indicate if a sequence entry has been encountered. */
+    /**
+     * Flag used to manage implicit {@link YamlToken#SEQUENCE_ENTRY} tokens
+     * within flow sequences.
+     */
     boolean hasSequenceEntry;
 
-    /** Position marker for the last key in a key-value pair. */
+    /**
+     * Byte offset of the start of the most recently parsed mapping key.
+     */
     long lastKeyPosition = -1;
 
-    /** The last token that was processed. */
+    /**
+     * The most recently returned token.
+     */
     private YamlToken last = YamlToken.STREAM_START;
 
     /**
@@ -113,8 +150,9 @@ public int contextSize() {
     }
 
     /**
-     * Resets the state of the tokenizer. This method prepares the tokenizer
-     * for processing a new input or to restart the tokenization of the current input.
+     * Resets the tokeniser to its initial state, clearing all contexts,
+     * buffers and flags. Prepares it to tokenise a new stream or restart
+     * from the beginning of the current input.
      */
     void reset() {
         contexts.clear();
@@ -133,40 +171,31 @@ void reset() {
     }
 
     /**
-     * Returns the context of the YAML tokenization process.
-     * This method provides the top-level token context based on the tokenization history.
-     *
-     * @return The top context token if contexts are present, otherwise returns STREAM_START.
+     * Returns the token at the top of the context stack or
+     * {@link YamlToken#STREAM_START} if none.
      */
     public YamlToken context() {
         return contexts.isEmpty() ? YamlToken.STREAM_START : topContext().token;
     }
 
     /**
-     * Retrieves the top context from the context stack.
-     * This method provides the most recent tokenization context.
-     *
-     * @return The top YTContext object from the context stack.
+     * Most recent entry on the context stack.
      */
     public YTContext topContext() {
         return contexts.get(contextSize() - 1);
     }
 
     /**
-     * Retrieves the second to top context from the context stack.
-     * This method provides the tokenization context that's just below the topmost one.
-     *
-     * @return The second top YTContext object from the context stack.
+     * Context entry one below the top of the stack.
      */
     public YTContext secondTopContext() {
         return contexts.get(contextSize() - 2);
     }
 
     /**
-     * Gets the current token in the tokenization process.
-     * If the last token was the start of the stream, this method fetches the next token.
-     *
-     * @return The current YamlToken object representing the tokenization status.
+     * Returns the last token produced by {@link #next(int)}. If the parser
+     * is at the start of the stream, calling this method will parse and return
+     * the first real token.
      */
     public YamlToken current() {
         if (last == YamlToken.STREAM_START)
@@ -175,21 +204,19 @@ public YamlToken current() {
     }
 
     /**
-     * Fetches the next token based on the current context's indentation.
-     *
-     * @return The next YamlToken object in line based on the current indentation context.
+     * Convenience wrapper for {@link #next(int)} using the current context
+     * indentation.
      */
     public YamlToken next() {
         return next(contextIndent());
     }
 
     /**
-     * Retrieves the next YAML token considering the minimum indentation provided.
-     * This method drives the core tokenization process, fetching tokens based on
-     * the minimum indentation and updating the last token processed.
-     *
-     * @param minIndent The minimum indentation to consider while tokenizing.
-     * @return The next YamlToken object based on the specified indentation.
+     * Core tokenisation method. It first checks the {@link #pushed} stack and,
+     * if empty, parses the next token from the input stream via
+     * {@link #next0(int)}. The {@code minIndent} parameter is used to detect
+     * de-indentation and close block contexts. Updates {@link #last} with the
+     * produced token.
      */
     @NotNull
     public YamlToken next(int minIndent) {
@@ -202,13 +229,12 @@ public YamlToken next(int minIndent) {
     }
 
     /**
-     * Core method to tokenize the YAML content based on the given minimum indentation.
-     * The method processes the current position in the input stream and returns the
-     * next tokenized YAML construct. It utilizes the current context and the indentation
-     * level to identify and process different YAML constructs.
-     *
-     * @param minIndent The minimum indentation level to consider while tokenizing.
-     * @return The next {@link YamlToken} in the tokenization sequence.
+     * Internal tokenisation logic. Consumes leading whitespace and then
+     * examines the next character to determine the {@link YamlToken}. Handles
+     * comments, quoted strings, directives, tags, anchors, aliases, literal
+     * blocks, flow collections and plain scalars. The {@code minIndent}
+     * parameter controls when block contexts are closed due to
+     * de-indentation.
      */
     YamlToken next0(int minIndent) {
         // Consuming any whitespace present at the start of a line
@@ -402,11 +428,8 @@ YamlToken next0(int minIndent) {
     }
 
     /**
-     * Determine if the current context would change given the indentation levels.
-     *
-     * @param minIndent The minimum indentation to consider.
-     * @param indent The current indentation level.
-     * @return True if context would change, false otherwise.
+     * Checks whether parsing at the supplied {@code indent} would require the
+     * context stack to pop given the caller's {@code minIndent}.
      */
     private boolean wouldChangeContext(int minIndent, int indent) {
         if (isInFlow())
@@ -415,24 +438,17 @@ private boolean wouldChangeContext(int minIndent, int indent) {
     }
 
     /**
-     * Helper method to handle scenarios where the character shouldn't be tokenized.
-     * This method ensures the last read character is reverted back and a NONE token is returned.
-     *
-     * @return The {@link YamlToken#NONE} token.
+     * Helper used when a peeked character should not be consumed.
+     * Unreads the character and returns {@link YamlToken#NONE}.
      */
     private YamlToken dontRead() {
         unreadLast();
         return YamlToken.NONE;
     }
 
     /**
-     * Pop from the context stack until a specified start token is encountered.
-     * This method is useful for flow constructs where we need to determine the
-     * boundaries (like a list or map).
-     *
-     * @param start The token to identify the start of the flow construct.
-     * @param end The character representing the end of the flow construct.
-     * @return The appropriate {@link YamlToken} after popping the context.
+     * Pops contexts until the given start token is reached when closing a flow
+     * collection.
      */
     private YamlToken flowPop(YamlToken start, char end) {
         int pos = pushed.size();
@@ -447,11 +463,7 @@ private YamlToken flowPop(YamlToken start, char end) {
     }
 
     /**
-     * Handles YAML flow constructs such as sequences and maps.
-     * This method manages the context and the stack of tokens accordingly.
-     *
-     * @param token The {@link YamlToken} to be processed.
-     * @return The next token in the sequence.
+     * Handles opening of flow collections and manages the context stack.
      */
     private YamlToken flow(YamlToken token) {
         pushed.add(token);
@@ -514,13 +526,11 @@ private void readLiteral() {
     }
 
     /**
-     * Reads and processes a literal scalar block from the YAML input.
-     * In YAML, literal scalars are indicated by the pipe character '|'.
-     * This method will capture content preserving formatting and any newlines
-     * present, depending on the withNewLines flag.
-     *
-     * @param withNewLines A flag indicating if newlines should be preserved (true)
-     * or converted to spaces (false) during the read process.
+     * Parses a YAML literal block scalar. When {@code withNewLines} is
+     * {@code true} (for the {@code |} style) newlines are kept; when
+     * {@code false} (for {@code >}) they are folded into spaces except for
+     * blank lines. Accumulates the content into {@link #temp} until a line with
+     * less indentation is encountered.
      */
     private void readLiteral(boolean withNewLines) {
         readNewline(); // read to the end of the line.
@@ -603,13 +613,9 @@ private void readNewline() {
     }
 
     /**
-     * Handles and determines the indentation level and relevant token type based on context.
-     *
-     * @param indented The token for the start of indentation context.
-     * @param key The key token type.
-     * @param push The token type to be pushed to the stack.
-     * @param indent The current indentation level.
-     * @return The next token after processing the current input.
+     * Manages indentation changes. De-indentation may pop existing contexts and
+     * emit their end tokens, whilst increasing indentation pushes a new context
+     * and its start token onto {@link #pushed}.
      */
     private YamlToken indent(
             YamlToken indented,
@@ -644,10 +650,9 @@ private YamlToken indent(
     }
 
     /**
-     * Reads plain scalar text from the YAML input, handling mappings and sequences.
-     *
-     * @param indent2 The current indentation level.
-     * @return The token after processing the text.
+     * Reads a plain scalar (unquoted text). Uses {@link #readWords()} to update
+     * {@link #blockStart} and {@link #blockEnd}. If the scalar is followed by a
+     * colon it is treated as a {@link YamlToken#MAPPING_KEY}.
      */
     private YamlToken readText(int indent2) {
         long pos = in.readPosition(); // Store the current position of input.
@@ -668,10 +673,8 @@ private YamlToken readText(int indent2) {
     }
 
     /**
-     * Handles the sequence logic within the YAML structure.
-     *
-     * @param token The current token being processed.
-     * @return A {@link YamlToken} after processing the sequence logic.
+     * Helper to manage {@link YamlToken#SEQUENCE_ENTRY} tokens inside flow
+     * sequences.
      */
     private YamlToken seq(YamlToken token) {
         // If a sequence entry has not been processed yet and the current context is a sequence start, and it's in flow
@@ -810,7 +813,8 @@ private void readWords() {
     }
 
     /**
-     * Removes the top context from the context stack, and frees up the context.
+     * Pops the top context and adds it to {@link #freeContexts}. Emits the
+     * context's end token if present.
      */
     private void contextPop() {
         YTContext context0 = contexts.remove(contextSize() - 1); // Remove the top context.
@@ -828,9 +832,7 @@ private void contextPop() {
     }
 
     /**
-     * Reverts to a specified context level.
-     *
-     * @param contextSize The desired context level.
+     * Drops contexts until the stack reaches the supplied {@code contextSize}.
      */
     void revertToContext(int contextSize) {
         pushed.clear(); // Clear the pushed tokens.
@@ -844,10 +846,9 @@ void revertToContext(int contextSize) {
     }
 
     /**
-     * Pushes a new context to the context stack.
-     *
-     * @param context The YAML token representing the context.
-     * @param indent  The indentation level for this context.
+     * Pushes a new parsing context. Inserts an implicit
+     * {@link YamlToken#DIRECTIVES_END} if starting from
+     * {@link YamlToken#STREAM_START}.
      */
     private void contextPush(YamlToken context, int indent) {
         // If we're at the start of a stream and the context isn't the end of directives,
@@ -862,8 +863,9 @@ private void contextPush(YamlToken context, int indent) {
     }
 
     /**
-     * Reads a value enclosed in double quotes from the input stream.
-     * Supports escape sequences.
+     * Parses text between double quotes. Sets {@link #blockStart},
+     * {@link #blockEnd} and {@link #blockQuote} but leaves unescaping to
+     * {@link #text()}.
      */
     private void readDoublyQuoted() {
         blockQuote = '"';
@@ -885,8 +887,8 @@ private void readDoublyQuoted() {
     }
 
     /**
-     * Reads a value enclosed in single quotes from the input stream.
-     * Supports consecutive single quotes as escape for a single quote.
+     * Parses text between single quotes. Consecutive quotes represent an
+     * escaped quote. Unescaping is performed in {@link #text()}.
      */
     private void readSinglyQuoted() {
         blockQuote = '\'';
@@ -912,9 +914,8 @@ private void readSinglyQuoted() {
     }
 
     /**
-     * Checks if the current position in the stream marks the end of a field (denoted by a colon).
-     *
-     * @return true if the current position is a field end, false otherwise.
+     * Tests whether the characters after the current plain scalar form a
+     * key-value separator ({@code :}).
      */
     private boolean isFieldEnd() {
         consumeSpaces(); // Consume any spaces or tabs.
@@ -1016,10 +1017,8 @@ public long blockEnd() {
     }
 
     /**
-     * Pushes a new context onto the stack, or reuses one from the freeContexts list.
-     *
-     * @param token  The YAML token for the context.
-     * @param indent The indentation level for the context.
+     * Obtains a context from {@link #freeContexts} or creates one and pushes it
+     * onto the stack.
      */
     private void pushContext0(YamlToken token, int indent) {
         YTContext context = freeContexts.isEmpty() ? new YTContext() : freeContexts.remove(freeContexts.size() - 1);
@@ -1046,9 +1045,11 @@ public char blockQuote() {
     }
 
     /**
-     * Used primarily for testing purposes to extract the current block's text.
-     *
-     * @return the text of the current block or an empty string if no text.
+     * Returns the textual content of the last scalar token. If the token came
+     * from a literal block the data is taken from {@link #temp}; otherwise the
+     * region within {@link #in} between {@link #blockStart} and
+     * {@link #blockEnd} is used. Unescaping based on {@link #blockQuote} is
+     * applied.
      */
     public String text() {
         try (ScopedResource<StringBuilder> sbTl = SBP.get()) {
@@ -1059,9 +1060,8 @@ public String text() {
     }
 
     /**
-     * Extracts the text of the current block into the provided StringBuilder.
-     *
-     * @param sb StringBuilder to which the block's text will be appended.
+     * Variant of {@link #text()} that appends the value to the supplied
+     * {@link StringBuilder}.
      */
     public void text(StringBuilder sb) {
         // If blockEnd is not set and a temporary value exists, use that.
@@ -1085,9 +1085,7 @@ public void text(StringBuilder sb) {
     }
 
     /**
-     * Parses the current block's content as a double.
-     *
-     * @return the parsed double value.
+     * Parses the text of the last scalar token as a double.
      */
     public double parseDouble() {
         if (blockEnd < 0 && temp != null) {
@@ -1107,9 +1105,8 @@ public double parseDouble() {
     }
 
     /**
-     * Parses the current block's content as a long. Handles octal numbers as well.
-     *
-     * @return the parsed long value.
+     * Parses the text of the last scalar token as a long. YAML octal notation
+     * ({@code 0o...}) is supported.
      */
     public long parseLong() {
         if (blockEnd < 0 && temp != null) {
@@ -1188,8 +1185,8 @@ public void rereadFrom(long offset) {
     }
 
     /**
-     * Inner static class that represents the context during YAML parsing.
-     * This can include the current token, the indent level, and associated keys.
+     * Represents a level in the parsing context stack, storing the structure
+     * type, its indentation and any skipped keys.
      */
     static class YTContext extends SelfDescribingMarshallable {
         YamlToken token;     // The current token in this context.

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR title accurately describes Javadoc improvements, but the description body is completely empty, providing no context about the changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes match the title's claim of improving Javadoc, but the empty description fails to document what was actually changed.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The PR title correctly indicates Javadoc improvements for YamlTokeniser, and the code changes substantiate this with extensive Javadoc updates across the class, but the description is completely empty, making this a placeholder/incomplete description case.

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

The PR description body is completely empty, providing no information about the extensive Javadoc improvements made to the YamlTokeniser class, despite the PR title indicating these improvements and the code changes showing comprehensive Javadoc updates across multiple methods and fields.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
