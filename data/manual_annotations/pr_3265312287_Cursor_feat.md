# PR Annotation: 3265312287

## 📊 PR Metadata

- **PR ID:** 3265312287
- **PR Number:** #822
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/wieslawsoltes/Dock/pull/822

## 📈 Code Change Statistics

- **Files Changed:** 37
  - Source files: 32
  - Test files: 0
  - Doc files: 4
  - Config files: 1
- **Lines:** +1220 / -218 (total churn: 1438)
- **File types:** .cs:21|.axaml:9|.md:4|.gitignore:1|.props:1

---

## 📝 PR Title

```
Observe selected tab item container lifetime for updates
```

## 📄 PR Description (Body)

```
This pull request contains changes made by a Background Agent.

Branch: cursor/observe-selected-tab-item-container-lifetime-for-updates-686b
```

---

## 📁 Files Changed

src/Dock.Avalonia/Internal/ItemDragHelper.cs|src/Dock.Avalonia/Controls/DockControl.axaml.cs|src/Dock.Avalonia/Internal/DockControlState.cs|src/Dock.Avalonia/Controls/DocumentTabStripItem.axaml.cs|src/Dock.Avalonia/Controls/ToolTabStripItem.axaml.cs|src/Dock.Avalonia.Themes.Fluent/Controls/ToolTabStrip.axaml|.gitignore|docs/dock-debug-overlay.md|docs/dock-reactiveui.md|docs/dock-reference.md|docs/dock-root-dock-debug.md|samples/DockReactiveUIRoutingSample/ViewModels/DockFactory.cs|samples/DockReactiveUIRoutingSample/ViewModels/DocumentViewModel.cs|samples/DockReactiveUIRoutingSample/ViewModels/ToolViewModel.cs|samples/DockReactiveUIRoutingSample/Views/Documents/DocumentView.axaml|samples/DockReactiveUIRoutingSample/Views/Tools/ToolView.axaml|src/Dock.Avalonia.Diagnostics/Controls/RootDockDebug.axaml|src/Dock.Avalonia.Diagnostics/Controls/RootDockDebug.axaml.cs|src/Dock.Avalonia.Themes.Fluent/Controls/ControlStrings.axaml|src/Dock.Avalonia/Controls/DockTargetBase.cs|src/Dock.Avalonia/Controls/HostWindow.axaml.cs|src/Dock.Avalonia/Controls/IDockTarget.cs|src/Dock.Avalonia/Diagnostics/DockDiagnosticEvents.cs|src/Dock.Avalonia/Internal/AdornerHelper.cs|src/Dock.Avalonia.Themes.Fluent/Controls/DocumentTabStrip.axaml|src/Dock.Avalonia/Converters/BorderFillMarginConverter.cs|src/Dock.Avalonia/Controls/DocumentTabStrip.axaml.cs|src/Dock.Avalonia/Controls/ToolChromeControl.axaml.cs|src/Dock.Avalonia/Internal/WindowDragHelper.cs|src/Dock.Model/DockManager.cs|src/Dock.Avalonia.Themes.Fluent/Controls/DocumentControl.axaml|src/Dock.Avalonia.Themes.Fluent/Controls/DocumentTabStripItem.axaml|src/Dock.Avalonia.Themes.Fluent/Controls/ToolTabStripItem.axaml|src/Dock.Avalonia/Controls/DocumentControl.axaml.cs|src/Dock.Avalonia/Controls/ToolTabStrip.axaml.cs|Directory.Build.props|packages-microsoft-prod.deb

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,392 @@
+// Copyright (c) Wiesław Šoltés. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for details.
+using System;
+using System.Collections;
+using Avalonia;
+using Avalonia.Controls;
+using Avalonia.Controls.Primitives;
+using Avalonia.Input;
+using Avalonia.Interactivity;
+using Avalonia.Media.Transformation;
+using Dock.Model.Core;
+using Dock.Settings;
+using Orientation = Avalonia.Layout.Orientation;
+
+namespace Dock.Avalonia.Internal;
+
+internal class ItemDragHelper
+{
+    private readonly Control _owner;
+    private readonly Func<ItemsControl?> _getItemsControl;
+    private readonly Func<Orientation> _getOrientation;
+    private readonly Func<double> _getHorizontalDragThreshold;
+    private readonly Func<double> _getVerticalDragThreshold;
+    private readonly Action<PointerEventArgs>? _dragOutside;
+
+    private bool _enableDrag;
+    private bool _dragStarted;
+    private Point _start;
+    private int _draggedIndex;
+    private int _targetIndex;
+    private ItemsControl? _itemsControl;
+    private Control? _draggedContainer;
+    private bool _captured;
+
+    public ItemDragHelper(
+        Control owner,
+        Func<ItemsControl?> getItemsControl,
+        Func<Orientation> getOrientation,
+        Func<double>? getHorizontalDragThreshold = null,
+        Func<double>? getVerticalDragThreshold = null,
+        Action<PointerEventArgs>? dragOutside = null)
+    {
+        _owner = owner;
+        _getItemsControl = getItemsControl;
+        _getOrientation = getOrientation;
+        _getHorizontalDragThreshold = getHorizontalDragThreshold ?? (() => DockSettings.MinimumHorizontalDragDistance);
+        _getVerticalDragThreshold = getVerticalDragThreshold ?? (() => DockSettings.MinimumVerticalDragDistance);
+        _dragOutside = dragOutside;
+    }
+
+    public void Attach()
+    {
+        _owner.AddHandler(InputElement.PointerReleasedEvent, PointerReleased, RoutingStrategies.Tunnel);
+        _owner.AddHandler(InputElement.PointerPressedEvent, PointerPressed, RoutingStrategies.Tunnel);
+        _owner.AddHandler(InputElement.PointerMovedEvent, PointerMoved, RoutingStrategies.Tunnel);
+        _owner.AddHandler(InputElement.PointerCaptureLostEvent, PointerCaptureLost, RoutingStrategies.Tunnel);
+    }
+
+    public void Detach()
+    {
+        _owner.RemoveHandler(InputElement.PointerReleasedEvent, PointerReleased);
+        _owner.RemoveHandler(InputElement.PointerPressedEvent, PointerPressed);
+        _owner.RemoveHandler(InputElement.PointerMovedEvent, PointerMoved);
+        _owner.RemoveHandler(InputElement.PointerCaptureLostEvent, PointerCaptureLost);
+    }
+
+    private void PointerPressed(object? sender, PointerPressedEventArgs e)
+    {
+        var properties = e.GetCurrentPoint(_owner).Properties;
+        if (properties.IsLeftButtonPressed && _getItemsControl() is { } itemsControl)
+        {
+            _enableDrag = true;
+            _dragStarted = false;
+            _start = e.GetPosition(itemsControl);
+            _draggedIndex = -1;
+            _targetIndex = -1;
+            _itemsControl = itemsControl;
+            _draggedContainer = _owner;
+
+            if (_draggedContainer is not null)
+            {
+                SetDraggingPseudoClasses(_draggedContainer, true);
+            }
+
+            AddTransforms(_itemsControl);
+
+            _captured = true;
+        }
+    }
+
+    private void PointerReleased(object? sender, PointerReleasedEventArgs e)
+    {
+        if (_captured)
+        {
+            if (e.InitialPressMouseButton == MouseButton.Left)
+            {
+                Released();
+            }
+
+            _captured = false;
+        }
+    }
+
+    private void PointerCaptureLost(object? sender, PointerCaptureLostEventArgs e)
+    {
+        Released();
+        _captured = false;
+    }
+
+    private void Released()
+    {
+        if (!_enableDrag)
+        {
+            return;
+        }
+
+        RemoveTransforms(_itemsControl);
+
+        if (_itemsControl is not null)
+        {
+            foreach (var control in _itemsControl.GetRealizedContainers())
+            {
+                SetDraggingPseudoClasses(control, true);
+            }
+        }
+
+        if (_dragStarted)
+        {
+            if (_draggedIndex >= 0 && _targetIndex >= 0 && _draggedIndex != _targetIndex)
+            {
+                MoveDraggedItem(_itemsControl, _draggedIndex, _targetIndex);
+            }
+        }
+
+        if (_itemsControl is not null)
+        {
+            foreach (var control in _itemsControl.GetRealizedContainers())
+            {
+                SetDraggingPseudoClasses(control, false);
+            }
+        }
+
+        if (_draggedContainer is not null)
+        {
+            SetDraggingPseudoClasses(_draggedContainer, false);
+        }
+
+        _draggedIndex = -1;
+        _targetIndex = -1;
+        _enableDrag = false;
+        _dragStarted = false;
+        _itemsControl = null;
+
+        _draggedContainer = null;
+    }
+
+    private void AddTransforms(ItemsControl? itemsControl)
+    {
+        if (itemsControl?.Items is null)
+        {
+            return;
+        }
+
+        var i = 0;
+        foreach (var _ in itemsControl.Items)
+        {
+            var container = itemsControl.ContainerFromIndex(i);
+            if (container is not null)
+            {
+                SetTranslateTransform(container, 0, 0);
+            }
+
+            i++;
+        }
+    }
+
+    private void RemoveTransforms(ItemsControl? itemsControl)
+    {
+        if (itemsControl?.Items is null)
+        {
+            return;
+        }
+
+        var i = 0;
+        foreach (var _ in itemsControl.Items)
+        {
+            var container = itemsControl.ContainerFromIndex(i);
+            if (container is not null)
+            {
+                SetTranslateTransform(container, 0, 0);
+            }
+
+            i++;
+        }
+    }
+
+    private void MoveDraggedItem(ItemsControl? itemsControl, int draggedIndex, int targetIndex)
+    {
+        if (itemsControl is null || draggedIndex == targetIndex)
+        {
+            return;
+        }
+
+        if (itemsControl.ContainerFromIndex(draggedIndex) is { } dragged &&
+            itemsControl.ContainerFromIndex(targetIndex) is { } target &&
+            dragged.DataContext is IDockable draggedDockable &&
+            target.DataContext is IDockable targetDockable &&
+            draggedDockable.Owner is IDock { Factory: { } factory } dock)
+        {
+            factory.MoveDockable(dock, draggedDockable, targetDockable);
+
+            if (itemsControl is SelectingItemsControl selectingItemsControl)
+            {
+                selectingItemsControl.SelectedIndex = targetIndex;
+            }
+
+            return;
+        }
+
+        if (itemsControl.ItemsSource is IList itemsSource)
+        {
+            var draggedItem = itemsSource[draggedIndex];
+            itemsSource.RemoveAt(draggedIndex);
+            itemsSource.Insert(targetIndex, draggedItem);
+
+            if (itemsControl is SelectingItemsControl selectingItemsControl)
+            {
+                selectingItemsControl.SelectedIndex = targetIndex;
+            }
+        }
+        else if (itemsControl.Items is { IsReadOnly: false } itemCollection)
+        {
+            var draggedItem = itemCollection[draggedIndex];
+            itemCollection.RemoveAt(draggedIndex);
+            itemCollection.Insert(targetIndex, draggedItem);
+
+            if (itemsControl is SelectingItemsControl selectingItemsControl)
+            {
+                selectingItemsControl.SelectedIndex = targetIndex;
+            }
+        }
+    }
+
+    private void PointerMoved(object? sender, PointerEventArgs e)
+    {
+        var properties = e.GetCurrentPoint(_owner).Properties;
+        if (_captured && properties.IsLeftButtonPressed)
+        {
+            if (_itemsControl?.Items is null || _draggedContainer?.RenderTransform is null || !_enableDrag)
+            {
+                return;
+            }
+
+            var position = e.GetPosition(_itemsControl);
+            if (!new Rect(_itemsControl.Bounds.Size).Contains(position))
+            {
+                _dragStarted = false;
+                Released();
+                _captured = false;
+                _dragOutside?.Invoke(e);
+                return;
+            }
+
+            var orientation = _getOrientation();
+            var delta = orientation == Orientation.Horizontal ? position.X - _start.X : position.Y - _start.Y;
+
+            if (!_dragStarted)
+            {
+                var diff = _start - position;
+                var horizontalDragThreshold = _getHorizontalDragThreshold();
+                var verticalDragThreshold = _getVerticalDragThreshold();
+
+                if (orientation == Orientation.Horizontal)
+                {
+                    if (Math.Abs(diff.X) > horizontalDragThreshold)
+                    {
+                        _dragStarted = true;
+                    }
+                    else
+                    {
+                        return;
+                    }
+                }
+                else
+                {
+                    if (Math.Abs(diff.Y) > verticalDragThreshold)
+                    {
+                        _dragStarted = true;
+                    }
+                    else
+                    {
+                        return;
+                    }
+                }
+            }
+
+            if (orientation == Orientation.Horizontal)
+            {
+                SetTranslateTransform(_draggedContainer, delta, 0);
+            }
+            else
+            {
+                SetTranslateTransform(_draggedContainer, 0, delta);
+            }
+
+            _draggedIndex = _itemsControl.IndexFromContainer(_draggedContainer);
+            _targetIndex = -1;
+
+            var draggedBounds = _draggedContainer.Bounds;
+            var draggedStart = orientation == Orientation.Horizontal ? draggedBounds.X : draggedBounds.Y;
+            var draggedDeltaStart = orientation == Orientation.Horizontal
+                ? draggedBounds.X + delta
+                : draggedBounds.Y + delta;
+            var draggedDeltaEnd = orientation == Orientation.Horizontal
+                ? draggedBounds.X + delta + draggedBounds.Width
+                : draggedBounds.Y + delta + draggedBounds.Height;
+
+            var i = 0;
+            foreach (var _ in _itemsControl.Items)
+            {
+                var targetContainer = _itemsControl.ContainerFromIndex(i);
+                if (targetContainer?.RenderTransform is null || ReferenceEquals(targetContainer, _draggedContainer))
+                {
+                    i++;
+                    continue;
+                }
+
+                var targetBounds = targetContainer.Bounds;
+                var targetStart = orientation == Orientation.Horizontal ? targetBounds.X : targetBounds.Y;
+                var targetMid = orientation == Orientation.Horizontal
+                    ? targetBounds.X + targetBounds.Width / 2
+                    : targetBounds.Y + targetBounds.Height / 2;
+                var targetIndex = _itemsControl.IndexFromContainer(targetContainer);
+
+                if (targetStart > draggedStart && draggedDeltaEnd >= targetMid)
+                {
+                    if (orientation == Orientation.Horizontal)
+                    {
+                        SetTranslateTransform(targetContainer, -draggedBounds.Width, 0);
+                    }
+                    else
+                    {
+                        SetTranslateTransform(targetContainer, 0, -draggedBounds.Height);
+                    }
+
+                    _targetIndex = _targetIndex == -1 ? targetIndex :
+                        targetIndex > _targetIndex ? targetIndex : _targetIndex;
+                }
+                else if (targetStart < draggedStart && draggedDeltaStart <= targetMid)
+                {
+                    if (orientation == Orientation.Horizontal)
+                    {
+                        SetTranslateTransform(targetContainer, draggedBounds.Width, 0);
+                    }
+                    else
+                    {
+                        SetTranslateTransform(targetContainer, 0, draggedBounds.Height);
+                    }
+
+                    _targetIndex = _targetIndex == -1 ? targetIndex :
+                        targetIndex < _targetIndex ? targetIndex : _targetIndex;
+                }
+                else
+                {
+                    SetTranslateTransform(targetContainer, 0, 0);
+                }
+
+                i++;
+            }
+        }
+    }
+
+    private void SetDraggingPseudoClasses(Control control, bool isDragging)
+    {
+        if (isDragging)
+        {
+            ((IPseudoClasses)control.Classes).Add(":dragging");
+        }
+        else
+        {
+            ((IPseudoClasses)control.Classes).Remove(":dragging");
+        }
+    }
+
+    private void SetTranslateTransform(Control control, double x, double y)
+    {
+        var transformBuilder = new TransformOperations.Builder(1);
+        transformBuilder.AppendTranslate(x, y);
+        control.RenderTransform = transformBuilder.Build();
+    }
+}
+
---FILE---
@@ -296,6 +296,17 @@ private bool ShouldIgnorePressedForWindowDrag(PointerPressedEventArgs e)
                && tabStrip.DataContext is Dock.Model.Core.IDock { CanCloseLastDockable: false };
     }
 
+    private static bool ShouldIgnorePressedForItemDrag(PointerPressedEventArgs e)
+    {
+        if (e.Source is not Control source)
+        {
+            return false;
+        }
+
+        return source.FindAncestorOfType<DocumentTabStripItem>() is not null ||
+               source.FindAncestorOfType<ToolTabStripItem>() is not null;
+    }
+
     private void PressedHandler(object? sender, PointerPressedEventArgs e)
     {
         if (!e.GetCurrentPoint(this).Properties.IsLeftButtonPressed)
@@ -308,7 +319,7 @@ private void PressedHandler(object? sender, PointerPressedEventArgs e)
             return;
         }
 
-        if (ShouldIgnorePressedForWindowDrag(e))
+        if (ShouldIgnorePressedForWindowDrag(e) || ShouldIgnorePressedForItemDrag(e))
         {
             return;
         }
---FILE---
@@ -59,6 +59,35 @@ public DockControlState(IDockManager dockManager, IDragOffsetCalculator dragOffs
         DragOffsetCalculator = dragOffsetCalculator;
     }
 
+    public void StartDrag(Control dragControl, Point point, DockControl activeDockControl)
+    {
+        if (!dragControl.GetValue(DockProperties.IsDragEnabledProperty))
+        {
+            return;
+        }
+
+        if (dragControl.DataContext is IDockable { CanDrag: false })
+        {
+            return;
+        }
+
+        _context.Start(dragControl, point);
+        DropControl = null;
+        activeDockControl.IsDraggingDock = true;
+
+        if (dragControl.DataContext is IDockable targetDockable)
+        {
+            DockHelpers.ShowWindows(targetDockable);
+            var sp = activeDockControl.PointToScreen(point);
+            _context.DragOffset = DragOffsetCalculator.CalculateOffset(
+                dragControl,
+                activeDockControl,
+                point);
+            _dragPreviewHelper.Show(targetDockable, sp, _context.DragOffset);
+            _context.DoDragDrop = true;
+        }
+    }
+
     private void Enter(Point point, DragAction dragAction, Visual relativeTo)
     {
         var isLocalValid = ValidateLocal(point, DockOperation.Fill, dragAction, relativeTo);
---FILE---
@@ -7,7 +7,10 @@
 using Avalonia.Controls.Primitives;
 using Avalonia.Input;
 using Avalonia.Interactivity;
+using Avalonia.VisualTree;
+using Dock.Avalonia.Internal;
 using Dock.Model.Core;
+using AvaloniaOrientation = Avalonia.Layout.Orientation;
 
 namespace Dock.Avalonia.Controls;
 
@@ -17,6 +20,39 @@ namespace Dock.Avalonia.Controls;
 [PseudoClasses(":active")]
 public class DocumentTabStripItem : TabStripItem
 {
+    private ItemDragHelper? _dragHelper;
+    private static DragAction ToDragAction(PointerEventArgs e)
+    {
+        if (e.KeyModifiers.HasFlag(KeyModifiers.Alt))
+        {
+            return DragAction.Link;
+        }
+
+        if (e.KeyModifiers.HasFlag(KeyModifiers.Shift))
+        {
+            return DragAction.Move;
+        }
+
+        if (e.KeyModifiers.HasFlag(KeyModifiers.Control))
+        {
+            return DragAction.Copy;
+        }
+
+        return DragAction.Move;
+    }
+
+    private void StartDockDrag(PointerEventArgs e)
+    {
+        var dockControl = this.FindAncestorOfType<DockControl>();
+        if (dockControl?.Layout?.Factory?.DockControls is { } dockControls
+            && dockControl.DockControlState is DockControlState state)
+        {
+            var position = e.GetPosition(dockControl);
+            var action = ToDragAction(e);
+            state.StartDrag(this, position, dockControl);
+            state.Process(position, default, EventType.Moved, action, dockControl, dockControls);
+        }
+    }
     /// <summary>
     /// Define the <see cref="IsActive"/> property.
     /// </summary>
@@ -34,7 +70,7 @@ public bool IsActive
 
     /// <inheritdoc/>
     protected override Type StyleKeyOverride => typeof(DocumentTabStripItem);
-        
+
     /// <summary>
     /// Initializes new instance of the <see cref="DocumentTabStripItem"/> class.
     /// </summary>
@@ -50,6 +86,13 @@ protected override void OnAttachedToVisualTree(VisualTreeAttachmentEventArgs e)
 
         AddHandler(PointerPressedEvent, PressedHandler, RoutingStrategies.Tunnel);
         AddHandler(DoubleTappedEvent, DoubleTappedHandler, RoutingStrategies.Tunnel | RoutingStrategies.Bubble);
+
+        _dragHelper = new ItemDragHelper(
+            this,
+            () => Parent as ItemsControl,
+            () => (Parent as DocumentTabStrip)?.Orientation ?? AvaloniaOrientation.Horizontal,
+            dragOutside: StartDockDrag);
+        _dragHelper.Attach();
     }
 
     /// <inheritdoc/>
@@ -59,6 +102,9 @@ protected override void OnDetachedFromVisualTree(VisualTreeAttachmentEventArgs e
 
         RemoveHandler(PointerPressedEvent, PressedHandler);
         RemoveHandler(DoubleTappedEvent, DoubleTappedHandler);
+
+        _dragHelper?.Detach();
+        _dragHelper = null;
     }
 
     private void PressedHandler(object? sender, PointerPressedEventArgs e)
@@ -96,3 +142,4 @@ private void UpdatePseudoClasses(bool isActive)
         PseudoClasses.Set(":active", isActive);
     }
 }
+
---FILE---
@@ -2,10 +2,14 @@
 // Licensed under the MIT license. See LICENSE file in the project root for details.
 using System;
 using Avalonia;
+using Avalonia.Controls;
 using Avalonia.Controls.Primitives;
 using Avalonia.Input;
 using Avalonia.Interactivity;
+using Avalonia.VisualTree;
+using Dock.Avalonia.Internal;
 using Dock.Model.Core;
+using AvaloniaOrientation = Avalonia.Layout.Orientation;
 
 namespace Dock.Avalonia.Controls;
 
@@ -14,16 +18,57 @@ namespace Dock.Avalonia.Controls;
 /// </summary>
 public class ToolTabStripItem : TabStripItem
 {
+    private ItemDragHelper? _dragHelper;
+
+    private static DragAction ToDragAction(PointerEventArgs e)
+    {
+        if (e.KeyModifiers.HasFlag(KeyModifiers.Alt))
+        {
+            return DragAction.Link;
+        }
+
+        if (e.KeyModifiers.HasFlag(KeyModifiers.Shift))
+        {
+            return DragAction.Move;
+        }
+
+        if (e.KeyModifiers.HasFlag(KeyModifiers.Control))
+        {
+            return DragAction.Copy;
+        }
+
+        return DragAction.Move;
+    }
+
+    private void StartDockDrag(PointerEventArgs e)
+    {
+        var dockControl = this.FindAncestorOfType<DockControl>();
+        if (dockControl?.Layout?.Factory?.DockControls is { } dockControls
+            && dockControl.DockControlState is DockControlState state)
+        {
+            var position = e.GetPosition(dockControl);
+            var action = ToDragAction(e);
+            state.StartDrag(this, position, dockControl);
+            state.Process(position, default, EventType.Moved, action, dockControl, dockControls);
+        }
+    }
     /// <inheritdoc/>
     protected override Type StyleKeyOverride => typeof(ToolTabStripItem);
-        
+
     /// <inheritdoc/>
     protected override void OnAttachedToVisualTree(VisualTreeAttachmentEventArgs e)
     {
         base.OnAttachedToVisualTree(e);
 
         AddHandler(PointerPressedEvent, PressedHandler, RoutingStrategies.Tunnel);
         AddHandler(DoubleTappedEvent, DoubleTappedHandler, RoutingStrategies.Tunnel | RoutingStrategies.Bubble);
+
+        _dragHelper = new ItemDragHelper(
+            this,
+            () => Parent as ItemsControl,
+            () => AvaloniaOrientation.Horizontal,
+            dragOutside: StartDockDrag);
+        _dragHelper.Attach();
     }
 
     /// <inheritdoc/>
@@ -33,6 +78,9 @@ protected override void OnDetachedFromVisualTree(VisualTreeAttachmentEventArgs e
 
         RemoveHandler(PointerPressedEvent, PressedHandler);
         RemoveHandler(DoubleTappedEvent, DoubleTappedHandler);
+
+        _dragHelper?.Detach();
+        _dragHelper = null;
     }
 
     private void PressedHandler(object? sender, PointerPressedEventArgs e)
@@ -54,3 +102,4 @@ private void DoubleTappedHandler(object? sender, TappedEventArgs e)
         }
     }
 }
+
---FILE---
@@ -33,8 +33,10 @@
                   CornerRadius="{TemplateBinding CornerRadius}"
                   Padding="{TemplateBinding Padding}"
                   DockPanel.Dock="Left">
-            <ItemsPresenter Name="PART_ItemsPresenter"
-                            ItemsPanel="{TemplateBinding ItemsPanel}"/>
+            <ScrollViewer x:Name="PART_ScrollViewer">
+              <ItemsPresenter Name="PART_ItemsPresenter"
+                              ItemsPanel="{TemplateBinding ItemsPanel}"/>
+            </ScrollViewer>
           </Border>
          <Border Name="PART_BorderFill"
                  DockProperties.IsDropArea="True"
@@ -61,6 +63,11 @@
       <Setter Property="BorderThickness" Value="0 1 0  0" />
     </Style>
 
+    <Style Selector="^/template/ ScrollViewer#PART_ScrollViewer">
+      <Setter Property="HorizontalScrollBarVisibility" Value="Auto" />
+      <Setter Property="VerticalScrollBarVisibility" Value="Disabled" />
+    </Style>
+
   </ControlTheme>
 
 </ResourceDictionary>
---FILE---
@@ -289,4 +289,3 @@ tools/**
 
 # macOS
 .DS_Store
-*.cs
---FILE---
@@ -11,7 +11,7 @@ Hovering over an area fills it with a translucent color and shows the hovered
 control's data context in the bottom-right corner.
 
 Attach the overlay in your application just like Avalonia's dev tools. It can be
-toggled at runtime using <kbd>F10</kbd> by default:
+toggled at runtime using <kbd>F9</kbd> by default:
 
 ```csharp
 #if DEBUG
---FILE---
@@ -128,6 +128,69 @@ creates new documents when its `CreateDocument` command executes. The
 delegate should return an `IDockable` which is then passed to
 `AddDocument` and activated.
 
+## Routing between documents and tools
+
+Dock supports nested navigation through ReactiveUI's `RoutingState`. The
+`DockReactiveUIRoutingSample` shows how documents and tools act as
+`IScreen` instances with their own `Router`. Navigation commands switch
+between dockables via the host screen:
+
+```csharp
+public class DocumentViewModel : RoutableDocument
+{
+    public ReactiveCommand<Unit, Unit>? GoDocument { get; private set; }
+    public ReactiveCommand<Unit, Unit>? GoTool1 { get; private set; }
+    public ReactiveCommand<Unit, Unit>? GoTool2 { get; private set; }
+
+    public DocumentViewModel(IScreen host) : base(host)
+    {
+        Router.Navigate.Execute(new InnerViewModel(this, "Home"));
+    }
+
+    public void InitNavigation(
+        IRoutableViewModel? document,
+        IRoutableViewModel? tool1,
+        IRoutableViewModel? tool2)
+    {
+        if (document is not null)
+        {
+            GoDocument = ReactiveCommand.Create(() =>
+                HostScreen.Router.Navigate.Execute(document).Subscribe(_ => { }));
+        }
+
+        if (tool1 is not null)
+        {
+            GoTool1 = ReactiveCommand.Create(() =>
+                HostScreen.Router.Navigate.Execute(tool1).Subscribe(_ => { }));
+        }
+
+        if (tool2 is not null)
+        {
+            GoTool2 = ReactiveCommand.Create(() =>
+                HostScreen.Router.Navigate.Execute(tool2).Subscribe(_ => { }));
+        }
+    }
+}
+```
+
+Commands are wired up in the factory so documents and tools can navigate to
+each other:
+
+```csharp
+var document1 = new DocumentViewModel(this) { Id = "Doc1", Title = "Document 1" };
+var document2 = new DocumentViewModel(this) { Id = "Doc2", Title = "Document 2" };
+var tool1 = new ToolViewModel(this) { Id = "Tool1", Title = "Tool 1" };
+var tool2 = new ToolViewModel(this) { Id = "Tool2", Title = "Tool 2" };
+
+document1.InitNavigation(document2, tool1, tool2);
+document2.InitNavigation(document1, tool1, tool2);
+tool1.InitNavigation(document1, document2, tool2);
+tool2.InitNavigation(document1, document2, tool1);
+```
+
+Each view contains a `RoutedViewHost` bound to the `Router` property so the
+nested content appears automatically when navigation commands execute.
+
 ## Events
 
 All the events shown in the MVVM guide are present here as well. Subscribe to them in the same way using ReactiveUI commands or observables.
---FILE---
@@ -104,6 +104,7 @@ commands can call `SaveAsync` and `LoadAsync` to persist user changes.
 
 - `samples/DockMvvmSample` – full MVVM example.
 - `samples/DockReactiveUISample` – ReactiveUI variant.
+- `samples/DockReactiveUIRoutingSample` – navigation using `IScreen` and `Router`.
 - `samples/DockXamlSample` – XAML-only layout with serialization.
 - `samples/DockCodeOnlySample` – layout defined fully in C#.
 
---FILE---
@@ -14,3 +14,5 @@ mainWindow.AttachDockDebug(
 
 Pass a custom `KeyGesture` to use another shortcut. The method returns an `IDisposable` that unregisters the hotkey and closes the window when disposed.
 
+While the window is open you can press **Ctrl+Shift** over any `DockControl` to automatically select the underlying model in the tree view.
+
---FILE---
@@ -24,10 +24,12 @@ public override IRootDock CreateLayout()
         var document1 = new DocumentViewModel(_host) { Id = "Doc1", Title = "Document 1" };
         var document2 = new DocumentViewModel(_host) { Id = "Doc2", Title = "Document 2" };
         var tool1 = new ToolViewModel(_host) { Id = "Tool1", Title = "Tool 1" };
+        var tool2 = new ToolViewModel(_host) { Id = "Tool2", Title = "Tool 2" };
 
-        document1.InitNavigation(document2, tool1);
-        document2.InitNavigation(document1, tool1);
-        tool1.InitNavigation(document1, document2);
+        document1.InitNavigation(document2, tool1, tool2);
+        document2.InitNavigation(document1, tool1, tool2);
+        tool1.InitNavigation(document1, document2, tool2);
+        tool2.InitNavigation(document1, document2, tool1);
 
         var documentDock = new DocumentDock
         {
@@ -40,7 +42,7 @@ public override IRootDock CreateLayout()
         var toolDock = new ToolDock
         {
             Id = "Tools",
-            VisibleDockables = CreateList<IDockable>(tool1),
+            VisibleDockables = CreateList<IDockable>(tool1, tool2),
             ActiveDockable = tool1,
             Alignment = Alignment.Left,
             Proportion = 0.25
---FILE---
@@ -1,25 +1,44 @@
 using System;
+using System.Reactive;
 using System.Reactive.Linq;
 using Dock.Model.ReactiveUI.Navigation.Controls;
 using DockReactiveUIRoutingSample.ViewModels.Inner;
 using ReactiveUI;
-using System.Reactive;
 
 namespace DockReactiveUIRoutingSample.ViewModels.Documents;
 
 public class DocumentViewModel : RoutableDocument
 {
-    public ReactiveCommand<Unit, Unit>? GoDocument { get; private set; }
-    public ReactiveCommand<Unit, Unit>? GoTool { get; private set; }
+    public ReactiveCommand<Unit, IDisposable>? GoDocument { get; private set; }
+    public ReactiveCommand<Unit, IDisposable>? GoTool1 { get; private set; }
+    public ReactiveCommand<Unit, IDisposable>? GoTool2 { get; private set; }
 
     public DocumentViewModel(IScreen host) : base(host)
     {
         Router.Navigate.Execute(new InnerViewModel(this, "Home"));
     }
 
-    public void InitNavigation(IRoutableViewModel document, IRoutableViewModel tool)
+    public void InitNavigation(
+        IRoutableViewModel? document,
+        IRoutableViewModel? tool1,
+        IRoutableViewModel? tool2)
     {
-        GoDocument = ReactiveCommand.Create(() => { HostScreen.Router.Navigate.Execute(document).Subscribe(_ => { }); });
-        GoTool = ReactiveCommand.Create(() => { HostScreen.Router.Navigate.Execute(tool).Subscribe(_ => { }); });
+        if (document is not null)
+        {
+            GoDocument = ReactiveCommand.Create(() =>
+                HostScreen.Router.Navigate.Execute(document).Subscribe(_ => { }));
+        }
+
+        if (tool1 is not null)
+        {
+            GoTool1 = ReactiveCommand.Create(() =>
+                HostScreen.Router.Navigate.Execute(tool1).Subscribe(_ => { }));
+        }
+
+        if (tool2 is not null)
+        {
+            GoTool2 = ReactiveCommand.Create(() =>
+                HostScreen.Router.Navigate.Execute(tool2).Subscribe(_ => { }));
+        }
     }
 }
---FILE---
@@ -1,25 +1,44 @@
 using System;
+using System.Reactive;
 using System.Reactive.Linq;
 using Dock.Model.ReactiveUI.Navigation.Controls;
 using DockReactiveUIRoutingSample.ViewModels.Inner;
 using ReactiveUI;
-using System.Reactive;
 
 namespace DockReactiveUIRoutingSample.ViewModels.Tools;
 
 public class ToolViewModel : RoutableTool
 {
-    public ReactiveCommand<Unit, Unit>? GoDocument { get; private set; }
-    public ReactiveCommand<Unit, Unit>? GoTool { get; private set; }
+    public ReactiveCommand<Unit, IDisposable>? GoDocument1 { get; private set; }
+    public ReactiveCommand<Unit, IDisposable>? GoDocument2 { get; private set; }
+    public ReactiveCommand<Unit, IDisposable>? GoNextTool { get; private set; }
 
     public ToolViewModel(IScreen host) : base(host)
     {
         Router.Navigate.Execute(new InnerViewModel(this, "Tool Home"));
     }
 
-    public void InitNavigation(IRoutableViewModel document, IRoutableViewModel tool)
+    public void InitNavigation(
+        IRoutableViewModel? document1,
+        IRoutableViewModel? document2,
+        IRoutableViewModel? nextTool)
     {
-        GoDocument = ReactiveCommand.Create(() => { HostScreen.Router.Navigate.Execute(document).Subscribe(_ => { }); });
-        GoTool = ReactiveCommand.Create(() => { HostScreen.Router.Navigate.Execute(tool).Subscribe(_ => { }); });
+        if (document1 is not null)
+        {
+            GoDocument1 = ReactiveCommand.Create(() =>
+                HostScreen.Router.Navigate.Execute(document1).Subscribe(_ => { }));
+        }
+
+        if (document2 is not null)
+        {
+            GoDocument2 = ReactiveCommand.Create(() =>
+                HostScreen.Router.Navigate.Execute(document2).Subscribe(_ => { }));
+        }
+
+        if (nextTool is not null)
+        {
+            GoNextTool = ReactiveCommand.Create(() =>
+                HostScreen.Router.Navigate.Execute(nextTool).Subscribe(_ => { }));
+        }
     }
 }
---FILE---
@@ -7,8 +7,9 @@
     <StackPanel Margin="10" Spacing="5">
         <TextBlock Text="{Binding Title}" FontWeight="Bold" />
         <StackPanel Orientation="Horizontal" Spacing="5">
-            <Button Content="Open Other Doc" Command="{Binding GoDocument}"/>
-            <Button Content="Open Tool" Command="{Binding GoTool}"/>
+            <Button Content="Next Doc" Command="{Binding GoDocument}"/>
+            <Button Content="Tool 1" Command="{Binding GoTool1}"/>
+            <Button Content="Tool 2" Command="{Binding GoTool2}"/>
         </StackPanel>
         <rxui:RoutedViewHost Router="{Binding Router}" />
     </StackPanel>
---FILE---
@@ -7,8 +7,9 @@
     <StackPanel Margin="10" Spacing="5">
         <TextBlock Text="{Binding Title}" FontWeight="Bold" />
         <StackPanel Orientation="Horizontal" Spacing="5">
-            <Button Content="Go Doc" Command="{Binding GoDocument}"/>
-            <Button Content="Next Tool" Command="{Binding GoTool}"/>
+            <Button Content="Doc 1" Command="{Binding GoDocument1}"/>
+            <Button Content="Doc 2" Command="{Binding GoDocument2}"/>
+            <Button Content="Next Tool" Command="{Binding GoNextTool}"/>
         </StackPanel>
         <rxui:RoutedViewHost Router="{Binding Router}" />
     </StackPanel>
---FILE---
@@ -70,7 +70,8 @@
       <diagnostics:RootDockInfoDebugView />
     </DataTemplate>
   </UserControl.DataTemplates>
-  <TabControl>
+  <DockPanel>
+  <TabControl DockPanel.Dock="Top">
     <TabItem Header="{DynamicResource RootDockDebugLayoutTabString}">
       <TreeView x:Name="Visible"
                 ItemsSource="{Binding VisibleDockables}">
@@ -254,4 +255,9 @@
       </ScrollViewer>
     </TabItem>
   </TabControl>
+  <TextBlock Margin="4"
+             HorizontalAlignment="Center"
+             FontSize="{DynamicResource TabItemHeaderFontSize}"
+             Text="{DynamicResource RootDockDebugPickInfoString}" />
+  </DockPanel>
 </UserControl>
---FILE---
@@ -10,6 +10,7 @@
 using Avalonia.Controls;
 using Avalonia.Interactivity;
 using Avalonia.Markup.Xaml;
+using Dock.Avalonia.Diagnostics;
 using Dock.Avalonia.Diagnostics.Helpers;
 using Dock.Model.Core;
 using Dock.Model.Core.Events;
@@ -22,6 +23,10 @@ namespace Dock.Avalonia.Diagnostics.Controls;
 /// </summary>
 public partial class RootDockDebug : UserControl, INotifyPropertyChanged
 {
+    /// <summary>
+    /// Event raised when a dockable should be selected from hit testing.
+    /// </summary>
+
     private List<IDisposable>? _subscriptions;
     private string? _filter;
     private SelectionOverlayHelper? _overlayHelper;
@@ -76,6 +81,8 @@ protected override void OnAttachedToVisualTree(VisualTreeAttachmentEventArgs e)
         {
             _visibleTree.SelectionChanged += OnVisibleSelectionChanged;
         }
+
+        DockDiagnosticEvents.SelectDockableRequested += OnSelectDockableRequested;
     }
 
     /// <inheritdoc/>
@@ -91,6 +98,8 @@ protected override void OnDetachedFromVisualTree(VisualTreeAttachmentEventArgs e
 
         _overlayHelper?.RemoveOverlay();
         _overlayHelper = null;
+
+        DockDiagnosticEvents.SelectDockableRequested -= OnSelectDockableRequested;
     }
 
     private void InitializeComponent()
@@ -234,6 +243,16 @@ private void OnVisibleSelectionChanged(object? sender, SelectionChangedEventArgs
         }
     }
 
+    private void OnSelectDockableRequested(IDockable? dockable)
+    {
+        if (dockable is null || _visibleTree is null)
+        {
+            return;
+        }
+
+        _visibleTree.SelectedItem = dockable;
+    }
+
     /// <summary>
     /// Clears the event log.
     /// </summary>
---FILE---
@@ -61,4 +61,5 @@
   <x:String x:Key="RootDockDebugEventsTabString">Events</x:String>
   <x:String x:Key="RootDockDebugFilterString">Filter:</x:String>
   <x:String x:Key="RootDockDebugResetString">Reset</x:String>
+  <x:String x:Key="RootDockDebugPickInfoString">Hold Ctrl+Shift to pick a control</x:String>
 </ResourceDictionary>
---FILE---
@@ -8,10 +8,11 @@
 using Avalonia.Data;
 using Avalonia.Input;
 using Avalonia.Interactivity;
-using Avalonia.VisualTree;
 using Avalonia.Metadata;
-using Dock.Avalonia.Internal;
+using Avalonia.VisualTree;
 using Dock.Avalonia.Contract;
+using Dock.Avalonia.Diagnostics;
+using Dock.Avalonia.Internal;
 using Dock.Model;
 using Dock.Model.Core;
 
@@ -194,7 +195,7 @@ private void Initialize(IDock? layout)
             layout.Factory.DockableLocator = new Dictionary<string, Func<IDockable?>>();
             layout.Factory.DefaultContextLocator = GetContext;
             layout.Factory.DefaultHostWindowLocator = GetHostWindow;
- 
+
             IHostWindow GetHostWindow() => new HostWindow();
 
             object? GetContext() => DefaultContext;
@@ -314,6 +315,24 @@ private void PressedHandler(object? sender, PointerPressedEventArgs e)
             return;
         }
 
+        if (e.KeyModifiers.HasFlag(KeyModifiers.Control) && e.KeyModifiers.HasFlag(KeyModifiers.Shift))
+        {
+            var pos = e.GetPosition(this);
+            if (this.InputHitTest(pos) is Control control)
+            {
+                IDockable? dockable = null;
+                while (control is { } && dockable is null)
+                {
+                    dockable = control.DataContext as IDockable;
+                    control = control.FindAncestorOfType<Control>();
+                }
+
+                DockDiagnosticEvents.RaiseSelectDockableRequested(dockable);
+            }
+
+            return;
+        }
+
         if (e.Source is Visual visual && visual.FindAncestorOfType<ScrollBar>() != null)
         {
             return;
---FILE---
@@ -1,6 +1,7 @@
 // Copyright (c) Wiesław Šoltés. All rights reserved.
 // Licensed under the MIT license. See LICENSE file in the project root for details.
 using System.Collections.Generic;
+using System.Linq;
 using Avalonia;
 using Avalonia.Controls;
 using Avalonia.Controls.Metadata;
@@ -25,7 +26,7 @@ namespace Dock.Avalonia.Controls;
 [TemplatePart("PART_LeftSelector", typeof(Control))]
 [TemplatePart("PART_RightSelector", typeof(Control))]
 [TemplatePart("PART_CenterSelector", typeof(Control))]
-public abstract class DockTargetBase : TemplatedControl
+public abstract class DockTargetBase : TemplatedControl, IDockTarget
 {
     private static readonly string[] s_indicators =
     [
@@ -338,4 +339,12 @@ private bool InvalidateIndicatorOnly(
         indicator.Opacity = 0;
         return false;
     }
+
+    void IDockTarget.Reset()
+    {
+        foreach (var control in IndicatorOperations.Values.Concat(SelectorsOperations.Values))
+        {
+            control.Opacity = 0;
+        }
+    }
 }
---FILE---
@@ -3,7 +3,6 @@
 using System;
 using System.Collections.Generic;
 using System.Linq;
-using System.Runtime.InteropServices;
 using Avalonia;
 using Avalonia.Controls;
 using Avalonia.Controls.Metadata;
@@ -99,7 +98,6 @@ public HostWindow()
     {
         PositionChanged += HostWindow_PositionChanged;
         LayoutUpdated += HostWindow_LayoutUpdated;
-
         _dockManager = new DockManager(new DockService());
         _hostWindowState = new HostWindowState(_dockManager, this);
         UpdatePseudoClasses(IsToolWindow, ToolChromeControlsWholeWindow, DocumentChromeControlsWholeWindow);
@@ -171,6 +169,11 @@ protected override void OnPointerPressed(PointerPressedEventArgs e)
     {
         base.OnPointerPressed(e);
 
+        if (e.Handled)
+        {
+            return;
+        }
+
         if (_chromeGrips.Any(grip => grip.IsPointerOver))
         {
             if (e.GetCurrentPoint(this).Properties.IsLeftButtonPressed)
@@ -185,6 +188,11 @@ protected override void OnPointerReleased(PointerReleasedEventArgs e)
     {
         base.OnPointerReleased(e);
 
+        if (e.Handled)
+        {
+            return;
+        }
+
         if (_draggingWindow)
         {
             EndDrag(e);
---FILE---
@@ -0,0 +1,13 @@
+namespace Dock.Avalonia.Controls;
+
+/// <summary>
+/// Interface all DockTargets should implement.
+/// </summary>
+public interface IDockTarget
+{
+    /// <summary>
+    /// Resets the state of the DockTarget to be reused.
+    /// </summary>
+    void Reset();
+}
+    
---FILE---
@@ -0,0 +1,22 @@
+using System;
+using Dock.Model.Core;
+
+namespace Dock.Avalonia.Diagnostics;
+
+/// <summary>
+/// Provides events used by diagnostics tooling.
+/// </summary>
+public static class DockDiagnosticEvents
+{
+    /// <summary>
+    /// Event raised when a dockable should be selected from hit testing.
+    /// </summary>
+    public static event Action<IDockable?>? SelectDockableRequested;
+
+    /// <summary>
+    /// Raises the <see cref="SelectDockableRequested"/> event.
+    /// </summary>
+    /// <param name="dockable">The dockable to select.</param>
+    internal static void RaiseSelectDockableRequested(IDockable? dockable) =>
+        SelectDockableRequested?.Invoke(dockable);
+}
---FILE---
@@ -9,9 +9,9 @@
 namespace Dock.Avalonia.Internal;
 
 internal class AdornerHelper<T>(bool useFloatingDockAdorner)
-    where T : Control, new()
+    where T : Control, IDockTarget, new()
 {
-    private readonly Control _adorner = new T();
+    private readonly T _adorner = new T();
     public Control? Adorner;
     private DockAdornerWindow? _window;
     private AdornerLayer? _layer;
@@ -133,6 +133,7 @@ private void RemoveFloatingAdorner()
         }
 
         Adorner = null;
+        _adorner.Reset();
     }
 
     private void RemoveRegularAdorner()
@@ -142,8 +143,9 @@ private void RemoveRegularAdorner()
             _layer.Children.Remove(Adorner);
             ((ISetLogicalParent)Adorner).SetParent(null);
         }
-
+        
         Adorner = null;
         _layer = null;
+        _adorner.Reset();
     }
 }
---FILE---
@@ -63,24 +63,46 @@
               </Path.Styles>
             </Path>
           </Button>
-          <ScrollViewer x:Name="PART_ScrollViewer">
-            <ItemsPresenter x:Name="PART_ItemsPresenter"
-                            ItemsPanel="{TemplateBinding ItemsPanel}" />
-          </ScrollViewer>
-          <Border Name="PART_BorderFill"
-                  DockProperties.IsDropArea="True"
-                  DockProperties.IsDockTarget="True"
-                  DockProperties.ShowDockIndicatorOnly="True"
-                  DockProperties.IndicatorDockOperation="Fill" />
+          <Panel Name="PART_Panel">
+            <ScrollViewer x:Name="PART_ScrollViewer">
+              <ItemsPresenter x:Name="PART_ItemsPresenter"
+                              ItemsPanel="{TemplateBinding ItemsPanel}" />
+            </ScrollViewer>
+            <Border Name="PART_BorderFill"
+                    DockProperties.IsDropArea="True"
+                    DockProperties.IsDockTarget="True"
+                    DockProperties.ShowDockIndicatorOnly="True"
+                    DockProperties.IndicatorDockOperation="Fill">
+              <Border.Margin>
+                <MultiBinding Converter="{x:Static BorderFillMarginConverter.Instance}">
+                  <Binding Path="#PART_ItemsPresenter.Bounds.Width" />
+                  <Binding Path="#PART_ItemsPresenter.Bounds.Height" />
+                  <Binding Path="#PART_ItemsPresenter.IsVisible" />
+                  <Binding Path="#PART_ItemsPresenter.VerticalAlignment" />
+                  <Binding Path="#PART_ItemsPresenter.HorizontalAlignment" />
+                </MultiBinding>
+              </Border.Margin>
+            </Border>
+          </Panel>
         </DockPanel>
       </ControlTemplate>
     </Setter>
-    
-    <Style Selector="^[Orientation=Vertical]/template/ ScrollViewer#PART_ScrollViewer">
+
+    <Style Selector="^[Orientation=Vertical]/template/ ItemsPresenter#PART_ItemsPresenter">
+      <Setter Property="VerticalAlignment" Value="Top" />
+      <Setter Property="HorizontalAlignment" Value="Stretch" />
+    </Style>
+
+    <Style Selector="^[Orientation=Horizontal]/template/ ItemsPresenter#PART_ItemsPresenter">
+      <Setter Property="VerticalAlignment" Value="Stretch" />
+      <Setter Property="HorizontalAlignment" Value="Left" />
+    </Style>
+
+    <Style Selector="^[Orientation=Vertical]/template/ Panel#PART_Panel">
       <Setter Property="(DockPanel.Dock)" Value="Top" />
     </Style>
 
-    <Style Selector="^[Orientation=Horizontal]/template/ ScrollViewer#PART_ScrollViewer">
+    <Style Selector="^[Orientation=Horizontal]/template/ Panel#PART_Panel">
       <Setter Property="(DockPanel.Dock)" Value="Left" />
     </Style>
     
---FILE---
@@ -25,7 +25,7 @@
 
     <Setter Property="Template">
       <ControlTemplate>
-        <DockPanel>
+        <Panel>
           <Border Name="PART_Border"
                   Background="{TemplateBinding Background}"
                   BorderBrush="{TemplateBinding BorderBrush}"
@@ -35,15 +35,25 @@
                   DockPanel.Dock="Left">
             <ScrollViewer x:Name="PART_ScrollViewer">
               <ItemsPresenter Name="PART_ItemsPresenter"
-                              ItemsPanel="{TemplateBinding ItemsPanel}"/>
+                              ItemsPanel="{TemplateBinding ItemsPanel}" />
             </ScrollViewer>
           </Border>
-         <Border Name="PART_BorderFill"
-                 DockProperties.IsDropArea="True"
-                 DockProperties.IsDockTarget="True"
-                 DockProperties.ShowDockIndicatorOnly="True"
-                 DockProperties.IndicatorDockOperation="Fill" />
-        </DockPanel>
+          <Border Name="PART_BorderFill"
+                  DockProperties.IsDropArea="True"
+                  DockProperties.IsDockTarget="True"
+                  DockProperties.ShowDockIndicatorOnly="True"
+                  DockProperties.IndicatorDockOperation="Fill">
+            <Border.Margin>
+              <MultiBinding Converter="{x:Static BorderFillMarginConverter.Instance}">
+                <Binding Path="#PART_ItemsPresenter.Bounds.Width" />
+                <Binding Path="#PART_ItemsPresenter.Bounds.Height" />
+                <Binding Path="#PART_ItemsPresenter.IsVisible" />
+                <Binding Path="#PART_ItemsPresenter.VerticalAlignment" />
+                <Binding Path="#PART_ItemsPresenter.HorizontalAlignment" />
+              </MultiBinding>
+            </Border.Margin>
+          </Border>
+        </Panel>
       </ControlTemplate>
     </Setter>
 
@@ -53,6 +63,11 @@
       </ItemsPanelTemplate>
     </Setter>
 
+    <Style Selector="^/template/ ItemsPresenter#PART_ItemsPresenter">
+      <Setter Property="VerticalAlignment" Value="Stretch" />
+      <Setter Property="HorizontalAlignment" Value="Left" />
+    </Style>
+
     <Style Selector="^:singleitem /template/ ItemsPresenter#PART_ItemsPresenter">
       <Setter Property="IsVisible" Value="False" />
     </Style>
---FILE---
@@ -0,0 +1,57 @@
+// Copyright (c) Wiesław Šoltés. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for details.
+using System;
+using System.Collections.Generic;
+using System.Globalization;
+using Avalonia;
+using Avalonia.Data.Converters;
+using Avalonia.Layout;
+
+namespace Dock.Avalonia.Converters;
+
+/// <summary>
+/// Converts values to a <see cref="Thickness"/> for the margin of a border fill.
+/// </summary>
+public class BorderFillMarginConverter : IMultiValueConverter
+{
+    /// <summary>
+    /// Gets <see cref="BorderFillMarginConverter"/> instance.
+    /// </summary>
+    public static readonly BorderFillMarginConverter Instance = new BorderFillMarginConverter();
+
+    /// <summary>
+    /// Converts a list of values to a <see cref="Thickness"/> for the margin of a border fill.
+    /// </summary>
+    /// <param name="values">The values to convert.</param>
+    /// <param name="targetType">The type of the target.</param>
+    /// <param name="parameter">A user-defined parameter.</param>
+    /// <param name="culture">The culture to use.</param>
+    /// <returns>The converted value.</returns>
+    public object? Convert(IList<object?> values, Type targetType, object? parameter, CultureInfo culture)
+    {
+        if (values.Count == 5 
+            && values[0] is double width 
+            && values[1] is double height 
+            && values[2] is bool isVisible
+            && values[3] is VerticalAlignment verticalAlignment
+            && values[4] is HorizontalAlignment horizontalAlignment)
+        {
+            if (isVisible)
+            {
+                if (verticalAlignment == VerticalAlignment.Top
+                    && horizontalAlignment == HorizontalAlignment.Stretch)
+                {
+                    return new Thickness(0, height, 0, 0);
+                }
+
+                if (verticalAlignment == VerticalAlignment.Stretch
+                    && horizontalAlignment == HorizontalAlignment.Left)
+                {
+                    return new Thickness(width, 0, 0, 0);
+                }
+            }
+        }
+
+        return new Thickness();
+    }
+}
---FILE---
@@ -202,17 +202,11 @@ private void AttachToWindow()
             return;
         }
 
-        if (VisualRoot is Window window &&
-            window is HostWindow hostWindow &&
-            _grip is { } &&
-            (RuntimeInformation.IsOSPlatform(OSPlatform.Windows) || RuntimeInformation.IsOSPlatform(OSPlatform.OSX)))
+        if (VisualRoot is Window win)
         {
-            hostWindow.AttachGrip(_grip, ":documentwindow");
-            _attachedWindow = hostWindow;
+            _windowDragHelper = CreateDragHelper();
+            _windowDragHelper.Attach(win);
         }
-
-        _windowDragHelper = CreateDragHelper();
-        _windowDragHelper.Attach();
     }
 
     private void DetachFromWindow()
---FILE---
@@ -188,8 +188,11 @@ private void AttachToWindow()
                 }
                 else if (RuntimeInformation.IsOSPlatform(OSPlatform.Linux))
                 {
-                    _windowDragHelper = CreateDragHelper(Grip);
-                    _windowDragHelper.Attach();
+                    if (VisualRoot is Window win)
+                    {
+                        _windowDragHelper = CreateDragHelper(win);
+                        _windowDragHelper.Attach(win);
+                    }
                 }
             }
 #if false
---FILE---
@@ -26,6 +26,7 @@ internal class WindowDragHelper
     private PointerPressedEventArgs? _lastPointerPressedArgs;
     private Window? _dragWindow;
     private EventHandler<PixelPointEventArgs>? _positionChangedHandler;
+    private IDisposable[]? _disposables;
 
     public WindowDragHelper(Control owner, Func<bool> isEnabled, Func<Control?, bool> canStartDrag)
     {
@@ -34,18 +35,28 @@ public WindowDragHelper(Control owner, Func<bool> isEnabled, Func<Control?, bool
         _canStartDrag = canStartDrag;
     }
 
-    public void Attach()
+    public void Attach(Window window)
     {
-        _owner.AddHandler(InputElement.PointerPressedEvent, OnPointerPressed, RoutingStrategies.Tunnel);
-        _owner.AddHandler(InputElement.PointerReleasedEvent, OnPointerReleased, RoutingStrategies.Tunnel);
-        _owner.AddHandler(InputElement.PointerMovedEvent, OnPointerMoved, RoutingStrategies.Tunnel);
+        Detach();
+        
+        _disposables =
+        [
+            window.AddDisposableHandler(InputElement.PointerPressedEvent, OnPointerPressed, RoutingStrategies.Tunnel),
+            window.AddDisposableHandler(InputElement.PointerReleasedEvent, OnPointerReleased, RoutingStrategies.Tunnel),
+            window.AddDisposableHandler(InputElement.PointerMovedEvent, OnPointerMoved, RoutingStrategies.Tunnel)
+        ];
     }
 
     public void Detach()
     {
-        _owner.RemoveHandler(InputElement.PointerPressedEvent, OnPointerPressed);
-        _owner.RemoveHandler(InputElement.PointerReleasedEvent, OnPointerReleased);
-        _owner.RemoveHandler(InputElement.PointerMovedEvent, OnPointerMoved);
+        if (_disposables != null)
+        {
+            foreach (var disposable in _disposables)
+            {
+                disposable.Dispose();
+            }
+            _disposables = null;
+        }
     }
 
     private void OnPointerPressed(object? sender, PointerPressedEventArgs e)
---FILE---
@@ -202,11 +202,8 @@ private void AttachToWindow()
             return;
         }
 
-        if (VisualRoot is Window win)
-        {
-            _windowDragHelper = CreateDragHelper();
-            _windowDragHelper.Attach(win);
-        }
+        _windowDragHelper = CreateDragHelper();
+        _windowDragHelper.Attach();
     }
 
     private void DetachFromWindow()
---FILE---
@@ -188,11 +188,8 @@ private void AttachToWindow()
                 }
                 else if (RuntimeInformation.IsOSPlatform(OSPlatform.Linux))
                 {
-                    if (VisualRoot is Window win)
-                    {
-                        _windowDragHelper = CreateDragHelper(win);
-                        _windowDragHelper.Attach(win);
-                    }
+                    _windowDragHelper = CreateDragHelper(hostWindow);
+                    _windowDragHelper.Attach();
                 }
             }
 #if false
---FILE---
@@ -27,6 +27,7 @@ internal class WindowDragHelper
     private Window? _dragWindow;
     private EventHandler<PixelPointEventArgs>? _positionChangedHandler;
     private IDisposable[]? _disposables;
+    private IDisposable? _releasedEventDisposable;
 
     public WindowDragHelper(Control owner, Func<bool> isEnabled, Func<Control?, bool> canStartDrag)
     {
@@ -35,15 +36,14 @@ public WindowDragHelper(Control owner, Func<bool> isEnabled, Func<Control?, bool
         _canStartDrag = canStartDrag;
     }
 
-    public void Attach(Window window)
+    public void Attach()
     {
         Detach();
         
         _disposables =
         [
-            window.AddDisposableHandler(InputElement.PointerPressedEvent, OnPointerPressed, RoutingStrategies.Tunnel),
-            window.AddDisposableHandler(InputElement.PointerReleasedEvent, OnPointerReleased, RoutingStrategies.Tunnel),
-            window.AddDisposableHandler(InputElement.PointerMovedEvent, OnPointerMoved, RoutingStrategies.Tunnel)
+            _owner.AddDisposableHandler(InputElement.PointerPressedEvent, OnPointerPressed, RoutingStrategies.Tunnel),
+            _owner.AddDisposableHandler(InputElement.PointerMovedEvent, OnPointerMoved, RoutingStrategies.Tunnel)
         ];
     }
 
@@ -84,6 +84,9 @@ private void OnPointerPressed(object? sender, PointerPressedEventArgs e)
 
     private void OnPointerReleased(object? sender, PointerReleasedEventArgs e)
     {
+        _releasedEventDisposable?.Dispose();
+        _releasedEventDisposable = null;
+        
         if (!_pointerPressed && !_isDragging)
         {
             return;
@@ -152,7 +155,10 @@ private void OnPointerMoved(object? sender, PointerEventArgs e)
                     WindowActivationHelper.ActivateAllWindows(dockWindowFactory, _owner);
                 }
 
+                _releasedEventDisposable?.Dispose();
+                _releasedEventDisposable = SubscribeToPointerReleased(window);
                 window.BeginMoveDrag(_lastPointerPressedArgs);
+                
                 _pointerPressed = false;
                 _isDragging = false;
                 e.Handled = true;
@@ -197,10 +203,18 @@ private void OnPointerMoved(object? sender, PointerEventArgs e)
         };
 
         hostWindow.PositionChanged += _positionChangedHandler;
+        
+        _releasedEventDisposable?.Dispose();
+        _releasedEventDisposable = SubscribeToPointerReleased(hostWindow);
         hostWindow.BeginMoveDrag(_lastPointerPressedArgs);
         e.Handled = true;
     }
 
+    private IDisposable SubscribeToPointerReleased(Window window)
+    {
+        return window.AddDisposableHandler(InputElement.PointerReleasedEvent, OnPointerReleased, RoutingStrategies.Tunnel);
+    }
+
     internal static bool IsChildOfType<T>(Control owner, Control control) where T : Control
     {
         var parent = control;
---FILE---
@@ -198,12 +198,16 @@ public bool ValidateDock(IDock sourceDock, IDockable targetDockable, DragAction
         return targetDockable switch
         {
             IRootDock _ => _dockService.DockDockableIntoWindow(sourceDock, targetDockable, ScreenPosition, bExecute),
-            IToolDock toolDock => sourceDock != toolDock &&
-                                  DockDockable(sourceDock, targetDockable, toolDock, action, operation, bExecute),
-            IDocumentDock documentDock => sourceDock != documentDock &&
-                                          DockDockable(sourceDock, targetDockable, documentDock, action, operation, bExecute),
-            IProportionalDock proportionalDock => sourceDock != proportionalDock &&
-                                                  DockDockable(sourceDock, targetDockable, proportionalDock, action, operation, bExecute),
+            IToolDock toolDock => 
+                sourceDock != toolDock && DockDockable(sourceDock, targetDockable, toolDock, action, operation, bExecute),
+            ITool { Owner: IToolDock toolDock } => 
+                sourceDock != toolDock && DockDockable(sourceDock, targetDockable, toolDock, action, operation, bExecute),
+            IDocumentDock documentDock => 
+                sourceDock != documentDock && DockDockable(sourceDock, targetDockable, documentDock, action, operation, bExecute),
+            IDocument { Owner: IDocumentDock documentDock } => 
+                sourceDock != documentDock && DockDockable(sourceDock, targetDockable, documentDock, action, operation, bExecute),
+            IProportionalDock proportionalDock => 
+                sourceDock != proportionalDock && DockDockable(sourceDock, targetDockable, proportionalDock, action, operation, bExecute),
             _ => false
         };
     }
---FILE---
@@ -185,8 +185,7 @@ private WindowDragHelper CreateDragHelper()
                             !WindowDragHelper.IsChildOfType<Button>(this, s);
 
                 if (!allow &&
-                    Items is { } items && items.Count == 1 &&
-                    DataContext is Dock.Model.Core.IDock { CanCloseLastDockable: false })
+                    Items is { Count: 1 })
                 {
                     allow = true;
                 }
---FILE---
@@ -6,6 +6,7 @@
 using Avalonia.VisualTree;
 using Dock.Avalonia.Controls;
 using Dock.Avalonia.Contract;
+using Dock.Model.Controls;
 using Dock.Model.Core;
 using Dock.Settings;
 
@@ -352,7 +353,10 @@ public void Process(Point point, Vector delta, EventType eventType, DragAction d
                             _context.DragOffset = DragOffsetCalculator.CalculateOffset(
                                 _context.DragControl, inputActiveDockControl, _context.DragStartPoint);
 
-                            _dragPreviewHelper.Show(targetDockable, sp, _context.DragOffset);
+                            if (targetDockable.Owner is IDocumentDock { VisibleDockables.Count: > 1 } or not IDocumentDock)
+                            {
+                                _dragPreviewHelper.Show(targetDockable, sp, _context.DragOffset);
+                            }
                         }
                         _context.DoDragDrop = true;
                     }
---FILE---
@@ -177,6 +177,11 @@ public bool ValidateDocument(IDocument sourceDocument, IDockable targetDockable,
             return false;
         }
 
+        if (targetDockable is ITool or IToolDock)
+        {
+            return false;
+        }
+
         return targetDockable switch
         {
             IRootDock _ => _dockService.DockDockableIntoWindow(sourceDocument, targetDockable, ScreenPosition, bExecute),
---FILE---
@@ -2,6 +2,7 @@
                     xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
                     xmlns:dmc="using:Dock.Model.Controls"
                     xmlns:core="using:Dock.Model.Core"
+                    xmlns:converters="using:Dock.Avalonia.Converters"
                     x:CompileBindings="True"
                     x:DataType="dmc:IDocumentDock">
   <Design.PreviewWith>
@@ -36,6 +37,55 @@
       </DataTemplate>
     </Setter>
 
+    <Setter Property="CloseTemplate">
+      <DataTemplate DataType="core:IDockable">
+        <Button Command="{Binding Owner.Factory.CloseDockable}"
+                CommandParameter="{Binding}">
+          <Button.IsVisible>
+            <MultiBinding Converter="{x:Static BoolConverters.And}">
+              <Binding Path="CanClose" />
+              <MultiBinding Converter="{x:Static converters:CanRemoveDockableConverter.Instance}">
+                <Binding Path="((core:IDock)Owner).CanCloseLastDockable" FallbackValue="{x:True}" />
+                <Binding Path="((core:IDock)Owner).VisibleDockables.Count" FallbackValue="0" />
+              </MultiBinding>
+            </MultiBinding>
+          </Button.IsVisible>
+          <Button.Styles>
+            <Style Selector="Button">
+              <Setter Property="BorderThickness" Value="0" />
+              <Setter Property="Padding" Value="0" />
+              <Setter Property="Margin" Value="0" />
+              <Setter Property="Width" Value="14" />
+              <Setter Property="Height" Value="14" />
+              <Setter Property="Background" Value="Transparent" />
+              <Style Selector="^:pointerover">
+                <Setter Property="Background" Value="{DynamicResource DockApplicationAccentBrushHigh}" />
+              </Style>
+            </Style>
+          </Button.Styles>
+          <Path x:Name="PART_ClosePath"
+                Classes.selected="{Binding $parent[DocumentTabStripItem].IsSelected}"
+                Classes.pointerover="{Binding $parent[DocumentTabStripItem].IsPointerOver}">
+            <Path.Styles>
+              <Style Selector="Path">
+                <Setter Property="Margin" Value="2" />
+                <Setter Property="Stretch" Value="Uniform" />
+                <Setter Property="UseLayoutRounding" Value="False" />
+                <Setter Property="Data" Value="{DynamicResource DockIconCloseGeometry}" />
+              </Style>
+              <Style Selector="Path.selected">
+                <Setter Property="Fill" Value="{DynamicResource DockApplicationAccentForegroundBrush}" />
+              </Style>
+
+              <Style Selector="Path.pointerover">
+                <Setter Property="Fill" Value="{DynamicResource DockApplicationAccentForegroundBrush}" />
+              </Style>
+            </Path.Styles>
+          </Path>
+        </Button>
+      </DataTemplate>
+    </Setter>
+
     <Setter Property="Template">
       <ControlTemplate>
         <DockPanel x:Name="PART_DockPanel"
@@ -76,7 +126,7 @@
         </DockPanel>
       </ControlTemplate>
     </Setter>
-    
+ 
     <Style Selector="^[TabsLayout=Top]/template/ Grid#PART_Grid">
       <Setter Property="DockPanel.Dock" Value="Top" />
       <Setter Property="Width" Value="NaN" />
---FILE---
@@ -188,25 +188,14 @@
                   BorderBrush="{TemplateBinding BorderBrush}"
                   BorderThickness="{TemplateBinding BorderThickness}"
                   ContextMenu="{DynamicResource DocumentTabStripItemContextMenu}"
+                  Padding="{TemplateBinding Padding}"
                   DockProperties.IsDragArea="True"
                   DockProperties.IsDropArea="True"
                   DockProperties.IsDockTarget="True"
                   DockProperties.ShowDockIndicatorOnly="True"
                   DockProperties.IndicatorDockOperation="Fill">
             <DockableControl TrackingMode="Tab">
               <DockPanel Background="Transparent">
-                <Panel DockPanel.Dock="Left"
-                       Background="Transparent"
-                       Width="{Binding Padding.Left, RelativeSource={RelativeSource TemplatedParent}}" />
-                <Panel DockPanel.Dock="Right"
-                       Background="Transparent"
-                       Width="{Binding Padding.Right, RelativeSource={RelativeSource TemplatedParent}}" />
-                <Panel DockPanel.Dock="Top"
-                       Background="Transparent"
-                       Height="{Binding Padding.Top, RelativeSource={RelativeSource TemplatedParent}}" />
-                <Panel DockPanel.Dock="Bottom"
-                       Background="Transparent"
-                       Height="{Binding Padding.Bottom, RelativeSource={RelativeSource TemplatedParent}}" />
                 <StackPanel Background="Transparent"
                             Orientation="Horizontal"
                             Spacing="2">
@@ -219,42 +208,8 @@
                   <ContentPresenter ContentTemplate="{Binding $parent[DocumentControl].ModifiedTemplate}"
                                     IsVisible="{Binding IsModified}"
                                     Content="{Binding}" />
-                  <Button x:Name="PART_CloseButton"
-                          Command="{Binding Owner.Factory.CloseDockable}"
-                          CommandParameter="{Binding}">
-                    <Button.IsVisible>
-                      <MultiBinding Converter="{x:Static BoolConverters.And}">
-                        <Binding Path="CanClose" />
-                        <MultiBinding Converter="{x:Static converters:CanRemoveDockableConverter.Instance}">
-                          <Binding Path="((core:IDock)Owner).CanCloseLastDockable" FallbackValue="{x:True}" />
-                          <Binding Path="((core:IDock)Owner).VisibleDockables.Count" FallbackValue="0" />
-                        </MultiBinding>
-                      </MultiBinding>
-                    </Button.IsVisible>
-                    <Button.Styles>
-                      <Style Selector="Button">
-                        <Setter Property="BorderThickness" Value="0" />
-                        <Setter Property="Padding" Value="0" />
-                        <Setter Property="Margin" Value="0" />
-                        <Setter Property="Width" Value="14" />
-                        <Setter Property="Height" Value="14" />
-                        <Setter Property="Background" Value="Transparent" />
-                        <Style Selector="^:pointerover">
-                          <Setter Property="Background" Value="{DynamicResource DockApplicationAccentBrushHigh}" />
-                        </Style>
-                      </Style>
-                    </Button.Styles>
-                    <Path x:Name="PART_ClosePath">
-                      <Path.Styles>
-                        <Style Selector="Path">
-                          <Setter Property="Margin" Value="2" />
-                          <Setter Property="Stretch" Value="Uniform" />
-                          <Setter Property="UseLayoutRounding" Value="False" />
-                          <Setter Property="Data" Value="{DynamicResource DockIconCloseGeometry}" />
-                        </Style>
-                      </Path.Styles>
-                    </Path>
-                  </Button>
+                  <ContentPresenter ContentTemplate="{Binding $parent[DocumentControl].CloseTemplate}"
+                                    Content="{Binding}" />
                 </StackPanel>
               </DockPanel>
             </DockableControl>
@@ -263,14 +218,6 @@
       </ControlTemplate>
     </Setter>
 
-    <Style Selector="^:selected /template/ Path#PART_ClosePath">
-      <Setter Property="Fill" Value="{DynamicResource DockApplicationAccentForegroundBrush}" />
-    </Style>
-
-    <Style Selector="^:pointerover /template/ Path#PART_ClosePath">
-      <Setter Property="Fill" Value="{DynamicResource DockApplicationAccentForegroundBrush}" />
-    </Style>
-
     <Style Selector="^:not(:active):selected">
       <Setter Property="Background" Value="{DynamicResource DockThemeBorderLowBrush}" />
       <Setter Property="Foreground" Value="{DynamicResource DockThemeForegroundBrush}" />
---FILE---
@@ -105,25 +105,14 @@
                   BorderBrush="{TemplateBinding BorderBrush}"
                   BorderThickness="{TemplateBinding BorderThickness}"
                   ContextMenu="{DynamicResource ToolTabStripItemContextMenu}"
+                  Padding="{TemplateBinding Padding}"
                   DockProperties.IsDragArea="True"
                   DockProperties.IsDropArea="True"
                   DockProperties.IsDockTarget="True"
                   DockProperties.ShowDockIndicatorOnly="True"
                   DockProperties.IndicatorDockOperation="Fill">
             <DockableControl TrackingMode="Tab">
               <DockPanel Background="Transparent">
-                <Panel DockPanel.Dock="Left"
-                       Background="Transparent"
-                       Width="{Binding Padding.Left, RelativeSource={RelativeSource TemplatedParent}}" />
-                <Panel DockPanel.Dock="Right"
-                       Background="Transparent"
-                       Width="{Binding Padding.Right, RelativeSource={RelativeSource TemplatedParent}}" />
-                <Panel DockPanel.Dock="Top"
-                       Background="Transparent"
-                       Height="{Binding Padding.Top, RelativeSource={RelativeSource TemplatedParent}}" />
-                <Panel DockPanel.Dock="Bottom"
-                       Background="Transparent"
-                       Height="{Binding Padding.Bottom, RelativeSource={RelativeSource TemplatedParent}}" />
                 <StackPanel x:Name="DragTool"
                             Background="Transparent"
                             Orientation="Horizontal"
---FILE---
@@ -35,6 +35,12 @@ public class DocumentControl : TemplatedControl
     public static readonly StyledProperty<IDataTemplate> ModifiedTemplateProperty = 
         AvaloniaProperty.Register<DocumentControl, IDataTemplate>(nameof(ModifiedTemplate));
 
+    /// <summary>
+    /// Define the <see cref="CloseTemplate"/> property.
+    /// </summary>
+    public static readonly StyledProperty<IDataTemplate> CloseTemplateProperty = 
+        AvaloniaProperty.Register<DocumentControl, IDataTemplate>(nameof(CloseTemplate));
+
     /// <summary>
     /// Define the <see cref="IsActive"/> property.
     /// </summary>
@@ -74,6 +80,15 @@ public IDataTemplate ModifiedTemplate
         set => SetValue(ModifiedTemplateProperty, value);
     }
 
+    /// <summary>
+    /// Gets or sets tab close template.
+    /// </summary>
+    public IDataTemplate CloseTemplate
+    {
+        get => GetValue(CloseTemplateProperty);
+        set => SetValue(CloseTemplateProperty, value);
+    }
+
     /// <summary>
     /// Gets or sets if this is the currently active dockable.
     /// </summary>
---FILE---
@@ -185,7 +185,8 @@ private WindowDragHelper CreateDragHelper()
                             !WindowDragHelper.IsChildOfType<Button>(this, s);
 
                 if (!allow &&
-                    Items is { Count: 1 })
+                    Items is { } items && items.Count == 1 &&
+                    DataContext is Dock.Model.Core.IDock { CanCloseLastDockable: false })
                 {
                     allow = true;
                 }
---FILE---
@@ -6,7 +6,6 @@
 using Avalonia.VisualTree;
 using Dock.Avalonia.Controls;
 using Dock.Avalonia.Contract;
-using Dock.Model.Controls;
 using Dock.Model.Core;
 using Dock.Settings;
 
@@ -353,10 +352,7 @@ public void Process(Point point, Vector delta, EventType eventType, DragAction d
                             _context.DragOffset = DragOffsetCalculator.CalculateOffset(
                                 _context.DragControl, inputActiveDockControl, _context.DragStartPoint);
 
-                            if (targetDockable.Owner is IDocumentDock { VisibleDockables.Count: > 1 } or not IDocumentDock)
-                            {
-                                _dragPreviewHelper.Show(targetDockable, sp, _context.DragOffset);
-                            }
+                            _dragPreviewHelper.Show(targetDockable, sp, _context.DragOffset);
                         }
                         _context.DoDragDrop = true;
                     }
---FILE---
@@ -80,6 +80,7 @@ private void PointerPressed(object? sender, PointerPressedEventArgs e)
             if (_draggedContainer is not null)
             {
                 SetDraggingPseudoClasses(_draggedContainer, true);
+                _draggedContainer.SetCurrentValue(Visual.ZIndexProperty, 1);
             }
 
             AddTransforms(_itemsControl);
@@ -114,6 +115,8 @@ private void Released()
             return;
         }
 
+        _draggedContainer?.ClearValue(Visual.ZIndexProperty);
+        
         RemoveTransforms(_itemsControl);
 
         if (_itemsControl is not null)
---FILE---
@@ -38,6 +38,10 @@
                               ItemsPanel="{TemplateBinding ItemsPanel}" />
             </ScrollViewer>
           </Border>
+          <Border Name="PART_BorderLeftFill"
+                  IsHitTestVisible="False" />
+          <Border Name="PART_BorderRightFill"
+                  IsHitTestVisible="False" />
           <Border Name="PART_BorderFill"
                   DockProperties.IsDropArea="True"
                   DockProperties.IsDockTarget="True"
@@ -73,6 +77,18 @@
     </Style>
 
     <Style Selector="^/template/ Border#PART_BorderFill">
+      <Setter Property="Background" Value="Transparent" />
+      <Setter Property="BorderBrush" Value="Transparent" />
+      <Setter Property="BorderThickness" Value="0" />
+    </Style>
+
+    <Style Selector="^/template/ Border#PART_BorderLeftFill">
+      <Setter Property="Background" Value="Transparent" />
+      <Setter Property="BorderBrush" Value="{DynamicResource DockThemeBorderLowBrush}" />
+      <Setter Property="BorderThickness" Value="0 1 0  0" />
+    </Style>
+
+    <Style Selector="^/template/ Border#PART_BorderRightFill">
       <Setter Property="Background" Value="Transparent" />
       <Setter Property="BorderBrush" Value="{DynamicResource DockThemeBorderLowBrush}" />
       <Setter Property="BorderThickness" Value="0 1 0  0" />
---FILE---
@@ -91,7 +91,7 @@
     <Setter Property="Background" Value="Transparent" />
     <Setter Property="Foreground" Value="{DynamicResource DockThemeForegroundBrush}" />
     <Setter Property="BorderBrush" Value="{DynamicResource DockThemeBorderLowBrush}" />
-    <Setter Property="BorderThickness" Value="0 1 0 0" />
+    <Setter Property="BorderThickness" Value="0 0 0 0" />
     <Setter Property="Margin" Value="0" />
     <Setter Property="Padding" Value="4 1 4 0" />
 
---FILE---
@@ -3,10 +3,11 @@
 using System;
 using Avalonia;
 using Avalonia.Controls;
-using Avalonia.Controls.Generators;
 using Avalonia.Controls.Metadata;
+using Avalonia.Controls.Presenters;
 using Avalonia.Controls.Primitives;
-using Avalonia.Styling;
+using Avalonia.Media;
+using Avalonia.Reactive;
 
 namespace Dock.Avalonia.Controls;
 
@@ -16,6 +17,9 @@ namespace Dock.Avalonia.Controls;
 [PseudoClasses(":create")]
 public class ToolTabStrip : TabStrip
 {
+    private IDisposable? _dispose1;
+    private IDisposable? _dispose2;
+
     /// <summary>
     /// Defines the <see cref="CanCreateItem"/> property.
     /// </summary>
@@ -42,6 +46,83 @@ public ToolTabStrip()
         UpdatePseudoClasses(CanCreateItem);
     }
 
+    /// <inheritdoc/>
+    protected override void OnApplyTemplate(TemplateAppliedEventArgs e)
+    {
+        base.OnApplyTemplate(e);
+
+        var borderLeftFill = e.NameScope.Find<Border>("PART_BorderLeftFill");
+        var borderRightFill = e.NameScope.Find<Border>("PART_BorderRightFill");
+        var itemsPresenter = e.NameScope.Find<ItemsPresenter>("PART_ItemsPresenter");
+
+        itemsPresenter?.GetObservable(Border.BoundsProperty)
+            .Subscribe(new AnonymousObserver<Rect>(bounds =>
+            {
+                UpdateBorders(SelectedIndex, bounds, borderLeftFill, borderRightFill);
+            }));
+
+        this.GetObservable(SelectedItemProperty)
+            .Subscribe(new AnonymousObserver<object?>(selectedItem =>
+            {
+                UpdateBorders(SelectedIndex, itemsPresenter?.Bounds ?? new Rect(), borderLeftFill, borderRightFill);
+
+                _dispose1?.Dispose();
+                _dispose2?.Dispose();
+
+                if (selectedItem is null)
+                {
+                    return;
+                }
+
+                // TODO: Use generator events instead of SelectedItemProperty to get containers and hook observers.
+                var selectedTabStripItem = ContainerFromItem(selectedItem) as ToolTabStripItem;
+                _dispose1 = selectedTabStripItem?.GetObservable(Control.RenderTransformProperty)
+                    .Subscribe(new AnonymousObserver<ITransform?>(_ =>
+                    {
+                        UpdateBorders(SelectedIndex, itemsPresenter?.Bounds ?? new Rect(), borderLeftFill, borderRightFill);
+                    }));
+                _dispose2 = selectedTabStripItem?.GetObservable(Control.BoundsProperty)
+                    .Subscribe(new AnonymousObserver<Rect>(_ =>
+                    {
+                        UpdateBorders(SelectedIndex, itemsPresenter?.Bounds ?? new Rect(), borderLeftFill, borderRightFill);
+                    }));
+            }));
+
+        this.GetObservable(BoundsProperty)
+            .Subscribe(new AnonymousObserver<Rect>(_ =>
+            {
+                UpdateBorders(SelectedIndex, itemsPresenter?.Bounds ?? new Rect(), borderLeftFill, borderRightFill);
+            }));
+    }
+
+    private void UpdateBorders(int selectedIndex, Rect bounds, Border? borderLeftFill, Border? borderRightFill)
+    {
+        if (selectedIndex >= 0 && selectedIndex < Items.Count && Items.Count != 1)
+        {
+            var selectedTabStripItem = ContainerFromIndex(selectedIndex) as ToolTabStripItem;
+
+            var width = selectedTabStripItem?.Bounds.Width ?? 0.0;
+            var x = selectedTabStripItem?.Bounds.X ?? 0.0;
+            
+            var translateX = selectedTabStripItem?.RenderTransform?.Value.M31 ?? 0.0;
+
+            x += translateX;
+
+            var leftMargin = new Thickness(0, 0, Bounds.Width - x, 0);
+            var rightMargin = new Thickness(x + width, 0, 0, 0);
+            borderLeftFill?.SetCurrentValue(Border.MarginProperty, leftMargin);
+            borderRightFill?.SetCurrentValue(Border.MarginProperty, rightMargin);
+
+        }
+        else
+        {
+            var leftMargin = new Thickness(0, 0, bounds.Width, 0);
+            var rightMargin = new Thickness(bounds.Width, 0, 0, 0);
+            borderLeftFill?.SetCurrentValue(Border.MarginProperty, leftMargin);
+            borderRightFill?.SetCurrentValue(Border.MarginProperty, rightMargin);
+        }
+    }
+
     /// <inheritdoc/>
     protected override Control CreateContainerForItemOverride(object? item, int index, object? recycleKey)
     {
---FILE---
@@ -1,4 +1,4 @@
-﻿<Project>
+<Project>
   <PropertyGroup>
     <VersionPrefix>11.3.2</VersionPrefix>
     <VersionSuffix></VersionSuffix>
---FILE---
@@ -1,13 +1,15 @@
-﻿// Copyright (c) Wiesław Šoltés. All rights reserved.
+// Copyright (c) Wiesław Šoltés. All rights reserved.
 // Licensed under the MIT license. See LICENSE file in the project root for details.
 using System;
+using System.Collections.Generic;
 using Avalonia;
 using Avalonia.Controls;
 using Avalonia.Controls.Metadata;
 using Avalonia.Controls.Presenters;
 using Avalonia.Controls.Primitives;
 using Avalonia.Media;
 using Avalonia.Reactive;
+using Avalonia.VisualTree;
 
 namespace Dock.Avalonia.Controls;
 
@@ -17,8 +19,10 @@ namespace Dock.Avalonia.Controls;
 [PseudoClasses(":create")]
 public class ToolTabStrip : TabStrip
 {
-    private IDisposable? _dispose1;
-    private IDisposable? _dispose2;
+    private readonly Dictionary<ToolTabStripItem, IDisposable[]> _containerObservables = new();
+    private Border? _borderLeftFill;
+    private Border? _borderRightFill;
+    private ItemsPresenter? _itemsPresenter;
 
     /// <summary>
     /// Defines the <see cref="CanCreateItem"/> property.
@@ -51,52 +55,90 @@ protected override void OnApplyTemplate(TemplateAppliedEventArgs e)
     {
         base.OnApplyTemplate(e);
 
-        var borderLeftFill = e.NameScope.Find<Border>("PART_BorderLeftFill");
-        var borderRightFill = e.NameScope.Find<Border>("PART_BorderRightFill");
-        var itemsPresenter = e.NameScope.Find<ItemsPresenter>("PART_ItemsPresenter");
+        _borderLeftFill = e.NameScope.Find<Border>("PART_BorderLeftFill");
+        _borderRightFill = e.NameScope.Find<Border>("PART_BorderRightFill");
+        _itemsPresenter = e.NameScope.Find<ItemsPresenter>("PART_ItemsPresenter");
 
-        itemsPresenter?.GetObservable(Border.BoundsProperty)
-            .Subscribe(new AnonymousObserver<Rect>(bounds =>
-            {
-                UpdateBorders(SelectedIndex, bounds, borderLeftFill, borderRightFill);
-            }));
+        // Subscribe to items presenter bounds changes
+        _itemsPresenter?.GetObservable(Border.BoundsProperty)
+            .Subscribe(new AnonymousObserver<Rect>(_ => UpdateBorders()));
 
+        // Subscribe to selected item changes
         this.GetObservable(SelectedItemProperty)
-            .Subscribe(new AnonymousObserver<object?>(selectedItem =>
-            {
-                UpdateBorders(SelectedIndex, itemsPresenter?.Bounds ?? new Rect(), borderLeftFill, borderRightFill);
+            .Subscribe(new AnonymousObserver<object?>(_ => UpdateBorders()));
+
+        // Subscribe to bounds changes
+        this.GetObservable(BoundsProperty)
+            .Subscribe(new AnonymousObserver<Rect>(_ => UpdateBorders()));
+
+        // Update borders initially
+        UpdateBorders();
+    }
+
+    /// <inheritdoc/>
+    protected override void PrepareContainerForItemOverride(Control container, object? item, int index)
+    {
+        base.PrepareContainerForItemOverride(container, item, index);
 
-                _dispose1?.Dispose();
-                _dispose2?.Dispose();
+        if (container is ToolTabStripItem tabStripItem)
+        {
+            // Subscribe to container lifecycle events
+            tabStripItem.AttachedToVisualTree += OnContainerAttachedToVisualTree;
+            tabStripItem.DetachedFromVisualTree += OnContainerDetachedFromVisualTree;
+        }
+    }
 
-                if (selectedItem is null)
+    private void OnContainerAttachedToVisualTree(object? sender, VisualTreeAttachmentEventArgs e)
+    {
+        if (sender is ToolTabStripItem tabStripItem)
+        {
+            // Unsubscribe from events first to avoid duplicates
+            if (_containerObservables.TryGetValue(tabStripItem, out var existingDisposables))
+            {
+                foreach (var disposable in existingDisposables)
                 {
-                    return;
+                    disposable?.Dispose();
                 }
+                _containerObservables.Remove(tabStripItem);
+            }
 
-                // TODO: Use generator events instead of SelectedItemProperty to get containers and hook observers.
-                var selectedTabStripItem = ContainerFromItem(selectedItem) as ToolTabStripItem;
-                _dispose1 = selectedTabStripItem?.GetObservable(Control.RenderTransformProperty)
-                    .Subscribe(new AnonymousObserver<ITransform?>(_ =>
-                    {
-                        UpdateBorders(SelectedIndex, itemsPresenter?.Bounds ?? new Rect(), borderLeftFill, borderRightFill);
-                    }));
-                _dispose2 = selectedTabStripItem?.GetObservable(Control.BoundsProperty)
-                    .Subscribe(new AnonymousObserver<Rect>(_ =>
-                    {
-                        UpdateBorders(SelectedIndex, itemsPresenter?.Bounds ?? new Rect(), borderLeftFill, borderRightFill);
-                    }));
-            }));
+            // Subscribe to container-specific observables for border updates
+            var renderTransformDisposable = tabStripItem.GetObservable(Control.RenderTransformProperty)
+                .Subscribe(new AnonymousObserver<ITransform?>(_ => UpdateBorders()));
+            
+            var boundsDisposable = tabStripItem.GetObservable(Control.BoundsProperty)
+                .Subscribe(new AnonymousObserver<Rect>(_ => UpdateBorders()));
 
-        this.GetObservable(BoundsProperty)
-            .Subscribe(new AnonymousObserver<Rect>(_ =>
+            // Store the disposables for this container
+            _containerObservables[tabStripItem] = new[] { renderTransformDisposable, boundsDisposable };
+        }
+    }
+
+    private void OnContainerDetachedFromVisualTree(object? sender, VisualTreeAttachmentEventArgs e)
+    {
+        if (sender is ToolTabStripItem tabStripItem)
+        {
+            // Clean up observables when container is detached
+            if (_containerObservables.TryGetValue(tabStripItem, out var disposables))
             {
-                UpdateBorders(SelectedIndex, itemsPresenter?.Bounds ?? new Rect(), borderLeftFill, borderRightFill);
-            }));
+                foreach (var disposable in disposables)
+                {
+                    disposable?.Dispose();
+                }
+                _containerObservables.Remove(tabStripItem);
+            }
+
+            // Unsubscribe from lifecycle events
+            tabStripItem.AttachedToVisualTree -= OnContainerAttachedToVisualTree;
+            tabStripItem.DetachedFromVisualTree -= OnContainerDetachedFromVisualTree;
+        }
     }
 
-    private void UpdateBorders(int selectedIndex, Rect bounds, Border? borderLeftFill, Border? borderRightFill)
+    private void UpdateBorders()
     {
+        var selectedIndex = SelectedIndex;
+        var bounds = _itemsPresenter?.Bounds ?? new Rect();
+        
         if (selectedIndex >= 0 && selectedIndex < Items.Count && Items.Count != 1)
         {
             var selectedTabStripItem = ContainerFromIndex(selectedIndex) as ToolTabStripItem;
@@ -110,16 +152,15 @@ private void UpdateBorders(int selectedIndex, Rect bounds, Border? borderLeftFil
 
             var leftMargin = new Thickness(0, 0, Bounds.Width - x, 0);
             var rightMargin = new Thickness(x + width, 0, 0, 0);
-            borderLeftFill?.SetCurrentValue(Border.MarginProperty, leftMargin);
-            borderRightFill?.SetCurrentValue(Border.MarginProperty, rightMargin);
-
+            _borderLeftFill?.SetCurrentValue(Border.MarginProperty, leftMargin);
+            _borderRightFill?.SetCurrentValue(Border.MarginProperty, rightMargin);
         }
         else
         {
             var leftMargin = new Thickness(0, 0, bounds.Width, 0);
             var rightMargin = new Thickness(bounds.Width, 0, 0, 0);
-            borderLeftFill?.SetCurrentValue(Border.MarginProperty, leftMargin);
-            borderRightFill?.SetCurrentValue(Border.MarginProperty, rightMargin);
+            _borderLeftFill?.SetCurrentValue(Border.MarginProperty, leftMargin);
+            _borderRightFill?.SetCurrentValue(Border.MarginProperty, rightMargin);
         }
     }
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description is a generic placeholder that doesn't describe any changes, while the code implements extensive drag-and-drop functionality, scrolling improvements, diagnostic features, and UI enhancements across 37 files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description contains only boilerplate text about a background agent, completely failing to document the substantial drag-and-drop system, tab item lifetime management, diagnostic tools, and layout improvements actually implemented.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** The description is a placeholder that provides no information about the changes, while the code implements a comprehensive drag-and-drop system for tab items, scrolling enhancements, diagnostic features, and multiple UI improvements across many files.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [x] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [ ] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

The description is a placeholder that provides no information, while the code implements drag-and-drop for tab items, scrolling improvements, diagnostic features, close button templates, window drag helpers, and many UI enhancements. The title mentions container lifetime observation but doesn't capture the full scope of changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
