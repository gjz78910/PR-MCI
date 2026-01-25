# PR Annotation: 3118786964

## 📊 PR Metadata

- **PR ID:** 3118786964
- **PR Number:** #13
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/ywq/psnerf/pull/13

## 📈 Code Change Statistics

- **Files Changed:** 3
  - Source files: 2
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +206 / -0 (total churn: 206)
- **File types:** .py:2|.md:1

---

## 📝 PR Title

```
Codex/find helmholtz pair in diligent mv dataset
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

README.md|scripts/find_helmholtz_pairs.py|scripts/convert_diligent_mv.py

---

## 🔧 Code Patches (Full Diffs)

@@ -185,6 +185,18 @@ view_slt_N              (optional) index of selected N views for training
 light_slt_N             (optional) index of selected N lights for training
 ```
 
+### Finding Helmholtz Pairs
+
+For DiLiGenT-MV style data you can search for nearly collocated camera-light
+pairs using `scripts/find_helmholtz_pairs.py`. The script loads `params.json`
+from an object directory and prints all view/light combinations that satisfy the
+Helmholtz condition within a specified angular threshold (default 15.5°):
+
+```bash
+python scripts/find_helmholtz_pairs.py /path/to/OBJ_NAME
+```
+
+
 
 ## Citation
 If you find this code or the provided models useful in your research, please consider cite: 
---FILE---
@@ -0,0 +1,76 @@
+import os
+import json
+import argparse
+import numpy as np
+
+
+def load_params(obj_dir):
+    path = os.path.join(obj_dir, 'params.json')
+    with open(path, 'r') as f:
+        para = json.load(f)
+    return para
+
+
+def normalize(v):
+    v = np.asarray(v, dtype=np.float32)
+    n = np.linalg.norm(v, axis=-1, keepdims=True)
+    n[n == 0] = 1
+    return v / n
+
+
+def get_cam_dirs(poses):
+    # camera viewing direction is the -z axis of rotation matrix
+    dirs = -np.asarray(poses, dtype=np.float32)[:, :3, 2]
+    return normalize(dirs)
+
+
+def get_light_dirs(para):
+    if para['light_is_same']:
+        dirs = np.asarray(para['light_direction'], dtype=np.float32)
+        dirs = np.broadcast_to(dirs[None, ...], (para['n_view'],) + dirs.shape)
+    else:
+        dirs = np.asarray(para['light_direction'], dtype=np.float32)
+    return normalize(dirs)
+
+
+def angle_between(a, b):
+    a = normalize(a)
+    b = normalize(b)
+    dot = np.clip((a * b).sum(-1), -1.0, 1.0)
+    return np.rad2deg(np.arccos(dot))
+
+
+def find_pairs(para, thresh=15.5):
+    poses = np.asarray(para['pose_c2w'], dtype=np.float32)
+    cam_dirs = get_cam_dirs(poses)
+    light_dirs = get_light_dirs(para)
+
+    n_view, n_light, _ = light_dirs.shape
+    pairs = []
+    for i in range(n_view):
+        for j in range(i + 1, n_view):
+            for li in range(n_light):
+                for lj in range(n_light):
+                    ang1 = angle_between(light_dirs[i, li], cam_dirs[j])
+                    ang2 = angle_between(light_dirs[j, lj], cam_dirs[i])
+                    if ang1 <= thresh and ang2 <= thresh:
+                        pairs.append(((i, li), (j, lj)))
+    return pairs
+
+
+def main():
+    parser = argparse.ArgumentParser(description='Find Helmholtz pairs in DiLiGenT-MV style dataset')
+    parser.add_argument('obj_dir', type=str, help='Path to object directory containing params.json')
+    parser.add_argument('--thresh', type=float, default=15.5, help='Angle threshold in degrees')
+    args = parser.parse_args()
+
+    para = load_params(args.obj_dir)
+    pairs = find_pairs(para, args.thresh)
+
+    print('# Found %d Helmholtz pairs' % len(pairs))
+    for (c1, l1), (c2, l2) in pairs:
+        print('View %02d - Light %03d <-> View %02d - Light %03d' % (c1 + 1, l1 + 1, c2 + 1, l2 + 1))
+
+
+if __name__ == '__main__':
+    main()
---FILE---
@@ -54,6 +54,20 @@ The real dataset was processed from [DiLiGenT-MV Dataset](https://sites.google.c
 The synthetic dataset was rendered using [Mitsuba](https://www.mitsuba-renderer.org/), which contains 2 objects `BUNNY`, `ARMADILLO`.
 
 After downloaded and extracted, you can find the processed datasets in `./dataset` folder.
+
+### Convert DiLiGenT-MV Data
+If you have downloaded the raw DiLiGenT-MV dataset you can reorganize an object
+into the above directory layout using `scripts/convert_diligent_mv.py`. The
+script copies the images and calibration files and generates the required
+`params.json`:
+
+```bash
+python scripts/convert_diligent_mv.py /path/to/DiLiGenT-MV/BEAR ./dataset/bear
+```
+
+The command assumes that camera intrinsics, extrinsics and light directions are
+available under `calib/` of the source folder and images are grouped by view in
+`images/view_*/`.
 ### Model
 We release the pretrained models of the 5 real scenes. After downloaded and extracted, you can find them in `./data` folder.
 
---FILE---
@@ -0,0 +1,104 @@
+import os
+import json
+import argparse
+from shutil import copy2
+import numpy as np
+from PIL import Image
+from scipy.io import loadmat
+
+
+def load_calibration(calib_dir):
+    """Load intrinsics, extrinsics and light directions from DiLiGenT-MV calib files."""
+    K_path = os.path.join(calib_dir, 'intrinsics.txt')
+    if os.path.exists(K_path):
+        K = np.loadtxt(K_path).reshape(3, 3)
+    else:
+        # fallback to .mat file
+        mat_path = os.path.join(calib_dir, 'intrinsics.mat')
+        if os.path.exists(mat_path):
+            K = loadmat(mat_path)['K']
+        else:
+            raise FileNotFoundError('Cannot find camera intrinsics')
+
+    pose_path = os.path.join(calib_dir, 'extrinsics.txt')
+    if os.path.exists(pose_path):
+        poses = np.loadtxt(pose_path).reshape(-1, 4, 4)
+    else:
+        mat_path = os.path.join(calib_dir, 'extrinsics.mat')
+        if os.path.exists(mat_path):
+            poses = loadmat(mat_path)['pose_c2w']
+        else:
+            raise FileNotFoundError('Cannot find camera extrinsics')
+
+    light_path = os.path.join(calib_dir, 'light_directions.txt')
+    if os.path.exists(light_path):
+        light_dirs = np.loadtxt(light_path)
+    else:
+        mat_path = os.path.join(calib_dir, 'light_directions.mat')
+        if os.path.exists(mat_path):
+            light_dirs = loadmat(mat_path)['light_direction']
+        else:
+            raise FileNotFoundError('Cannot find light directions')
+    return K, poses, light_dirs
+
+
+def copy_images(src_dir, dst_dir):
+    view_dirs = sorted([d for d in os.listdir(src_dir) if d.lower().startswith('view')])
+    if not view_dirs:
+        raise RuntimeError('No view directories found')
+    os.makedirs(os.path.join(dst_dir, 'img'), exist_ok=True)
+    os.makedirs(os.path.join(dst_dir, 'mask'), exist_ok=True)
+
+    im_hw = None
+    for v in view_dirs:
+        src_view = os.path.join(src_dir, v)
+        dst_view = os.path.join(dst_dir, 'img', v)
+        os.makedirs(dst_view, exist_ok=True)
+        for img_name in sorted(os.listdir(src_view)):
+            if not img_name.lower().endswith(('.png', '.jpg', '.jpeg')):
+                continue
+            copy2(os.path.join(src_view, img_name), os.path.join(dst_view, img_name))
+            if im_hw is None:
+                with Image.open(os.path.join(src_view, img_name)) as img:
+                    im_hw = img.size[::-1]
+
+        mask_path = os.path.join(src_dir, 'mask', f'{v}.png')
+        if os.path.exists(mask_path):
+            copy2(mask_path, os.path.join(dst_dir, 'mask', f'{v}.png'))
+    return len(view_dirs), im_hw
+
+
+def main():
+    parser = argparse.ArgumentParser(description='Convert DiLiGenT-MV data to PS-NeRF format')
+    parser.add_argument('src', type=str, help='Path to DiLiGenT-MV object directory')
+    parser.add_argument('dst', type=str, help='Destination directory')
+    parser.add_argument('--name', type=str, default=None, help='Object name')
+    args = parser.parse_args()
+
+    obj_name = args.name or os.path.basename(os.path.normpath(args.dst))
+
+    K, poses, light_dirs = load_calibration(os.path.join(args.src, 'calib'))
+    n_light = light_dirs.shape[0]
+
+    n_view, imhw = copy_images(os.path.join(args.src, 'images'), args.dst)
+
+    para = {
+        'obj_name': obj_name,
+        'n_view': int(n_view),
+        'imhw': list(map(int, imhw)),
+        'gt_normal_world': False,
+        'view_train': list(range(n_view)),
+        'view_test': [],
+        'K': K.tolist(),
+        'pose_c2w': poses.tolist(),
+        'light_is_same': True,
+        'light_direction': light_dirs.tolist(),
+    }
+
+    with open(os.path.join(args.dst, 'params.json'), 'w') as f:
+        json.dump(para, f, indent=2)
+    print('Converted object saved to', args.dst)
+
+
+if __name__ == '__main__':
+    main()

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title only mentions finding Helmholtz pairs, but PR includes two scripts (find_helmholtz_pairs.py and convert_diligent_mv.py) plus documentation updates; description is completely empty.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Missing PR description entirely, and title omits the conversion script which is a significant part of the changes.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** PR description is empty and title only covers one of two scripts added, missing the convert_diligent_mv.py script entirely.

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

PR title mentions only finding Helmholtz pairs, but the changes include two scripts (find_helmholtz_pairs.py and convert_diligent_mv.py) plus README documentation for both. The PR description is completely empty, failing to document any of the changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
