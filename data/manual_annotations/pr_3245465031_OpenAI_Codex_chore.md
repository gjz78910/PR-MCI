# PR Annotation: 3245465031

## 📊 PR Metadata

- **PR ID:** 3245465031
- **PR Number:** #2228
- **Agent:** OpenAI Codex
- **Task Type:** Chore
- **GitHub URL:** https://github.com/commaai/panda/pull/2228

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 4
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +2 / -168 (total churn: 170)
- **File types:** .h:3

---

## 📝 PR Title

```
Deprecate jungle v1
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

board/jungle/SConscript|board/jungle/boards/board_declarations.h|board/jungle/boards/board_v1.h|board/jungle/stm32f4/board.h

---

## 🔧 Code Patches (Full Diffs)

@@ -1,10 +1,9 @@
 import os
 import copy
 
-Import('build_project', 'base_project_f4', 'base_project_h7')
+Import('build_project', 'base_project_h7')
 
 build_projects = {
-  "panda_jungle": base_project_f4,
   "panda_jungle_h7": base_project_h7,
 }
 
---FILE---
@@ -40,7 +40,7 @@ struct board {
 
 // ******************* Definitions ********************
 #define HW_TYPE_UNKNOWN 0U
-#define HW_TYPE_V1 1U
+//#define HW_TYPE_V1 1U
 #define HW_TYPE_V2 2U
 
 // CAN modes
---FILE---
@@ -1,158 +0,0 @@
-// ///////////////////////// //
-// Jungle board v1 (STM32F4) //
-// ///////////////////////// //
-
-void board_v1_enable_can_transceiver(uint8_t transceiver, bool enabled) {
-  switch (transceiver) {
-    case 1U:
-      set_gpio_output(GPIOC, 1, !enabled);
-      break;
-    case 2U:
-      set_gpio_output(GPIOC, 13, !enabled);
-      break;
-    case 3U:
-      set_gpio_output(GPIOA, 0, !enabled);
-      break;
-    case 4U:
-      set_gpio_output(GPIOB, 10, !enabled);
-      break;
-    default:
-      print("Invalid CAN transceiver ("); puth(transceiver); print("): enabling failed\n");
-      break;
-  }
-}
-
-void board_v1_set_can_mode(uint8_t mode) {
-  board_v1_enable_can_transceiver(2U, false);
-  board_v1_enable_can_transceiver(4U, false);
-  switch (mode) {
-    case CAN_MODE_NORMAL:
-      print("Setting normal CAN mode\n");
-      // B12,B13: disable OBD mode
-      set_gpio_mode(GPIOB, 12, MODE_INPUT);
-      set_gpio_mode(GPIOB, 13, MODE_INPUT);
-
-      // B5,B6: normal CAN2 mode
-      set_gpio_alternate(GPIOB, 5, GPIO_AF9_CAN2);
-      set_gpio_alternate(GPIOB, 6, GPIO_AF9_CAN2);
-      can_mode = CAN_MODE_NORMAL;
-      board_v1_enable_can_transceiver(2U, true);
-      break;
-    case CAN_MODE_OBD_CAN2:
-      print("Setting OBD CAN mode\n");
-      // B5,B6: disable normal CAN2 mode
-      set_gpio_mode(GPIOB, 5, MODE_INPUT);
-      set_gpio_mode(GPIOB, 6, MODE_INPUT);
-
-      // B12,B13: OBD mode
-      set_gpio_alternate(GPIOB, 12, GPIO_AF9_CAN2);
-      set_gpio_alternate(GPIOB, 13, GPIO_AF9_CAN2);
-      can_mode = CAN_MODE_OBD_CAN2;
-      board_v1_enable_can_transceiver(4U, true);
-      break;
-    default:
-      print("Tried to set unsupported CAN mode: "); puth(mode); print("\n");
-      break;
-  }
-}
-
-void board_v1_set_harness_orientation(uint8_t orientation) {
-  switch (orientation) {
-    case HARNESS_ORIENTATION_NONE:
-      set_gpio_output(GPIOA, 2, false);
-      set_gpio_output(GPIOA, 3, false);
-      set_gpio_output(GPIOA, 4, false);
-      set_gpio_output(GPIOA, 5, false);
-      harness_orientation = orientation;
-      break;
-    case HARNESS_ORIENTATION_1:
-      set_gpio_output(GPIOA, 2, false);
-      set_gpio_output(GPIOA, 3, (ignition != 0U));
-      set_gpio_output(GPIOA, 4, true);
-      set_gpio_output(GPIOA, 5, false);
-      harness_orientation = orientation;
-      break;
-    case HARNESS_ORIENTATION_2:
-      set_gpio_output(GPIOA, 2, (ignition != 0U));
-      set_gpio_output(GPIOA, 3, false);
-      set_gpio_output(GPIOA, 4, false);
-      set_gpio_output(GPIOA, 5, true);
-      harness_orientation = orientation;
-      break;
-    default:
-      print("Tried to set an unsupported harness orientation: "); puth(orientation); print("\n");
-      break;
-  }
-}
-
-bool panda_power = false;
-void board_v1_set_panda_power(bool enable) {
-  panda_power = enable;
-  set_gpio_output(GPIOB, 14, enable);
-}
-
-bool board_v1_get_button(void) {
-  return get_gpio_input(GPIOC, 8);
-}
-
-void board_v1_set_ignition(bool enabled) {
-  ignition = enabled ? 0xFFU : 0U;
-  board_v1_set_harness_orientation(harness_orientation);
-}
-
-float board_v1_get_channel_power(uint8_t channel) {
-  UNUSED(channel);
-  return 0.0f;
-}
-
-uint16_t board_v1_get_sbu_mV(uint8_t channel, uint8_t sbu) {
-  UNUSED(channel); UNUSED(sbu);
-  return 0U;
-}
-
-void board_v1_init(void) {
-  common_init_gpio();
-
-  // A8,A15: normal CAN3 mode
-  set_gpio_alternate(GPIOA, 8, GPIO_AF11_CAN3);
-  set_gpio_alternate(GPIOA, 15, GPIO_AF11_CAN3);
-
-  board_v1_set_can_mode(CAN_MODE_NORMAL);
-
-  // Enable CAN transceivers
-  for(uint8_t i = 1; i <= 4; i++) {
-    board_v1_enable_can_transceiver(i, true);
-  }
-
-  // Set normal CAN mode
-  board_v1_set_can_mode(CAN_MODE_NORMAL);
-
-  // Set to no harness orientation
-  board_v1_set_harness_orientation(HARNESS_ORIENTATION_NONE);
-
-  // Enable panda power by default
-  board_v1_set_panda_power(true);
-}
-
-void board_v1_tick(void) {}
-
-board board_v1 = {
-  .has_canfd = false,
-  .has_sbu_sense = false,
-  .avdd_mV = 3300U,
-  .init = &board_v1_init,
-  .led_GPIO = {GPIOC, GPIOC, GPIOC},
-  .led_pin = {9, 7, 6},
-  .board_tick = &board_v1_tick,
-  .get_button = &board_v1_get_button,
-  .set_panda_power = &board_v1_set_panda_power,
-  .set_panda_individual_power = &unused_set_panda_individual_power,
-  .set_ignition = &board_v1_set_ignition,
-  .set_individual_ignition = &unused_set_individual_ignition,
-  .set_harness_orientation = &board_v1_set_harness_orientation,
-  .set_can_mode = &board_v1_set_can_mode,
-  .enable_can_transceiver = &board_v1_enable_can_transceiver,
-  .enable_header_pin = &unused_board_enable_header_pin,
-  .get_channel_power = &board_v1_get_channel_power,
-  .get_sbu_mV = &board_v1_get_sbu_mV,
-};
---FILE---
@@ -1,7 +0,0 @@
-#include "boards/board_declarations.h"
-#include "boards/board_v1.h"
-
-void detect_board_type(void) {
-  hw_type = HW_TYPE_V1;
-  current_board = &board_v1;
-}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title accurately describes deprecating jungle v1, but the description is completely empty, omitting all details about the significant code removal.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** While the title matches the code changes, the empty description fails to explain the removal of board_v1 implementation and related code.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The PR title correctly describes deprecating jungle v1, which aligns with the code changes that remove the v1 board implementation, but the completely empty description omits all details about what was changed and why.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [x] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [ ] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

The PR description is completely empty, omitting all details about the significant changes made: removal of the entire board_v1.h file (168 lines), commenting out HW_TYPE_V1 definition, removing v1 board from build configuration, and removing board detection logic for v1, even though the title accurately describes the deprecation.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
