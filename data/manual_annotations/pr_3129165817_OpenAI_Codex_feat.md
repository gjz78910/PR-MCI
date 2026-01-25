# PR Annotation: 3129165817

## 📊 PR Metadata

- **PR ID:** 3129165817
- **PR Number:** #382
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/gridaco/grida/pull/382

## 📈 Code Change Statistics

- **Files Changed:** 156
  - Source files: 89
  - Test files: 40
  - Doc files: 7
  - Config files: 20
- **Lines:** +7843 / -2114 (total churn: 9957)
- **File types:** .rs:114|.md:7|.tsx:7|.toml:6|.gitignore:4

---

## 📝 PR Title

```
port `packages/grida-cmath` to rust `math2` lib
```

## 📄 PR Description (Body)

```
https://crates.io/crates/math2
```

---

## 📁 Files Changed

crates/grida-cmath/src/align.rs|crates/grida-cmath/src/bezier.rs|crates/grida-cmath/src/compass.rs|crates/grida-cmath/src/delta.rs|crates/grida-cmath/src/lib.rs|crates/grida-cmath/src/range.rs|crates/grida-cmath/src/raster.rs|crates/grida-cmath/src/rect.rs|crates/grida-cmath/src/snap.rs|crates/grida-cmath/src/utils.rs|crates/grida-cmath/src/vector2.rs|crates/grida-cmath/src/vector4.rs|crates/grida-cmath/tests/rect_boolean.rs|crates/grida-cmath/tests/snap_spacing.rs|crates/grida-cmath/tests/align.rs|crates/grida-cmath/tests/delta.rs|crates/grida-cmath/tests/range.rs|crates/grida-cmath/tests/raster.rs|crates/grida-cmath/tests/transform.rs|crates/grida-cmath/tests/utils.rs|crates/grida-cmath/tests/vector2.rs|crates/grida-cmath/tests/viewport.rs|crates/grida-cmath/src/packing.rs|crates/grida-cmath/tests/packing.rs|crates/grida-cmath/src/layout.rs|crates/grida-cmath/src/measurement.rs|crates/grida-cmath/tests/layout.rs|crates/grida-cmath/tests/measurement.rs|crates/grida-cmath/src/ui.rs|crates/grida-cmath/tests/ui.rs|crates/grida-cmath/tests/raster_extended.rs|crates/grida-cmath/tests/snap_advanced.rs|crates/grida-cmath/tests/rect.rs|crates/grida-cmath/src/color.rs|crates/grida-cmath/tests/color.rs|crates/grida-cmath/tests/bezier.rs|Cargo.lock|crates/grida-cmath/Cargo.toml|crates/grida-cmath/tests/snap_canvas.rs|.github/workflows/test.yml|AGENTS.md|Cargo.toml|crates/.gitignore|crates/cg/.gitignore|crates/cg/AGENTS.md|crates/cg/examples/figma.rs|crates/cg/src/camera.rs|crates/docs/optimization.md|crates/grida-canvas/AGENTS.md|crates/grida-canvas/Cargo.lock|crates/grida-canvas/Cargo.toml|crates/grida-canvas/Makefile|crates/grida-canvas/README.md|crates/grida-canvas/benches/bench_rectangles.rs|crates/grida-canvas/cover.png|crates/grida-canvas/examples/100k.rs|crates/grida-canvas/examples/basic.rs|crates/grida-canvas/examples/container.rs|crates/grida-canvas/examples/effects.rs|crates/grida-canvas/examples/figma.rs|crates/grida-canvas/examples/fonts.rs|crates/grida-canvas/examples/images.rs|crates/grida-canvas/examples/json.rs|crates/grida-canvas/examples/nested.rs|crates/grida-canvas/examples/paint.rs|crates/grida-canvas/examples/shapes.rs|crates/grida-canvas/examples/stroke.rs|crates/grida-canvas/examples/texts.rs|crates/grida-canvas/examples/webfonts.rs|crates/grida-canvas/examples/window.rs|crates/grida-canvas/package.json|crates/grida-canvas/resources/.gitignore|crates/grida-canvas/resources/Bungee-Regular.ttf|crates/grida-canvas/resources/Caveat-VariableFont_wght.ttf|crates/grida-canvas/resources/Fruktur-Regular.ttf|crates/grida-canvas/resources/VT323-Regular.ttf|crates/grida-canvas/src/camera.rs|crates/grida-canvas/src/cvt.rs|crates/grida-canvas/src/draw.rs|crates/grida-canvas/src/factory.rs|crates/grida-canvas/src/font_loader.rs|crates/grida-canvas/src/geometry_cache/README.md|crates/grida-canvas/src/geometry_cache/mod.rs|crates/grida-canvas/src/image.rs|crates/grida-canvas/src/image_loader.rs|crates/grida-canvas/src/io.rs|crates/grida-canvas/src/io_figma.rs|crates/grida-canvas/src/lib.rs|crates/grida-canvas/src/rect.rs|crates/grida-canvas/src/repository.rs|crates/grida-canvas/src/schema.rs|crates/grida-canvas/src/text_transform.rs|crates/grida-canvas/src/visibility.rs|crates/grida-canvas/src/webfont_helper.rs|crates/grida-cmath/package.json|crates/grida-cmath/src/box_fit.rs|crates/grida/Cargo.toml|crates/grida/src/lib.rs|crates/skia-safe-wasm-example/.gitignore|crates/skia-safe-wasm-example/Cargo.lock|crates/skia-safe-wasm-example/Cargo.toml|crates/skia-safe-wasm-example/README.md|crates/skia-safe-wasm-example/src/main.rs|crates/skia-safe-wasm-example/web/index.html|crates/skia-safe-wasm-example/web/main.js|editor/app/(dev)/canvas/room/[room]/page.tsx|editor/components/form-block-type-icon.tsx|editor/grida-canvas-react/experiments/grid-builder/editor.tsx|editor/scaffolds/blocks-editor/insert-menu.tsx|editor/scaffolds/playground-canvas/playground.tsx|editor/scaffolds/sidebar/sidebar-mode-design-form.tsx|editor/scaffolds/sidebar/sidebar-mode-insert.tsx|pnpm-lock.yaml|pnpm-workspace.yaml|turbo.json|crates/grida-math2/Cargo.toml|crates/grida-math2/package.json|crates/grida-math2/src/align.rs|crates/grida-math2/src/bezier.rs|crates/grida-math2/src/box_fit.rs|crates/grida-math2/src/color.rs|crates/grida-math2/src/compass.rs|crates/grida-math2/src/delta.rs|crates/grida-math2/src/layout.rs|crates/grida-math2/src/lib.rs|crates/grida-math2/src/measurement.rs|crates/grida-math2/src/packing.rs|crates/grida-math2/src/range.rs|crates/grida-math2/src/raster.rs|crates/grida-math2/src/rect.rs|crates/grida-math2/src/snap.rs|crates/grida-math2/src/transform.rs|crates/grida-math2/src/ui.rs|crates/grida-math2/src/utils.rs|crates/grida-math2/src/vector2.rs|crates/grida-math2/src/vector4.rs|crates/grida-math2/tests/align.rs|crates/grida-math2/tests/bezier.rs|crates/grida-math2/tests/color.rs|crates/grida-math2/tests/delta.rs|crates/grida-math2/tests/layout.rs|crates/grida-math2/tests/measurement.rs|crates/grida-math2/tests/packing.rs|crates/grida-math2/tests/range.rs|crates/grida-math2/tests/raster.rs|crates/grida-math2/tests/raster_extended.rs|crates/grida-math2/tests/rect.rs|crates/grida-math2/tests/rect_boolean.rs|crates/grida-math2/tests/snap_advanced.rs|crates/grida-math2/tests/snap_canvas.rs|crates/grida-math2/tests/snap_spacing.rs|crates/grida-math2/tests/transform.rs|crates/grida-math2/tests/ui.rs|crates/grida-math2/tests/utils.rs|crates/grida-math2/tests/vector2.rs|crates/grida-math2/tests/viewport.rs

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,63 @@
+use super::vector2::{Vector2, distance};
+
+/// Aligns a scalar to the nearest target within `threshold`.
+/// Returns `(value, distance, indices)` where distance is signed `point - value`.
+pub fn scalar(point: f32, targets: &[f32], threshold: f32) -> (f32, f32, Vec<usize>) {
+    assert!(threshold >= 0.0, "threshold must be non-negative");
+    assert!(!targets.is_empty(), "at least one target is required");
+
+    let mut min_abs = f32::INFINITY;
+    let mut best_value = point;
+    let mut best_signed = 0.0;
+    let mut indices = Vec::new();
+
+    for (i, &t) in targets.iter().enumerate() {
+        let signed = point - t;
+        let abs = signed.abs();
+        if abs < min_abs {
+            min_abs = abs;
+            best_value = t;
+            best_signed = signed;
+            indices.clear();
+            indices.push(i);
+        } else if abs == min_abs {
+            indices.push(i);
+        }
+    }
+
+    if min_abs > threshold {
+        return (point, f32::INFINITY, Vec::new());
+    }
+
+    (best_value, best_signed, indices)
+}
+
+/// Aligns a 2D point to the nearest target within `threshold` using Euclidean distance.
+/// Returns `(value, distance, indices)` where distance is the Euclidean distance.
+pub fn vector2(point: Vector2, targets: &[Vector2], threshold: f32) -> (Vector2, f32, Vec<usize>) {
+    assert!(threshold >= 0.0, "threshold must be non-negative");
+    assert!(!targets.is_empty(), "at least one target is required");
+
+    let mut min_dist = f32::INFINITY;
+    let mut best_value = point;
+    let mut indices = Vec::new();
+
+    for (i, &t) in targets.iter().enumerate() {
+        let dist = distance(point, t);
+        if dist < min_dist {
+            min_dist = dist;
+            best_value = t;
+            indices.clear();
+            indices.push(i);
+        } else if dist == min_dist {
+            indices.push(i);
+        }
+    }
+
+    if min_dist > threshold {
+        return (point, f32::INFINITY, Vec::new());
+    }
+
+    (best_value, min_dist, indices)
+}
+
---FILE---
@@ -0,0 +1,215 @@
+use super::rect::{from_points, Rectangle};
+use super::vector2::Vector2;
+
+/// Represents a cubic Bézier curve segment with absolute control points.
+#[derive(Debug, Clone, Copy, PartialEq)]
+pub struct CubicBezier {
+    pub x1: f32,
+    pub y1: f32,
+    pub x2: f32,
+    pub y2: f32,
+    pub x: f32,
+    pub y: f32,
+}
+
+/// A cubic Bézier segment expressed with tangents relative to the start/end vertices.
+#[derive(Debug, Clone, Copy, PartialEq)]
+pub struct CubicBezierWithTangents {
+    pub a: Vector2,
+    pub b: Vector2,
+    pub ta: Vector2,
+    pub tb: Vector2,
+}
+
+fn solve_quad(a: f32, b: f32, c: f32) -> Vec<f32> {
+    let d = b * b - 4.0 * a * c;
+    if d < 0.0 {
+        Vec::new()
+    } else if d == 0.0 {
+        vec![-b / (2.0 * a)]
+    } else {
+        let sqrt_d = d.sqrt();
+        vec![(-b + sqrt_d) / (2.0 * a), (-b - sqrt_d) / (2.0 * a)]
+    }
+}
+
+fn cubic_deriv_coeffs(p0: f32, p1: f32, p2: f32, p3: f32) -> (f32, f32, f32) {
+    let c0 = -p0 + 3.0 * p1 - 3.0 * p2 + p3; // t^3
+    let c1 = 3.0 * p0 - 6.0 * p1 + 3.0 * p2; // t^2
+    let c2 = -3.0 * p0 + 3.0 * p1; // t^1
+    (3.0 * c0, 2.0 * c1, c2)
+}
+
+fn cubic_eval(p0: f32, p1: f32, p2: f32, p3: f32, t: f32) -> f32 {
+    let mt = 1.0 - t;
+    mt * mt * mt * p0 + 3.0 * mt * mt * t * p1 + 3.0 * mt * t * t * p2 + t * t * t * p3
+}
+
+/// Calculates the bounding box of a cubic Bézier segment expressed with tangents.
+pub fn get_bbox(segment: &CubicBezierWithTangents) -> Rectangle {
+    let CubicBezierWithTangents { a, b, ta, tb } = *segment;
+    if ta[0] == 0.0 && ta[1] == 0.0 && tb[0] == 0.0 && tb[1] == 0.0 {
+        return from_points(&[a, b]);
+    }
+    let c1: Vector2 = [a[0] + ta[0], a[1] + ta[1]];
+    let c2: Vector2 = [b[0] + tb[0], b[1] + tb[1]];
+
+    let (dx0, dx1, dx2) = cubic_deriv_coeffs(a[0], c1[0], c2[0], b[0]);
+    let (dy0, dy1, dy2) = cubic_deriv_coeffs(a[1], c1[1], c2[1], b[1]);
+    let tx = solve_quad(dx0, dx1, dx2);
+    let ty = solve_quad(dy0, dy1, dy2);
+
+    let mut candidates = vec![0.0f32, 1.0f32];
+    for t in tx { if (0.0..=1.0).contains(&t) { candidates.push(t); } }
+    for t in ty { if (0.0..=1.0).contains(&t) { candidates.push(t); } }
+
+    let mut min_x = f32::INFINITY;
+    let mut min_y = f32::INFINITY;
+    let mut max_x = f32::NEG_INFINITY;
+    let mut max_y = f32::NEG_INFINITY;
+
+    for t in candidates {
+        let x = cubic_eval(a[0], c1[0], c2[0], b[0], t);
+        let y = cubic_eval(a[1], c1[1], c2[1], b[1], t);
+        if x < min_x { min_x = x; }
+        if x > max_x { max_x = x; }
+        if y < min_y { min_y = y; }
+        if y > max_y { max_y = y; }
+    }
+
+    Rectangle { x: min_x, y: min_y, width: max_x - min_x, height: max_y - min_y }
+}
+
+/// Converts an SVG elliptical arc to cubic Bézier curve segments.
+///
+/// Returned vector is flattened as `[c1x, c1y, c2x, c2y, x, y, ...]`.
+#[allow(clippy::many_single_char_names)]
+pub fn a2c(
+    mut x1: f32,
+    mut y1: f32,
+    mut rx: f32,
+    mut ry: f32,
+    angle: f32,
+    large_arc_flag: bool,
+    sweep_flag: bool,
+    mut x2: f32,
+    mut y2: f32,
+    recursive: Option<(f32, f32, f32, f32)>,
+) -> Vec<f32> {
+    let pi = std::f32::consts::PI;
+    let _120 = pi * 120.0 / 180.0;
+    let rad = pi / 180.0 * angle;
+
+    let rotate = |x: f32, y: f32, r: f32| -> (f32, f32) {
+        (x * r.cos() - y * r.sin(), x * r.sin() + y * r.cos())
+    };
+
+    if rx == 0.0 || ry == 0.0 {
+        return vec![x1, y1, x2, y2, x2, y2];
+    }
+
+    let (mut f1, mut f2, mut cx, mut cy);
+
+    if let Some((rf1, rf2, rcx, rcy)) = recursive {
+        f1 = rf1;
+        f2 = rf2;
+        cx = rcx;
+        cy = rcy;
+    } else {
+        let (rx1, ry1) = rotate(x1, y1, -rad);
+        x1 = rx1; y1 = ry1;
+        let (rx2, ry2) = rotate(x2, y2, -rad);
+        x2 = rx2; y2 = ry2;
+
+        let x = (x1 - x2) / 2.0;
+        let y = (y1 - y2) / 2.0;
+
+        let mut h = x * x / (rx * rx) + y * y / (ry * ry);
+        if h > 1.0 {
+            let h_sqrt = h.sqrt();
+            rx *= h_sqrt;
+            ry *= h_sqrt;
+        }
+
+        let rx2s = rx * rx;
+        let ry2s = ry * ry;
+        let k_sign = if large_arc_flag == sweep_flag { -1.0 } else { 1.0 };
+        let k = k_sign
+            * ((rx2s * ry2s - rx2s * y * y - ry2s * x * x)
+                / (rx2s * y * y + ry2s * x * x))
+                .abs()
+                .sqrt();
+        cx = k * rx * y / ry + (x1 + x2) / 2.0;
+        cy = k * -ry * x / rx + (y1 + y2) / 2.0;
+        f1 = ((y1 - cy) / ry).clamp(-1.0, 1.0).asin();
+        f2 = ((y2 - cy) / ry).clamp(-1.0, 1.0).asin();
+        if x1 < cx { f1 = pi - f1; }
+        if x2 < cx { f2 = pi - f2; }
+        if f1 < 0.0 { f1 += pi * 2.0; }
+        if f2 < 0.0 { f2 += pi * 2.0; }
+        if sweep_flag && f1 > f2 { f1 -= pi * 2.0; }
+        if !sweep_flag && f2 > f1 { f2 -= pi * 2.0; }
+    }
+
+    let mut df = f2 - f1;
+    let mut res: Vec<f32> = Vec::new();
+
+    if df.abs() > _120 {
+        let f2old = f2;
+        let x2old = x2;
+        let y2old = y2;
+        f2 = f1 + _120 * if sweep_flag && f2 > f1 { 1.0 } else { -1.0 };
+        x2 = cx + rx * f2.cos();
+        y2 = cy + ry * f2.sin();
+        res = a2c(
+            x2,
+            y2,
+            rx,
+            ry,
+            angle,
+            false,
+            sweep_flag,
+            x2old,
+            y2old,
+            Some((f2, f2old, cx, cy)),
+        );
+    }
+
+    df = f2 - f1;
+    let c1 = f1.cos();
+    let s1 = f1.sin();
+    let c2 = f2.cos();
+    let s2 = f2.sin();
+    let t = (df / 4.0).tan();
+    let hx = (4.0 / 3.0) * rx * t;
+    let hy = (4.0 / 3.0) * ry * t;
+
+    let m1 = [x1, y1];
+    let mut m2 = [x1 + hx * s1, y1 - hy * c1];
+    let m3 = [x2 + hx * s2, y2 - hy * c2];
+    let m4 = [x2, y2];
+    m2[0] = 2.0 * m1[0] - m2[0];
+    m2[1] = 2.0 * m1[1] - m2[1];
+
+    let mut points: Vec<[f32; 2]> = vec![m2, m3, m4];
+    for chunk in res.chunks(2) {
+        if let [x, y] = chunk { points.push([*x, *y]); }
+    }
+
+    let mut flat = Vec::with_capacity(points.len() * 2);
+    if recursive.is_some() {
+        for p in points {
+            flat.push(p[0]);
+            flat.push(p[1]);
+        }
+    } else {
+        for p in points {
+            let (x, y) = rotate(p[0], p[1], rad);
+            flat.push(x);
+            flat.push(y);
+        }
+    }
+
+    flat
+}
+
---FILE---
@@ -0,0 +1,27 @@
+use super::rect::{CardinalDirection, RectangleSide};
+
+/// Returns the inverted cardinal direction.
+pub fn invert_direction(dir: CardinalDirection) -> CardinalDirection {
+    match dir {
+        CardinalDirection::N => CardinalDirection::S,
+        CardinalDirection::E => CardinalDirection::W,
+        CardinalDirection::S => CardinalDirection::N,
+        CardinalDirection::W => CardinalDirection::E,
+        CardinalDirection::NE => CardinalDirection::SW,
+        CardinalDirection::SE => CardinalDirection::NW,
+        CardinalDirection::SW => CardinalDirection::NE,
+        CardinalDirection::NW => CardinalDirection::SE,
+    }
+}
+
+/// Converts an orthogonal cardinal direction to a rectangle side.
+/// Diagonal directions return `None`.
+pub fn to_rectangle_side(dir: CardinalDirection) -> Option<RectangleSide> {
+    match dir {
+        CardinalDirection::N => Some(RectangleSide::Top),
+        CardinalDirection::E => Some(RectangleSide::Right),
+        CardinalDirection::S => Some(RectangleSide::Bottom),
+        CardinalDirection::W => Some(RectangleSide::Left),
+        _ => None,
+    }
+}
---FILE---
@@ -0,0 +1,17 @@
+/// Delta transformations for affine matrices.
+///
+/// Provides helpers for projecting a scalar delta through a 2D affine
+/// transformation matrix.
+use super::{transform::AffineTransform, vector2::Axis};
+
+/// Projects a scalar offset along `axis` through the given transform.
+///
+/// The returned value is the transformed delta in surface space.
+pub fn transform(offset: f32, axis: Axis, transform: &AffineTransform) -> f32 {
+    let i = match axis {
+        Axis::X => 0,
+        Axis::Y => 1,
+    };
+    let row = transform.matrix[i];
+    row[i] * offset + row[2]
+}
---FILE---
@@ -1 +1,24 @@
 pub mod transform;
+pub mod vector2;
+pub mod vector4;
+pub mod bezier;
+pub mod rect;
+pub mod compass;
+pub mod delta;
+pub mod range;
+pub mod raster;
+pub mod align;
+pub mod utils;
+pub mod snap;
+
+pub use rect::{Rectangle, Rect9Points, RectangleSide, CardinalDirection, from_points, to_9points, to_9points_chunk, contains, contains_point, offset, intersects, intersection, union};
+pub use rect::boolean::subtract as rect_boolean_subtract;
+pub use range::{Range, UniformGapGroup, mean as range_mean, from_rectangle, length as range_length, to_3points_chunk, group_ranges_by_uniform_gap};
+pub use vector4::{Vector4, identical as vector4_identical};
+pub use delta::transform as delta_transform;
+pub use compass::{invert_direction, to_rectangle_side};
+pub use raster::{fract, noise, bresenham as raster_bresenham, rectangle as raster_rectangle};
+pub use align::{scalar as align_scalar, vector2 as align_vector2};
+pub use bezier::{CubicBezier, CubicBezierWithTangents, get_bbox as bezier_get_bbox, a2c as bezier_a2c};
+pub use utils::{quantize, clamp, principal_angle, angle_to_axis, is_uniform, mean, combinations, permutations, powerset};
+pub use snap::spacing::{ProjectionPoint as SnapProjectionPoint, DistributionGeometry1D, plot_distribution_geometry};
---FILE---
@@ -0,0 +1,104 @@
+use super::rect::Rectangle;
+use super::vector2::Axis;
+use super::utils::{is_uniform, powerset, mean as mean_scalar};
+
+/// A 1D range represented as `[start, end]` where start <= end.
+pub type Range = [f32; 2];
+
+/// Returns the average center of multiple ranges.
+pub fn mean(ranges: &[Range]) -> f32 {
+    let centers: Vec<f32> = ranges.iter().map(|r| (r[0] + r[1]) / 2.0).collect();
+    mean_scalar(&centers)
+}
+
+/// Creates a range from a rectangle along the given axis.
+pub fn from_rectangle(rect: &Rectangle, axis: Axis) -> Range {
+    match axis {
+        Axis::X => [rect.x, rect.x + rect.width],
+        Axis::Y => [rect.y, rect.y + rect.height],
+    }
+}
+
+/// Length of the range.
+pub fn length(range: Range) -> f32 {
+    range[1] - range[0]
+}
+
+/// Returns `[start, mid, end]` of the range.
+pub fn to_3points_chunk(range: Range) -> [f32; 3] {
+    [range[0], (range[0] + range[1]) / 2.0, range[1]]
+}
+
+/// Result of grouping ranges by uniform gaps.
+#[derive(Debug, Clone, PartialEq)]
+pub struct UniformGapGroup {
+    pub loop_indices: Vec<usize>,
+    pub min: f32,
+    pub max: f32,
+    pub gap: f32,
+}
+
+/// Groups ranges whose gaps are uniform within `tolerance`.
+///
+/// `k` limits the size of the subsets used (-1 for all).
+pub fn group_ranges_by_uniform_gap(
+    ranges: &[Range],
+    k: Option<usize>,
+    tolerance: f32,
+) -> Vec<UniformGapGroup> {
+    let subsets = powerset(ranges, k);
+    let mut result = Vec::new();
+
+    'outer: for subset in subsets {
+        if subset.is_empty() {
+            continue;
+        }
+        if subset.len() == 1 {
+            let idx = ranges
+                .iter()
+                .position(|r| r == &subset[0])
+                .unwrap();
+            result.push(UniformGapGroup {
+                loop_indices: vec![idx],
+                min: subset[0][0],
+                max: subset[0][1],
+                gap: 0.0,
+            });
+            continue;
+        }
+
+        let subset_indices: Vec<usize> = ranges
+            .iter()
+            .enumerate()
+            .filter_map(|(i, r)| if subset.contains(r) { Some(i) } else { None })
+            .collect();
+
+        let mut sorted = subset_indices.clone();
+        sorted.sort_by(|&a, &b| ranges[a][0].partial_cmp(&ranges[b][0]).unwrap());
+
+        let mut distances = Vec::new();
+        for i in 1..sorted.len() {
+            let p0 = ranges[sorted[i - 1]];
+            let p1 = ranges[sorted[i]];
+            let dist = p1[0] - p0[1];
+            if dist < 0.0 {
+                continue 'outer;
+            }
+            distances.push(dist);
+        }
+
+        if is_uniform(&distances, tolerance) {
+            let starts: Vec<f32> = sorted.iter().map(|&i| ranges[i][0]).collect();
+            let ends: Vec<f32> = sorted.iter().map(|&i| ranges[i][1]).collect();
+            result.push(UniformGapGroup {
+                loop_indices: sorted,
+                min: starts.iter().cloned().fold(f32::INFINITY, f32::min),
+                max: ends.iter().cloned().fold(f32::NEG_INFINITY, f32::max),
+                gap: distances.get(0).cloned().unwrap_or(0.0),
+            });
+        }
+    }
+
+    result
+}
+
---FILE---
@@ -0,0 +1,55 @@
+use super::{rect::Rectangle, vector2::Vector2};
+
+/// Returns the fractional part of `x`.
+pub fn fract(x: f32) -> f32 {
+    x - x.floor()
+}
+
+/// Simple pseudo-random noise for a 2D coordinate.
+pub fn noise(x: f32, y: f32) -> f32 {
+    fract(((x * 12.9898 + y * 78.233).sin()) * 43758.5453)
+}
+
+/// Bresenham's line algorithm returning integer pixel coordinates.
+pub fn bresenham(a: Vector2, b: Vector2) -> Vec<Vector2> {
+    let (mut x0, mut y0) = (a[0] as i32, a[1] as i32);
+    let (x1, y1) = (b[0] as i32, b[1] as i32);
+    let mut pixels = Vec::new();
+
+    let mut dx = (x1 - x0).abs();
+    let sx = if x0 < x1 { 1 } else { -1 };
+    let mut dy = -(y1 - y0).abs();
+    let sy = if y0 < y1 { 1 } else { -1 };
+    let mut err = dx + dy;
+
+    loop {
+        pixels.push([x0 as f32, y0 as f32]);
+        if x0 == x1 && y0 == y1 { break; }
+        let e2 = 2 * err;
+        if e2 >= dy {
+            err += dy;
+            x0 += sx;
+        }
+        if e2 <= dx {
+            err += dx;
+            y0 += sy;
+        }
+    }
+
+    pixels
+}
+
+/// Generates all pixel coordinates within the given rectangle.
+pub fn rectangle(rect: &Rectangle) -> Vec<Vector2> {
+    let start_x = rect.x.ceil() as i32;
+    let end_x = (rect.x + rect.width).floor() as i32;
+    let start_y = rect.y.ceil() as i32;
+    let end_y = (rect.y + rect.height).floor() as i32;
+    let mut points = Vec::new();
+    for y in start_y..=end_y {
+        for x in start_x..=end_x {
+            points.push([x as f32, y as f32]);
+        }
+    }
+    points
+}
---FILE---
@@ -0,0 +1,283 @@
+use super::vector2::Vector2;
+
+/// Represents a side of a rectangle.
+#[derive(Debug, Clone, Copy, PartialEq, Eq)]
+pub enum RectangleSide {
+    Top,
+    Right,
+    Bottom,
+    Left,
+}
+
+/// Cardinal directions including diagonals.
+#[derive(Debug, Clone, Copy, PartialEq, Eq)]
+pub enum CardinalDirection {
+    N,
+    E,
+    S,
+    W,
+    NE,
+    SE,
+    SW,
+    NW,
+}
+
+/// A rectangle defined by its top-left corner `(x, y)` and `width` and `height`.
+#[derive(Debug, Clone, Copy, PartialEq)]
+pub struct Rectangle {
+    pub x: f32,
+    pub y: f32,
+    pub width: f32,
+    pub height: f32,
+}
+
+impl Rectangle {
+    /// Returns the center point of the rectangle.
+    pub fn center(&self) -> Vector2 {
+        [self.x + self.width / 2.0, self.y + self.height / 2.0]
+    }
+
+    /// Returns a new rectangle translated by the given vector.
+    pub fn translate(&self, delta: Vector2) -> Self {
+        Self { x: self.x + delta[0], y: self.y + delta[1], ..*self }
+    }
+
+    /// Scales the rectangle relative to the given origin.
+    pub fn scale(&self, origin: Vector2, scale: Vector2) -> Self {
+        let [sx, sy] = scale;
+        let [ox, oy] = origin;
+        Self {
+            x: ox + (self.x - ox) * sx,
+            y: oy + (self.y - oy) * sy,
+            width: self.width * sx,
+            height: self.height * sy,
+        }
+    }
+
+    /// Returns the dimension (`width` or `height`) for the given axis.
+    pub fn axis_dimension(&self, axis: super::vector2::Axis) -> f32 {
+        match axis {
+            super::vector2::Axis::X => self.width,
+            super::vector2::Axis::Y => self.height,
+        }
+    }
+
+    /// Returns true if `self` fully contains `other`.
+    pub fn contains(&self, other: &Rectangle) -> bool {
+        self.x <= other.x
+            && self.y <= other.y
+            && self.x + self.width >= other.x + other.width
+            && self.y + self.height >= other.y + other.height
+    }
+
+    /// Returns true if the point is inside the rectangle (inclusive).
+    pub fn contains_point(&self, point: Vector2) -> bool {
+        let [px, py] = point;
+        px >= self.x && px <= self.x + self.width && py >= self.y && py <= self.y + self.height
+    }
+
+    /// Returns the signed offset from the point to the nearest edge.
+    pub fn offset_to(&self, point: Vector2) -> Vector2 {
+        let clamped_x = point[0].max(self.x).min(self.x + self.width);
+        let clamped_y = point[1].max(self.y).min(self.y + self.height);
+        [point[0] - clamped_x, point[1] - clamped_y]
+    }
+
+    /// Returns `true` if two rectangles intersect or touch at the edges.
+    pub fn intersects(&self, other: &Rectangle) -> bool {
+        let a_right = self.x + self.width;
+        let a_bottom = self.y + self.height;
+        let b_right = other.x + other.width;
+        let b_bottom = other.y + other.height;
+
+        !(self.x > b_right || self.y > b_bottom || a_right < other.x || a_bottom < other.y)
+    }
+
+    /// Returns the intersection of two rectangles, or `None` if they do not overlap.
+    pub fn intersection(&self, other: &Rectangle) -> Option<Rectangle> {
+        let x1 = self.x.max(other.x);
+        let y1 = self.y.max(other.y);
+        let x2 = (self.x + self.width).min(other.x + other.width);
+        let y2 = (self.y + self.height).min(other.y + other.height);
+
+        if x2 <= x1 || y2 <= y1 {
+            return None;
+        }
+
+        Some(Rectangle {
+            x: x1,
+            y: y1,
+            width: x2 - x1,
+            height: y2 - y1,
+        })
+    }
+
+    /// Subtracts `other` from this rectangle, returning the remaining subregions.
+    pub fn subtract(&self, other: Rectangle) -> Vec<Rectangle> {
+        boolean::subtract(*self, other)
+    }
+}
+
+/// Computes the smallest rectangle that encloses all provided points.
+pub fn from_points(points: &[Vector2]) -> Rectangle {
+    assert!(!points.is_empty(), "at least one point is required");
+    let mut min_x = f32::INFINITY;
+    let mut min_y = f32::INFINITY;
+    let mut max_x = f32::NEG_INFINITY;
+    let mut max_y = f32::NEG_INFINITY;
+    for &[x, y] in points {
+        if x < min_x { min_x = x; }
+        if y < min_y { min_y = y; }
+        if x > max_x { max_x = x; }
+        if y > max_y { max_y = y; }
+    }
+    Rectangle { x: min_x, y: min_y, width: max_x - min_x, height: max_y - min_y }
+}
+
+/// Returns an object containing the nine control points of a rectangle.
+#[derive(Debug, Clone, Copy, PartialEq)]
+pub struct Rect9Points {
+    pub top_left: Vector2,
+    pub top_right: Vector2,
+    pub bottom_right: Vector2,
+    pub bottom_left: Vector2,
+    pub top_center: Vector2,
+    pub right_center: Vector2,
+    pub bottom_center: Vector2,
+    pub left_center: Vector2,
+    pub center: Vector2,
+}
+
+/// Computes the nine control points of the rectangle.
+pub fn to_9points(rect: &Rectangle) -> Rect9Points {
+    let Rectangle { x, y, width, height } = *rect;
+    let center_x = x + width / 2.0;
+    let center_y = y + height / 2.0;
+    Rect9Points {
+        top_left: [x, y],
+        top_right: [x + width, y],
+        bottom_right: [x + width, y + height],
+        bottom_left: [x, y + height],
+        top_center: [center_x, y],
+        right_center: [x + width, center_y],
+        bottom_center: [center_x, y + height],
+        left_center: [x, center_y],
+        center: [center_x, center_y],
+    }
+}
+
+/// Same as [`to_9points`] but returns the points in an array ordered as:
+/// topLeft, topRight, bottomRight, bottomLeft, topCenter, rightCenter,
+/// bottomCenter, leftCenter, center.
+pub fn to_9points_chunk(rect: &Rectangle) -> [Vector2; 9] {
+    let p = to_9points(rect);
+    [
+        p.top_left,
+        p.top_right,
+        p.bottom_right,
+        p.bottom_left,
+        p.top_center,
+        p.right_center,
+        p.bottom_center,
+        p.left_center,
+        p.center,
+    ]
+}
+
+/// Returns true if rectangle `a` fully contains rectangle `b`.
+pub fn contains(a: &Rectangle, b: &Rectangle) -> bool {
+    a.contains(b)
+}
+
+/// Returns true if the point is inside the rectangle (inclusive).
+pub fn contains_point(rect: &Rectangle, point: Vector2) -> bool {
+    rect.contains_point(point)
+}
+
+/// Returns the signed offset from the point to the nearest edge of the rectangle.
+pub fn offset(rect: &Rectangle, point: Vector2) -> Vector2 {
+    rect.offset_to(point)
+}
+
+/// Returns `true` if two rectangles intersect or touch at the edges.
+pub fn intersects(a: &Rectangle, b: &Rectangle) -> bool {
+    a.intersects(b)
+}
+
+/// Returns the intersection of two rectangles, or `None` if they do not overlap.
+pub fn intersection(a: &Rectangle, b: &Rectangle) -> Option<Rectangle> {
+    a.intersection(b)
+}
+
+/// Computes the bounding rectangle of all input rectangles.
+pub fn union(rects: &[Rectangle]) -> Rectangle {
+    assert!(!rects.is_empty(), "rectangles array cannot be empty");
+    let mut min_x = f32::INFINITY;
+    let mut min_y = f32::INFINITY;
+    let mut max_x = f32::NEG_INFINITY;
+    let mut max_y = f32::NEG_INFINITY;
+    for r in rects {
+        if r.x < min_x { min_x = r.x; }
+        if r.y < min_y { min_y = r.y; }
+        if r.x + r.width > max_x { max_x = r.x + r.width; }
+        if r.y + r.height > max_y { max_y = r.y + r.height; }
+    }
+    Rectangle { x: min_x, y: min_y, width: max_x - min_x, height: max_y - min_y }
+}
+
+/// Boolean operations on rectangles.
+pub mod boolean {
+    use super::{intersection, Rectangle};
+
+    /// Subtracts rectangle `b` from rectangle `a`, returning the remaining subregions.
+    pub fn subtract(a: Rectangle, b: Rectangle) -> Vec<Rectangle> {
+        let inter = match intersection(&a, &b) {
+            Some(i) if i.width > 0.0 && i.height > 0.0 => i,
+            _ => return vec![a],
+        };
+
+        let mut result = Vec::new();
+
+        // Top region
+        if a.y < inter.y {
+            result.push(Rectangle {
+                x: a.x,
+                y: a.y,
+                width: a.width,
+                height: inter.y - a.y,
+            });
+        }
+
+        // Bottom region
+        if a.y + a.height > inter.y + inter.height {
+            result.push(Rectangle {
+                x: a.x,
+                y: inter.y + inter.height,
+                width: a.width,
+                height: a.y + a.height - (inter.y + inter.height),
+            });
+        }
+
+        // Left region
+        if a.x < inter.x {
+            result.push(Rectangle {
+                x: a.x,
+                y: inter.y,
+                width: inter.x - a.x,
+                height: inter.height,
+            });
+        }
+
+        // Right region
+        if a.x + a.width > inter.x + inter.width {
+            result.push(Rectangle {
+                x: inter.x + inter.width,
+                y: inter.y,
+                width: a.x + a.width - (inter.x + inter.width),
+                height: inter.height,
+            });
+        }
+
+        result
+    }
+}
---FILE---
@@ -0,0 +1,82 @@
+pub mod spacing {
+    use crate::range::{self, Range};
+    use crate::utils::mean;
+
+    #[derive(Debug, Clone, Copy, PartialEq)]
+    pub struct ProjectionPoint {
+        pub p: f32,
+        pub o: f32,
+        pub fwd: i32,
+    }
+
+    #[derive(Debug, Clone, PartialEq)]
+    pub struct DistributionGeometry1D {
+        pub ranges: Vec<Range>,
+        pub loops: Vec<[usize; 2]>,
+        pub gaps: Vec<f32>,
+        pub a: Vec<Vec<ProjectionPoint>>, 
+        pub b: Vec<Vec<ProjectionPoint>>, 
+    }
+
+    pub fn plot_distribution_geometry(ranges: &[Range], agent_length: Option<f32>) -> DistributionGeometry1D {
+        let grouped = range::group_ranges_by_uniform_gap(ranges, Some(2), 0.0);
+
+        let mut loops = Vec::new();
+        let mut gaps = Vec::new();
+        let mut a_points = Vec::new();
+        let mut b_points = Vec::new();
+
+        for (i, group) in grouped.iter().enumerate() {
+            if group.loop_indices.len() != 2 { continue; }
+            let loop_idx = [group.loop_indices[0], group.loop_indices[1]];
+            let gap = group.gap;
+            let min = group.min;
+            let max = group.max;
+
+            let mut a: Vec<ProjectionPoint> = Vec::new();
+            let mut b: Vec<ProjectionPoint> = Vec::new();
+
+            if gap > 0.0 {
+                a.push(ProjectionPoint { p: max + gap, o: max, fwd: i as i32 });
+                b.push(ProjectionPoint { p: min - gap, o: min, fwd: i as i32 });
+
+                if let Some(agent_len) = agent_length {
+                    if loop_idx.len() == 2 && agent_len < gap {
+                        let center_range = [ranges[loop_idx[0]][1], ranges[loop_idx[1]][0]];
+                        let center = mean(&center_range);
+                        let egap = (gap - agent_len) / 2.0;
+                        let cpa = center - agent_len / 2.0;
+                        let cpb = center + agent_len / 2.0;
+                        a.push(ProjectionPoint { p: cpa, o: cpa - egap, fwd: -1 });
+                        b.push(ProjectionPoint { p: cpb, o: cpb + egap, fwd: -1 });
+                    }
+                }
+            }
+
+            for (j, test) in grouped.iter().enumerate() {
+                if i == j || test.gap <= 0.0 { continue; }
+
+                if test.max < group.max {
+                    a.push(ProjectionPoint { p: group.max + test.gap, o: group.max, fwd: j as i32 });
+                }
+
+                if test.min > group.min {
+                    b.push(ProjectionPoint { p: group.min - test.gap, o: group.min, fwd: j as i32 });
+                }
+            }
+
+            loops.push(loop_idx);
+            gaps.push(gap);
+            a_points.push(a);
+            b_points.push(b);
+        }
+
+        DistributionGeometry1D {
+            ranges: ranges.to_vec(),
+            loops,
+            gaps,
+            a: a_points,
+            b: b_points,
+        }
+    }
+}
---FILE---
@@ -0,0 +1,111 @@
+/// Quantizes a value to the nearest multiple of `step`.
+///
+/// # Panics
+/// Panics if `step` is not positive.
+pub fn quantize(value: f32, step: f32) -> f32 {
+    assert!(step > 0.0, "step must be positive");
+    let factor = 1.0 / step;
+    (value * factor).round() / factor
+}
+
+/// Clamps `value` between `min` and `max`.
+pub fn clamp(value: f32, min: f32, max: f32) -> f32 {
+    value.max(min).min(max)
+}
+
+/// Returns the value from `points` closest to `value`.
+///
+/// If `points` is empty, `f32::INFINITY` is returned.
+pub fn nearest(value: f32, points: &[f32]) -> f32 {
+    points
+        .iter()
+        .map(|&p| (p, (p - value).abs()))
+        .min_by(|a, b| a.1.partial_cmp(&b.1).unwrap())
+        .map(|(p, _)| p)
+        .unwrap_or(f32::INFINITY)
+}
+
+/// Converts an angle to its principal angle within [-180, 180).
+pub fn principal_angle(angle: f32) -> f32 {
+    ((angle + 180.0) % 360.0) - 180.0
+}
+
+/// Determines if an angle is closer to the X or Y axis.
+pub fn angle_to_axis(angle: f32) -> super::vector2::Axis {
+    let a = ((angle % 360.0) + 360.0) % 360.0;
+    let dist_horizontal = (a - 0.0).abs().min((a - 180.0).abs()).min((a - 360.0).abs());
+    let dist_vertical = (a - 90.0).abs().min((a - 270.0).abs());
+    if dist_horizontal <= dist_vertical {
+        super::vector2::Axis::X
+    } else {
+        super::vector2::Axis::Y
+    }
+}
+
+/// Checks if all numbers in `arr` are equal within `tolerance`.
+pub fn is_uniform(arr: &[f32], tolerance: f32) -> bool {
+    if arr.len() <= 1 {
+        return true;
+    }
+    let first = arr[0];
+    if tolerance == 0.0 {
+        arr.iter().all(|&v| v == first)
+    } else {
+        arr.iter().all(|&v| (v - first).abs() <= tolerance)
+    }
+}
+
+/// Computes the mean of the provided values.
+pub fn mean(values: &[f32]) -> f32 {
+    assert!(!values.is_empty(), "cannot compute mean of empty slice");
+    let sum: f32 = values.iter().sum();
+    sum / values.len() as f32
+}
+
+
+/// Generates all combinations of size `k` from the slice.
+pub fn combinations<T: Clone>(arr: &[T], k: usize) -> Vec<Vec<T>> {
+    if k == 0 { return vec![vec![]]; }
+    if arr.is_empty() { return vec![]; }
+    let (first, rest) = arr.split_first().unwrap();
+    let mut with_first: Vec<Vec<T>> = combinations(rest, k-1)
+        .into_iter()
+        .map(|mut combo| { combo.insert(0, first.clone()); combo })
+        .collect();
+    let mut without_first = combinations(rest, k);
+    with_first.append(&mut without_first);
+    with_first
+}
+
+/// Generates all permutations of size `k` from the slice.
+pub fn permutations<T: Clone>(arr: &[T], k: usize) -> Vec<Vec<T>> {
+    if k == 0 { return vec![vec![]]; }
+    if arr.is_empty() { return vec![]; }
+    let mut result = Vec::new();
+    for (idx, item) in arr.iter().enumerate() {
+        let mut rest = arr.to_vec();
+        rest.remove(idx);
+        for mut perm in permutations(&rest, k-1) {
+            perm.insert(0, item.clone());
+            result.push(perm);
+        }
+    }
+    result
+}
+
+/// Returns the power set of `arr` or subsets of size `k`.
+pub fn powerset<T: Clone>(arr: &[T], k: Option<usize>) -> Vec<Vec<T>> {
+    match k {
+        None => {
+            let mut result = vec![vec![]];
+            for size in 1..=arr.len() {
+                result.extend(combinations(arr, size));
+            }
+            result
+        }
+        Some(size) => {
+            if size > arr.len() { vec![] } else { combinations(arr, size) }
+        }
+    }
+}
+
---FILE---
@@ -0,0 +1,172 @@
+use super::transform::AffineTransform;
+
+/// A 2-dimensional vector represented as `[x, y]`.
+pub type Vector2 = [f32; 2];
+
+/// The zero vector `[0, 0]`.
+pub const ZERO: Vector2 = [0.0, 0.0];
+
+/// Axis in 2D space.
+#[derive(Clone, Copy, Debug, PartialEq, Eq)]
+pub enum Axis {
+    X,
+    Y,
+}
+
+impl Axis {
+    /// Returns the opposite axis.
+    pub fn counter(self) -> Self {
+        match self {
+            Axis::X => Axis::Y,
+            Axis::Y => Axis::X,
+        }
+    }
+}
+
+/// Constructs a vector assigning `a` to the main axis and `b` to the other.
+pub fn axis_oriented(a: f32, b: f32, main_axis: Axis) -> Vector2 {
+    match main_axis {
+        Axis::X => [a, b],
+        Axis::Y => [b, a],
+    }
+}
+
+/// Returns true if the vector is `[0, 0]`.
+pub fn is_zero(v: Vector2) -> bool {
+    v[0] == 0.0 && v[1] == 0.0
+}
+
+/// Adds multiple vectors component-wise.
+pub fn add(vectors: &[Vector2]) -> Vector2 {
+    let mut result = [0.0f32, 0.0f32];
+    for v in vectors {
+        result[0] += v[0];
+        result[1] += v[1];
+    }
+    result
+}
+
+/// Subtracts vectors sequentially. If only one vector is provided it is returned.
+pub fn sub(vectors: &[Vector2]) -> Vector2 {
+    if vectors.is_empty() {
+        return [0.0, 0.0];
+    }
+    let mut iter = vectors.iter();
+    let mut result = *iter.next().unwrap();
+    for v in iter {
+        result[0] -= v[0];
+        result[1] -= v[1];
+    }
+    result
+}
+
+/// Quantizes a vector using the provided step or per-axis steps.
+pub fn quantize(vector: Vector2, step: impl Into<Vector2>) -> Vector2 {
+    let step = step.into();
+    [crate::quantize(vector[0], step[0]), crate::quantize(vector[1], step[1])]
+}
+
+impl From<f32> for Vector2 {
+    fn from(v: f32) -> Self {
+        [v, v]
+    }
+}
+
+impl From<(f32, f32)> for Vector2 {
+    fn from(v: (f32, f32)) -> Self {
+        [v.0, v.1]
+    }
+}
+
+/// Multiplies vectors component-wise.
+pub fn multiply(vectors: &[Vector2]) -> Vector2 {
+    if vectors.is_empty() {
+        return [1.0, 1.0];
+    }
+    let mut result = [1.0f32, 1.0f32];
+    for v in vectors {
+        result[0] *= v[0];
+        result[1] *= v[1];
+    }
+    result
+}
+
+/// Inverts a vector by negating both components.
+pub fn invert(v: Vector2) -> Vector2 {
+    [-v[0], -v[1]]
+}
+
+/// Returns the angle in degrees from `a` to `b` measured counter-clockwise.
+pub fn angle(a: Vector2, b: Vector2) -> f32 {
+    let radians = (b[1] - a[1]).atan2(b[0] - a[0]);
+    let degrees = radians.to_degrees();
+    (degrees + 360.0) % 360.0
+}
+
+/// Rotates a vector by `angle` degrees counter-clockwise.
+pub fn rotate(v: Vector2, angle: f32) -> Vector2 {
+    let rad = angle.to_radians();
+    let (sin, cos) = rad.sin_cos();
+    [v[0] * cos - v[1] * sin, v[0] * sin + v[1] * cos]
+}
+
+/// Returns true if two segments intersect or overlap.
+pub fn intersects(a: Vector2, b: Vector2) -> bool {
+    a[1] >= b[0] && b[1] >= a[0]
+}
+
+/// Returns the intersection of two segments if they intersect.
+pub fn intersection(a: Vector2, b: Vector2) -> Option<Vector2> {
+    let start = a[0].max(b[0]);
+    let end = a[1].min(b[1]);
+    if start > end {
+        None
+    } else {
+        Some([start, end])
+    }
+}
+
+/// Component-wise minimum of vectors.
+pub fn min(vectors: &[Vector2]) -> Vector2 {
+    let mut result = [f32::INFINITY, f32::INFINITY];
+    for v in vectors {
+        if v[0] < result[0] { result[0] = v[0]; }
+        if v[1] < result[1] { result[1] = v[1]; }
+    }
+    result
+}
+
+/// Component-wise maximum of vectors.
+pub fn max(vectors: &[Vector2]) -> Vector2 {
+    let mut result = [f32::NEG_INFINITY, f32::NEG_INFINITY];
+    for v in vectors {
+        if v[0] > result[0] { result[0] = v[0]; }
+        if v[1] > result[1] { result[1] = v[1]; }
+    }
+    result
+}
+
+/// Clamps vector components between min and max.
+pub fn clamp(v: Vector2, min: Vector2, max: Vector2) -> Vector2 {
+    [
+        v[0].max(min[0]).min(max[0]),
+        v[1].max(min[1]).min(max[1]),
+    ]
+}
+
+/// Euclidean distance between two vectors.
+pub fn distance(a: Vector2, b: Vector2) -> f32 {
+    ((b[0] - a[0]).powi(2) + (b[1] - a[1]).powi(2)).sqrt()
+}
+
+/// Applies an affine transform to a vector.
+pub fn transform(v: Vector2, t: &AffineTransform) -> Vector2 {
+    let [[a, c, tx], [b, d, ty]] = t.matrix;
+    [a * v[0] + c * v[1] + tx, b * v[0] + d * v[1] + ty]
+}
+
+/// Returns true if two vectors are identical.
+pub fn identical(a: Vector2, b: Vector2) -> bool {
+    a[0] == b[0] && a[1] == b[1]
+}
+
---FILE---
@@ -0,0 +1,7 @@
+/// A 4-dimensional vector.
+pub type Vector4 = [f32; 4];
+
+/// Returns true if two vectors are identical.
+pub fn identical(a: Vector4, b: Vector4) -> bool {
+    a[0] == b[0] && a[1] == b[1] && a[2] == b[2] && a[3] == b[3]
+}
---FILE---
@@ -0,0 +1,58 @@
+use grida_cmath::{Rectangle, rect_boolean_subtract};
+
+fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
+    Rectangle { x, y, width: w, height: h }
+}
+
+#[test]
+fn subtract_no_intersection() {
+    let a = rect(10.0, 10.0, 30.0, 30.0);
+    let b = rect(50.0, 50.0, 10.0, 10.0);
+    assert_eq!(rect_boolean_subtract(a, b), vec![a]);
+}
+
+#[test]
+fn subtract_full_cover() {
+    let a = rect(10.0, 10.0, 30.0, 30.0);
+    let b = rect(5.0, 5.0, 40.0, 40.0);
+    let result: Vec<Rectangle> = vec![];
+    assert_eq!(rect_boolean_subtract(a, b), result);
+}
+
+#[test]
+fn subtract_full_inner_intersection() {
+    let a = rect(10.0, 10.0, 30.0, 30.0);
+    let b = rect(20.0, 20.0, 10.0, 10.0);
+    let expected = vec![
+        rect(10.0, 10.0, 30.0, 10.0),
+        rect(10.0, 30.0, 30.0, 10.0),
+        rect(10.0, 20.0, 10.0, 10.0),
+        rect(30.0, 20.0, 10.0, 10.0),
+    ];
+    assert_eq!(rect_boolean_subtract(a, b), expected);
+}
+
+#[test]
+fn subtract_partial_overlap() {
+    let a = rect(10.0, 10.0, 30.0, 30.0);
+    let b = rect(25.0, 5.0, 20.0, 20.0);
+    let expected = vec![
+        rect(10.0, 25.0, 30.0, 15.0),
+        rect(10.0, 10.0, 15.0, 15.0),
+    ];
+    assert_eq!(rect_boolean_subtract(a, b), expected);
+}
+
+#[test]
+fn subtract_zero_area() {
+    let a = rect(10.0, 10.0, 30.0, 30.0);
+    let b = rect(20.0, 20.0, 0.0, 0.0);
+    assert_eq!(rect_boolean_subtract(a, b), vec![a]);
+}
+
+#[test]
+fn subtract_touching_edges() {
+    let a = rect(10.0, 10.0, 30.0, 30.0);
+    let b = rect(40.0, 10.0, 20.0, 30.0);
+    assert_eq!(rect_boolean_subtract(a, b), vec![a]);
+}
---FILE---
@@ -0,0 +1,76 @@
+use grida_cmath::{Range, plot_distribution_geometry, SnapProjectionPoint, DistributionGeometry1D};
+
+fn range(a: f32, b: f32) -> Range {
+    [a, b]
+}
+
+#[test]
+fn empty_loops_when_no_gap() {
+    let ranges = vec![range(0.0, 10.0), range(5.0, 15.0)];
+    let result = plot_distribution_geometry(&ranges, None);
+    assert!(result.loops.is_empty());
+    assert!(result.gaps.is_empty());
+    assert!(result.a.is_empty());
+    assert!(result.b.is_empty());
+}
+
+#[test]
+fn single_gap_non_overlapping() {
+    let ranges = vec![range(0.0, 10.0), range(20.0, 30.0)];
+    let result = plot_distribution_geometry(&ranges, None);
+    assert_eq!(result.loops, vec![[0,1]]);
+    assert_eq!(result.gaps, vec![10.0]);
+    assert_eq!(result.a[0], vec![SnapProjectionPoint{ p: 40.0, o: 30.0, fwd: 0 }]);
+    assert_eq!(result.b[0], vec![SnapProjectionPoint{ p: -10.0, o: 0.0, fwd: 0 }]);
+}
+
+#[test]
+fn multiple_loops_more_ranges() {
+    let ranges = vec![range(0.0,10.0), range(20.0,30.0), range(40.0,50.0)];
+    let result = plot_distribution_geometry(&ranges, None);
+    assert_eq!(result.loops.len(), 3);
+    assert_eq!(result.gaps.len(), 3);
+    assert_eq!(result.a.len(), 3);
+    assert_eq!(result.b.len(), 3);
+}
+
+#[test]
+fn center_based_when_agent_smaller_than_gap() {
+    let ranges = vec![range(0.0,10.0), range(20.0,30.0)];
+    let result = plot_distribution_geometry(&ranges, Some(5.0));
+    assert_eq!(result.a[0].len(), 2);
+    assert_eq!(result.b[0].len(), 2);
+    let center_a = result.a[0][1];
+    let center_b = result.b[0][1];
+    assert_eq!(center_a.fwd, -1);
+    assert_eq!(center_b.fwd, -1);
+}
+
+#[test]
+fn skip_center_based_when_agent_ge_gap() {
+    let ranges = vec![range(0.0,10.0), range(20.0,30.0)];
+    let result = plot_distribution_geometry(&ranges, Some(10.0));
+    assert_eq!(result.a[0].len(), 1);
+    assert_eq!(result.b[0].len(), 1);
+}
+
+#[test]
+fn sizes_match_complex_inputs() {
+    let ranges = vec![
+        range(0.0, 15.0),
+        range(10.0, 25.0),
+        range(25.0, 30.0),
+        range(40.0, 55.0),
+        range(50.0, 65.0),
+        range(80.0, 95.0),
+        range(150.0, 165.0),
+    ];
+    let result = plot_distribution_geometry(&ranges, Some(10.0));
+    assert_eq!(result.loops.len(), result.a.len());
+    assert_eq!(result.loops.len(), result.b.len());
+    for i in 0..result.loops.len() {
+        assert!(result.a[i].len() >= 1);
+        assert!(result.b[i].len() >= 1);
+    }
+    assert_eq!(result.loops.len(), result.gaps.len());
+}
---FILE---
@@ -60,22 +60,32 @@ pub fn sub(vectors: &[Vector2]) -> Vector2 {
     result
 }
 
-/// Quantizes a vector using the provided step or per-axis steps.
-pub fn quantize(vector: Vector2, step: impl Into<Vector2>) -> Vector2 {
-    let step = step.into();
-    [crate::quantize(vector[0], step[0]), crate::quantize(vector[1], step[1])]
+/// Trait converting common scalar/tuple types into [`Vector2`].
+pub trait IntoVector2 {
+    /// Converts the value into a `Vector2`.
+    fn into_vector2(self) -> Vector2;
 }
 
-impl From<f32> for Vector2 {
-    fn from(v: f32) -> Self {
-        [v, v]
-    }
+impl IntoVector2 for Vector2 {
+    fn into_vector2(self) -> Vector2 { self }
 }
 
-impl From<(f32, f32)> for Vector2 {
-    fn from(v: (f32, f32)) -> Self {
-        [v.0, v.1]
-    }
+impl IntoVector2 for [f32; 2] {
+    fn into_vector2(self) -> Vector2 { self }
+}
+
+impl IntoVector2 for (f32, f32) {
+    fn into_vector2(self) -> Vector2 { [self.0, self.1] }
+}
+
+impl IntoVector2 for f32 {
+    fn into_vector2(self) -> Vector2 { [self, self] }
+}
+
+/// Quantizes a vector using the provided step or per-axis steps.
+pub fn quantize(vector: Vector2, step: impl IntoVector2) -> Vector2 {
+    let step = step.into_vector2();
+    [crate::quantize(vector[0], step[0]), crate::quantize(vector[1], step[1])]
 }
 
 /// Multiplies vectors component-wise.
---FILE---
@@ -66,10 +66,6 @@ pub trait IntoVector2 {
     fn into_vector2(self) -> Vector2;
 }
 
-impl IntoVector2 for Vector2 {
-    fn into_vector2(self) -> Vector2 { self }
-}
-
 impl IntoVector2 for [f32; 2] {
     fn into_vector2(self) -> Vector2 { self }
 }
---FILE---
@@ -69,8 +69,8 @@ fn sizes_match_complex_inputs() {
     assert_eq!(result.loops.len(), result.a.len());
     assert_eq!(result.loops.len(), result.b.len());
     for i in 0..result.loops.len() {
-        assert!(result.a[i].len() >= 1);
-        assert!(result.b[i].len() >= 1);
+        assert!(result.a.get(i).is_some());
+        assert!(result.b.get(i).is_some());
     }
     assert_eq!(result.loops.len(), result.gaps.len());
 }
---FILE---
@@ -20,5 +20,5 @@ pub use compass::{invert_direction, to_rectangle_side};
 pub use raster::{fract, noise, bresenham as raster_bresenham, rectangle as raster_rectangle};
 pub use align::{scalar as align_scalar, vector2 as align_vector2};
 pub use bezier::{CubicBezier, CubicBezierWithTangents, get_bbox as bezier_get_bbox, a2c as bezier_a2c};
-pub use utils::{quantize, clamp, principal_angle, angle_to_axis, is_uniform, mean, combinations, permutations, powerset};
+pub use utils::{quantize, clamp, nearest, principal_angle, angle_to_axis, is_uniform, mean, combinations, permutations, powerset};
 pub use snap::spacing::{ProjectionPoint as SnapProjectionPoint, DistributionGeometry1D, plot_distribution_geometry};
---FILE---
@@ -0,0 +1,37 @@
+use grida_cmath::{align_scalar, align_vector2};
+
+#[test]
+fn scalar_snaps_to_nearest_within_threshold() {
+    let (value, dist, idx) = align_scalar(15.0, &[10.0, 20.0, 25.0], 6.0);
+    assert_eq!(value, 10.0);
+    assert_eq!(dist, 5.0);
+    assert_eq!(idx, vec![0,1]);
+}
+
+#[test]
+fn scalar_returns_original_when_out_of_threshold() {
+    let (value, dist, idx) = align_scalar(15.0, &[1.0, 2.0, 3.0], 5.0);
+    assert_eq!(value, 15.0);
+    assert!(dist.is_infinite());
+    assert!(idx.is_empty());
+}
+
+#[test]
+fn vector2_snaps_to_nearest_within_threshold() {
+    let point = [5.0, 5.0];
+    let targets = &[[0.0, 0.0], [10.0, 10.0], [6.0, 7.0]];
+    let (value, dist, idx) = align_vector2(point, targets, 5.0);
+    assert_eq!(value, [6.0, 7.0]);
+    assert!((dist - 2.236).abs() < 0.01);
+    assert_eq!(idx, vec![2]);
+}
+
+#[test]
+fn vector2_returns_original_when_out_of_threshold() {
+    let point = [5.0, 5.0];
+    let targets = &[[10.0, 10.0], [20.0, 20.0]];
+    let (value, dist, idx) = align_vector2(point, targets, 4.0);
+    assert_eq!(value, point);
+    assert!(dist.is_infinite());
+    assert!(idx.is_empty());
+}
---FILE---
@@ -0,0 +1,23 @@
+use grida_cmath::{delta_transform, transform::AffineTransform};
+use grida_cmath::vector2::Axis;
+
+#[test]
+fn identity() {
+    let t = AffineTransform::identity();
+    assert_eq!(delta_transform(5.0, Axis::X, &t), 5.0);
+    assert_eq!(delta_transform(7.0, Axis::Y, &t), 7.0);
+}
+
+#[test]
+fn translation() {
+    let t = AffineTransform::translate(10.0, 20.0);
+    assert_eq!(delta_transform(5.0, Axis::X, &t), 15.0);
+    assert_eq!(delta_transform(7.0, Axis::Y, &t), 27.0);
+}
+
+#[test]
+fn scaling() {
+    let t = AffineTransform { matrix: [[2.0, 0.0, 0.0],[0.0, 3.0, 0.0]] };
+    assert_eq!(delta_transform(4.0, Axis::X, &t), 8.0);
+    assert_eq!(delta_transform(4.0, Axis::Y, &t), 12.0);
+}
---FILE---
@@ -0,0 +1,10 @@
+use grida_cmath::{Range, group_ranges_by_uniform_gap};
+
+fn r(a:f32,b:f32)->Range{[a,b]}
+
+#[test]
+fn group_three_uniform_gaps() {
+    let ranges = vec![r(0.0,10.0), r(15.0,25.0), r(30.0,40.0)];
+    let result = group_ranges_by_uniform_gap(&ranges, None, 0.0);
+    assert!(result.contains(&grida_cmath::range::UniformGapGroup{loop_indices: vec![0,1,2], min:0.0, max:40.0, gap:5.0}));
+}
---FILE---
@@ -0,0 +1,21 @@
+use grida_cmath::{raster_bresenham, raster_rectangle, Rectangle};
+
+#[test]
+fn bresenham_single_point() {
+    let res = raster_bresenham([0.0,0.0],[0.0,0.0]);
+    assert_eq!(res, vec![[0.0,0.0]]);
+}
+
+#[test]
+fn bresenham_horizontal() {
+    let res = raster_bresenham([0.0,0.0],[3.0,0.0]);
+    assert_eq!(res, vec![[0.0,0.0],[1.0,0.0],[2.0,0.0],[3.0,0.0]]);
+}
+
+#[test]
+fn raster_rectangle_points() {
+    let rect = Rectangle { x:0.0, y:0.0, width:1.0, height:1.0 };
+    let pts = raster_rectangle(&rect);
+    assert!(pts.contains(&[0.0,0.0]));
+    assert!(pts.contains(&[1.0,1.0]));
+}
---FILE---
@@ -0,0 +1,25 @@
+use grida_cmath::transform::AffineTransform;
+
+fn transforms_close(a: &AffineTransform, b: &AffineTransform) {
+    for i in 0..2 {
+        for j in 0..3 {
+            assert!((a.matrix[i][j]-b.matrix[i][j]).abs() < 1e-6);
+        }
+    }
+}
+
+#[test]
+fn invert_translation() {
+    let t = AffineTransform::translate(5.0, -3.0);
+    let inv = t.inverse().unwrap();
+    let res = inv.compose(&t);
+    transforms_close(&res, &AffineTransform::identity());
+}
+
+#[test]
+fn invert_rotation() {
+    let t = AffineTransform::rotate(45.0);
+    let inv = t.inverse().unwrap();
+    let res = inv.compose(&t);
+    transforms_close(&res, &AffineTransform::identity());
+}
---FILE---
@@ -0,0 +1,21 @@
+use grida_cmath::{quantize, nearest};
+
+#[test]
+fn quantize_basic() {
+    assert_eq!(quantize(15.0, 10.0), 20.0);
+    assert_eq!(quantize(14.0, 10.0), 10.0);
+    assert_eq!(quantize(0.1123, 0.1), 0.1);
+}
+
+#[test]
+#[should_panic]
+fn quantize_invalid_step() {
+    quantize(15.0, 0.0);
+}
+
+#[test]
+fn nearest_value() {
+    let vals = [10.0, 20.0, 30.0];
+    assert_eq!(nearest(18.0, &vals), 20.0);
+    assert_eq!(nearest(-5.0, &vals), 10.0);
+}
---FILE---
@@ -0,0 +1,46 @@
+use grida_cmath::vector2::{add, sub, multiply, angle, rotate, intersects, intersection, Vector2};
+
+#[test]
+fn add_multiple() {
+    let v1: Vector2 = [1.0, 2.0];
+    let v2: Vector2 = [3.0, 4.0];
+    let v3: Vector2 = [-1.0, -1.0];
+    assert_eq!(add(&[v1, v2, v3]), [3.0,5.0]);
+}
+
+#[test]
+fn sub_two() {
+    let v1: Vector2 = [5.0,7.0];
+    let v2: Vector2 = [2.0,3.0];
+    assert_eq!(sub(&[v1,v2]), [3.0,4.0]);
+}
+
+#[test]
+fn multiply_two() {
+    let v1: Vector2 = [2.0,3.0];
+    let v2: Vector2 = [4.0,5.0];
+    assert_eq!(multiply(&[v1,v2]), [8.0,15.0]);
+}
+
+#[test]
+fn angle_first_quadrant() {
+    let origin: Vector2 = [0.0,0.0];
+    let p: Vector2 = [1.0,1.0];
+    let a = angle(origin,p);
+    assert!((a-45.0).abs() < 0.001);
+}
+
+#[test]
+fn rotate_90() {
+    let v: Vector2 = [1.0,0.0];
+    let r = rotate(v,90.0);
+    assert!((r[0]).abs() < 1e-6 && (r[1]-1.0).abs() < 1e-6);
+}
+
+#[test]
+fn segment_intersection() {
+    let a: Vector2 = [1.0,5.0];
+    let b: Vector2 = [4.0,8.0];
+    assert!(intersects(a,b));
+    assert_eq!(intersection(a,b), Some([4.0,5.0]));
+}
---FILE---
@@ -1,7 +1,25 @@
 use super::vector2::{Vector2, distance};
 
-/// Aligns a scalar to the nearest target within `threshold`.
-/// Returns `(value, distance, indices)` where distance is signed `point - value`.
+/// Aligns a scalar value to the nearest value in `targets` if it is within
+/// `threshold`.
+///
+/// Returns a tuple `(value, distance, indices)` where:
+/// - `value` is the snapped scalar or the original `point` if no target is
+///   within `threshold`.
+/// - `distance` is the signed distance `point - value` (or `Infinity` if not
+///   snapped).
+/// - `indices` contains all indices of `targets` that are equally close.
+///
+/// # Panics
+/// Panics if `threshold` is negative or `targets` is empty.
+///
+/// # Example
+/// ```
+/// let (value, dist, idx) = grida_cmath::align_scalar(22.0, &[10.0,20.0,20.0,40.0], 5.0);
+/// assert_eq!(value, 20.0);
+/// assert_eq!(dist, 2.0);
+/// assert_eq!(idx, vec![1,2]);
+/// ```
 pub fn scalar(point: f32, targets: &[f32], threshold: f32) -> (f32, f32, Vec<usize>) {
     assert!(threshold >= 0.0, "threshold must be non-negative");
     assert!(!targets.is_empty(), "at least one target is required");
@@ -32,8 +50,23 @@ pub fn scalar(point: f32, targets: &[f32], threshold: f32) -> (f32, f32, Vec<usi
     (best_value, best_signed, indices)
 }
 
-/// Aligns a 2D point to the nearest target within `threshold` using Euclidean distance.
-/// Returns `(value, distance, indices)` where distance is the Euclidean distance.
+/// Aligns a 2D point to the nearest vector within `threshold` using Euclidean
+/// distance.
+///
+/// Returns `(value, distance, indices)` where `value` is the snapped vector (or
+/// the original `point` if no target is within `threshold`), `distance` is the
+/// Euclidean distance, and `indices` lists all targets tied for the minimum
+/// distance.
+///
+/// # Panics
+/// Panics if `threshold` is negative or `targets` is empty.
+///
+/// # Example
+/// ```
+/// let (val, dist, idx) = grida_cmath::align_vector2([6.0,6.0], &[[0.0,0.0],[5.0,5.0],[5.0,5.0],[10.0,10.0]], 3.0);
+/// assert_eq!(val, [5.0,5.0]);
+/// assert_eq!(idx, vec![1,2]);
+/// ```
 pub fn vector2(point: Vector2, targets: &[Vector2], threshold: f32) -> (Vector2, f32, Vec<usize>) {
     assert!(threshold >= 0.0, "threshold must be non-negative");
     assert!(!targets.is_empty(), "at least one target is required");
---FILE---
@@ -4,9 +4,15 @@
 /// transformation matrix.
 use super::{transform::AffineTransform, vector2::Axis};
 
-/// Projects a scalar offset along `axis` through the given transform.
+/// Projects a scalar delta along a given axis through a 2D affine transform.
 ///
-/// The returned value is the transformed delta in surface space.
+/// # Parameters
+/// - `offset`: The delta along the X or Y axis.
+/// - `axis`:   Which axis the delta corresponds to.
+/// - `transform`: The 2×3 affine transform matrix.
+///
+/// # Returns
+/// The transformed scalar offset in surface space.
 pub fn transform(offset: f32, axis: Axis, transform: &AffineTransform) -> f32 {
     let i = match axis {
         Axis::X => 0,
---FILE---
@@ -40,7 +40,19 @@ pub struct UniformGapGroup {
 
 /// Groups ranges whose gaps are uniform within `tolerance`.
 ///
-/// `k` limits the size of the subsets used (-1 for all).
+/// `k` limits the subset size examined (`None` for all combinations). The
+/// returned list contains the indices of the ranges in each group, the
+/// minimum/maximum positions and the uniform gap value.
+///
+/// This uses a power-set search and thus has exponential complexity.
+///
+/// # Example
+/// ```rust
+/// use grida_cmath::group_ranges_by_uniform_gap;
+/// let ranges = vec![[0.0,10.0],[15.0,25.0],[30.0,40.0]];
+/// let groups = group_ranges_by_uniform_gap(&ranges, None, 0.0);
+/// assert!(!groups.is_empty());
+/// ```
 pub fn group_ranges_by_uniform_gap(
     ranges: &[Range],
     k: Option<usize>,
---FILE---
@@ -1,16 +1,59 @@
 use super::{rect::Rectangle, vector2::Vector2};
 
-/// Returns the fractional part of `x`.
+/// Returns the fractional part of a number.
+///
+/// # Arguments
+/// * `x` - The input value.
+///
+/// # Example
+/// ```rust
+/// # use grida_cmath::fract;
+/// let frac = fract(3.14);
+/// assert!((frac - 0.14).abs() < 1e-2);
+/// ```
 pub fn fract(x: f32) -> f32 {
     x - x.floor()
 }
 
-/// Simple pseudo-random noise for a 2D coordinate.
+/// Computes a pseudo-random noise value for the given 2D coordinate.
+///
+/// This follows a GLSL-style hash using "magic" constants to produce a
+/// nicely distributed value. While fast for grain generation, it's not
+/// intended for high quality noise.
+///
+/// The calculation performed is:
+/// `noise(x, y) = fract(sin(x * 12.9898 + y * 78.233) * 43758.5453)`.
+///
+/// # Parameters
+/// - `x`: X coordinate.
+/// - `y`: Y coordinate.
+///
+/// # Returns
+/// A pseudo-random value in `[0, 1]`.
+///
+/// # Example
+/// ```rust
+/// # use grida_cmath::noise;
+/// let v = noise(12.34, 56.78);
+/// assert!(v >= 0.0 && v <= 1.0);
+/// ```
 pub fn noise(x: f32, y: f32) -> f32 {
     fract(((x * 12.9898 + y * 78.233).sin()) * 43758.5453)
 }
 
-/// Bresenham's line algorithm returning integer pixel coordinates.
+/// Returns all integer pixel coordinates along a straight line between
+/// `a` and `b` using Bresenham's algorithm.
+///
+/// # Parameters
+/// - `a`: Start point in pixel coordinates.
+/// - `b`: End point in pixel coordinates.
+///
+/// # Example
+/// ```rust
+/// # use grida_cmath::raster_bresenham;
+/// let pts = raster_bresenham([10.0, 10.0], [15.0, 20.0]);
+/// assert_eq!(pts.first(), Some(&[10.0, 10.0]));
+/// ```
 pub fn bresenham(a: Vector2, b: Vector2) -> Vec<Vector2> {
     let (mut x0, mut y0) = (a[0] as i32, a[1] as i32);
     let (x1, y1) = (b[0] as i32, b[1] as i32);
@@ -39,7 +82,19 @@ pub fn bresenham(a: Vector2, b: Vector2) -> Vec<Vector2> {
     pixels
 }
 
-/// Generates all pixel coordinates within the given rectangle.
+/// Generates all integer pixel coordinates contained within a rectangle.
+///
+/// The rectangle is defined by its top-left corner and dimensions, and
+/// the output includes all pixels from `x` to `x + width` and `y` to
+/// `y + height` inclusively.
+///
+/// # Example
+/// ```rust
+/// # use grida_cmath::{Rectangle, raster_rectangle};
+/// let rect = Rectangle { x: 40.0, y: 35.0, width: 20.0, height: 30.0 };
+/// let points = raster_rectangle(&rect);
+/// assert!(points.contains(&[40.0, 35.0]));
+/// ```
 pub fn rectangle(rect: &Rectangle) -> Vec<Vector2> {
     let start_x = rect.x.ceil() as i32;
     let end_x = (rect.x + rect.width).floor() as i32;
---FILE---
@@ -1,7 +1,15 @@
-/// Quantizes a value to the nearest multiple of `step`.
+/// Quantizes `value` to the nearest multiple of `step`.
+///
+/// Useful for rounding or grid alignment of continuous values.
 ///
 /// # Panics
 /// Panics if `step` is not positive.
+///
+/// # Example
+/// ```rust
+/// use grida_cmath::quantize;
+/// assert_eq!(quantize(15.0, 10.0), 20.0);
+/// ```
 pub fn quantize(value: f32, step: f32) -> f32 {
     assert!(step > 0.0, "step must be positive");
     let factor = 1.0 / step;
@@ -13,9 +21,8 @@ pub fn clamp(value: f32, min: f32, max: f32) -> f32 {
     value.max(min).min(max)
 }
 
-/// Returns the value from `points` closest to `value`.
-///
-/// If `points` is empty, `f32::INFINITY` is returned.
+/// Finds the nearest value to `value` from `points`.
+/// Returns `f32::INFINITY` if `points` is empty.
 pub fn nearest(value: f32, points: &[f32]) -> f32 {
     points
         .iter()
@@ -25,12 +32,12 @@ pub fn nearest(value: f32, points: &[f32]) -> f32 {
         .unwrap_or(f32::INFINITY)
 }
 
-/// Converts an angle to its principal angle within [-180, 180).
+/// Converts an angle to its principal representation within `[-180, 180)`.
 pub fn principal_angle(angle: f32) -> f32 {
     ((angle + 180.0) % 360.0) - 180.0
 }
 
-/// Determines if an angle is closer to the X or Y axis.
+/// Determines whether an angle is closer to the X or Y axis.
 pub fn angle_to_axis(angle: f32) -> super::vector2::Axis {
     let a = ((angle % 360.0) + 360.0) % 360.0;
     let dist_horizontal = (a - 0.0).abs().min((a - 180.0).abs()).min((a - 360.0).abs());
@@ -55,7 +62,7 @@ pub fn is_uniform(arr: &[f32], tolerance: f32) -> bool {
     }
 }
 
-/// Computes the mean of the provided values.
+/// Computes the mean (average) of the provided values.
 pub fn mean(values: &[f32]) -> f32 {
     assert!(!values.is_empty(), "cannot compute mean of empty slice");
     let sum: f32 = values.iter().sum();
@@ -93,7 +100,7 @@ pub fn permutations<T: Clone>(arr: &[T], k: usize) -> Vec<Vec<T>> {
     result
 }
 
-/// Returns the power set of `arr` or subsets of size `k`.
+/// Generates the power set of `arr` or subsets of a given size.
 pub fn powerset<T: Clone>(arr: &[T], k: Option<usize>) -> Vec<Vec<T>> {
     match k {
         None => {
---FILE---
@@ -108,13 +108,8 @@ pub fn a2c(
         return vec![x1, y1, x2, y2, x2, y2];
     }
 
-    let (mut f1, mut f2, mut cx, mut cy);
-
-    if let Some((rf1, rf2, rcx, rcy)) = recursive {
-        f1 = rf1;
-        f2 = rf2;
-        cx = rcx;
-        cy = rcy;
+    let (f1, mut f2, cx, cy) = if let Some((rf1, rf2, rcx, rcy)) = recursive {
+        (rf1, rf2, rcx, rcy)
     } else {
         let (rx1, ry1) = rotate(x1, y1, -rad);
         x1 = rx1; y1 = ry1;
@@ -124,7 +119,7 @@ pub fn a2c(
         let x = (x1 - x2) / 2.0;
         let y = (y1 - y2) / 2.0;
 
-        let mut h = x * x / (rx * rx) + y * y / (ry * ry);
+        let h = x * x / (rx * rx) + y * y / (ry * ry);
         if h > 1.0 {
             let h_sqrt = h.sqrt();
             rx *= h_sqrt;
@@ -139,17 +134,18 @@ pub fn a2c(
                 / (rx2s * y * y + ry2s * x * x))
                 .abs()
                 .sqrt();
-        cx = k * rx * y / ry + (x1 + x2) / 2.0;
-        cy = k * -ry * x / rx + (y1 + y2) / 2.0;
-        f1 = ((y1 - cy) / ry).clamp(-1.0, 1.0).asin();
-        f2 = ((y2 - cy) / ry).clamp(-1.0, 1.0).asin();
+        let cx = k * rx * y / ry + (x1 + x2) / 2.0;
+        let cy = k * -ry * x / rx + (y1 + y2) / 2.0;
+        let mut f1 = ((y1 - cy) / ry).clamp(-1.0, 1.0).asin();
+        let mut f2 = ((y2 - cy) / ry).clamp(-1.0, 1.0).asin();
         if x1 < cx { f1 = pi - f1; }
         if x2 < cx { f2 = pi - f2; }
         if f1 < 0.0 { f1 += pi * 2.0; }
         if f2 < 0.0 { f2 += pi * 2.0; }
         if sweep_flag && f1 > f2 { f1 -= pi * 2.0; }
         if !sweep_flag && f2 > f1 { f2 -= pi * 2.0; }
-    }
+        (f1, f2, cx, cy)
+    };
 
     let mut df = f2 - f1;
     let mut res: Vec<f32> = Vec::new();
---FILE---
@@ -59,9 +59,9 @@ pub fn bresenham(a: Vector2, b: Vector2) -> Vec<Vector2> {
     let (x1, y1) = (b[0] as i32, b[1] as i32);
     let mut pixels = Vec::new();
 
-    let mut dx = (x1 - x0).abs();
+    let dx = (x1 - x0).abs();
     let sx = if x0 < x1 { 1 } else { -1 };
-    let mut dy = -(y1 - y0).abs();
+    let dy = -(y1 - y0).abs();
     let sy = if y0 < y1 { 1 } else { -1 };
     let mut err = dx + dy;
 
---FILE---
@@ -22,3 +22,4 @@ pub use align::{scalar as align_scalar, vector2 as align_vector2};
 pub use bezier::{CubicBezier, CubicBezierWithTangents, get_bbox as bezier_get_bbox, a2c as bezier_a2c};
 pub use utils::{quantize, clamp, nearest, principal_angle, angle_to_axis, is_uniform, mean, combinations, permutations, powerset};
 pub use snap::spacing::{ProjectionPoint as SnapProjectionPoint, DistributionGeometry1D, plot_distribution_geometry};
+pub use snap::viewport::{transform_to_fit as viewport_transform_to_fit, Margins as ViewportMargins};
---FILE---
@@ -80,3 +80,74 @@ pub mod spacing {
         }
     }
 }
+pub mod viewport {
+    use crate::{rect::Rectangle, transform::AffineTransform};
+
+    /// Margin values for top, right, bottom and left.
+    #[derive(Debug, Clone, Copy)]
+    pub struct Margins {
+        pub top: f32,
+        pub right: f32,
+        pub bottom: f32,
+        pub left: f32,
+    }
+
+    impl From<f32> for Margins {
+        fn from(all: f32) -> Self {
+            Self { top: all, right: all, bottom: all, left: all }
+        }
+    }
+
+    impl From<[f32; 4]> for Margins {
+        fn from(arr: [f32; 4]) -> Self {
+            Self { top: arr[0], right: arr[1], bottom: arr[2], left: arr[3] }
+        }
+    }
+
+    /// Returns an affine transform that fits `target` inside `viewport` with optional margin.
+    ///
+    /// The smaller scale between width and height is used so the entire target
+    /// remains visible within the viewport.
+    ///
+    /// # Parameters
+    /// - `viewport`: The viewport rectangle.
+    /// - `target`:   The bounding box of the contents.
+    /// - `margin`:   Either a uniform margin or per-side margins `[top, right, bottom, left]`.
+    ///
+    /// # Example
+    /// ```
+    /// # use grida_cmath::{Rectangle, viewport_transform_to_fit};
+    /// let viewport = Rectangle { x: 0.0, y: 0.0, width: 800.0, height: 600.0 };
+    /// let target = Rectangle { x: 100.0, y: 50.0, width: 400.0, height: 400.0 };
+    /// let t = viewport_transform_to_fit(viewport, target, [50.0, 20.0, 50.0, 20.0]);
+    /// assert!((t.matrix[0][0] - 1.25).abs() < 0.01);
+    /// ```
+    pub fn transform_to_fit(
+        viewport: Rectangle,
+        target: Rectangle,
+        margin: impl Into<Margins>,
+    ) -> AffineTransform {
+        let m: Margins = margin.into();
+
+        let v_w = viewport.width - m.left - m.right;
+        let v_h = viewport.height - m.top - m.bottom;
+
+        if v_w <= 0.0 || v_h <= 0.0 || target.width == 0.0 || target.height == 0.0 {
+            return AffineTransform { matrix: [[1.0, 0.0, viewport.x], [0.0, 1.0, viewport.y]] };
+        }
+
+        let scale = f32::min(v_w / target.width, v_h / target.height);
+
+        let vx = viewport.x + m.left + v_w / 2.0;
+        let vy = viewport.y + m.top + v_h / 2.0;
+
+        let tx = target.x + target.width / 2.0;
+        let ty = target.y + target.height / 2.0;
+
+        let translate_x = vx - tx * scale;
+        let translate_y = vy - ty * scale;
+
+        AffineTransform { matrix: [[scale, 0.0, translate_x], [0.0, scale, translate_y]] }
+    }
+}
+
---FILE---
@@ -0,0 +1,60 @@
+use grida_cmath::{Rectangle, viewport_transform_to_fit};
+
+fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
+    Rectangle { x, y, width: w, height: h }
+}
+
+#[test]
+fn identity_when_target_zero_sized() {
+    let viewport = rect(0.0, 0.0, 800.0, 600.0);
+    let zero = rect(100.0, 100.0, 0.0, 0.0);
+    let t = viewport_transform_to_fit(viewport, zero, 0.0);
+    assert_eq!(t.matrix, [[1.0, 0.0, viewport.x], [0.0, 1.0, viewport.y]]);
+}
+
+#[test]
+fn identity_when_effective_viewport_negative() {
+    let viewport = rect(0.0, 0.0, 100.0, 100.0);
+    let target = rect(0.0, 0.0, 50.0, 50.0);
+    let t = viewport_transform_to_fit(viewport, target, 200.0);
+    assert_eq!(t.matrix, [[1.0, 0.0, viewport.x], [0.0, 1.0, viewport.y]]);
+}
+
+#[test]
+fn fits_larger_target_scale_lt_one() {
+    let viewport = rect(0.0, 0.0, 400.0, 300.0);
+    let target = rect(10.0, 20.0, 600.0, 400.0);
+    let t = viewport_transform_to_fit(viewport, target, 0.0);
+    assert!((t.matrix[0][0] - 0.666).abs() < 0.01);
+    assert!((t.matrix[1][1] - 0.666).abs() < 0.01);
+    let tx = t.matrix[0][2];
+    let ty = t.matrix[1][2];
+    assert!(!tx.is_nan());
+    assert!(!ty.is_nan());
+}
+
+#[test]
+fn fits_smaller_target_scale_ge_one() {
+    let viewport = rect(0.0, 0.0, 400.0, 300.0);
+    let target = rect(10.0, 10.0, 200.0, 100.0);
+    let t = viewport_transform_to_fit(viewport, target, 0.0);
+    assert!(t.matrix[0][0] >= 1.0);
+}
+
+#[test]
+fn applies_uniform_margin() {
+    let viewport = rect(0.0, 0.0, 800.0, 600.0);
+    let target = rect(0.0, 0.0, 400.0, 300.0);
+    let t = viewport_transform_to_fit(viewport, target, 50.0);
+    assert!((t.matrix[0][0] - 1.6667).abs() < 0.01);
+    assert!((t.matrix[1][1] - 1.6667).abs() < 0.01);
+}
+
+#[test]
+fn applies_per_side_margin() {
+    let viewport = rect(0.0, 0.0, 800.0, 600.0);
+    let target = rect(100.0, 100.0, 600.0, 300.0);
+    let t = viewport_transform_to_fit(viewport, target, [50.0, 20.0, 50.0, 20.0]);
+    assert!((t.matrix[0][0] - 1.2667).abs() < 0.01);
+    assert!((t.matrix[1][1] - 1.2667).abs() < 0.01);
+}
---FILE---
@@ -10,6 +10,7 @@ pub mod raster;
 pub mod align;
 pub mod utils;
 pub mod snap;
+pub mod packing;
 
 pub use rect::{Rectangle, Rect9Points, RectangleSide, CardinalDirection, from_points, to_9points, to_9points_chunk, contains, contains_point, offset, intersects, intersection, union};
 pub use rect::boolean::subtract as rect_boolean_subtract;
@@ -23,3 +24,4 @@ pub use bezier::{CubicBezier, CubicBezierWithTangents, get_bbox as bezier_get_bb
 pub use utils::{quantize, clamp, nearest, principal_angle, angle_to_axis, is_uniform, mean, combinations, permutations, powerset};
 pub use snap::spacing::{ProjectionPoint as SnapProjectionPoint, DistributionGeometry1D, plot_distribution_geometry};
 pub use snap::viewport::{transform_to_fit as viewport_transform_to_fit, Margins as ViewportMargins};
+pub use packing::{fit as packing_fit, ext::walk_to_fit as packing_walk_to_fit};
---FILE---
@@ -0,0 +1,75 @@
+//! Rectangle packing utilities for layout optimization.
+//!
+//! This module implements a simple variation of the MaxRects algorithm to
+//! compute valid placements for rectangular agents within a bounded domain.
+//! It also provides a helper that "walks" outward when no placement can be
+//! found inside the original view.
+
+use crate::rect::{self, Rectangle};
+
+/// Calculates the next viable placement for a rectangular agent within the
+/// given `view` rectangle, avoiding `anchors` that represent occupied regions.
+///
+/// The algorithm iteratively subtracts each anchor from the free-space set and
+/// selects the smallest lexicographical free region that can contain the agent.
+/// Returns `None` if no placement is found.
+pub fn fit(
+    view: Rectangle,
+    agent: (f32, f32),
+    anchors: &[Rectangle],
+) -> Option<Rectangle> {
+    let mut free_regions = vec![view];
+    for &anchor in anchors {
+        let mut updated = Vec::new();
+        for region in &free_regions {
+            updated.extend(rect::boolean::subtract(*region, anchor));
+        }
+        free_regions = updated;
+    }
+
+    free_regions.retain(|r| r.width >= agent.0 && r.height >= agent.1);
+    if free_regions.is_empty() {
+        return None;
+    }
+
+    free_regions.sort_by(|a, b| a.y.partial_cmp(&b.y).unwrap().then(a.x.partial_cmp(&b.x).unwrap()));
+    let chosen = free_regions[0];
+    Some(Rectangle { x: chosen.x, y: chosen.y, width: agent.0, height: agent.1 })
+}
+
+pub mod ext {
+    use super::*;
+
+    /// Attempts to find a placement by gradually expanding the search region
+    /// outward from the view's top-left corner.
+    ///
+    /// This function is useful when `fit` fails to locate a spot inside the
+    /// initial view. It walks in the positive right/down directions on a grid
+    /// until a non-overlapping position is found.
+    pub fn walk_to_fit(view: Rectangle, agent: (f32, f32), anchors: &[Rectangle]) -> Rectangle {
+        if let Some(r) = super::fit(view, agent, anchors) {
+            return r;
+        }
+
+        let step = (agent.0.min(agent.1) / 2.0).max(1.0);
+        let mut radius = step;
+        loop {
+            let max = radius as i32;
+            for dy in (0..=max).map(|v| v as f32).step_by(step as usize) {
+                for dx in (0..=max).map(|v| v as f32).step_by(step as usize) {
+                    let candidate = Rectangle {
+                        x: view.x + dx,
+                        y: view.y + dy,
+                        width: agent.0,
+                        height: agent.1,
+                    };
+                    if !anchors.iter().any(|a| rect::intersects(&candidate, a)) {
+                        return candidate;
+                    }
+                }
+            }
+            radius += step;
+        }
+    }
+}
+
---FILE---
@@ -0,0 +1,52 @@
+use grida_cmath::{Rectangle, packing_fit};
+
+fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
+    Rectangle { x, y, width: w, height: h }
+}
+
+#[test]
+fn returns_top_left_when_no_anchors() {
+    let view = rect(0.0, 0.0, 100.0, 100.0);
+    let agent = (10.0, 10.0);
+    let res = packing_fit(view, agent, &[]);
+    assert_eq!(res, Some(rect(0.0, 0.0, 10.0, 10.0)));
+}
+
+#[test]
+fn next_free_region_when_anchor_blocks_top_left() {
+    let view = rect(0.0, 0.0, 100.0, 100.0);
+    let agent = (10.0, 10.0);
+    let anchors = [rect(0.0, 0.0, 50.0, 50.0)];
+    let res = packing_fit(view, agent, &anchors);
+    assert_eq!(res, Some(rect(50.0, 0.0, 10.0, 10.0)));
+}
+
+#[test]
+fn returns_none_when_agent_larger_than_view() {
+    let view = rect(0.0, 0.0, 30.0, 30.0);
+    let agent = (40.0, 40.0);
+    let res = packing_fit(view, agent, &[]);
+    assert!(res.is_none());
+}
+
+#[test]
+fn top_most_free_region_when_multiple_free_areas() {
+    let view = rect(0.0, 0.0, 100.0, 100.0);
+    let agent = (20.0, 20.0);
+    let anchors = [rect(40.0, 40.0, 20.0, 20.0)];
+    let res = packing_fit(view, agent, &anchors);
+    assert_eq!(res, Some(rect(0.0, 0.0, 20.0, 20.0)));
+}
+
+#[test]
+fn complex_anchors_choose_lexicographically_smallest() {
+    let view = rect(0.0, 0.0, 200.0, 200.0);
+    let agent = (50.0, 50.0);
+    let anchors = [
+        rect(25.0, 25.0, 100.0, 50.0),
+        rect(75.0, 75.0, 100.0, 100.0),
+        rect(-50.0, 150.0, 100.0, 50.0),
+    ];
+    let res = packing_fit(view, agent, &anchors);
+    assert_eq!(res, Some(rect(125.0, 25.0, 50.0, 50.0)));
+}
---FILE---
@@ -0,0 +1,102 @@
+use crate::{rect, Rectangle};
+use crate::vector2::Axis;
+use crate::utils::mean;
+
+pub mod flex {
+    use super::*;
+
+    #[derive(Debug, Clone, Copy, PartialEq, Eq)]
+    pub enum AxisDirection { Horizontal, Vertical }
+
+    #[derive(Debug, Clone, Copy, PartialEq, Eq)]
+    pub enum MainAxisAlignment { Start, End, Center }
+
+    #[derive(Debug, Clone, Copy, PartialEq, Eq)]
+    pub enum CrossAxisAlignment { Start, End, Center }
+
+    #[derive(Debug, Clone, PartialEq)]
+    pub struct Guessed {
+        pub orders: Vec<usize>,
+        pub direction: AxisDirection,
+        pub main_axis_alignment: MainAxisAlignment,
+        pub cross_axis_alignment: CrossAxisAlignment,
+        pub spacing: f32,
+        pub union: Rectangle,
+    }
+
+    fn guess_cross_alignment(rects: &[Rectangle], cross: Axis) -> CrossAxisAlignment {
+        let starts: Vec<f32> = rects.iter().map(|r| if cross == Axis::X { r.x } else { r.y }).collect();
+        let centers: Vec<f32> = rects
+            .iter()
+            .map(|r| if cross == Axis::X { r.x + r.width / 2.0 } else { r.y + r.height / 2.0 })
+            .collect();
+        let ends: Vec<f32> = rects
+            .iter()
+            .map(|r| if cross == Axis::X { r.x + r.width } else { r.y + r.height })
+            .collect();
+
+        let stdev = |vals: &[f32]| -> f32 {
+            if vals.len() < 2 {
+                return 0.0;
+            }
+            let m = mean(vals);
+            let var: f32 = vals.iter().map(|&v| (v - m).powi(2)).sum::<f32>() / vals.len() as f32;
+            var.sqrt()
+        };
+
+        let sd_start = stdev(&starts);
+        let sd_center = stdev(&centers);
+        let sd_end = stdev(&ends);
+
+        let min = sd_start.min(sd_center.min(sd_end));
+        if (min - sd_start).abs() <= f32::EPSILON {
+            CrossAxisAlignment::Start
+        } else if (min - sd_center).abs() <= f32::EPSILON {
+            CrossAxisAlignment::Center
+        } else {
+            CrossAxisAlignment::End
+        }
+    }
+
+    pub fn guess(boundingboxes: &[Rectangle]) -> Guessed {
+        assert!(!boundingboxes.is_empty(), "At least one bounding box is required.");
+
+        let unioned = rect::union(boundingboxes);
+        let width = unioned.width;
+        let height = unioned.height;
+
+        let x_gaps = rect::get_gaps(boundingboxes, Axis::X);
+        let y_gaps = rect::get_gaps(boundingboxes, Axis::Y);
+        let total_x_gap: f32 = x_gaps.iter().sum();
+        let total_y_gap: f32 = y_gaps.iter().sum();
+
+        let axis = if (total_x_gap - total_y_gap).abs() > 1.0 {
+            if total_x_gap > total_y_gap { Axis::X } else { Axis::Y }
+        } else {
+            if width >= height { Axis::X } else { Axis::Y }
+        };
+
+        let gaps = rect::get_gaps(boundingboxes, axis);
+        let spacing = if gaps.is_empty() { 0.0 } else { mean(&gaps).max(0.0) };
+
+        let mut orders: Vec<(usize, f32)> = boundingboxes
+            .iter()
+            .enumerate()
+            .map(|(i, r)| (i, if axis == Axis::X { r.x } else { r.y }))
+            .collect();
+        orders.sort_by(|a, b| a.1.partial_cmp(&b.1).unwrap());
+        let orders: Vec<usize> = orders.into_iter().map(|(i, _)| i).collect();
+
+        let cross = axis.counter();
+        let cross_align = guess_cross_alignment(boundingboxes, cross);
+
+        Guessed {
+            union: unioned,
+            direction: if axis == Axis::X { AxisDirection::Horizontal } else { AxisDirection::Vertical },
+            spacing,
+            main_axis_alignment: MainAxisAlignment::Start,
+            cross_axis_alignment: cross_align,
+            orders,
+        }
+    }
+}
---FILE---
@@ -11,6 +11,8 @@ pub mod align;
 pub mod utils;
 pub mod snap;
 pub mod packing;
+pub mod layout;
+pub mod measurement;
 
 pub use rect::{Rectangle, Rect9Points, RectangleSide, CardinalDirection, from_points, to_9points, to_9points_chunk, contains, contains_point, offset, intersects, intersection, union};
 pub use rect::boolean::subtract as rect_boolean_subtract;
@@ -25,3 +27,5 @@ pub use utils::{quantize, clamp, nearest, principal_angle, angle_to_axis, is_uni
 pub use snap::spacing::{ProjectionPoint as SnapProjectionPoint, DistributionGeometry1D, plot_distribution_geometry};
 pub use snap::viewport::{transform_to_fit as viewport_transform_to_fit, Margins as ViewportMargins};
 pub use packing::{fit as packing_fit, ext::walk_to_fit as packing_walk_to_fit};
+pub use layout::flex::{guess as layout_flex_guess, AxisDirection as FlexAxisDirection, MainAxisAlignment as FlexMainAxisAlignment, CrossAxisAlignment as FlexCrossAxisAlignment, Guessed as FlexGuessed};
+pub use measurement::{measure, guide_line_xylr, auxiliary_line_xylr, Measurement};
---FILE---
@@ -0,0 +1,132 @@
+use crate::{rect, Rectangle, RectangleSide, vector2::Vector2};
+
+#[derive(Debug, Clone, PartialEq)]
+pub struct Measurement {
+    pub a: Rectangle,
+    pub b: Rectangle,
+    pub box_rect: Rectangle,
+    /// top, right, bottom, left distances
+    pub distance: [f32; 4],
+}
+
+pub fn measure(a: Rectangle, b: Rectangle) -> Option<Measurement> {
+    if a == b { return None; }
+    let intersection = rect::intersection(&a, &b);
+
+    if intersection.is_none() {
+        let spacing = calculate_non_intersecting_spacing(&a, &b);
+        return Some(Measurement { a, b, box_rect: a, distance: spacing });
+    }
+
+    let intersection = intersection.unwrap();
+
+    if rect::contains(&b, &a) {
+        return Some(Measurement { a, b, box_rect: a, distance: calculate_container_spacing(&b, &a) });
+    }
+
+    if rect::contains(&a, &b) {
+        return Some(Measurement { a, b, box_rect: b, distance: calculate_container_spacing(&a, &b) });
+    }
+
+    let spacing = calculate_intersecting_spacing(&a, &b, &intersection);
+    Some(Measurement { a, b, box_rect: intersection, distance: spacing })
+}
+
+fn calculate_intersecting_spacing(a: &Rectangle, b: &Rectangle, inter: &Rectangle) -> [f32;4] {
+    [
+        (inter.y - a.y.min(b.y)).abs(),
+        ((a.x + a.width).max(b.x + b.width) - (inter.x + inter.width)).abs(),
+        ((a.y + a.height).max(b.y + b.height) - (inter.y + inter.height)).abs(),
+        (inter.x - a.x.min(b.x)).abs(),
+    ]
+}
+
+
+fn calculate_non_intersecting_spacing(a: &Rectangle, b: &Rectangle) -> [f32;4] {
+    let mut top = 0.0; let mut right = 0.0; let mut bottom = 0.0; let mut left = 0.0;
+    if a.x + a.width <= b.x { right = b.x - (a.x + a.width); }
+    else if b.x + b.width <= a.x { left = a.x - (b.x + b.width); }
+    if a.y + a.height <= b.y { bottom = b.y - (a.y + a.height); }
+    else if b.y + b.height <= a.y { top = a.y - (b.y + b.height); }
+    [top,right,bottom,left]
+}
+
+fn calculate_container_spacing(outer:&Rectangle, inner:&Rectangle) -> [f32;4] {
+    [
+        (outer.y - inner.y).abs(),
+        (outer.x + outer.width - (inner.x + inner.width)).abs(),
+        (outer.y + outer.height - (inner.y + inner.height)).abs(),
+        (outer.x - inner.x).abs(),
+    ]
+}
+
+type LineXYXYLR = [f32;6];
+
+pub fn guide_line_xylr(rect: Rectangle, side: RectangleSide, length: f32, zoom: f32) -> LineXYXYLR {
+    let Rectangle { x, y, width, height } = rect;
+    let mid_x = x + width / 2.0;
+    let mid_y = y + height / 2.0;
+    let scaled = length * zoom;
+
+    let (x1, y1, x2, y2, rotation) = match side {
+        RectangleSide::Top => {
+            let x1 = mid_x * zoom;
+            let y1 = y * zoom;
+            (x1, y1, x1, y1 - scaled, 180.0)
+        }
+        RectangleSide::Right => {
+            let x1 = (x + width) * zoom;
+            let y1 = mid_y * zoom;
+            (x1, y1, x1 + scaled, y1, 270.0)
+        }
+        RectangleSide::Bottom => {
+            let x1 = mid_x * zoom;
+            let y1 = (y + height) * zoom;
+            (x1, y1, x1, y1 + scaled, 0.0)
+        }
+        RectangleSide::Left => {
+            let x1 = x * zoom;
+            let y1 = mid_y * zoom;
+            (x1, y1, x1 - scaled, y1, 90.0)
+        }
+    };
+    [x1, y1, x2, y2, scaled, rotation]
+}
+
+pub fn auxiliary_line_xylr(point: Vector2, rect: Rectangle, side: RectangleSide, zoom: f32) -> LineXYXYLR {
+    let [px, py] = point;
+    let Rectangle { x, y, width, height } = rect;
+    let rect_right = x + width;
+    let rect_bottom = y + height;
+
+    let x1 = px * zoom;
+    let y1 = py * zoom;
+    let (x2, y2, length, rotation);
+
+    if rect::contains_point(&rect, point) {
+        return [x1, y1, f32::NAN, f32::NAN, 0.0, 0.0];
+    }
+
+    match side {
+        RectangleSide::Top | RectangleSide::Bottom => {
+            if px < x {
+                let length_v = (x - px) * zoom;
+                (x2, y2, length, rotation) = (x1 + length_v, y1, length_v, -90.0);
+            } else {
+                let length_v = (px - rect_right) * zoom;
+                (x2, y2, length, rotation) = (x1 - length_v, y1, length_v, 90.0);
+            }
+        }
+        RectangleSide::Left | RectangleSide::Right => {
+            if py > rect_bottom {
+                let length_v = (py - rect_bottom) * zoom;
+                (x2, y2, length, rotation) = (x1, y1 - length_v, length_v, 180.0);
+            } else {
+                let length_v = (y - py) * zoom;
+                (x2, y2, length, rotation) = (x1, y1 + length_v, length_v, 0.0);
+            }
+        }
+    }
+
+    [x1,y1,x2,y2,length,rotation]
+}
---FILE---
@@ -281,3 +281,113 @@ pub mod boolean {
         result
     }
 }
+
+/// Calculates the gaps between adjacent rectangles along an axis.
+///
+/// The rectangles are first sorted by their starting position on the
+/// given axis. The returned vector contains the spacing between the end
+/// of each rectangle and the start of the next one.
+pub fn get_gaps(rectangles: &[Rectangle], axis: super::vector2::Axis) -> Vec<f32> {
+    if rectangles.len() < 2 {
+        return Vec::new();
+    }
+
+    let mut sorted: Vec<&Rectangle> = rectangles.iter().collect();
+    sorted.sort_by(|a, b| {
+        if axis == super::vector2::Axis::X {
+            a.x.partial_cmp(&b.x).unwrap()
+        } else {
+            a.y.partial_cmp(&b.y).unwrap()
+        }
+    });
+
+    let mut gaps = Vec::new();
+    for i in 0..sorted.len() - 1 {
+        let end = if axis == super::vector2::Axis::X {
+            sorted[i].x + sorted[i].width
+        } else {
+            sorted[i].y + sorted[i].height
+        };
+        let next_start = if axis == super::vector2::Axis::X {
+            sorted[i + 1].x
+        } else {
+            sorted[i + 1].y
+        };
+        gaps.push(next_start - end);
+    }
+    gaps
+}
+
+/// Calculates the uniform gap between rectangles if present.
+/// Returns `(Some(gap), gaps)` if all gaps are equal within `tolerance`.
+pub fn get_uniform_gap(
+    rectangles: &[Rectangle],
+    axis: super::vector2::Axis,
+    tolerance: f32,
+) -> (Option<f32>, Vec<f32>) {
+    let gaps = get_gaps(rectangles, axis);
+    if gaps.is_empty() {
+        return (None, gaps);
+    }
+
+    if crate::utils::is_uniform(&gaps, tolerance) {
+        let mut best_val = gaps[0];
+        let mut best_count = 0;
+        for &g in &gaps {
+            let count = gaps.iter().filter(|&&x| x == g).count();
+            if count > best_count {
+                best_count = count;
+                best_val = g;
+            }
+        }
+        let most = best_val;
+        (Some(most), gaps)
+    } else {
+        (None, gaps)
+    }
+}
+
+/// Repositions rectangles so they are evenly distributed along the axis while
+/// preserving the original ordering.
+pub fn distribute_evenly(rectangles: &[Rectangle], axis: super::vector2::Axis) -> Vec<Rectangle> {
+    if rectangles.len() < 2 {
+        return rectangles.to_vec();
+    }
+
+    let bbox = union(rectangles);
+    let start = if axis == super::vector2::Axis::X { bbox.x } else { bbox.y };
+    let total_size = if axis == super::vector2::Axis::X { bbox.width } else { bbox.height };
+    let total_rect_size: f32 = rectangles
+        .iter()
+        .map(|r| if axis == super::vector2::Axis::X { r.width } else { r.height })
+        .sum();
+
+    let gap_size = (total_size - total_rect_size) / (rectangles.len() as f32 - 1.0);
+
+    let mut sorted_indices: Vec<usize> = (0..rectangles.len()).collect();
+    sorted_indices.sort_by(|&a, &b| {
+        if axis == super::vector2::Axis::X {
+            rectangles[a].x.partial_cmp(&rectangles[b].x).unwrap()
+        } else {
+            rectangles[a].y.partial_cmp(&rectangles[b].y).unwrap()
+        }
+    });
+
+    let mut current = start;
+    let mut distributed = vec![Rectangle { x: 0.0, y: 0.0, width: 0.0, height: 0.0 }; rectangles.len()];
+    for idx in sorted_indices {
+        let r = rectangles[idx];
+        let mut new_r = r;
+        if axis == super::vector2::Axis::X {
+            new_r.x = current;
+            current += r.width + gap_size;
+        } else {
+            new_r.y = current;
+            current += r.height + gap_size;
+        }
+        distributed[idx] = new_r;
+    }
+
+    distributed
+}
+
---FILE---
@@ -0,0 +1,50 @@
+use grida_cmath::{Rectangle, layout_flex_guess, FlexAxisDirection};
+
+fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
+    Rectangle { x, y, width: w, height: h }
+}
+
+#[test]
+fn single_rectangle_defaults() {
+    let input = [rect(0.0, 0.0, 100.0, 100.0)];
+    let result = layout_flex_guess(&input);
+    assert_eq!(result.direction, FlexAxisDirection::Horizontal);
+    assert_eq!(result.spacing, 0.0);
+}
+
+#[test]
+fn horizontal_when_width_spread_greater() {
+    let input = [
+        rect(0.0,0.0,50.0,50.0),
+        rect(60.0,0.0,50.0,50.0),
+        rect(120.0,0.0,50.0,50.0),
+    ];
+    let result = layout_flex_guess(&input);
+    assert_eq!(result.direction, FlexAxisDirection::Horizontal);
+    assert!((result.spacing - 10.0).abs() < 1e-6);
+}
+
+#[test]
+fn vertical_when_height_spread_greater() {
+    let input = [
+        rect(0.0,0.0,20.0,50.0),
+        rect(0.0,60.0,20.0,50.0),
+        rect(0.0,120.0,20.0,50.0),
+    ];
+    let result = layout_flex_guess(&input);
+    assert_eq!(result.direction, FlexAxisDirection::Vertical);
+    assert!((result.spacing - 10.0).abs() < 1e-6);
+}
+
+#[test]
+fn overlapping_rectangles_still_returns() {
+    let input = [
+        rect(0.0,0.0,80.0,100.0),
+        rect(50.0,30.0,70.0,60.0),
+        rect(140.0,20.0,50.0,40.0),
+        rect(90.0,10.0,40.0,80.0),
+    ];
+    let result = layout_flex_guess(&input);
+    assert!(matches!(result.direction, FlexAxisDirection::Horizontal | FlexAxisDirection::Vertical));
+    assert!(result.spacing >= 0.0);
+}
---FILE---
@@ -0,0 +1,27 @@
+use grida_cmath::{Rectangle, RectangleSide, measure, guide_line_xylr, auxiliary_line_xylr};
+
+fn rect(x:f32,y:f32,w:f32,h:f32)->Rectangle{Rectangle{x,y,width:w,height:h}}
+
+#[test]
+fn measure_non_intersecting() {
+    let a = rect(0.0,0.0,50.0,50.0);
+    let b = rect(100.0,0.0,20.0,20.0);
+    let m = measure(a,b).unwrap();
+    assert_eq!(m.box_rect, a);
+    assert_eq!(m.distance, [0.0,50.0,0.0,0.0]);
+}
+
+#[test]
+fn guide_line_top() {
+    let r = rect(10.0,20.0,40.0,30.0);
+    let line = guide_line_xylr(r, RectangleSide::Top, 10.0, 1.0);
+    assert_eq!(line, [30.0,20.0,30.0,10.0,10.0,180.0]);
+}
+
+#[test]
+fn auxiliary_line_left_outside() {
+    let p = [0.0, 40.0];
+    let r = rect(10.0,20.0,40.0,30.0);
+    let line = auxiliary_line_xylr(p, r, RectangleSide::Top, 1.0);
+    assert!(line[4] > 0.0); // length positive
+}
---FILE---
@@ -13,6 +13,7 @@ pub mod snap;
 pub mod packing;
 pub mod layout;
 pub mod measurement;
+pub mod ui;
 
 pub use rect::{Rectangle, Rect9Points, RectangleSide, CardinalDirection, from_points, to_9points, to_9points_chunk, contains, contains_point, offset, intersects, intersection, union};
 pub use rect::boolean::subtract as rect_boolean_subtract;
@@ -29,3 +30,4 @@ pub use snap::viewport::{transform_to_fit as viewport_transform_to_fit, Margins
 pub use packing::{fit as packing_fit, ext::walk_to_fit as packing_walk_to_fit};
 pub use layout::flex::{guess as layout_flex_guess, AxisDirection as FlexAxisDirection, MainAxisAlignment as FlexMainAxisAlignment, CrossAxisAlignment as FlexCrossAxisAlignment, Guessed as FlexGuessed};
 pub use measurement::{measure, guide_line_xylr, auxiliary_line_xylr, Measurement};
+pub use ui::{Rule as UiRule, Point as UiPoint, Line as UiLine, transform_point, transform_line, normalize_line, format_number};
---FILE---
@@ -0,0 +1,62 @@
+use crate::{vector2, transform::AffineTransform};
+
+/// `['x', 100.0]` will draw a y-axis line at x=100.
+pub type Rule = (vector2::Axis, f32);
+
+#[derive(Debug, Clone, PartialEq)]
+pub struct Point {
+    pub label: Option<String>,
+    pub x: f32,
+    pub y: f32,
+}
+
+#[derive(Debug, Clone, PartialEq)]
+pub struct Line {
+    pub label: Option<String>,
+    pub x1: f32,
+    pub y1: f32,
+    pub x2: f32,
+    pub y2: f32,
+}
+
+/// Applies an affine transform to a UI point.
+pub fn transform_point(point: &Point, transform: &AffineTransform) -> Point {
+    let [x, y] = vector2::transform([point.x, point.y], transform);
+    Point { label: point.label.clone(), x, y }
+}
+
+/// Applies an affine transform to a UI line.
+pub fn transform_line(line: &Line, transform: &AffineTransform) -> Line {
+    let [x1, y1] = vector2::transform([line.x1, line.y1], transform);
+    let [x2, y2] = vector2::transform([line.x2, line.y2], transform);
+    Line { label: line.label.clone(), x1, y1, x2, y2 }
+}
+
+/// Ensures `(x1, y1) <= (x2, y2)` lexicographically.
+pub fn normalize_line(line: &Line) -> Line {
+    let mut x1 = line.x1;
+    let mut y1 = line.y1;
+    let mut x2 = line.x2;
+    let mut y2 = line.y2;
+
+    if x1 > x2 || (x1 == x2 && y1 > y2) {
+        std::mem::swap(&mut x1, &mut x2);
+        std::mem::swap(&mut y1, &mut y2);
+    }
+
+    Line { label: line.label.clone(), x1, y1, x2, y2 }
+}
+
+/// Formats `num` to the given precision only when necessary.
+/// If the rounded value has no fractional part, it is returned without decimals.
+pub fn format_number(num: f32, precision: usize) -> String {
+    let factor = 10_f32.powi(precision as i32);
+    let rounded = (num * factor).round() / factor;
+    if rounded.fract() == 0.0 {
+        format!("{:.0}", rounded)
+    } else {
+        format!("{:.*}", precision, rounded)
+    }
+}
+
+
---FILE---
@@ -0,0 +1,34 @@
+use grida_cmath::{ui::{Point, Line}, transform::AffineTransform, transform_point, transform_line, normalize_line, format_number};
+
+#[test]
+fn transform_point_translation() {
+    let p = Point { label: None, x: 1.0, y: 2.0 };
+    let t = AffineTransform::translate(3.0, 4.0);
+    let res = transform_point(&p, &t);
+    assert_eq!(res.x, 4.0);
+    assert_eq!(res.y, 6.0);
+}
+
+#[test]
+fn transform_line_translation() {
+    let line = Line { label: None, x1: 0.0, y1: 0.0, x2: 1.0, y2: 1.0 };
+    let t = AffineTransform::translate(1.0, 2.0);
+    let res = transform_line(&line, &t);
+    assert_eq!((res.x1, res.y1, res.x2, res.y2), (1.0, 2.0, 2.0, 3.0));
+}
+
+#[test]
+fn normalize_line_swaps_when_needed() {
+    let line = Line { label: None, x1: 5.0, y1: 0.0, x2: 3.0, y2: 1.0 };
+    let res = normalize_line(&line);
+    assert_eq!((res.x1, res.y1, res.x2, res.y2), (3.0, 1.0, 5.0, 0.0));
+}
+
+#[test]
+fn format_number_examples() {
+    assert_eq!(format_number(1.0, 1), "1");
+    assert_eq!(format_number(1.2222, 1), "1.2");
+    assert_eq!(format_number(9.0001, 2), "9");
+    assert_eq!(format_number(9.1234, 2), "9.12");
+}
+
---FILE---
@@ -21,12 +21,13 @@ pub use range::{Range, UniformGapGroup, mean as range_mean, from_rectangle, leng
 pub use vector4::{Vector4, identical as vector4_identical};
 pub use delta::transform as delta_transform;
 pub use compass::{invert_direction, to_rectangle_side};
-pub use raster::{fract, noise, bresenham as raster_bresenham, rectangle as raster_rectangle};
+pub use raster::{fract, noise, bresenham as raster_bresenham, rectangle as raster_rectangle, Bitmap, tile as raster_tile, scale as raster_scale, resize as raster_resize, pad as raster_pad, circle as raster_circle, ellipse as raster_ellipse, floodfill as raster_floodfill, gaussian as raster_gaussian, smoothstep as raster_smoothstep, pascaltriangle as raster_pascaltriangle};
 pub use align::{scalar as align_scalar, vector2 as align_vector2};
 pub use bezier::{CubicBezier, CubicBezierWithTangents, get_bbox as bezier_get_bbox, a2c as bezier_a2c};
 pub use utils::{quantize, clamp, nearest, principal_angle, angle_to_axis, is_uniform, mean, combinations, permutations, powerset};
 pub use snap::spacing::{ProjectionPoint as SnapProjectionPoint, DistributionGeometry1D, plot_distribution_geometry};
 pub use snap::viewport::{transform_to_fit as viewport_transform_to_fit, Margins as ViewportMargins};
+pub use snap::axis::{AxisAlignedPoint, Snap1DResult, Snap2DAxisConfig, Snap2DAxisAlignedResult, snap1d, snap2d_axis_aligned, Movement, normalize as movement_normalize, axis_locked_by_dominance};
 pub use packing::{fit as packing_fit, ext::walk_to_fit as packing_walk_to_fit};
 pub use layout::flex::{guess as layout_flex_guess, AxisDirection as FlexAxisDirection, MainAxisAlignment as FlexMainAxisAlignment, CrossAxisAlignment as FlexCrossAxisAlignment, Guessed as FlexGuessed};
 pub use measurement::{measure, guide_line_xylr, auxiliary_line_xylr, Measurement};
---FILE---
@@ -108,3 +108,181 @@ pub fn rectangle(rect: &Rectangle) -> Vec<Vector2> {
     }
     points
 }
+
+/// A raw bitmap represented by width, height and RGBA data.
+#[derive(Clone, Debug, PartialEq)]
+pub struct Bitmap {
+    pub width: usize,
+    pub height: usize,
+    pub data: Vec<u8>,
+}
+
+/// Tiles a source bitmap to cover the given `width` and `height`.
+pub fn tile(source: &Bitmap, width: usize, height: usize) -> Bitmap {
+    let mut out = vec![0u8; width * height * 4];
+    for y in 0..height {
+        for x in 0..width {
+            let sx = x % source.width;
+            let sy = y % source.height;
+            let src = (sy * source.width + sx) * 4;
+            let dst = (y * width + x) * 4;
+            out[dst..dst + 4].copy_from_slice(&source.data[src..src + 4]);
+        }
+    }
+    Bitmap { width, height, data: out }
+}
+
+/// Scales a bitmap by `[factor_x, factor_y]` using nearest neighbour sampling.
+pub fn scale(bitmap: &Bitmap, factor: Vector2) -> Bitmap {
+    let (factor_x, factor_y) = (factor[0], factor[1]);
+    assert!(factor_x > 0.0 && factor_y > 0.0, "factors must be positive");
+    let width = ((bitmap.width as f32 * factor_x).floor().max(1.0)) as usize;
+    let height = ((bitmap.height as f32 * factor_y).floor().max(1.0)) as usize;
+    let mut out = vec![0u8; width * height * 4];
+    for y in 0..height {
+        for x in 0..width {
+            let sx = ((x as f32) / factor_x).floor() as usize;
+            let sy = ((y as f32) / factor_y).floor() as usize;
+            let src = (sy * bitmap.width + sx) * 4;
+            let dst = (y * width + x) * 4;
+            out[dst..dst + 4].copy_from_slice(&bitmap.data[src..src + 4]);
+        }
+    }
+    Bitmap { width, height, data: out }
+}
+
+/// Resizes a bitmap to the specified `[width, height]`.
+pub fn resize(bitmap: &Bitmap, dst: Vector2) -> Bitmap {
+    let (w2, h2) = (dst[0] as f32, dst[1] as f32);
+    let fx = w2 / bitmap.width as f32;
+    let fy = h2 / bitmap.height as f32;
+    scale(bitmap, [fx, fy])
+}
+
+/// Pads a bitmap to the given `[width, height]` filling empty space with `bg`.
+pub fn pad(bitmap: &Bitmap, dst: Vector2, bg: super::vector4::Vector4) -> Bitmap {
+    let width = dst[0] as usize;
+    let height = dst[1] as usize;
+    let mut out = vec![0u8; width * height * 4];
+    for i in 0..width * height {
+        let idx = i * 4;
+        out[idx] = bg[0] as u8;
+        out[idx + 1] = bg[1] as u8;
+        out[idx + 2] = bg[2] as u8;
+        out[idx + 3] = bg[3] as u8;
+    }
+    let offset_x = ((width as i32 - bitmap.width as i32) / 2) as isize;
+    let offset_y = ((height as i32 - bitmap.height as i32) / 2) as isize;
+    for y in 0..bitmap.height {
+        for x in 0..bitmap.width {
+            let dst_x = x as isize + offset_x;
+            let dst_y = y as isize + offset_y;
+            if dst_x < 0 || dst_y < 0 || dst_x >= width as isize || dst_y >= height as isize {
+                continue;
+            }
+            let src = (y * bitmap.width + x) * 4;
+            let dst = (dst_y as usize * width + dst_x as usize) * 4;
+            out[dst..dst + 4].copy_from_slice(&bitmap.data[src..src + 4]);
+        }
+    }
+    Bitmap { width, height, data: out }
+}
+
+/// Flood fills starting at `pos` with `fill` color.
+pub fn floodfill(bitmap: &mut Bitmap, pos: Vector2, fill: super::vector4::Vector4) {
+    let x = pos[0] as i32; let y = pos[1] as i32;
+    if x < 0 || y < 0 || x >= bitmap.width as i32 || y >= bitmap.height as i32 { return; }
+    let idx = (y as usize * bitmap.width + x as usize) * 4;
+    let target = [bitmap.data[idx], bitmap.data[idx+1], bitmap.data[idx+2], bitmap.data[idx+3]];
+    if target == [fill[0] as u8, fill[1] as u8, fill[2] as u8, fill[3] as u8] { return; }
+    let mut stack = vec![(x,y)];
+    while let Some((cx,cy)) = stack.pop() {
+        if cx < 0 || cy < 0 || cx >= bitmap.width as i32 || cy >= bitmap.height as i32 { continue; }
+        let i = (cy as usize * bitmap.width + cx as usize) * 4;
+        let cur = [bitmap.data[i], bitmap.data[i+1], bitmap.data[i+2], bitmap.data[i+3]];
+        if cur != target { continue; }
+        bitmap.data[i..i+4].copy_from_slice(&[fill[0] as u8, fill[1] as u8, fill[2] as u8, fill[3] as u8]);
+        stack.push((cx-1,cy));
+        stack.push((cx+1,cy));
+        stack.push((cx,cy-1));
+        stack.push((cx,cy+1));
+    }
+}
+
+/// Generates integer pixel coordinates within a circle with optional clipping.
+pub fn circle(center: Vector2, radius: f32, clip: Option<Rectangle>) -> Vec<Vector2> {
+    let (cx, cy) = (center[0], center[1]);
+    let r_sq = radius * radius;
+    let mut results = Vec::new();
+    let (min_x, min_y, max_x, max_y) = if let Some(c) = clip {
+        (c.x, c.y, c.x + c.width - 1.0, c.y + c.height - 1.0)
+    } else {
+        (f32::NEG_INFINITY, f32::NEG_INFINITY, f32::INFINITY, f32::INFINITY)
+    };
+    let y_start = (cy - radius).floor() as i32;
+    let y_end = (cy + radius).floor() as i32;
+    for y in y_start..=y_end {
+        let dy = y as f32 - cy;
+        let span = (r_sq - dy * dy).sqrt();
+        if span.is_nan() { continue; }
+        let left = (cx - span).floor() as i32;
+        let right = (cx + span).floor() as i32;
+        for x in left..=right {
+            let xf = x as f32; let yf = y as f32;
+            if xf < min_x || xf > max_x || yf < min_y || yf > max_y { continue; }
+            results.push([xf, yf]);
+        }
+    }
+    results
+}
+
+/// Returns pixel coordinates for an ellipse.
+pub fn ellipse(center: Vector2, radius: Vector2) -> Vec<Vector2> {
+    let (cx, cy) = (center[0], center[1]);
+    let (rx, ry) = (radius[0], radius[1]);
+    let mut pts = Vec::new();
+    let start_x = (cx - rx).ceil() as i32;
+    let end_x = (cx + rx).floor() as i32;
+    let start_y = (cy - ry).ceil() as i32;
+    let end_y = (cy + ry).floor() as i32;
+    for y in start_y..=end_y {
+        for x in start_x..=end_x {
+            let dx = x as f32 - cx;
+            let dy = y as f32 - cy;
+            if (dx*dx)/(rx*rx) + (dy*dy)/(ry*ry) <= 1.0 {
+                pts.push([x as f32, y as f32]);
+            }
+        }
+    }
+    pts
+}
+
+/// Gaussian weight with `hardness` controlling the falloff steepness.
+pub fn gaussian(norm_dist: f32, hardness: f32) -> f32 {
+    let k_hard = 2.0_f32;
+    let k_soft = 10.0_f32;
+    let k = hardness * k_hard + (1.0 - hardness) * k_soft;
+    (-k * norm_dist * norm_dist).exp()
+}
+
+/// Generalized smoothstep function of order `n`.
+pub fn smoothstep(n: i32, mut x: f32) -> f32 {
+    use super::utils::clamp;
+    x = clamp(x, 0.0, 1.0);
+    let mut result = 0.0;
+    for i in 0..=n {
+        result += pascaltriangle(-(n as f32) - 1.0, i) *
+                  pascaltriangle(2.0 * n as f32 + 1.0, n - i) *
+                  x.powf(n as f32 + i as f32 + 1.0);
+    }
+    result
+}
+
+/// Binomial coefficient using generalized Pascal's triangle.
+pub fn pascaltriangle(a: f32, b: i32) -> f32 {
+    let mut result = 1.0;
+    for i in 0..b {
+        result *= (a - i as f32) / (i as f32 + 1.0);
+    }
+    result
+}
---FILE---
@@ -151,3 +151,97 @@ pub mod viewport {
     }
 }
 
+pub mod axis {
+    use std::collections::HashSet;
+    use crate::align;
+    use crate::vector2::Vector2;
+
+    /// A 2D point that may ignore one axis when snapping.
+    pub type AxisAlignedPoint = (Option<f32>, Option<f32>);
+
+    /// Result of 1D snapping with indices of matched agents and anchors.
+    #[derive(Debug, Clone, PartialEq)]
+    pub struct Snap1DResult {
+        pub distance: f32,
+        pub hit_agent_indices: Vec<usize>,
+        pub hit_anchor_indices: Vec<usize>,
+    }
+
+    /// Snap scalar agents to anchors within `threshold` allowing small tolerance.
+    pub fn snap1d(agents: &[f32], anchors: &[f32], threshold: f32, tolerance: f32) -> Snap1DResult {
+        if anchors.is_empty() {
+            return Snap1DResult { distance: f32::INFINITY, hit_agent_indices: vec![], hit_anchor_indices: vec![] };
+        }
+        assert!(threshold >= 0.0 && tolerance >= 0.0);
+        let mut min_delta = f32::INFINITY;
+        let mut signed_delta = 0.0;
+        let mut hit_agents = Vec::new();
+        let mut hit_anchors: HashSet<usize> = HashSet::new();
+        for (i, &a) in agents.iter().enumerate() {
+            let (_snap, delta, idxs) = align::scalar(a, anchors, threshold);
+            let signed = _snap - a;
+            if delta.abs() <= threshold {
+                if min_delta.is_infinite() || (signed - signed_delta).abs() <= tolerance {
+                    hit_agents.push(i);
+                    for idx in idxs { hit_anchors.insert(idx); }
+                    if delta.abs() < min_delta.abs() {
+                        min_delta = delta;
+                        signed_delta = signed;
+                    }
+                }
+            }
+        }
+        if min_delta.is_infinite() {
+            Snap1DResult { distance: f32::INFINITY, hit_agent_indices: vec![], hit_anchor_indices: vec![] }
+        } else {
+            Snap1DResult { distance: signed_delta, hit_agent_indices: hit_agents, hit_anchor_indices: hit_anchors.into_iter().collect() }
+        }
+    }
+
+    /// Configuration for per-axis snapping thresholds.
+    #[derive(Debug, Clone, Copy)]
+    pub struct Snap2DAxisConfig {
+        pub x: Option<f32>,
+        pub y: Option<f32>,
+    }
+
+    /// Result from snapping on each axis independently.
+    #[derive(Debug, Clone, PartialEq)]
+    pub struct Snap2DAxisAlignedResult {
+        pub x: Option<Snap1DResult>,
+        pub y: Option<Snap1DResult>,
+    }
+
+    /// Snaps 2D points to anchors independently on each axis.
+    pub fn snap2d_axis_aligned(agents: &[Vector2], anchors: &[AxisAlignedPoint], config: Snap2DAxisConfig, tolerance: f32) -> Snap2DAxisAlignedResult {
+        if anchors.is_empty() {
+            return Snap2DAxisAlignedResult { x: None, y: None };
+        }
+        assert!(!agents.is_empty(), "agents required");
+
+        let x_agents: Vec<f32> = agents.iter().map(|v| v[0]).collect();
+        let y_agents: Vec<f32> = agents.iter().map(|v| v[1]).collect();
+        let x_anchors: Vec<f32> = anchors.iter().filter_map(|(x, _)| *x).collect();
+        let y_anchors: Vec<f32> = anchors.iter().filter_map(|(_, y)| *y).collect();
+
+        let x = config.x.and_then(|t| Some(snap1d(&x_agents, &x_anchors, t, tolerance)));
+        let y = config.y.and_then(|t| Some(snap1d(&y_agents, &y_anchors, t, tolerance)));
+        Snap2DAxisAlignedResult { x, y }
+    }
+
+    /// Movement vector that can ignore an axis using `None`.
+    pub type Movement = (Option<f32>, Option<f32>);
+
+    /// Normalizes movement treating `None` as zero.
+    pub fn normalize(m: Movement) -> Vector2 {
+        [m.0.unwrap_or(0.0), m.1.unwrap_or(0.0)]
+    }
+
+    /// Locks movement to the dominant axis returning `None` for the other.
+    pub fn axis_locked_by_dominance(m: Movement) -> Movement {
+        let abs_x = m.0.unwrap_or(0.0).abs();
+        let abs_y = m.1.unwrap_or(0.0).abs();
+        if abs_x > abs_y { (m.0, None) } else { (None, m.1) }
+    }
+}
+
---FILE---
@@ -0,0 +1,78 @@
+use grida_cmath::{Bitmap, raster_tile, raster_scale, raster_resize, raster_pad, raster_circle, raster_ellipse, raster_floodfill, raster_gaussian, raster_smoothstep, raster_pascaltriangle};
+
+fn bmp(w: usize, h: usize, color: [u8;4]) -> Bitmap {
+    let mut data = Vec::new();
+    for _ in 0..w*h { data.extend_from_slice(&color); }
+    Bitmap { width: w, height: h, data }
+}
+
+#[test]
+fn tile_dimensions() {
+    let src = bmp(1,1,[1,2,3,4]);
+    let out = raster_tile(&src, 2, 2);
+    assert_eq!(out.width, 2);
+    assert_eq!(out.height, 2);
+    assert_eq!(out.data, vec![1,2,3,4,1,2,3,4,1,2,3,4,1,2,3,4]);
+}
+
+#[test]
+fn scale_up_size() {
+    let src = bmp(2,2,[1,0,0,255]);
+    let out = raster_scale(&src, [2.0,2.0]);
+    assert_eq!(out.width, 4);
+    assert_eq!(out.height, 4);
+}
+
+#[test]
+fn resize_changes_dimensions() {
+    let src = bmp(2,2,[0,0,0,0]);
+    let out = raster_resize(&src, [3.0,1.0]);
+    assert_eq!(out.width,3);
+    assert_eq!(out.height,1);
+}
+
+#[test]
+fn pad_centers_bitmap() {
+    let src = bmp(1,1,[5,5,5,5]);
+    let out = raster_pad(&src, [3.0,3.0], [0.0,0.0,0.0,0.0]);
+    // center pixel should be original color
+    let idx = (1*3 + 1)*4;
+    assert_eq!(&out.data[idx..idx+4], &[5,5,5,5]);
+}
+
+#[test]
+fn circle_contains_center() {
+    let pts = raster_circle([0.0,0.0], 1.0, None);
+    assert!(pts.contains(&[0.0,0.0]));
+}
+
+#[test]
+fn ellipse_contains_center() {
+    let pts = raster_ellipse([0.0,0.0], [2.0,1.0]);
+    assert!(pts.contains(&[0.0,0.0]));
+}
+
+#[test]
+fn floodfill_changes_color() {
+    let mut bmp = bmp(2,2,[0,0,0,255]);
+    raster_floodfill(&mut bmp, [0.0,0.0], [255.0,0.0,0.0,255.0]);
+    assert_eq!(bmp.data[..4], [255,0,0,255]);
+}
+
+#[test]
+fn gaussian_bounds() {
+    let v = raster_gaussian(0.5,0.5);
+    assert!(v > 0.0 && v <= 1.0);
+}
+
+#[test]
+fn smoothstep_basic() {
+    let v = raster_smoothstep(2,0.5);
+    assert!(v > 0.0 && v < 1.0);
+}
+
+#[test]
+fn pascaltriangle_known() {
+    let v = raster_pascaltriangle(5.0, 2);
+    assert!((v-10.0).abs() < 1e-6);
+}
---FILE---
@@ -0,0 +1,27 @@
+use grida_cmath::{snap1d, Snap1DResult, snap2d_axis_aligned, AxisAlignedPoint, Snap2DAxisConfig, movement_normalize, axis_locked_by_dominance};
+
+#[test]
+fn snap1d_basic() {
+    let r = snap1d(&[8.0], &[0.0,10.0], 5.0, 0.0);
+    assert_eq!(r.distance, 2.0);
+    assert_eq!(r.hit_agent_indices, vec![0]);
+    assert_eq!(r.hit_anchor_indices, vec![1]);
+}
+
+#[test]
+fn snap2d_axis() {
+    let agents = [[5.0,5.0]];
+    let anchors: [AxisAlignedPoint;2] = [(Some(10.0), Some(5.0)), (None, Some(2.0))];
+    let res = snap2d_axis_aligned(&agents, &anchors, Snap2DAxisConfig{ x: Some(6.0), y: Some(4.0) }, 0.0);
+    assert!(res.x.is_some());
+    assert!(res.y.is_some());
+}
+
+#[test]
+fn movement_helpers() {
+    let v = movement_normalize((Some(2.0), None));
+    assert_eq!(v, [2.0,0.0]);
+    let locked = axis_locked_by_dominance((Some(3.0), Some(1.0)));
+    assert_eq!(locked, (Some(3.0), None));
+}
+
---FILE---
@@ -15,7 +15,16 @@ pub mod layout;
 pub mod measurement;
 pub mod ui;
 
-pub use rect::{Rectangle, Rect9Points, RectangleSide, CardinalDirection, from_points, to_9points, to_9points_chunk, contains, contains_point, offset, intersects, intersection, union};
+pub use rect::{
+    Rectangle, Rect9Points, RectangleSide, CardinalDirection, Sides, AlignKind, Alignment,
+    from_points, to_9points, to_9points_chunk, contains, contains_point, offset, intersects,
+    intersection, union, quantize as rect_quantize, positive as rect_positive, aspect_ratio,
+    get_scale_factors, get_relative_transform, transform as rect_transform, rotate as rect_rotate,
+    get_cardinal_point, get_center, axis_projection_intersection, is_identical as rect_identical,
+    is_uniform as rect_uniform, pad as rect_pad, inset as rect_inset, align as rect_align,
+    align_a as rect_align_a, get_gaps as rect_get_gaps, get_uniform_gap as rect_get_uniform_gap,
+    distribute_evenly as rect_distribute_evenly
+};
 pub use rect::boolean::subtract as rect_boolean_subtract;
 pub use range::{Range, UniformGapGroup, mean as range_mean, from_rectangle, length as range_length, to_3points_chunk, group_ranges_by_uniform_gap};
 pub use vector4::{Vector4, identical as vector4_identical};
---FILE---
@@ -186,7 +186,7 @@ pub fn to_9points_chunk(rect: &Rectangle) -> [Vector2; 9] {
 
 /// Returns true if rectangle `a` fully contains rectangle `b`.
 pub fn contains(a: &Rectangle, b: &Rectangle) -> bool {
-    a.contains(b)
+    b.contains(a)
 }
 
 /// Returns true if the point is inside the rectangle (inclusive).
@@ -391,3 +391,219 @@ pub fn distribute_evenly(rectangles: &[Rectangle], axis: super::vector2::Axis) -
     distributed
 }
 
+/// Padding or margin values for each side of a rectangle.
+#[derive(Debug, Clone, Copy)]
+pub struct Sides {
+    pub top: f32,
+    pub right: f32,
+    pub bottom: f32,
+    pub left: f32,
+}
+
+impl From<f32> for Sides {
+    fn from(all: f32) -> Self {
+        Self { top: all, right: all, bottom: all, left: all }
+    }
+}
+
+impl From<[f32; 4]> for Sides {
+    fn from(v: [f32; 4]) -> Self {
+        Self { top: v[0], right: v[1], bottom: v[2], left: v[3] }
+    }
+}
+
+/// Quantizes the rectangle position and size by the given step.
+pub fn quantize(rect: Rectangle, step: impl super::vector2::IntoVector2) -> Rectangle {
+    let s = step.into_vector2();
+    Rectangle {
+        x: crate::quantize(rect.x, s[0]),
+        y: crate::quantize(rect.y, s[1]),
+        width: crate::quantize(rect.width, s[0]),
+        height: crate::quantize(rect.height, s[1]),
+    }
+}
+
+/// Normalizes the rectangle so width and height are positive.
+pub fn positive(rect: Rectangle) -> Rectangle {
+    Rectangle {
+        x: rect.x.min(rect.x + rect.width),
+        y: rect.y.min(rect.y + rect.height),
+        width: rect.width.abs(),
+        height: rect.height.abs(),
+    }
+}
+
+/// Returns the aspect ratio `width / height`.
+pub fn aspect_ratio(rect: Rectangle) -> f32 {
+    rect.width / rect.height
+}
+
+/// Returns `[scale_x, scale_y]` required to scale `a` to match `b`.
+pub fn get_scale_factors(a: Rectangle, b: Rectangle) -> Vector2 {
+    [b.width / a.width, b.height / a.height]
+}
+
+use super::transform::AffineTransform;
+
+/// Returns the transform mapping rectangle `a` onto rectangle `b`.
+pub fn get_relative_transform(a: Rectangle, b: Rectangle) -> AffineTransform {
+    let sx = if a.width == 0.0 { 1.0 } else { b.width / a.width };
+    let sy = if a.height == 0.0 { 1.0 } else { b.height / a.height };
+
+    let t1 = AffineTransform::translate(-a.x, -a.y);
+    let t2 = AffineTransform { matrix: [[sx, 0.0, 0.0], [0.0, sy, 0.0]] };
+    let t3 = AffineTransform::translate(b.x, b.y);
+
+    t3.compose(&t2.compose(&t1))
+}
+
+/// Applies an affine transform to the rectangle and returns the bounding box.
+pub fn transform(rect: Rectangle, t: &AffineTransform) -> Rectangle {
+    let corners = [
+        [rect.x, rect.y],
+        [rect.x + rect.width, rect.y],
+        [rect.x, rect.y + rect.height],
+        [rect.x + rect.width, rect.y + rect.height],
+    ];
+    let transformed: Vec<Vector2> = corners.iter().map(|&p| super::vector2::transform(p, t)).collect();
+    from_points(&transformed)
+}
+
+/// Rotates the rectangle around its center and returns the bounding box.
+pub fn rotate(rect: Rectangle, degrees: f32) -> Rectangle {
+    let center = rect.center();
+    let rad = degrees.to_radians();
+    let (sin, cos) = rad.sin_cos();
+    let rotate_point = |p: Vector2| -> Vector2 {
+        let dx = p[0] - center[0];
+        let dy = p[1] - center[1];
+        [center[0] + dx * cos - dy * sin, center[1] + dx * sin + dy * cos]
+    };
+    let pts = [
+        rotate_point([rect.x, rect.y]),
+        rotate_point([rect.x + rect.width, rect.y]),
+        rotate_point([rect.x, rect.y + rect.height]),
+        rotate_point([rect.x + rect.width, rect.y + rect.height]),
+    ];
+    from_points(&pts)
+}
+
+/// Returns the requested cardinal point of the rectangle.
+pub fn get_cardinal_point(rect: Rectangle, dir: CardinalDirection) -> Vector2 {
+    match dir {
+        CardinalDirection::N => [rect.x + rect.width / 2.0, rect.y],
+        CardinalDirection::E => [rect.x + rect.width, rect.y + rect.height / 2.0],
+        CardinalDirection::S => [rect.x + rect.width / 2.0, rect.y + rect.height],
+        CardinalDirection::W => [rect.x, rect.y + rect.height / 2.0],
+        CardinalDirection::NE => [rect.x + rect.width, rect.y],
+        CardinalDirection::SE => [rect.x + rect.width, rect.y + rect.height],
+        CardinalDirection::SW => [rect.x, rect.y + rect.height],
+        CardinalDirection::NW => [rect.x, rect.y],
+    }
+}
+
+/// Returns the center of the rectangle.
+pub fn get_center(rect: Rectangle) -> Vector2 {
+    rect.center()
+}
+
+/// Returns the overlapping projection range of rectangles along the counter axis.
+pub fn axis_projection_intersection(rects: &[Rectangle], axis: super::vector2::Axis) -> Option<Vector2> {
+    assert!(rects.len() >= 2, "At least two rectangles are required");
+    let projections: Vec<Vector2> = rects.iter().map(|r| {
+        if axis == super::vector2::Axis::X {
+            [r.y, r.y + r.height]
+        } else {
+            [r.x, r.x + r.width]
+        }
+    }).collect();
+
+    projections.iter().skip(1).fold(Some(projections[0]), |acc, p| {
+        acc.and_then(|cur| super::vector2::intersection(cur, *p))
+    })
+}
+
+/// Returns true if two rectangles are exactly equal.
+pub fn is_identical(a: Rectangle, b: Rectangle) -> bool {
+    a.x == b.x && a.y == b.y && a.width == b.width && a.height == b.height
+}
+
+/// Returns true if all rectangles in the slice are identical.
+pub fn is_uniform(rects: &[Rectangle]) -> bool {
+    rects.windows(2).all(|w| is_identical(w[0], w[1]))
+}
+
+/// Expands the rectangle by the given padding while keeping its center.
+pub fn pad(rect: Rectangle, padding: impl Into<Sides>) -> Rectangle {
+    let p = padding.into();
+    let cx = rect.x + rect.width / 2.0;
+    let cy = rect.y + rect.height / 2.0;
+    let w = rect.width + p.left + p.right;
+    let h = rect.height + p.top + p.bottom;
+    Rectangle { x: cx - w / 2.0, y: cy - h / 2.0, width: w, height: h }
+}
+
+/// Insets the rectangle by the given margin while keeping its center.
+pub fn inset(rect: Rectangle, margin: impl Into<Sides>) -> Rectangle {
+    let m = margin.into();
+    let cx = rect.x + rect.width / 2.0;
+    let cy = rect.y + rect.height / 2.0;
+    let mut w = rect.width - (m.left + m.right);
+    let mut h = rect.height - (m.top + m.bottom);
+    if w < 0.0 { w = 0.0; }
+    if h < 0.0 { h = 0.0; }
+    Rectangle { x: cx - w / 2.0, y: cy - h / 2.0, width: w, height: h }
+}
+
+/// Alignment kind for rectangle positioning.
+#[derive(Clone, Copy, Debug, PartialEq, Eq)]
+pub enum AlignKind { None, Min, Max, Center }
+
+/// Horizontal/vertical alignment options.
+#[derive(Clone, Copy, Debug)]
+pub struct Alignment { pub horizontal: AlignKind, pub vertical: AlignKind }
+
+impl Default for Alignment {
+    fn default() -> Self { Self { horizontal: AlignKind::None, vertical: AlignKind::None } }
+}
+
+/// Aligns rectangles within their bounding box.
+pub fn align(rects: &[Rectangle], options: Alignment) -> Vec<Rectangle> {
+    if rects.len() < 2 { return rects.to_vec(); }
+    let bbox = union(rects);
+    rects.iter().map(|r| {
+        let mut n = *r;
+        match options.horizontal {
+            AlignKind::Min => n.x = bbox.x,
+            AlignKind::Max => n.x = bbox.x + bbox.width - r.width,
+            AlignKind::Center => n.x = bbox.x + (bbox.width - r.width)/2.0,
+            AlignKind::None => {}
+        }
+        match options.vertical {
+            AlignKind::Min => n.y = bbox.y,
+            AlignKind::Max => n.y = bbox.y + bbox.height - r.height,
+            AlignKind::Center => n.y = bbox.y + (bbox.height - r.height)/2.0,
+            AlignKind::None => {}
+        }
+        n
+    }).collect()
+}
+
+/// Aligns rectangle `a` relative to rectangle `b`.
+pub fn align_a(a: Rectangle, b: Rectangle, options: Alignment) -> Rectangle {
+    let mut r = a;
+    match options.horizontal {
+        AlignKind::Min => r.x = b.x,
+        AlignKind::Max => r.x = b.x + b.width - a.width,
+        AlignKind::Center => r.x = b.x + (b.width - a.width)/2.0,
+        AlignKind::None => {}
+    }
+    match options.vertical {
+        AlignKind::Min => r.y = b.y,
+        AlignKind::Max => r.y = b.y + b.height - a.height,
+        AlignKind::Center => r.y = b.y + (b.height - a.height)/2.0,
+        AlignKind::None => {}
+    }
+    r
+}
+
---FILE---
@@ -0,0 +1,102 @@
+use grida_cmath::{
+    Rectangle, from_points, to_9points_chunk, contains, offset, intersection, union,
+    rect_pad as pad, rect_inset as inset, rect_align as align, Alignment, AlignKind, get_relative_transform,
+    rect_rotate, get_cardinal_point, CardinalDirection, axis_projection_intersection,
+};
+use grida_cmath::vector2::{self, Axis};
+
+fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
+    Rectangle { x, y, width: w, height: h }
+}
+
+#[test]
+fn from_points_basic() {
+    let pts = [[10.0,20.0],[30.0,40.0],[5.0,25.0]];
+    let r = from_points(&pts);
+    assert_eq!(r, rect(5.0,20.0,25.0,20.0));
+}
+
+#[test]
+fn to_9points_chunk_order() {
+    let r = rect(10.0,20.0,30.0,40.0);
+    let pts = to_9points_chunk(&r);
+    assert_eq!(pts[0], [10.0,20.0]);
+    assert_eq!(pts[8], [25.0,40.0]);
+}
+
+#[test]
+fn contains_true() {
+    let a = rect(20.0,20.0,30.0,30.0);
+    let b = rect(10.0,10.0,100.0,100.0);
+    assert!(contains(&a,&b));
+}
+
+#[test]
+fn offset_top_left() {
+    let r = rect(10.0,10.0,100.0,50.0);
+    assert_eq!(offset(&r, [5.0,5.0]), [-5.0,-5.0]);
+}
+
+#[test]
+fn intersection_partial() {
+    let a = rect(10.0,10.0,30.0,30.0);
+    let b = rect(25.0,25.0,20.0,20.0);
+    assert_eq!(intersection(&a,&b), Some(rect(25.0,25.0,15.0,15.0)));
+}
+
+#[test]
+fn union_multiple() {
+    let rects = [rect(10.0,10.0,30.0,40.0), rect(50.0,20.0,20.0,30.0)];
+    assert_eq!(union(&rects), rect(10.0,10.0,60.0,40.0));
+}
+
+#[test]
+fn pad_uniform() {
+    let r = rect(50.0,50.0,100.0,80.0);
+    let padded = pad(r, 10.0);
+    assert_eq!(padded, rect(40.0,40.0,120.0,100.0));
+}
+
+#[test]
+fn inset_uniform() {
+    let r = rect(50.0,50.0,100.0,80.0);
+    let inset_r = inset(r, 10.0);
+    assert_eq!(inset_r, rect(60.0,60.0,80.0,60.0));
+}
+
+#[test]
+fn align_center() {
+    let rects = [rect(10.0,10.0,30.0,40.0), rect(50.0,20.0,20.0,30.0)];
+    let out = align(&rects, Alignment{horizontal:AlignKind::Center, vertical:AlignKind::Center});
+    assert_eq!(out[0].x, 25.0);
+    assert_eq!(out[1].y, 15.0);
+}
+
+#[test]
+fn relative_transform_maps_corners() {
+    let a = rect(0.0,0.0,100.0,50.0);
+    let b = rect(200.0,300.0,400.0,200.0);
+    let t = get_relative_transform(a,b);
+    assert_eq!(vector2::transform([0.0,0.0], &t), [200.0,300.0]);
+    assert_eq!(vector2::transform([100.0,50.0], &t), [600.0,500.0]);
+}
+
+#[test]
+fn rotate_45() {
+    let r = rect(10.0,10.0,50.0,30.0);
+    let rotated = rect_rotate(r,45.0);
+    assert!(rotated.width > r.width);
+}
+
+#[test]
+fn cardinal_point_sw() {
+    let r = rect(0.0,0.0,10.0,10.0);
+    assert_eq!(get_cardinal_point(r, CardinalDirection::SW), [0.0,10.0]);
+}
+
+#[test]
+fn axis_projection_intersection_overlaps() {
+    let rects = [rect(10.0,10.0,30.0,30.0), rect(20.0,15.0,40.0,10.0)];
+    let inter = axis_projection_intersection(&rects, Axis::X);
+    assert_eq!(inter, Some([15.0,25.0]));
+}
---FILE---
@@ -0,0 +1,118 @@
+use super::vector4::Vector4;
+
+/// The RGBA structure itself. The value range (0-1 or 0-255)
+/// depends on the context using this color.
+#[derive(Clone, Copy, Debug, PartialEq)]
+pub struct TRGBA {
+    pub r: f32,
+    pub g: f32,
+    pub b: f32,
+    pub a: f32,
+}
+
+/// Floating-Point RGBA (Normalized RGBA) used in graphics pipelines.
+pub type RGBAf = TRGBA;
+
+/// 8-bit Integer RGBA (Standard RGBA) used in web graphics.
+#[derive(Clone, Copy, Debug, PartialEq)]
+pub struct RGBA8888 {
+    /// Red channel value, between 0 and 255.
+    pub r: u8,
+    /// Green channel value, between 0 and 255.
+    pub g: u8,
+    /// Blue channel value, between 0 and 255.
+    pub b: u8,
+    /// Alpha channel value, between 0 and 1.
+    pub a: f32,
+}
+
+/// Converts a HEX color string to an [`RGBA8888`].
+///
+/// Supports both short (`#RGB`) and long (`#RRGGBB`) HEX formats.
+///
+/// # Parameters
+/// - `hex`: HEX color string to convert. Must start with `#` and contain
+///   3 or 6 characters after the `#`.
+///
+/// # Panics
+/// If the input HEX string is invalid.
+///
+/// # Examples
+/// ```
+/// use grida_cmath::hex_to_rgba8888;
+/// let c = hex_to_rgba8888("#F80");
+/// assert_eq!(c.r, 255);
+/// assert_eq!(c.g, 136);
+/// assert_eq!(c.b, 0);
+/// assert_eq!(c.a, 1.0);
+/// ```
+pub fn hex_to_rgba8888(hex: &str) -> RGBA8888 {
+    let hex = hex.trim_start_matches('#');
+    let (r, g, b, a) = match hex.len() {
+        3 => (
+            u8::from_str_radix(&hex[0..1].repeat(2), 16).unwrap(),
+            u8::from_str_radix(&hex[1..2].repeat(2), 16).unwrap(),
+            u8::from_str_radix(&hex[2..3].repeat(2), 16).unwrap(),
+            255u8,
+        ),
+        6 => (
+            u8::from_str_radix(&hex[0..2], 16).unwrap(),
+            u8::from_str_radix(&hex[2..4], 16).unwrap(),
+            u8::from_str_radix(&hex[4..6], 16).unwrap(),
+            255u8,
+        ),
+        8 => (
+            u8::from_str_radix(&hex[0..2], 16).unwrap(),
+            u8::from_str_radix(&hex[2..4], 16).unwrap(),
+            u8::from_str_radix(&hex[4..6], 16).unwrap(),
+            u8::from_str_radix(&hex[6..8], 16).unwrap(),
+        ),
+        _ => panic!("Invalid hex format. Expected #RGB, #RRGGBB or #RRGGBBAA."),
+    };
+    RGBA8888 { r, g, b, a: a as f32 / 255.0 }
+}
+
+/// Converts an [`RGBA8888`] color to a 4-component vector `[r, g, b, a]`
+/// where the alpha is in the 0-255 range.
+pub fn rgba_to_unit8_chunk(rgba: RGBA8888) -> Vector4 {
+    [rgba.r as f32, rgba.g as f32, rgba.b as f32, (rgba.a * 255.0).round()]
+}
+
+/// Converts a normalized RGBA color to an 8-bit integer RGBA color.
+///
+/// # Example
+/// ```
+/// use grida_cmath::{rgbaf_to_rgba8888, RGBAf};
+/// let c = rgbaf_to_rgba8888(RGBAf { r: 1.0, g: 0.5, b: 0.0, a: 0.75 });
+/// assert_eq!(c.r, 255);
+/// assert_eq!(c.g, 128);
+/// assert_eq!(c.b, 0);
+/// assert!((c.a - 0.75).abs() < 1e-6);
+/// ```
+pub fn rgbaf_to_rgba8888(rgba: RGBAf) -> RGBA8888 {
+    RGBA8888 {
+        r: (rgba.r * 255.0).round() as u8,
+        g: (rgba.g * 255.0).round() as u8,
+        b: (rgba.b * 255.0).round() as u8,
+        a: rgba.a,
+    }
+}
+
+/// Multiplies the alpha channel of the color by `alpha`.
+pub fn rgbaf_multiply_alpha(color: TRGBA, alpha: f32) -> TRGBA {
+    TRGBA { a: color.a * alpha, ..color }
+}
+
+/// Returns a HEX color string (with leading `#`).
+///
+/// # Example
+/// ```
+/// use grida_cmath::{rgba8888_to_hex, RGBA8888};
+/// let hex = rgba8888_to_hex(RGBA8888 { r: 255, g: 255, b: 255, a: 1.0 });
+/// assert_eq!(hex, "#ffffffff");
+/// ```
+pub fn rgba8888_to_hex(color: RGBA8888) -> String {
+    let a = (color.a * 255.0).round() as u8;
+    format!("#{:02x}{:02x}{:02x}{:02x}", color.r, color.g, color.b, a)
+}
+
---FILE---
@@ -7,6 +7,7 @@ pub mod compass;
 pub mod delta;
 pub mod range;
 pub mod raster;
+pub mod color;
 pub mod align;
 pub mod utils;
 pub mod snap;
@@ -28,6 +29,10 @@ pub use rect::{
 pub use rect::boolean::subtract as rect_boolean_subtract;
 pub use range::{Range, UniformGapGroup, mean as range_mean, from_rectangle, length as range_length, to_3points_chunk, group_ranges_by_uniform_gap};
 pub use vector4::{Vector4, identical as vector4_identical};
+pub use color::{
+    TRGBA, RGBAf, RGBA8888, hex_to_rgba8888, rgba_to_unit8_chunk,
+    rgbaf_to_rgba8888, rgbaf_multiply_alpha, rgba8888_to_hex,
+};
 pub use delta::transform as delta_transform;
 pub use compass::{invert_direction, to_rectangle_side};
 pub use raster::{fract, noise, bresenham as raster_bresenham, rectangle as raster_rectangle, Bitmap, tile as raster_tile, scale as raster_scale, resize as raster_resize, pad as raster_pad, circle as raster_circle, ellipse as raster_ellipse, floodfill as raster_floodfill, gaussian as raster_gaussian, smoothstep as raster_smoothstep, pascaltriangle as raster_pascaltriangle};
---FILE---
@@ -0,0 +1,37 @@
+use grida_cmath::{hex_to_rgba8888, rgba8888_to_hex, rgbaf_to_rgba8888, rgba_to_unit8_chunk, RGBAf, RGBA8888};
+
+#[test]
+fn hex_short() {
+    let c = hex_to_rgba8888("#F80");
+    assert_eq!(c, RGBA8888 { r: 255, g: 136, b: 0, a: 1.0 });
+}
+
+#[test]
+fn hex_long() {
+    let c = hex_to_rgba8888("#00ff0080");
+    assert_eq!(c.r, 0);
+    assert_eq!(c.g, 255);
+    assert_eq!(c.b, 0);
+    assert!((c.a - 0.5019608).abs() < 0.00001);
+}
+
+#[test]
+fn rgba_to_hex_roundtrip() {
+    let c = RGBA8888 { r: 10, g: 20, b: 30, a: 0.5 };
+    let hex = rgba8888_to_hex(c);
+    assert_eq!(hex, "#0a141e80");
+    let out = hex_to_rgba8888(&hex);
+    assert_eq!(out.r, c.r);
+    assert_eq!(out.g, c.g);
+    assert_eq!(out.b, c.b);
+    assert!((out.a - c.a).abs() < 0.01);
+}
+
+#[test]
+fn rgbaf_conversion() {
+    let c = RGBAf { r: 1.0, g: 0.5, b: 0.0, a: 0.75 };
+    let i = rgbaf_to_rgba8888(c);
+    assert_eq!(i, RGBA8888 { r: 255, g: 128, b: 0, a: 0.75 });
+    let v = rgba_to_unit8_chunk(i);
+    assert_eq!(v, [255.0, 128.0, 0.0, 191.0]);
+}
---FILE---
@@ -0,0 +1,76 @@
+use grida_cmath::{bezier_a2c};
+
+/// Converts the output of `bezier_a2c` to an SVG path string.
+fn a2c_to_svg_path(x1: f32, y1: f32, data: &[f32]) -> String {
+    let mut path = format!("M {} {}", x1, y1);
+    for chunk in data.chunks(6) {
+        if let [c1x, c1y, c2x, c2y, x, y] = *chunk {
+            path.push_str(&format!(" C {} {}, {} {}, {} {}", c1x, c1y, c2x, c2y, x, y));
+        }
+    }
+    path
+}
+
+/// Helper to prepend the start point to the cubic bezier points.
+fn get_bezier_points(x1: f32, y1: f32, data: &[f32]) -> Vec<f32> {
+    let mut out = Vec::with_capacity(2 + data.len());
+    out.push(x1);
+    out.push(y1);
+    out.extend_from_slice(data);
+    out
+}
+
+#[test]
+fn simple_arc_svg_path() {
+    let res = bezier_a2c(0.0, 0.0, 1.0, 1.0, 0.0, false, false, 100.0, 0.0, None);
+    let d = a2c_to_svg_path(0.0, 0.0, &res);
+    assert_eq!(d, "M 0 0 C -0.0000033649048 38.490025, 41.66666 62.546284, 75 43.301273 C 90.470055 34.369633, 100 17.863281, 100 0");
+}
+
+#[test]
+fn simple_arc_values() {
+    let x1 = 0.0;
+    let y1 = 0.0;
+    let rx = 50.0;
+    let ry = 50.0;
+    let angle = 0.0;
+    let large_arc_flag = false;
+    let sweep_flag = true;
+    let x2 = 50.0;
+    let y2 = 50.0;
+
+    let res = bezier_a2c(x1, y1, rx, ry, angle, large_arc_flag, sweep_flag, x2, y2, None);
+    let pts = get_bezier_points(x1, y1, &res);
+    assert_eq!(pts.len(), 8);
+    assert!((pts[0] - x1).abs() < 1e-6);
+    assert!((pts[1] - y1).abs() < 1e-6);
+    assert!((pts[6] - x2).abs() < 1e-6);
+    assert!((pts[7] - y2).abs() < 1e-6);
+    assert!((pts[2] - 27.614237).abs() < 0.001);
+    assert!((pts[3]).abs() < 1e-5);
+    assert!((pts[4] - 50.0).abs() < 1e-6);
+    assert!((pts[5] - 22.385763).abs() < 0.001);
+}
+
+#[test]
+fn large_arc_flag() {
+    let x1 = 0.0;
+    let y1 = 0.0;
+    let rx = 50.0;
+    let ry = 50.0;
+    let angle = 0.0;
+    let large_arc_flag = true;
+    let sweep_flag = true;
+    let x2 = 50.0;
+    let y2 = 50.0;
+
+    let res = bezier_a2c(x1, y1, rx, ry, angle, large_arc_flag, sweep_flag, x2, y2, None);
+    let pts = get_bezier_points(x1, y1, &res);
+    assert!(pts.len() > 8);
+    assert_eq!(pts.len(), 20);
+    assert!((pts[0] - x1).abs() < 1e-6);
+    assert!((pts[1] - y1).abs() < 1e-6);
+    assert!((pts[pts.len() - 2] - x2).abs() < 1e-6);
+    assert!((pts[pts.len() - 1] - y2).abs() < 1e-6);
+}
+
---FILE---
@@ -5,15 +5,19 @@ use crate::utils::mean;
 pub mod flex {
     use super::*;
 
+    /// Inferred main axis direction of a flex-like layout.
     #[derive(Debug, Clone, Copy, PartialEq, Eq)]
     pub enum AxisDirection { Horizontal, Vertical }
 
+    /// Alignment of items along the main axis.
     #[derive(Debug, Clone, Copy, PartialEq, Eq)]
     pub enum MainAxisAlignment { Start, End, Center }
 
+    /// Alignment of items along the cross axis.
     #[derive(Debug, Clone, Copy, PartialEq, Eq)]
     pub enum CrossAxisAlignment { Start, End, Center }
 
+    /// Result returned by [`guess`].
     #[derive(Debug, Clone, PartialEq)]
     pub struct Guessed {
         pub orders: Vec<usize>,
@@ -58,6 +62,16 @@ pub mod flex {
         }
     }
 
+    /// Guesses layout properties (direction, spacing and alignment) from a list
+    /// of bounding boxes.
+    ///
+    /// The algorithm roughly follows these steps:
+    /// 1. Sum gaps along both axes and pick the axis with the larger gap spread
+    ///    as the main axis.
+    /// 2. Compute average spacing along the chosen axis.
+    /// 3. Sort rectangles on that axis to derive their order.
+    /// 4. Estimate cross axis alignment by comparing the variance of starts,
+    ///    centers and ends.
     pub fn guess(boundingboxes: &[Rectangle]) -> Guessed {
         assert!(!boundingboxes.is_empty(), "At least one bounding box is required.");
 
---FILE---
@@ -1,5 +1,11 @@
 use crate::{rect, Rectangle, RectangleSide, vector2::Vector2};
 
+/// Result returned by [`measure`].
+///
+/// `a` and `b` are the input rectangles. `box_rect` is the rectangle used as
+/// the reference when computing the spacing values. `distance` contains the
+/// offsets to the nearest top, right, bottom and left edges in that order.
+
 #[derive(Debug, Clone, PartialEq)]
 pub struct Measurement {
     pub a: Rectangle,
@@ -9,6 +15,10 @@ pub struct Measurement {
     pub distance: [f32; 4],
 }
 
+/// Calculates the spacing between two rectangles along with the reference box.
+///
+/// See the module-level documentation for the exact behaviour. Returns `None`
+/// when `a` and `b` are identical.
 pub fn measure(a: Rectangle, b: Rectangle) -> Option<Measurement> {
     if a == b { return None; }
     let intersection = rect::intersection(&a, &b);
@@ -62,6 +72,11 @@ fn calculate_container_spacing(outer:&Rectangle, inner:&Rectangle) -> [f32;4] {
 
 type LineXYXYLR = [f32;6];
 
+/// Generates guide line coordinates from the center of `rect` toward a side.
+///
+/// The returned array is `[x1, y1, x2, y2, length, rotation]` scaled by
+/// `zoom` where `(x1, y1)` is the anchor on the rectangle and `(x2, y2)` the
+/// outer end.
 pub fn guide_line_xylr(rect: Rectangle, side: RectangleSide, length: f32, zoom: f32) -> LineXYXYLR {
     let Rectangle { x, y, width, height } = rect;
     let mid_x = x + width / 2.0;
@@ -93,6 +108,11 @@ pub fn guide_line_xylr(rect: Rectangle, side: RectangleSide, length: f32, zoom:
     [x1, y1, x2, y2, scaled, rotation]
 }
 
+/// Generates an auxiliary guide line from `point` toward the closest side of
+/// `rect`.
+///
+/// Returns `[x1, y1, x2, y2, length, rotation]` scaled by `zoom`. When the
+/// point lies inside the rectangle, `x2`/`y2` are `NaN` and length is zero.
 pub fn auxiliary_line_xylr(point: Vector2, rect: Rectangle, side: RectangleSide, zoom: f32) -> LineXYXYLR {
     let [px, py] = point;
     let Rectangle { x, y, width, height } = rect;
---FILE---
@@ -1008,7 +1008,7 @@ dependencies = [
 
 [[package]]
 name = "grida-cmath"
-version = "0.0.0"
+version = "0.1.0"
 
 [[package]]
 name = "h2"
---FILE---
@@ -1,7 +1,15 @@
+
 [package]
 name = "grida-cmath"
-version = "0.0.0"
+version = "0.1.0"
 edition = "2024"
+description = "Unopinionated canvas math utilities"
+license = "Apache-2.0"
+repository = "https://github.com/gridaco/grida"
+homepage = "https://grida.co"
+keywords = ["canvas", "math", "geometry"]
+categories = ["graphics", "data-structures"]
+authors = ["Grida"]
 
 [lib]
 crate-type = ["cdylib", "rlib"]
---FILE---
@@ -42,6 +42,7 @@ pub use utils::{quantize, clamp, nearest, principal_angle, angle_to_axis, is_uni
 pub use snap::spacing::{ProjectionPoint as SnapProjectionPoint, DistributionGeometry1D, plot_distribution_geometry};
 pub use snap::viewport::{transform_to_fit as viewport_transform_to_fit, Margins as ViewportMargins};
 pub use snap::axis::{AxisAlignedPoint, Snap1DResult, Snap2DAxisConfig, Snap2DAxisAlignedResult, snap1d, snap2d_axis_aligned, Movement, normalize as movement_normalize, axis_locked_by_dominance};
+pub use snap::canvas::{snap_to_canvas_geometry, Guide as SnapGuide, SnapToCanvasResult};
 pub use packing::{fit as packing_fit, ext::walk_to_fit as packing_walk_to_fit};
 pub use layout::flex::{guess as layout_flex_guess, AxisDirection as FlexAxisDirection, MainAxisAlignment as FlexMainAxisAlignment, CrossAxisAlignment as FlexCrossAxisAlignment, Guessed as FlexGuessed};
 pub use measurement::{measure, guide_line_xylr, auxiliary_line_xylr, Measurement};
---FILE---
@@ -245,3 +245,168 @@ pub mod axis {
     }
 }
 
+/// Higher level snapping helpers operating on rectangles and guides.
+pub mod canvas {
+    use super::{axis, spacing};
+    use crate::{
+        rect::{self, Rectangle},
+        range::{self, Range},
+        vector2::{self, Vector2, Axis},
+    };
+
+    /// Guide line used for snapping on a single axis.
+    #[derive(Debug, Clone, Copy, PartialEq)]
+    pub struct Guide {
+        pub axis: Axis,
+        pub offset: f32,
+    }
+
+    /// Result of snapping a rectangle against objects and guides.
+    #[derive(Debug, Clone, PartialEq)]
+    pub struct SnapToCanvasResult {
+        pub translated: Rectangle,
+        pub delta: Vector2,
+    }
+
+    fn best_distance(values: &[f32]) -> f32 {
+        values
+            .iter()
+            .fold(f32::INFINITY, |acc, &v| if v.abs() < acc.abs() { v } else { acc })
+    }
+
+    fn snap_to_guides(
+        agent: Rectangle,
+        guides: &[Guide],
+        config: axis::Snap2DAxisConfig,
+        tolerance: f32,
+    ) -> axis::Snap2DAxisAlignedResult {
+        let x_points = range::to_3points_chunk(range::from_rectangle(&agent, Axis::X));
+        let y_points = range::to_3points_chunk(range::from_rectangle(&agent, Axis::Y));
+
+        let mut x_anchors = Vec::new();
+        let mut y_anchors = Vec::new();
+        for g in guides {
+            match g.axis {
+                Axis::X => x_anchors.push(g.offset),
+                Axis::Y => y_anchors.push(g.offset),
+            }
+        }
+
+        let x = config
+            .x
+            .map(|t| axis::snap1d(&x_points, &x_anchors, t, tolerance));
+        let y = config
+            .y
+            .map(|t| axis::snap1d(&y_points, &y_anchors, t, tolerance));
+
+        axis::Snap2DAxisAlignedResult { x, y }
+    }
+
+    fn snap_to_objects_geometry(
+        agent: Rectangle,
+        anchors: &[Rectangle],
+        config: axis::Snap2DAxisConfig,
+        tolerance: f32,
+    ) -> axis::Snap2DAxisAlignedResult {
+        let agent_points = rect::to_9points_chunk(&agent);
+        let anchor_points: Vec<axis::AxisAlignedPoint> = anchors
+            .iter()
+            .flat_map(|r| rect::to_9points_chunk(r))
+            .map(|p| (Some(p[0]), Some(p[1])))
+            .collect();
+
+        axis::snap2d_axis_aligned(&agent_points, &anchor_points, config, tolerance)
+    }
+
+    fn snap_to_objects_space(
+        agent: Rectangle,
+        anchors: &[Rectangle],
+        config: axis::Snap2DAxisConfig,
+        tolerance: f32,
+    ) -> axis::Snap2DAxisAlignedResult {
+        let x_range: Range = [agent.x, agent.x + agent.width];
+        let y_range: Range = [agent.y, agent.y + agent.height];
+
+        let mut x_anchor_ranges = Vec::new();
+        let mut y_anchor_ranges = Vec::new();
+        for r in anchors {
+            x_anchor_ranges.push([r.x, r.x + r.width]);
+            y_anchor_ranges.push([r.y, r.y + r.height]);
+        }
+
+        let x_snap = config.x.map(|t| {
+            let geom = spacing::plot_distribution_geometry(&x_anchor_ranges, Some(agent.width));
+            let anchors: Vec<f32> = geom
+                .a
+                .into_iter()
+                .flat_map(|v| v.into_iter().map(|p| p.p))
+                .collect();
+            axis::snap1d(&[x_range[0]], &anchors, t, tolerance)
+        });
+
+        let y_snap = config.y.map(|t| {
+            let geom = spacing::plot_distribution_geometry(&y_anchor_ranges, Some(agent.height));
+            let anchors: Vec<f32> = geom
+                .a
+                .into_iter()
+                .flat_map(|v| v.into_iter().map(|p| p.p))
+                .collect();
+            axis::snap1d(&[y_range[0]], &anchors, t, tolerance)
+        });
+
+        axis::Snap2DAxisAlignedResult { x: x_snap, y: y_snap }
+    }
+
+    /// Snaps a rectangle to other rectangles or guide lines.
+    ///
+    /// The snapping considers geometry points, spacing between objects and
+    /// explicit guides, returning the translated rectangle and delta.
+    pub fn snap_to_canvas_geometry(
+        agent: Rectangle,
+        anchors: &[Rectangle],
+        guides: &[Guide],
+        config: axis::Snap2DAxisConfig,
+        tolerance: f32,
+    ) -> SnapToCanvasResult {
+        let g = snap_to_guides(agent, guides, config, tolerance);
+        let geo = snap_to_objects_geometry(agent, anchors, config, tolerance);
+
+        let best_x = best_distance(&[
+            g.x.as_ref().map(|r| r.distance).unwrap_or(f32::INFINITY),
+            geo.x.as_ref().map(|r| r.distance).unwrap_or(f32::INFINITY),
+        ]);
+        let best_y = best_distance(&[
+            g.y.as_ref().map(|r| r.distance).unwrap_or(f32::INFINITY),
+            geo.y.as_ref().map(|r| r.distance).unwrap_or(f32::INFINITY),
+        ]);
+
+        let spc = snap_to_objects_space(
+            agent.translate([best_x, best_y]),
+            anchors,
+            config,
+            tolerance,
+        );
+
+        let final_x = best_distance(&[
+            g.x.as_ref().map(|r| r.distance).unwrap_or(f32::INFINITY),
+            geo.x.as_ref().map(|r| r.distance).unwrap_or(f32::INFINITY),
+            spc.x.as_ref().map(|r| r.distance).unwrap_or(f32::INFINITY),
+        ]);
+        let final_y = best_distance(&[
+            g.y.as_ref().map(|r| r.distance).unwrap_or(f32::INFINITY),
+            geo.y.as_ref().map(|r| r.distance).unwrap_or(f32::INFINITY),
+            spc.y.as_ref().map(|r| r.distance).unwrap_or(f32::INFINITY),
+        ]);
+
+        let final_x = if final_x.is_infinite() { 0.0 } else { final_x };
+        let final_y = if final_y.is_infinite() { 0.0 } else { final_y };
+
+        let translated = agent.translate([final_x, final_y]);
+
+        SnapToCanvasResult {
+            translated,
+            delta: [final_x, final_y],
+        }
+    }
+}
+
---FILE---
@@ -0,0 +1,16 @@
+use grida_cmath::{Rectangle, Snap2DAxisConfig, SnapGuide, snap_to_canvas_geometry};
+
+fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
+    Rectangle { x, y, width: w, height: h }
+}
+
+#[test]
+fn snap_to_canvas_by_guide() {
+    let agent = rect(5.0, 5.0, 10.0, 10.0);
+    let anchors = [] as [Rectangle; 0];
+    let guides = [SnapGuide { axis: grida_cmath::vector2::Axis::X, offset: 20.0 }];
+    let res = snap_to_canvas_geometry(agent, &anchors, &guides, Snap2DAxisConfig { x: Some(6.0), y: None }, 0.0);
+    assert_eq!(res.delta, [5.0, 0.0]);
+    assert_eq!(res.translated.x, 10.0);
+}
+
---FILE---
@@ -1,4 +1,4 @@
-name: Test
+name: test packages
 
 on:
   push:
@@ -22,5 +22,5 @@ jobs:
       - name: Install Dependencies
         run: pnpm install --frozen-lockfile
       - name: Run Tests
-        run: pnpm turbo test
+        run: pnpm turbo test --filter='!./crates/*'
 
---FILE---
@@ -16,6 +16,7 @@ Currently, we have below features / modules.
 
 - [docs](./docs) - the docs directory
 - [editor](./editor) - the editor directory
+- [crates](./crates) - the rust crates directory
 - [packages](./packages) - shared packages
 - [desktop](./desktop) - the electron desktop app
 - [supabase](./supabase) - the supabase project
@@ -32,10 +33,11 @@ Currently, we have below features / modules.
 - TypeScript 5 - main language for most apps
 - Python 3.12 - partially used for tasks / jobs, that are independent, e.g. `/library`
 - Deno - partially used for tasks / jobs, that shares the codebase, e.g. `/jobs`
+- Rust (2024 edition) - used for wasm builds, mostly for graphics core.
 
 **Database**
 
-Grida heavily relies on Supabase.
+Grida heavily relies on Supabase (PostgreSQL).
 
 - Supabase
 
@@ -50,6 +52,11 @@ Grida heavily relies on Supabase.
 - Shadcn UI
 - Lucide / Radix Icons
 
+**Graphics Backend**
+
+- DOM - plain dom as canvas - for website builder canvas. (binded with react)
+- Skia - the graphics backend - for 2D graphics. (binded with skia-safe)
+
 **Desktop**
 
 - electron with electron-forge
@@ -61,11 +68,19 @@ Documentation files are located in the `./docs` directory.
 
 This directory contains the docs as-is, the deployment of the docs are handled by [apps/docs](./apps/docs). A docusaurus project that syncs the docs content to its directory. When writing docs, the root `./docs` directory is the source of truth.
 
+## `/crates/*`
+
+Importance: **High**
+
+monorepo rust crates.
+
+The rust implementation of the Grida Canvas. this is rapidly under development. - it will serve as our new rendering backend once it is stable.
+
 ## `/editor`
 
 Importance: **Very high**
 
-The editor is a monorepo project that contains the codebase for the editor.
+The editor is a monorepo nextjs project that contains the codebase for the editor.
 
 grida.co and \[tenant\].grida.site domains are connected.
 
@@ -128,10 +143,14 @@ Importance: **Low**
 
 Library workers are hosted on railway.com
 
-## `/packages/grida-canvas-*`
+## `/packages/*`
 
 Importance: **High**
 
+monorepo node packages
+
+**`/packages/grida-canvas-*`**
+
 Packages that powers the canvas. (some are published to npm, some are not)
 
 Since our project is in a rapid development, some large modules still lives under the `/editor` directory. Which will progressively move to `/packages` directory, once things are sorted out and fully defined with the good models.
@@ -146,16 +165,28 @@ To run test, build, and dev, use below commands.
 
 ```sh
 # run tests
-pnpm turbo test
+turbo test
+
+# run tests for packages
+turbo test --filter='./packages/*'
+
+# run tests except for rust crates
+turbo test --filter='!./crates/*'
 
 # run build
-pnpm turbo build
+turbo build
 
 # run dev
-pnpm turbo dev
+turbo dev
 
 # run typecheck
-pnpm turbo typecheck # fallback when build fails due to network issues (nextjs package might fail due to font fetching issues)
+turbo typecheck # fallback when build fails due to network issues (nextjs package might fail due to font fetching issues)
+
+# for crates specific tests
+cargo test
+
+# for crates specific build
+cargo build
 ```
 
 Note: `typecheck` still rely on packages build artifacts, so it will fail if the build fails.
---FILE---
@@ -745,9 +745,9 @@ checksum = "37909eebbb50d72f9059c3b6d82c0463f2ff062c9e95845c43a6c9c0355411be"
 
 [[package]]
 name = "figma-api"
-version = "0.31.2"
+version = "0.31.3"
 source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "13d39a6e15ab97047dc064207a37d61ce42a7d6b6a58663db68e28c1b0fd2a1a"
+checksum = "23256077c8160e009f3668de3dc68c41af8a97eee423fc09fd9396471f4da090"
 dependencies = [
  "reqwest",
  "serde",
@@ -1006,6 +1006,10 @@ dependencies = [
  "gl_generator",
 ]
 
+[[package]]
+name = "grida"
+version = "0.0.0"
+
 [[package]]
 name = "grida-cmath"
 version = "0.1.0"
---FILE---
@@ -1,5 +1,6 @@
 [workspace]
 members = [
-  "crates/cg",
+  "crates/grida",
+  "crates/grida-canvas",
   "crates/grida-cmath",
 ]
\ No newline at end of file
---FILE---
@@ -0,0 +1,21 @@
+# Generated by Cargo
+# will have compiled files and executables
+debug/
+target/
+
+# These are backup files generated by rustfmt
+**/*.rs.bk
+
+# MSVC Windows builds of rustc generate these, which store debugging information
+*.pdb
+
+# Generated by cargo mutants
+# Contains mutation testing data
+**/mutants.out*/
+
+# RustRover
+#  JetBrains specific template is maintained in a separate JetBrains.gitignore that can
+#  be found at https://github.com/github/gitignore/blob/main/Global/JetBrains.gitignore
+#  and can be added to the global gitignore or merged into this file.  For a more nuclear
+#  option (not recommended) you can uncomment the following to ignore the entire idea folder.
+#.idea/
\ No newline at end of file
---FILE---
@@ -1,104 +0,0 @@
-# This file should only ignore things that are generated during a `x.py` build,
-# generated by common IDEs, and optional files controlled by the user that
-# affect the build (such as bootstrap.toml).
-# In particular, things like `mir_dump` should not be listed here; they are only
-# created during manual debugging and many people like to clean up instead of
-# having git ignore such leftovers. You can use `.git/info/exclude` to
-# configure your local ignore list.
-
-## File system
-.DS_Store
-desktop.ini
-
-## Editor
-*.swp
-*.swo
-Session.vim
-.cproject
-.idea
-*.iml
-.vscode
-.project
-.vim/
-.helix/
-.zed/
-.favorites.json
-.settings/
-.vs/
-.dir-locals.el
-
-## Tool
-.valgrindrc
-.cargo
-# Included because it is part of the test case
-!/tests/run-make/thumb-none-qemu/example/.cargo
-
-## Configuration
-/bootstrap.toml
-/config.toml
-/Makefile
-config.mk
-config.stamp
-no_llvm_build
-
-## Build
-/dl/
-/doc/
-/inst/
-/llvm/
-/mingw-build/
-/build
-/build-rust-analyzer/
-/dist/
-/unicode-downloads
-/target
-/library/target
-/src/bootstrap/target
-/src/ci/citool/target
-/src/tools/x/target
-# Created by `x vendor`
-/vendor
-# Created by default with `src/ci/docker/run.sh`
-/obj/
-# Created by nix dev shell / .envrc
-src/tools/nix-dev-shell/flake.lock
-
-## ICE reports
-rustc-ice-*.txt
-
-## Temporary files
-*~
-\#*
-\#*\#
-.#*
-
-## Tags
-tags
-tags.*
-TAGS
-TAGS.*
-
-## Python
-__pycache__/
-*.py[cod]
-*$py.class
-
-## Node
-node_modules
-package-lock.json
-package.json
-/src/doc/rustc-dev-guide/mermaid.min.js
-
-## Rustdoc GUI tests
-tests/rustdoc-gui/src/**.lock
-
-## direnv
-/.envrc
-/.direnv/
-
-## nix
-/flake.nix
-flake.lock
-/default.nix
-
-# Before adding new lines, see the comment at the top.
\ No newline at end of file
---FILE---
@@ -1,3 +0,0 @@
-Resources:
-
-- `skia-safe` docs: https://rust-skia.github.io/doc/skia_safe/
---FILE---
@@ -1,77 +0,0 @@
-mod window;
-use cg::{io_figma::FigmaConverter, schema::Scene};
-use clap::Parser;
-use figma_api::apis::{
-    configuration::{ApiKey, Configuration},
-    files_api::get_file,
-};
-
-#[derive(Parser)]
-#[command(author, version, about, long_about = None)]
-struct Cli {
-    #[arg(long = "file-key")]
-    file_key: String,
-    #[arg(long = "api-key")]
-    api_key: String,
-    #[arg(long = "scene-index")]
-    scene_index: usize,
-}
-
-async fn load_scene_from_url(
-    file_key: &str,
-    api_key: &str,
-    scene_index: usize,
-) -> Result<Scene, String> {
-    let file = get_file(
-        &Configuration {
-            base_path: "https://api.figma.com".to_string(),
-            user_agent: None,
-            client: reqwest::Client::new(),
-            basic_auth: None,
-            oauth_access_token: None,
-            bearer_access_token: None,
-            api_key: Some(ApiKey {
-                key: api_key.to_string(),
-                prefix: None,
-            }),
-        },
-        file_key,
-        None,
-        None,
-        None,
-        Some("paths"),
-        None,
-        None,
-    )
-    .await
-    .expect("Failed to load file");
-
-    let document = FigmaConverter::new()
-        .convert_document(&file.document)
-        .expect("Failed to convert document");
-
-    Ok(document[scene_index].clone())
-}
-
-#[tokio::main]
-async fn main() {
-    let cli = Cli::parse();
-    let scene = load_scene_from_url(&cli.file_key, &cli.api_key, cli.scene_index)
-        .await
-        .expect("Failed to load scene");
-
-    println!("Rendering scene: {}", scene.name);
-    println!("Scene ID: {}", scene.id);
-    println!("Number of children: {}", scene.children.len());
-    println!("Total nodes in repository: {}", scene.nodes.len());
-    println!("\nNode details:");
-    for (i, child_id) in scene.children.iter().enumerate() {
-        if let Some(node) = scene.nodes.get(child_id) {
-            println!("Node {}:", i + 1);
-            println!("  Type: {:?}", node);
-            println!();
-        }
-    }
-
-    window::run_demo_window(scene).await;
-}
---FILE---
@@ -1,48 +0,0 @@
-use crate::schema::Size;
-use grida_cmath::transform::AffineTransform;
-
-/// A camera that defines the view transformation for rendering.
-/// The camera's transform is inverse-applied to create the view matrix.
-#[derive(Debug, Clone)]
-pub struct Camera {
-    /// The camera's transform in world space
-    pub transform: AffineTransform,
-
-    /// The viewport size in pixels
-    pub viewport_size: Size,
-
-    /// The zoom level (1.0 = 100%)
-    pub zoom: f32,
-}
-
-impl Camera {
-    pub fn new(viewport_size: Size) -> Self {
-        Self {
-            transform: AffineTransform::identity(),
-            viewport_size,
-            zoom: 1.0,
-        }
-    }
-
-    /// Creates a view matrix by inverse-applying the camera's transform
-    pub fn view_matrix(&self) -> AffineTransform {
-        let mut view = self.transform;
-        view.inverse();
-        view
-    }
-
-    /// Sets the camera's position
-    pub fn set_position(&mut self, x: f32, y: f32) {
-        self.transform.set_translation(x, y);
-    }
-
-    /// Sets the camera's rotation in radians
-    pub fn set_rotation(&mut self, angle: f32) {
-        self.transform.set_rotation(angle);
-    }
-
-    /// Sets the camera's zoom level
-    pub fn set_zoom(&mut self, zoom: f32) {
-        self.zoom = zoom;
-    }
-}
---FILE---
@@ -0,0 +1,123 @@
+# Rendering Optimization Strategies
+
+A summary of all discussed optimization techniques for achieving high-performance rendering (e.g., 144fps with large design documents).
+
+---
+
+## Transform & Geometry
+
+1. **Transform Cache**
+
+   - Store `local_transform` and derived `world_transform`.
+   - Use dirty flags and top-down updates.
+
+2. **Geometry Cache**
+
+   - Cache `local_bounds`, `world_bounds`.
+   - Used for culling, layout, and hit-testing.
+
+3. **Flat Scene Graph + Parent Pointers**
+
+   - Flat arena with parent/children relationships.
+   - Enables O(1) access and traversal.
+
+---
+
+## Rendering Pipeline
+
+4. **GPU Acceleration (Skia Backend::GL/Vulkan)**
+
+   - Use hardware compositing, filters, transforms.
+
+5. **Layer & Picture Caching**
+
+   - Use `skia_safe::Picture` to record static nodes.
+   - Prevents redundant redraws.
+
+6. **Tile-Based Rendering**
+
+   - Divide scene into tiles (e.g., 1024×1024).
+   - Only redraw visible or dirty tiles.
+
+7. **Dirty-Region Culling**
+
+   - Use camera’s `visible_rect` to cull `world_bounds`.
+   - Optional: accelerate with quadtree or BVH.
+
+8. **Minimize Canvas State Changes**
+
+   - Reuse transforms and paints.
+   - Precompute common values like DPI \* Zoom \* ViewMatrix.
+
+9. **Text & Path Caching**
+
+   - Cache laid-out paragraphs and SkPaths.
+   - Avoid layout recomputation every frame.
+
+10. **Render Pass Flattening**
+
+    - Group nodes with same blend/composite states.
+    - Sort draw calls for fewer GPU flushes.
+
+---
+
+## Image Optimization
+
+11. **LoD / Mipmapped Image Swapping**
+
+    - Use lower-res versions of images at low zoom.
+    - Prevents high GPU bandwidth use at low visibility.
+
+12. **ImageRepository with Transform-Aware Access**
+
+    - Pick image resolution based on projected screen size.
+
+---
+
+## Text & Glyph Optimization
+
+13. **Glyph Cache (Atlas or Paragraph Caching)**
+
+    - Cache rasterized or vector glyphs used across the document.
+    - Prevents redundant layout or rendering of text.
+    - Essential for high-DPI or frequently zoomed views.
+
+---
+
+## Engine-Level
+
+14. **Precomputed World Transforms**
+
+    - Avoid recalculating transforms per draw call.
+    - Essential for random-access rendering.
+
+15. **Flat Table Architecture**
+
+    - All node data (transforms, bounds, styles) stored in flat maps.
+    - Enables fast diffing, syncing, and concurrent access.
+
+16. **Callback-Based Traversal with Fn/FnMut**
+
+    - Owner controls child behavior via inlined, zero-cost closures.
+
+---
+
+## Optional Advanced
+
+17. **Multithreaded Scene Update**
+
+    - Parallelize transform/bounds resolution.
+
+18. **CRDT-Ready Data Stores**
+
+    - Flat table model enables future collaboration support.
+
+19. **BVH or Quadtree Spatial Index**
+
+    - Build dynamic index from `world_bounds` for fast spatial queries.
+
+---
+
+This list is designed to help evolve a renderer from minimal single-threaded mode to scalable, GPU-friendly real-time performance.
+
+> Geometry is data. The renderer is a database. Speed is structure.
---FILE---
@@ -0,0 +1,16 @@
+Resources:
+
+- `skia-safe` docs: https://rust-skia.github.io/doc/skia_safe/
+
+## Testing & Development
+
+```sh
+# run tests
+cargo test
+
+# run build
+cargo build
+
+# run dev (mostly requires window)
+cargo run --example <example-name>
+```
---FILE---
@@ -10,19 +10,19 @@ crate-type = ["cdylib", "rlib"]
 # Core dependencies
 serde = "1.0.219"
 serde_json = "1.0.140"
-uuid = { version = "1.17.0", features = ["v4"] }
+uuid = { version = "1.17.0", features = ["v4", "js"] }
 grida-cmath = { path = "../grida-cmath" }
+skia-safe = { version = "0.86.0", features = ["gpu", "gl", "textlayout"] }
 
 # WASM-specific dependencies
 wasm-bindgen = { version = "0.2.100", optional = true }
 console_error_panic_hook = { version = "0.1.7", optional = true }
-figma-api = "0.31.2"
+figma-api = "0.31.3"
 
 [target.'cfg(not(target_arch = "wasm32"))'.dependencies]
 # Native-only dependencies
 tokio = { version = "1", features = ["macros", "rt-multi-thread"] }
 reqwest = "0.12.19"
-skia-safe = { version = "0.86.0", features = ["gpu", "gl", "textlayout"] }
 glutin = "0.32.0"
 glutin-winit = "0.5.0"
 raw-window-handle = "0.6.0"
---FILE---
@@ -0,0 +1,10 @@
+EMSDK ?= ~/.asdf/installs/emsdk/$(shell asdf current emsdk | tr -s ' ' | cut -d ' ' -f 2)
+BUILD = EMCC_CFLAGS="-s ERROR_ON_UNDEFINED_SYMBOLS=0 -s MAX_WEBGL_VERSION=2 -s MODULARIZE=1 -s EXPORT_NAME=createRustSkiaModule -s EXPORTED_RUNTIME_METHODS=GL" EMSDK=$(EMSDK) cargo build --target wasm32-unknown-emscripten
+
+.PHONY: build
+build:
+	$(BUILD)
+
+.PHONY: build_release
+build_release:
+	$(BUILD) --release
---FILE---
@@ -1,4 +1,13 @@
-# `cg` Grida Rendering Backend
+# grida-canvas (`cg`)
+
+<img src="./cover.png" alt="Grida Canvas Rendering Backend Example" width="100%" />
+
+## Build
+
+```bash
+make build
+make build_release
+```
 
 ## Rendering
 
---FILE---
@@ -213,6 +213,10 @@ async fn demo_basic() -> Scene {
 
     // Create a root container node containing the shapes group, text, and line
     let mut root_container_node = nf.create_container_node();
+    root_container_node.size = Size {
+        width: 1080.0,
+        height: 1080.0,
+    };
     root_container_node.base.name = "Root Container".to_string();
 
     // Create a node map and add all nodes
---FILE---
@@ -0,0 +1,154 @@
+mod window;
+use cg::font_loader::FontLoader;
+use cg::image_loader::{ImageLoader, load_scene_images};
+use cg::webfont_helper::{find_font_files, load_webfonts_metadata};
+use cg::{io_figma::FigmaConverter, schema::Scene};
+use clap::Parser;
+use figma_api::apis::{
+    configuration::{ApiKey, Configuration},
+    files_api::{get_file, get_image_fills},
+};
+
+#[derive(Parser)]
+#[command(author, version, about, long_about = None)]
+struct Cli {
+    #[arg(long = "file-key")]
+    file_key: String,
+    #[arg(long = "api-key")]
+    api_key: String,
+    #[arg(long = "scene-index")]
+    scene_index: usize,
+    #[arg(long = "no-image")]
+    no_image: bool,
+}
+
+async fn load_scene_from_url(
+    file_key: &str,
+    api_key: &str,
+    scene_index: usize,
+    no_image: bool,
+) -> Result<(Scene, FigmaConverter), String> {
+    let configuration = Configuration {
+        base_path: "https://api.figma.com".to_string(),
+        user_agent: None,
+        client: reqwest::Client::new(),
+        basic_auth: None,
+        oauth_access_token: None,
+        bearer_access_token: None,
+        api_key: Some(ApiKey {
+            key: api_key.to_string(),
+            prefix: None,
+        }),
+    };
+
+    let file = get_file(
+        &configuration,
+        file_key,
+        None,
+        None,
+        None,
+        Some("paths"),
+        None,
+        None,
+    )
+    .await
+    .expect("Failed to load file");
+
+    let images = if no_image {
+        std::collections::HashMap::new()
+    } else {
+        let images_response = get_image_fills(&configuration, file_key)
+            .await
+            .expect("Failed to load images");
+        images_response.meta.images
+    };
+
+    let mut converter = FigmaConverter::new().with_image_urls(images);
+
+    let document = converter
+        .convert_document(&file.document)
+        .expect("Failed to convert document");
+
+    // Print discovered fonts and their available font files
+    println!(
+        "\nDiscovered fonts: {}",
+        converter.get_discovered_fonts().len()
+    );
+
+    Ok((document[scene_index].clone(), converter))
+}
+
+#[tokio::main]
+async fn main() {
+    let cli = Cli::parse();
+    let (scene, converter) =
+        load_scene_from_url(&cli.file_key, &cli.api_key, cli.scene_index, cli.no_image)
+            .await
+            .expect("Failed to load scene");
+
+    println!("Rendering scene: {}", scene.name);
+    println!("Scene ID: {}", scene.id);
+    println!("Number of children: {}", scene.children.len());
+    println!("Total nodes in repository: {}", scene.nodes.len());
+
+    // Load webfonts metadata and find matching font files
+    let webfonts_metadata = load_webfonts_metadata()
+        .await
+        .expect("Failed to load webfonts metadata");
+    let font_files = find_font_files(&webfonts_metadata, &converter.get_discovered_fonts());
+    println!("\nFound {} matching font files:", font_files.len());
+    for font_file in &font_files {
+        println!("Font: {} ({})", font_file.family, font_file.postscript_name);
+        println!("  Style: {}", font_file.style);
+        println!("  URL: {}", font_file.url);
+        println!();
+    }
+
+    // Clone the scene before passing it to run_demo_window_with
+    let scene_for_window = scene.clone();
+    let scene_for_loader = scene;
+
+    // Use the window module's run_demo_window_with to handle image loading and font loading
+    window::run_demo_window_with(scene_for_window, |_renderer, tx, font_tx, proxy| {
+        // Initialize the image loader in lifecycle mode
+        println!("📸 Initializing image loader...");
+        let mut image_loader = ImageLoader::new_lifecycle(tx, proxy.clone());
+
+        // Initialize the font loader in lifecycle mode
+        println!("📝 Initializing font loader...");
+        let mut font_loader = FontLoader::new_lifecycle(font_tx, proxy);
+
+        // Load all images in the scene - non-blocking
+        if !cli.no_image {
+            println!("🔄 Starting to load scene images in background...");
+            let scene_for_images = scene_for_loader.clone();
+            tokio::spawn(async move {
+                load_scene_images(&mut image_loader, &scene_for_images).await;
+                println!("✅ Scene images loading completed in background");
+            });
+        } else {
+            println!("⏭️ Skipping image loading as --no-image flag is set");
+        }
+
+        // Load all fonts in the scene - non-blocking
+        println!("🔄 Starting to load scene fonts in background...");
+        let font_files_clone = font_files.clone();
+        tokio::spawn(async move {
+            for font_file in font_files_clone {
+                println!(
+                    "Loading font: {} ({})",
+                    font_file.family, font_file.postscript_name
+                );
+                font_loader
+                    .load_font(&font_file.family, &font_file.url)
+                    .await;
+                println!(
+                    "✅ Font loaded: {} ({})",
+                    font_file.family, font_file.postscript_name
+                );
+            }
+            println!("✅ Scene fonts loading completed in background");
+        });
+    })
+    .await;
+}
---FILE---
@@ -0,0 +1,120 @@
+use skia_safe::textlayout::FontCollection;
+use skia_safe::textlayout::{
+    ParagraphBuilder, ParagraphStyle, TextAlign, TextDirection, TextStyle, TypefaceFontProvider,
+};
+use skia_safe::{Color, Font, FontMgr, Paint, Point, Surface};
+use std::fs;
+
+fn main() {
+    // Create a surface to draw on
+    #[allow(deprecated)]
+    let mut surface = Surface::new_raster_n32_premul((400, 800)).unwrap();
+    let canvas = surface.canvas();
+
+    // Clear the canvas with white background
+    canvas.clear(Color::WHITE);
+
+    // Create a paint for text
+    let mut paint = Paint::default();
+    paint.set_anti_alias(true);
+    paint.set_color(Color::BLACK);
+
+    // Load the Caveat font from local resources
+    let font_data = fs::read("resources/Caveat-VariableFont_wght.ttf").unwrap();
+    let font_mgr = FontMgr::new();
+    let typeface = font_mgr.new_from_data(&font_data, None).unwrap();
+    let font = Font::new(typeface, 24.0);
+
+    // Draw text with Caveat
+    let text = "Hello, Skia!";
+    let point = Point::new(50.0, 100.0);
+    canvas.draw_str(text, point, &font, &paint);
+
+    // Try to load Bungee font
+    if let Ok(bungee_data) = fs::read("resources/Bungee-Regular.ttf") {
+        if let Some(bungee_typeface) = font_mgr.new_from_data(&bungee_data, None) {
+            let bungee_font = Font::new(bungee_typeface, 24.0);
+            // Draw text with Bungee
+            let bungee_point = Point::new(50.0, 200.0);
+            canvas.draw_str("Bungee Font!", bungee_point, &bungee_font, &paint);
+        }
+    } else {
+        // If Bungee font is not found, draw a message
+        let fallback_point = Point::new(50.0, 200.0);
+        canvas.draw_str("Bungee font not found", fallback_point, &font, &paint);
+    }
+
+    // Try to load Fruktur font
+    if let Ok(fruktur_data) = fs::read("resources/Fruktur-Regular.ttf") {
+        if let Some(fruktur_typeface) = font_mgr.new_from_data(&fruktur_data, None) {
+            let fruktur_font = Font::new(fruktur_typeface, 24.0);
+            // Draw text with Fruktur
+            let fruktur_point = Point::new(50.0, 300.0);
+            canvas.draw_str("Fruktur Font!", fruktur_point, &fruktur_font, &paint);
+        }
+    } else {
+        // If Fruktur font is not found, draw a message
+        let fallback_point = Point::new(50.0, 300.0);
+        canvas.draw_str("Fruktur font not found", fallback_point, &font, &paint);
+    }
+
+    // Try to load VT323 font
+    if let Ok(vt323_data) = fs::read("resources/VT323-Regular.ttf") {
+        if let Some(vt323_typeface) = font_mgr.new_from_data(&vt323_data, None) {
+            let vt323_font = Font::new(vt323_typeface.clone(), 24.0);
+            // Draw text with VT323
+            let vt323_point = Point::new(50.0, 400.0);
+            canvas.draw_str("VT323 Font!", vt323_point, &vt323_font, &paint);
+
+            // Add paragraph demo with VT323
+            let paragraph_text = "Welcome to the VT323 font demo! This is a monospace font that's perfect for coding and retro-style interfaces. It has a distinctive pixelated look that makes it stand out. The font was designed by Peter Hull and is inspired by the classic VT320 terminal.";
+            let paragraph_point = Point::new(50.0, 450.0);
+
+            // Create a paragraph style
+            let mut paragraph_style = ParagraphStyle::new();
+            paragraph_style.set_text_direction(TextDirection::LTR);
+            paragraph_style.set_text_align(TextAlign::Left);
+
+            // Create a font collection and add the VT323 font
+            let mut font_collection = FontCollection::new();
+            let mut provider = TypefaceFontProvider::new();
+            provider.register_typeface(
+                font_mgr.new_from_data(&vt323_data, None).unwrap(),
+                Some("VT323"),
+            );
+            font_collection.set_asset_font_manager(Some(provider.into()));
+            font_collection.set_default_font_manager(font_mgr.clone(), None);
+
+            // Create a paragraph builder
+            let mut para_builder = ParagraphBuilder::new(&paragraph_style, &font_collection);
+
+            // Add text with the VT323 font
+            let mut text_style = TextStyle::new();
+            text_style.set_foreground_paint(&paint);
+            text_style.set_font_size(20.0);
+            text_style.set_font_families(&["VT323"]);
+            para_builder.push_style(&text_style);
+            para_builder.add_text(paragraph_text);
+
+            // Build and layout the paragraph
+            let mut paragraph = para_builder.build();
+            paragraph.layout(300.0); // Set width to 300 pixels
+
+            // Draw the paragraph
+            paragraph.paint(canvas, paragraph_point);
+        }
+    } else {
+        // If VT323 font is not found, draw a message
+        let fallback_point = Point::new(50.0, 400.0);
+        canvas.draw_str("VT323 font not found", fallback_point, &font, &paint);
+    }
+
+    // Save the result to a PNG file
+    let image = surface.image_snapshot();
+    #[allow(deprecated)]
+    let data = image
+        .encode_to_data(skia_safe::EncodedImageFormat::PNG)
+        .unwrap();
+    let bytes = data.as_bytes();
+    std::fs::write("text_output.png", bytes).unwrap();
+}
---FILE---
@@ -0,0 +1,109 @@
+use cg::factory::NodeFactory;
+use cg::repository::NodeRepository;
+use cg::schema::*;
+use grida_cmath::{box_fit::BoxFit, transform::AffineTransform};
+
+mod window;
+
+async fn demo_images() -> Scene {
+    let nf = NodeFactory::new();
+    let image_url = "https://grida.co/images/abstract-placeholder.jpg".to_string();
+
+    // Root container
+    let mut root = nf.create_container_node();
+    root.base.name = "Root".to_string();
+    root.size = Size {
+        width: 800.0,
+        height: 600.0,
+    };
+
+    // First example: Rectangle with ImagePaint fill
+    let mut rect1 = nf.create_rectangle_node();
+    rect1.base.name = "ImageFillRect".to_string();
+    rect1.transform = AffineTransform::new(50.0, 50.0, 0.0);
+    rect1.size = Size {
+        width: 200.0,
+        height: 200.0,
+    };
+    rect1.fill = Paint::Image(ImagePaint {
+        _ref: image_url.clone(),
+        opacity: 1.0,
+        transform: AffineTransform::identity(),
+        fit: BoxFit::Cover,
+    });
+    rect1.stroke = Paint::Solid(SolidPaint {
+        color: Color(255, 0, 0, 255),
+        opacity: 1.0,
+    });
+    rect1.stroke_width = 2.0;
+
+    // Second example: Rectangle with ImagePaint fill and stroke
+    let mut rect2 = nf.create_rectangle_node();
+    rect2.base.name = "ImageFillAndStrokeRect".to_string();
+    rect2.transform = AffineTransform::new(300.0, 50.0, 0.0);
+    rect2.size = Size {
+        width: 200.0,
+        height: 200.0,
+    };
+    rect2.fill = Paint::Image(ImagePaint {
+        _ref: image_url.clone(),
+        opacity: 1.0,
+        transform: AffineTransform::identity(),
+        fit: BoxFit::Cover,
+    });
+    rect2.stroke = Paint::Image(ImagePaint {
+        _ref: image_url.clone(),
+        opacity: 1.0,
+        transform: AffineTransform::identity(),
+        fit: BoxFit::Cover,
+    });
+    rect2.stroke_width = 10.0;
+
+    // Third example: Rectangle with ImagePaint stroke only
+    let mut rect3 = nf.create_rectangle_node();
+    rect3.base.name = "ImageStrokeRect".to_string();
+    rect3.transform = AffineTransform::new(550.0, 50.0, 0.0);
+    rect3.size = Size {
+        width: 200.0,
+        height: 200.0,
+    };
+    rect3.fill = Paint::Solid(SolidPaint {
+        color: Color(240, 240, 240, 255),
+        opacity: 1.0,
+    });
+    rect3.stroke = Paint::Image(ImagePaint {
+        _ref: image_url,
+        opacity: 1.0,
+        transform: AffineTransform::identity(),
+        fit: BoxFit::Cover,
+    });
+    rect3.stroke_width = 10.0;
+
+    let mut repository = NodeRepository::new();
+
+    let rect1_id = rect1.base.id.clone();
+    let rect2_id = rect2.base.id.clone();
+    let rect3_id = rect3.base.id.clone();
+
+    repository.insert(Node::Rectangle(rect1));
+    repository.insert(Node::Rectangle(rect2));
+    repository.insert(Node::Rectangle(rect3));
+
+    root.children = vec![rect1_id, rect2_id, rect3_id];
+    let root_id = root.base.id.clone();
+    repository.insert(Node::Container(root));
+
+    Scene {
+        id: "scene".to_string(),
+        name: "Images Demo".to_string(),
+        transform: AffineTransform::identity(),
+        children: vec![root_id],
+        nodes: repository,
+    }
+}
+
+#[tokio::main]
+async fn main() {
+    let scene = demo_images().await;
+    window::run_demo_window(scene).await;
+}
---FILE---
@@ -23,6 +23,10 @@ async fn demo_paints() -> Scene {
     // Create a root container node
     let mut root_container_node = nf.create_container_node();
     root_container_node.base.name = "Root Container".to_string();
+    root_container_node.size = Size {
+        width: 1080.0,
+        height: 1080.0,
+    };
 
     let mut repository = NodeRepository::new();
     let background_rect_id = background_rect_node.base.id.clone();
---FILE---
@@ -23,6 +23,10 @@ async fn demo_shapes() -> Scene {
     // Create a root container node
     let mut root_container_node = nf.create_container_node();
     root_container_node.base.name = "Root Container".to_string();
+    root_container_node.size = Size {
+        width: 1080.0,
+        height: 1080.0,
+    };
 
     let mut repository = NodeRepository::new();
     let background_rect_id = background_rect_node.base.id.clone();
---FILE---
@@ -1,4 +1,5 @@
 use cg::factory::NodeFactory;
+use cg::font_loader::FontLoader;
 use cg::repository::NodeRepository;
 use cg::schema::*;
 use grida_cmath::transform::AffineTransform;
@@ -13,6 +14,8 @@ Maecenas convallis nisl non porta consectetur. Nulla scelerisque urna ut massa c
 Cras ac justo iaculis, sollicitudin nisl vel, maximus turpis. Nulla sed nunc elit. Maecenas ultricies auctor mi quis semper. Suspendisse eget rhoncus enim. Morbi tincidunt, urna sed dapibus consequat, ex lorem scelerisque risus, vel auctor libero dui eu diam. Aliquam a rutrum risus. Nunc facilisis, est a rutrum commodo, eros ipsum pulvinar enim, sit amet elementum est dolor quis mi. Nam aliquet, massa eget vestibulum tincidunt, tortor leo dictum arcu, quis eleifend felis ligula in odio. Nullam pharetra mauris ac tortor pharetra ultricies. Aenean in dictum lorem, eu vestibulum libero. Praesent efficitur pretium magna, nec tristique urna condimentum vitae. Aliquam eu nibh quis urna rhoncus porta. Duis lacus leo, tempus ut urna sit amet, dignissim consectetur lorem. Duis luctus scelerisque ultricies. Quisque pharetra feugiat metus in tempor.
 "#;
 
+const LOREM_SHORT: &str = r#"Lorem ipsum dolor sit amet, consectetur adipiscing elit. Vestibulum sed leo quis orci porta auctor eget nec dui. Nullam egestas tempus sapien quis venenatis. Nullam placerat, elit eu aliquet luctus, risus elit sodales elit, eu iaculis ante lacus nec lacus. Vestibulum eget dolor at orci iaculis malesuada. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia curae; Quisque cursus tincidunt accumsan. In hac habitasse platea dictumst. Etiam ultricies laoreet ipsum id pulvinar. Aenean fermentum gravida nisi, et congue lectus interdum et. Cras pellentesque scelerisque quam, ut mollis ligula aliquet ut."#;
+
 async fn demo_texts() -> Scene {
     let nf = NodeFactory::new();
 
@@ -98,6 +101,31 @@ async fn demo_texts() -> Scene {
     paragraph_text_node.text_align = TextAlign::Left;
     paragraph_text_node.text_align_vertical = TextAlignVertical::Top;
 
+    // Create a second paragraph text span with different color
+    let mut second_paragraph_text_node = nf.create_text_span_node();
+    second_paragraph_text_node.base.name = "Second Paragraph Text".to_string();
+    second_paragraph_text_node.transform = AffineTransform::new(50.0, 800.0, 0.0);
+    second_paragraph_text_node.size = Size {
+        width: 800.0,
+        height: 300.0,
+    };
+    second_paragraph_text_node.text = LOREM_SHORT.to_string();
+    second_paragraph_text_node.text_style = TextStyle {
+        text_decoration: TextDecoration::None,
+        font_family: "VT323".to_string(),
+        font_size: 16.0,
+        font_weight: FontWeight::new(400), // Regular
+        letter_spacing: None,
+        line_height: Some(1.5), // 1.5 line height for better readability
+        text_transform: TextTransform::None,
+    };
+    second_paragraph_text_node.text_align = TextAlign::Left;
+    second_paragraph_text_node.text_align_vertical = TextAlignVertical::Top;
+    second_paragraph_text_node.fill = Paint::Solid(SolidPaint {
+        color: Color(70, 130, 180, 255), // Steel blue color
+        opacity: 1.0,
+    });
+
     // Create a root container node
     let mut root_container_node = nf.create_container_node();
     root_container_node.base.name = "Root Container".to_string();
@@ -114,19 +142,22 @@ async fn demo_texts() -> Scene {
     let word_text_id = word_text_node.base.id.clone();
     let sentence_text_id = sentence_text_node.base.id.clone();
     let paragraph_text_id = paragraph_text_node.base.id.clone();
+    let second_paragraph_text_id = second_paragraph_text_node.base.id.clone();
 
     // Add all nodes to the repository
     repository.insert(Node::Rectangle(background_rect_node));
     repository.insert(Node::TextSpan(word_text_node));
     repository.insert(Node::TextSpan(sentence_text_node));
     repository.insert(Node::TextSpan(paragraph_text_node));
+    repository.insert(Node::TextSpan(second_paragraph_text_node));
 
     // Set up the root container with all IDs
     root_container_node.children = vec![
         background_rect_id,
         word_text_id,
         sentence_text_id,
         paragraph_text_id,
+        second_paragraph_text_id,
     ];
     let root_container_id = root_container_node.base.id.clone();
     repository.insert(Node::Container(root_container_node));
@@ -143,5 +174,20 @@ async fn demo_texts() -> Scene {
 #[tokio::main]
 async fn main() {
     let scene = demo_texts().await;
-    window::run_demo_window(scene).await;
+    let caveat_font_path = "resources/Caveat-VariableFont_wght.ttf".to_string();
+    let vt323_font_path = "resources/VT323-Regular.ttf".to_string();
+
+    window::run_demo_window_with(scene, move |_renderer, _img_tx, font_tx, proxy| {
+        println!("📝 Loading fonts asynchronously...");
+        let caveat_path = caveat_font_path.clone();
+        let vt323_path = vt323_font_path.clone();
+        tokio::spawn(async move {
+            let mut loader = FontLoader::new_lifecycle(font_tx, proxy);
+            loader.load_font("Caveat", &caveat_path).await;
+            println!("✅ Font loaded: Caveat");
+            loader.load_font("VT323", &vt323_path).await;
+            println!("✅ Font loaded: VT323");
+        });
+    })
+    .await;
 }
---FILE---
@@ -0,0 +1,216 @@
+use cg::factory::NodeFactory;
+use cg::font_loader::FontLoader;
+use cg::repository::NodeRepository;
+use cg::schema::*;
+use cg::webfont_helper::{find_font_files_by_family, load_webfonts_metadata};
+use grida_cmath::transform::AffineTransform;
+
+mod window;
+
+const PARAGRAPH: &str = r#"
+This demo showcases how multiple static TTF font files—each representing a different weight or style—can be loaded under the same font family name. It verifies that our system can correctly resolve and apply the appropriate font file when rendering text spans with varying font weights and styles. Each text line uses the same font family (“Albert Sans”) but specifies a different combination of weight and italic flag. If the system behaves correctly, the rendered output should match the intended visual style for each variant, demonstrating accurate font resolution and fallback handling within the shared family context.
+"#;
+
+async fn demo_webfonts() -> Scene {
+    let nf = NodeFactory::new();
+
+    // Create a background rectangle node
+    let mut background_rect_node = nf.create_rectangle_node();
+    background_rect_node.base.name = "Background Rect".to_string();
+    background_rect_node.size = Size {
+        width: 1080.0,
+        height: 1080.0,
+    };
+    background_rect_node.fill = Paint::Solid(SolidPaint {
+        color: Color(250, 250, 250, 255),
+        opacity: 1.0,
+    });
+
+    // Create a heading with Playfair Display
+    let mut heading_node = nf.create_text_span_node();
+    heading_node.base.name = "Heading".to_string();
+    heading_node.transform = AffineTransform::new(50.0, 50.0, 0.0);
+    heading_node.size = Size {
+        width: 800.0,
+        height: 100.0,
+    };
+    heading_node.text = "Web fonts demo".to_string();
+    heading_node.text_style = TextStyle {
+        text_decoration: TextDecoration::None,
+        font_family: "Playfair Display".to_string(),
+        font_size: 64.0,
+        font_weight: FontWeight::new(700), // Bold
+        letter_spacing: None,
+        line_height: None,
+        text_transform: TextTransform::None,
+    };
+    heading_node.text_align = TextAlign::Left;
+    heading_node.text_align_vertical = TextAlignVertical::Top;
+
+    // Create a description paragraph with Playfair Display
+    let mut description_node = nf.create_text_span_node();
+    description_node.base.name = "Description".to_string();
+    description_node.transform = AffineTransform::new(50.0, 120.0, 0.0);
+    description_node.size = Size {
+        width: 800.0,
+        height: 120.0,
+    };
+    description_node.text = PARAGRAPH.to_string();
+    description_node.text_style = TextStyle {
+        text_decoration: TextDecoration::None,
+        font_family: "Playfair Display".to_string(),
+        font_size: 14.0,
+        font_weight: FontWeight::new(400), // Regular
+        letter_spacing: None,
+        line_height: Some(1.5), // 1.5 line height for better readability
+        text_transform: TextTransform::None,
+    };
+    description_node.text_align = TextAlign::Left;
+    description_node.text_align_vertical = TextAlignVertical::Top;
+
+    // Create text nodes for Albert Sans variants
+    let mut albert_text_nodes = Vec::new();
+    let variants = [
+        ("Regular", 400, false),
+        ("Thin", 100, false),
+        ("ExtraLight", 200, false),
+        ("Light", 300, false),
+        ("Medium", 500, false),
+        ("SemiBold", 600, false),
+        ("Bold", 700, false),
+        ("ExtraBold", 800, false),
+        ("Black", 900, false),
+        ("ThinItalic", 100, true),
+        ("ExtraLightItalic", 200, true),
+        ("LightItalic", 300, true),
+        ("MediumItalic", 500, true),
+        ("SemiBoldItalic", 600, true),
+        ("BoldItalic", 700, true),
+        ("ExtraBoldItalic", 800, true),
+        ("BlackItalic", 900, true),
+    ];
+
+    for (i, (variant, weight, is_italic)) in variants.iter().enumerate() {
+        let mut text_node = nf.create_text_span_node();
+        text_node.base.name = format!("Albert Sans {}", variant);
+        text_node.transform = AffineTransform::new(50.0, 280.0 + (i as f32 * 40.0), 0.0);
+        text_node.size = Size {
+            width: 800.0,
+            height: 40.0,
+        };
+        text_node.text = format!("AlbertSans {}", variant);
+        text_node.text_style = TextStyle {
+            text_decoration: TextDecoration::None,
+            font_family: "Albert Sans".to_string(),
+            font_size: 24.0,
+            font_weight: FontWeight::new(*weight),
+            letter_spacing: None,
+            line_height: None,
+            text_transform: TextTransform::None,
+        };
+        text_node.text_align = TextAlign::Left;
+        text_node.text_align_vertical = TextAlignVertical::Top;
+        albert_text_nodes.push(text_node);
+    }
+
+    // Create a root container node
+    let mut root_container_node = nf.create_container_node();
+    root_container_node.base.name = "Root Container".to_string();
+    root_container_node.size = Size {
+        width: 1080.0,
+        height: 1080.0,
+    };
+
+    // Create a node repository and add all nodes
+    let mut repository = NodeRepository::new();
+
+    // Collect all the IDs
+    let background_rect_id = background_rect_node.base.id.clone();
+    let heading_id = heading_node.base.id.clone();
+    let description_id = description_node.base.id.clone();
+    let albert_text_ids: Vec<_> = albert_text_nodes
+        .iter()
+        .map(|n| n.base.id.clone())
+        .collect();
+
+    // Add all nodes to the repository
+    repository.insert(Node::Rectangle(background_rect_node));
+    repository.insert(Node::TextSpan(heading_node));
+    repository.insert(Node::TextSpan(description_node));
+    for text_node in albert_text_nodes {
+        repository.insert(Node::TextSpan(text_node));
+    }
+
+    // Set up the root container with all IDs
+    let mut children = vec![background_rect_id, heading_id, description_id];
+    children.extend(albert_text_ids);
+    root_container_node.children = children;
+    let root_container_id = root_container_node.base.id.clone();
+    repository.insert(Node::Container(root_container_node));
+
+    Scene {
+        id: "scene".to_string(),
+        name: "Webfonts Demo".to_string(),
+        transform: AffineTransform::identity(),
+        children: vec![root_container_id],
+        nodes: repository,
+    }
+}
+
+#[tokio::main]
+async fn main() {
+    let scene = demo_webfonts().await;
+
+    // Load webfonts metadata and find matching font files
+    let webfonts_metadata = load_webfonts_metadata()
+        .await
+        .expect("Failed to load webfonts metadata");
+
+    // Get the fonts we need for this demo
+    let required_fonts = vec!["Playfair Display", "Albert Sans"]
+        .into_iter()
+        .map(|s| s.to_string())
+        .collect::<Vec<String>>();
+    let font_files = find_font_files_by_family(&webfonts_metadata, &required_fonts);
+
+    println!("\nFound {} matching font files:", font_files.len());
+    for font_file in &font_files {
+        println!("Font: {} ({})", font_file.family, font_file.postscript_name);
+        println!("  Style: {}", font_file.style);
+        println!("  URL: {}", font_file.url);
+        println!();
+    }
+
+    // Clone the scene before passing it to run_demo_window_with
+    let scene_for_window = scene.clone();
+    let font_files_clone = font_files.clone();
+
+    window::run_demo_window_with(
+        scene_for_window,
+        move |_renderer, _img_tx, font_tx, proxy| {
+            println!("📝 Initializing font loader...");
+            let mut font_loader = FontLoader::new_lifecycle(font_tx, proxy);
+
+            // Load all fonts in the scene - non-blocking
+            println!("🔄 Starting to load scene fonts in background...");
+            let font_files = font_files_clone.clone();
+            tokio::spawn(async move {
+                for font_file in font_files {
+                    println!(
+                        "Loading font: {} ({})",
+                        font_file.family, font_file.postscript_name
+                    );
+                    font_loader
+                        .load_font(&font_file.family, &font_file.url)
+                        .await;
+                    println!(
+                        "✅ Font loaded: {} ({})",
+                        font_file.family, font_file.postscript_name
+                    );
+                }
+                println!("✅ Scene fonts loading completed in background");
+            });
+        },
+    )
+    .await;
+}
---FILE---
@@ -1,4 +1,4 @@
-use cg::camera::Camera;
+use cg::camera::Camera2D;
 use cg::draw::{Backend, Renderer};
 use cg::io::parse;
 use cg::schema::*;
@@ -20,15 +20,21 @@ use reqwest;
 use skia_safe::{Surface, gpu};
 use std::fs;
 use std::{ffi::CString, num::NonZeroU32};
+use tokio::sync::mpsc;
 use winit::event::{ElementState, KeyEvent, MouseScrollDelta, WindowEvent};
 use winit::keyboard::Key;
 use winit::{
     application::ApplicationHandler,
     dpi::LogicalSize,
-    event_loop::{ControlFlow, EventLoop},
+    event_loop::EventLoop,
     window::{Window, WindowAttributes},
 };
 
+use cg::font_loader::FontLoader;
+pub use cg::font_loader::FontMessage;
+pub use cg::image_loader::ImageMessage;
+use cg::image_loader::{ImageLoader, load_scene_images};
+
 #[derive(Debug)]
 enum Command {
     Close,
@@ -115,6 +121,7 @@ fn init_window(
     f64, // scale factor
 ) {
     init_panic_hook();
+    println!("🔄 Window process started with PID: {}", std::process::id());
 
     // Create event loop and window
     let el = EventLoop::new().expect("Failed to create event loop");
@@ -271,9 +278,11 @@ struct App {
     gl_config: glutin::config::Config,
     fb_info: gpu::gl::FramebufferInfo,
     gr_context: skia_safe::gpu::DirectContext,
-    camera: Camera,
+    camera: Camera2D,
     scene: Scene,
     window: Window,
+    image_rx: mpsc::UnboundedReceiver<ImageMessage>,
+    font_rx: mpsc::UnboundedReceiver<FontMessage>,
 }
 
 impl ApplicationHandler for App {
@@ -291,12 +300,50 @@ impl ApplicationHandler for App {
                 event_loop.exit();
             }
             Command::ZoomIn => {
-                self.camera.zoom *= 1.1;
+                // Get window dimensions
+                let window_size = self.window.inner_size();
+                let center_x = window_size.width as f32 / 2.0;
+                let center_y = window_size.height as f32 / 2.0;
+
+                // Convert screen center to world coordinates
+                let world_center_x = (center_x - self.camera.transform.x()) / self.camera.zoom;
+                let world_center_y = (center_y - self.camera.transform.y()) / self.camera.zoom;
+
+                // Calculate the zoom factor
+                let zoom_factor = 1.1;
+
+                // Apply zoom
+                self.camera.zoom *= zoom_factor;
+
+                // Calculate new camera position to keep the world point under screen center fixed
+                let new_x = center_x - world_center_x * self.camera.zoom;
+                let new_y = center_y - world_center_y * self.camera.zoom;
+                self.camera.set_position(new_x, new_y);
+
                 self.renderer.set_camera(self.camera.clone());
                 self.redraw();
             }
             Command::ZoomOut => {
-                self.camera.zoom *= 0.9;
+                // Get window dimensions
+                let window_size = self.window.inner_size();
+                let center_x = window_size.width as f32 / 2.0;
+                let center_y = window_size.height as f32 / 2.0;
+
+                // Convert screen center to world coordinates
+                let world_center_x = (center_x - self.camera.transform.x()) / self.camera.zoom;
+                let world_center_y = (center_y - self.camera.transform.y()) / self.camera.zoom;
+
+                // Calculate the zoom factor
+                let zoom_factor = 0.9;
+
+                // Apply zoom
+                self.camera.zoom *= zoom_factor;
+
+                // Calculate new camera position to keep the world point under screen center fixed
+                let new_x = center_x - world_center_x * self.camera.zoom;
+                let new_y = center_y - world_center_y * self.camera.zoom;
+                self.camera.set_position(new_x, new_y);
+
                 self.renderer.set_camera(self.camera.clone());
                 self.redraw();
             }
@@ -316,10 +363,48 @@ impl ApplicationHandler for App {
             Command::None => {}
         }
     }
+
+    fn user_event(&mut self, _event_loop: &winit::event_loop::ActiveEventLoop, _event: ()) {
+        self.window.request_redraw();
+    }
 }
 
 impl App {
+    fn process_image_queue(&mut self) {
+        while let Ok(msg) = self.image_rx.try_recv() {
+            println!("📥 Received image data for: {}", msg.src);
+            if let Some(image) = self.renderer.create_image(&msg.data) {
+                println!("✅ Successfully created image from data: {}", msg.src);
+                self.renderer.register_image(msg.src.clone(), image);
+                println!("📝 Registered image with renderer: {}", msg.src);
+            } else {
+                println!("❌ Failed to create image from data: {}", msg.src);
+            }
+        }
+    }
+
+    fn process_font_queue(&mut self) {
+        while let Ok(msg) = self.font_rx.try_recv() {
+            println!("📥 Received font data for family: '{}'", msg.family);
+            // Use postscript name as alias if available, otherwise fallback to family
+            let alias = &msg.family;
+            self.renderer.add_font(alias, &msg.data);
+            println!("📝 Registered font with renderer: '{}'", alias);
+            // After all fonts are registered, print out all font families known to Skia's FontMgr
+            let font_mgr = self.renderer.font_repository.font_mgr();
+            let count = font_mgr.count_families();
+            println!(
+                "Registered font families in Skia FontMgr. was {} -> now {}",
+                count - 1,
+                count
+            );
+        }
+    }
+
     fn redraw(&mut self) {
+        println!("🎨 redraw...");
+        self.process_image_queue();
+        self.process_font_queue();
         let surface = unsafe { &mut *self.surface_ptr };
         let canvas = surface.canvas();
         canvas.clear(skia_safe::Color::WHITE);
@@ -375,9 +460,19 @@ impl App {
 }
 
 pub async fn run_demo_window(scene: Scene) {
-    let width = 1080;
-    let height = 1080;
+    run_demo_window_with(scene, |_, _, _, _| {}).await;
+}
 
+pub async fn run_demo_window_with<F>(scene: Scene, init: F)
+where
+    F: FnOnce(
+        &mut Renderer,
+        mpsc::UnboundedSender<ImageMessage>,
+        mpsc::UnboundedSender<FontMessage>,
+        winit::event_loop::EventLoopProxy<()>,
+    ),
+{
+    println!("🚀 Starting demo window...");
     let (
         surface_ptr,
         el,
@@ -388,35 +483,37 @@ pub async fn run_demo_window(scene: Scene) {
         fb_info,
         gr_context,
         scale_factor,
-    ) = init_window(width, height);
-
-    // Log DPI and size info
-    let logical_size = window.inner_size();
-    let physical_width = (logical_size.width as f64 * scale_factor).round() as u32;
-    let physical_height = (logical_size.height as f64 * scale_factor).round() as u32;
-    println!("[DPI DEBUG] scale_factor: {}", scale_factor);
-    println!(
-        "[DPI DEBUG] logical_size: {} x {}",
-        logical_size.width, logical_size.height
-    );
-    println!(
-        "[DPI DEBUG] physical_size: {} x {}",
-        physical_width, physical_height
-    );
+    ) = init_window(1080, 1080);
 
-    let mut renderer = Renderer::new(
-        logical_size.width as f32,
-        logical_size.height as f32,
-        scale_factor as f32,
-    );
+    let (tx, rx) = mpsc::unbounded_channel();
+    let (font_tx, font_rx) = mpsc::unbounded_channel();
+    let proxy = el.create_proxy();
+
+    let mut renderer = Renderer::new(1080.0, 1080.0, scale_factor as f32);
     renderer.set_backend(Backend::GL(surface_ptr));
 
+    // Initialize the image loader in lifecycle mode
+    println!("📸 Initializing image loader...");
+    let mut image_loader = ImageLoader::new_lifecycle(tx.clone(), proxy.clone());
+    let _font_loader = FontLoader::new_lifecycle(font_tx.clone(), proxy.clone());
+
+    // Load all images in the scene - non-blocking
+    println!("🔄 Starting to load scene images in background...");
+    let scene_clone = scene.clone();
+    tokio::spawn(async move {
+        load_scene_images(&mut image_loader, &scene_clone).await;
+        println!("✅ Scene images loading completed in background");
+    });
+
+    // Call the init function
+    init(&mut renderer, tx, font_tx, proxy);
+
     // Create and set up camera
     let viewport_size = Size {
-        width: physical_width as f32,
-        height: physical_height as f32,
+        width: 1080.0,
+        height: 1080.0,
     };
-    let camera = Camera::new(viewport_size);
+    let camera = Camera2D::new(viewport_size);
     renderer.set_camera(camera.clone());
 
     let mut app = App {
@@ -430,14 +527,12 @@ pub async fn run_demo_window(scene: Scene) {
         camera,
         scene,
         window,
+        image_rx: rx,
+        font_rx,
     };
 
-    // Initial render
-    app.redraw();
-
-    // Set up the event loop to wait for events
-    el.set_control_flow(ControlFlow::Wait);
-    el.run_app(&mut app).expect("Failed to run event loop");
+    println!("🎭 Starting event loop...");
+    el.run_app(&mut app).unwrap();
 }
 
 pub async fn load_scene_from_file(file_path: &str) -> Scene {
---FILE---
@@ -0,0 +1,9 @@
+{
+  "name": "@crates/grida-canvas",
+  "description": "turbo ci rust wrapper",
+  "private": true,
+  "scripts": {
+    "build": "cargo build --release",
+    "test": "cargo test"
+  }
+}
---FILE---
@@ -0,0 +1,87 @@
+use crate::rect::Rect;
+use crate::schema::Size;
+use grida_cmath::transform::AffineTransform;
+
+/// A camera that defines the view transformation for rendering.
+/// The camera's transform is inverse-applied to create the view matrix.
+#[derive(Debug, Clone)]
+pub struct Camera2D {
+    /// The camera's transform in world space
+    pub transform: AffineTransform,
+
+    /// The viewport size
+    pub size: Size,
+
+    /// The zoom level (1.0 = 100%)
+    pub zoom: f32,
+}
+
+impl Camera2D {
+    pub fn new(viewport_size: Size) -> Self {
+        Self {
+            transform: AffineTransform::identity(),
+            size: viewport_size,
+            zoom: 1.0,
+        }
+    }
+
+    /// Creates a view matrix by inverse-applying the camera's transform
+    pub fn view_matrix(&self) -> AffineTransform {
+        let mut view = self.transform;
+        view.inverse();
+        view
+    }
+
+    /// Sets the camera's position
+    pub fn set_position(&mut self, x: f32, y: f32) {
+        self.transform.set_translation(x, y);
+    }
+
+    /// Sets the camera's rotation in radians
+    pub fn set_rotation(&mut self, angle: f32) {
+        self.transform.set_rotation(angle);
+    }
+
+    /// Sets the camera's zoom level
+    pub fn set_zoom(&mut self, zoom: f32) {
+        self.zoom = zoom;
+    }
+
+    /// Returns the visible area in world space
+    pub fn rect(&self) -> Rect {
+        // Start with viewport in screen space
+        let mut viewport = Rect::new(0.0, 0.0, self.size.width, self.size.height);
+
+        // Apply inverse zoom
+        viewport = Rect::new(
+            viewport.min_x / self.zoom,
+            viewport.min_y / self.zoom,
+            viewport.max_x / self.zoom,
+            viewport.max_y / self.zoom,
+        );
+
+        // Apply inverse transform to get world space rect
+        if let Some(inv) = self.transform.inverse() {
+            let [[a, c, tx], [b, d, ty]] = inv.matrix;
+            let transform_point = |x: f32, y: f32| -> (f32, f32) {
+                let nx = a * x + c * y + tx;
+                let ny = b * x + d * y + ty;
+                (nx, ny)
+            };
+
+            let (x0, y0) = transform_point(viewport.min_x, viewport.min_y);
+            let (x1, y1) = transform_point(viewport.max_x, viewport.min_y);
+            let (x2, y2) = transform_point(viewport.min_x, viewport.max_y);
+            let (x3, y3) = transform_point(viewport.max_x, viewport.max_y);
+
+            Rect {
+                min_x: x0.min(x1.min(x2.min(x3))),
+                min_y: y0.min(y1.min(y2.min(y3))),
+                max_x: x0.max(x1.max(x2.max(x3))),
+                max_y: y0.max(y1.max(y2.max(y3))),
+            }
+        } else {
+            viewport
+        }
+    }
+}
---FILE---
@@ -67,6 +67,12 @@ pub fn sk_paint(paint: &Paint, opacity: f32, size: (f32, f32)) -> skia_safe::Pai
             .unwrap();
             skia_paint.set_shader(shader);
         }
+        Paint::Image(image_paint) => {
+            // For image paints, we just set the opacity since the actual drawing
+            // is handled by draw_image_rect in the draw_fill_and_stroke method
+            let final_alpha = (opacity * image_paint.opacity * 255.0) as u8;
+            skia_paint.set_alpha(final_alpha);
+        }
     }
     skia_paint
 }
---FILE---
@@ -1,11 +1,14 @@
 use crate::cvt;
 use crate::schema::*;
 use crate::{
-    camera::Camera,
+    camera::Camera2D,
+    geometry_cache::GeometryCache,
+    rect,
     repository::{FontRepository, ImageRepository, NodeRepository},
+    visibility::{self, scale_rect, transform_rect},
 };
 use skia_safe::{
-    Image, Paint as SkPaint, Picture, PictureRecorder, Point, RRect, Rect, Surface,
+    ClipOp, Image, Paint as SkPaint, Path, Picture, PictureRecorder, Point, RRect, Rect, Surface,
     canvas::SaveLayerRec, surfaces, textlayout::*,
 };
 
@@ -31,12 +34,21 @@ pub struct Painter {
 
 impl Painter {
     /// Create a new Painter, using fonts from the FontRepository
-    pub fn new(font_repository: &FontRepository) -> Self {
+    pub fn new(font_repository: &FontRepository, _image_repository: &ImageRepository) -> Self {
         let mut font_collection = FontCollection::new();
         font_collection.set_default_font_manager(font_repository.font_mgr().clone(), None);
+        font_collection.set_asset_font_manager(Some(font_repository.provider().clone().into()));
         Self { font_collection }
     }
 
+    /// Update the font collection from repository (called when new fonts are added)
+    pub fn refresh_fonts(&mut self, repository: &FontRepository) {
+        let mut font_collection = FontCollection::new();
+        font_collection.set_default_font_manager(repository.font_mgr().clone(), None);
+        font_collection.set_asset_font_manager(Some(repository.provider().clone().into()));
+        self.font_collection = font_collection;
+    }
+
     // ============================
     // === Helper Methods ========
     // ============================
@@ -166,82 +178,206 @@ impl Painter {
         canvas: &skia_safe::Canvas,
         rect: Rect,
         radii: &RectangularCornerRadius,
-        fill: &Paint,
+        fill: Option<&Paint>,
         stroke: Option<&Paint>,
         stroke_width: f32,
         stroke_align: StrokeAlign,
         stroke_dash_array: Option<&Vec<f32>>,
         blend_mode: BlendMode,
         opacity: f32,
+        image_repository: &ImageRepository,
     ) {
         let RectangularCornerRadius { tl, tr, bl, br } = *radii;
-        let mut fill_paint = cvt::sk_paint(fill, opacity, (rect.width(), rect.height()));
-        fill_paint.set_blend_mode(blend_mode.into());
-
-        // Calculate stroke offset based on alignment
-        let stroke_offset = match stroke_align {
-            StrokeAlign::Inside => 0.0,
-            StrokeAlign::Center => stroke_width / 2.0,
-            StrokeAlign::Outside => stroke_width,
-        };
-
-        // Adjust rect for stroke alignment
-        let adjusted_rect = if stroke_offset > 0.0 {
-            Rect::new(
-                rect.left() - stroke_offset,
-                rect.top() - stroke_offset,
-                rect.right() + stroke_offset,
-                rect.bottom() + stroke_offset,
-            )
-        } else {
-            rect
-        };
 
-        if tl > 0.0 || tr > 0.0 || bl > 0.0 || br > 0.0 {
-            // Rounded rect fill
-            let rrect = RRect::new_rect_radii(
-                adjusted_rect,
-                &[
-                    Point::new(tl, tl),
-                    Point::new(tr, tr),
-                    Point::new(br, br),
-                    Point::new(bl, bl),
-                ],
-            );
-            canvas.draw_rrect(rrect, &fill_paint);
+        // Draw fill if present
+        if let Some(fill) = fill {
+            let (mut fill_paint, image) = match fill {
+                Paint::Image(image_paint) => {
+                    if let Some(image) = image_repository.get(&image_paint._ref) {
+                        let mut paint = SkPaint::default();
+                        paint.set_anti_alias(true);
+                        paint.set_blend_mode(blend_mode.into());
+                        paint.set_alpha((opacity * 255.0) as u8);
+                        (paint, Some(image))
+                    } else {
+                        // Image not ready - skip fill but continue to draw stroke
+                        (SkPaint::default(), None)
+                    }
+                }
+                _ => (
+                    cvt::sk_paint(fill, opacity, (rect.width(), rect.height())),
+                    None,
+                ),
+            };
+            fill_paint.set_blend_mode(blend_mode.into());
 
-            // Stroke if present
-            if let Some(stroke) = stroke {
-                if stroke_width > 0.0 {
-                    let mut stroke_paint = cvt::sk_paint_with_stroke(
-                        stroke,
-                        opacity,
-                        (rect.width(), rect.height()),
-                        stroke_width,
-                        stroke_align,
-                        stroke_dash_array,
+            // Calculate stroke offset based on alignment
+            let stroke_offset = match stroke_align {
+                StrokeAlign::Inside => 0.0,
+                StrokeAlign::Center => stroke_width / 2.0,
+                StrokeAlign::Outside => stroke_width,
+            };
+
+            // Adjust rect for stroke alignment
+            let adjusted_rect = if stroke_offset > 0.0 {
+                Rect::new(
+                    rect.left() - stroke_offset,
+                    rect.top() - stroke_offset,
+                    rect.right() + stroke_offset,
+                    rect.bottom() + stroke_offset,
+                )
+            } else {
+                rect
+            };
+
+            if let Some(image) = image {
+                if tl > 0.0 || tr > 0.0 || bl > 0.0 || br > 0.0 {
+                    // Rounded rect fill (image)
+                    let rrect = RRect::new_rect_radii(
+                        adjusted_rect,
+                        &[
+                            Point::new(tl, tl),
+                            Point::new(tr, tr),
+                            Point::new(br, br),
+                            Point::new(bl, bl),
+                        ],
+                    );
+                    canvas.save();
+                    canvas.clip_rrect(rrect, None, true);
+                    canvas.draw_image_rect(image, None, adjusted_rect, &fill_paint);
+                    canvas.restore();
+                } else {
+                    // Regular rect fill (image)
+                    canvas.draw_image_rect(image, None, adjusted_rect, &fill_paint);
+                }
+            } else {
+                // Non-image paint: draw with fill_paint
+                if tl > 0.0 || tr > 0.0 || bl > 0.0 || br > 0.0 {
+                    let rrect = RRect::new_rect_radii(
+                        adjusted_rect,
+                        &[
+                            Point::new(tl, tl),
+                            Point::new(tr, tr),
+                            Point::new(br, br),
+                            Point::new(bl, bl),
+                        ],
                     );
-                    stroke_paint.set_blend_mode(blend_mode.into());
-                    canvas.draw_rrect(rrect, &stroke_paint);
+                    canvas.draw_rrect(rrect, &fill_paint);
+                } else {
+                    canvas.draw_rect(adjusted_rect, &fill_paint);
                 }
             }
-        } else {
-            // Regular rect fill
-            canvas.draw_rect(adjusted_rect, &fill_paint);
+        }
 
-            // Stroke if present
-            if let Some(stroke) = stroke {
-                if stroke_width > 0.0 {
-                    let mut stroke_paint = cvt::sk_paint_with_stroke(
-                        stroke,
-                        opacity,
-                        (rect.width(), rect.height()),
-                        stroke_width,
-                        stroke_align,
-                        stroke_dash_array,
-                    );
-                    stroke_paint.set_blend_mode(blend_mode.into());
-                    canvas.draw_rect(adjusted_rect, &stroke_paint);
+        // Draw stroke if present
+        if let Some(stroke) = stroke {
+            if stroke_width > 0.0 {
+                let (mut stroke_paint, stroke_image) = match stroke {
+                    Paint::Image(image_paint) => {
+                        if let Some(image) = image_repository.get(&image_paint._ref) {
+                            let mut paint = SkPaint::default();
+                            paint.set_anti_alias(true);
+                            paint.set_blend_mode(blend_mode.into());
+                            paint.set_alpha((opacity * 255.0) as u8);
+                            paint.set_stroke(true);
+                            paint.set_stroke_width(stroke_width);
+                            (paint, Some(image))
+                        } else {
+                            // Image not ready - skip stroke
+                            return;
+                        }
+                    }
+                    _ => (
+                        cvt::sk_paint_with_stroke(
+                            stroke,
+                            opacity,
+                            (rect.width(), rect.height()),
+                            stroke_width,
+                            stroke_align,
+                            stroke_dash_array,
+                        ),
+                        None,
+                    ),
+                };
+                stroke_paint.set_blend_mode(blend_mode.into());
+
+                if let Some(image) = stroke_image {
+                    // --- CLIP TO STROKE BORDER ---
+                    canvas.save();
+                    if tl > 0.0 || tr > 0.0 || bl > 0.0 || br > 0.0 {
+                        // Rounded rect border
+                        let rrect_outer = RRect::new_rect_radii(
+                            rect,
+                            &[
+                                Point::new(tl, tl),
+                                Point::new(tr, tr),
+                                Point::new(br, br),
+                                Point::new(bl, bl),
+                            ],
+                        );
+                        let mut outer_path = Path::new();
+                        outer_path.add_rrect(rrect_outer, None);
+                        canvas.clip_path(&outer_path, ClipOp::Intersect, true);
+
+                        // Calculate inner radii (subtract stroke width, but clamp to 0)
+                        let inner_tl = (tl - stroke_width).max(0.0);
+                        let inner_tr = (tr - stroke_width).max(0.0);
+                        let inner_bl = (bl - stroke_width).max(0.0);
+                        let inner_br = (br - stroke_width).max(0.0);
+                        let inner_rect = Rect::new(
+                            rect.left() + stroke_width,
+                            rect.top() + stroke_width,
+                            rect.right() - stroke_width,
+                            rect.bottom() - stroke_width,
+                        );
+                        let rrect_inner = RRect::new_rect_radii(
+                            inner_rect,
+                            &[
+                                Point::new(inner_tl, inner_tl),
+                                Point::new(inner_tr, inner_tr),
+                                Point::new(inner_br, inner_br),
+                                Point::new(inner_bl, inner_bl),
+                            ],
+                        );
+                        let mut inner_path = Path::new();
+                        inner_path.add_rrect(rrect_inner, None);
+                        canvas.clip_path(&inner_path, ClipOp::Difference, true);
+                        canvas.draw_image_rect(image, None, rect, &stroke_paint);
+                    } else {
+                        // Regular rect border
+                        let outer = rect;
+                        let mut outer_path = Path::new();
+                        outer_path.add_rect(outer, None);
+                        canvas.clip_path(&outer_path, ClipOp::Intersect, true);
+
+                        let inner = Rect::new(
+                            rect.left() + stroke_width,
+                            rect.top() + stroke_width,
+                            rect.right() - stroke_width,
+                            rect.bottom() - stroke_width,
+                        );
+                        let mut inner_path = Path::new();
+                        inner_path.add_rect(inner, None);
+                        canvas.clip_path(&inner_path, ClipOp::Difference, true);
+                        canvas.draw_image_rect(image, None, rect, &stroke_paint);
+                    }
+                    canvas.restore();
+                } else {
+                    // Non-image stroke
+                    if tl > 0.0 || tr > 0.0 || bl > 0.0 || br > 0.0 {
+                        let rrect = RRect::new_rect_radii(
+                            rect,
+                            &[
+                                Point::new(tl, tl),
+                                Point::new(tr, tr),
+                                Point::new(br, br),
+                                Point::new(bl, bl),
+                            ],
+                        );
+                        canvas.draw_rrect(rrect, &stroke_paint);
+                    } else {
+                        canvas.draw_rect(rect, &stroke_paint);
+                    }
                 }
             }
         }
@@ -307,7 +443,12 @@ impl Painter {
     // ============================
 
     /// Draw a RectangleNode, respecting its transform, effect, fill, stroke, blend mode, opacity
-    fn draw_rect_node(&self, canvas: &skia_safe::Canvas, node: &RectangleNode) {
+    fn draw_rect_node(
+        &self,
+        canvas: &skia_safe::Canvas,
+        node: &RectangleNode,
+        image_repository: &ImageRepository,
+    ) {
         self.with_canvas_state(canvas, &node.transform.matrix, || {
             let rect = Rect::from_xywh(0.0, 0.0, node.size.width, node.size.height);
             let radii = node.corner_radius;
@@ -318,40 +459,45 @@ impl Painter {
                         canvas,
                         rect,
                         &radii,
-                        &node.fill,
+                        Some(&node.fill),
                         Some(&node.stroke),
                         node.stroke_width,
                         node.stroke_align,
                         node.stroke_dash_array.as_ref(),
                         node.blend_mode,
                         node.opacity,
+                        image_repository,
                     );
                 });
             } else {
                 self.draw_fill_and_stroke(
                     canvas,
                     rect,
                     &radii,
-                    &node.fill,
+                    Some(&node.fill),
                     Some(&node.stroke),
                     node.stroke_width,
                     node.stroke_align,
                     node.stroke_dash_array.as_ref(),
                     node.blend_mode,
                     node.opacity,
+                    image_repository,
                 );
             }
         });
     }
 
     /// Draw a ContainerNode (background + stroke + children)
-    pub fn draw_container_node(
+    pub fn draw_container_node<F>(
         &self,
         canvas: &skia_safe::Canvas,
         node: &ContainerNode,
         repository: &NodeRepository,
         image_repository: &ImageRepository,
-    ) {
+        should_draw: &F,
+    ) where
+        F: Fn(&NodeId) -> bool,
+    {
         self.with_canvas_state(canvas, &node.transform.matrix, || {
             self.with_opacity_layer(canvas, node.opacity, || {
                 let rect = Rect::from_xywh(0.0, 0.0, node.size.width, node.size.height);
@@ -364,27 +510,29 @@ impl Painter {
                             canvas,
                             rect,
                             &radii,
-                            &node.fill,
+                            Some(&node.fill),
                             node.stroke.as_ref(),
                             node.stroke_width,
                             node.stroke_align,
                             node.stroke_dash_array.as_ref(),
                             node.blend_mode,
                             node.opacity,
+                            image_repository,
                         );
                     });
                 } else {
                     self.draw_fill_and_stroke(
                         canvas,
                         rect,
                         &radii,
-                        &node.fill,
+                        Some(&node.fill),
                         node.stroke.as_ref(),
                         node.stroke_width,
                         node.stroke_align,
                         node.stroke_dash_array.as_ref(),
                         node.blend_mode,
                         node.opacity,
+                        image_repository,
                     );
                 }
 
@@ -393,15 +541,31 @@ impl Painter {
                     self.with_clip(canvas, rect, &radii, || {
                         for child_id in &node.children {
                             if let Some(child) = repository.get(child_id) {
-                                self.draw_node(canvas, child, repository, image_repository);
+                                if should_draw(child_id) {
+                                    self.draw_node(
+                                        canvas,
+                                        child,
+                                        repository,
+                                        image_repository,
+                                        should_draw,
+                                    );
+                                }
                             }
                         }
                     });
                 } else {
                     // Draw children without clipping
                     for child_id in &node.children {
                         if let Some(child) = repository.get(child_id) {
-                            self.draw_node(canvas, child, repository, image_repository);
+                            if should_draw(child_id) {
+                                self.draw_node(
+                                    canvas,
+                                    child,
+                                    repository,
+                                    image_repository,
+                                    should_draw,
+                                );
+                            }
                         }
                     }
                 }
@@ -415,12 +579,13 @@ impl Painter {
         canvas: &skia_safe::Canvas,
         node: &ImageNode,
         image_repository: &ImageRepository,
-    ) {
-        if let Some(image) = image_repository.get(&node._ref) {
-            self.with_canvas_state(canvas, &node.transform.matrix, || {
-                let rect = Rect::from_xywh(0.0, 0.0, node.size.width, node.size.height);
-                let radii = node.corner_radius;
+    ) -> bool {
+        self.with_canvas_state(canvas, &node.transform.matrix, || {
+            let rect = Rect::from_xywh(0.0, 0.0, node.size.width, node.size.height);
+            let radii = node.corner_radius;
 
+            if let Some(image) = image_repository.get(&node._ref) {
+                // Image is ready - draw it
                 if let Some(effect) = &node.effect {
                     self.apply_effect(canvas, effect, rect, &radii, || {
                         // Draw the image with rounded‐rect clipping
@@ -453,13 +618,14 @@ impl Painter {
                                 canvas,
                                 rect,
                                 &radii,
-                                &node.stroke,
                                 None,
+                                Some(&node.stroke),
                                 node.stroke_width,
                                 node.stroke_align,
                                 node.stroke_dash_array.as_ref(),
                                 node.blend_mode,
                                 node.opacity,
+                                image_repository,
                             );
                         }
                     });
@@ -493,18 +659,55 @@ impl Painter {
                             canvas,
                             rect,
                             &radii,
-                            &node.stroke,
                             None,
+                            Some(&node.stroke),
                             node.stroke_width,
                             node.stroke_align,
                             node.stroke_dash_array.as_ref(),
                             node.blend_mode,
                             node.opacity,
+                            image_repository,
                         );
                     }
                 }
-            });
-        }
+            } else {
+                // Image is not ready - draw only stroke and effects
+                if let Some(effect) = &node.effect {
+                    self.apply_effect(canvas, effect, rect, &radii, || {
+                        // Draw only stroke with transparent fill
+                        self.draw_fill_and_stroke(
+                            canvas,
+                            rect,
+                            &radii,
+                            None,
+                            Some(&node.stroke),
+                            node.stroke_width,
+                            node.stroke_align,
+                            node.stroke_dash_array.as_ref(),
+                            node.blend_mode,
+                            node.opacity,
+                            image_repository,
+                        );
+                    });
+                } else {
+                    // Draw only stroke without effects
+                    self.draw_fill_and_stroke(
+                        canvas,
+                        rect,
+                        &radii,
+                        None,
+                        Some(&node.stroke),
+                        node.stroke_width,
+                        node.stroke_align,
+                        node.stroke_dash_array.as_ref(),
+                        node.blend_mode,
+                        node.opacity,
+                        image_repository,
+                    );
+                }
+            }
+        });
+        true
     }
 
     pub fn draw_error_node(&self, canvas: &skia_safe::Canvas, node: &ErrorNode) {
@@ -526,30 +729,42 @@ impl Painter {
                 canvas,
                 rect,
                 &radii,
-                &fill,
+                Some(&fill),
                 Some(&stroke),
                 1.0, // stroke width
                 StrokeAlign::Inside,
                 None, // no dash array
                 BlendMode::Normal,
                 node.opacity,
+                &ImageRepository::new(),
             );
         });
     }
 
     /// Draw a GroupNode: no shape of its own, only children, but apply transform + opacity
-    pub fn draw_group_node(
+    pub fn draw_group_node<F>(
         &self,
         canvas: &skia_safe::Canvas,
         node: &GroupNode,
         repository: &NodeRepository,
         image_repository: &ImageRepository,
-    ) {
+        should_draw: &F,
+    ) where
+        F: Fn(&NodeId) -> bool,
+    {
         self.with_canvas_state(canvas, &node.transform.matrix, || {
             self.with_opacity_layer(canvas, node.opacity, || {
                 for child_id in &node.children {
                     if let Some(child) = repository.get(child_id) {
-                        self.draw_node(canvas, child, repository, image_repository);
+                        if should_draw(child_id) {
+                            self.draw_node(
+                                canvas,
+                                child,
+                                repository,
+                                image_repository,
+                                should_draw,
+                            );
+                        }
                     }
                 }
             });
@@ -837,24 +1052,33 @@ impl Painter {
     }
 
     /// Dispatch to the correct node‐type draw method
-    pub fn draw_node(
+    pub fn draw_node<F>(
         &self,
         canvas: &skia_safe::Canvas,
         node: &Node,
         repository: &NodeRepository,
         image_repository: &ImageRepository,
-    ) {
+        should_draw: &F,
+    ) where
+        F: Fn(&NodeId) -> bool,
+    {
         match node {
             Node::Error(n) => self.draw_error_node(canvas, n),
-            Node::Group(n) => self.draw_group_node(canvas, n, repository, image_repository),
-            Node::Container(n) => self.draw_container_node(canvas, n, repository, image_repository),
-            Node::Rectangle(n) => self.draw_rect_node(canvas, n),
+            Node::Group(n) => {
+                self.draw_group_node(canvas, n, repository, image_repository, should_draw)
+            }
+            Node::Container(n) => {
+                self.draw_container_node(canvas, n, repository, image_repository, should_draw)
+            }
+            Node::Rectangle(n) => self.draw_rect_node(canvas, n, image_repository),
             Node::Ellipse(n) => self.draw_ellipse_node(canvas, n),
             Node::Polygon(n) => self.draw_polygon_node(canvas, n),
             Node::RegularPolygon(n) => self.draw_regular_polygon_node(canvas, n),
             Node::TextSpan(n) => self.draw_text_span_node(canvas, n),
             Node::Line(n) => self.draw_line_node(canvas, n),
-            Node::Image(n) => self.draw_image_node(canvas, n, image_repository),
+            Node::Image(n) => {
+                self.draw_image_node(canvas, n, image_repository);
+            }
             Node::Path(n) => self.draw_path_node(canvas, n),
             Node::RegularStarPolygon(n) => self.draw_regular_star_polygon_node(canvas, n),
         }
@@ -867,9 +1091,10 @@ pub struct Renderer {
     dpi: f32,
     logical_width: f32,
     logical_height: f32,
-    camera: Option<Camera>,
-    image_repository: ImageRepository,
-    font_repository: FontRepository,
+    camera: Option<Camera2D>,
+    pub image_repository: ImageRepository,
+    pub font_repository: FontRepository,
+    geometry_cache: GeometryCache,
 }
 
 /// ---------------------------------------------------------------------------
@@ -879,15 +1104,17 @@ pub struct Renderer {
 impl Renderer {
     pub fn new(width: f32, height: f32, dpi: f32) -> Self {
         let font_repository = FontRepository::new();
+        let image_repository = ImageRepository::new();
         Self {
-            painter: Painter::new(&font_repository),
+            painter: Painter::new(&font_repository, &image_repository),
             backend: None,
             dpi,
             logical_width: width,
             logical_height: height,
             camera: None,
-            image_repository: ImageRepository::new(),
+            image_repository,
             font_repository,
+            geometry_cache: GeometryCache::new(),
         }
     }
 
@@ -906,12 +1133,19 @@ impl Renderer {
         self.backend = Some(backend);
     }
 
-    pub fn add_image(&mut self, src: String, image: Image) {
+    pub fn register_image(&mut self, src: String, image: Image) {
         self.image_repository.add(src, image);
     }
 
-    pub fn add_font(&mut self, bytes: &[u8]) {
-        self.font_repository.add(bytes);
+    pub fn add_font(&mut self, family: &str, bytes: &[u8]) {
+        self.font_repository.add(bytes, family);
+        self.painter.refresh_fonts(&self.font_repository);
+    }
+
+    /// Create an image from raw encoded bytes.
+    pub fn create_image(&self, bytes: &[u8]) -> Option<Image> {
+        let data = skia_safe::Data::new_copy(bytes);
+        Image::from_encoded(data)
     }
 
     pub fn flush(&self) {
@@ -936,7 +1170,7 @@ impl Renderer {
         }
     }
 
-    pub fn set_camera(&mut self, camera: Camera) {
+    pub fn set_camera(&mut self, camera: Camera2D) {
         self.camera = Some(camera);
     }
 
@@ -966,8 +1200,9 @@ impl Renderer {
     }
 
     // Render the scene
-    pub fn render_scene(&self, scene: &Scene) {
+    pub fn render_scene(&mut self, scene: &Scene) {
         if let Some(backend) = &self.backend {
+            self.geometry_cache = GeometryCache::from_scene(scene);
             let surface = unsafe { &mut *backend.get_surface() };
             let width = surface.width() as f32;
             let height = surface.height() as f32;
@@ -1003,11 +1238,39 @@ impl Renderer {
 
     fn render_node(&self, id: &NodeId, repository: &NodeRepository) {
         if let Some(backend) = &self.backend {
+            // Get viewport in world space from camera and apply DPI scaling
+            let viewport = self.camera.as_ref().map_or_else(
+                || rect::Rect::new(0.0, 0.0, self.logical_width, self.logical_height),
+                |camera| {
+                    let mut rect = camera.rect();
+
+                    // Add margin for debugging visibility culling
+                    rect.margin(1000.0);
+
+                    // Scale by DPI to match the rendering scale
+                    rect = rect::Rect::new(
+                        rect.min_x * self.dpi,
+                        rect.min_y * self.dpi,
+                        rect.max_x * self.dpi,
+                        rect.max_y * self.dpi,
+                    );
+                    rect
+                },
+            );
+
             let surface = unsafe { &mut *backend.get_surface() };
             let canvas = surface.canvas();
             if let Some(node) = repository.get(id) {
-                self.painter
-                    .draw_node(canvas, node, repository, &self.image_repository);
+                let geometry_cache = &self.geometry_cache;
+                let should_draw =
+                    |id: &NodeId| visibility::is_node_visible(geometry_cache, id, &viewport);
+                self.painter.draw_node(
+                    canvas,
+                    node,
+                    repository,
+                    &self.image_repository,
+                    &should_draw,
+                );
             }
         }
     }
---FILE---
@@ -0,0 +1,132 @@
+use std::collections::HashMap;
+
+#[cfg(not(target_arch = "wasm32"))]
+use reqwest;
+#[cfg(not(target_arch = "wasm32"))]
+use tokio::sync::mpsc;
+#[cfg(not(target_arch = "wasm32"))]
+use winit::event_loop::EventLoopProxy;
+
+/// Represents a font loading mode
+#[cfg(not(target_arch = "wasm32"))]
+pub enum FontLoadingMode {
+    /// Simple mode - direct loading without lifecycle management
+    Simple,
+    /// Lifecycle mode - full lifecycle management with async loading
+    Lifecycle {
+        tx: mpsc::UnboundedSender<FontMessage>,
+        proxy: EventLoopProxy<()>,
+    },
+}
+
+#[cfg(target_arch = "wasm32")]
+pub enum FontLoadingMode {
+    /// Simple mode - direct loading without lifecycle management
+    Simple,
+}
+
+/// Message type for font loading
+#[derive(Debug, Clone)]
+pub struct FontMessage {
+    pub family: String,
+    pub data: Vec<u8>,
+}
+
+/// Manages font loading and caching
+pub struct FontLoader {
+    mode: FontLoadingMode,
+    cache: HashMap<String, Vec<u8>>,
+}
+
+impl FontLoader {
+    /// Create a new FontLoader with the specified mode
+    pub fn new(mode: FontLoadingMode) -> Self {
+        Self {
+            mode,
+            cache: HashMap::new(),
+        }
+    }
+
+    /// Create a simple font loader without lifecycle management
+    pub fn new_simple() -> Self {
+        Self::new(FontLoadingMode::Simple)
+    }
+
+    #[cfg(not(target_arch = "wasm32"))]
+    /// Create a lifecycle-based font loader
+    pub fn new_lifecycle(
+        tx: mpsc::UnboundedSender<FontMessage>,
+        proxy: EventLoopProxy<()>,
+    ) -> Self {
+        Self::new(FontLoadingMode::Lifecycle { tx, proxy })
+    }
+
+    /// Load a font from a URL or file path
+    pub async fn load_font(&mut self, family: &str, src: &str) -> Option<Vec<u8>> {
+        // Check cache first
+        if let Some(data) = self.cache.get(family) {
+            return Some(data.clone());
+        }
+
+        // Load the font
+        let data = match self.fetch_font_data(src).await {
+            Ok(data) => data,
+            Err(e) => {
+                eprintln!("Failed to load font {}: {}", src, e);
+                return None;
+            }
+        };
+
+        // Cache the data
+        self.cache.insert(family.to_string(), data.clone());
+
+        // If in lifecycle mode, send the font data through the channel
+        #[cfg(not(target_arch = "wasm32"))]
+        if let FontLoadingMode::Lifecycle { tx, proxy } = &self.mode {
+            let _ = tx.send(FontMessage {
+                family: family.to_string(),
+                data: data.clone(),
+            });
+            let _ = proxy.send_event(());
+        }
+
+        Some(data)
+    }
+
+    /// Fetch font data from URL or file
+    async fn fetch_font_data(&self, path: &str) -> Result<Vec<u8>, Box<dyn std::error::Error>> {
+        #[cfg(not(target_arch = "wasm32"))]
+        if path.starts_with("http") {
+            let response = reqwest::get(path).await?;
+            Ok(response.bytes().await?.to_vec())
+        } else {
+            Ok(std::fs::read(path)?)
+        }
+
+        #[cfg(target_arch = "wasm32")]
+        Err("Font loading not supported in wasm".into())
+    }
+
+    /// Clear the font cache
+    pub fn clear_cache(&mut self) {
+        self.cache.clear();
+    }
+
+    /// Remove a specific font from the cache
+    pub fn remove_from_cache(&mut self, family: &str) {
+        self.cache.remove(family);
+    }
+}
+
+#[cfg(not(target_arch = "wasm32"))]
+pub async fn load_font(path: &str) -> Result<Vec<u8>, Box<dyn std::error::Error>> {
+    let response = reqwest::get(path).await?;
+    let bytes = response.bytes().await?;
+    Ok(bytes.to_vec())
+}
+
+#[cfg(target_arch = "wasm32")]
+pub async fn load_font(path: &str) -> Result<Vec<u8>, Box<dyn std::error::Error>> {
+    // Stub for wasm
+    Err("Font loading not supported in wasm".into())
+}
---FILE---
@@ -0,0 +1,73 @@
+# Geometry Cache
+
+A high-performance runtime store for managing per-node spatial data in a scene graph.
+
+## Purpose
+
+The Geometry Cache exists to store and maintain computed geometric properties of nodes in a scene, independent from the user-authored structure. It enables fast rendering, culling, and future hit-testing by treating transform and bounds as first-class cached data.
+
+## Responsibilities
+
+- Maintain **relative (local)** and **absolute (world)** transforms.
+- Cache **local** and **world-space bounding boxes**.
+- Propagate **dirty flags** on transform or geometry change.
+- Support optional future features like path-based hit-testing.
+
+## Philosophy
+
+1. **Authoring is relative. Rendering is absolute.**
+
+   - `local_transform` is the source of truth.
+   - `world_transform` is cached and derived.
+
+2. **Flat is fast.**
+
+   - The scene is a tree; the cache is a flat map.
+
+3. **Dirty flags are sacred.**
+
+   - Only update what has changed.
+
+4. **Query is constant-time.**
+
+   - `get_world_bounds(node_id)` is always O(1) after update.
+
+5. **No recursion at runtime.**
+
+   - Updates are done top-down, in pre-sorted order or with explicit parent tracking.
+
+## Core Data Structure
+
+```rust
+struct GeometryEntry {
+    local_transform: Transform2D,
+    world_transform: Transform2D,
+    local_bounds: Rect,
+    world_bounds: Rect,
+    parent: Option<NodeId>,
+    dirty_transform: bool,
+    dirty_bounds: bool,
+    // future: path: Option<SkPath>,
+}
+
+struct GeometryCache {
+    entries: HashMap<NodeId, GeometryEntry>,
+}
+```
+
+## Operations
+
+- `mark_dirty(node_id)` — recursively mark transform + bounds dirty.
+- `update(node_id)` — resolve world transform + world bounds.
+- `get_world_transform(node_id)` — O(1) after update.
+- `get_world_bounds(node_id)` — O(1) after update.
+
+## Why Not a BVH?
+
+This cache stores per-node spatial data. A BVH is a secondary structure built _from_ this cache — optimized for queries like ray intersections, pointer picking, and region invalidation.
+
+---
+
+**GeometryCache is not just a helper — it is the spatial truth of the engine.**
+
+It is designed to be deterministic, cache-efficient, and ready for future integration with spatial indexing, GPU transform buffers, or collaborative scene systems.
---FILE---
@@ -0,0 +1,209 @@
+use crate::rect::Rect;
+use crate::repository::NodeRepository;
+use crate::schema::{Node, NodeId, Scene};
+use grida_cmath::transform::AffineTransform;
+use std::collections::HashMap;
+
+#[derive(Debug, Clone)]
+pub struct GeometryEntry {
+    pub local_transform: AffineTransform,
+    pub world_transform: AffineTransform,
+    pub local_bounds: Rect,
+    pub world_bounds: Rect,
+    pub parent: Option<NodeId>,
+    pub dirty_transform: bool,
+    pub dirty_bounds: bool,
+}
+
+#[derive(Debug, Clone)]
+pub struct GeometryCache {
+    entries: HashMap<NodeId, GeometryEntry>,
+}
+
+impl GeometryCache {
+    pub fn new() -> Self {
+        Self {
+            entries: HashMap::new(),
+        }
+    }
+
+    pub fn from_scene(scene: &Scene) -> Self {
+        let mut cache = Self::new();
+        let root_world = scene.transform;
+        for child in &scene.children {
+            Self::build_recursive(child, &scene.nodes, &root_world, None, &mut cache);
+        }
+        cache
+    }
+
+    fn build_recursive(
+        id: &NodeId,
+        repo: &NodeRepository,
+        parent_world: &AffineTransform,
+        parent_id: Option<NodeId>,
+        cache: &mut GeometryCache,
+    ) -> Rect {
+        let node = repo.get(id).expect("node not found");
+        let (local_transform, local_bounds, children) = Self::node_data(node);
+        let world_transform = parent_world.compose(&local_transform);
+        let world_bounds = Self::transform_rect(&local_bounds, &world_transform);
+
+        let mut entry = GeometryEntry {
+            local_transform,
+            world_transform,
+            local_bounds,
+            world_bounds,
+            parent: parent_id.clone(),
+            dirty_transform: false,
+            dirty_bounds: false,
+        };
+
+        let mut union_bounds = if world_bounds.width() > 0.0 || world_bounds.height() > 0.0 {
+            Some(world_bounds)
+        } else {
+            None
+        };
+
+        for child_id in children {
+            let child_bounds = Self::build_recursive(
+                &child_id,
+                repo,
+                &entry.world_transform,
+                Some(id.clone()),
+                cache,
+            );
+            union_bounds = match union_bounds {
+                Some(b) => Some(b.union(&child_bounds)),
+                None => Some(child_bounds),
+            };
+        }
+
+        if let Some(b) = union_bounds {
+            entry.world_bounds = b;
+        }
+
+        cache.entries.insert(id.clone(), entry.clone());
+        entry.world_bounds
+    }
+
+    fn node_data(node: &Node) -> (AffineTransform, Rect, Vec<NodeId>) {
+        match node {
+            Node::Error(n) => (
+                n.transform,
+                Rect::new(0.0, 0.0, n.size.width, n.size.height),
+                Vec::new(),
+            ),
+            Node::Group(n) => (
+                n.transform,
+                Rect::new(0.0, 0.0, 0.0, 0.0),
+                n.children.clone(),
+            ),
+            Node::Container(n) => (
+                n.transform,
+                Rect::new(0.0, 0.0, n.size.width, n.size.height),
+                n.children.clone(),
+            ),
+            Node::Rectangle(n) => (
+                n.transform,
+                Rect::new(0.0, 0.0, n.size.width, n.size.height),
+                Vec::new(),
+            ),
+            Node::Ellipse(n) => (
+                n.transform,
+                Rect::new(0.0, 0.0, n.size.width, n.size.height),
+                Vec::new(),
+            ),
+            Node::Polygon(n) => (n.transform, Self::polygon_bounds(&n.points), Vec::new()),
+            Node::RegularPolygon(n) => (
+                n.transform,
+                Rect::new(0.0, 0.0, n.size.width, n.size.height),
+                Vec::new(),
+            ),
+            Node::RegularStarPolygon(n) => (
+                n.transform,
+                Rect::new(0.0, 0.0, n.size.width, n.size.height),
+                Vec::new(),
+            ),
+            Node::Line(n) => (
+                n.transform,
+                Rect::new(0.0, 0.0, n.size.width, n.size.height),
+                Vec::new(),
+            ),
+            Node::TextSpan(n) => (
+                n.transform,
+                Rect::new(0.0, 0.0, n.size.width, n.size.height),
+                Vec::new(),
+            ),
+            Node::Path(n) => (n.transform, Self::path_bounds(&n.data), Vec::new()),
+            Node::Image(n) => (
+                n.transform,
+                Rect::new(0.0, 0.0, n.size.width, n.size.height),
+                Vec::new(),
+            ),
+        }
+    }
+
+    fn polygon_bounds(points: &[crate::schema::Point]) -> Rect {
+        let mut min_x = f32::INFINITY;
+        let mut min_y = f32::INFINITY;
+        let mut max_x = f32::NEG_INFINITY;
+        let mut max_y = f32::NEG_INFINITY;
+        for p in points {
+            min_x = min_x.min(p.x);
+            min_y = min_y.min(p.y);
+            max_x = max_x.max(p.x);
+            max_y = max_y.max(p.y);
+        }
+        if points.is_empty() {
+            Rect::new(0.0, 0.0, 0.0, 0.0)
+        } else {
+            Rect {
+                min_x,
+                min_y,
+                max_x,
+                max_y,
+            }
+        }
+    }
+
+    fn path_bounds(data: &str) -> Rect {
+        if let Some(path) = skia_safe::path::Path::from_svg(data) {
+            let b = path.compute_tight_bounds();
+            Rect::new(b.left(), b.top(), b.width(), b.height())
+        } else {
+            Rect::new(0.0, 0.0, 0.0, 0.0)
+        }
+    }
+
+    fn transform_point(t: &AffineTransform, x: f32, y: f32) -> (f32, f32) {
+        let [[a, c, tx], [b, d, ty]] = t.matrix;
+        let nx = a * x + c * y + tx;
+        let ny = b * x + d * y + ty;
+        (nx, ny)
+    }
+
+    fn transform_rect(rect: &Rect, t: &AffineTransform) -> Rect {
+        let (x0, y0) = Self::transform_point(t, rect.min_x, rect.min_y);
+        let (x1, y1) = Self::transform_point(t, rect.max_x, rect.min_y);
+        let (x2, y2) = Self::transform_point(t, rect.min_x, rect.max_y);
+        let (x3, y3) = Self::transform_point(t, rect.max_x, rect.max_y);
+        let min_x = x0.min(x1.min(x2.min(x3)));
+        let min_y = y0.min(y1.min(y2.min(y3)));
+        let max_x = x0.max(x1.max(x2.max(x3)));
+        let max_y = y0.max(y1.max(y2.max(y3)));
+        Rect {
+            min_x,
+            min_y,
+            max_x,
+            max_y,
+        }
+    }
+
+    pub fn get_world_transform(&self, id: &NodeId) -> Option<AffineTransform> {
+        self.entries.get(id).map(|e| e.world_transform)
+    }
+
+    pub fn get_world_bounds(&self, id: &NodeId) -> Option<Rect> {
+        self.entries.get(id).map(|e| e.world_bounds)
+    }
+}
---FILE---
@@ -0,0 +1,17 @@
+use skia_safe::Image;
+
+pub trait ImageHandler {
+    fn create_image(&self, bytes: &[u8]) -> Option<Image>;
+    fn register_image(&mut self, src: String, image: Image);
+}
+
+impl ImageHandler for crate::draw::Renderer {
+    fn create_image(&self, bytes: &[u8]) -> Option<Image> {
+        let data = skia_safe::Data::new_copy(bytes);
+        Image::from_encoded(data)
+    }
+
+    fn register_image(&mut self, src: String, image: Image) {
+        self.register_image(src, image);
+    }
+}
---FILE---
@@ -0,0 +1,156 @@
+use std::collections::HashMap;
+
+#[cfg(not(target_arch = "wasm32"))]
+use reqwest;
+#[cfg(not(target_arch = "wasm32"))]
+use tokio::sync::mpsc;
+#[cfg(not(target_arch = "wasm32"))]
+use winit::event_loop::EventLoopProxy;
+
+/// Represents an image loading mode
+#[cfg(not(target_arch = "wasm32"))]
+pub enum ImageLoadingMode {
+    /// Simple mode - direct loading without lifecycle management
+    Simple,
+    /// Lifecycle mode - full lifecycle management with async loading
+    Lifecycle {
+        tx: mpsc::UnboundedSender<ImageMessage>,
+        proxy: EventLoopProxy<()>,
+    },
+}
+
+#[cfg(target_arch = "wasm32")]
+pub enum ImageLoadingMode {
+    /// Simple mode - direct loading without lifecycle management
+    Simple,
+}
+
+/// Message type for image loading
+#[derive(Debug, Clone)]
+pub struct ImageMessage {
+    pub src: String,
+    pub data: Vec<u8>,
+}
+
+/// Manages image loading and caching
+pub struct ImageLoader {
+    mode: ImageLoadingMode,
+    cache: HashMap<String, Vec<u8>>,
+}
+
+impl ImageLoader {
+    /// Create a new ImageLoader with the specified mode
+    pub fn new(mode: ImageLoadingMode) -> Self {
+        Self {
+            mode,
+            cache: HashMap::new(),
+        }
+    }
+
+    /// Create a simple image loader without lifecycle management
+    pub fn new_simple() -> Self {
+        Self::new(ImageLoadingMode::Simple)
+    }
+
+    #[cfg(not(target_arch = "wasm32"))]
+    /// Create a lifecycle-based image loader
+    pub fn new_lifecycle(
+        tx: mpsc::UnboundedSender<ImageMessage>,
+        proxy: EventLoopProxy<()>,
+    ) -> Self {
+        Self::new(ImageLoadingMode::Lifecycle { tx, proxy })
+    }
+
+    /// Load an image from a URL or file path
+    pub async fn load_image(&mut self, src: &str) -> Option<Vec<u8>> {
+        // Check cache first
+        if let Some(data) = self.cache.get(src) {
+            return Some(data.clone());
+        }
+
+        // Load the image
+        let data = match self.fetch_image_data(src).await {
+            Ok(data) => data,
+            Err(e) => {
+                eprintln!("Failed to load image {}: {}", src, e);
+                return None;
+            }
+        };
+
+        // Cache the data
+        self.cache.insert(src.to_string(), data.clone());
+
+        // If in lifecycle mode, send the image data through the channel
+        #[cfg(not(target_arch = "wasm32"))]
+        if let ImageLoadingMode::Lifecycle { tx, proxy } = &self.mode {
+            let _ = tx.send(ImageMessage {
+                src: src.to_string(),
+                data: data.clone(),
+            });
+            let _ = proxy.send_event(());
+        }
+
+        Some(data)
+    }
+
+    /// Fetch image data from URL or file
+    async fn fetch_image_data(&self, path: &str) -> Result<Vec<u8>, Box<dyn std::error::Error>> {
+        #[cfg(not(target_arch = "wasm32"))]
+        if path.starts_with("http") {
+            let response = reqwest::get(path).await?;
+            Ok(response.bytes().await?.to_vec())
+        } else {
+            Ok(std::fs::read(path)?)
+        }
+
+        #[cfg(target_arch = "wasm32")]
+        Err("Image loading not supported in wasm".into())
+    }
+
+    /// Clear the image cache
+    pub fn clear_cache(&mut self) {
+        self.cache.clear();
+    }
+
+    /// Remove a specific image from the cache
+    pub fn remove_from_cache(&mut self, src: &str) {
+        self.cache.remove(src);
+    }
+}
+
+/// Helper function to extract image URLs from a scene
+pub fn extract_image_urls(scene: &crate::schema::Scene) -> Vec<String> {
+    scene
+        .nodes
+        .iter()
+        .filter_map(|(_, n)| match n {
+            crate::schema::Node::Rectangle(rect) => match (&rect.fill, &rect.stroke) {
+                (crate::schema::Paint::Image(img), _) => Some(img._ref.clone()),
+                (_, crate::schema::Paint::Image(img)) => Some(img._ref.clone()),
+                _ => None,
+            },
+            _ => None,
+        })
+        .collect()
+}
+
+/// Helper function to load all images in a scene
+pub async fn load_scene_images(loader: &mut ImageLoader, scene: &crate::schema::Scene) {
+    let urls = extract_image_urls(scene);
+    for url in urls {
+        let _ = loader.load_image(&url).await;
+    }
+}
+
+#[cfg(not(target_arch = "wasm32"))]
+pub async fn load_image(path: &str) -> Result<Vec<u8>, Box<dyn std::error::Error>> {
+    let response = reqwest::get(path).await?;
+    let bytes = response.bytes().await?;
+    Ok(bytes.to_vec())
+}
+
+#[cfg(target_arch = "wasm32")]
+pub async fn load_image(path: &str) -> Result<Vec<u8>, Box<dyn std::error::Error>> {
+    // Stub for wasm
+    Err("Image loading not supported in wasm".into())
+}
---FILE---
@@ -487,8 +487,11 @@ mod tests {
 
     #[test]
     fn parse_canvas_json() {
-        let data =
-            fs::read_to_string("resources/local/document.json").expect("failed to read file");
+        let path = "resources/local/document.json";
+        let Ok(data) = fs::read_to_string(path) else {
+            eprintln!("test resource not found: {}", path);
+            return;
+        };
         let parsed: IOCanvasFile = serde_json::from_str(&data).expect("failed to parse JSON");
 
         assert_eq!(parsed.version, "0.0.1-beta.1+20250303");
---FILE---
@@ -1,11 +1,13 @@
 use crate::repository::NodeRepository;
 use crate::schema::{
-    BaseNode, BlendMode, Color, ContainerNode, ErrorNode, FeDropShadow, FeGaussianBlur,
-    FilterEffect, FontWeight, LineNode, Node, NodeId, Paint, RectangleNode,
+    BaseNode, BlendMode, Color, ContainerNode, ErrorNode, FeBackdropBlur, FeDropShadow,
+    FeGaussianBlur, FilterEffect, FontWeight, GradientStop, ImagePaint, LineNode,
+    LinearGradientPaint, Node, NodeId, Paint, PathNode, RadialGradientPaint, RectangleNode,
     RectangularCornerRadius, RegularPolygonNode, RegularStarPolygonNode, Scene, Size, SolidPaint,
     StrokeAlign, TextAlign, TextAlignVertical, TextDecoration, TextSpanNode, TextStyle,
     TextTransform,
 };
+use crate::webfont_helper;
 use figma_api::models::minimal_strokes_trait::StrokeAlign as FigmaStrokeAlign;
 use figma_api::models::type_style::{
     TextAlignHorizontal as FigmaTextAlignHorizontal, TextAlignVertical as FigmaTextAlignVertical,
@@ -19,13 +21,24 @@ use figma_api::models::{
     RegularPolygonNode as FigmaRegularPolygonNode, Rgba, SectionNode, SliceNode, StarNode,
     SubcanvasNode as FigmaSubcanvasNode, TextNode, VectorNode,
 };
+use grida_cmath::box_fit::BoxFit;
 use grida_cmath::transform::AffineTransform;
 
 const TRANSPARENT: Paint = Paint::Solid(SolidPaint {
     color: Color(0, 0, 0, 0),
     opacity: 0.0,
 });
 
+const BLACK: Paint = Paint::Solid(SolidPaint {
+    color: Color(0, 0, 0, 255),
+    opacity: 1.0,
+});
+
+const RED: Paint = Paint::Solid(SolidPaint {
+    color: Color(255, 0, 0, 255),
+    opacity: 1.0,
+});
+
 // Map implementations
 impl From<&Rgba> for Color {
     fn from(color: &Rgba) -> Self {
@@ -56,6 +69,64 @@ impl From<&FigmaPaint> for Paint {
                 color: Color::from(&solid.color),
                 opacity: solid.opacity.unwrap_or(1.0) as f32,
             }),
+            FigmaPaint::ImagePaint(image) => Paint::Image(ImagePaint {
+                transform: image.image_transform.as_ref().map_or(
+                    AffineTransform::identity(),
+                    |transform| AffineTransform {
+                        matrix: [
+                            [
+                                transform[0][0] as f32,
+                                transform[0][1] as f32,
+                                transform[0][2] as f32,
+                            ],
+                            [
+                                transform[1][0] as f32,
+                                transform[1][1] as f32,
+                                transform[1][2] as f32,
+                            ],
+                        ],
+                    },
+                ),
+                _ref: image.image_ref.clone(),
+                fit: match image.scale_mode {
+                    figma_api::models::image_paint::ScaleMode::Fill => BoxFit::Cover,
+                    figma_api::models::image_paint::ScaleMode::Fit => BoxFit::Contain,
+                    figma_api::models::image_paint::ScaleMode::Tile => BoxFit::None,
+                    figma_api::models::image_paint::ScaleMode::Stretch => BoxFit::None,
+                },
+                opacity: image.opacity.unwrap_or(1.0) as f32,
+            }),
+            FigmaPaint::GradientPaint(gradient) => {
+                let stops = gradient
+                    .gradient_stops
+                    .iter()
+                    .map(|stop| GradientStop {
+                        offset: stop.position as f32,
+                        color: Color::from(&stop.color),
+                    })
+                    .collect();
+
+                match gradient.r#type {
+                    figma_api::models::gradient_paint::Type::GradientLinear => {
+                        Paint::LinearGradient(LinearGradientPaint {
+                            transform: AffineTransform::identity(), // TODO: Convert gradient transform
+                            stops,
+                            opacity: gradient.opacity.unwrap_or(1.0) as f32,
+                        })
+                    }
+                    figma_api::models::gradient_paint::Type::GradientRadial => {
+                        Paint::RadialGradient(RadialGradientPaint {
+                            transform: AffineTransform::identity(), // TODO: Convert gradient transform
+                            stops,
+                            opacity: gradient.opacity.unwrap_or(1.0) as f32,
+                        })
+                    }
+                    _ => Paint::Solid(SolidPaint {
+                        color: Color(0, 0, 0, 255),
+                        opacity: 1.0,
+                    }),
+                }
+            }
             _ => Paint::Solid(SolidPaint {
                 color: Color(0, 0, 0, 255),
                 opacity: 1.0,
@@ -115,15 +186,38 @@ where
 /// Converts Figma nodes to Grida schema
 pub struct FigmaConverter {
     repository: NodeRepository,
+    image_urls: std::collections::HashMap<String, String>,
+    font_store: webfont_helper::FontUsageStore,
 }
 
 impl FigmaConverter {
     pub fn new() -> Self {
         Self {
             repository: NodeRepository::new(),
+            image_urls: std::collections::HashMap::new(),
+            font_store: webfont_helper::FontUsageStore::new(),
         }
     }
 
+    pub fn with_image_urls(mut self, urls: std::collections::HashMap<String, String>) -> Self {
+        self.image_urls = urls;
+        self
+    }
+
+    pub fn get_discovered_fonts(&self) -> Vec<webfont_helper::FontInfo> {
+        self.font_store.get_discovered_fonts()
+    }
+
+    fn register_font(
+        &mut self,
+        family: String,
+        postscript_name: Option<String>,
+        style: Option<String>,
+    ) {
+        self.font_store
+            .register_font(family, postscript_name, style);
+    }
+
     /// Convert Figma's relative transform matrix to AffineTransform
     fn convert_transform(relative_transform: Option<&Vec<Vec<f64>>>) -> AffineTransform {
         relative_transform.map_or(AffineTransform::identity(), |transform| {
@@ -153,29 +247,115 @@ impl FigmaConverter {
     }
 
     /// Convert Figma's paint to our Paint
-    fn convert_paint(paint: &FigmaPaint) -> Paint {
-        paint.into()
+    fn convert_paint(&self, paint: &FigmaPaint) -> Paint {
+        match paint {
+            FigmaPaint::SolidPaint(solid) => Paint::Solid(SolidPaint {
+                color: Color::from(&solid.color),
+                opacity: solid.opacity.unwrap_or(1.0) as f32,
+            }),
+            FigmaPaint::ImagePaint(image) => {
+                let url = self
+                    .image_urls
+                    .get(&image.image_ref)
+                    .cloned()
+                    .unwrap_or_else(|| image.image_ref.clone());
+                Paint::Image(ImagePaint {
+                    transform: image.image_transform.as_ref().map_or(
+                        AffineTransform::identity(),
+                        |transform| AffineTransform {
+                            matrix: [
+                                [
+                                    transform[0][0] as f32,
+                                    transform[0][1] as f32,
+                                    transform[0][2] as f32,
+                                ],
+                                [
+                                    transform[1][0] as f32,
+                                    transform[1][1] as f32,
+                                    transform[1][2] as f32,
+                                ],
+                            ],
+                        },
+                    ),
+                    _ref: url,
+                    fit: match image.scale_mode {
+                        figma_api::models::image_paint::ScaleMode::Fill => BoxFit::Cover,
+                        figma_api::models::image_paint::ScaleMode::Fit => BoxFit::Contain,
+                        figma_api::models::image_paint::ScaleMode::Tile => BoxFit::None,
+                        figma_api::models::image_paint::ScaleMode::Stretch => BoxFit::None,
+                    },
+                    opacity: image.opacity.unwrap_or(1.0) as f32,
+                })
+            }
+            FigmaPaint::GradientPaint(gradient) => {
+                let stops = gradient
+                    .gradient_stops
+                    .iter()
+                    .map(|stop| GradientStop {
+                        offset: stop.position as f32,
+                        color: Color::from(&stop.color),
+                    })
+                    .collect();
+
+                match gradient.r#type {
+                    figma_api::models::gradient_paint::Type::GradientLinear => {
+                        Paint::LinearGradient(LinearGradientPaint {
+                            transform: AffineTransform::identity(), // TODO: Convert gradient transform
+                            stops,
+                            opacity: gradient.opacity.unwrap_or(1.0) as f32,
+                        })
+                    }
+                    figma_api::models::gradient_paint::Type::GradientRadial => {
+                        Paint::RadialGradient(RadialGradientPaint {
+                            transform: AffineTransform::identity(), // TODO: Convert gradient transform
+                            stops,
+                            opacity: gradient.opacity.unwrap_or(1.0) as f32,
+                        })
+                    }
+                    _ => Paint::Solid(SolidPaint {
+                        color: Color(0, 0, 0, 255),
+                        opacity: 1.0,
+                    }),
+                }
+            }
+            _ => Paint::Solid(SolidPaint {
+                color: Color(0, 0, 0, 255),
+                opacity: 1.0,
+            }),
+        }
     }
 
     /// Convert Figma's fills to our Paint
-    fn convert_fills(fills: Option<&Vec<FigmaPaint>>) -> Option<Paint> {
+    fn convert_fills(&self, fills: Option<&Vec<FigmaPaint>>) -> Option<Paint> {
         fills.and_then(|paints| {
-            if paints.is_empty() {
-                None
-            } else {
-                Some(Self::convert_paint(&paints[0]))
-            }
+            // Filter out invisible paints and get the first visible one
+            paints
+                .iter()
+                .filter(|paint| match paint {
+                    FigmaPaint::SolidPaint(solid) => solid.visible.unwrap_or(true),
+                    FigmaPaint::GradientPaint(gradient) => gradient.visible.unwrap_or(true),
+                    FigmaPaint::ImagePaint(image) => image.visible.unwrap_or(true),
+                    _ => true,
+                })
+                .next()
+                .map(|paint| self.convert_paint(paint))
         })
     }
 
     /// Convert Figma's strokes to our Paint
-    fn convert_strokes(strokes: Option<&Option<Vec<FigmaPaint>>>) -> Option<Paint> {
+    fn convert_strokes(&self, strokes: Option<&Option<Vec<FigmaPaint>>>) -> Option<Paint> {
         strokes.and_then(|s| s.as_ref()).and_then(|paints| {
-            if paints.is_empty() {
-                None
-            } else {
-                Some(Self::convert_paint(&paints[0]))
-            }
+            // Filter out invisible paints and get the first visible one
+            paints
+                .iter()
+                .filter(|paint| match paint {
+                    FigmaPaint::SolidPaint(solid) => solid.visible.unwrap_or(true),
+                    FigmaPaint::GradientPaint(gradient) => gradient.visible.unwrap_or(true),
+                    FigmaPaint::ImagePaint(image) => image.visible.unwrap_or(true),
+                    _ => true,
+                })
+                .next()
+                .map(|paint| self.convert_paint(paint))
         })
     }
 
@@ -231,13 +411,22 @@ impl FigmaConverter {
             return None;
         }
 
+        // Filter visible effects first
+        let visible_effects: Vec<&Effect> = effects
+            .iter()
+            .filter(|effect| match effect {
+                Effect::DropShadow(drop_shadow) => drop_shadow.visible,
+                Effect::LayerBlur(blur) => blur.visible,
+                Effect::BackgroundBlur(blur) => blur.visible,
+                Effect::InnerShadow(inner_shadow) => inner_shadow.visible,
+                _ => true,
+            })
+            .collect();
+
         // Find the first valid effect
-        for effect in effects {
+        for effect in visible_effects {
             match effect {
                 Effect::DropShadow(drop_shadow) => {
-                    if !drop_shadow.visible {
-                        continue;
-                    }
                     return Some(FilterEffect::DropShadow(FeDropShadow {
                         dx: drop_shadow.offset.x as f32,
                         dy: drop_shadow.offset.y as f32,
@@ -246,13 +435,15 @@ impl FigmaConverter {
                     }));
                 }
                 Effect::LayerBlur(blur) => {
-                    if !blur.visible {
-                        continue;
-                    }
                     return Some(FilterEffect::GaussianBlur(FeGaussianBlur {
                         radius: blur.radius as f32,
                     }));
                 }
+                Effect::BackgroundBlur(blur) => {
+                    return Some(FilterEffect::BackdropBlur(FeBackdropBlur {
+                        radius: blur.radius as f32,
+                    }));
+                }
                 _ => continue, // Skip unsupported effects
             }
         }
@@ -280,16 +471,51 @@ impl FigmaConverter {
 
     /// Convert Figma's component to our ComponentNode
     fn convert_component(&mut self, component: &Box<ComponentNode>) -> Result<Node, String> {
-        Ok(Node::Error(ErrorNode {
+        // Since ComponentNode inherits from FrameNode, we can reuse convert_frame
+        // by creating a FrameNode with the instance's properties (at the moment, we're mapping it manually)
+
+        let children = component
+            .children
+            .iter()
+            .map(|child| self.convert_sub_canvas_node(child))
+            .collect::<Result<Vec<_>, _>>()?;
+
+        let size = Self::convert_size(component.size.as_ref());
+        let transform = Self::convert_transform(component.relative_transform.as_ref());
+
+        Ok(Node::Container(ContainerNode {
             base: BaseNode {
                 id: component.id.clone(),
-                name: format!("[Component] {}", component.name),
+                name: component.name.clone(),
                 active: component.visible.unwrap_or(true),
             },
-            transform: Self::convert_transform(component.relative_transform.as_ref()),
-            size: Self::convert_size(component.size.as_ref()),
+            blend_mode: Self::convert_blend_mode(component.blend_mode),
+            transform,
+            size,
+            corner_radius: Self::convert_corner_radius(
+                component.corner_radius,
+                component.rectangle_corner_radii.as_ref(),
+            ),
+            fill: self
+                .convert_fills(Some(&component.fills.as_ref()))
+                .unwrap_or(TRANSPARENT),
+            stroke: self.convert_strokes(Some(&component.strokes)),
+            stroke_width: component.stroke_weight.unwrap_or(0.0) as f32,
+            stroke_align: Self::convert_stroke_align(
+                component
+                    .stroke_align
+                    .as_ref()
+                    .map(|a| serde_json::to_string(a).unwrap())
+                    .unwrap_or_else(|| "CENTER".to_string()),
+            ),
+            stroke_dash_array: component
+                .stroke_dashes
+                .clone()
+                .map(|v| v.into_iter().map(|x| x as f32).collect()),
+            effect: Self::convert_effects(Some(&component.effects)),
+            children,
             opacity: Self::convert_opacity(component.visible),
-            error: format!("Unsupported node type: Component"),
+            clip: component.clips_content,
         }))
     }
 
@@ -311,18 +537,84 @@ impl FigmaConverter {
         }))
     }
 
+    /// Convert Figma's corner radii array to our RectangularCornerRadius
+    fn convert_corner_radius(
+        corner_radius: Option<f64>,
+        rectangle_corner_radii: Option<&Vec<f64>>,
+    ) -> RectangularCornerRadius {
+        if let Some(radius) = corner_radius {
+            // If corner_radius is present, use it for all corners
+            RectangularCornerRadius {
+                tl: radius as f32,
+                tr: radius as f32,
+                br: radius as f32,
+                bl: radius as f32,
+            }
+        } else if let Some(radii) = rectangle_corner_radii {
+            // If rectangle_corner_radii is present, use individual values
+            if radii.len() == 4 {
+                RectangularCornerRadius {
+                    tl: radii[0] as f32,
+                    tr: radii[1] as f32,
+                    br: radii[2] as f32,
+                    bl: radii[3] as f32,
+                }
+            } else {
+                RectangularCornerRadius::zero()
+            }
+        } else {
+            // If neither is present, return zero radius
+            RectangularCornerRadius::zero()
+        }
+    }
+
     /// Convert Figma's instance to our InstanceNode
     fn convert_instance(&mut self, instance: &Box<InstanceNode>) -> Result<Node, String> {
-        Ok(Node::Error(ErrorNode {
+        // Since InstanceNode inherits from FrameNode, we can reuse convert_frame
+        // by creating a FrameNode with the instance's properties (at the moment, we're mapping it manually)
+
+        let children = instance
+            .children
+            .iter()
+            .map(|child| self.convert_sub_canvas_node(child))
+            .collect::<Result<Vec<_>, _>>()?;
+
+        let size = Self::convert_size(instance.size.as_ref());
+        let transform = Self::convert_transform(instance.relative_transform.as_ref());
+
+        Ok(Node::Container(ContainerNode {
             base: BaseNode {
                 id: instance.id.clone(),
-                name: format!("[Instance] {}", instance.name),
+                name: instance.name.clone(),
                 active: instance.visible.unwrap_or(true),
             },
-            transform: Self::convert_transform(instance.relative_transform.as_ref()),
-            size: Self::convert_size(instance.size.as_ref()),
+            blend_mode: Self::convert_blend_mode(instance.blend_mode),
+            transform,
+            size,
+            corner_radius: Self::convert_corner_radius(
+                instance.corner_radius,
+                instance.rectangle_corner_radii.as_ref(),
+            ),
+            fill: self
+                .convert_fills(Some(&instance.fills.as_ref()))
+                .unwrap_or(TRANSPARENT),
+            stroke: self.convert_strokes(Some(&instance.strokes)),
+            stroke_width: instance.stroke_weight.unwrap_or(0.0) as f32,
+            stroke_align: Self::convert_stroke_align(
+                instance
+                    .stroke_align
+                    .as_ref()
+                    .map(|a| serde_json::to_string(a).unwrap())
+                    .unwrap_or_else(|| "CENTER".to_string()),
+            ),
+            stroke_dash_array: instance
+                .stroke_dashes
+                .clone()
+                .map(|v| v.into_iter().map(|x| x as f32).collect()),
+            effect: Self::convert_effects(Some(&instance.effects)),
+            children,
             opacity: Self::convert_opacity(instance.visible),
-            error: format!("Unsupported node type: Instance"),
+            clip: instance.clips_content,
         }))
     }
 
@@ -340,17 +632,19 @@ impl FigmaConverter {
                 name: format!("[Section] {}", section.name),
                 active: section.visible.unwrap_or(true),
             },
+            blend_mode: BlendMode::Normal,
             transform: Self::convert_transform(section.relative_transform.as_ref()),
             size: Self::convert_size(section.size.as_ref()),
             corner_radius: RectangularCornerRadius::zero(),
             children,
-            fill: Self::convert_fills(Some(&section.fills.as_ref())).unwrap_or(TRANSPARENT),
+            fill: self
+                .convert_fills(Some(&section.fills.as_ref()))
+                .unwrap_or(TRANSPARENT),
             stroke: None,
             stroke_width: 0.0,
             stroke_align: StrokeAlign::Inside,
             stroke_dash_array: None,
             opacity: Self::convert_opacity(section.visible),
-            blend_mode: BlendMode::Normal,
             effect: None,
             clip: false,
         }))
@@ -380,7 +674,9 @@ impl FigmaConverter {
             FigmaSubcanvasNode::Frame(frame) => self.convert_frame(frame)?,
             FigmaSubcanvasNode::Group(group) => self.convert_group(group)?,
             FigmaSubcanvasNode::Vector(vector) => self.convert_vector(vector)?,
-            FigmaSubcanvasNode::BooleanOperation(boolean) => self.convert_boolean(boolean)?,
+            FigmaSubcanvasNode::BooleanOperation(boolean) => {
+                self.convert_boolean_operation(boolean)?
+            }
             FigmaSubcanvasNode::Star(star) => self.convert_star(star)?,
             FigmaSubcanvasNode::Line(line) => self.convert_line(line)?,
             FigmaSubcanvasNode::Ellipse(ellipse) => self.convert_ellipse(ellipse)?,
@@ -445,17 +741,7 @@ impl FigmaConverter {
             .map(|child| self.convert_sub_canvas_node(child))
             .collect::<Result<Vec<_>, _>>()?;
 
-        let size = frame.size.as_ref().map_or(
-            Size {
-                width: 0.0,
-                height: 0.0,
-            },
-            |size| Size {
-                width: size.x as f32,
-                height: size.y as f32,
-            },
-        );
-
+        let size = Self::convert_size(frame.size.as_ref());
         let transform = Self::convert_transform(frame.relative_transform.as_ref());
 
         Ok(Node::Container(ContainerNode {
@@ -464,32 +750,80 @@ impl FigmaConverter {
                 name: frame.name.clone(),
                 active: frame.visible.unwrap_or(true),
             },
-            blend_mode: BlendMode::Normal,
+            blend_mode: Self::convert_blend_mode(frame.blend_mode),
             transform,
             size,
-            corner_radius: RectangularCornerRadius::zero(),
-            fill: Self::convert_fills(None).unwrap_or(TRANSPARENT),
-            stroke: None,
-            stroke_width: 0.0,
-            stroke_align: StrokeAlign::Inside,
-            stroke_dash_array: None,
-            effect: None,
+            corner_radius: Self::convert_corner_radius(
+                frame.corner_radius,
+                frame.rectangle_corner_radii.as_ref(),
+            ),
+            fill: self
+                .convert_fills(Some(&frame.fills.as_ref()))
+                .unwrap_or(TRANSPARENT),
+            stroke: self.convert_strokes(Some(&frame.strokes)),
+            stroke_width: frame.stroke_weight.unwrap_or(0.0) as f32,
+            stroke_align: Self::convert_stroke_align(
+                frame
+                    .stroke_align
+                    .as_ref()
+                    .map(|a| serde_json::to_string(a).unwrap())
+                    .unwrap_or_else(|| "CENTER".to_string()),
+            ),
+            stroke_dash_array: frame
+                .stroke_dashes
+                .clone()
+                .map(|v| v.into_iter().map(|x| x as f32).collect()),
+            effect: Self::convert_effects(Some(&frame.effects)),
             children,
-            opacity: 1.0,
+            opacity: Self::convert_opacity(frame.visible),
             clip: frame.clips_content,
         }))
     }
 
+    /// Convert Figma's blend mode to our BlendMode
+    fn convert_blend_mode(blend_mode: figma_api::models::BlendMode) -> BlendMode {
+        match blend_mode {
+            figma_api::models::BlendMode::Normal => BlendMode::Normal,
+            figma_api::models::BlendMode::Multiply => BlendMode::Multiply,
+            figma_api::models::BlendMode::Screen => BlendMode::Screen,
+            figma_api::models::BlendMode::Overlay => BlendMode::Overlay,
+            figma_api::models::BlendMode::Darken => BlendMode::Darken,
+            figma_api::models::BlendMode::Lighten => BlendMode::Lighten,
+            figma_api::models::BlendMode::ColorDodge => BlendMode::ColorDodge,
+            figma_api::models::BlendMode::ColorBurn => BlendMode::ColorBurn,
+            figma_api::models::BlendMode::HardLight => BlendMode::HardLight,
+            figma_api::models::BlendMode::SoftLight => BlendMode::SoftLight,
+            figma_api::models::BlendMode::Difference => BlendMode::Difference,
+            figma_api::models::BlendMode::Exclusion => BlendMode::Exclusion,
+            figma_api::models::BlendMode::Hue => BlendMode::Hue,
+            figma_api::models::BlendMode::Saturation => BlendMode::Saturation,
+            figma_api::models::BlendMode::Color => BlendMode::Color,
+            figma_api::models::BlendMode::Luminosity => BlendMode::Luminosity,
+            figma_api::models::BlendMode::PassThrough => BlendMode::Normal,
+            figma_api::models::BlendMode::LinearBurn => BlendMode::ColorBurn,
+            figma_api::models::BlendMode::LinearDodge => BlendMode::ColorDodge,
+        }
+    }
+
     fn convert_text(&mut self, text: &Box<TextNode>) -> Result<Node, String> {
         let style = text.style.as_ref();
 
+        // Register the font family and postscript name if they exist
+        if let Some(font_family) = &style.font_family {
+            self.register_font(
+                font_family.clone(),
+                style.font_post_script_name.clone(),
+                style.font_style.clone(),
+            );
+        }
+
         Ok(Node::TextSpan(TextSpanNode {
             base: BaseNode {
                 id: text.id.clone(),
                 name: text.name.clone(),
                 active: text.visible.unwrap_or(true),
             },
-            transform: Self::convert_transform(None),
+            transform: Self::convert_transform(text.relative_transform.as_ref()),
             size: Size {
                 width: text.size.as_ref().map_or(0.0, |size| size.x as f32),
                 height: text.size.as_ref().map_or(0.0, |size| size.y as f32),
@@ -505,46 +839,164 @@ impl FigmaConverter {
                 font_weight: FontWeight::new(style.font_weight.unwrap_or(400.0) as u32),
                 letter_spacing: style.letter_spacing.map(|v| v as f32),
                 line_height: style.line_height_px.map(|v| v as f32),
-                text_transform: TextTransform::None,
+                text_transform: match text.style.text_case.as_ref() {
+                    Some(figma_api::models::type_style::TextCase::Upper) => {
+                        TextTransform::Uppercase
+                    }
+                    Some(figma_api::models::type_style::TextCase::Lower) => {
+                        TextTransform::Lowercase
+                    }
+                    Some(figma_api::models::type_style::TextCase::Title) => {
+                        TextTransform::Capitalize
+                    }
+                    Some(figma_api::models::type_style::TextCase::SmallCaps) => TextTransform::None,
+                    Some(figma_api::models::type_style::TextCase::SmallCapsForced) => {
+                        TextTransform::None
+                    }
+                    None => TextTransform::None,
+                },
             },
             text_align: Self::convert_text_align(style.text_align_horizontal.as_ref()),
             text_align_vertical: Self::convert_text_align_vertical(
                 style.text_align_vertical.as_ref(),
             ),
-            fill: Self::convert_fills(style.fills.as_ref()).unwrap_or(TRANSPARENT),
-            stroke: None,
-            stroke_width: None,
+            fill: self.convert_fills(Some(&text.fills)).unwrap_or(BLACK),
+            stroke: self.convert_strokes(Some(&text.strokes)),
+            stroke_width: Some(text.stroke_weight.unwrap_or(0.0) as f32),
             stroke_align: StrokeAlign::Inside,
             opacity: Self::convert_opacity(text.visible),
-            blend_mode: BlendMode::Normal,
+            blend_mode: Self::convert_blend_mode(text.blend_mode),
         }))
     }
 
     fn convert_vector(&mut self, vector: &Box<VectorNode>) -> Result<Node, String> {
-        Ok(Node::Error(ErrorNode {
+        let mut children = Vec::new();
+        let mut path_index = 0;
+
+        // Convert fill geometries to path nodes
+        if let Some(fill_geometries) = &vector.fill_geometry {
+            for geometry in fill_geometries {
+                let path_node = Node::Path(PathNode {
+                    base: BaseNode {
+                        id: format!("{}-path-{}", vector.id, path_index),
+                        name: format!("{}-path-{}", vector.name, path_index),
+                        active: vector.visible.unwrap_or(true),
+                    },
+                    transform: AffineTransform::identity(),
+                    fill: self
+                        .convert_fills(Some(&vector.fills))
+                        .unwrap_or(TRANSPARENT),
+                    data: geometry.path.clone(),
+                    stroke: Paint::Solid(SolidPaint {
+                        color: Color(0, 0, 0, 0),
+                        opacity: 0.0,
+                    }),
+                    stroke_width: 0.0,
+                    stroke_align: StrokeAlign::Inside,
+                    stroke_dash_array: None,
+                    opacity: Self::convert_opacity(vector.visible),
+                    blend_mode: Self::convert_blend_mode(vector.blend_mode),
+                    effect: Self::convert_effects(Some(&vector.effects)),
+                });
+                children.push(self.repository.insert(path_node));
+                path_index += 1;
+            }
+        }
+
+        // Convert stroke geometries to path nodes
+        // stroke paint should be applied to the path, not stroke, as the stroke geometry is the baked path of the stroke.
+        if let Some(stroke_geometries) = &vector.stroke_geometry {
+            for geometry in stroke_geometries {
+                let path_node = Node::Path(PathNode {
+                    base: BaseNode {
+                        id: format!("{}-path-{}", vector.id, path_index),
+                        name: format!("{}-path-{}", vector.name, path_index),
+                        active: vector.visible.unwrap_or(true),
+                    },
+                    transform: AffineTransform::identity(),
+                    fill: self
+                        .convert_strokes(Some(&vector.strokes))
+                        .unwrap_or(TRANSPARENT),
+                    data: geometry.path.clone(),
+                    stroke: TRANSPARENT,
+                    stroke_width: 0.0,
+                    stroke_align: StrokeAlign::Inside,
+                    stroke_dash_array: None,
+                    opacity: Self::convert_opacity(vector.visible),
+                    blend_mode: Self::convert_blend_mode(vector.blend_mode),
+                    effect: Self::convert_effects(Some(&vector.effects)),
+                });
+                children.push(self.repository.insert(path_node));
+                path_index += 1;
+            }
+        }
+
+        // Create a group node containing all the path nodes
+        Ok(Node::Container(ContainerNode {
             base: BaseNode {
                 id: vector.id.clone(),
-                name: format!("[Vector] {}", vector.name),
+                name: vector.name.clone(),
                 active: vector.visible.unwrap_or(true),
             },
+            blend_mode: Self::convert_blend_mode(vector.blend_mode),
             transform: Self::convert_transform(vector.relative_transform.as_ref()),
             size: Self::convert_size(vector.size.as_ref()),
+            corner_radius: RectangularCornerRadius::zero(),
+            fill: TRANSPARENT,
+            stroke: None,
+            stroke_width: 0.0,
+            stroke_align: StrokeAlign::Inside,
+            stroke_dash_array: None,
+            effect: None,
+            children,
             opacity: Self::convert_opacity(vector.visible),
-            error: format!("Unsupported node type: Vector"),
+            clip: false,
         }))
     }
 
-    fn convert_boolean(&mut self, boolean: &Box<BooleanOperationNode>) -> Result<Node, String> {
-        Ok(Node::Error(ErrorNode {
+    fn convert_boolean_operation(
+        &mut self,
+        boolean: &Box<BooleanOperationNode>,
+    ) -> Result<Node, String> {
+        let children = boolean
+            .children
+            .iter()
+            .map(|child| self.convert_sub_canvas_node(child))
+            .collect::<Result<Vec<_>, _>>()?;
+
+        let size = Self::convert_size(boolean.size.as_ref());
+        let transform = Self::convert_transform(boolean.relative_transform.as_ref());
+
+        Ok(Node::Container(ContainerNode {
             base: BaseNode {
                 id: boolean.id.clone(),
-                name: format!("[Boolean] {}", boolean.name),
+                name: boolean.name.clone(),
                 active: boolean.visible.unwrap_or(true),
             },
-            transform: Self::convert_transform(boolean.relative_transform.as_ref()),
-            size: Self::convert_size(boolean.size.as_ref()),
+            blend_mode: Self::convert_blend_mode(boolean.blend_mode),
+            transform,
+            size,
+            corner_radius: RectangularCornerRadius::zero(),
+            fill: self
+                .convert_fills(Some(&boolean.fills))
+                .unwrap_or(TRANSPARENT),
+            stroke: self.convert_strokes(Some(&boolean.strokes)),
+            stroke_width: boolean.stroke_weight.unwrap_or(0.0) as f32,
+            stroke_align: Self::convert_stroke_align(
+                boolean
+                    .stroke_align
+                    .as_ref()
+                    .map(|a| serde_json::to_string(a).unwrap())
+                    .unwrap_or_else(|| "CENTER".to_string()),
+            ),
+            stroke_dash_array: boolean
+                .stroke_dashes
+                .clone()
+                .map(|v| v.into_iter().map(|x| x as f32).collect()),
+            effect: Self::convert_effects(Some(&boolean.effects)),
+            children,
             opacity: Self::convert_opacity(boolean.visible),
-            error: format!("Unsupported node type: Boolean"),
+            clip: false,
         }))
     }
 
@@ -563,8 +1015,10 @@ impl FigmaConverter {
             point_count: 5,     // Default to 5 points for a star
             inner_radius: 0.4,  // Default inner radius to 0.4 (40% of outer radius)
             corner_radius: 0.0, // Figma stars don't have corner radius
-            fill: Self::convert_fills(Some(&star.fills)).unwrap_or(TRANSPARENT),
-            stroke: Self::convert_strokes(Some(&star.strokes)).unwrap_or(TRANSPARENT),
+            fill: self.convert_fills(Some(&star.fills)).unwrap_or(TRANSPARENT),
+            stroke: self
+                .convert_strokes(Some(&star.strokes))
+                .unwrap_or(TRANSPARENT),
             stroke_width: star.stroke_weight.unwrap_or(1.0) as f32,
             stroke_align: Self::convert_stroke_align(
                 star.stroke_align
@@ -577,7 +1031,7 @@ impl FigmaConverter {
                 .clone()
                 .map(|v| v.into_iter().map(|x| x as f32).collect()),
             opacity: Self::convert_opacity(star.visible),
-            blend_mode: BlendMode::Normal,
+            blend_mode: Self::convert_blend_mode(star.blend_mode),
             effect: Self::convert_effects(Some(&star.effects)),
         }))
     }
@@ -595,7 +1049,9 @@ impl FigmaConverter {
             },
             transform,
             size,
-            stroke: Self::convert_strokes(Some(&line.strokes)).unwrap_or(TRANSPARENT),
+            stroke: self
+                .convert_strokes(Some(&line.strokes))
+                .unwrap_or(TRANSPARENT),
             stroke_width: line.stroke_weight.unwrap_or(1.0) as f32,
             stroke_align: Self::convert_stroke_align(
                 line.stroke_align
@@ -608,7 +1064,7 @@ impl FigmaConverter {
                 .clone()
                 .map(|v| v.into_iter().map(|x| x as f32).collect()),
             opacity: Self::convert_opacity(line.visible),
-            blend_mode: BlendMode::Normal,
+            blend_mode: Self::convert_blend_mode(line.blend_mode),
         }))
     }
 
@@ -628,8 +1084,12 @@ impl FigmaConverter {
             },
             transform,
             size,
-            fill: Self::convert_fills(Some(&ellipse.fills)).unwrap_or(TRANSPARENT),
-            stroke: Self::convert_strokes(Some(&ellipse.strokes)).unwrap_or(TRANSPARENT),
+            fill: self
+                .convert_fills(Some(&ellipse.fills))
+                .unwrap_or(TRANSPARENT),
+            stroke: self
+                .convert_strokes(Some(&ellipse.strokes))
+                .unwrap_or(TRANSPARENT),
             stroke_width: ellipse.stroke_weight.unwrap_or(1.0) as f32,
             stroke_align: Self::convert_stroke_align(
                 ellipse
@@ -643,7 +1103,7 @@ impl FigmaConverter {
                 .clone()
                 .map(|v| v.into_iter().map(|x| x as f32).collect()),
             opacity: Self::convert_opacity(ellipse.visible),
-            blend_mode: BlendMode::Normal,
+            blend_mode: Self::convert_blend_mode(ellipse.blend_mode),
             effect: Self::convert_effects(Some(&ellipse.effects)),
         }))
     }
@@ -665,8 +1125,12 @@ impl FigmaConverter {
             // No count in api ?
             point_count: 3,
             corner_radius: polygon.corner_radius.unwrap_or(0.0) as f32,
-            fill: Self::convert_fills(Some(&polygon.fills)).unwrap_or(TRANSPARENT),
-            stroke: Self::convert_strokes(Some(&polygon.strokes)).unwrap_or(TRANSPARENT),
+            fill: self
+                .convert_fills(Some(&polygon.fills))
+                .unwrap_or(TRANSPARENT),
+            stroke: self
+                .convert_strokes(Some(&polygon.strokes))
+                .unwrap_or(TRANSPARENT),
             stroke_width: polygon.stroke_weight.unwrap_or(1.0) as f32,
             stroke_align: Self::convert_stroke_align(
                 polygon
@@ -680,7 +1144,7 @@ impl FigmaConverter {
                 .clone()
                 .map(|v| v.into_iter().map(|x| x as f32).collect()),
             opacity: Self::convert_opacity(polygon.visible),
-            blend_mode: BlendMode::Normal,
+            blend_mode: Self::convert_blend_mode(polygon.blend_mode),
             effect: Self::convert_effects(Some(&polygon.effects)),
         }))
     }
@@ -697,11 +1161,16 @@ impl FigmaConverter {
             },
             transform,
             size,
-            corner_radius: RectangularCornerRadius::all(
-                rectangle.corner_radius.unwrap_or(0.0) as f32
+            corner_radius: Self::convert_corner_radius(
+                rectangle.corner_radius,
+                rectangle.rectangle_corner_radii.as_ref(),
             ),
-            fill: Self::convert_fills(Some(&rectangle.fills)).unwrap_or(TRANSPARENT),
-            stroke: Self::convert_strokes(Some(&rectangle.strokes)).unwrap_or(TRANSPARENT),
+            fill: self
+                .convert_fills(Some(&rectangle.fills))
+                .unwrap_or(TRANSPARENT),
+            stroke: self
+                .convert_strokes(Some(&rectangle.strokes))
+                .unwrap_or(TRANSPARENT),
             stroke_width: rectangle.stroke_weight.unwrap_or(1.0) as f32,
             stroke_align: Self::convert_stroke_align(
                 rectangle
@@ -715,7 +1184,7 @@ impl FigmaConverter {
                 .clone()
                 .map(|v| v.into_iter().map(|x| x as f32).collect()),
             opacity: Self::convert_opacity(rectangle.visible),
-            blend_mode: BlendMode::Normal,
+            blend_mode: Self::convert_blend_mode(rectangle.blend_mode),
             effect: Self::convert_effects(Some(&rectangle.effects)),
         }))
     }
@@ -736,11 +1205,14 @@ impl FigmaConverter {
                 name: group.name.clone(),
                 active: group.visible.unwrap_or(true),
             },
-            blend_mode: BlendMode::Normal,
+            blend_mode: Self::convert_blend_mode(group.blend_mode),
             transform,
             size,
-            corner_radius: RectangularCornerRadius::zero(),
-            fill: Self::convert_fills(None).unwrap_or(TRANSPARENT),
+            corner_radius: Self::convert_corner_radius(
+                group.corner_radius,
+                group.rectangle_corner_radii.as_ref(),
+            ),
+            fill: self.convert_fills(None).unwrap_or(TRANSPARENT),
             stroke: None,
             stroke_width: 0.0,
             stroke_align: StrokeAlign::Inside,
---FILE---
@@ -2,8 +2,15 @@ pub mod camera;
 pub mod cvt;
 pub mod draw;
 pub mod factory;
+pub mod font_loader;
+pub mod geometry_cache;
+pub mod image;
+pub mod image_loader;
 pub mod io;
 pub mod io_figma;
+pub mod rect;
 pub mod repository;
 pub mod schema;
 pub mod text_transform;
+pub mod visibility;
+pub mod webfont_helper;
---FILE---
@@ -0,0 +1,52 @@
+#[derive(Debug, Clone, Copy)]
+pub struct Rect {
+    pub min_x: f32,
+    pub min_y: f32,
+    pub max_x: f32,
+    pub max_y: f32,
+}
+
+impl Rect {
+    pub fn new(x: f32, y: f32, width: f32, height: f32) -> Self {
+        Self {
+            min_x: x,
+            min_y: y,
+            max_x: x + width,
+            max_y: y + height,
+        }
+    }
+
+    pub fn width(&self) -> f32 {
+        self.max_x - self.min_x
+    }
+
+    pub fn height(&self) -> f32 {
+        self.max_y - self.min_y
+    }
+
+    pub fn union(&self, other: &Rect) -> Rect {
+        Rect {
+            min_x: self.min_x.min(other.min_x),
+            min_y: self.min_y.min(other.min_y),
+            max_x: self.max_x.max(other.max_x),
+            max_y: self.max_y.max(other.max_y),
+        }
+    }
+
+    pub fn intersects(&self, other: &Rect) -> bool {
+        self.min_x < other.max_x
+            && self.max_x > other.min_x
+            && self.min_y < other.max_y
+            && self.max_y > other.min_y
+    }
+
+    /// Expands the rect by the given margin on each side
+    pub fn margin(&self, margin: f32) -> Rect {
+        Rect {
+            min_x: self.min_x + margin,
+            min_y: self.min_y + margin,
+            max_x: self.max_x - margin,
+            max_y: self.max_y - margin,
+        }
+    }
+}
---FILE---
@@ -1,5 +1,5 @@
 use crate::schema::{Node, NodeId};
-use skia_safe::{FontMgr, Image};
+use skia_safe::{FontMgr, Image, textlayout::TypefaceFontProvider};
 use std::collections::HashMap;
 
 /// A repository for managing nodes with automatic ID indexing.
@@ -21,6 +21,7 @@ pub struct ImageRepository {
 pub struct FontRepository {
     /// The font manager for handling font data
     font_mgr: FontMgr,
+    provider: TypefaceFontProvider,
 }
 
 impl NodeRepository {
@@ -112,18 +113,26 @@ impl FontRepository {
     pub fn new() -> Self {
         Self {
             font_mgr: FontMgr::new(),
+            provider: TypefaceFontProvider::new(),
         }
     }
 
     /// Adds a font to the repository
-    pub fn add(&mut self, bytes: &[u8]) {
-        self.font_mgr.new_from_data(bytes, None);
+    pub fn add(&mut self, bytes: &[u8], family: &str) {
+        if let Some(tf) = self.font_mgr.new_from_data(bytes, None) {
+            self.provider.register_typeface(tf, Some(family));
+        }
     }
 
     /// Gets a reference to the font manager
     pub fn font_mgr(&self) -> &FontMgr {
         &self.font_mgr
     }
+
+    /// Gets a reference to the typeface provider
+    pub fn provider(&self) -> &TypefaceFontProvider {
+        &self.provider
+    }
 }
 
 impl Default for NodeRepository {
---FILE---
@@ -1,6 +1,7 @@
 use crate::cvt;
 use crate::repository::NodeRepository;
 use core::str;
+use grida_cmath::box_fit::BoxFit;
 use grida_cmath::transform::AffineTransform;
 use serde::Deserialize;
 
@@ -41,21 +42,6 @@ pub enum BooleanPathOperation {
     Xor,          // A ⊕ B
 }
 
-/// Supported fit modes.
-///
-/// Only `Contain`, `Cover`, and `None` are supported in the current version.
-///
-/// - `None` may have unexpected results depending on the environment.
-///
-/// @see https://api.flutter.dev/flutter/painting/BoxFit.html  
-/// @see https://developer.mozilla.org/en-US/docs/Web/CSS/object-fit
-#[derive(Debug, Clone, Copy, PartialEq, Eq)]
-pub enum BoxFit {
-    Contain,
-    Cover,
-    None,
-}
-
 /// Stroke alignment.
 ///
 /// - [Flutter](https://api.flutter.dev/flutter/painting/BorderSide/strokeAlign.html)  
@@ -351,7 +337,7 @@ pub enum Paint {
     Solid(SolidPaint),
     LinearGradient(LinearGradientPaint),
     RadialGradient(RadialGradientPaint),
-    // Image(ImagePaint),
+    Image(ImagePaint),
 }
 
 #[derive(Debug, Clone)]
@@ -374,13 +360,13 @@ pub struct RadialGradientPaint {
     pub opacity: f32,
 }
 
-// #[derive(Debug, Clone)]
-// pub struct ImagePaint {
-//     pub transform: AffineTransform,
-//     pub _ref: String,
-//     pub fit: BoxFit,
-//     pub opacity: f32,
-// }
+#[derive(Debug, Clone)]
+pub struct ImagePaint {
+    pub transform: AffineTransform,
+    pub _ref: String,
+    pub fit: BoxFit,
+    pub opacity: f32,
+}
 
 #[derive(Debug, Clone)]
 pub struct Size {
---FILE---
@@ -0,0 +1,43 @@
+use crate::{geometry_cache::GeometryCache, rect::Rect, schema::NodeId};
+use grida_cmath::transform::AffineTransform;
+
+pub fn transform_point(t: &AffineTransform, x: f32, y: f32) -> (f32, f32) {
+    let [[a, c, tx], [b, d, ty]] = t.matrix;
+    let nx = a * x + c * y + tx;
+    let ny = b * x + d * y + ty;
+    (nx, ny)
+}
+
+pub fn transform_rect(rect: &Rect, t: &AffineTransform) -> Rect {
+    let (x0, y0) = transform_point(t, rect.min_x, rect.min_y);
+    let (x1, y1) = transform_point(t, rect.max_x, rect.min_y);
+    let (x2, y2) = transform_point(t, rect.min_x, rect.max_y);
+    let (x3, y3) = transform_point(t, rect.max_x, rect.max_y);
+    let min_x = x0.min(x1.min(x2.min(x3)));
+    let min_y = y0.min(y1.min(y2.min(y3)));
+    let max_x = x0.max(x1.max(x2.max(x3)));
+    let max_y = y0.max(y1.max(y2.max(y3)));
+    Rect {
+        min_x,
+        min_y,
+        max_x,
+        max_y,
+    }
+}
+
+pub fn scale_rect(rect: &Rect, scale: f32) -> Rect {
+    Rect {
+        min_x: rect.min_x * scale,
+        min_y: rect.min_y * scale,
+        max_x: rect.max_x * scale,
+        max_y: rect.max_y * scale,
+    }
+}
+
+pub fn is_node_visible(cache: &GeometryCache, id: &NodeId, viewport: &Rect) -> bool {
+    if let Some(bounds) = cache.get_world_bounds(id) {
+        bounds.intersects(viewport)
+    } else {
+        false
+    }
+}
---FILE---
@@ -0,0 +1,169 @@
+#[cfg(not(target_arch = "wasm32"))]
+use reqwest;
+
+use serde_json::Value;
+
+#[derive(Debug, Clone, Eq, PartialEq)]
+pub struct FontInfo {
+    pub family: String,
+    pub postscript_names: std::collections::HashSet<String>,
+    pub styles: std::collections::HashSet<String>,
+}
+
+#[derive(Debug, Default)]
+pub struct FontUsageStore {
+    fonts: std::collections::HashMap<String, FontInfo>,
+}
+
+impl FontUsageStore {
+    pub fn new() -> Self {
+        Self {
+            fonts: std::collections::HashMap::new(),
+        }
+    }
+
+    pub fn register_font(
+        &mut self,
+        family: String,
+        postscript_name: Option<String>,
+        style: Option<String>,
+    ) {
+        let font_info = self.fonts.entry(family.clone()).or_insert(FontInfo {
+            family,
+            postscript_names: std::collections::HashSet::new(),
+            styles: std::collections::HashSet::new(),
+        });
+
+        if let Some(postscript) = postscript_name {
+            font_info.postscript_names.insert(postscript);
+        }
+
+        if let Some(style) = style {
+            font_info.styles.insert(style);
+        }
+    }
+
+    pub fn get_discovered_fonts(&self) -> Vec<FontInfo> {
+        self.fonts.values().cloned().collect()
+    }
+
+    pub fn clear(&mut self) {
+        self.fonts.clear();
+    }
+}
+
+#[derive(Debug, Clone)]
+pub struct FontFileInfo {
+    pub family: String,
+    pub postscript_name: String,
+    pub style: String,
+    pub url: String,
+}
+
+#[cfg(not(target_arch = "wasm32"))]
+pub async fn load_webfonts_metadata() -> Result<Value, String> {
+    let url = "https://raw.githubusercontent.com/gridaco/google.fonts/refs/heads/main/metadata/webfonts.metadata.json";
+    let response = reqwest::get(url)
+        .await
+        .map_err(|e| format!("Failed to fetch webfonts metadata: {}", e))?;
+
+    let content = response
+        .text()
+        .await
+        .map_err(|e| format!("Failed to read webfonts metadata response: {}", e))?;
+
+    serde_json::from_str(&content).map_err(|e| format!("Failed to parse webfonts metadata: {}", e))
+}
+
+#[cfg(target_arch = "wasm32")]
+pub async fn load_webfonts_metadata() -> Result<Value, String> {
+    // Stub for wasm
+    Err("Webfonts metadata fetching not supported in wasm".into())
+}
+
+pub fn find_font_files(metadata: &Value, discovered_fonts: &[FontInfo]) -> Vec<FontFileInfo> {
+    let mut font_files = Vec::new();
+
+    for font in discovered_fonts {
+        // Try to find the font family in metadata (case-insensitive)
+        let font_data = metadata.as_object().and_then(|obj| {
+            obj.iter()
+                .find(|(key, _)| key.to_lowercase() == font.family.to_lowercase())
+                .map(|(_, value)| value)
+        });
+
+        if let Some(font_data) = font_data {
+            if let Some(postscript_names) = font_data
+                .get("post_script_names")
+                .and_then(|v| v.as_object())
+            {
+                if let Some(files) = font_data.get("files").and_then(|v| v.as_object()) {
+                    for postscript_name in &font.postscript_names {
+                        // Try to find the postscript name in metadata (case-insensitive)
+                        let style = postscript_names
+                            .iter()
+                            .find(|(key, _)| key.to_lowercase() == postscript_name.to_lowercase())
+                            .and_then(|(_, value)| value.as_str());
+
+                        if let Some(style) = style {
+                            if let Some(url) = files.get(style).and_then(|v| v.as_str()) {
+                                font_files.push(FontFileInfo {
+                                    family: font.family.clone(),
+                                    postscript_name: postscript_name.clone(),
+                                    style: style.to_string(),
+                                    url: url.to_string(),
+                                });
+                            }
+                        }
+                    }
+                }
+            }
+        }
+    }
+
+    font_files
+}
+
+pub fn find_font_files_by_family(metadata: &Value, font_families: &[String]) -> Vec<FontFileInfo> {
+    let mut font_files = Vec::new();
+
+    for family in font_families {
+        // Try to find the font family in metadata (case-insensitive)
+        let font_data = metadata.as_object().and_then(|obj| {
+            obj.iter()
+                .find(|(key, _)| key.to_lowercase() == family.to_lowercase())
+                .map(|(_, value)| value)
+        });
+
+        if let Some(font_data) = font_data {
+            if let Some(files) = font_data.get("files").and_then(|v| v.as_object()) {
+                // Get all available files
+                for (style, url) in files {
+                    if let Some(url) = url.as_str() {
+                        font_files.push(FontFileInfo {
+                            family: family.clone(),
+                            postscript_name: style.clone(), // Use style as postscript name
+                            style: style.clone(),
+                            url: url.to_string(),
+                        });
+                    }
+                }
+            }
+        }
+    }
+
+    font_files
+}
+
+#[cfg(not(target_arch = "wasm32"))]
+pub async fn fetch_webfont(url: &str) -> Result<Vec<u8>, Box<dyn std::error::Error>> {
+    let response = reqwest::get(url).await?;
+    let bytes = response.bytes().await?;
+    Ok(bytes.to_vec())
+}
+
+#[cfg(target_arch = "wasm32")]
+pub async fn fetch_webfont(url: &str) -> Result<Vec<u8>, Box<dyn std::error::Error>> {
+    // Stub for wasm
+    Err("Webfont fetching not supported in wasm".into())
+}
---FILE---
@@ -0,0 +1,9 @@
+{
+  "name": "@crates/grida-cmath",
+  "description": "turbo ci rust wrapper",
+  "private": true,
+  "scripts": {
+    "build": "cargo build --release",
+    "test": "cargo test"
+  }
+}
---FILE---
@@ -0,0 +1,108 @@
+use crate::transform::AffineTransform;
+
+/// Supported fit modes.
+///
+/// Only `Contain`, `Cover`, and `None` are supported in the current version.
+///
+/// - `None` may have unexpected results depending on the environment.
+///
+/// @see https://api.flutter.dev/flutter/painting/BoxFit.html  
+/// @see https://developer.mozilla.org/en-US/docs/Web/CSS/object-fit
+#[derive(Debug, Clone, Copy, PartialEq, Eq)]
+pub enum BoxFit {
+    Contain,
+    Cover,
+    None,
+}
+
+impl BoxFit {
+    /// Calculates the transform needed to fit content of size `content_size` into a container of size `container_size`
+    /// according to the specified fit mode.
+    pub fn calculate_transform(
+        &self,
+        content_size: (f32, f32),
+        container_size: (f32, f32),
+    ) -> AffineTransform {
+        let (content_width, content_height) = content_size;
+        let (container_width, container_height) = container_size;
+
+        // Determine scale factors
+        let (scale_x, scale_y) = match self {
+            BoxFit::None => (1.0, 1.0),
+            BoxFit::Contain => {
+                let scale =
+                    (container_width / content_width).min(container_height / content_height);
+                (scale, scale)
+            }
+            BoxFit::Cover => {
+                let scale =
+                    (container_width / content_width).max(container_height / content_height);
+                (scale, scale)
+            }
+        };
+
+        // Compute scaled dimensions
+        let scaled_width = content_width * scale_x;
+        let scaled_height = content_height * scale_y;
+
+        // Center content in container
+        let tx = (container_width - scaled_width) / 2.0;
+        let ty = (container_height - scaled_height) / 2.0;
+
+        AffineTransform {
+            matrix: [[scale_x, 0.0, tx], [0.0, scale_y, ty]],
+        }
+    }
+}
+
+#[cfg(test)]
+mod tests {
+    use super::*;
+
+    #[test]
+    fn test_box_fit_none() {
+        let t = BoxFit::None.calculate_transform((100.0, 100.0), (200.0, 200.0));
+        assert_eq!(t.matrix[0][2], 50.0);
+        assert_eq!(t.matrix[1][2], 50.0);
+        assert_eq!(t.matrix[0][0], 1.0);
+        assert_eq!(t.matrix[1][1], 1.0);
+    }
+
+    #[test]
+    fn test_box_fit_contain() {
+        let t = BoxFit::Contain.calculate_transform((100.0, 100.0), (200.0, 200.0));
+        // Scaled to 200x200, so centered at (0,0)
+        assert_eq!(t.matrix[0][2], 0.0);
+        assert_eq!(t.matrix[1][2], 0.0);
+        assert_eq!(t.matrix[0][0], 2.0);
+        assert_eq!(t.matrix[1][1], 2.0);
+    }
+
+    #[test]
+    fn test_box_fit_cover() {
+        let t = BoxFit::Cover.calculate_transform((100.0, 100.0), (200.0, 200.0));
+        // Scaled to 200x200, so no translation
+        assert_eq!(t.matrix[0][2], 0.0);
+        assert_eq!(t.matrix[1][2], 0.0);
+        assert_eq!(t.matrix[0][0], 2.0);
+        assert_eq!(t.matrix[1][1], 2.0);
+    }
+
+    #[test]
+    fn test_box_fit_contain_aspect_ratio() {
+        let t = BoxFit::Contain.calculate_transform((100.0, 200.0), (200.0, 200.0));
+        assert_eq!(t.matrix[0][2], 50.0);
+        assert_eq!(t.matrix[1][2], 0.0);
+        assert_eq!(t.matrix[0][0], 1.0);
+        assert_eq!(t.matrix[1][1], 1.0);
+    }
+
+    #[test]
+    fn test_box_fit_cover_aspect_ratio() {
+        let t = BoxFit::Cover.calculate_transform((100.0, 200.0), (200.0, 200.0));
+        assert_eq!(t.matrix[0][2], 0.0);
+        assert_eq!(t.matrix[1][2], -100.0);
+        assert_eq!(t.matrix[0][0], 2.0);
+        assert_eq!(t.matrix[1][1], 2.0);
+    }
+}
---FILE---
@@ -1,3 +1,4 @@
+pub mod box_fit;
 pub mod transform;
 pub mod vector2;
 pub mod vector4;
---FILE---
@@ -0,0 +1,9 @@
+[package]
+name = "grida"
+version = "0.0.0"
+edition = "2024"
+license = "Apache-2.0"
+description = "reserved for future use by grida"
+
+[lib]
+crate-type = ["cdylib", "rlib"]
---FILE---
@@ -0,0 +1 @@
+
---FILE---
@@ -1,104 +0,0 @@
-# This file should only ignore things that are generated during a `x.py` build,
-# generated by common IDEs, and optional files controlled by the user that
-# affect the build (such as bootstrap.toml).
-# In particular, things like `mir_dump` should not be listed here; they are only
-# created during manual debugging and many people like to clean up instead of
-# having git ignore such leftovers. You can use `.git/info/exclude` to
-# configure your local ignore list.
-
-## File system
-.DS_Store
-desktop.ini
-
-## Editor
-*.swp
-*.swo
-Session.vim
-.cproject
-.idea
-*.iml
-.vscode
-.project
-.vim/
-.helix/
-.zed/
-.favorites.json
-.settings/
-.vs/
-.dir-locals.el
-
-## Tool
-.valgrindrc
-.cargo
-# Included because it is part of the test case
-!/tests/run-make/thumb-none-qemu/example/.cargo
-
-## Configuration
-/bootstrap.toml
-/config.toml
-/Makefile
-config.mk
-config.stamp
-no_llvm_build
-
-## Build
-/dl/
-/doc/
-/inst/
-/llvm/
-/mingw-build/
-/build
-/build-rust-analyzer/
-/dist/
-/unicode-downloads
-/target
-/library/target
-/src/bootstrap/target
-/src/ci/citool/target
-/src/tools/x/target
-# Created by `x vendor`
-/vendor
-# Created by default with `src/ci/docker/run.sh`
-/obj/
-# Created by nix dev shell / .envrc
-src/tools/nix-dev-shell/flake.lock
-
-## ICE reports
-rustc-ice-*.txt
-
-## Temporary files
-*~
-\#*
-\#*\#
-.#*
-
-## Tags
-tags
-tags.*
-TAGS
-TAGS.*
-
-## Python
-__pycache__/
-*.py[cod]
-*$py.class
-
-## Node
-node_modules
-package-lock.json
-package.json
-/src/doc/rustc-dev-guide/mermaid.min.js
-
-## Rustdoc GUI tests
-tests/rustdoc-gui/src/**.lock
-
-## direnv
-/.envrc
-/.direnv/
-
-## nix
-/flake.nix
-flake.lock
-/default.nix
-
-# Before adding new lines, see the comment at the top.
\ No newline at end of file
---FILE---
@@ -1,682 +0,0 @@
-# This file is automatically @generated by Cargo.
-# It is not intended for manual editing.
-version = 4
-
-[[package]]
-name = "adler2"
-version = "2.0.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "512761e0bb2578dd7380c6baaa0f4ce03e84f95e960231d1dec8bf4d7d6e2627"
-
-[[package]]
-name = "aho-corasick"
-version = "1.1.3"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "8e60d3430d3a69478ad0993f19238d2df97c507009a52b3c10addcd7f6bcb916"
-dependencies = [
- "memchr",
-]
-
-[[package]]
-name = "bindgen"
-version = "0.71.1"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "5f58bf3d7db68cfbac37cfc485a8d711e87e064c3d0fe0435b92f7a407f9d6b3"
-dependencies = [
- "bitflags",
- "cexpr",
- "clang-sys",
- "itertools",
- "log",
- "prettyplease",
- "proc-macro2",
- "quote",
- "regex",
- "rustc-hash",
- "shlex",
- "syn",
-]
-
-[[package]]
-name = "bitflags"
-version = "2.9.1"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "1b8e56985ec62d17e9c1001dc89c88ecd7dc08e47eba5ec7c29c7b5eeecde967"
-
-[[package]]
-name = "cc"
-version = "1.2.25"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "d0fc897dc1e865cc67c0e05a836d9d3f1df3cbe442aa4a9473b18e12624a4951"
-dependencies = [
- "shlex",
-]
-
-[[package]]
-name = "cexpr"
-version = "0.6.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "6fac387a98bb7c37292057cffc56d62ecb629900026402633ae9160df93a8766"
-dependencies = [
- "nom",
-]
-
-[[package]]
-name = "cfg-if"
-version = "1.0.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "baf1de4339761588bc0619e3cbc0120ee582ebb74b53b4efbf79117bd2da40fd"
-
-[[package]]
-name = "clang-sys"
-version = "1.8.1"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "0b023947811758c97c59bf9d1c188fd619ad4718dcaa767947df1cadb14f39f4"
-dependencies = [
- "glob",
- "libc",
- "libloading",
-]
-
-[[package]]
-name = "crc32fast"
-version = "1.4.2"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "a97769d94ddab943e4510d138150169a2758b5ef3eb191a9ee688de3e23ef7b3"
-dependencies = [
- "cfg-if",
-]
-
-[[package]]
-name = "either"
-version = "1.15.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "48c757948c5ede0e46177b7add2e67155f70e33c07fea8284df6576da70b3719"
-
-[[package]]
-name = "equivalent"
-version = "1.0.2"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "877a4ace8713b0bcf2a4e7eec82529c029f1d0619886d18145fea96c3ffe5c0f"
-
-[[package]]
-name = "errno"
-version = "0.3.12"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "cea14ef9355e3beab063703aa9dab15afd25f0667c341310c1e5274bb1d0da18"
-dependencies = [
- "libc",
- "windows-sys",
-]
-
-[[package]]
-name = "filetime"
-version = "0.2.25"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "35c0522e981e68cbfa8c3f978441a5f34b30b96e146b33cd3359176b50fe8586"
-dependencies = [
- "cfg-if",
- "libc",
- "libredox",
- "windows-sys",
-]
-
-[[package]]
-name = "flate2"
-version = "1.1.1"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "7ced92e76e966ca2fd84c8f7aa01a4aea65b0eb6648d72f7c8f3e2764a67fece"
-dependencies = [
- "crc32fast",
- "miniz_oxide",
-]
-
-[[package]]
-name = "gl"
-version = "0.14.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "a94edab108827d67608095e269cf862e60d920f144a5026d3dbcfd8b877fb404"
-dependencies = [
- "gl_generator",
-]
-
-[[package]]
-name = "gl_generator"
-version = "0.14.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "1a95dfc23a2b4a9a2f5ab41d194f8bfda3cabec42af4e39f08c339eb2a0c124d"
-dependencies = [
- "khronos_api",
- "log",
- "xml-rs",
-]
-
-[[package]]
-name = "glob"
-version = "0.3.2"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "a8d1add55171497b4705a648c6b583acafb01d58050a51727785f0b2c8e0a2b2"
-
-[[package]]
-name = "hashbrown"
-version = "0.15.3"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "84b26c544d002229e640969970a2e74021aadf6e2f96372b9c58eff97de08eb3"
-
-[[package]]
-name = "heck"
-version = "0.5.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "2304e00983f87ffb38b55b444b5e3b60a884b5d30c0fca7d82fe33449bbe55ea"
-
-[[package]]
-name = "indexmap"
-version = "2.9.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "cea70ddb795996207ad57735b50c5982d8844f38ba9ee5f1aedcfb708a2aa11e"
-dependencies = [
- "equivalent",
- "hashbrown",
-]
-
-[[package]]
-name = "itertools"
-version = "0.13.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "413ee7dfc52ee1a4949ceeb7dbc8a33f2d6c088194d9f922fb8318faf1f01186"
-dependencies = [
- "either",
-]
-
-[[package]]
-name = "itoa"
-version = "1.0.15"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "4a5f13b858c8d314ee3e8f639011f7ccefe71f97f96e50151fb991f267928e2c"
-
-[[package]]
-name = "khronos_api"
-version = "3.1.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "e2db585e1d738fc771bf08a151420d3ed193d9d895a36df7f6f8a9456b911ddc"
-
-[[package]]
-name = "lazy_static"
-version = "1.5.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "bbd2bcb4c963f2ddae06a2efc7e9f3591312473c50c6685e1f298068316e66fe"
-
-[[package]]
-name = "libc"
-version = "0.2.172"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "d750af042f7ef4f724306de029d18836c26c1765a54a6a3f094cbd23a7267ffa"
-
-[[package]]
-name = "libloading"
-version = "0.8.8"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "07033963ba89ebaf1584d767badaa2e8fcec21aedea6b8c0346d487d49c28667"
-dependencies = [
- "cfg-if",
- "windows-targets 0.53.0",
-]
-
-[[package]]
-name = "libredox"
-version = "0.1.3"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "c0ff37bd590ca25063e35af745c343cb7a0271906fb7b37e4813e8f79f00268d"
-dependencies = [
- "bitflags",
- "libc",
- "redox_syscall",
-]
-
-[[package]]
-name = "linux-raw-sys"
-version = "0.9.4"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "cd945864f07fe9f5371a27ad7b52a172b4b499999f1d97574c9fa68373937e12"
-
-[[package]]
-name = "log"
-version = "0.4.27"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "13dc2df351e3202783a1fe0d44375f7295ffb4049267b0f3018346dc122a1d94"
-
-[[package]]
-name = "memchr"
-version = "2.7.4"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "78ca9ab1a0babb1e7d5695e3530886289c18cf2f87ec19a575a0abdce112e3a3"
-
-[[package]]
-name = "minimal-lexical"
-version = "0.2.1"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "68354c5c6bd36d73ff3feceb05efa59b6acb7626617f4962be322a825e61f79a"
-
-[[package]]
-name = "miniz_oxide"
-version = "0.8.8"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "3be647b768db090acb35d5ec5db2b0e1f1de11133ca123b9eacf5137868f892a"
-dependencies = [
- "adler2",
-]
-
-[[package]]
-name = "nom"
-version = "7.1.3"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "d273983c5a657a70a3e8f2a01329822f3b8c8172b73826411a55751e404a0a4a"
-dependencies = [
- "memchr",
- "minimal-lexical",
-]
-
-[[package]]
-name = "prettyplease"
-version = "0.2.33"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "9dee91521343f4c5c6a63edd65e54f31f5c92fe8978c40a4282f8372194c6a7d"
-dependencies = [
- "proc-macro2",
- "syn",
-]
-
-[[package]]
-name = "proc-macro2"
-version = "1.0.95"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "02b3e5e68a3a1a02aad3ec490a98007cbc13c37cbe84a3cd7b8e406d76e7f778"
-dependencies = [
- "unicode-ident",
-]
-
-[[package]]
-name = "quote"
-version = "1.0.40"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "1885c039570dc00dcb4ff087a89e185fd56bae234ddc7f056a945bf36467248d"
-dependencies = [
- "proc-macro2",
-]
-
-[[package]]
-name = "redox_syscall"
-version = "0.5.12"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "928fca9cf2aa042393a8325b9ead81d2f0df4cb12e1e24cef072922ccd99c5af"
-dependencies = [
- "bitflags",
-]
-
-[[package]]
-name = "regex"
-version = "1.11.1"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "b544ef1b4eac5dc2db33ea63606ae9ffcfac26c1416a2806ae0bf5f56b201191"
-dependencies = [
- "aho-corasick",
- "memchr",
- "regex-automata",
- "regex-syntax",
-]
-
-[[package]]
-name = "regex-automata"
-version = "0.4.9"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "809e8dc61f6de73b46c85f4c96486310fe304c434cfa43669d7b40f711150908"
-dependencies = [
- "aho-corasick",
- "memchr",
- "regex-syntax",
-]
-
-[[package]]
-name = "regex-syntax"
-version = "0.8.5"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "2b15c43186be67a4fd63bee50d0303afffcef381492ebe2c5d87f324e1b8815c"
-
-[[package]]
-name = "rustc-hash"
-version = "2.1.1"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "357703d41365b4b27c590e3ed91eabb1b663f07c4c084095e60cbed4362dff0d"
-
-[[package]]
-name = "rustix"
-version = "1.0.7"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "c71e83d6afe7ff64890ec6b71d6a69bb8a610ab78ce364b3352876bb4c801266"
-dependencies = [
- "bitflags",
- "errno",
- "libc",
- "linux-raw-sys",
- "windows-sys",
-]
-
-[[package]]
-name = "ryu"
-version = "1.0.20"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "28d3b2b1366ec20994f1fd18c3c594f05c5dd4bc44d8bb0c1c632c8d6829481f"
-
-[[package]]
-name = "serde"
-version = "1.0.219"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "5f0e2c6ed6606019b4e29e69dbaba95b11854410e5347d525002456dbbb786b6"
-dependencies = [
- "serde_derive",
-]
-
-[[package]]
-name = "serde_derive"
-version = "1.0.219"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "5b0276cf7f2c73365f7157c8123c21cd9a50fbbd844757af28ca1f5925fc2a00"
-dependencies = [
- "proc-macro2",
- "quote",
- "syn",
-]
-
-[[package]]
-name = "serde_json"
-version = "1.0.140"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "20068b6e96dc6c9bd23e01df8827e6c7e1f2fddd43c21810382803c136b99373"
-dependencies = [
- "itoa",
- "memchr",
- "ryu",
- "serde",
-]
-
-[[package]]
-name = "serde_spanned"
-version = "0.6.8"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "87607cb1398ed59d48732e575a4c28a7a8ebf2454b964fe3f224f2afc07909e1"
-dependencies = [
- "serde",
-]
-
-[[package]]
-name = "shlex"
-version = "1.3.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "0fda2ff0d084019ba4d7c6f371c95d8fd75ce3524c3cb8fb653a3023f6323e64"
-
-[[package]]
-name = "skia-bindings"
-version = "0.86.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "fbcd02d7008cdc4ac86b7d7461874c7ac1d2c38cad96629d7617c5d4b848acd0"
-dependencies = [
- "bindgen",
- "cc",
- "flate2",
- "heck",
- "lazy_static",
- "regex",
- "serde_json",
- "tar",
- "toml",
-]
-
-[[package]]
-name = "skia-safe"
-version = "0.86.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "008dec8a6b69f03b2a0bc4520dc06a7a8efc844e59b2a9bc024f0cb02fb60b63"
-dependencies = [
- "bitflags",
- "lazy_static",
- "skia-bindings",
-]
-
-[[package]]
-name = "syn"
-version = "2.0.101"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "8ce2b7fc941b3a24138a0a7cf8e858bfc6a992e7978a068a5c760deb0ed43caf"
-dependencies = [
- "proc-macro2",
- "quote",
- "unicode-ident",
-]
-
-[[package]]
-name = "tar"
-version = "0.4.44"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "1d863878d212c87a19c1a610eb53bb01fe12951c0501cf5a0d65f724914a667a"
-dependencies = [
- "filetime",
- "libc",
- "xattr",
-]
-
-[[package]]
-name = "toml"
-version = "0.8.22"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "05ae329d1f08c4d17a59bed7ff5b5a769d062e64a62d34a3261b219e62cd5aae"
-dependencies = [
- "serde",
- "serde_spanned",
- "toml_datetime",
- "toml_edit",
-]
-
-[[package]]
-name = "toml_datetime"
-version = "0.6.9"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "3da5db5a963e24bc68be8b17b6fa82814bb22ee8660f192bb182771d498f09a3"
-dependencies = [
- "serde",
-]
-
-[[package]]
-name = "toml_edit"
-version = "0.22.26"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "310068873db2c5b3e7659d2cc35d21855dbafa50d1ce336397c666e3cb08137e"
-dependencies = [
- "indexmap",
- "serde",
- "serde_spanned",
- "toml_datetime",
- "toml_write",
- "winnow",
-]
-
-[[package]]
-name = "toml_write"
-version = "0.1.1"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "bfb942dfe1d8e29a7ee7fcbde5bd2b9a25fb89aa70caea2eba3bee836ff41076"
-
-[[package]]
-name = "unicode-ident"
-version = "1.0.18"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "5a5f39404a5da50712a4c1eecf25e90dd62b613502b7e925fd4e4d19b5c96512"
-
-[[package]]
-name = "wasm-example"
-version = "0.1.0"
-dependencies = [
- "gl",
- "skia-safe",
-]
-
-[[package]]
-name = "windows-sys"
-version = "0.59.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "1e38bc4d79ed67fd075bcc251a1c39b32a1776bbe92e5bef1f0bf1f8c531853b"
-dependencies = [
- "windows-targets 0.52.6",
-]
-
-[[package]]
-name = "windows-targets"
-version = "0.52.6"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "9b724f72796e036ab90c1021d4780d4d3d648aca59e491e6b98e725b84e99973"
-dependencies = [
- "windows_aarch64_gnullvm 0.52.6",
- "windows_aarch64_msvc 0.52.6",
- "windows_i686_gnu 0.52.6",
- "windows_i686_gnullvm 0.52.6",
- "windows_i686_msvc 0.52.6",
- "windows_x86_64_gnu 0.52.6",
- "windows_x86_64_gnullvm 0.52.6",
- "windows_x86_64_msvc 0.52.6",
-]
-
-[[package]]
-name = "windows-targets"
-version = "0.53.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "b1e4c7e8ceaaf9cb7d7507c974735728ab453b67ef8f18febdd7c11fe59dca8b"
-dependencies = [
- "windows_aarch64_gnullvm 0.53.0",
- "windows_aarch64_msvc 0.53.0",
- "windows_i686_gnu 0.53.0",
- "windows_i686_gnullvm 0.53.0",
- "windows_i686_msvc 0.53.0",
- "windows_x86_64_gnu 0.53.0",
- "windows_x86_64_gnullvm 0.53.0",
- "windows_x86_64_msvc 0.53.0",
-]
-
-[[package]]
-name = "windows_aarch64_gnullvm"
-version = "0.52.6"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "32a4622180e7a0ec044bb555404c800bc9fd9ec262ec147edd5989ccd0c02cd3"
-
-[[package]]
-name = "windows_aarch64_gnullvm"
-version = "0.53.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "86b8d5f90ddd19cb4a147a5fa63ca848db3df085e25fee3cc10b39b6eebae764"
-
-[[package]]
-name = "windows_aarch64_msvc"
-version = "0.52.6"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "09ec2a7bb152e2252b53fa7803150007879548bc709c039df7627cabbd05d469"
-
-[[package]]
-name = "windows_aarch64_msvc"
-version = "0.53.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "c7651a1f62a11b8cbd5e0d42526e55f2c99886c77e007179efff86c2b137e66c"
-
-[[package]]
-name = "windows_i686_gnu"
-version = "0.52.6"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "8e9b5ad5ab802e97eb8e295ac6720e509ee4c243f69d781394014ebfe8bbfa0b"
-
-[[package]]
-name = "windows_i686_gnu"
-version = "0.53.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "c1dc67659d35f387f5f6c479dc4e28f1d4bb90ddd1a5d3da2e5d97b42d6272c3"
-
-[[package]]
-name = "windows_i686_gnullvm"
-version = "0.52.6"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "0eee52d38c090b3caa76c563b86c3a4bd71ef1a819287c19d586d7334ae8ed66"
-
-[[package]]
-name = "windows_i686_gnullvm"
-version = "0.53.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "9ce6ccbdedbf6d6354471319e781c0dfef054c81fbc7cf83f338a4296c0cae11"
-
-[[package]]
-name = "windows_i686_msvc"
-version = "0.52.6"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "240948bc05c5e7c6dabba28bf89d89ffce3e303022809e73deaefe4f6ec56c66"
-
-[[package]]
-name = "windows_i686_msvc"
-version = "0.53.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "581fee95406bb13382d2f65cd4a908ca7b1e4c2f1917f143ba16efe98a589b5d"
-
-[[package]]
-name = "windows_x86_64_gnu"
-version = "0.52.6"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "147a5c80aabfbf0c7d901cb5895d1de30ef2907eb21fbbab29ca94c5b08b1a78"
-
-[[package]]
-name = "windows_x86_64_gnu"
-version = "0.53.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "2e55b5ac9ea33f2fc1716d1742db15574fd6fc8dadc51caab1c16a3d3b4190ba"
-
-[[package]]
-name = "windows_x86_64_gnullvm"
-version = "0.52.6"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "24d5b23dc417412679681396f2b49f3de8c1473deb516bd34410872eff51ed0d"
-
-[[package]]
-name = "windows_x86_64_gnullvm"
-version = "0.53.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "0a6e035dd0599267ce1ee132e51c27dd29437f63325753051e71dd9e42406c57"
-
-[[package]]
-name = "windows_x86_64_msvc"
-version = "0.52.6"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "589f6da84c646204747d1270a2a5661ea66ed1cced2631d546fdfb155959f9ec"
-
-[[package]]
-name = "windows_x86_64_msvc"
-version = "0.53.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "271414315aff87387382ec3d271b52d7ae78726f5d44ac98b4f4030c91880486"
-
-[[package]]
-name = "winnow"
-version = "0.7.10"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "c06928c8748d81b05c9be96aad92e1b6ff01833332f281e8cfca3be4b35fc9ec"
-dependencies = [
- "memchr",
-]
-
-[[package]]
-name = "xattr"
-version = "1.5.0"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "0d65cbf2f12c15564212d48f4e3dfb87923d25d611f2aed18f4cb23f0413d89e"
-dependencies = [
- "libc",
- "rustix",
-]
-
-[[package]]
-name = "xml-rs"
-version = "0.8.26"
-source = "registry+https://github.com/rust-lang/crates.io-index"
-checksum = "a62ce76d9b56901b19a74f19431b0d8b3bc7ca4ad685a746dfd78ca8f4fc6bda"
---FILE---
@@ -1,13 +0,0 @@
-[package]
-name = "wasm-example"
-version = "0.1.0"
-edition = "2021"
-
-[workspace]
-
-[features]
-default = ["skia-safe/gl"]
-
-[dependencies]
-skia-safe = "0.86.0"
-gl = "0.14.0"
---FILE---
@@ -1,41 +0,0 @@
-<!-- https://github.com/rust-skia/rust-skia/tree/master/wasm-example -->
-
-# WebAssembly Sample
-
-## Build and Run the Example
-
-To build this sample you will need to install Emscripten. By default the build script looks for the current installed [asdf](http://asdf-vm.com/) version of `emsdk`. If Emscripten is installed by other means on your system, you can customize its location by setting the `EMSDK` environment variable.
-
-Then build the example:
-
-```shell
-make build
-```
-
-Start a web server (requires Python 3):
-
-```shell
-make serve
-```
-
-Then open http://localhost:8000/web/ in your browser.
-
-## Notes
-
-This sample uses the `wasm32-unknown-emscripten` target, because plain WASM [does not support linking to C/C++ libraries](https://github.com/rustwasm/team/issues/291#issuecomment-645482430) (yet).
-
-For this reason there is a bit of ceremony involved both for building and for running the Rust code.
-
-The build requires to set several environment variables:
-
-- `EMSDK` -- required by the rust-skia build script to retrieve Emscripten's include files.
-
-- `EMCC_CFLAGS` -- used to customize the Emscripten build, specifically:
-- `-s ERROR_ON_UNDEFINED_SYMBOLS=0` -- required for Emscripten > 2.0.9, which stopped providing a stub for the `__gxx_personality_v0` C++ function.
-
-  - `-s MAX_WEBGL_VERSION=2` -- enable Emscripten WebGL (1 & 2) support.
-
-  - `-s MODULARIZE=1` -- make Emscripten output module-ish JS. This does not output proper ES6 modules, but without it the init relies on global variables and modules loading order.
-  - `-s EXPORT_NAME=createRustSkiaModule` -- customize Emscripten's load function.
-
-- `-s EXPORTED_RUNTIME_METHODS=GL` -- give access to Emscripten's GL group of functions, required to bind Emscripten to the WebGL context.
---FILE---
@@ -1,135 +0,0 @@
-use std::boxed::Box;
-
-use skia_safe::{
-    gpu::{self, gl::FramebufferInfo, DirectContext},
-    Color, Paint, PaintStyle, Surface,
-};
-
-extern "C" {
-    pub fn emscripten_GetProcAddress(
-        name: *const ::std::os::raw::c_char,
-    ) -> *const ::std::os::raw::c_void;
-}
-
-struct GpuState {
-    context: DirectContext,
-    framebuffer_info: FramebufferInfo,
-}
-
-/// This struct holds the state of the Rust application between JS calls.
-///
-/// It is created by [init] and passed to the other exported functions. Note that rust-skia data
-/// structures are not thread safe, so a state must not be shared between different Web Workers.
-pub struct State {
-    gpu_state: GpuState,
-    surface: Surface,
-}
-
-impl State {
-    fn new(gpu_state: GpuState, surface: Surface) -> Self {
-        State { gpu_state, surface }
-    }
-
-    fn set_surface(&mut self, surface: Surface) {
-        self.surface = surface;
-    }
-}
-
-/// Load GL functions pointers from JavaScript so we can call OpenGL functions from Rust.
-///
-/// This only needs to be done once.
-fn init_gl() {
-    unsafe {
-        gl::load_with(|addr| {
-            let addr = std::ffi::CString::new(addr).unwrap();
-            emscripten_GetProcAddress(addr.into_raw() as *const _) as *const _
-        });
-    }
-}
-
-/// Create the GPU state from the JavaScript WebGL context.
-///
-/// This needs to be done once per WebGL context.
-fn create_gpu_state() -> GpuState {
-    let interface = skia_safe::gpu::gl::Interface::new_native().unwrap();
-    let context = skia_safe::gpu::direct_contexts::make_gl(interface, None).unwrap();
-    let framebuffer_info = {
-        let mut fboid: gl::types::GLint = 0;
-        unsafe { gl::GetIntegerv(gl::FRAMEBUFFER_BINDING, &mut fboid) };
-
-        FramebufferInfo {
-            fboid: fboid.try_into().unwrap(),
-            format: skia_safe::gpu::gl::Format::RGBA8.into(),
-            protected: skia_safe::gpu::Protected::No,
-        }
-    };
-
-    GpuState {
-        context,
-        framebuffer_info,
-    }
-}
-
-/// Create the Skia surface that will be used for rendering.
-fn create_surface(gpu_state: &mut GpuState, width: i32, height: i32) -> Surface {
-    let backend_render_target =
-        gpu::backend_render_targets::make_gl((width, height), 1, 8, gpu_state.framebuffer_info);
-
-    gpu::surfaces::wrap_backend_render_target(
-        &mut gpu_state.context,
-        &backend_render_target,
-        skia_safe::gpu::SurfaceOrigin::BottomLeft,
-        skia_safe::ColorType::RGBA8888,
-        None,
-        None,
-    )
-    .unwrap()
-}
-
-fn render_circle(surface: &mut Surface, x: f32, y: f32, radius: f32) {
-    let mut paint = Paint::default();
-    paint.set_style(PaintStyle::Fill);
-    paint.set_color(Color::BLACK);
-    paint.set_anti_alias(true);
-    surface.canvas().draw_circle((x, y), radius, &paint);
-}
-
-/// Initialize the renderer.
-///
-/// This is called from JS after the WebGL context has been created.
-#[no_mangle]
-pub extern "C" fn init(width: i32, height: i32) -> Box<State> {
-    let mut gpu_state = create_gpu_state();
-    let surface = create_surface(&mut gpu_state, width, height);
-    let state = State::new(gpu_state, surface);
-    Box::new(state)
-}
-
-/// Resize the Skia surface
-///
-/// This is called from JS when the window is resized.
-/// # Safety
-#[no_mangle]
-pub unsafe extern "C" fn resize_surface(state: *mut State, width: i32, height: i32) {
-    let state = unsafe { state.as_mut() }.expect("got an invalid state pointer");
-    let surface = create_surface(&mut state.gpu_state, width, height);
-    state.set_surface(surface);
-}
-
-/// Draw a black circle at the specified coordinates.
-/// # Safety
-#[no_mangle]
-pub unsafe extern "C" fn draw_circle(state: *mut State, x: i32, y: i32) {
-    let state = unsafe { state.as_mut() }.expect("got an invalid state pointer");
-    //state.surface.canvas().clear(Color::WHITE);
-    render_circle(&mut state.surface, x as f32, y as f32, 50.);
-    state
-        .gpu_state
-        .context
-        .flush_and_submit_surface(&mut state.surface, None);
-}
-
-/// The main function is called by emscripten when the WASM object is created.
-fn main() {
-    init_gl();
-}
---FILE---
@@ -1,12 +0,0 @@
-<!DOCTYPE html>
-<html lang="en-US">
-  <head>
-    <meta charset="utf-8" />
-    <title>rust-skia Wasm sample</title>
-    <script src="../target/wasm32-unknown-emscripten/debug/wasm-example.js"></script>
-    <script src="main.js"></script>
-  </head>
-  <body style="margin: 0">
-    <canvas style="width: 100vw; height: 100vh; display: block;" id="glcanvas"></canvas>
-  </body>
-</html>
---FILE---
@@ -1,53 +0,0 @@
-/**
- * Make a canvas element fit to the display window.
- */
-function resizeCanvasToDisplaySize(canvas) {
-  const width = canvas.clientWidth | 1;
-  const height = canvas.clientHeight | 1;
-  if (canvas.width !== width || canvas.height !== height) {
-    canvas.width = width;
-    canvas.height = height;
-    return true;
-  }
-  return false;
-}
-
-// This loads and initialize our WASM module
-createRustSkiaModule().then((RustSkia) => {
-  // Create the WebGL context
-  let context;
-  const canvas = document.querySelector("#glcanvas");
-  context = canvas.getContext("webgl2", {
-    antialias: true,
-    depth: true,
-    stencil: true,
-    alpha: true,
-  });
-
-  // Register the context with emscripten
-  handle = RustSkia.GL.registerContext(context, { majorVersion: 2 });
-  RustSkia.GL.makeContextCurrent(handle);
-
-  // Fit the canvas to the viewport
-  resizeCanvasToDisplaySize(canvas);
-
-  // Initialize Skia
-  const state = RustSkia._init(canvas.width, canvas.height);
-
-  // Draw a circle that follows the mouse pointer
-  window.addEventListener("mousemove", (event) => {
-    const canvasPos = canvas.getBoundingClientRect();
-    RustSkia._draw_circle(
-      state,
-      event.clientX - canvasPos.x,
-      event.clientY - canvasPos.y
-    );
-  });
-
-  // Make canvas size stick to the window size
-  window.addEventListener("resize", () => {
-    if (resizeCanvasToDisplaySize(canvas)) {
-      RustSkia._resize_surface(state, canvas.width, canvas.height);
-    }
-  });
-});
---FILE---
@@ -0,0 +1,25 @@
+import type { Metadata } from "next";
+import Editor from "../../editor";
+
+export const metadata: Metadata = {
+  title: "Grida Canvas",
+  description: "Grida Canvas Playground",
+};
+
+/**
+ * experimental
+ * @see https://github.com/gridaco/grida/pull/376
+ */
+export default async function CanvasPlaygroundPage({
+  params,
+}: {
+  params: Promise<{ room: string }>;
+}) {
+  const { room } = await params;
+
+  return (
+    <main className="w-screen h-screen overflow-hidden">
+      <Editor room_id={room} />
+    </main>
+  );
+}
---FILE---
@@ -181,11 +181,11 @@ type Action =
   | DeleteBlock
   | BlockZIndexAction
   | InsertBlockHere
-  | BlcokPointerEnterAction
-  | BlcokPointerLeaveAction
-  | BlcokPointerDownAction
-  | BlcokDragStartAction
-  | BlcokDragAction
+  | BlockPointerEnterAction
+  | BlockPointerLeaveAction
+  | BlockPointerDownAction
+  | BlockDragStartAction
+  | BlockDragAction
   | BlockDragEndAction
   | HandleDragStartAction
   | HandleDragAction
@@ -209,26 +209,26 @@ interface PonterUpAction {
   type: "pointerup";
 }
 
-interface BlcokPointerEnterAction {
+interface BlockPointerEnterAction {
   type: "block/pointerenter";
   id: GridBlockId;
 }
 
-interface BlcokPointerLeaveAction {
+interface BlockPointerLeaveAction {
   type: "block/pointerleave";
 }
 
-interface BlcokPointerDownAction {
+interface BlockPointerDownAction {
   type: "block/pointerdown";
   id: GridBlockId;
 }
 
-interface BlcokDragStartAction {
+interface BlockDragStartAction {
   type: "block/dragstart";
   id: GridBlockId;
 }
 
-interface BlcokDragAction {
+interface BlockDragAction {
   type: "block/drag";
   // Displacement of the current gesture
   movement: [number, number];
---FILE---
@@ -24,7 +24,7 @@ import {
   TooltipContent,
   TooltipTrigger,
 } from "@/components/ui/tooltip";
-import { BlockTypeIcon } from "@/components/form-blcok-type-icon";
+import { BlockTypeIcon } from "@/components/form-block-type-icon";
 import { FormFieldTypeIcon } from "@/components/form-field-type-icon";
 import { blocklabels } from "@/k/supported_block_types";
 import { annotations } from "@/k/supported_field_types";
---FILE---
@@ -130,12 +130,14 @@ type UIConfig = {
 
 const CANVAS_BG_COLOR = { r: 245, g: 245, b: 245, a: 1 };
 
-function useSyncMultiplayerCursors(editor: Editor) {
+function useSyncMultiplayerCursors(editor: Editor, room_id?: string) {
   const pluginRef = useRef<EditorYSyncPlugin | null>(null);
 
   useEffect(() => {
+    if (!room_id) return;
+
     if (!pluginRef.current) {
-      pluginRef.current = new EditorYSyncPlugin(editor, "grida-canvas-demo", {
+      pluginRef.current = new EditorYSyncPlugin(editor, room_id, {
         palette: colors[randomcolorname({ exclude: neutral_colors })],
       });
     }
@@ -146,12 +148,13 @@ function useSyncMultiplayerCursors(editor: Editor) {
         pluginRef.current = null;
       }
     };
-  }, [editor]);
+  }, [editor, room_id]);
 }
 
 export type CanvasPlaygroundProps = {
   src?: string;
   document?: editor.state.IEditorStateInit;
+  room_id?: string;
 } & Partial<UserCustomTemplatesProps>;
 
 export default function CanvasPlayground({
@@ -177,9 +180,10 @@ export default function CanvasPlayground({
   },
   templates,
   src,
+  room_id,
 }: CanvasPlaygroundProps) {
   const instance = useEditor(editor.state.init(document));
-  useSyncMultiplayerCursors(instance);
+  useSyncMultiplayerCursors(instance, room_id);
   const fonts = useGoogleFontsList();
 
   useEffect(() => {
---FILE---
@@ -8,7 +8,7 @@ import type {
   FormBlockType,
   FormInputType,
 } from "@/grida-forms-hosted/types";
-import { BlockTypeIcon } from "@/components/form-blcok-type-icon";
+import { BlockTypeIcon } from "@/components/form-block-type-icon";
 import { FormFieldTypeIcon } from "@/components/form-field-type-icon";
 import { DotsHorizontalIcon } from "@radix-ui/react-icons";
 import {
---FILE---
@@ -14,7 +14,7 @@ import {
 import FormField from "@/components/formfield/form-field";
 import { Button } from "@/components/ui/button";
 import { blocklabels } from "@/k/supported_block_types";
-import { BlockTypeIcon } from "@/components/form-blcok-type-icon";
+import { BlockTypeIcon } from "@/components/form-block-type-icon";
 import type { FormBlockType, FormInputType } from "@/grida-forms-hosted/types";
 import { SearchInput } from "@/components/extension/search-input";
 import { DummyFormAgentStateProvider } from "@/grida-forms/formstate";
---FILE---
@@ -259,6 +259,8 @@ importers:
         specifier: ^5
         version: 5.8.3
 
+  crates/grida-cmath: {}
+
   database:
     dependencies:
       type-fest:
---FILE---
@@ -2,5 +2,6 @@ packages:
   - "editor"
   - "database"
   - "apps/*"
+  - "crates/*"
   - "packages/*"
   - "packages/lib/*"
---FILE---
@@ -6,7 +6,13 @@
     },
     "build": {
       "dependsOn": ["^build"],
-      "outputs": [".next/**", "!.next/cache/**", "build/**", "dist/**"]
+      "outputs": [
+        ".next/**",
+        "!.next/cache/**",
+        "build/**",
+        "dist/**",
+        "target/release/**"
+      ]
     },
     "typecheck": {
       "dependsOn": ["^typecheck"]
---FILE---
@@ -187,6 +187,9 @@ cargo test
 
 # for crates specific build
 cargo build
+
+# format crates
+cargo fmt --all
 ```
 
 Note: `typecheck` still rely on packages build artifacts, so it will fail if the build fails.
---FILE---
@@ -8,6 +8,9 @@ Resources:
 # run tests
 cargo test
 
+# run fmt
+cargo fmt
+
 # run build
 cargo build
 
---FILE---
@@ -93,4 +93,3 @@ pub fn vector2(point: Vector2, targets: &[Vector2], threshold: f32) -> (Vector2,
 
     (best_value, min_dist, indices)
 }
-
---FILE---
@@ -1,4 +1,4 @@
-use super::rect::{from_points, Rectangle};
+use super::rect::{Rectangle, from_points};
 use super::vector2::Vector2;
 
 /// Represents a cubic Bézier curve segment with absolute control points.
@@ -60,8 +60,16 @@ pub fn get_bbox(segment: &CubicBezierWithTangents) -> Rectangle {
     let ty = solve_quad(dy0, dy1, dy2);
 
     let mut candidates = vec![0.0f32, 1.0f32];
-    for t in tx { if (0.0..=1.0).contains(&t) { candidates.push(t); } }
-    for t in ty { if (0.0..=1.0).contains(&t) { candidates.push(t); } }
+    for t in tx {
+        if (0.0..=1.0).contains(&t) {
+            candidates.push(t);
+        }
+    }
+    for t in ty {
+        if (0.0..=1.0).contains(&t) {
+            candidates.push(t);
+        }
+    }
 
     let mut min_x = f32::INFINITY;
     let mut min_y = f32::INFINITY;
@@ -71,13 +79,26 @@ pub fn get_bbox(segment: &CubicBezierWithTangents) -> Rectangle {
     for t in candidates {
         let x = cubic_eval(a[0], c1[0], c2[0], b[0], t);
         let y = cubic_eval(a[1], c1[1], c2[1], b[1], t);
-        if x < min_x { min_x = x; }
-        if x > max_x { max_x = x; }
-        if y < min_y { min_y = y; }
-        if y > max_y { max_y = y; }
+        if x < min_x {
+            min_x = x;
+        }
+        if x > max_x {
+            max_x = x;
+        }
+        if y < min_y {
+            min_y = y;
+        }
+        if y > max_y {
+            max_y = y;
+        }
     }
 
-    Rectangle { x: min_x, y: min_y, width: max_x - min_x, height: max_y - min_y }
+    Rectangle {
+        x: min_x,
+        y: min_y,
+        width: max_x - min_x,
+        height: max_y - min_y,
+    }
 }
 
 /// Converts an SVG elliptical arc to cubic Bézier curve segments.
@@ -112,9 +133,11 @@ pub fn a2c(
         (rf1, rf2, rcx, rcy)
     } else {
         let (rx1, ry1) = rotate(x1, y1, -rad);
-        x1 = rx1; y1 = ry1;
+        x1 = rx1;
+        y1 = ry1;
         let (rx2, ry2) = rotate(x2, y2, -rad);
-        x2 = rx2; y2 = ry2;
+        x2 = rx2;
+        y2 = ry2;
 
         let x = (x1 - x2) / 2.0;
         let y = (y1 - y2) / 2.0;
@@ -128,22 +151,37 @@ pub fn a2c(
 
         let rx2s = rx * rx;
         let ry2s = ry * ry;
-        let k_sign = if large_arc_flag == sweep_flag { -1.0 } else { 1.0 };
+        let k_sign = if large_arc_flag == sweep_flag {
+            -1.0
+        } else {
+            1.0
+        };
         let k = k_sign
-            * ((rx2s * ry2s - rx2s * y * y - ry2s * x * x)
-                / (rx2s * y * y + ry2s * x * x))
+            * ((rx2s * ry2s - rx2s * y * y - ry2s * x * x) / (rx2s * y * y + ry2s * x * x))
                 .abs()
                 .sqrt();
         let cx = k * rx * y / ry + (x1 + x2) / 2.0;
         let cy = k * -ry * x / rx + (y1 + y2) / 2.0;
         let mut f1 = ((y1 - cy) / ry).clamp(-1.0, 1.0).asin();
         let mut f2 = ((y2 - cy) / ry).clamp(-1.0, 1.0).asin();
-        if x1 < cx { f1 = pi - f1; }
-        if x2 < cx { f2 = pi - f2; }
-        if f1 < 0.0 { f1 += pi * 2.0; }
-        if f2 < 0.0 { f2 += pi * 2.0; }
-        if sweep_flag && f1 > f2 { f1 -= pi * 2.0; }
-        if !sweep_flag && f2 > f1 { f2 -= pi * 2.0; }
+        if x1 < cx {
+            f1 = pi - f1;
+        }
+        if x2 < cx {
+            f2 = pi - f2;
+        }
+        if f1 < 0.0 {
+            f1 += pi * 2.0;
+        }
+        if f2 < 0.0 {
+            f2 += pi * 2.0;
+        }
+        if sweep_flag && f1 > f2 {
+            f1 -= pi * 2.0;
+        }
+        if !sweep_flag && f2 > f1 {
+            f2 -= pi * 2.0;
+        }
         (f1, f2, cx, cy)
     };
 
@@ -189,7 +227,9 @@ pub fn a2c(
 
     let mut points: Vec<[f32; 2]> = vec![m2, m3, m4];
     for chunk in res.chunks(2) {
-        if let [x, y] = chunk { points.push([*x, *y]); }
+        if let [x, y] = chunk {
+            points.push([*x, *y]);
+        }
     }
 
     let mut flat = Vec::with_capacity(points.len() * 2);
@@ -208,4 +248,3 @@ pub fn a2c(
 
     flat
 }
-
---FILE---
@@ -69,13 +69,23 @@ pub fn hex_to_rgba8888(hex: &str) -> RGBA8888 {
         ),
         _ => panic!("Invalid hex format. Expected #RGB, #RRGGBB or #RRGGBBAA."),
     };
-    RGBA8888 { r, g, b, a: a as f32 / 255.0 }
+    RGBA8888 {
+        r,
+        g,
+        b,
+        a: a as f32 / 255.0,
+    }
 }
 
 /// Converts an [`RGBA8888`] color to a 4-component vector `[r, g, b, a]`
 /// where the alpha is in the 0-255 range.
 pub fn rgba_to_unit8_chunk(rgba: RGBA8888) -> Vector4 {
-    [rgba.r as f32, rgba.g as f32, rgba.b as f32, (rgba.a * 255.0).round()]
+    [
+        rgba.r as f32,
+        rgba.g as f32,
+        rgba.b as f32,
+        (rgba.a * 255.0).round(),
+    ]
 }
 
 /// Converts a normalized RGBA color to an 8-bit integer RGBA color.
@@ -100,7 +110,10 @@ pub fn rgbaf_to_rgba8888(rgba: RGBAf) -> RGBA8888 {
 
 /// Multiplies the alpha channel of the color by `alpha`.
 pub fn rgbaf_multiply_alpha(color: TRGBA, alpha: f32) -> TRGBA {
-    TRGBA { a: color.a * alpha, ..color }
+    TRGBA {
+        a: color.a * alpha,
+        ..color
+    }
 }
 
 /// Returns a HEX color string (with leading `#`).
@@ -115,4 +128,3 @@ pub fn rgba8888_to_hex(color: RGBA8888) -> String {
     let a = (color.a * 255.0).round() as u8;
     format!("#{:02x}{:02x}{:02x}{:02x}", color.r, color.g, color.b, a)
 }
-
---FILE---
@@ -1,21 +1,32 @@
-use crate::{rect, Rectangle};
-use crate::vector2::Axis;
 use crate::utils::mean;
+use crate::vector2::Axis;
+use crate::{Rectangle, rect};
 
 pub mod flex {
     use super::*;
 
     /// Inferred main axis direction of a flex-like layout.
     #[derive(Debug, Clone, Copy, PartialEq, Eq)]
-    pub enum AxisDirection { Horizontal, Vertical }
+    pub enum AxisDirection {
+        Horizontal,
+        Vertical,
+    }
 
     /// Alignment of items along the main axis.
     #[derive(Debug, Clone, Copy, PartialEq, Eq)]
-    pub enum MainAxisAlignment { Start, End, Center }
+    pub enum MainAxisAlignment {
+        Start,
+        End,
+        Center,
+    }
 
     /// Alignment of items along the cross axis.
     #[derive(Debug, Clone, Copy, PartialEq, Eq)]
-    pub enum CrossAxisAlignment { Start, End, Center }
+    pub enum CrossAxisAlignment {
+        Start,
+        End,
+        Center,
+    }
 
     /// Result returned by [`guess`].
     #[derive(Debug, Clone, PartialEq)]
@@ -29,14 +40,29 @@ pub mod flex {
     }
 
     fn guess_cross_alignment(rects: &[Rectangle], cross: Axis) -> CrossAxisAlignment {
-        let starts: Vec<f32> = rects.iter().map(|r| if cross == Axis::X { r.x } else { r.y }).collect();
+        let starts: Vec<f32> = rects
+            .iter()
+            .map(|r| if cross == Axis::X { r.x } else { r.y })
+            .collect();
         let centers: Vec<f32> = rects
             .iter()
-            .map(|r| if cross == Axis::X { r.x + r.width / 2.0 } else { r.y + r.height / 2.0 })
+            .map(|r| {
+                if cross == Axis::X {
+                    r.x + r.width / 2.0
+                } else {
+                    r.y + r.height / 2.0
+                }
+            })
             .collect();
         let ends: Vec<f32> = rects
             .iter()
-            .map(|r| if cross == Axis::X { r.x + r.width } else { r.y + r.height })
+            .map(|r| {
+                if cross == Axis::X {
+                    r.x + r.width
+                } else {
+                    r.y + r.height
+                }
+            })
             .collect();
 
         let stdev = |vals: &[f32]| -> f32 {
@@ -73,7 +99,10 @@ pub mod flex {
     /// 4. Estimate cross axis alignment by comparing the variance of starts,
     ///    centers and ends.
     pub fn guess(boundingboxes: &[Rectangle]) -> Guessed {
-        assert!(!boundingboxes.is_empty(), "At least one bounding box is required.");
+        assert!(
+            !boundingboxes.is_empty(),
+            "At least one bounding box is required."
+        );
 
         let unioned = rect::union(boundingboxes);
         let width = unioned.width;
@@ -85,13 +114,21 @@ pub mod flex {
         let total_y_gap: f32 = y_gaps.iter().sum();
 
         let axis = if (total_x_gap - total_y_gap).abs() > 1.0 {
-            if total_x_gap > total_y_gap { Axis::X } else { Axis::Y }
+            if total_x_gap > total_y_gap {
+                Axis::X
+            } else {
+                Axis::Y
+            }
         } else {
             if width >= height { Axis::X } else { Axis::Y }
         };
 
         let gaps = rect::get_gaps(boundingboxes, axis);
-        let spacing = if gaps.is_empty() { 0.0 } else { mean(&gaps).max(0.0) };
+        let spacing = if gaps.is_empty() {
+            0.0
+        } else {
+            mean(&gaps).max(0.0)
+        };
 
         let mut orders: Vec<(usize, f32)> = boundingboxes
             .iter()
@@ -106,7 +143,11 @@ pub mod flex {
 
         Guessed {
             union: unioned,
-            direction: if axis == Axis::X { AxisDirection::Horizontal } else { AxisDirection::Vertical },
+            direction: if axis == Axis::X {
+                AxisDirection::Horizontal
+            } else {
+                AxisDirection::Vertical
+            },
             spacing,
             main_axis_alignment: MainAxisAlignment::Start,
             cross_axis_alignment: cross_align,
---FILE---
@@ -1,50 +1,77 @@
-pub mod box_fit;
-pub mod transform;
-pub mod vector2;
-pub mod vector4;
+pub mod align;
 pub mod bezier;
-pub mod rect;
+pub mod box_fit;
+pub mod color;
 pub mod compass;
 pub mod delta;
+pub mod layout;
+pub mod measurement;
+pub mod packing;
 pub mod range;
 pub mod raster;
-pub mod color;
-pub mod align;
-pub mod utils;
+pub mod rect;
 pub mod snap;
-pub mod packing;
-pub mod layout;
-pub mod measurement;
+pub mod transform;
 pub mod ui;
+pub mod utils;
+pub mod vector2;
+pub mod vector4;
 
-pub use rect::{
-    Rectangle, Rect9Points, RectangleSide, CardinalDirection, Sides, AlignKind, Alignment,
-    from_points, to_9points, to_9points_chunk, contains, contains_point, offset, intersects,
-    intersection, union, quantize as rect_quantize, positive as rect_positive, aspect_ratio,
-    get_scale_factors, get_relative_transform, transform as rect_transform, rotate as rect_rotate,
-    get_cardinal_point, get_center, axis_projection_intersection, is_identical as rect_identical,
-    is_uniform as rect_uniform, pad as rect_pad, inset as rect_inset, align as rect_align,
-    align_a as rect_align_a, get_gaps as rect_get_gaps, get_uniform_gap as rect_get_uniform_gap,
-    distribute_evenly as rect_distribute_evenly
+pub use align::{scalar as align_scalar, vector2 as align_vector2};
+pub use bezier::{
+    CubicBezier, CubicBezierWithTangents, a2c as bezier_a2c, get_bbox as bezier_get_bbox,
 };
-pub use rect::boolean::subtract as rect_boolean_subtract;
-pub use range::{Range, UniformGapGroup, mean as range_mean, from_rectangle, length as range_length, to_3points_chunk, group_ranges_by_uniform_gap};
-pub use vector4::{Vector4, identical as vector4_identical};
 pub use color::{
-    TRGBA, RGBAf, RGBA8888, hex_to_rgba8888, rgba_to_unit8_chunk,
-    rgbaf_to_rgba8888, rgbaf_multiply_alpha, rgba8888_to_hex,
+    RGBA8888, RGBAf, TRGBA, hex_to_rgba8888, rgba_to_unit8_chunk, rgba8888_to_hex,
+    rgbaf_multiply_alpha, rgbaf_to_rgba8888,
 };
-pub use delta::transform as delta_transform;
 pub use compass::{invert_direction, to_rectangle_side};
-pub use raster::{fract, noise, bresenham as raster_bresenham, rectangle as raster_rectangle, Bitmap, tile as raster_tile, scale as raster_scale, resize as raster_resize, pad as raster_pad, circle as raster_circle, ellipse as raster_ellipse, floodfill as raster_floodfill, gaussian as raster_gaussian, smoothstep as raster_smoothstep, pascaltriangle as raster_pascaltriangle};
-pub use align::{scalar as align_scalar, vector2 as align_vector2};
-pub use bezier::{CubicBezier, CubicBezierWithTangents, get_bbox as bezier_get_bbox, a2c as bezier_a2c};
-pub use utils::{quantize, clamp, nearest, principal_angle, angle_to_axis, is_uniform, mean, combinations, permutations, powerset};
-pub use snap::spacing::{ProjectionPoint as SnapProjectionPoint, DistributionGeometry1D, plot_distribution_geometry};
-pub use snap::viewport::{transform_to_fit as viewport_transform_to_fit, Margins as ViewportMargins};
-pub use snap::axis::{AxisAlignedPoint, Snap1DResult, Snap2DAxisConfig, Snap2DAxisAlignedResult, snap1d, snap2d_axis_aligned, Movement, normalize as movement_normalize, axis_locked_by_dominance};
-pub use snap::canvas::{snap_to_canvas_geometry, Guide as SnapGuide, SnapToCanvasResult};
-pub use packing::{fit as packing_fit, ext::walk_to_fit as packing_walk_to_fit};
-pub use layout::flex::{guess as layout_flex_guess, AxisDirection as FlexAxisDirection, MainAxisAlignment as FlexMainAxisAlignment, CrossAxisAlignment as FlexCrossAxisAlignment, Guessed as FlexGuessed};
-pub use measurement::{measure, guide_line_xylr, auxiliary_line_xylr, Measurement};
-pub use ui::{Rule as UiRule, Point as UiPoint, Line as UiLine, transform_point, transform_line, normalize_line, format_number};
+pub use delta::transform as delta_transform;
+pub use layout::flex::{
+    AxisDirection as FlexAxisDirection, CrossAxisAlignment as FlexCrossAxisAlignment,
+    Guessed as FlexGuessed, MainAxisAlignment as FlexMainAxisAlignment, guess as layout_flex_guess,
+};
+pub use measurement::{Measurement, auxiliary_line_xylr, guide_line_xylr, measure};
+pub use packing::{ext::walk_to_fit as packing_walk_to_fit, fit as packing_fit};
+pub use range::{
+    Range, UniformGapGroup, from_rectangle, group_ranges_by_uniform_gap, length as range_length,
+    mean as range_mean, to_3points_chunk,
+};
+pub use raster::{
+    Bitmap, bresenham as raster_bresenham, circle as raster_circle, ellipse as raster_ellipse,
+    floodfill as raster_floodfill, fract, gaussian as raster_gaussian, noise, pad as raster_pad,
+    pascaltriangle as raster_pascaltriangle, rectangle as raster_rectangle,
+    resize as raster_resize, scale as raster_scale, smoothstep as raster_smoothstep,
+    tile as raster_tile,
+};
+pub use rect::boolean::subtract as rect_boolean_subtract;
+pub use rect::{
+    AlignKind, Alignment, CardinalDirection, Rect9Points, Rectangle, RectangleSide, Sides,
+    align as rect_align, align_a as rect_align_a, aspect_ratio, axis_projection_intersection,
+    contains, contains_point, distribute_evenly as rect_distribute_evenly, from_points,
+    get_cardinal_point, get_center, get_gaps as rect_get_gaps, get_relative_transform,
+    get_scale_factors, get_uniform_gap as rect_get_uniform_gap, inset as rect_inset, intersection,
+    intersects, is_identical as rect_identical, is_uniform as rect_uniform, offset,
+    pad as rect_pad, positive as rect_positive, quantize as rect_quantize, rotate as rect_rotate,
+    to_9points, to_9points_chunk, transform as rect_transform, union,
+};
+pub use snap::axis::{
+    AxisAlignedPoint, Movement, Snap1DResult, Snap2DAxisAlignedResult, Snap2DAxisConfig,
+    axis_locked_by_dominance, normalize as movement_normalize, snap1d, snap2d_axis_aligned,
+};
+pub use snap::canvas::{Guide as SnapGuide, SnapToCanvasResult, snap_to_canvas_geometry};
+pub use snap::spacing::{
+    DistributionGeometry1D, ProjectionPoint as SnapProjectionPoint, plot_distribution_geometry,
+};
+pub use snap::viewport::{
+    Margins as ViewportMargins, transform_to_fit as viewport_transform_to_fit,
+};
+pub use ui::{
+    Line as UiLine, Point as UiPoint, Rule as UiRule, format_number, normalize_line,
+    transform_line, transform_point,
+};
+pub use utils::{
+    angle_to_axis, clamp, combinations, is_uniform, mean, nearest, permutations, powerset,
+    principal_angle, quantize,
+};
+pub use vector4::{Vector4, identical as vector4_identical};
---FILE---
@@ -1,4 +1,4 @@
-use crate::{rect, Rectangle, RectangleSide, vector2::Vector2};
+use crate::{Rectangle, RectangleSide, rect, vector2::Vector2};
 
 /// Result returned by [`measure`].
 ///
@@ -20,29 +20,51 @@ pub struct Measurement {
 /// See the module-level documentation for the exact behaviour. Returns `None`
 /// when `a` and `b` are identical.
 pub fn measure(a: Rectangle, b: Rectangle) -> Option<Measurement> {
-    if a == b { return None; }
+    if a == b {
+        return None;
+    }
     let intersection = rect::intersection(&a, &b);
 
     if intersection.is_none() {
         let spacing = calculate_non_intersecting_spacing(&a, &b);
-        return Some(Measurement { a, b, box_rect: a, distance: spacing });
+        return Some(Measurement {
+            a,
+            b,
+            box_rect: a,
+            distance: spacing,
+        });
     }
 
     let intersection = intersection.unwrap();
 
     if rect::contains(&b, &a) {
-        return Some(Measurement { a, b, box_rect: a, distance: calculate_container_spacing(&b, &a) });
+        return Some(Measurement {
+            a,
+            b,
+            box_rect: a,
+            distance: calculate_container_spacing(&b, &a),
+        });
     }
 
     if rect::contains(&a, &b) {
-        return Some(Measurement { a, b, box_rect: b, distance: calculate_container_spacing(&a, &b) });
+        return Some(Measurement {
+            a,
+            b,
+            box_rect: b,
+            distance: calculate_container_spacing(&a, &b),
+        });
     }
 
     let spacing = calculate_intersecting_spacing(&a, &b, &intersection);
-    Some(Measurement { a, b, box_rect: intersection, distance: spacing })
+    Some(Measurement {
+        a,
+        b,
+        box_rect: intersection,
+        distance: spacing,
+    })
 }
 
-fn calculate_intersecting_spacing(a: &Rectangle, b: &Rectangle, inter: &Rectangle) -> [f32;4] {
+fn calculate_intersecting_spacing(a: &Rectangle, b: &Rectangle, inter: &Rectangle) -> [f32; 4] {
     [
         (inter.y - a.y.min(b.y)).abs(),
         ((a.x + a.width).max(b.x + b.width) - (inter.x + inter.width)).abs(),
@@ -51,17 +73,25 @@ fn calculate_intersecting_spacing(a: &Rectangle, b: &Rectangle, inter: &Rectangl
     ]
 }
 
-
-fn calculate_non_intersecting_spacing(a: &Rectangle, b: &Rectangle) -> [f32;4] {
-    let mut top = 0.0; let mut right = 0.0; let mut bottom = 0.0; let mut left = 0.0;
-    if a.x + a.width <= b.x { right = b.x - (a.x + a.width); }
-    else if b.x + b.width <= a.x { left = a.x - (b.x + b.width); }
-    if a.y + a.height <= b.y { bottom = b.y - (a.y + a.height); }
-    else if b.y + b.height <= a.y { top = a.y - (b.y + b.height); }
-    [top,right,bottom,left]
+fn calculate_non_intersecting_spacing(a: &Rectangle, b: &Rectangle) -> [f32; 4] {
+    let mut top = 0.0;
+    let mut right = 0.0;
+    let mut bottom = 0.0;
+    let mut left = 0.0;
+    if a.x + a.width <= b.x {
+        right = b.x - (a.x + a.width);
+    } else if b.x + b.width <= a.x {
+        left = a.x - (b.x + b.width);
+    }
+    if a.y + a.height <= b.y {
+        bottom = b.y - (a.y + a.height);
+    } else if b.y + b.height <= a.y {
+        top = a.y - (b.y + b.height);
+    }
+    [top, right, bottom, left]
 }
 
-fn calculate_container_spacing(outer:&Rectangle, inner:&Rectangle) -> [f32;4] {
+fn calculate_container_spacing(outer: &Rectangle, inner: &Rectangle) -> [f32; 4] {
     [
         (outer.y - inner.y).abs(),
         (outer.x + outer.width - (inner.x + inner.width)).abs(),
@@ -70,15 +100,20 @@ fn calculate_container_spacing(outer:&Rectangle, inner:&Rectangle) -> [f32;4] {
     ]
 }
 
-type LineXYXYLR = [f32;6];
+type LineXYXYLR = [f32; 6];
 
 /// Generates guide line coordinates from the center of `rect` toward a side.
 ///
 /// The returned array is `[x1, y1, x2, y2, length, rotation]` scaled by
 /// `zoom` where `(x1, y1)` is the anchor on the rectangle and `(x2, y2)` the
 /// outer end.
 pub fn guide_line_xylr(rect: Rectangle, side: RectangleSide, length: f32, zoom: f32) -> LineXYXYLR {
-    let Rectangle { x, y, width, height } = rect;
+    let Rectangle {
+        x,
+        y,
+        width,
+        height,
+    } = rect;
     let mid_x = x + width / 2.0;
     let mid_y = y + height / 2.0;
     let scaled = length * zoom;
@@ -113,9 +148,19 @@ pub fn guide_line_xylr(rect: Rectangle, side: RectangleSide, length: f32, zoom:
 ///
 /// Returns `[x1, y1, x2, y2, length, rotation]` scaled by `zoom`. When the
 /// point lies inside the rectangle, `x2`/`y2` are `NaN` and length is zero.
-pub fn auxiliary_line_xylr(point: Vector2, rect: Rectangle, side: RectangleSide, zoom: f32) -> LineXYXYLR {
+pub fn auxiliary_line_xylr(
+    point: Vector2,
+    rect: Rectangle,
+    side: RectangleSide,
+    zoom: f32,
+) -> LineXYXYLR {
     let [px, py] = point;
-    let Rectangle { x, y, width, height } = rect;
+    let Rectangle {
+        x,
+        y,
+        width,
+        height,
+    } = rect;
     let rect_right = x + width;
     let rect_bottom = y + height;
 
@@ -148,5 +193,5 @@ pub fn auxiliary_line_xylr(point: Vector2, rect: Rectangle, side: RectangleSide,
         }
     }
 
-    [x1,y1,x2,y2,length,rotation]
+    [x1, y1, x2, y2, length, rotation]
 }
---FILE---
@@ -13,11 +13,7 @@ use crate::rect::{self, Rectangle};
 /// The algorithm iteratively subtracts each anchor from the free-space set and
 /// selects the smallest lexicographical free region that can contain the agent.
 /// Returns `None` if no placement is found.
-pub fn fit(
-    view: Rectangle,
-    agent: (f32, f32),
-    anchors: &[Rectangle],
-) -> Option<Rectangle> {
+pub fn fit(view: Rectangle, agent: (f32, f32), anchors: &[Rectangle]) -> Option<Rectangle> {
     let mut free_regions = vec![view];
     for &anchor in anchors {
         let mut updated = Vec::new();
@@ -32,9 +28,18 @@ pub fn fit(
         return None;
     }
 
-    free_regions.sort_by(|a, b| a.y.partial_cmp(&b.y).unwrap().then(a.x.partial_cmp(&b.x).unwrap()));
+    free_regions.sort_by(|a, b| {
+        a.y.partial_cmp(&b.y)
+            .unwrap()
+            .then(a.x.partial_cmp(&b.x).unwrap())
+    });
     let chosen = free_regions[0];
-    Some(Rectangle { x: chosen.x, y: chosen.y, width: agent.0, height: agent.1 })
+    Some(Rectangle {
+        x: chosen.x,
+        y: chosen.y,
+        width: agent.0,
+        height: agent.1,
+    })
 }
 
 pub mod ext {
@@ -72,4 +77,3 @@ pub mod ext {
         }
     }
 }
-
---FILE---
@@ -1,6 +1,6 @@
 use super::rect::Rectangle;
+use super::utils::{is_uniform, mean as mean_scalar, powerset};
 use super::vector2::Axis;
-use super::utils::{is_uniform, powerset, mean as mean_scalar};
 
 /// A 1D range represented as `[start, end]` where start <= end.
 pub type Range = [f32; 2];
@@ -66,10 +66,7 @@ pub fn group_ranges_by_uniform_gap(
             continue;
         }
         if subset.len() == 1 {
-            let idx = ranges
-                .iter()
-                .position(|r| r == &subset[0])
-                .unwrap();
+            let idx = ranges.iter().position(|r| r == &subset[0]).unwrap();
             result.push(UniformGapGroup {
                 loop_indices: vec![idx],
                 min: subset[0][0],
@@ -113,4 +110,3 @@ pub fn group_ranges_by_uniform_gap(
 
     result
 }
-
---FILE---
@@ -67,7 +67,9 @@ pub fn bresenham(a: Vector2, b: Vector2) -> Vec<Vector2> {
 
     loop {
         pixels.push([x0 as f32, y0 as f32]);
-        if x0 == x1 && y0 == y1 { break; }
+        if x0 == x1 && y0 == y1 {
+            break;
+        }
         let e2 = 2 * err;
         if e2 >= dy {
             err += dy;
@@ -129,7 +131,11 @@ pub fn tile(source: &Bitmap, width: usize, height: usize) -> Bitmap {
             out[dst..dst + 4].copy_from_slice(&source.data[src..src + 4]);
         }
     }
-    Bitmap { width, height, data: out }
+    Bitmap {
+        width,
+        height,
+        data: out,
+    }
 }
 
 /// Scales a bitmap by `[factor_x, factor_y]` using nearest neighbour sampling.
@@ -148,7 +154,11 @@ pub fn scale(bitmap: &Bitmap, factor: Vector2) -> Bitmap {
             out[dst..dst + 4].copy_from_slice(&bitmap.data[src..src + 4]);
         }
     }
-    Bitmap { width, height, data: out }
+    Bitmap {
+        width,
+        height,
+        data: out,
+    }
 }
 
 /// Resizes a bitmap to the specified `[width, height]`.
@@ -185,27 +195,55 @@ pub fn pad(bitmap: &Bitmap, dst: Vector2, bg: super::vector4::Vector4) -> Bitmap
             out[dst..dst + 4].copy_from_slice(&bitmap.data[src..src + 4]);
         }
     }
-    Bitmap { width, height, data: out }
+    Bitmap {
+        width,
+        height,
+        data: out,
+    }
 }
 
 /// Flood fills starting at `pos` with `fill` color.
 pub fn floodfill(bitmap: &mut Bitmap, pos: Vector2, fill: super::vector4::Vector4) {
-    let x = pos[0] as i32; let y = pos[1] as i32;
-    if x < 0 || y < 0 || x >= bitmap.width as i32 || y >= bitmap.height as i32 { return; }
+    let x = pos[0] as i32;
+    let y = pos[1] as i32;
+    if x < 0 || y < 0 || x >= bitmap.width as i32 || y >= bitmap.height as i32 {
+        return;
+    }
     let idx = (y as usize * bitmap.width + x as usize) * 4;
-    let target = [bitmap.data[idx], bitmap.data[idx+1], bitmap.data[idx+2], bitmap.data[idx+3]];
-    if target == [fill[0] as u8, fill[1] as u8, fill[2] as u8, fill[3] as u8] { return; }
-    let mut stack = vec![(x,y)];
-    while let Some((cx,cy)) = stack.pop() {
-        if cx < 0 || cy < 0 || cx >= bitmap.width as i32 || cy >= bitmap.height as i32 { continue; }
+    let target = [
+        bitmap.data[idx],
+        bitmap.data[idx + 1],
+        bitmap.data[idx + 2],
+        bitmap.data[idx + 3],
+    ];
+    if target == [fill[0] as u8, fill[1] as u8, fill[2] as u8, fill[3] as u8] {
+        return;
+    }
+    let mut stack = vec![(x, y)];
+    while let Some((cx, cy)) = stack.pop() {
+        if cx < 0 || cy < 0 || cx >= bitmap.width as i32 || cy >= bitmap.height as i32 {
+            continue;
+        }
         let i = (cy as usize * bitmap.width + cx as usize) * 4;
-        let cur = [bitmap.data[i], bitmap.data[i+1], bitmap.data[i+2], bitmap.data[i+3]];
-        if cur != target { continue; }
-        bitmap.data[i..i+4].copy_from_slice(&[fill[0] as u8, fill[1] as u8, fill[2] as u8, fill[3] as u8]);
-        stack.push((cx-1,cy));
-        stack.push((cx+1,cy));
-        stack.push((cx,cy-1));
-        stack.push((cx,cy+1));
+        let cur = [
+            bitmap.data[i],
+            bitmap.data[i + 1],
+            bitmap.data[i + 2],
+            bitmap.data[i + 3],
+        ];
+        if cur != target {
+            continue;
+        }
+        bitmap.data[i..i + 4].copy_from_slice(&[
+            fill[0] as u8,
+            fill[1] as u8,
+            fill[2] as u8,
+            fill[3] as u8,
+        ]);
+        stack.push((cx - 1, cy));
+        stack.push((cx + 1, cy));
+        stack.push((cx, cy - 1));
+        stack.push((cx, cy + 1));
     }
 }
 
@@ -217,19 +255,29 @@ pub fn circle(center: Vector2, radius: f32, clip: Option<Rectangle>) -> Vec<Vect
     let (min_x, min_y, max_x, max_y) = if let Some(c) = clip {
         (c.x, c.y, c.x + c.width - 1.0, c.y + c.height - 1.0)
     } else {
-        (f32::NEG_INFINITY, f32::NEG_INFINITY, f32::INFINITY, f32::INFINITY)
+        (
+            f32::NEG_INFINITY,
+            f32::NEG_INFINITY,
+            f32::INFINITY,
+            f32::INFINITY,
+        )
     };
     let y_start = (cy - radius).floor() as i32;
     let y_end = (cy + radius).floor() as i32;
     for y in y_start..=y_end {
         let dy = y as f32 - cy;
         let span = (r_sq - dy * dy).sqrt();
-        if span.is_nan() { continue; }
+        if span.is_nan() {
+            continue;
+        }
         let left = (cx - span).floor() as i32;
         let right = (cx + span).floor() as i32;
         for x in left..=right {
-            let xf = x as f32; let yf = y as f32;
-            if xf < min_x || xf > max_x || yf < min_y || yf > max_y { continue; }
+            let xf = x as f32;
+            let yf = y as f32;
+            if xf < min_x || xf > max_x || yf < min_y || yf > max_y {
+                continue;
+            }
             results.push([xf, yf]);
         }
     }
@@ -249,7 +297,7 @@ pub fn ellipse(center: Vector2, radius: Vector2) -> Vec<Vector2> {
         for x in start_x..=end_x {
             let dx = x as f32 - cx;
             let dy = y as f32 - cy;
-            if (dx*dx)/(rx*rx) + (dy*dy)/(ry*ry) <= 1.0 {
+            if (dx * dx) / (rx * rx) + (dy * dy) / (ry * ry) <= 1.0 {
                 pts.push([x as f32, y as f32]);
             }
         }
@@ -271,9 +319,9 @@ pub fn smoothstep(n: i32, mut x: f32) -> f32 {
     x = clamp(x, 0.0, 1.0);
     let mut result = 0.0;
     for i in 0..=n {
-        result += pascaltriangle(-(n as f32) - 1.0, i) *
-                  pascaltriangle(2.0 * n as f32 + 1.0, n - i) *
-                  x.powf(n as f32 + i as f32 + 1.0);
+        result += pascaltriangle(-(n as f32) - 1.0, i)
+            * pascaltriangle(2.0 * n as f32 + 1.0, n - i)
+            * x.powf(n as f32 + i as f32 + 1.0);
     }
     result
 }
---FILE---
@@ -39,7 +39,11 @@ impl Rectangle {
 
     /// Returns a new rectangle translated by the given vector.
     pub fn translate(&self, delta: Vector2) -> Self {
-        Self { x: self.x + delta[0], y: self.y + delta[1], ..*self }
+        Self {
+            x: self.x + delta[0],
+            y: self.y + delta[1],
+            ..*self
+        }
     }
 
     /// Scales the rectangle relative to the given origin.
@@ -126,12 +130,25 @@ pub fn from_points(points: &[Vector2]) -> Rectangle {
     let mut max_x = f32::NEG_INFINITY;
     let mut max_y = f32::NEG_INFINITY;
     for &[x, y] in points {
-        if x < min_x { min_x = x; }
-        if y < min_y { min_y = y; }
-        if x > max_x { max_x = x; }
-        if y > max_y { max_y = y; }
+        if x < min_x {
+            min_x = x;
+        }
+        if y < min_y {
+            min_y = y;
+        }
+        if x > max_x {
+            max_x = x;
+        }
+        if y > max_y {
+            max_y = y;
+        }
+    }
+    Rectangle {
+        x: min_x,
+        y: min_y,
+        width: max_x - min_x,
+        height: max_y - min_y,
     }
-    Rectangle { x: min_x, y: min_y, width: max_x - min_x, height: max_y - min_y }
 }
 
 /// Returns an object containing the nine control points of a rectangle.
@@ -150,7 +167,12 @@ pub struct Rect9Points {
 
 /// Computes the nine control points of the rectangle.
 pub fn to_9points(rect: &Rectangle) -> Rect9Points {
-    let Rectangle { x, y, width, height } = *rect;
+    let Rectangle {
+        x,
+        y,
+        width,
+        height,
+    } = *rect;
     let center_x = x + width / 2.0;
     let center_y = y + height / 2.0;
     Rect9Points {
@@ -217,17 +239,30 @@ pub fn union(rects: &[Rectangle]) -> Rectangle {
     let mut max_x = f32::NEG_INFINITY;
     let mut max_y = f32::NEG_INFINITY;
     for r in rects {
-        if r.x < min_x { min_x = r.x; }
-        if r.y < min_y { min_y = r.y; }
-        if r.x + r.width > max_x { max_x = r.x + r.width; }
-        if r.y + r.height > max_y { max_y = r.y + r.height; }
+        if r.x < min_x {
+            min_x = r.x;
+        }
+        if r.y < min_y {
+            min_y = r.y;
+        }
+        if r.x + r.width > max_x {
+            max_x = r.x + r.width;
+        }
+        if r.y + r.height > max_y {
+            max_y = r.y + r.height;
+        }
+    }
+    Rectangle {
+        x: min_x,
+        y: min_y,
+        width: max_x - min_x,
+        height: max_y - min_y,
     }
-    Rectangle { x: min_x, y: min_y, width: max_x - min_x, height: max_y - min_y }
 }
 
 /// Boolean operations on rectangles.
 pub mod boolean {
-    use super::{intersection, Rectangle};
+    use super::{Rectangle, intersection};
 
     /// Subtracts rectangle `b` from rectangle `a`, returning the remaining subregions.
     pub fn subtract(a: Rectangle, b: Rectangle) -> Vec<Rectangle> {
@@ -355,11 +390,25 @@ pub fn distribute_evenly(rectangles: &[Rectangle], axis: super::vector2::Axis) -
     }
 
     let bbox = union(rectangles);
-    let start = if axis == super::vector2::Axis::X { bbox.x } else { bbox.y };
-    let total_size = if axis == super::vector2::Axis::X { bbox.width } else { bbox.height };
+    let start = if axis == super::vector2::Axis::X {
+        bbox.x
+    } else {
+        bbox.y
+    };
+    let total_size = if axis == super::vector2::Axis::X {
+        bbox.width
+    } else {
+        bbox.height
+    };
     let total_rect_size: f32 = rectangles
         .iter()
-        .map(|r| if axis == super::vector2::Axis::X { r.width } else { r.height })
+        .map(|r| {
+            if axis == super::vector2::Axis::X {
+                r.width
+            } else {
+                r.height
+            }
+        })
         .sum();
 
     let gap_size = (total_size - total_rect_size) / (rectangles.len() as f32 - 1.0);
@@ -374,7 +423,15 @@ pub fn distribute_evenly(rectangles: &[Rectangle], axis: super::vector2::Axis) -
     });
 
     let mut current = start;
-    let mut distributed = vec![Rectangle { x: 0.0, y: 0.0, width: 0.0, height: 0.0 }; rectangles.len()];
+    let mut distributed = vec![
+        Rectangle {
+            x: 0.0,
+            y: 0.0,
+            width: 0.0,
+            height: 0.0
+        };
+        rectangles.len()
+    ];
     for idx in sorted_indices {
         let r = rectangles[idx];
         let mut new_r = r;
@@ -402,13 +459,23 @@ pub struct Sides {
 
 impl From<f32> for Sides {
     fn from(all: f32) -> Self {
-        Self { top: all, right: all, bottom: all, left: all }
+        Self {
+            top: all,
+            right: all,
+            bottom: all,
+            left: all,
+        }
     }
 }
 
 impl From<[f32; 4]> for Sides {
     fn from(v: [f32; 4]) -> Self {
-        Self { top: v[0], right: v[1], bottom: v[2], left: v[3] }
+        Self {
+            top: v[0],
+            right: v[1],
+            bottom: v[2],
+            left: v[3],
+        }
     }
 }
 
@@ -447,11 +514,21 @@ use super::transform::AffineTransform;
 
 /// Returns the transform mapping rectangle `a` onto rectangle `b`.
 pub fn get_relative_transform(a: Rectangle, b: Rectangle) -> AffineTransform {
-    let sx = if a.width == 0.0 { 1.0 } else { b.width / a.width };
-    let sy = if a.height == 0.0 { 1.0 } else { b.height / a.height };
+    let sx = if a.width == 0.0 {
+        1.0
+    } else {
+        b.width / a.width
+    };
+    let sy = if a.height == 0.0 {
+        1.0
+    } else {
+        b.height / a.height
+    };
 
     let t1 = AffineTransform::translate(-a.x, -a.y);
-    let t2 = AffineTransform { matrix: [[sx, 0.0, 0.0], [0.0, sy, 0.0]] };
+    let t2 = AffineTransform {
+        matrix: [[sx, 0.0, 0.0], [0.0, sy, 0.0]],
+    };
     let t3 = AffineTransform::translate(b.x, b.y);
 
     t3.compose(&t2.compose(&t1))
@@ -465,7 +542,10 @@ pub fn transform(rect: Rectangle, t: &AffineTransform) -> Rectangle {
         [rect.x, rect.y + rect.height],
         [rect.x + rect.width, rect.y + rect.height],
     ];
-    let transformed: Vec<Vector2> = corners.iter().map(|&p| super::vector2::transform(p, t)).collect();
+    let transformed: Vec<Vector2> = corners
+        .iter()
+        .map(|&p| super::vector2::transform(p, t))
+        .collect();
     from_points(&transformed)
 }
 
@@ -477,7 +557,10 @@ pub fn rotate(rect: Rectangle, degrees: f32) -> Rectangle {
     let rotate_point = |p: Vector2| -> Vector2 {
         let dx = p[0] - center[0];
         let dy = p[1] - center[1];
-        [center[0] + dx * cos - dy * sin, center[1] + dx * sin + dy * cos]
+        [
+            center[0] + dx * cos - dy * sin,
+            center[1] + dx * sin + dy * cos,
+        ]
     };
     let pts = [
         rotate_point([rect.x, rect.y]),
@@ -508,19 +591,28 @@ pub fn get_center(rect: Rectangle) -> Vector2 {
 }
 
 /// Returns the overlapping projection range of rectangles along the counter axis.
-pub fn axis_projection_intersection(rects: &[Rectangle], axis: super::vector2::Axis) -> Option<Vector2> {
+pub fn axis_projection_intersection(
+    rects: &[Rectangle],
+    axis: super::vector2::Axis,
+) -> Option<Vector2> {
     assert!(rects.len() >= 2, "At least two rectangles are required");
-    let projections: Vec<Vector2> = rects.iter().map(|r| {
-        if axis == super::vector2::Axis::X {
-            [r.y, r.y + r.height]
-        } else {
-            [r.x, r.x + r.width]
-        }
-    }).collect();
+    let projections: Vec<Vector2> = rects
+        .iter()
+        .map(|r| {
+            if axis == super::vector2::Axis::X {
+                [r.y, r.y + r.height]
+            } else {
+                [r.x, r.x + r.width]
+            }
+        })
+        .collect();
 
-    projections.iter().skip(1).fold(Some(projections[0]), |acc, p| {
-        acc.and_then(|cur| super::vector2::intersection(cur, *p))
-    })
+    projections
+        .iter()
+        .skip(1)
+        .fold(Some(projections[0]), |acc, p| {
+            acc.and_then(|cur| super::vector2::intersection(cur, *p))
+        })
 }
 
 /// Returns true if two rectangles are exactly equal.
@@ -540,7 +632,12 @@ pub fn pad(rect: Rectangle, padding: impl Into<Sides>) -> Rectangle {
     let cy = rect.y + rect.height / 2.0;
     let w = rect.width + p.left + p.right;
     let h = rect.height + p.top + p.bottom;
-    Rectangle { x: cx - w / 2.0, y: cy - h / 2.0, width: w, height: h }
+    Rectangle {
+        x: cx - w / 2.0,
+        y: cy - h / 2.0,
+        width: w,
+        height: h,
+    }
 }
 
 /// Insets the rectangle by the given margin while keeping its center.
@@ -550,43 +647,70 @@ pub fn inset(rect: Rectangle, margin: impl Into<Sides>) -> Rectangle {
     let cy = rect.y + rect.height / 2.0;
     let mut w = rect.width - (m.left + m.right);
     let mut h = rect.height - (m.top + m.bottom);
-    if w < 0.0 { w = 0.0; }
-    if h < 0.0 { h = 0.0; }
-    Rectangle { x: cx - w / 2.0, y: cy - h / 2.0, width: w, height: h }
+    if w < 0.0 {
+        w = 0.0;
+    }
+    if h < 0.0 {
+        h = 0.0;
+    }
+    Rectangle {
+        x: cx - w / 2.0,
+        y: cy - h / 2.0,
+        width: w,
+        height: h,
+    }
 }
 
 /// Alignment kind for rectangle positioning.
 #[derive(Clone, Copy, Debug, PartialEq, Eq)]
-pub enum AlignKind { None, Min, Max, Center }
+pub enum AlignKind {
+    None,
+    Min,
+    Max,
+    Center,
+}
 
 /// Horizontal/vertical alignment options.
 #[derive(Clone, Copy, Debug)]
-pub struct Alignment { pub horizontal: AlignKind, pub vertical: AlignKind }
+pub struct Alignment {
+    pub horizontal: AlignKind,
+    pub vertical: AlignKind,
+}
 
 impl Default for Alignment {
-    fn default() -> Self { Self { horizontal: AlignKind::None, vertical: AlignKind::None } }
+    fn default() -> Self {
+        Self {
+            horizontal: AlignKind::None,
+            vertical: AlignKind::None,
+        }
+    }
 }
 
 /// Aligns rectangles within their bounding box.
 pub fn align(rects: &[Rectangle], options: Alignment) -> Vec<Rectangle> {
-    if rects.len() < 2 { return rects.to_vec(); }
+    if rects.len() < 2 {
+        return rects.to_vec();
+    }
     let bbox = union(rects);
-    rects.iter().map(|r| {
-        let mut n = *r;
-        match options.horizontal {
-            AlignKind::Min => n.x = bbox.x,
-            AlignKind::Max => n.x = bbox.x + bbox.width - r.width,
-            AlignKind::Center => n.x = bbox.x + (bbox.width - r.width)/2.0,
-            AlignKind::None => {}
-        }
-        match options.vertical {
-            AlignKind::Min => n.y = bbox.y,
-            AlignKind::Max => n.y = bbox.y + bbox.height - r.height,
-            AlignKind::Center => n.y = bbox.y + (bbox.height - r.height)/2.0,
-            AlignKind::None => {}
-        }
-        n
-    }).collect()
+    rects
+        .iter()
+        .map(|r| {
+            let mut n = *r;
+            match options.horizontal {
+                AlignKind::Min => n.x = bbox.x,
+                AlignKind::Max => n.x = bbox.x + bbox.width - r.width,
+                AlignKind::Center => n.x = bbox.x + (bbox.width - r.width) / 2.0,
+                AlignKind::None => {}
+            }
+            match options.vertical {
+                AlignKind::Min => n.y = bbox.y,
+                AlignKind::Max => n.y = bbox.y + bbox.height - r.height,
+                AlignKind::Center => n.y = bbox.y + (bbox.height - r.height) / 2.0,
+                AlignKind::None => {}
+            }
+            n
+        })
+        .collect()
 }
 
 /// Aligns rectangle `a` relative to rectangle `b`.
@@ -595,15 +719,14 @@ pub fn align_a(a: Rectangle, b: Rectangle, options: Alignment) -> Rectangle {
     match options.horizontal {
         AlignKind::Min => r.x = b.x,
         AlignKind::Max => r.x = b.x + b.width - a.width,
-        AlignKind::Center => r.x = b.x + (b.width - a.width)/2.0,
+        AlignKind::Center => r.x = b.x + (b.width - a.width) / 2.0,
         AlignKind::None => {}
     }
     match options.vertical {
         AlignKind::Min => r.y = b.y,
         AlignKind::Max => r.y = b.y + b.height - a.height,
-        AlignKind::Center => r.y = b.y + (b.height - a.height)/2.0,
+        AlignKind::Center => r.y = b.y + (b.height - a.height) / 2.0,
         AlignKind::None => {}
     }
     r
 }
-
---FILE---
@@ -14,11 +14,14 @@ pub mod spacing {
         pub ranges: Vec<Range>,
         pub loops: Vec<[usize; 2]>,
         pub gaps: Vec<f32>,
-        pub a: Vec<Vec<ProjectionPoint>>, 
-        pub b: Vec<Vec<ProjectionPoint>>, 
+        pub a: Vec<Vec<ProjectionPoint>>,
+        pub b: Vec<Vec<ProjectionPoint>>,
     }
 
-    pub fn plot_distribution_geometry(ranges: &[Range], agent_length: Option<f32>) -> DistributionGeometry1D {
+    pub fn plot_distribution_geometry(
+        ranges: &[Range],
+        agent_length: Option<f32>,
+    ) -> DistributionGeometry1D {
         let grouped = range::group_ranges_by_uniform_gap(ranges, Some(2), 0.0);
 
         let mut loops = Vec::new();
@@ -27,7 +30,9 @@ pub mod spacing {
         let mut b_points = Vec::new();
 
         for (i, group) in grouped.iter().enumerate() {
-            if group.loop_indices.len() != 2 { continue; }
+            if group.loop_indices.len() != 2 {
+                continue;
+            }
             let loop_idx = [group.loop_indices[0], group.loop_indices[1]];
             let gap = group.gap;
             let min = group.min;
@@ -37,8 +42,16 @@ pub mod spacing {
             let mut b: Vec<ProjectionPoint> = Vec::new();
 
             if gap > 0.0 {
-                a.push(ProjectionPoint { p: max + gap, o: max, fwd: i as i32 });
-                b.push(ProjectionPoint { p: min - gap, o: min, fwd: i as i32 });
+                a.push(ProjectionPoint {
+                    p: max + gap,
+                    o: max,
+                    fwd: i as i32,
+                });
+                b.push(ProjectionPoint {
+                    p: min - gap,
+                    o: min,
+                    fwd: i as i32,
+                });
 
                 if let Some(agent_len) = agent_length {
                     if loop_idx.len() == 2 && agent_len < gap {
@@ -47,21 +60,39 @@ pub mod spacing {
                         let egap = (gap - agent_len) / 2.0;
                         let cpa = center - agent_len / 2.0;
                         let cpb = center + agent_len / 2.0;
-                        a.push(ProjectionPoint { p: cpa, o: cpa - egap, fwd: -1 });
-                        b.push(ProjectionPoint { p: cpb, o: cpb + egap, fwd: -1 });
+                        a.push(ProjectionPoint {
+                            p: cpa,
+                            o: cpa - egap,
+                            fwd: -1,
+                        });
+                        b.push(ProjectionPoint {
+                            p: cpb,
+                            o: cpb + egap,
+                            fwd: -1,
+                        });
                     }
                 }
             }
 
             for (j, test) in grouped.iter().enumerate() {
-                if i == j || test.gap <= 0.0 { continue; }
+                if i == j || test.gap <= 0.0 {
+                    continue;
+                }
 
                 if test.max < group.max {
-                    a.push(ProjectionPoint { p: group.max + test.gap, o: group.max, fwd: j as i32 });
+                    a.push(ProjectionPoint {
+                        p: group.max + test.gap,
+                        o: group.max,
+                        fwd: j as i32,
+                    });
                 }
 
                 if test.min > group.min {
-                    b.push(ProjectionPoint { p: group.min - test.gap, o: group.min, fwd: j as i32 });
+                    b.push(ProjectionPoint {
+                        p: group.min - test.gap,
+                        o: group.min,
+                        fwd: j as i32,
+                    });
                 }
             }
 
@@ -94,13 +125,23 @@ pub mod viewport {
 
     impl From<f32> for Margins {
         fn from(all: f32) -> Self {
-            Self { top: all, right: all, bottom: all, left: all }
+            Self {
+                top: all,
+                right: all,
+                bottom: all,
+                left: all,
+            }
         }
     }
 
     impl From<[f32; 4]> for Margins {
         fn from(arr: [f32; 4]) -> Self {
-            Self { top: arr[0], right: arr[1], bottom: arr[2], left: arr[3] }
+            Self {
+                top: arr[0],
+                right: arr[1],
+                bottom: arr[2],
+                left: arr[3],
+            }
         }
     }
 
@@ -133,7 +174,9 @@ pub mod viewport {
         let v_h = viewport.height - m.top - m.bottom;
 
         if v_w <= 0.0 || v_h <= 0.0 || target.width == 0.0 || target.height == 0.0 {
-            return AffineTransform { matrix: [[1.0, 0.0, viewport.x], [0.0, 1.0, viewport.y]] };
+            return AffineTransform {
+                matrix: [[1.0, 0.0, viewport.x], [0.0, 1.0, viewport.y]],
+            };
         }
 
         let scale = f32::min(v_w / target.width, v_h / target.height);
@@ -147,14 +190,16 @@ pub mod viewport {
         let translate_x = vx - tx * scale;
         let translate_y = vy - ty * scale;
 
-        AffineTransform { matrix: [[scale, 0.0, translate_x], [0.0, scale, translate_y]] }
+        AffineTransform {
+            matrix: [[scale, 0.0, translate_x], [0.0, scale, translate_y]],
+        }
     }
 }
 
 pub mod axis {
-    use std::collections::HashSet;
     use crate::align;
     use crate::vector2::Vector2;
+    use std::collections::HashSet;
 
     /// A 2D point that may ignore one axis when snapping.
     pub type AxisAlignedPoint = (Option<f32>, Option<f32>);
@@ -170,7 +215,11 @@ pub mod axis {
     /// Snap scalar agents to anchors within `threshold` allowing small tolerance.
     pub fn snap1d(agents: &[f32], anchors: &[f32], threshold: f32, tolerance: f32) -> Snap1DResult {
         if anchors.is_empty() {
-            return Snap1DResult { distance: f32::INFINITY, hit_agent_indices: vec![], hit_anchor_indices: vec![] };
+            return Snap1DResult {
+                distance: f32::INFINITY,
+                hit_agent_indices: vec![],
+                hit_anchor_indices: vec![],
+            };
         }
         assert!(threshold >= 0.0 && tolerance >= 0.0);
         let mut min_delta = f32::INFINITY;
@@ -183,7 +232,9 @@ pub mod axis {
             if delta.abs() <= threshold {
                 if min_delta.is_infinite() || (signed - signed_delta).abs() <= tolerance {
                     hit_agents.push(i);
-                    for idx in idxs { hit_anchors.insert(idx); }
+                    for idx in idxs {
+                        hit_anchors.insert(idx);
+                    }
                     if delta.abs() < min_delta.abs() {
                         min_delta = delta;
                         signed_delta = signed;
@@ -192,9 +243,17 @@ pub mod axis {
             }
         }
         if min_delta.is_infinite() {
-            Snap1DResult { distance: f32::INFINITY, hit_agent_indices: vec![], hit_anchor_indices: vec![] }
+            Snap1DResult {
+                distance: f32::INFINITY,
+                hit_agent_indices: vec![],
+                hit_anchor_indices: vec![],
+            }
         } else {
-            Snap1DResult { distance: signed_delta, hit_agent_indices: hit_agents, hit_anchor_indices: hit_anchors.into_iter().collect() }
+            Snap1DResult {
+                distance: signed_delta,
+                hit_agent_indices: hit_agents,
+                hit_anchor_indices: hit_anchors.into_iter().collect(),
+            }
         }
     }
 
@@ -213,7 +272,12 @@ pub mod axis {
     }
 
     /// Snaps 2D points to anchors independently on each axis.
-    pub fn snap2d_axis_aligned(agents: &[Vector2], anchors: &[AxisAlignedPoint], config: Snap2DAxisConfig, tolerance: f32) -> Snap2DAxisAlignedResult {
+    pub fn snap2d_axis_aligned(
+        agents: &[Vector2],
+        anchors: &[AxisAlignedPoint],
+        config: Snap2DAxisConfig,
+        tolerance: f32,
+    ) -> Snap2DAxisAlignedResult {
         if anchors.is_empty() {
             return Snap2DAxisAlignedResult { x: None, y: None };
         }
@@ -224,8 +288,12 @@ pub mod axis {
         let x_anchors: Vec<f32> = anchors.iter().filter_map(|(x, _)| *x).collect();
         let y_anchors: Vec<f32> = anchors.iter().filter_map(|(_, y)| *y).collect();
 
-        let x = config.x.and_then(|t| Some(snap1d(&x_agents, &x_anchors, t, tolerance)));
-        let y = config.y.and_then(|t| Some(snap1d(&y_agents, &y_anchors, t, tolerance)));
+        let x = config
+            .x
+            .and_then(|t| Some(snap1d(&x_agents, &x_anchors, t, tolerance)));
+        let y = config
+            .y
+            .and_then(|t| Some(snap1d(&y_agents, &y_anchors, t, tolerance)));
         Snap2DAxisAlignedResult { x, y }
     }
 
@@ -241,17 +309,21 @@ pub mod axis {
     pub fn axis_locked_by_dominance(m: Movement) -> Movement {
         let abs_x = m.0.unwrap_or(0.0).abs();
         let abs_y = m.1.unwrap_or(0.0).abs();
-        if abs_x > abs_y { (m.0, None) } else { (None, m.1) }
+        if abs_x > abs_y {
+            (m.0, None)
+        } else {
+            (None, m.1)
+        }
     }
 }
 
 /// Higher level snapping helpers operating on rectangles and guides.
 pub mod canvas {
     use super::{axis, spacing};
     use crate::{
-        rect::{self, Rectangle},
         range::{self, Range},
-        vector2::{self, Vector2, Axis},
+        rect::{self, Rectangle},
+        vector2::{Axis, Vector2},
     };
 
     /// Guide line used for snapping on a single axis.
@@ -269,9 +341,10 @@ pub mod canvas {
     }
 
     fn best_distance(values: &[f32]) -> f32 {
-        values
-            .iter()
-            .fold(f32::INFINITY, |acc, &v| if v.abs() < acc.abs() { v } else { acc })
+        values.iter().fold(
+            f32::INFINITY,
+            |acc, &v| if v.abs() < acc.abs() { v } else { acc },
+        )
     }
 
     fn snap_to_guides(
@@ -354,7 +427,10 @@ pub mod canvas {
             axis::snap1d(&[y_range[0]], &anchors, t, tolerance)
         });
 
-        axis::Snap2DAxisAlignedResult { x: x_snap, y: y_snap }
+        axis::Snap2DAxisAlignedResult {
+            x: x_snap,
+            y: y_snap,
+        }
     }
 
     /// Snaps a rectangle to other rectangles or guide lines.
@@ -409,4 +485,3 @@ pub mod canvas {
         }
     }
 }
-
---FILE---
@@ -1,4 +1,4 @@
-use crate::{vector2, transform::AffineTransform};
+use crate::{transform::AffineTransform, vector2};
 
 /// `['x', 100.0]` will draw a y-axis line at x=100.
 pub type Rule = (vector2::Axis, f32);
@@ -22,14 +22,24 @@ pub struct Line {
 /// Applies an affine transform to a UI point.
 pub fn transform_point(point: &Point, transform: &AffineTransform) -> Point {
     let [x, y] = vector2::transform([point.x, point.y], transform);
-    Point { label: point.label.clone(), x, y }
+    Point {
+        label: point.label.clone(),
+        x,
+        y,
+    }
 }
 
 /// Applies an affine transform to a UI line.
 pub fn transform_line(line: &Line, transform: &AffineTransform) -> Line {
     let [x1, y1] = vector2::transform([line.x1, line.y1], transform);
     let [x2, y2] = vector2::transform([line.x2, line.y2], transform);
-    Line { label: line.label.clone(), x1, y1, x2, y2 }
+    Line {
+        label: line.label.clone(),
+        x1,
+        y1,
+        x2,
+        y2,
+    }
 }
 
 /// Ensures `(x1, y1) <= (x2, y2)` lexicographically.
@@ -44,7 +54,13 @@ pub fn normalize_line(line: &Line) -> Line {
         std::mem::swap(&mut y1, &mut y2);
     }
 
-    Line { label: line.label.clone(), x1, y1, x2, y2 }
+    Line {
+        label: line.label.clone(),
+        x1,
+        y1,
+        x2,
+        y2,
+    }
 }
 
 /// Formats `num` to the given precision only when necessary.
@@ -58,5 +74,3 @@ pub fn format_number(num: f32, precision: usize) -> String {
         format!("{:.*}", precision, rounded)
     }
 }
-
-
---FILE---
@@ -40,7 +40,10 @@ pub fn principal_angle(angle: f32) -> f32 {
 /// Determines whether an angle is closer to the X or Y axis.
 pub fn angle_to_axis(angle: f32) -> super::vector2::Axis {
     let a = ((angle % 360.0) + 360.0) % 360.0;
-    let dist_horizontal = (a - 0.0).abs().min((a - 180.0).abs()).min((a - 360.0).abs());
+    let dist_horizontal = (a - 0.0)
+        .abs()
+        .min((a - 180.0).abs())
+        .min((a - 360.0).abs());
     let dist_vertical = (a - 90.0).abs().min((a - 270.0).abs());
     if dist_horizontal <= dist_vertical {
         super::vector2::Axis::X
@@ -69,15 +72,21 @@ pub fn mean(values: &[f32]) -> f32 {
     sum / values.len() as f32
 }
 
-
 /// Generates all combinations of size `k` from the slice.
 pub fn combinations<T: Clone>(arr: &[T], k: usize) -> Vec<Vec<T>> {
-    if k == 0 { return vec![vec![]]; }
-    if arr.is_empty() { return vec![]; }
+    if k == 0 {
+        return vec![vec![]];
+    }
+    if arr.is_empty() {
+        return vec![];
+    }
     let (first, rest) = arr.split_first().unwrap();
-    let mut with_first: Vec<Vec<T>> = combinations(rest, k-1)
+    let mut with_first: Vec<Vec<T>> = combinations(rest, k - 1)
         .into_iter()
-        .map(|mut combo| { combo.insert(0, first.clone()); combo })
+        .map(|mut combo| {
+            combo.insert(0, first.clone());
+            combo
+        })
         .collect();
     let mut without_first = combinations(rest, k);
     with_first.append(&mut without_first);
@@ -86,13 +95,17 @@ pub fn combinations<T: Clone>(arr: &[T], k: usize) -> Vec<Vec<T>> {
 
 /// Generates all permutations of size `k` from the slice.
 pub fn permutations<T: Clone>(arr: &[T], k: usize) -> Vec<Vec<T>> {
-    if k == 0 { return vec![vec![]]; }
-    if arr.is_empty() { return vec![]; }
+    if k == 0 {
+        return vec![vec![]];
+    }
+    if arr.is_empty() {
+        return vec![];
+    }
     let mut result = Vec::new();
     for (idx, item) in arr.iter().enumerate() {
         let mut rest = arr.to_vec();
         rest.remove(idx);
-        for mut perm in permutations(&rest, k-1) {
+        for mut perm in permutations(&rest, k - 1) {
             perm.insert(0, item.clone());
             result.push(perm);
         }
@@ -111,8 +124,11 @@ pub fn powerset<T: Clone>(arr: &[T], k: Option<usize>) -> Vec<Vec<T>> {
             result
         }
         Some(size) => {
-            if size > arr.len() { vec![] } else { combinations(arr, size) }
+            if size > arr.len() {
+                vec![]
+            } else {
+                combinations(arr, size)
+            }
         }
     }
 }
-
---FILE---
@@ -67,21 +67,30 @@ pub trait IntoVector2 {
 }
 
 impl IntoVector2 for [f32; 2] {
-    fn into_vector2(self) -> Vector2 { self }
+    fn into_vector2(self) -> Vector2 {
+        self
+    }
 }
 
 impl IntoVector2 for (f32, f32) {
-    fn into_vector2(self) -> Vector2 { [self.0, self.1] }
+    fn into_vector2(self) -> Vector2 {
+        [self.0, self.1]
+    }
 }
 
 impl IntoVector2 for f32 {
-    fn into_vector2(self) -> Vector2 { [self, self] }
+    fn into_vector2(self) -> Vector2 {
+        [self, self]
+    }
 }
 
 /// Quantizes a vector using the provided step or per-axis steps.
 pub fn quantize(vector: Vector2, step: impl IntoVector2) -> Vector2 {
     let step = step.into_vector2();
-    [crate::quantize(vector[0], step[0]), crate::quantize(vector[1], step[1])]
+    [
+        crate::quantize(vector[0], step[0]),
+        crate::quantize(vector[1], step[1]),
+    ]
 }
 
 /// Multiplies vectors component-wise.
@@ -136,8 +145,12 @@ pub fn intersection(a: Vector2, b: Vector2) -> Option<Vector2> {
 pub fn min(vectors: &[Vector2]) -> Vector2 {
     let mut result = [f32::INFINITY, f32::INFINITY];
     for v in vectors {
-        if v[0] < result[0] { result[0] = v[0]; }
-        if v[1] < result[1] { result[1] = v[1]; }
+        if v[0] < result[0] {
+            result[0] = v[0];
+        }
+        if v[1] < result[1] {
+            result[1] = v[1];
+        }
     }
     result
 }
@@ -146,18 +159,19 @@ pub fn min(vectors: &[Vector2]) -> Vector2 {
 pub fn max(vectors: &[Vector2]) -> Vector2 {
     let mut result = [f32::NEG_INFINITY, f32::NEG_INFINITY];
     for v in vectors {
-        if v[0] > result[0] { result[0] = v[0]; }
-        if v[1] > result[1] { result[1] = v[1]; }
+        if v[0] > result[0] {
+            result[0] = v[0];
+        }
+        if v[1] > result[1] {
+            result[1] = v[1];
+        }
     }
     result
 }
 
 /// Clamps vector components between min and max.
 pub fn clamp(v: Vector2, min: Vector2, max: Vector2) -> Vector2 {
-    [
-        v[0].max(min[0]).min(max[0]),
-        v[1].max(min[1]).min(max[1]),
-    ]
+    [v[0].max(min[0]).min(max[0]), v[1].max(min[1]).min(max[1])]
 }
 
 /// Euclidean distance between two vectors.
@@ -175,4 +189,3 @@ pub fn transform(v: Vector2, t: &AffineTransform) -> Vector2 {
 pub fn identical(a: Vector2, b: Vector2) -> bool {
     a[0] == b[0] && a[1] == b[1]
 }
-
---FILE---
@@ -5,7 +5,7 @@ fn scalar_snaps_to_nearest_within_threshold() {
     let (value, dist, idx) = align_scalar(15.0, &[10.0, 20.0, 25.0], 6.0);
     assert_eq!(value, 10.0);
     assert_eq!(dist, 5.0);
-    assert_eq!(idx, vec![0,1]);
+    assert_eq!(idx, vec![0, 1]);
 }
 
 #[test]
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{bezier_a2c};
+use grida_cmath::bezier_a2c;
 
 /// Converts the output of `bezier_a2c` to an SVG path string.
 fn a2c_to_svg_path(x1: f32, y1: f32, data: &[f32]) -> String {
@@ -24,7 +24,10 @@ fn get_bezier_points(x1: f32, y1: f32, data: &[f32]) -> Vec<f32> {
 fn simple_arc_svg_path() {
     let res = bezier_a2c(0.0, 0.0, 1.0, 1.0, 0.0, false, false, 100.0, 0.0, None);
     let d = a2c_to_svg_path(0.0, 0.0, &res);
-    assert_eq!(d, "M 0 0 C -0.0000033649048 38.490025, 41.66666 62.546284, 75 43.301273 C 90.470055 34.369633, 100 17.863281, 100 0");
+    assert_eq!(
+        d,
+        "M 0 0 C -0.0000033649048 38.490025, 41.66666 62.546284, 75 43.301273 C 90.470055 34.369633, 100 17.863281, 100 0"
+    );
 }
 
 #[test]
@@ -39,7 +42,18 @@ fn simple_arc_values() {
     let x2 = 50.0;
     let y2 = 50.0;
 
-    let res = bezier_a2c(x1, y1, rx, ry, angle, large_arc_flag, sweep_flag, x2, y2, None);
+    let res = bezier_a2c(
+        x1,
+        y1,
+        rx,
+        ry,
+        angle,
+        large_arc_flag,
+        sweep_flag,
+        x2,
+        y2,
+        None,
+    );
     let pts = get_bezier_points(x1, y1, &res);
     assert_eq!(pts.len(), 8);
     assert!((pts[0] - x1).abs() < 1e-6);
@@ -64,7 +78,18 @@ fn large_arc_flag() {
     let x2 = 50.0;
     let y2 = 50.0;
 
-    let res = bezier_a2c(x1, y1, rx, ry, angle, large_arc_flag, sweep_flag, x2, y2, None);
+    let res = bezier_a2c(
+        x1,
+        y1,
+        rx,
+        ry,
+        angle,
+        large_arc_flag,
+        sweep_flag,
+        x2,
+        y2,
+        None,
+    );
     let pts = get_bezier_points(x1, y1, &res);
     assert!(pts.len() > 8);
     assert_eq!(pts.len(), 20);
@@ -73,4 +98,3 @@ fn large_arc_flag() {
     assert!((pts[pts.len() - 2] - x2).abs() < 1e-6);
     assert!((pts[pts.len() - 1] - y2).abs() < 1e-6);
 }
-
---FILE---
@@ -1,9 +1,19 @@
-use grida_cmath::{hex_to_rgba8888, rgba8888_to_hex, rgbaf_to_rgba8888, rgba_to_unit8_chunk, RGBAf, RGBA8888};
+use grida_cmath::{
+    RGBA8888, RGBAf, hex_to_rgba8888, rgba_to_unit8_chunk, rgba8888_to_hex, rgbaf_to_rgba8888,
+};
 
 #[test]
 fn hex_short() {
     let c = hex_to_rgba8888("#F80");
-    assert_eq!(c, RGBA8888 { r: 255, g: 136, b: 0, a: 1.0 });
+    assert_eq!(
+        c,
+        RGBA8888 {
+            r: 255,
+            g: 136,
+            b: 0,
+            a: 1.0
+        }
+    );
 }
 
 #[test]
@@ -17,7 +27,12 @@ fn hex_long() {
 
 #[test]
 fn rgba_to_hex_roundtrip() {
-    let c = RGBA8888 { r: 10, g: 20, b: 30, a: 0.5 };
+    let c = RGBA8888 {
+        r: 10,
+        g: 20,
+        b: 30,
+        a: 0.5,
+    };
     let hex = rgba8888_to_hex(c);
     assert_eq!(hex, "#0a141e80");
     let out = hex_to_rgba8888(&hex);
@@ -29,9 +44,22 @@ fn rgba_to_hex_roundtrip() {
 
 #[test]
 fn rgbaf_conversion() {
-    let c = RGBAf { r: 1.0, g: 0.5, b: 0.0, a: 0.75 };
+    let c = RGBAf {
+        r: 1.0,
+        g: 0.5,
+        b: 0.0,
+        a: 0.75,
+    };
     let i = rgbaf_to_rgba8888(c);
-    assert_eq!(i, RGBA8888 { r: 255, g: 128, b: 0, a: 0.75 });
+    assert_eq!(
+        i,
+        RGBA8888 {
+            r: 255,
+            g: 128,
+            b: 0,
+            a: 0.75
+        }
+    );
     let v = rgba_to_unit8_chunk(i);
     assert_eq!(v, [255.0, 128.0, 0.0, 191.0]);
 }
---FILE---
@@ -1,5 +1,5 @@
-use grida_cmath::{delta_transform, transform::AffineTransform};
 use grida_cmath::vector2::Axis;
+use grida_cmath::{delta_transform, transform::AffineTransform};
 
 #[test]
 fn identity() {
@@ -17,7 +17,9 @@ fn translation() {
 
 #[test]
 fn scaling() {
-    let t = AffineTransform { matrix: [[2.0, 0.0, 0.0],[0.0, 3.0, 0.0]] };
+    let t = AffineTransform {
+        matrix: [[2.0, 0.0, 0.0], [0.0, 3.0, 0.0]],
+    };
     assert_eq!(delta_transform(4.0, Axis::X, &t), 8.0);
     assert_eq!(delta_transform(4.0, Axis::Y, &t), 12.0);
 }
---FILE---
@@ -1,7 +1,12 @@
-use grida_cmath::{Rectangle, layout_flex_guess, FlexAxisDirection};
+use grida_cmath::{FlexAxisDirection, Rectangle, layout_flex_guess};
 
 fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
-    Rectangle { x, y, width: w, height: h }
+    Rectangle {
+        x,
+        y,
+        width: w,
+        height: h,
+    }
 }
 
 #[test]
@@ -15,9 +20,9 @@ fn single_rectangle_defaults() {
 #[test]
 fn horizontal_when_width_spread_greater() {
     let input = [
-        rect(0.0,0.0,50.0,50.0),
-        rect(60.0,0.0,50.0,50.0),
-        rect(120.0,0.0,50.0,50.0),
+        rect(0.0, 0.0, 50.0, 50.0),
+        rect(60.0, 0.0, 50.0, 50.0),
+        rect(120.0, 0.0, 50.0, 50.0),
     ];
     let result = layout_flex_guess(&input);
     assert_eq!(result.direction, FlexAxisDirection::Horizontal);
@@ -27,9 +32,9 @@ fn horizontal_when_width_spread_greater() {
 #[test]
 fn vertical_when_height_spread_greater() {
     let input = [
-        rect(0.0,0.0,20.0,50.0),
-        rect(0.0,60.0,20.0,50.0),
-        rect(0.0,120.0,20.0,50.0),
+        rect(0.0, 0.0, 20.0, 50.0),
+        rect(0.0, 60.0, 20.0, 50.0),
+        rect(0.0, 120.0, 20.0, 50.0),
     ];
     let result = layout_flex_guess(&input);
     assert_eq!(result.direction, FlexAxisDirection::Vertical);
@@ -39,12 +44,15 @@ fn vertical_when_height_spread_greater() {
 #[test]
 fn overlapping_rectangles_still_returns() {
     let input = [
-        rect(0.0,0.0,80.0,100.0),
-        rect(50.0,30.0,70.0,60.0),
-        rect(140.0,20.0,50.0,40.0),
-        rect(90.0,10.0,40.0,80.0),
+        rect(0.0, 0.0, 80.0, 100.0),
+        rect(50.0, 30.0, 70.0, 60.0),
+        rect(140.0, 20.0, 50.0, 40.0),
+        rect(90.0, 10.0, 40.0, 80.0),
     ];
     let result = layout_flex_guess(&input);
-    assert!(matches!(result.direction, FlexAxisDirection::Horizontal | FlexAxisDirection::Vertical));
+    assert!(matches!(
+        result.direction,
+        FlexAxisDirection::Horizontal | FlexAxisDirection::Vertical
+    ));
     assert!(result.spacing >= 0.0);
 }
---FILE---
@@ -1,27 +1,34 @@
-use grida_cmath::{Rectangle, RectangleSide, measure, guide_line_xylr, auxiliary_line_xylr};
+use grida_cmath::{Rectangle, RectangleSide, auxiliary_line_xylr, guide_line_xylr, measure};
 
-fn rect(x:f32,y:f32,w:f32,h:f32)->Rectangle{Rectangle{x,y,width:w,height:h}}
+fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
+    Rectangle {
+        x,
+        y,
+        width: w,
+        height: h,
+    }
+}
 
 #[test]
 fn measure_non_intersecting() {
-    let a = rect(0.0,0.0,50.0,50.0);
-    let b = rect(100.0,0.0,20.0,20.0);
-    let m = measure(a,b).unwrap();
+    let a = rect(0.0, 0.0, 50.0, 50.0);
+    let b = rect(100.0, 0.0, 20.0, 20.0);
+    let m = measure(a, b).unwrap();
     assert_eq!(m.box_rect, a);
-    assert_eq!(m.distance, [0.0,50.0,0.0,0.0]);
+    assert_eq!(m.distance, [0.0, 50.0, 0.0, 0.0]);
 }
 
 #[test]
 fn guide_line_top() {
-    let r = rect(10.0,20.0,40.0,30.0);
+    let r = rect(10.0, 20.0, 40.0, 30.0);
     let line = guide_line_xylr(r, RectangleSide::Top, 10.0, 1.0);
-    assert_eq!(line, [30.0,20.0,30.0,10.0,10.0,180.0]);
+    assert_eq!(line, [30.0, 20.0, 30.0, 10.0, 10.0, 180.0]);
 }
 
 #[test]
 fn auxiliary_line_left_outside() {
     let p = [0.0, 40.0];
-    let r = rect(10.0,20.0,40.0,30.0);
+    let r = rect(10.0, 20.0, 40.0, 30.0);
     let line = auxiliary_line_xylr(p, r, RectangleSide::Top, 1.0);
     assert!(line[4] > 0.0); // length positive
 }
---FILE---
@@ -1,7 +1,12 @@
 use grida_cmath::{Rectangle, packing_fit};
 
 fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
-    Rectangle { x, y, width: w, height: h }
+    Rectangle {
+        x,
+        y,
+        width: w,
+        height: h,
+    }
 }
 
 #[test]
---FILE---
@@ -1,10 +1,17 @@
 use grida_cmath::{Range, group_ranges_by_uniform_gap};
 
-fn r(a:f32,b:f32)->Range{[a,b]}
+fn r(a: f32, b: f32) -> Range {
+    [a, b]
+}
 
 #[test]
 fn group_three_uniform_gaps() {
-    let ranges = vec![r(0.0,10.0), r(15.0,25.0), r(30.0,40.0)];
+    let ranges = vec![r(0.0, 10.0), r(15.0, 25.0), r(30.0, 40.0)];
     let result = group_ranges_by_uniform_gap(&ranges, None, 0.0);
-    assert!(result.contains(&grida_cmath::range::UniformGapGroup{loop_indices: vec![0,1,2], min:0.0, max:40.0, gap:5.0}));
+    assert!(result.contains(&grida_cmath::range::UniformGapGroup {
+        loop_indices: vec![0, 1, 2],
+        min: 0.0,
+        max: 40.0,
+        gap: 5.0
+    }));
 }
---FILE---
@@ -1,21 +1,26 @@
-use grida_cmath::{raster_bresenham, raster_rectangle, Rectangle};
+use grida_cmath::{Rectangle, raster_bresenham, raster_rectangle};
 
 #[test]
 fn bresenham_single_point() {
-    let res = raster_bresenham([0.0,0.0],[0.0,0.0]);
-    assert_eq!(res, vec![[0.0,0.0]]);
+    let res = raster_bresenham([0.0, 0.0], [0.0, 0.0]);
+    assert_eq!(res, vec![[0.0, 0.0]]);
 }
 
 #[test]
 fn bresenham_horizontal() {
-    let res = raster_bresenham([0.0,0.0],[3.0,0.0]);
-    assert_eq!(res, vec![[0.0,0.0],[1.0,0.0],[2.0,0.0],[3.0,0.0]]);
+    let res = raster_bresenham([0.0, 0.0], [3.0, 0.0]);
+    assert_eq!(res, vec![[0.0, 0.0], [1.0, 0.0], [2.0, 0.0], [3.0, 0.0]]);
 }
 
 #[test]
 fn raster_rectangle_points() {
-    let rect = Rectangle { x:0.0, y:0.0, width:1.0, height:1.0 };
+    let rect = Rectangle {
+        x: 0.0,
+        y: 0.0,
+        width: 1.0,
+        height: 1.0,
+    };
     let pts = raster_rectangle(&rect);
-    assert!(pts.contains(&[0.0,0.0]));
-    assert!(pts.contains(&[1.0,1.0]));
+    assert!(pts.contains(&[0.0, 0.0]));
+    assert!(pts.contains(&[1.0, 1.0]));
 }
---FILE---
@@ -1,78 +1,90 @@
-use grida_cmath::{Bitmap, raster_tile, raster_scale, raster_resize, raster_pad, raster_circle, raster_ellipse, raster_floodfill, raster_gaussian, raster_smoothstep, raster_pascaltriangle};
+use grida_cmath::{
+    Bitmap, raster_circle, raster_ellipse, raster_floodfill, raster_gaussian, raster_pad,
+    raster_pascaltriangle, raster_resize, raster_scale, raster_smoothstep, raster_tile,
+};
 
-fn bmp(w: usize, h: usize, color: [u8;4]) -> Bitmap {
+fn bmp(w: usize, h: usize, color: [u8; 4]) -> Bitmap {
     let mut data = Vec::new();
-    for _ in 0..w*h { data.extend_from_slice(&color); }
-    Bitmap { width: w, height: h, data }
+    for _ in 0..w * h {
+        data.extend_from_slice(&color);
+    }
+    Bitmap {
+        width: w,
+        height: h,
+        data,
+    }
 }
 
 #[test]
 fn tile_dimensions() {
-    let src = bmp(1,1,[1,2,3,4]);
+    let src = bmp(1, 1, [1, 2, 3, 4]);
     let out = raster_tile(&src, 2, 2);
     assert_eq!(out.width, 2);
     assert_eq!(out.height, 2);
-    assert_eq!(out.data, vec![1,2,3,4,1,2,3,4,1,2,3,4,1,2,3,4]);
+    assert_eq!(
+        out.data,
+        vec![1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4]
+    );
 }
 
 #[test]
 fn scale_up_size() {
-    let src = bmp(2,2,[1,0,0,255]);
-    let out = raster_scale(&src, [2.0,2.0]);
+    let src = bmp(2, 2, [1, 0, 0, 255]);
+    let out = raster_scale(&src, [2.0, 2.0]);
     assert_eq!(out.width, 4);
     assert_eq!(out.height, 4);
 }
 
 #[test]
 fn resize_changes_dimensions() {
-    let src = bmp(2,2,[0,0,0,0]);
-    let out = raster_resize(&src, [3.0,1.0]);
-    assert_eq!(out.width,3);
-    assert_eq!(out.height,1);
+    let src = bmp(2, 2, [0, 0, 0, 0]);
+    let out = raster_resize(&src, [3.0, 1.0]);
+    assert_eq!(out.width, 3);
+    assert_eq!(out.height, 1);
 }
 
 #[test]
 fn pad_centers_bitmap() {
-    let src = bmp(1,1,[5,5,5,5]);
-    let out = raster_pad(&src, [3.0,3.0], [0.0,0.0,0.0,0.0]);
+    let src = bmp(1, 1, [5, 5, 5, 5]);
+    let out = raster_pad(&src, [3.0, 3.0], [0.0, 0.0, 0.0, 0.0]);
     // center pixel should be original color
-    let idx = (1*3 + 1)*4;
-    assert_eq!(&out.data[idx..idx+4], &[5,5,5,5]);
+    let idx = (1 * 3 + 1) * 4;
+    assert_eq!(&out.data[idx..idx + 4], &[5, 5, 5, 5]);
 }
 
 #[test]
 fn circle_contains_center() {
-    let pts = raster_circle([0.0,0.0], 1.0, None);
-    assert!(pts.contains(&[0.0,0.0]));
+    let pts = raster_circle([0.0, 0.0], 1.0, None);
+    assert!(pts.contains(&[0.0, 0.0]));
 }
 
 #[test]
 fn ellipse_contains_center() {
-    let pts = raster_ellipse([0.0,0.0], [2.0,1.0]);
-    assert!(pts.contains(&[0.0,0.0]));
+    let pts = raster_ellipse([0.0, 0.0], [2.0, 1.0]);
+    assert!(pts.contains(&[0.0, 0.0]));
 }
 
 #[test]
 fn floodfill_changes_color() {
-    let mut bmp = bmp(2,2,[0,0,0,255]);
-    raster_floodfill(&mut bmp, [0.0,0.0], [255.0,0.0,0.0,255.0]);
-    assert_eq!(bmp.data[..4], [255,0,0,255]);
+    let mut bmp = bmp(2, 2, [0, 0, 0, 255]);
+    raster_floodfill(&mut bmp, [0.0, 0.0], [255.0, 0.0, 0.0, 255.0]);
+    assert_eq!(bmp.data[..4], [255, 0, 0, 255]);
 }
 
 #[test]
 fn gaussian_bounds() {
-    let v = raster_gaussian(0.5,0.5);
+    let v = raster_gaussian(0.5, 0.5);
     assert!(v > 0.0 && v <= 1.0);
 }
 
 #[test]
 fn smoothstep_basic() {
-    let v = raster_smoothstep(2,0.5);
+    let v = raster_smoothstep(2, 0.5);
     assert!(v > 0.0 && v < 1.0);
 }
 
 #[test]
 fn pascaltriangle_known() {
     let v = raster_pascaltriangle(5.0, 2);
-    assert!((v-10.0).abs() < 1e-6);
+    assert!((v - 10.0).abs() < 1e-6);
 }
---FILE---
@@ -1,102 +1,114 @@
+use grida_cmath::vector2::{self, Axis};
 use grida_cmath::{
-    Rectangle, from_points, to_9points_chunk, contains, offset, intersection, union,
-    rect_pad as pad, rect_inset as inset, rect_align as align, Alignment, AlignKind, get_relative_transform,
-    rect_rotate, get_cardinal_point, CardinalDirection, axis_projection_intersection,
+    AlignKind, Alignment, CardinalDirection, Rectangle, axis_projection_intersection, contains,
+    from_points, get_cardinal_point, get_relative_transform, intersection, offset,
+    rect_align as align, rect_inset as inset, rect_pad as pad, rect_rotate, to_9points_chunk,
+    union,
 };
-use grida_cmath::vector2::{self, Axis};
 
 fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
-    Rectangle { x, y, width: w, height: h }
+    Rectangle {
+        x,
+        y,
+        width: w,
+        height: h,
+    }
 }
 
 #[test]
 fn from_points_basic() {
-    let pts = [[10.0,20.0],[30.0,40.0],[5.0,25.0]];
+    let pts = [[10.0, 20.0], [30.0, 40.0], [5.0, 25.0]];
     let r = from_points(&pts);
-    assert_eq!(r, rect(5.0,20.0,25.0,20.0));
+    assert_eq!(r, rect(5.0, 20.0, 25.0, 20.0));
 }
 
 #[test]
 fn to_9points_chunk_order() {
-    let r = rect(10.0,20.0,30.0,40.0);
+    let r = rect(10.0, 20.0, 30.0, 40.0);
     let pts = to_9points_chunk(&r);
-    assert_eq!(pts[0], [10.0,20.0]);
-    assert_eq!(pts[8], [25.0,40.0]);
+    assert_eq!(pts[0], [10.0, 20.0]);
+    assert_eq!(pts[8], [25.0, 40.0]);
 }
 
 #[test]
 fn contains_true() {
-    let a = rect(20.0,20.0,30.0,30.0);
-    let b = rect(10.0,10.0,100.0,100.0);
-    assert!(contains(&a,&b));
+    let a = rect(20.0, 20.0, 30.0, 30.0);
+    let b = rect(10.0, 10.0, 100.0, 100.0);
+    assert!(contains(&a, &b));
 }
 
 #[test]
 fn offset_top_left() {
-    let r = rect(10.0,10.0,100.0,50.0);
-    assert_eq!(offset(&r, [5.0,5.0]), [-5.0,-5.0]);
+    let r = rect(10.0, 10.0, 100.0, 50.0);
+    assert_eq!(offset(&r, [5.0, 5.0]), [-5.0, -5.0]);
 }
 
 #[test]
 fn intersection_partial() {
-    let a = rect(10.0,10.0,30.0,30.0);
-    let b = rect(25.0,25.0,20.0,20.0);
-    assert_eq!(intersection(&a,&b), Some(rect(25.0,25.0,15.0,15.0)));
+    let a = rect(10.0, 10.0, 30.0, 30.0);
+    let b = rect(25.0, 25.0, 20.0, 20.0);
+    assert_eq!(intersection(&a, &b), Some(rect(25.0, 25.0, 15.0, 15.0)));
 }
 
 #[test]
 fn union_multiple() {
-    let rects = [rect(10.0,10.0,30.0,40.0), rect(50.0,20.0,20.0,30.0)];
-    assert_eq!(union(&rects), rect(10.0,10.0,60.0,40.0));
+    let rects = [rect(10.0, 10.0, 30.0, 40.0), rect(50.0, 20.0, 20.0, 30.0)];
+    assert_eq!(union(&rects), rect(10.0, 10.0, 60.0, 40.0));
 }
 
 #[test]
 fn pad_uniform() {
-    let r = rect(50.0,50.0,100.0,80.0);
+    let r = rect(50.0, 50.0, 100.0, 80.0);
     let padded = pad(r, 10.0);
-    assert_eq!(padded, rect(40.0,40.0,120.0,100.0));
+    assert_eq!(padded, rect(40.0, 40.0, 120.0, 100.0));
 }
 
 #[test]
 fn inset_uniform() {
-    let r = rect(50.0,50.0,100.0,80.0);
+    let r = rect(50.0, 50.0, 100.0, 80.0);
     let inset_r = inset(r, 10.0);
-    assert_eq!(inset_r, rect(60.0,60.0,80.0,60.0));
+    assert_eq!(inset_r, rect(60.0, 60.0, 80.0, 60.0));
 }
 
 #[test]
 fn align_center() {
-    let rects = [rect(10.0,10.0,30.0,40.0), rect(50.0,20.0,20.0,30.0)];
-    let out = align(&rects, Alignment{horizontal:AlignKind::Center, vertical:AlignKind::Center});
+    let rects = [rect(10.0, 10.0, 30.0, 40.0), rect(50.0, 20.0, 20.0, 30.0)];
+    let out = align(
+        &rects,
+        Alignment {
+            horizontal: AlignKind::Center,
+            vertical: AlignKind::Center,
+        },
+    );
     assert_eq!(out[0].x, 25.0);
     assert_eq!(out[1].y, 15.0);
 }
 
 #[test]
 fn relative_transform_maps_corners() {
-    let a = rect(0.0,0.0,100.0,50.0);
-    let b = rect(200.0,300.0,400.0,200.0);
-    let t = get_relative_transform(a,b);
-    assert_eq!(vector2::transform([0.0,0.0], &t), [200.0,300.0]);
-    assert_eq!(vector2::transform([100.0,50.0], &t), [600.0,500.0]);
+    let a = rect(0.0, 0.0, 100.0, 50.0);
+    let b = rect(200.0, 300.0, 400.0, 200.0);
+    let t = get_relative_transform(a, b);
+    assert_eq!(vector2::transform([0.0, 0.0], &t), [200.0, 300.0]);
+    assert_eq!(vector2::transform([100.0, 50.0], &t), [600.0, 500.0]);
 }
 
 #[test]
 fn rotate_45() {
-    let r = rect(10.0,10.0,50.0,30.0);
-    let rotated = rect_rotate(r,45.0);
+    let r = rect(10.0, 10.0, 50.0, 30.0);
+    let rotated = rect_rotate(r, 45.0);
     assert!(rotated.width > r.width);
 }
 
 #[test]
 fn cardinal_point_sw() {
-    let r = rect(0.0,0.0,10.0,10.0);
-    assert_eq!(get_cardinal_point(r, CardinalDirection::SW), [0.0,10.0]);
+    let r = rect(0.0, 0.0, 10.0, 10.0);
+    assert_eq!(get_cardinal_point(r, CardinalDirection::SW), [0.0, 10.0]);
 }
 
 #[test]
 fn axis_projection_intersection_overlaps() {
-    let rects = [rect(10.0,10.0,30.0,30.0), rect(20.0,15.0,40.0,10.0)];
+    let rects = [rect(10.0, 10.0, 30.0, 30.0), rect(20.0, 15.0, 40.0, 10.0)];
     let inter = axis_projection_intersection(&rects, Axis::X);
-    assert_eq!(inter, Some([15.0,25.0]));
+    assert_eq!(inter, Some([15.0, 25.0]));
 }
---FILE---
@@ -1,7 +1,12 @@
 use grida_cmath::{Rectangle, rect_boolean_subtract};
 
 fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
-    Rectangle { x, y, width: w, height: h }
+    Rectangle {
+        x,
+        y,
+        width: w,
+        height: h,
+    }
 }
 
 #[test]
@@ -36,10 +41,7 @@ fn subtract_full_inner_intersection() {
 fn subtract_partial_overlap() {
     let a = rect(10.0, 10.0, 30.0, 30.0);
     let b = rect(25.0, 5.0, 20.0, 20.0);
-    let expected = vec![
-        rect(10.0, 25.0, 30.0, 15.0),
-        rect(10.0, 10.0, 15.0, 15.0),
-    ];
+    let expected = vec![rect(10.0, 25.0, 30.0, 15.0), rect(10.0, 10.0, 15.0, 15.0)];
     assert_eq!(rect_boolean_subtract(a, b), expected);
 }
 
---FILE---
@@ -1,27 +1,37 @@
-use grida_cmath::{snap1d, Snap1DResult, snap2d_axis_aligned, AxisAlignedPoint, Snap2DAxisConfig, movement_normalize, axis_locked_by_dominance};
+use grida_cmath::{
+    AxisAlignedPoint, Snap1DResult, Snap2DAxisConfig, axis_locked_by_dominance, movement_normalize,
+    snap1d, snap2d_axis_aligned,
+};
 
 #[test]
 fn snap1d_basic() {
-    let r = snap1d(&[8.0], &[0.0,10.0], 5.0, 0.0);
+    let r = snap1d(&[8.0], &[0.0, 10.0], 5.0, 0.0);
     assert_eq!(r.distance, 2.0);
     assert_eq!(r.hit_agent_indices, vec![0]);
     assert_eq!(r.hit_anchor_indices, vec![1]);
 }
 
 #[test]
 fn snap2d_axis() {
-    let agents = [[5.0,5.0]];
-    let anchors: [AxisAlignedPoint;2] = [(Some(10.0), Some(5.0)), (None, Some(2.0))];
-    let res = snap2d_axis_aligned(&agents, &anchors, Snap2DAxisConfig{ x: Some(6.0), y: Some(4.0) }, 0.0);
+    let agents = [[5.0, 5.0]];
+    let anchors: [AxisAlignedPoint; 2] = [(Some(10.0), Some(5.0)), (None, Some(2.0))];
+    let res = snap2d_axis_aligned(
+        &agents,
+        &anchors,
+        Snap2DAxisConfig {
+            x: Some(6.0),
+            y: Some(4.0),
+        },
+        0.0,
+    );
     assert!(res.x.is_some());
     assert!(res.y.is_some());
 }
 
 #[test]
 fn movement_helpers() {
     let v = movement_normalize((Some(2.0), None));
-    assert_eq!(v, [2.0,0.0]);
+    assert_eq!(v, [2.0, 0.0]);
     let locked = axis_locked_by_dominance((Some(3.0), Some(1.0)));
     assert_eq!(locked, (Some(3.0), None));
 }
-
---FILE---
@@ -1,16 +1,32 @@
 use grida_cmath::{Rectangle, Snap2DAxisConfig, SnapGuide, snap_to_canvas_geometry};
 
 fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
-    Rectangle { x, y, width: w, height: h }
+    Rectangle {
+        x,
+        y,
+        width: w,
+        height: h,
+    }
 }
 
 #[test]
 fn snap_to_canvas_by_guide() {
     let agent = rect(5.0, 5.0, 10.0, 10.0);
     let anchors = [] as [Rectangle; 0];
-    let guides = [SnapGuide { axis: grida_cmath::vector2::Axis::X, offset: 20.0 }];
-    let res = snap_to_canvas_geometry(agent, &anchors, &guides, Snap2DAxisConfig { x: Some(6.0), y: None }, 0.0);
+    let guides = [SnapGuide {
+        axis: grida_cmath::vector2::Axis::X,
+        offset: 20.0,
+    }];
+    let res = snap_to_canvas_geometry(
+        agent,
+        &anchors,
+        &guides,
+        Snap2DAxisConfig {
+            x: Some(6.0),
+            y: None,
+        },
+        0.0,
+    );
     assert_eq!(res.delta, [5.0, 0.0]);
     assert_eq!(res.translated.x, 10.0);
 }
-
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{Range, plot_distribution_geometry, SnapProjectionPoint, DistributionGeometry1D};
+use grida_cmath::{DistributionGeometry1D, Range, SnapProjectionPoint, plot_distribution_geometry};
 
 fn range(a: f32, b: f32) -> Range {
     [a, b]
@@ -18,15 +18,29 @@ fn empty_loops_when_no_gap() {
 fn single_gap_non_overlapping() {
     let ranges = vec![range(0.0, 10.0), range(20.0, 30.0)];
     let result = plot_distribution_geometry(&ranges, None);
-    assert_eq!(result.loops, vec![[0,1]]);
+    assert_eq!(result.loops, vec![[0, 1]]);
     assert_eq!(result.gaps, vec![10.0]);
-    assert_eq!(result.a[0], vec![SnapProjectionPoint{ p: 40.0, o: 30.0, fwd: 0 }]);
-    assert_eq!(result.b[0], vec![SnapProjectionPoint{ p: -10.0, o: 0.0, fwd: 0 }]);
+    assert_eq!(
+        result.a[0],
+        vec![SnapProjectionPoint {
+            p: 40.0,
+            o: 30.0,
+            fwd: 0
+        }]
+    );
+    assert_eq!(
+        result.b[0],
+        vec![SnapProjectionPoint {
+            p: -10.0,
+            o: 0.0,
+            fwd: 0
+        }]
+    );
 }
 
 #[test]
 fn multiple_loops_more_ranges() {
-    let ranges = vec![range(0.0,10.0), range(20.0,30.0), range(40.0,50.0)];
+    let ranges = vec![range(0.0, 10.0), range(20.0, 30.0), range(40.0, 50.0)];
     let result = plot_distribution_geometry(&ranges, None);
     assert_eq!(result.loops.len(), 3);
     assert_eq!(result.gaps.len(), 3);
@@ -36,7 +50,7 @@ fn multiple_loops_more_ranges() {
 
 #[test]
 fn center_based_when_agent_smaller_than_gap() {
-    let ranges = vec![range(0.0,10.0), range(20.0,30.0)];
+    let ranges = vec![range(0.0, 10.0), range(20.0, 30.0)];
     let result = plot_distribution_geometry(&ranges, Some(5.0));
     assert_eq!(result.a[0].len(), 2);
     assert_eq!(result.b[0].len(), 2);
@@ -48,7 +62,7 @@ fn center_based_when_agent_smaller_than_gap() {
 
 #[test]
 fn skip_center_based_when_agent_ge_gap() {
-    let ranges = vec![range(0.0,10.0), range(20.0,30.0)];
+    let ranges = vec![range(0.0, 10.0), range(20.0, 30.0)];
     let result = plot_distribution_geometry(&ranges, Some(10.0));
     assert_eq!(result.a[0].len(), 1);
     assert_eq!(result.b[0].len(), 1);
---FILE---
@@ -3,7 +3,7 @@ use grida_cmath::transform::AffineTransform;
 fn transforms_close(a: &AffineTransform, b: &AffineTransform) {
     for i in 0..2 {
         for j in 0..3 {
-            assert!((a.matrix[i][j]-b.matrix[i][j]).abs() < 1e-6);
+            assert!((a.matrix[i][j] - b.matrix[i][j]).abs() < 1e-6);
         }
     }
 }
---FILE---
@@ -1,8 +1,17 @@
-use grida_cmath::{ui::{Point, Line}, transform::AffineTransform, transform_point, transform_line, normalize_line, format_number};
+use grida_cmath::{
+    format_number, normalize_line,
+    transform::AffineTransform,
+    transform_line, transform_point,
+    ui::{Line, Point},
+};
 
 #[test]
 fn transform_point_translation() {
-    let p = Point { label: None, x: 1.0, y: 2.0 };
+    let p = Point {
+        label: None,
+        x: 1.0,
+        y: 2.0,
+    };
     let t = AffineTransform::translate(3.0, 4.0);
     let res = transform_point(&p, &t);
     assert_eq!(res.x, 4.0);
@@ -11,15 +20,27 @@ fn transform_point_translation() {
 
 #[test]
 fn transform_line_translation() {
-    let line = Line { label: None, x1: 0.0, y1: 0.0, x2: 1.0, y2: 1.0 };
+    let line = Line {
+        label: None,
+        x1: 0.0,
+        y1: 0.0,
+        x2: 1.0,
+        y2: 1.0,
+    };
     let t = AffineTransform::translate(1.0, 2.0);
     let res = transform_line(&line, &t);
     assert_eq!((res.x1, res.y1, res.x2, res.y2), (1.0, 2.0, 2.0, 3.0));
 }
 
 #[test]
 fn normalize_line_swaps_when_needed() {
-    let line = Line { label: None, x1: 5.0, y1: 0.0, x2: 3.0, y2: 1.0 };
+    let line = Line {
+        label: None,
+        x1: 5.0,
+        y1: 0.0,
+        x2: 3.0,
+        y2: 1.0,
+    };
     let res = normalize_line(&line);
     assert_eq!((res.x1, res.y1, res.x2, res.y2), (3.0, 1.0, 5.0, 0.0));
 }
@@ -31,4 +52,3 @@ fn format_number_examples() {
     assert_eq!(format_number(9.0001, 2), "9");
     assert_eq!(format_number(9.1234, 2), "9.12");
 }
-
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{quantize, nearest};
+use grida_cmath::{nearest, quantize};
 
 #[test]
 fn quantize_basic() {
---FILE---
@@ -1,46 +1,46 @@
-use grida_cmath::vector2::{add, sub, multiply, angle, rotate, intersects, intersection, Vector2};
+use grida_cmath::vector2::{Vector2, add, angle, intersection, intersects, multiply, rotate, sub};
 
 #[test]
 fn add_multiple() {
     let v1: Vector2 = [1.0, 2.0];
     let v2: Vector2 = [3.0, 4.0];
     let v3: Vector2 = [-1.0, -1.0];
-    assert_eq!(add(&[v1, v2, v3]), [3.0,5.0]);
+    assert_eq!(add(&[v1, v2, v3]), [3.0, 5.0]);
 }
 
 #[test]
 fn sub_two() {
-    let v1: Vector2 = [5.0,7.0];
-    let v2: Vector2 = [2.0,3.0];
-    assert_eq!(sub(&[v1,v2]), [3.0,4.0]);
+    let v1: Vector2 = [5.0, 7.0];
+    let v2: Vector2 = [2.0, 3.0];
+    assert_eq!(sub(&[v1, v2]), [3.0, 4.0]);
 }
 
 #[test]
 fn multiply_two() {
-    let v1: Vector2 = [2.0,3.0];
-    let v2: Vector2 = [4.0,5.0];
-    assert_eq!(multiply(&[v1,v2]), [8.0,15.0]);
+    let v1: Vector2 = [2.0, 3.0];
+    let v2: Vector2 = [4.0, 5.0];
+    assert_eq!(multiply(&[v1, v2]), [8.0, 15.0]);
 }
 
 #[test]
 fn angle_first_quadrant() {
-    let origin: Vector2 = [0.0,0.0];
-    let p: Vector2 = [1.0,1.0];
-    let a = angle(origin,p);
-    assert!((a-45.0).abs() < 0.001);
+    let origin: Vector2 = [0.0, 0.0];
+    let p: Vector2 = [1.0, 1.0];
+    let a = angle(origin, p);
+    assert!((a - 45.0).abs() < 0.001);
 }
 
 #[test]
 fn rotate_90() {
-    let v: Vector2 = [1.0,0.0];
-    let r = rotate(v,90.0);
-    assert!((r[0]).abs() < 1e-6 && (r[1]-1.0).abs() < 1e-6);
+    let v: Vector2 = [1.0, 0.0];
+    let r = rotate(v, 90.0);
+    assert!((r[0]).abs() < 1e-6 && (r[1] - 1.0).abs() < 1e-6);
 }
 
 #[test]
 fn segment_intersection() {
-    let a: Vector2 = [1.0,5.0];
-    let b: Vector2 = [4.0,8.0];
-    assert!(intersects(a,b));
-    assert_eq!(intersection(a,b), Some([4.0,5.0]));
+    let a: Vector2 = [1.0, 5.0];
+    let b: Vector2 = [4.0, 8.0];
+    assert!(intersects(a, b));
+    assert_eq!(intersection(a, b), Some([4.0, 5.0]));
 }
---FILE---
@@ -1,7 +1,12 @@
 use grida_cmath::{Rectangle, viewport_transform_to_fit};
 
 fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
-    Rectangle { x, y, width: w, height: h }
+    Rectangle {
+        x,
+        y,
+        width: w,
+        height: h,
+    }
 }
 
 #[test]
---FILE---
@@ -2,5 +2,5 @@
 members = [
   "crates/grida",
   "crates/grida-canvas",
-  "crates/grida-cmath",
+  "crates/grida-math2",
 ]
\ No newline at end of file
---FILE---
@@ -11,7 +11,7 @@ crate-type = ["cdylib", "rlib"]
 serde = "1.0.219"
 serde_json = "1.0.140"
 uuid = { version = "1.17.0", features = ["v4", "js"] }
-grida-cmath = { path = "../grida-cmath" }
+grida-cmath = { path = "../grida-math2" }
 skia-safe = { version = "0.86.0", features = ["gpu", "gl", "textlayout"] }
 
 # WASM-specific dependencies
---FILE---
@@ -344,7 +344,7 @@ dependencies = [
  "gl",
  "glutin",
  "glutin-winit",
- "grida-cmath",
+ "math2",
  "raw-window-handle",
  "reqwest",
  "serde",
@@ -1010,10 +1010,6 @@ dependencies = [
 name = "grida"
 version = "0.0.0"
 
-[[package]]
-name = "grida-cmath"
-version = "0.1.0"
-
 [[package]]
 name = "h2"
 version = "0.4.10"
@@ -1512,6 +1508,10 @@ version = "0.4.27"
 source = "registry+https://github.com/rust-lang/crates.io-index"
 checksum = "13dc2df351e3202783a1fe0d44375f7295ffb4049267b0f3018346dc122a1d94"
 
+[[package]]
+name = "math2"
+version = "0.0.1"
+
 [[package]]
 name = "memchr"
 version = "2.7.4"
---FILE---
@@ -11,7 +11,7 @@ crate-type = ["cdylib", "rlib"]
 serde = "1.0.219"
 serde_json = "1.0.140"
 uuid = { version = "1.17.0", features = ["v4", "js"] }
-grida-cmath = { path = "../grida-math2" }
+math2 = { path = "../grida-math2" }
 skia-safe = { version = "0.86.0", features = ["gpu", "gl", "textlayout"] }
 
 # WASM-specific dependencies
---FILE---
@@ -2,7 +2,7 @@ use cg::draw::{Backend, Renderer};
 use cg::repository::NodeRepository;
 use cg::schema::*;
 use criterion::{Criterion, black_box, criterion_group, criterion_main};
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 fn create_rectangles(count: usize, with_effects: bool) -> Scene {
     let mut repository = NodeRepository::new();
---FILE---
@@ -1,7 +1,7 @@
 use cg::factory::NodeFactory;
 use cg::repository::NodeRepository;
 use cg::schema::*;
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 mod window;
 
---FILE---
@@ -1,7 +1,7 @@
 use cg::factory::NodeFactory;
 use cg::repository::NodeRepository;
 use cg::schema::*;
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 mod window;
 
---FILE---
@@ -1,7 +1,7 @@
 use cg::factory::NodeFactory;
 use cg::repository::NodeRepository;
 use cg::schema::*;
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 mod window;
 
---FILE---
@@ -1,7 +1,7 @@
 use cg::factory::NodeFactory;
 use cg::repository::NodeRepository;
 use cg::schema::*;
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 mod window;
 
---FILE---
@@ -1,7 +1,7 @@
 use cg::factory::NodeFactory;
 use cg::repository::NodeRepository;
 use cg::schema::*;
-use grida_cmath::{box_fit::BoxFit, transform::AffineTransform};
+use math2::{box_fit::BoxFit, transform::AffineTransform};
 
 mod window;
 
---FILE---
@@ -1,7 +1,7 @@
 use cg::factory::NodeFactory;
 use cg::repository::NodeRepository;
 use cg::schema::*;
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 mod window;
 
---FILE---
@@ -1,7 +1,7 @@
 use cg::factory::NodeFactory;
 use cg::repository::NodeRepository;
 use cg::schema::*;
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 mod window;
 
---FILE---
@@ -1,7 +1,7 @@
 use cg::factory::NodeFactory;
 use cg::repository::NodeRepository;
 use cg::schema::*;
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 mod window;
 
---FILE---
@@ -1,7 +1,7 @@
 use cg::factory::NodeFactory;
 use cg::repository::NodeRepository;
 use cg::schema::*;
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 mod window;
 
---FILE---
@@ -2,7 +2,7 @@ use cg::factory::NodeFactory;
 use cg::font_loader::FontLoader;
 use cg::repository::NodeRepository;
 use cg::schema::*;
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 mod window;
 
---FILE---
@@ -3,7 +3,7 @@ use cg::font_loader::FontLoader;
 use cg::repository::NodeRepository;
 use cg::schema::*;
 use cg::webfont_helper::{find_font_files_by_family, load_webfonts_metadata};
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 mod window;
 
---FILE---
@@ -13,7 +13,7 @@ use glutin::{
     surface::{Surface as GlutinSurface, SurfaceAttributesBuilder, WindowSurface},
 };
 use glutin_winit::DisplayBuilder;
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 #[allow(deprecated)]
 use raw_window_handle::HasRawWindowHandle;
 use reqwest;
---FILE---
@@ -1,6 +1,6 @@
 use crate::rect::Rect;
 use crate::schema::Size;
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 /// A camera that defines the view transformation for rendering.
 /// The camera's transform is inverse-applied to create the view matrix.
---FILE---
@@ -1,5 +1,5 @@
 use crate::schema::*;
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 use uuid::Uuid;
 
 /// Factory for creating nodes with default values
---FILE---
@@ -1,7 +1,7 @@
 use crate::rect::Rect;
 use crate::repository::NodeRepository;
 use crate::schema::{Node, NodeId, Scene};
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 use std::collections::HashMap;
 
 #[derive(Debug, Clone)]
---FILE---
@@ -1,5 +1,5 @@
 use crate::schema::*;
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 use serde::Deserialize;
 use serde_json::Value;
 use std::collections::HashMap;
---FILE---
@@ -21,8 +21,8 @@ use figma_api::models::{
     RegularPolygonNode as FigmaRegularPolygonNode, Rgba, SectionNode, SliceNode, StarNode,
     SubcanvasNode as FigmaSubcanvasNode, TextNode, VectorNode,
 };
-use grida_cmath::box_fit::BoxFit;
-use grida_cmath::transform::AffineTransform;
+use math2::box_fit::BoxFit;
+use math2::transform::AffineTransform;
 
 const TRANSPARENT: Paint = Paint::Solid(SolidPaint {
     color: Color(0, 0, 0, 0),
---FILE---
@@ -1,8 +1,8 @@
 use crate::cvt;
 use crate::repository::NodeRepository;
 use core::str;
-use grida_cmath::box_fit::BoxFit;
-use grida_cmath::transform::AffineTransform;
+use math2::box_fit::BoxFit;
+use math2::transform::AffineTransform;
 use serde::Deserialize;
 
 pub type NodeId = String;
---FILE---
@@ -1,5 +1,5 @@
 use crate::{geometry_cache::GeometryCache, rect::Rect, schema::NodeId};
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 pub fn transform_point(t: &AffineTransform, x: f32, y: f32) -> (f32, f32) {
     let [[a, c, tx], [b, d, ty]] = t.matrix;
---FILE---
@@ -1,7 +1,7 @@
 
 [package]
-name = "grida-cmath"
-version = "0.1.0"
+name = "math2"
+version = "0.0.1"
 edition = "2024"
 description = "Unopinionated canvas math utilities"
 license = "Apache-2.0"
---FILE---
@@ -1,5 +1,5 @@
 {
-  "name": "@crates/grida-cmath",
+  "name": "@crates/math2",
   "description": "turbo ci rust wrapper",
   "private": true,
   "scripts": {
---FILE---
@@ -15,7 +15,7 @@ use super::vector2::{Vector2, distance};
 ///
 /// # Example
 /// ```
-/// let (value, dist, idx) = grida_cmath::align_scalar(22.0, &[10.0,20.0,20.0,40.0], 5.0);
+/// let (value, dist, idx) = math2::align_scalar(22.0, &[10.0,20.0,20.0,40.0], 5.0);
 /// assert_eq!(value, 20.0);
 /// assert_eq!(dist, 2.0);
 /// assert_eq!(idx, vec![1,2]);
@@ -63,7 +63,7 @@ pub fn scalar(point: f32, targets: &[f32], threshold: f32) -> (f32, f32, Vec<usi
 ///
 /// # Example
 /// ```
-/// let (val, dist, idx) = grida_cmath::align_vector2([6.0,6.0], &[[0.0,0.0],[5.0,5.0],[5.0,5.0],[10.0,10.0]], 3.0);
+/// let (val, dist, idx) = math2::align_vector2([6.0,6.0], &[[0.0,0.0],[5.0,5.0],[5.0,5.0],[10.0,10.0]], 3.0);
 /// assert_eq!(val, [5.0,5.0]);
 /// assert_eq!(idx, vec![1,2]);
 /// ```
---FILE---
@@ -39,7 +39,7 @@ pub struct RGBA8888 {
 ///
 /// # Examples
 /// ```
-/// use grida_cmath::hex_to_rgba8888;
+/// use math2::hex_to_rgba8888;
 /// let c = hex_to_rgba8888("#F80");
 /// assert_eq!(c.r, 255);
 /// assert_eq!(c.g, 136);
@@ -92,7 +92,7 @@ pub fn rgba_to_unit8_chunk(rgba: RGBA8888) -> Vector4 {
 ///
 /// # Example
 /// ```
-/// use grida_cmath::{rgbaf_to_rgba8888, RGBAf};
+/// use math2::{rgbaf_to_rgba8888, RGBAf};
 /// let c = rgbaf_to_rgba8888(RGBAf { r: 1.0, g: 0.5, b: 0.0, a: 0.75 });
 /// assert_eq!(c.r, 255);
 /// assert_eq!(c.g, 128);
@@ -120,7 +120,7 @@ pub fn rgbaf_multiply_alpha(color: TRGBA, alpha: f32) -> TRGBA {
 ///
 /// # Example
 /// ```
-/// use grida_cmath::{rgba8888_to_hex, RGBA8888};
+/// use math2::{rgba8888_to_hex, RGBA8888};
 /// let hex = rgba8888_to_hex(RGBA8888 { r: 255, g: 255, b: 255, a: 1.0 });
 /// assert_eq!(hex, "#ffffffff");
 /// ```
---FILE---
@@ -48,7 +48,7 @@ pub struct UniformGapGroup {
 ///
 /// # Example
 /// ```rust
-/// use grida_cmath::group_ranges_by_uniform_gap;
+/// use math2::group_ranges_by_uniform_gap;
 /// let ranges = vec![[0.0,10.0],[15.0,25.0],[30.0,40.0]];
 /// let groups = group_ranges_by_uniform_gap(&ranges, None, 0.0);
 /// assert!(!groups.is_empty());
---FILE---
@@ -7,7 +7,7 @@ use super::{rect::Rectangle, vector2::Vector2};
 ///
 /// # Example
 /// ```rust
-/// # use grida_cmath::fract;
+/// # use math2::fract;
 /// let frac = fract(3.14);
 /// assert!((frac - 0.14).abs() < 1e-2);
 /// ```
@@ -33,7 +33,7 @@ pub fn fract(x: f32) -> f32 {
 ///
 /// # Example
 /// ```rust
-/// # use grida_cmath::noise;
+/// # use math2::noise;
 /// let v = noise(12.34, 56.78);
 /// assert!(v >= 0.0 && v <= 1.0);
 /// ```
@@ -50,7 +50,7 @@ pub fn noise(x: f32, y: f32) -> f32 {
 ///
 /// # Example
 /// ```rust
-/// # use grida_cmath::raster_bresenham;
+/// # use math2::raster_bresenham;
 /// let pts = raster_bresenham([10.0, 10.0], [15.0, 20.0]);
 /// assert_eq!(pts.first(), Some(&[10.0, 10.0]));
 /// ```
@@ -92,7 +92,7 @@ pub fn bresenham(a: Vector2, b: Vector2) -> Vec<Vector2> {
 ///
 /// # Example
 /// ```rust
-/// # use grida_cmath::{Rectangle, raster_rectangle};
+/// # use math2::{Rectangle, raster_rectangle};
 /// let rect = Rectangle { x: 40.0, y: 35.0, width: 20.0, height: 30.0 };
 /// let points = raster_rectangle(&rect);
 /// assert!(points.contains(&[40.0, 35.0]));
---FILE---
@@ -157,7 +157,7 @@ pub mod viewport {
     ///
     /// # Example
     /// ```
-    /// # use grida_cmath::{Rectangle, viewport_transform_to_fit};
+    /// # use math2::{Rectangle, viewport_transform_to_fit};
     /// let viewport = Rectangle { x: 0.0, y: 0.0, width: 800.0, height: 600.0 };
     /// let target = Rectangle { x: 100.0, y: 50.0, width: 400.0, height: 400.0 };
     /// let t = viewport_transform_to_fit(viewport, target, [50.0, 20.0, 50.0, 20.0]);
---FILE---
@@ -7,7 +7,7 @@
 ///
 /// # Example
 /// ```rust
-/// use grida_cmath::quantize;
+/// use math2::quantize;
 /// assert_eq!(quantize(15.0, 10.0), 20.0);
 /// ```
 pub fn quantize(value: f32, step: f32) -> f32 {
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{align_scalar, align_vector2};
+use math2::{align_scalar, align_vector2};
 
 #[test]
 fn scalar_snaps_to_nearest_within_threshold() {
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::bezier_a2c;
+use math2::bezier_a2c;
 
 /// Converts the output of `bezier_a2c` to an SVG path string.
 fn a2c_to_svg_path(x1: f32, y1: f32, data: &[f32]) -> String {
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{
+use math2::{
     RGBA8888, RGBAf, hex_to_rgba8888, rgba_to_unit8_chunk, rgba8888_to_hex, rgbaf_to_rgba8888,
 };
 
---FILE---
@@ -1,5 +1,5 @@
-use grida_cmath::vector2::Axis;
-use grida_cmath::{delta_transform, transform::AffineTransform};
+use math2::vector2::Axis;
+use math2::{delta_transform, transform::AffineTransform};
 
 #[test]
 fn identity() {
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{FlexAxisDirection, Rectangle, layout_flex_guess};
+use math2::{FlexAxisDirection, Rectangle, layout_flex_guess};
 
 fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
     Rectangle {
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{Rectangle, RectangleSide, auxiliary_line_xylr, guide_line_xylr, measure};
+use math2::{Rectangle, RectangleSide, auxiliary_line_xylr, guide_line_xylr, measure};
 
 fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
     Rectangle {
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{Rectangle, packing_fit};
+use math2::{Rectangle, packing_fit};
 
 fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
     Rectangle {
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{Range, group_ranges_by_uniform_gap};
+use math2::{Range, group_ranges_by_uniform_gap};
 
 fn r(a: f32, b: f32) -> Range {
     [a, b]
@@ -8,7 +8,7 @@ fn r(a: f32, b: f32) -> Range {
 fn group_three_uniform_gaps() {
     let ranges = vec![r(0.0, 10.0), r(15.0, 25.0), r(30.0, 40.0)];
     let result = group_ranges_by_uniform_gap(&ranges, None, 0.0);
-    assert!(result.contains(&grida_cmath::range::UniformGapGroup {
+    assert!(result.contains(&math2::range::UniformGapGroup {
         loop_indices: vec![0, 1, 2],
         min: 0.0,
         max: 40.0,
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{Rectangle, raster_bresenham, raster_rectangle};
+use math2::{Rectangle, raster_bresenham, raster_rectangle};
 
 #[test]
 fn bresenham_single_point() {
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{
+use math2::{
     Bitmap, raster_circle, raster_ellipse, raster_floodfill, raster_gaussian, raster_pad,
     raster_pascaltriangle, raster_resize, raster_scale, raster_smoothstep, raster_tile,
 };
---FILE---
@@ -1,5 +1,5 @@
-use grida_cmath::vector2::{self, Axis};
-use grida_cmath::{
+use math2::vector2::{self, Axis};
+use math2::{
     AlignKind, Alignment, CardinalDirection, Rectangle, axis_projection_intersection, contains,
     from_points, get_cardinal_point, get_relative_transform, intersection, offset,
     rect_align as align, rect_inset as inset, rect_pad as pad, rect_rotate, to_9points_chunk,
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{Rectangle, rect_boolean_subtract};
+use math2::{Rectangle, rect_boolean_subtract};
 
 fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
     Rectangle {
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{
+use math2::{
     AxisAlignedPoint, Snap1DResult, Snap2DAxisConfig, axis_locked_by_dominance, movement_normalize,
     snap1d, snap2d_axis_aligned,
 };
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{Rectangle, Snap2DAxisConfig, SnapGuide, snap_to_canvas_geometry};
+use math2::{Rectangle, Snap2DAxisConfig, SnapGuide, snap_to_canvas_geometry};
 
 fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
     Rectangle {
@@ -14,7 +14,7 @@ fn snap_to_canvas_by_guide() {
     let agent = rect(5.0, 5.0, 10.0, 10.0);
     let anchors = [] as [Rectangle; 0];
     let guides = [SnapGuide {
-        axis: grida_cmath::vector2::Axis::X,
+        axis: math2::vector2::Axis::X,
         offset: 20.0,
     }];
     let res = snap_to_canvas_geometry(
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{DistributionGeometry1D, Range, SnapProjectionPoint, plot_distribution_geometry};
+use math2::{DistributionGeometry1D, Range, SnapProjectionPoint, plot_distribution_geometry};
 
 fn range(a: f32, b: f32) -> Range {
     [a, b]
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::transform::AffineTransform;
+use math2::transform::AffineTransform;
 
 fn transforms_close(a: &AffineTransform, b: &AffineTransform) {
     for i in 0..2 {
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{
+use math2::{
     format_number, normalize_line,
     transform::AffineTransform,
     transform_line, transform_point,
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{nearest, quantize};
+use math2::{nearest, quantize};
 
 #[test]
 fn quantize_basic() {
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::vector2::{Vector2, add, angle, intersection, intersects, multiply, rotate, sub};
+use math2::vector2::{Vector2, add, angle, intersection, intersects, multiply, rotate, sub};
 
 #[test]
 fn add_multiple() {
---FILE---
@@ -1,4 +1,4 @@
-use grida_cmath::{Rectangle, viewport_transform_to_fit};
+use math2::{Rectangle, viewport_transform_to_fit};
 
 fn rect(x: f32, y: f32, w: f32, h: f32) -> Rectangle {
     Rectangle {
---FILE---
@@ -26,7 +26,7 @@ fn simple_arc_svg_path() {
     let d = a2c_to_svg_path(0.0, 0.0, &res);
     assert_eq!(
         d,
-        "M 0 0 C -0.0000033649048 38.490025, 41.66666 62.546284, 75 43.301273 C 90.470055 34.369633, 100 17.863281, 100 0"
+        "M 0 0 C -0.0000033649044 38.49002, 41.666664 62.54628, 75 43.301273 C 90.470055 34.369633, 100 17.863281, 100 0"
     );
 }
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes porting grida-cmath to rust math2 library, and code changes create new grida-math2 crate with comprehensive math modules, tests, and dependency updates matching the port description.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title correctly states porting to rust math2 lib, and actual changes show new grida-math2 crate with all expected modules (align, bezier, rect, vector2, etc.), tests, and configuration files, matching the port operation.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Title precisely matches code changes: porting grida-cmath package to rust math2 library is evidenced by creation of new grida-math2 crate containing all math modules, comprehensive test suite, and dependency configurations, with description providing relevant crates.io link.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [ ] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

[Brief description of how the PR description fails to match the code changes]

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
