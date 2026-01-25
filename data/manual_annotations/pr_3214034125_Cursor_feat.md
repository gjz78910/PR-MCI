# PR Annotation: 3214034125

## 📊 PR Metadata

- **PR ID:** 3214034125
- **PR Number:** #681
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/wizarrrr/wizarr/pull/681

## 📈 Code Change Statistics

- **Files Changed:** 9
  - Source files: 9
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +965 / -513 (total churn: 1478)
- **File types:** .html:7|.css:2

---

## 📝 PR Title

```
Redesign settings page for mobile elegance
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

app/templates/settings/index.html|app/static/css/settings-custom.css|app/static/src/style.css|app/templates/settings/admins.html|app/templates/settings/general.html|app/templates/settings/notifications.html|app/templates/settings/servers.html|app/templates/settings/wizard/index.html|app/templates/settings/wizard/bundles.html

---

## 🔧 Code Patches (Full Diffs)

@@ -1,154 +1,168 @@
-{# templates/settings/page.html #} {% extends "base.html" %} {% block title %}{{
-_("Settings") }}{% endblock %} {% block main %}
-<section class="flex flex-col items-center justify-center px-6 py-8">
-    <div class="w-full max-w-md space-y-6">
-        <div class="flex gap-2">
+{# templates/settings/index.html #}
+{% extends "base.html" %}
+{% block title %}{{ _("Settings") }}{% endblock %}
+{% block main %}
+<div class="min-h-screen bg-gray-50 dark:bg-gray-900">
+    <!-- Mobile header with menu toggle -->
+    <div class="lg:hidden fixed top-0 left-0 right-0 z-40 bg-white dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700">
+        <div class="flex items-center justify-between px-4 h-16">
+            <h1 class="text-xl font-semibold text-gray-800 dark:text-white">{{ _("Settings") }}</h1>
             <button
-                class="tab-btn flex-1 flex items-center justify-center gap-1"
-                hx-get="{{ url_for('settings.general_settings') }}"
-                hx-target="#tab-body"
-                hx-swap="innerHTML"
-                hx-trigger="load,click"
-                {#
-                ←
-                load
-                FIRST
-                +
-                every
-                click
-                #}
+                id="mobile-menu-toggle"
+                class="p-2 rounded-md text-gray-500 hover:text-gray-600 hover:bg-gray-100 dark:text-gray-400 dark:hover:text-gray-300 dark:hover:bg-gray-700 focus:outline-none focus:ring-2 focus:ring-inset focus:ring-primary"
+                aria-label="Toggle menu"
             >
-                <svg
-                    class="w-6 h-6 text-gray-800 dark:text-white"
-                    aria-hidden="true"
-                    xmlns="http://www.w3.org/2000/svg"
-                    width="24"
-                    height="24"
-                    fill="currentColor"
-                    viewBox="0 0 24 24"
-                >
-                    <path
-                        fill-rule="evenodd"
-                        d="M5 5a2 2 0 0 0-2 2v3a1 1 0 0 0 1 1h16a1 1 0 0 0 1-1V7a2 2 0 0 0-2-2H5Zm9 2a1 1 0 1 0 0 2h.01a1 1 0 1 0 0-2H14Zm3 0a1 1 0 1 0 0 2h.01a1 1 0 1 0 0-2H17ZM3 17v-3a1 1 0 0 1 1-1h16a1 1 0 0 1 1 1v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Zm11-2a1 1 0 1 0 0 2h.01a1 1 0 1 0 0-2H14Zm3 0a1 1 0 1 0 0 2h.01a1 1 0 1 0 0-2H17Z"
-                        clip-rule="evenodd"
-                    />
+                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
+                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"></path>
                 </svg>
-
-                {{ _("General") }}
             </button>
+        </div>
+    </div>
 
-            <button
-                class="tab-btn flex-1 flex items-center justify-center gap-1"
-                hx-get="{{ url_for('notify.list_agents') }}"
-                hx-target="#tab-body"
-                hx-swap="innerHTML"
-                hx-trigger="click"
-                {#
-                ←
-                only
-                on
-                click
-                #}
-            >
-                <svg
-                    class="w-6 h-6 text-gray-800 dark:text-white"
-                    aria-hidden="true"
-                    xmlns="http://www.w3.org/2000/svg"
-                    width="24"
-                    height="24"
-                    fill="currentColor"
-                    viewBox="0 0 24 24"
-                >
-                    <path
-                        d="M17.133 12.632v-1.8a5.407 5.407 0 0 0-4.154-5.262.955.955 0 0 0 .021-.106V3.1a1 1 0 0 0-2 0v2.364a.933.933 0 0 0 .021.106 5.406 5.406 0 0 0-4.154 5.262v1.8C6.867 15.018 5 15.614 5 16.807 5 17.4 5 18 5.538 18h12.924C19 18 19 17.4 19 16.807c0-1.193-1.867-1.789-1.867-4.175Zm-13.267-.8a1 1 0 0 1-1-1 9.424 9.424 0 0 1 2.517-6.391A1.001 1.001 0 1 1 6.854 5.8a7.43 7.43 0 0 0-1.988 5.037 1 1 0 0 1-1 .995Zm16.268 0a1 1 0 0 1-1-1A7.431 7.431 0 0 0 17.146 5.8a1 1 0 0 1 1.471-1.354 9.424 9.424 0 0 1 2.517 6.391 1 1 0 0 1-1 .995ZM8.823 19a3.453 3.453 0 0 0 6.354 0H8.823Z"
-                    />
-                </svg>
+    <!-- Sidebar navigation -->
+    <aside
+        id="sidebar"
+        class="fixed left-0 z-30 w-72 h-full transition-transform -translate-x-full lg:translate-x-0 lg:static lg:inset-0"
+        aria-label="Sidebar"
+    >
+        <div class="h-full px-3 py-4 overflow-y-auto bg-white dark:bg-gray-800 border-r border-gray-200 dark:border-gray-700">
+            <!-- Desktop header -->
+            <div class="hidden lg:block mb-8 px-3">
+                <h1 class="text-2xl font-bold text-gray-800 dark:text-white">{{ _("Settings") }}</h1>
+                <p class="mt-1 text-sm text-gray-600 dark:text-gray-400">{{ _("Manage your application preferences") }}</p>
+            </div>
 
-                {{ _("Alerts") }}
-            </button>
+            <!-- Navigation items -->
+            <ul class="space-y-2 font-medium">
+                <li>
+                    <button
+                        class="settings-nav-item flex items-center w-full p-3 text-gray-900 rounded-lg dark:text-white hover:bg-gray-100 dark:hover:bg-gray-700 group"
+                        hx-get="{{ url_for('settings.general_settings') }}"
+                        hx-target="#settings-content"
+                        hx-swap="innerHTML"
+                        hx-trigger="load,click"
+                        hx-on="htmx:afterRequest: highlightNavItem(this)"
+                    >
+                        <svg class="w-5 h-5 text-gray-500 transition duration-75 dark:text-gray-400 group-hover:text-gray-900 dark:group-hover:text-white" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
+                            <path fill-rule="evenodd" d="M11.49 3.17c-.38-1.56-2.6-1.56-2.98 0a1.532 1.532 0 01-2.286.948c-1.372-.836-2.942.734-2.106 2.106.54.886.061 2.042-.947 2.287-1.561.379-1.561 2.6 0 2.978a1.532 1.532 0 01.947 2.287c-.836 1.372.734 2.942 2.106 2.106a1.532 1.532 0 012.287.947c.379 1.561 2.6 1.561 2.978 0a1.533 1.533 0 012.287-.947c1.372.836 2.942-.734 2.106-2.106a1.533 1.533 0 01.947-2.287c1.561-.379 1.561-2.6 0-2.978a1.532 1.532 0 01-.947-2.287c.836-1.372-.734-2.942-2.106-2.106a1.532 1.532 0 01-2.287-.947zM10 13a3 3 0 100-6 3 3 0 000 6z" clip-rule="evenodd"></path>
+                        </svg>
+                        <span class="ml-3">{{ _("General") }}</span>
+                    </button>
+                </li>
+                <li>
+                    <button
+                        class="settings-nav-item flex items-center w-full p-3 text-gray-900 rounded-lg dark:text-white hover:bg-gray-100 dark:hover:bg-gray-700 group"
+                        hx-get="{{ url_for('notify.list_agents') }}"
+                        hx-target="#settings-content"
+                        hx-swap="innerHTML"
+                        hx-trigger="click"
+                        hx-on="htmx:afterRequest: highlightNavItem(this)"
+                    >
+                        <svg class="w-5 h-5 text-gray-500 transition duration-75 dark:text-gray-400 group-hover:text-gray-900 dark:group-hover:text-white" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
+                            <path d="M10 2a6 6 0 00-6 6v3.586l-.707.707A1 1 0 004 14h12a1 1 0 00.707-1.707L16 11.586V8a6 6 0 00-6-6zM10 18a3 3 0 01-3-3h6a3 3 0 01-3 3z"></path>
+                        </svg>
+                        <span class="ml-3">{{ _("Notifications") }}</span>
+                    </button>
+                </li>
+                <li>
+                    <button
+                        class="settings-nav-item flex items-center w-full p-3 text-gray-900 rounded-lg dark:text-white hover:bg-gray-100 dark:hover:bg-gray-700 group"
+                        hx-get="{{ url_for('media_servers.list_servers') }}"
+                        hx-target="#settings-content"
+                        hx-swap="innerHTML"
+                        hx-trigger="click"
+                        hx-on="htmx:afterRequest: highlightNavItem(this)"
+                    >
+                        <svg class="w-5 h-5 text-gray-500 transition duration-75 dark:text-gray-400 group-hover:text-gray-900 dark:group-hover:text-white" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
+                            <path fill-rule="evenodd" d="M2 5a2 2 0 012-2h12a2 2 0 012 2v2a2 2 0 01-2 2H4a2 2 0 01-2-2V5zm14 1a1 1 0 11-2 0 1 1 0 012 0zM2 13a2 2 0 012-2h12a2 2 0 012 2v2a2 2 0 01-2 2H4a2 2 0 01-2-2v-2zm14 1a1 1 0 11-2 0 1 1 0 012 0z" clip-rule="evenodd"></path>
+                        </svg>
+                        <span class="ml-3">{{ _("Media Servers") }}</span>
+                    </button>
+                </li>
+                <li>
+                    <button
+                        class="settings-nav-item flex items-center w-full p-3 text-gray-900 rounded-lg dark:text-white hover:bg-gray-100 dark:hover:bg-gray-700 group"
+                        hx-get="{{ url_for('admin_accounts.list_admins') }}"
+                        hx-target="#settings-content"
+                        hx-swap="innerHTML"
+                        hx-trigger="click"
+                        hx-on="htmx:afterRequest: highlightNavItem(this)"
+                    >
+                        <svg class="w-5 h-5 text-gray-500 transition duration-75 dark:text-gray-400 group-hover:text-gray-900 dark:group-hover:text-white" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
+                            <path d="M9 6a3 3 0 11-6 0 3 3 0 016 0zM17 6a3 3 0 11-6 0 3 3 0 016 0zM12.93 17c.046-.327.07-.66.07-1a6.97 6.97 0 00-1.5-4.33A5 5 0 0119 16v1h-6.07zM6 11a5 5 0 015 5v1H1v-1a5 5 0 015-5z"></path>
+                        </svg>
+                        <span class="ml-3">{{ _("Administrators") }}</span>
+                    </button>
+                </li>
+                <li>
+                    <button
+                        class="settings-nav-item flex items-center w-full p-3 text-gray-900 rounded-lg dark:text-white hover:bg-gray-100 dark:hover:bg-gray-700 group"
+                        hx-get="{{ url_for('wizard_admin.list_steps') }}"
+                        hx-target="#settings-content"
+                        hx-swap="innerHTML"
+                        hx-trigger="click"
+                        hx-on="htmx:afterRequest: highlightNavItem(this)"
+                    >
+                        <svg class="w-5 h-5 text-gray-500 transition duration-75 dark:text-gray-400 group-hover:text-gray-900 dark:group-hover:text-white" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
+                            <path fill-rule="evenodd" d="M6 2a2 2 0 00-2 2v12a2 2 0 002 2h8a2 2 0 002-2V7.414A2 2 0 0015.414 6L12 2.586A2 2 0 0010.586 2H6zm5 6a1 1 0 10-2 0v2H7a1 1 0 100 2h2v2a1 1 0 102 0v-2h2a1 1 0 100-2h-2V8z" clip-rule="evenodd"></path>
+                        </svg>
+                        <span class="ml-3">{{ _("Setup Wizard") }}</span>
+                    </button>
+                </li>
+            </ul>
+        </div>
+    </aside>
 
-            <button
-                class="tab-btn flex-1 flex items-center justify-center gap-1"
-                hx-get="{{ url_for('media_servers.list_servers') }}"
-                hx-target="#tab-body"
-                hx-swap="innerHTML"
-                hx-trigger="click"
-                {#
-                ←
-                only
-                on
-                click
-                #}
-            >
-                <svg
-                    class="w-6 h-6 text-gray-800 dark:text-white"
-                    aria-hidden="true"
-                    xmlns="http://www.w3.org/2000/svg"
-                    width="24"
-                    height="24"
-                    fill="currentColor"
-                    viewBox="0 0 24 24"
-                >
-                    <path
-                        d="M5 3h14a2 2 0 0 1 2 2v4H3V5a2 2 0 0 1 2-2ZM3 11h18v4H3v-4Zm0 6h18v2a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-2Z"
-                    />
-                </svg>
-                {{ _("Servers") }}
-            </button>
+    <!-- Mobile overlay -->
+    <div
+        id="sidebar-overlay"
+        class="fixed inset-0 z-20 bg-gray-900 bg-opacity-50 hidden lg:hidden"
+        onclick="toggleMobileMenu()"
+    ></div>
 
-            <button
-                class="tab-btn flex-1 flex items-center justify-center gap-1"
-                hx-get="{{ url_for('admin_accounts.list_admins') }}"
-                hx-target="#tab-body"
-                hx-swap="innerHTML"
-                hx-trigger="click"
-            >
-                <svg
-                    class="w-6 h-6 text-gray-800 dark:text-white"
-                    aria-hidden="true"
-                    xmlns="http://www.w3.org/2000/svg"
-                    width="24"
-                    height="24"
-                    fill="currentColor"
-                    viewBox="0 0 24 24"
-                >
-                    <path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z" />
-                </svg>
-                {{ _("Admins") }}
-            </button>
-
-            <button
-                class="tab-btn flex-1 flex items-center justify-center gap-1"
-                hx-get="{{ url_for('wizard_admin.list_steps') }}"
-                hx-target="#tab-body"
-                hx-swap="innerHTML"
-                hx-trigger="click"
-            >
-                <svg
-                    class="w-6 h-6 text-gray-800 dark:text-white"
-                    aria-hidden="true"
-                    xmlns="http://www.w3.org/2000/svg"
-                    width="24"
-                    height="24"
-                    fill="currentColor"
-                    viewBox="0 0 24 24"
-                >
-                    <path
-                        fill-rule="evenodd"
-                        d="M8 5a1 1 0 0 1 1-1h11a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-1a1 1 0 1 1 0-2h1V6H9a1 1 0 0 1-1-1Z"
-                        clip-rule="evenodd"
-                    />
-                    <path
-                        fill-rule="evenodd"
-                        d="M4 7a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2H4Zm0 11v-5.5h11V18H4Z"
-                        clip-rule="evenodd"
-                    />
-                </svg>
-                {{ _("Wizard") }}
-            </button>
+    <!-- Main content area -->
+    <main class="lg:ml-72 pt-16 lg:pt-0">
+        <div id="settings-content" class="p-4 lg:p-8 animate__animated animate__fadeIn">
+            <!-- Content will be loaded here via HTMX -->
         </div>
+    </main>
+</div>
 
-        <div id="tab-body" class="animate__animated animate__fadeIn"></div>
-    </div>
-</section>
+<script>
+    // Mobile menu toggle
+    function toggleMobileMenu() {
+        const sidebar = document.getElementById('sidebar');
+        const overlay = document.getElementById('sidebar-overlay');
+        
+        sidebar.classList.toggle('-translate-x-full');
+        overlay.classList.toggle('hidden');
+    }
+
+    // Add click event to mobile menu toggle button
+    document.getElementById('mobile-menu-toggle').addEventListener('click', toggleMobileMenu);
+
+    // Highlight active navigation item
+    function highlightNavItem(clickedItem) {
+        // Remove active class from all nav items
+        document.querySelectorAll('.settings-nav-item').forEach(item => {
+            item.classList.remove('bg-gray-100', 'dark:bg-gray-700');
+        });
+        
+        // Add active class to clicked item
+        clickedItem.classList.add('bg-gray-100', 'dark:bg-gray-700');
+        
+        // Close mobile menu if open
+        if (window.innerWidth < 1024) {
+            toggleMobileMenu();
+        }
+    }
+
+    // Set initial active state
+    document.addEventListener('DOMContentLoaded', function() {
+        const firstNavItem = document.querySelector('.settings-nav-item');
+        if (firstNavItem) {
+            firstNavItem.classList.add('bg-gray-100', 'dark:bg-gray-700');
+        }
+    });
+</script>
 {% endblock %}
---FILE---
@@ -0,0 +1,76 @@
+/* Settings Sidebar Styles */
+#sidebar {
+  background-color: white;
+  transition: transform 0.3s ease-in-out;
+}
+
+.dark #sidebar {
+  background-color: rgb(31 41 55);
+}
+
+@media (max-width: 1023px) {
+  #sidebar {
+    position: fixed;
+    top: 64px; /* Below mobile header */
+    bottom: 0;
+    box-shadow: 2px 0 5px rgba(0, 0, 0, 0.1);
+  }
+}
+
+/* Active nav item indicator */
+.settings-nav-item.active {
+  background-color: rgb(243 244 246);
+  position: relative;
+}
+
+.dark .settings-nav-item.active {
+  background-color: rgb(55 65 81);
+}
+
+.settings-nav-item.active::before {
+  content: '';
+  position: absolute;
+  left: 0;
+  top: 50%;
+  transform: translateY(-50%);
+  width: 3px;
+  height: 70%;
+  background-color: #fe4155;
+  border-radius: 0 2px 2px 0;
+}
+
+/* Smooth hover transitions */
+.settings-nav-item {
+  transition: all 0.2s ease;
+}
+
+/* Drag handle cursor */
+.drag {
+  cursor: grab;
+}
+
+.drag:active {
+  cursor: grabbing;
+}
+
+/* Sortable ghost element */
+.sortable-ghost {
+  opacity: 0.5;
+}
+
+/* Sortable drag element */
+.sortable-drag {
+  opacity: 0;
+}
+
+/* Improve mobile tap targets */
+@media (max-width: 640px) {
+  .settings-nav-item {
+    padding: 1rem;
+  }
+}
+
+/* Mobile menu transition */
+#sidebar-overlay {
+  transition: opacity 0.3s ease-in-out;
+}
\ No newline at end of file
---FILE---
@@ -1,4 +1,5 @@
-@import 'tailwindcss';
+@import 'tailwindcss/theme.css';
+@import 'tailwindcss/utilities.css';
 
 @plugin 'flowbite/plugin';
 @plugin '@tailwindcss/typography';
@@ -64,3 +65,67 @@ Make sure disabled buttons don't get the pointer cursor.
          focus:outline-hidden focus:ring-2 focus:ring-primary
          text-gray-700 dark:text-gray-300;
 }
+
+/* Settings Sidebar Styles */
+#sidebar {
+  @apply bg-white dark:bg-gray-800;
+  transition: transform 0.3s ease-in-out;
+}
+
+@media (max-width: 1023px) {
+  #sidebar {
+    position: fixed;
+    top: 64px; /* Below mobile header */
+    bottom: 0;
+    box-shadow: 2px 0 5px rgba(0, 0, 0, 0.1);
+  }
+}
+
+/* Active nav item indicator */
+.settings-nav-item.active {
+  @apply bg-gray-100 dark:bg-gray-700;
+  position: relative;
+}
+
+.settings-nav-item.active::before {
+  content: '';
+  position: absolute;
+  left: 0;
+  top: 50%;
+  transform: translateY(-50%);
+  width: 3px;
+  height: 70%;
+  @apply bg-primary;
+  border-radius: 0 2px 2px 0;
+}
+
+/* Smooth hover transitions */
+.settings-nav-item {
+  transition: all 0.2s ease;
+}
+
+/* Drag handle cursor */
+.drag {
+  cursor: grab;
+}
+
+.drag:active {
+  cursor: grabbing;
+}
+
+/* Sortable ghost element */
+.sortable-ghost {
+  @apply opacity-50;
+}
+
+/* Sortable drag element */
+.sortable-drag {
+  @apply opacity-0;
+}
+
+/* Improve mobile tap targets */
+@media (max-width: 640px) {
+  .settings-nav-item {
+    @apply p-4;
+  }
+}
---FILE---
@@ -1,53 +1,80 @@
 <div id="create-admin-modal"></div>
 
-<section class="py-8 animate__animated animate__fadeIn">
-    <div class="container px-4 mx-auto">
-        <h1 class="text-2xl font-bold mb-6 text-gray-900 dark:text-white">
-            {{ _("Administrators") }}
-        </h1>
+<div class="max-w-4xl mx-auto animate__animated animate__fadeIn">
+    <!-- Page header -->
+    <div class="mb-6">
+        <h2 class="text-2xl font-bold text-gray-900 dark:text-white">{{ _("Administrators") }}</h2>
+        <p class="mt-1 text-sm text-gray-600 dark:text-gray-400">{{ _("Manage admin accounts with full system access") }}</p>
+    </div>
 
-        <div class="grid grid-cols-1 gap-4 animate__animated" id="admins_grid">
-            {% for a in admins %}
-            <div class="flex items-center justify-between bg-white dark:bg-gray-800 rounded-lg shadow-xs p-4 border border-gray-200 dark:border-gray-700" data-admin-id="{{ a.id }}">
+    <!-- Admins list -->
+    <div class="space-y-4" id="admins_grid">
+        {% for a in admins %}
+        <div class="bg-white dark:bg-gray-800 shadow-sm rounded-lg border border-gray-200 dark:border-gray-700 hover:shadow-md transition-shadow duration-200" data-admin-id="{{ a.id }}">
+            <div class="p-4 sm:px-6 flex items-center justify-between">
                 <div class="flex items-center gap-3">
-                    <svg class="w-6 h-6 text-gray-500 dark:text-gray-400" xmlns="http://www.w3.org/2000/svg" fill="currentColor" viewBox="0 0 24 24">
-                        <path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/>
-                    </svg>
-                    <span class="text-gray-900 dark:text-white font-medium">{{ a.username }}</span>
+                    <div class="flex-shrink-0">
+                        <div class="w-10 h-10 bg-gray-200 dark:bg-gray-700 rounded-full flex items-center justify-center">
+                            <svg class="w-6 h-6 text-gray-600 dark:text-gray-400" fill="currentColor" viewBox="0 0 20 20">
+                                <path fill-rule="evenodd" d="M10 9a3 3 0 100-6 3 3 0 000 6zm-7 9a7 7 0 1114 0H3z" clip-rule="evenodd"/>
+                            </svg>
+                        </div>
+                    </div>
+                    <div>
+                        <h4 class="text-sm font-medium text-gray-900 dark:text-white">{{ a.username }}</h4>
+                        <p class="text-xs text-gray-500 dark:text-gray-400">{{ _("Administrator") }}</p>
+                    </div>
                 </div>
-                <div class="space-x-2">
+                
+                <div class="flex items-center gap-1">
                     <button hx-get="{{ url_for('admin_accounts.edit_admin', admin_id=a.id) }}"
                             hx-target="#create-admin-modal"
                             hx-trigger="click"
                             _="on htmx:afterOnLoad wait 10ms then remove .hidden to #modal"
-                            class="inline-flex items-center justify-center p-2 text-gray-800 rounded-lg hover:text-gray-900 hover:bg-gray-100 dark:text-white dark:hover:text-white dark:hover:bg-gray-600">
-                        <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
-                            <path d="M13.586 3.586a2 2 0 112.828 2.828l-.793.793-2.828-2.828.793-.793zM11.379 5.793L3 14.172V17h2.828l8.38-8.379-2.83-2.828z"></path>
+                            class="inline-flex items-center p-2 text-gray-700 rounded-md hover:bg-gray-100 dark:text-gray-300 dark:hover:bg-gray-700 transition-colors"
+                            title="{{ _('Edit admin') }}">
+                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"></path>
                         </svg>
                     </button>
                     <button hx-delete="{{ url_for('admin_accounts.delete_admin') }}?delete={{ a.id }}"
-                            hx-target="#tab-body" hx-swap="innerHTML swap:0.5s"
-                            hx-confirm="Are you sure you wish to delete {{ a.username }} ?"
-                            class="inline-flex items-center justify-center p-2 text-red-500 rounded-lg hover:text-white hover:bg-red-500 dark:text-red-400 dark:hover:text-white dark:hover:bg-red-600">
-                        <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
-                            <path fill-rule="evenodd" d="M9 2a1 1 0 00-.894.553L7.382 4H4a1 1 0 000 2v10a2 2 0 002 2h8a2 2 0 002-2V6a1 1 0 100-2h-3.382l-.724-1.447A1 1 0 0011 2H9zM7 8a1 1 0 012 0v6a1 1 0 11-2 0V8zm5-1a1 1 0 00-1 1v6a1 1 0 102 0V8a1 1 0 00-1-1z" clip-rule="evenodd"></path>
+                            hx-target="#settings-content" 
+                            hx-swap="innerHTML swap:0.5s"
+                            hx-confirm="{{ _('Are you sure you wish to delete') }} {{ a.username }}?"
+                            class="inline-flex items-center p-2 text-red-600 rounded-md hover:bg-red-100 dark:text-red-400 dark:hover:bg-red-900/40 transition-colors"
+                            title="{{ _('Delete admin') }}">
+                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>
                         </svg>
                     </button>
                 </div>
             </div>
-            {% else %}
-            <p class="text-gray-500 dark:text-gray-400">{{ _("No administrators yet.") }}</p>
-            {% endfor %}
         </div>
+        {% endfor %}
 
-        <div class="flex items-center justify-center mt-6">
+        <!-- Add admin button (always visible) -->
+        <div class="flex justify-center mt-6">
             <button hx-get="{{ url_for('admin_accounts.create_admin') }}"
                     hx-target="#create-admin-modal"
                     hx-trigger="click"
                     _="on htmx:afterOnLoad wait 10ms then remove .hidden to #modal"
-                    class="bg-primary hover:bg-amber-700 focus:ring-4 focus:outline-hidden focus:ring-amber-300 text-white font-medium rounded-lg px-5 py-2.5 text-sm dark:bg-primary dark:hover:bg-amber-700 dark:focus:ring-primary_hover">
-                {{ _("Add Admin") }}
+                    class="inline-flex items-center px-4 py-2 border border-transparent shadow-sm text-sm font-medium rounded-md text-white bg-primary hover:bg-amber-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary dark:focus:ring-offset-gray-800">
+                <svg class="w-4 h-4 mr-2" fill="currentColor" viewBox="0 0 20 20">
+                    <path fill-rule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clip-rule="evenodd"/>
+                </svg>
+                {{ _("Add Administrator") }}
             </button>
         </div>
     </div>
-</section> 
\ No newline at end of file
+
+    <!-- Empty state -->
+    {% if not admins %}
+    <div class="text-center py-12">
+        <svg class="mx-auto h-12 w-12 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z"></path>
+        </svg>
+        <h3 class="mt-2 text-sm font-medium text-gray-900 dark:text-white">{{ _("No administrators") }}</h3>
+        <p class="mt-1 text-sm text-gray-500 dark:text-gray-400">{{ _("Start by adding your first administrator account.") }}</p>
+    </div>
+    {% endif %}
+</div> 
\ No newline at end of file
---FILE---
@@ -1,100 +1,139 @@
-<section class="bg-gray-50 dark:bg-gray-900 animate__animated animate__fadeIn">
-  <div class="flex flex-col items-center justify-center px-6 py-8 mx-auto">
-    <div class="w-full bg-white rounded-lg shadow-sm dark:border sm:max-w-md xl:p-0 dark:bg-gray-800 dark:border-gray-700">
-      <div class="p-6 space-y-6 md:space-y-8 sm:p-8">
-        <div class="flex justify-between items-center">
-          <h1 class="text-xl font-bold leading-tight tracking-tight text-gray-900 md:text-2xl dark:text-white">
-            {{ _("General Settings") }}
-          </h1>
-        </div>
-
-        <form method="post" hx-post="{{ url_for('settings.general_settings') }}" hx-target="#tab-body" hx-swap="innerHTML" class="space-y-6">
-          {{ form.csrf_token }}
+<div class="max-w-4xl mx-auto animate__animated animate__fadeIn">
+    <!-- Page header -->
+    <div class="mb-6">
+        <h2 class="text-2xl font-bold text-gray-900 dark:text-white">{{ _("General Settings") }}</h2>
+        <p class="mt-1 text-sm text-gray-600 dark:text-gray-400">{{ _("Configure basic application settings and integrations") }}</p>
+    </div>
 
-          {# ───── Display ──────────────────────────────────────── #}
-          <div class="space-y-4">
-            <h2 class="text-lg font-semibold text-gray-900 dark:text-white">{{ _("Display") }}</h2>
-            <div>
-              {{ form.server_name.label(class="block mb-2 text-sm font-medium text-gray-900 dark:text-white") }}
-              {{ form.server_name(class="bg-gray-50 border border-gray-300 text-gray-900 sm:text-sm rounded-lg focus:ring-primary focus:border-primary block w-full p-2.5 dark:bg-gray-700 dark:border-gray-600 dark:placeholder-gray-400 dark:text-white") }}
-              {% for err in form.server_name.errors %}<p class="text-red-500 text-sm">{{ err }}</p>{% endfor %}
+    <!-- Settings form -->
+    <form method="post" hx-post="{{ url_for('settings.general_settings') }}" hx-target="#settings-content" hx-swap="innerHTML">
+        {{ form.csrf_token }}
+        
+        <div class="space-y-6">
+            <!-- Display Settings Card -->
+            <div class="bg-white dark:bg-gray-800 shadow-sm rounded-lg p-6">
+                <h3 class="text-lg font-medium text-gray-900 dark:text-white mb-4 flex items-center">
+                    <svg class="w-5 h-5 mr-2 text-gray-500 dark:text-gray-400" fill="currentColor" viewBox="0 0 20 20">
+                        <path fill-rule="evenodd" d="M7.83 2.77a1 1 0 011.32-.2l8 5a1 1 0 010 1.7l-8 5a1 1 0 01-1.54-.84V3.57a1 1 0 01.22-.64zM9 4.8v10.4L15.2 10 9 4.8z" clip-rule="evenodd"/>
+                    </svg>
+                    {{ _("Display") }}
+                </h3>
+                <div class="space-y-4">
+                    <div>
+                        {{ form.server_name.label(class="block text-sm font-medium text-gray-700 dark:text-gray-200 mb-1") }}
+                        {{ form.server_name(class="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:ring-primary focus:border-primary dark:bg-gray-700 dark:border-gray-600 dark:text-white sm:text-sm") }}
+                        {% for err in form.server_name.errors %}
+                            <p class="mt-1 text-sm text-red-600 dark:text-red-400">{{ err }}</p>
+                        {% endfor %}
+                        <p class="mt-1 text-xs text-gray-500 dark:text-gray-400">{{ _("This name will be displayed throughout the application") }}</p>
+                    </div>
+                </div>
             </div>
-          </div>
 
-          {# ───── Integrations ─────────────────────────────────── #}
-          <div class="space-y-4">
-            <h2 class="text-lg font-semibold text-gray-900 dark:text-white">{{ _("Integrations") }}</h2>
-            <div>
-              {{ form.overseerr_url.label(class="block mb-2 text-sm font-medium text-gray-900 dark:text-white") }}
-              {{ form.overseerr_url(
-                  class="bg-gray-50 border border-gray-300 text-gray-900 sm:text-sm rounded-lg focus:ring-primary focus:border-primary block w-full p-2.5 dark:bg-gray-700 dark:border-gray-600 dark:placeholder-gray-400 dark:text-white",
-                  placeholder=_("Optional, leave empty to disable"),
-                  id="overseerr_url_input"
-               ) }}
-              {% for err in form.overseerr_url.errors %}<p class="text-red-500 text-sm">{{ err }}</p>{% endfor %}
-            </div>
-            <div id="ombi_api" class="hidden">
-              {{ form.ombi_api_key.label(class="block mb-1 text-sm font-medium text-gray-900 dark:text-white") }}
-              {{ form.ombi_api_key(
-                  class="bg-gray-50 border border-gray-300 text-gray-900 sm:text-sm rounded-lg focus:ring-primary focus:border-primary block w-full p-2.5 dark:bg-gray-700 dark:border-gray-600 dark:placeholder-gray-400 dark:text-white",
-                  type="password",
-                  placeholder=_("Optional, leave empty to disable")
-                ) }}
-              {% for err in form.ombi_api_key.errors %}<p class="text-red-500 text-sm">{{ err }}</p>{% endfor %}
+            <!-- Integrations Card -->
+            <div class="bg-white dark:bg-gray-800 shadow-sm rounded-lg p-6">
+                <h3 class="text-lg font-medium text-gray-900 dark:text-white mb-4 flex items-center">
+                    <svg class="w-5 h-5 mr-2 text-gray-500 dark:text-gray-400" fill="currentColor" viewBox="0 0 20 20">
+                        <path d="M11 3a1 1 0 100 2h2.586l-6.293 6.293a1 1 0 101.414 1.414L15 6.414V9a1 1 0 102 0V4a1 1 0 00-1-1h-5z"/>
+                        <path d="M5 5a2 2 0 00-2 2v8a2 2 0 002 2h8a2 2 0 002-2v-3a1 1 0 10-2 0v3H5V7h3a1 1 0 000-2H5z"/>
+                    </svg>
+                    {{ _("Integrations") }}
+                </h3>
+                <div class="space-y-4">
+                    <div>
+                        {{ form.overseerr_url.label(class="block text-sm font-medium text-gray-700 dark:text-gray-200 mb-1") }}
+                        {{ form.overseerr_url(
+                            class="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:ring-primary focus:border-primary dark:bg-gray-700 dark:border-gray-600 dark:text-white sm:text-sm",
+                            placeholder=_("https://overseerr.example.com"),
+                            id="overseerr_url_input"
+                        ) }}
+                        {% for err in form.overseerr_url.errors %}
+                            <p class="mt-1 text-sm text-red-600 dark:text-red-400">{{ err }}</p>
+                        {% endfor %}
+                        <p class="mt-1 text-xs text-gray-500 dark:text-gray-400">{{ _("Connect to Overseerr or Ombi for media requests") }}</p>
+                    </div>
+                    
+                    <div id="ombi_api" class="hidden">
+                        {{ form.ombi_api_key.label(class="block text-sm font-medium text-gray-700 dark:text-gray-200 mb-1") }}
+                        {{ form.ombi_api_key(
+                            class="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:ring-primary focus:border-primary dark:bg-gray-700 dark:border-gray-600 dark:text-white sm:text-sm",
+                            type="password",
+                            placeholder=_("API key for Ombi integration")
+                        ) }}
+                        {% for err in form.ombi_api_key.errors %}
+                            <p class="mt-1 text-sm text-red-600 dark:text-red-400">{{ err }}</p>
+                        {% endfor %}
+                    </div>
+                </div>
             </div>
-          </div>
 
-          {# ───── Community ────────────────────────────────────── #}
-          <div class="space-y-4">
-            <h2 class="text-lg font-semibold text-gray-900 dark:text-white">{{ _("Community") }}</h2>
-            <div>
-              {{ form.discord_id.label(class="block mb-2 text-sm font-medium text-gray-900 dark:text-white") }}
-              {{ form.discord_id(
-                  class="bg-gray-50 border border-gray-300 text-gray-900 sm:text-sm rounded-lg focus:ring-primary focus:border-primary block w-full p-2.5 dark:bg-gray-700 dark:border-gray-600 dark:placeholder-gray-400 dark:text-white",
-                  placeholder=_("Optional, leave empty to disable")
-                ) }}
-              {% for err in form.discord_id.errors %}<p class="text-red-500 text-sm">{{ err }}</p>{% endfor %}
+            <!-- Community Card -->
+            <div class="bg-white dark:bg-gray-800 shadow-sm rounded-lg p-6">
+                <h3 class="text-lg font-medium text-gray-900 dark:text-white mb-4 flex items-center">
+                    <svg class="w-5 h-5 mr-2 text-gray-500 dark:text-gray-400" fill="currentColor" viewBox="0 0 20 20">
+                        <path d="M13 6a3 3 0 11-6 0 3 3 0 016 0zM18 8a2 2 0 11-4 0 2 2 0 014 0zM14 15a4 4 0 00-8 0v3h8v-3zM6 8a2 2 0 11-4 0 2 2 0 014 0zM16 18v-3a5.972 5.972 0 00-.75-2.906A3.005 3.005 0 0119 15v3h-3zM4.75 12.094A5.973 5.973 0 004 15v3H1v-3a3 3 0 013.75-2.906z"/>
+                    </svg>
+                    {{ _("Community") }}
+                </h3>
+                <div class="space-y-4">
+                    <div>
+                        {{ form.discord_id.label(class="block text-sm font-medium text-gray-700 dark:text-gray-200 mb-1") }}
+                        {{ form.discord_id(
+                            class="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:ring-primary focus:border-primary dark:bg-gray-700 dark:border-gray-600 dark:text-white sm:text-sm",
+                            placeholder=_("1234567890")
+                        ) }}
+                        {% for err in form.discord_id.errors %}
+                            <p class="mt-1 text-sm text-red-600 dark:text-red-400">{{ err }}</p>
+                        {% endfor %}
+                        <p class="mt-1 text-xs text-gray-500 dark:text-gray-400">{{ _("Your Discord server ID for community features") }}</p>
+                    </div>
+                </div>
             </div>
-          </div>
 
-          {# ───── Access Control ───────────────────────────────── #}
-          <div class="space-y-4">
-            <h2 class="text-lg font-semibold text-gray-900 dark:text-white">{{ _("Access Control") }}</h2>
-            <div class="flex items-center">
-              <label class="inline-flex items-center cursor-pointer">
-                {{ form.wizard_acl_enabled(class="sr-only peer") }}
-                <div class="relative w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-primary dark:peer-focus:ring-primary rounded-full peer dark:bg-gray-700 peer-checked:after:translate-x-full rtl:peer-checked:after:-translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:start-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all dark:border-gray-600 peer-checked:bg-primary dark:peer-checked:bg-primary"></div>
-                <span class="ms-3 text-sm font-medium text-gray-900 dark:text-gray-300">{{ form.wizard_acl_enabled.label.text }}</span>
-              </label>
+            <!-- Access Control Card -->
+            <div class="bg-white dark:bg-gray-800 shadow-sm rounded-lg p-6">
+                <h3 class="text-lg font-medium text-gray-900 dark:text-white mb-4 flex items-center">
+                    <svg class="w-5 h-5 mr-2 text-gray-500 dark:text-gray-400" fill="currentColor" viewBox="0 0 20 20">
+                        <path fill-rule="evenodd" d="M5 9V7a5 5 0 0110 0v2a2 2 0 012 2v5a2 2 0 01-2 2H5a2 2 0 01-2-2v-5a2 2 0 012-2zm8-2v2H7V7a3 3 0 016 0z" clip-rule="evenodd"/>
+                    </svg>
+                    {{ _("Access Control") }}
+                </h3>
+                <div class="space-y-4">
+                    <label class="flex items-center cursor-pointer">
+                        {{ form.wizard_acl_enabled(class="sr-only peer") }}
+                        <div class="relative w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-primary/25 rounded-full peer dark:bg-gray-700 peer-checked:after:translate-x-full rtl:peer-checked:after:-translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:start-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all dark:border-gray-600 peer-checked:bg-primary"></div>
+                        <span class="ml-3 text-sm font-medium text-gray-700 dark:text-gray-200">{{ form.wizard_acl_enabled.label.text }}</span>
+                    </label>
+                    <p class="text-xs text-gray-500 dark:text-gray-400">{{ _("When enabled, users must be logged in to access the setup wizard") }}</p>
+                </div>
             </div>
-          </div>
 
-          {# ───── Submit ───────────────────────────────────────── #}
-          <div>
-            <button type="submit" class="w-full text-white bg-primary hover:bg-amber-700 focus:ring-4 focus:outline-hidden focus:ring-amber-300 font-medium rounded-lg text-sm px-5 py-2.5 text-center dark:bg-primary dark:hover:bg-amber-700 dark:focus:ring-primary_hover">
-              {{ _("Save") }}
-            </button>
-          </div>
-        </form>
-      </div>
-    </div>
-  </div>
-</section>
+            <!-- Save button -->
+            <div class="flex justify-end">
+                <button type="submit" class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-primary hover:bg-amber-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary dark:focus:ring-offset-gray-800">
+                    <svg class="w-4 h-4 mr-2" fill="currentColor" viewBox="0 0 20 20">
+                        <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"/>
+                    </svg>
+                    {{ _("Save Changes") }}
+                </button>
+            </div>
+        </div>
+    </form>
+</div>
 
 <script>
-  (function () {
-    const overseerrUrlInput = document.getElementById("overseerr_url_input");
-    const ombiApiDiv        = document.getElementById("ombi_api");
+    (function () {
+        const overseerrUrlInput = document.getElementById("overseerr_url_input");
+        const ombiApiDiv = document.getElementById("ombi_api");
 
-    function toggleOmbi() {
-      if (!overseerrUrlInput) return;
-      const hasUrl = overseerrUrlInput.value.trim().length > 0;
-      ombiApiDiv.classList.toggle("hidden", !hasUrl);
-    }
+        function toggleOmbi() {
+            if (!overseerrUrlInput) return;
+            const hasUrl = overseerrUrlInput.value.trim().length > 0;
+            ombiApiDiv.classList.toggle("hidden", !hasUrl);
+        }
 
-    overseerrUrlInput.addEventListener("input", toggleOmbi);
-    // Initial state on page load
-    toggleOmbi();
-  })();
-</script> 
-</section> 
\ No newline at end of file
+        overseerrUrlInput.addEventListener("input", toggleOmbi);
+        // Initial state on page load
+        toggleOmbi();
+    })();
+</script> 
\ No newline at end of file
---FILE---
@@ -1,6 +1,11 @@
 {# templates/settings/index.html #}
 {% extends "base.html" %}
 {% block title %}{{ _("Settings") }}{% endblock %}
+
+{% block head %}
+<link rel="stylesheet" href="{{ url_for('static', filename='css/settings-custom.css') }}" />
+{% endblock %}
+
 {% block main %}
 <div class="min-h-screen bg-gray-50 dark:bg-gray-900">
     <!-- Mobile header with menu toggle -->
---FILE---
@@ -1,43 +1,77 @@
 <div id="create-modal"></div>
 
-<section class="py-8 animate__animated animate__fadeIn">
-    <div class="container px-4 mx-auto">
-        <h1 class="text-2xl font-bold mb-6 text-gray-900 dark:text-white">
-            {{ _("Notification Agents") }}
-        </h1>
+<div class="max-w-4xl mx-auto animate__animated animate__fadeIn">
+    <!-- Page header -->
+    <div class="mb-6">
+        <h2 class="text-2xl font-bold text-gray-900 dark:text-white">{{ _("Notification Agents") }}</h2>
+        <p class="mt-1 text-sm text-gray-600 dark:text-gray-400">{{ _("Configure notification services for alerts and updates") }}</p>
+    </div>
 
-        <div class="grid grid-cols-1 gap-4 animate__animated" id="agents_grid">
-            {% for agent in agents %}
-            <div class="mb-4 animate__animated flex flex-col justify-between bg-white dark:bg-gray-800 dark:border-gray-700 rounded-lg shadow-xs overflow-hidden border border-gray-200 dark:border-gray-700">
-                <div class="p-4">
-                    <h2 class="text-lg font-medium text-gray-900 dark:text-white">{{ agent.name }}</h2>
-                    <div class="mt-2 flex items-center">
-                        <span class="flex items-center text-sm text-gray-600 dark:text-gray-400">{{ agent.type }}</span>
-                    </div>
-                </div>
-                <div class="flex justify-end p-3 bg-gray-50 dark:bg-gray-700">
-                    <button hx-delete="{{ url_for('notify.delete_agent', delete=agent.id) }}"
-                            hx-target="#content" hx-swap="innerHTML swap:0.5s"
-                            hx-confirm="Are you sure you wish to delete {{ agent.name }} ?"
-                            class="inline-flex items-center justify-center p-2 text-red-500 rounded-lg hover:text-white hover:bg-red-500 dark:text-red-400 dark:hover:text-white dark:hover:bg-red-600">
-                        <svg width="16" height="16" viewBox="0 0 20 20" fill="currentColor" class="w-5 h-5">
-                            <path fill-rule="evenodd" d="M9 2a1 1 0 00-.894.553L7.382 4H4a1 1 0 000 2v10a2 2 0 002 2h8a2 2 0 002-2V6a1 1 0 100-2h-3.382l-.724-1.447A1 1 0 0011 2H9zM7 8a1 1 0 012 0v6a1 1 0 11-2 0V8zm5-1a1 1 0 00-1 1v6a1 1 0 102 0V8a1 1 0 00-1-1z" clip-rule="evenodd"/>
-                        </svg>
-                    </button>
+    <!-- Agents grid -->
+    <div class="grid grid-cols-1 md:grid-cols-2 gap-4" id="agents_grid">
+        {% for agent in agents %}
+        <div class="bg-white dark:bg-gray-800 shadow-sm rounded-lg overflow-hidden border border-gray-200 dark:border-gray-700 hover:shadow-md transition-shadow duration-200">
+            <div class="p-4 sm:p-5">
+                <h3 class="text-lg font-medium text-gray-900 dark:text-white mb-1">{{ agent.name }}</h3>
+                <div class="flex items-center text-sm text-gray-500 dark:text-gray-400">
+                    <svg class="w-4 h-4 mr-1.5" fill="currentColor" viewBox="0 0 20 20">
+                        <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd"/>
+                    </svg>
+                    <span>{{ agent.type|title }}</span>
                 </div>
             </div>
-            {% endfor %}
+            
+            <!-- Actions footer -->
+            <div class="flex justify-end p-3 bg-gray-50 dark:bg-gray-700/50 border-t border-gray-200 dark:border-gray-700">
+                <button hx-delete="{{ url_for('notify.delete_agent', delete=agent.id) }}"
+                        hx-target="#settings-content" 
+                        hx-swap="innerHTML swap:0.5s"
+                        hx-confirm="{{ _('Are you sure you wish to delete') }} {{ agent.name }}?"
+                        class="inline-flex items-center p-2 text-red-600 rounded-md hover:bg-red-100 dark:text-red-400 dark:hover:bg-red-900/40 transition-colors"
+                        title="{{ _('Delete agent') }}">
+                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>
+                    </svg>
+                </button>
+            </div>
         </div>
+        {% endfor %}
+
+        <!-- Add agent card -->
+        <button hx-get="{{ url_for('notify.create') }}"
+                hx-target="#create-modal"
+                hx-trigger="click" 
+                id="create-agent-button"
+                _="on htmx:afterOnLoad wait 10ms then remove .hidden to #modal"
+                class="group bg-white dark:bg-gray-800 shadow-sm rounded-lg overflow-hidden border-2 border-dashed border-gray-300 dark:border-gray-600 hover:border-primary dark:hover:border-primary hover:shadow-md transition-all duration-200 p-8 flex flex-col items-center justify-center text-gray-500 dark:text-gray-400 hover:text-primary dark:hover:text-primary">
+            <svg class="w-12 h-12 mb-3 group-hover:scale-110 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6"></path>
+            </svg>
+            <span class="text-sm font-medium">{{ _("Create Agent") }}</span>
+        </button>
+    </div>
 
-        <div class="flex items-center justify-center mt-6">
+    <!-- Empty state -->
+    {% if not agents %}
+    <div class="text-center py-12">
+        <svg class="mx-auto h-12 w-12 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9"></path>
+        </svg>
+        <h3 class="mt-2 text-sm font-medium text-gray-900 dark:text-white">{{ _("No notification agents") }}</h3>
+        <p class="mt-1 text-sm text-gray-500 dark:text-gray-400">{{ _("Get started by creating your first notification agent.") }}</p>
+        <div class="mt-6">
             <button hx-get="{{ url_for('notify.create') }}"
                     hx-target="#create-modal"
-                    hx-trigger="click" id="create-agent-button"
+                    hx-trigger="click"
                     _="on htmx:afterOnLoad wait 10ms then remove .hidden to #modal"
-                    class="bg-primary hover:bg-amber-700 focus:ring-4 focus:outline-hidden focus:ring-amber-300 text-white font-medium rounded-lg px-5 py-2.5 text-sm dark:bg-primary dark:hover:bg-amber-700 dark:focus:ring-primary_hover">
+                    class="inline-flex items-center px-4 py-2 border border-transparent shadow-sm text-sm font-medium rounded-md text-white bg-primary hover:bg-amber-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary dark:focus:ring-offset-gray-800">
+                <svg class="w-4 h-4 mr-2" fill="currentColor" viewBox="0 0 20 20">
+                    <path fill-rule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clip-rule="evenodd"/>
+                </svg>
                 {{ _("Create Agent") }}
             </button>
         </div>
     </div>
-</section>
+    {% endif %}
+</div>
 
---FILE---
@@ -1,99 +1,132 @@
 <div id="create-server-modal"></div>
 
-<section class="py-8 animate__animated animate__fadeIn">
-    <div class="container px-4 mx-auto">
-        <h1 class="text-2xl font-bold mb-6 text-gray-900 dark:text-white">
-            {{ _("Media Servers") }}
-        </h1>
+<div class="max-w-4xl mx-auto animate__animated animate__fadeIn">
+    <!-- Page header -->
+    <div class="mb-6">
+        <h2 class="text-2xl font-bold text-gray-900 dark:text-white">{{ _("Media Servers") }}</h2>
+        <p class="mt-1 text-sm text-gray-600 dark:text-gray-400">{{ _("Manage your connected media servers") }}</p>
+    </div>
 
-        <div class="grid grid-cols-1 gap-4 animate__animated" id="servers_grid">
-            {% for s in servers %}
-            <div class="mb-4 animate__animated flex flex-col justify-between bg-white dark:bg-gray-800 dark:border-gray-700 rounded-lg shadow-xs overflow-hidden border border-gray-200 dark:border-gray-700" data-server-id="{{ s.id }}">
-                <div class="p-4">
-                    <!-- Header -->
-                    <div class="flex justify-between items-start mb-3">
-                        <h2 class="text-lg font-medium text-gray-900 dark:text-white truncate" title="{{ s.name }}">{{ s.name }}</h2>
-                        <span class="text-xs inline-block font-medium px-1.5 py-0.5 rounded
-                            {% if s.server_type in ['plex'] %}bg-orange-100 text-orange-800 dark:bg-orange-600 dark:text-white
-                            {% elif s.server_type in ['audiobookshelf','abs'] %}bg-blue-100 text-blue-800 dark:bg-blue-600 dark:text-white
-                            {% else %}bg-gray-200 text-gray-800 dark:bg-gray-600 dark:text-gray-200{% endif %}">
-                            {{ s.server_type|title }}
-                        </span>
+    <!-- Servers grid -->
+    <div class="grid grid-cols-1 md:grid-cols-2 gap-4" id="servers_grid">
+        {% for s in servers %}
+        <div class="bg-white dark:bg-gray-800 shadow-sm rounded-lg overflow-hidden border border-gray-200 dark:border-gray-700 hover:shadow-md transition-shadow duration-200" data-server-id="{{ s.id }}">
+            <!-- Server header -->
+            <div class="p-4 sm:p-5">
+                <div class="flex justify-between items-start mb-3">
+                    <h3 class="text-lg font-medium text-gray-900 dark:text-white truncate" title="{{ s.name }}">{{ s.name }}</h3>
+                    <span class="ml-2 text-xs inline-block font-medium px-2 py-1 rounded-full
+                        {% if s.server_type in ['plex'] %}bg-orange-100 text-orange-800 dark:bg-orange-900/40 dark:text-orange-300
+                        {% elif s.server_type in ['jellyfin'] %}bg-purple-100 text-purple-800 dark:bg-purple-900/40 dark:text-purple-300
+                        {% elif s.server_type in ['emby'] %}bg-green-100 text-green-800 dark:bg-green-900/40 dark:text-green-300
+                        {% elif s.server_type in ['audiobookshelf','abs'] %}bg-blue-100 text-blue-800 dark:bg-blue-900/40 dark:text-blue-300
+                        {% elif s.server_type in ['romm'] %}bg-indigo-100 text-indigo-800 dark:bg-indigo-900/40 dark:text-indigo-300
+                        {% else %}bg-gray-100 text-gray-800 dark:bg-gray-700 dark:text-gray-300{% endif %}">
+                        {{ s.server_type|title }}
+                    </span>
+                </div>
+
+                <!-- Server details -->
+                <div class="space-y-2">
+                    <!-- URL -->
+                    <div class="flex items-center text-sm">
+                        <svg class="w-4 h-4 mr-2 text-gray-400 dark:text-gray-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1"></path>
+                        </svg>
+                        <a href="{{ s.url }}" target="_blank" rel="noopener" class="truncate hover:underline text-primary dark:text-primary_hover max-w-[70%]">{{ s.url }}</a>
                     </div>
 
-                    <!-- Details -->
-                    <div class="space-y-2 text-sm text-gray-500 dark:text-gray-400">
-                        <!-- URL -->
-                        <div class="flex items-center">
-                            <svg class="w-4 h-4 mr-1.5" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
-                                <path d="M12.293 2.293a1 1 0 011.414 0l4 4a1 1 0 010 1.414l-8 8a1 1 0 01-.707.293H5a1 1 0 01-1-1v-4a1 1 0 01.293-.707l8-8zM5 12v3h3l7-7-3-3-7 7z"></path>
-                            </svg>
-                            <a href="{{ s.url }}" target="_blank" rel="noopener" class="truncate hover:underline text-primary dark:text-primary_hover">{{ s.url }}</a>
-                        </div>
+                    <!-- Status row -->
+                    <div class="flex items-center gap-2">
+                        <!-- Verification status -->
+                        <span class="inline-flex items-center rounded-full px-2 py-0.5 text-xs font-medium
+                            {% if s.verified %}bg-emerald-100 text-emerald-800 dark:bg-emerald-900/40 dark:text-emerald-300
+                            {% else %}bg-red-100 text-red-800 dark:bg-red-900/40 dark:text-red-300{% endif %}">
+                            {% if s.verified %}
+                                <svg class="w-3 h-3 mr-1" fill="currentColor" viewBox="0 0 20 20">
+                                    <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"/>
+                                </svg>
+                            {% else %}
+                                <svg class="w-3 h-3 mr-1" fill="currentColor" viewBox="0 0 20 20">
+                                    <path fill-rule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clip-rule="evenodd"/>
+                                </svg>
+                            {% endif %}
+                            {{ _("Verified") if s.verified else _("Unverified") }}
+                        </span>
 
-                        <!-- Verification Status -->
-                        <div class="flex items-center">
-                            <svg class="w-4 h-4 mr-1.5 {% if s.verified %}text-green-500{% else %}text-red-500{% endif %}" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
-                                {% if s.verified %}
-                                <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"></path>
-                                {% else %}
-                                <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.536-10.121a1 1 0 00-1.414-1.414L10 8.586 7.879 6.465a1 1 0 00-1.414 1.414L8.586 10l-2.121 2.121a1 1 0 001.414 1.414L10 11.414l2.121 2.121a1 1 0 001.414-1.414L11.414 10l2.122-2.121z" clip-rule="evenodd"></path>
-                                {% endif %}
+                        <!-- Connection status badge -->
+                        <span hx-get="{{ url_for('media_servers.ping_server', server_id=s.id) }}"
+                              hx-trigger="load"
+                              hx-swap="outerHTML"
+                              class="inline-flex items-center rounded-full px-2 py-0.5 text-xs font-medium bg-gray-100 text-gray-800 dark:bg-gray-700 dark:text-gray-300">
+                            <svg class="w-3 h-3 mr-1 animate-pulse" fill="currentColor" viewBox="0 0 20 20">
+                                <circle cx="10" cy="10" r="2"/>
                             </svg>
-                            <span class="ml-1 inline-flex rounded-full px-2 py-0.5 text-xs font-medium
-                                {% if s.verified %}bg-green-100 text-green-800 dark:bg-green-700 dark:text-green-100
-                                {% else %}bg-red-100 text-red-800 dark:bg-red-700 dark:text-red-100{% endif %}">
-                                {{ _("Verified") if s.verified else _("Unverified") }}
-                            </span>
-
-                            <!-- Connection status badge (auto-updates via HTMX) -->
-                            <span hx-get="{{ url_for('media_servers.ping_server', server_id=s.id) }}"
-                                  hx-trigger="load"
-                                  hx-swap="outerHTML"
-                                  class="ml-2 inline-flex rounded-full px-2 py-0.5 text-xs font-medium bg-yellow-100 text-yellow-800 dark:bg-yellow-700 dark:text-yellow-100">
-                                {{ _("Checking...") }}
-                            </span>
-                        </div>
+                            {{ _("Checking...") }}
+                        </span>
                     </div>
                 </div>
+            </div>
 
-                <!-- Divider -->
-                <hr class="border-t border-gray-200 dark:border-gray-700" />
-
-                <!-- Actions -->
-                <div class="flex justify-end p-3 bg-gray-50 dark:bg-gray-700 space-x-2">
-                    <button hx-get="{{ url_for('media_servers.edit_server', server_id=s.id) }}"
-                            hx-target="#create-server-modal" hx-trigger="click"
-                            _="on htmx:afterOnLoad wait 10ms then remove .hidden to #modal"
-                            class="inline-flex items-center justify-center p-2 text-gray-800 rounded-lg hover:text-gray-900 hover:bg-gray-100 dark:text-white dark:hover:text-white dark:hover:bg-gray-600 mr-2">
-                            <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
-                                <path d="M13.586 3.586a2 2 0 112.828 2.828l-.793.793-2.828-2.828.793-.793zM11.379 5.793L3 14.172V17h2.828l8.38-8.379-2.83-2.828z"></path>
-                            </svg>
-                              
-                    </button>
-                    <button hx-delete="{{ url_for('media_servers.delete_server', delete=s.id) }}"
-                            hx-target="#tab-body" hx-swap="innerHTML swap:0.5s"
-                            hx-confirm="Are you sure you wish to delete {{ s.name }} ?"
-                            class="inline-flex items-center justify-center p-2 text-red-500 rounded-lg hover:text-white hover:bg-red-500 dark:text-red-400 dark:hover:text-white dark:hover:bg-red-600">
-
-                        <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
-                            <path fill-rule="evenodd" d="M9 2a1 1 0 00-.894.553L7.382 4H4a1 1 0 000 2v10a2 2 0 002 2h8a2 2 0 002-2V6a1 1 0 100-2h-3.382l-.724-1.447A1 1 0 0011 2H9zM7 8a1 1 0 012 0v6a1 1 0 11-2 0V8zm5-1a1 1 0 00-1 1v6a1 1 0 102 0V8a1 1 0 00-1-1z" clip-rule="evenodd"></path>
-                        </svg>
-                          
-                    </button>
-                </div>
+            <!-- Actions footer -->
+            <div class="flex justify-end p-3 bg-gray-50 dark:bg-gray-700/50 border-t border-gray-200 dark:border-gray-700">
+                <button hx-get="{{ url_for('media_servers.edit_server', server_id=s.id) }}"
+                        hx-target="#create-server-modal" 
+                        hx-trigger="click"
+                        _="on htmx:afterOnLoad wait 10ms then remove .hidden to #modal"
+                        class="inline-flex items-center p-2 text-gray-700 rounded-md hover:bg-gray-200 dark:text-gray-300 dark:hover:bg-gray-600 transition-colors mr-1"
+                        title="{{ _('Edit server') }}">
+                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"></path>
+                    </svg>
+                </button>
+                <button hx-delete="{{ url_for('media_servers.delete_server', delete=s.id) }}"
+                        hx-target="#settings-content" 
+                        hx-swap="innerHTML swap:0.5s"
+                        hx-confirm="{{ _('Are you sure you wish to delete') }} {{ s.name }}?"
+                        class="inline-flex items-center p-2 text-red-600 rounded-md hover:bg-red-100 dark:text-red-400 dark:hover:bg-red-900/40 transition-colors"
+                        title="{{ _('Delete server') }}">
+                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>
+                    </svg>
+                </button>
             </div>
-            {% endfor %}
         </div>
+        {% endfor %}
+
+        <!-- Add server card -->
+        <button hx-get="{{ url_for('media_servers.create_server') }}"
+                hx-target="#create-server-modal"
+                hx-trigger="click"
+                _="on htmx:afterOnLoad wait 10ms then remove .hidden to #modal"
+                class="group bg-white dark:bg-gray-800 shadow-sm rounded-lg overflow-hidden border-2 border-dashed border-gray-300 dark:border-gray-600 hover:border-primary dark:hover:border-primary hover:shadow-md transition-all duration-200 p-8 flex flex-col items-center justify-center text-gray-500 dark:text-gray-400 hover:text-primary dark:hover:text-primary">
+            <svg class="w-12 h-12 mb-3 group-hover:scale-110 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6"></path>
+            </svg>
+            <span class="text-sm font-medium">{{ _("Add Server") }}</span>
+        </button>
+    </div>
 
-        <div class="flex items-center justify-center mt-6">
+    <!-- Empty state -->
+    {% if not servers %}
+    <div class="text-center py-12">
+        <svg class="mx-auto h-12 w-12 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 12h14M5 12a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v4a2 2 0 01-2 2M5 12a2 2 0 00-2 2v4a2 2 0 002 2h14a2 2 0 002-2v-4a2 2 0 00-2-2m-2-4h.01M17 16h.01"></path>
+        </svg>
+        <h3 class="mt-2 text-sm font-medium text-gray-900 dark:text-white">{{ _("No servers") }}</h3>
+        <p class="mt-1 text-sm text-gray-500 dark:text-gray-400">{{ _("Get started by adding a new media server.") }}</p>
+        <div class="mt-6">
             <button hx-get="{{ url_for('media_servers.create_server') }}"
                     hx-target="#create-server-modal"
                     hx-trigger="click"
                     _="on htmx:afterOnLoad wait 10ms then remove .hidden to #modal"
-                    class="bg-primary hover:bg-amber-700 focus:ring-4 focus:outline-hidden focus:ring-amber-300 text-white font-medium rounded-lg px-5 py-2.5 text-sm dark:bg-primary dark:hover:bg-amber-700 dark:focus:ring-primary_hover">
+                    class="inline-flex items-center px-4 py-2 border border-transparent shadow-sm text-sm font-medium rounded-md text-white bg-primary hover:bg-amber-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary dark:focus:ring-offset-gray-800">
+                <svg class="w-4 h-4 mr-2" fill="currentColor" viewBox="0 0 20 20">
+                    <path fill-rule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clip-rule="evenodd"/>
+                </svg>
                 {{ _("Add Server") }}
             </button>
         </div>
     </div>
-</section> 
\ No newline at end of file
+    {% endif %}
+</div> 
\ No newline at end of file
---FILE---
@@ -1,109 +1,189 @@
 {# templates/settings/wizard/index.html #}
 <div id="step-modal"></div>
-<section class="space-y-6">
-  {% set is_default = True %}
-  {% include 'settings/wizard/_sub_nav.html' with context %}
 
-  <div class="flex justify-between items-center">
-    <h1 class="text-xl font-bold text-gray-900 dark:text-white">{{ _("Wizard Steps") }}</h1>
-    <div class="flex gap-2">
-      <button hx-get="{{ url_for('wizard_admin.create_step') }}"
-              hx-target="#step-modal" hx-trigger="click"
-              class="px-3 py-1 rounded bg-primary text-white">{{ _("Create step") }}</button>
-    </div>
-  </div>
-
-  {% if not grouped %}
-    <p class="text-gray-600 dark:text-gray-300">{{ _("No steps found.") }}</p>
-  {% endif %}
-
-  {% for server, steps in grouped.items() %}
-    <div class="border rounded-md p-4 dark:border-gray-700">
-      <div class="flex items-center justify-between mb-2">
-        <h2 class="text-lg font-semibold text-gray-800 dark:text-gray-100">{{ server|capitalize }}</h2>
-        <a href="{{ url_for('wizard.step', server=server, idx=0) }}" target="_blank"
-           class="inline-flex items-center justify-center p-2 text-gray-800 rounded-lg hover:text-gray-900 hover:bg-gray-100 dark:text-white dark:hover:text-white dark:hover:bg-gray-600"
-           title="{{ _('Preview Wizard') }}">
-          <svg class="w-5 h-5" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
-            <path stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18 14v4.833A1.166 1.166 0 0 1 16.833 20H5.167A1.167 1.167 0 0 1 4 18.833V7.167A1.166 1.166 0 0 1 5.167 6h4.618m4.447-2H20v5.768m-7.889 2.121 7.778-7.778" />
-          </svg>
-        </a>
-      </div>
-      <ol class="wizard-steps bg-white dark:bg-gray-800 rounded-lg border border-gray-200 dark:border-gray-700 divide-y divide-gray-200 dark:divide-gray-700" data-server="{{ server }}" data-reorder-url="{{ url_for('wizard_admin.reorder_steps') }}">
-        {% for step in steps %}
-          <li class="flex items-center justify-between px-4 py-3" data-id="{{ step.id }}">
-            <!-- placeholder icon -->
-            <svg class="drag w-4 h-4 cursor-grab text-gray-400 mr-3" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor"><path fill-rule="evenodd" d="M7 4a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0zM7 9a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0zM7 14a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0z" clip-rule="evenodd" /></svg>
-
-            <span class="flex-1 text-sm font-medium text-gray-900 dark:text-white">{{ step.title or _("Untitled") }}</span>
+{% set is_default = True %}
 
-            <span class="flex items-center gap-2">
-              <button hx-get="{{ url_for('wizard_admin.edit_step', step_id=step.id) }}"
-                      hx-target="#step-modal" hx-trigger="click"
-                      class="text-blue-600 hover:underline text-sm mr-2">{{ _("Edit") }}</button>
-              <form method="post" action="{{ url_for('wizard_admin.delete_step', step_id=step.id) }}" class="inline"
-                    hx-post="{{ url_for('wizard_admin.delete_step', step_id=step.id) }}"
-                    hx-target="#tab-body" hx-swap="innerHTML"
-                    hx-confirm="{{ _('Are you sure you want to delete this step?') }}">
-                <button type="submit" class="text-red-600 hover:underline text-sm">{{ _("Delete") }}</button>
-              </form>
-            </span>
-
-            <!-- grip icon on far right as drag handle -->
-            <svg class="drag w-4 h-4 cursor-grab text-gray-400 ml-3" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor"><path fill-rule="evenodd" d="M7 4a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0zM7 9a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0zM7 14a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0z" clip-rule="evenodd" /></svg>
-          </li>
-        {% endfor %}
-      </ol>
+<div class="max-w-4xl mx-auto animate__animated animate__fadeIn">
+    <!-- Page header -->
+    <div class="mb-6">
+        <h2 class="text-2xl font-bold text-gray-900 dark:text-white">{{ _("Setup Wizard") }}</h2>
+        <p class="mt-1 text-sm text-gray-600 dark:text-gray-400">{{ _("Customize the user onboarding experience") }}</p>
     </div>
-  {% endfor %}
 
-  <!-- BUNDLES SECTION -->
-  <div class="mt-10 space-y-6" id="bundles-section">
-    <div class="flex justify-between items-center">
-      <h1 class="text-xl font-bold text-gray-900 dark:text-white">{{ _("Wizard Bundles") }}</h1>
+    <!-- Sub-navigation tabs -->
+    <div class="mb-6 border-b border-gray-200 dark:border-gray-700">
+        <nav class="-mb-px flex space-x-8" aria-label="Tabs">
+            <a href="{{ url_for('wizard_admin.list_steps') }}"
+               class="{% if is_default %}border-primary text-primary{% else %}border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 dark:text-gray-400 dark:hover:text-gray-300{% endif %} whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm">
+                {{ _("Steps") }}
+            </a>
+            <a href="{{ url_for('wizard_admin.list_bundles') }}"
+               class="{% if not is_default %}border-primary text-primary{% else %}border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 dark:text-gray-400 dark:hover:text-gray-300{% endif %} whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm">
+                {{ _("Bundles") }}
+            </a>
+        </nav>
     </div>
 
-    {% if not bundles %}
-      <p class="text-gray-600 dark:text-gray-300">{{ _("No bundles found.") }}</p>
-    {% endif %}
-
-    {% for b in bundles %}
-      <div class="border rounded-md p-4 dark:border-gray-700">
-        <div class="flex items-center justify-between mb-2">
-          <h2 class="text-lg font-semibold text-gray-800 dark:text-gray-100">{{ b.name }}</h2>
-          <span class="flex items-center gap-2">
-            <button hx-get="{{ url_for('wizard_admin.edit_bundle', bundle_id=b.id) }}"
-                    hx-target="#step-modal" hx-trigger="click"
-                    class="text-blue-600 hover:underline text-sm mr-2">{{ _("Edit") }}</button>
-            <form method="post" action="{{ url_for('wizard_admin.delete_bundle', bundle_id=b.id) }}" class="inline"
-                  hx-post="{{ url_for('wizard_admin.delete_bundle', bundle_id=b.id) }}"
-                  hx-target="#bundles-section" hx-swap="innerHTML"
-                  hx-confirm="{{ _('Are you sure you want to delete this bundle?') }}">
-              <button type="submit" class="text-red-600 hover:underline text-sm">{{ _("Delete") }}</button>
-            </form>
-          </span>
+    <!-- Steps Section -->
+    <div class="space-y-6">
+        <div class="flex justify-between items-center">
+            <h3 class="text-lg font-medium text-gray-900 dark:text-white">{{ _("Wizard Steps") }}</h3>
+            <button hx-get="{{ url_for('wizard_admin.create_step') }}"
+                    hx-target="#step-modal" 
+                    hx-trigger="click"
+                    class="inline-flex items-center px-3 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-primary hover:bg-amber-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary dark:focus:ring-offset-gray-800">
+                <svg class="w-4 h-4 mr-1.5" fill="currentColor" viewBox="0 0 20 20">
+                    <path fill-rule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clip-rule="evenodd"/>
+                </svg>
+                {{ _("Create Step") }}
+            </button>
         </div>
 
-        {% if b.description %}
-          <p class="text-sm text-gray-600 dark:text-gray-300 mb-3">{{ b.description }}</p>
+        {% if not grouped %}
+        <div class="text-center py-8">
+            <svg class="mx-auto h-12 w-12 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-3 7h3m-3 4h3m-6-4h.01M9 16h.01"></path>
+            </svg>
+            <h3 class="mt-2 text-sm font-medium text-gray-900 dark:text-white">{{ _("No steps found") }}</h3>
+            <p class="mt-1 text-sm text-gray-500 dark:text-gray-400">{{ _("Get started by creating your first wizard step.") }}</p>
+        </div>
         {% endif %}
 
-        <ol class="bundle-steps bg-white dark:bg-gray-800 rounded-lg border border-gray-200 dark:border-gray-700 divide-y divide-gray-200 dark:divide-gray-700"
-            data-bundle="{{ b.id }}" data-reorder-url="{{ url_for('wizard_admin.reorder_bundle', bundle_id=b.id) }}">
-          {% for bs in b.steps %}
-            <li class="flex items-center justify-between px-4 py-3" data-id="{{ bs.step.id }}">
-              <!-- placeholder icon -->
-              <svg class="drag w-4 h-4 cursor-grab text-gray-400 mr-3" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor"><path fill-rule="evenodd" d="M7 4a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0zM7 9a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0zM7 14a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0z" clip-rule="evenodd" /></svg>
+        {% for server, steps in grouped.items() %}
+        <div class="bg-white dark:bg-gray-800 shadow-sm rounded-lg overflow-hidden border border-gray-200 dark:border-gray-700">
+            <div class="px-4 py-5 sm:px-6 bg-gray-50 dark:bg-gray-700/50 border-b border-gray-200 dark:border-gray-700">
+                <div class="flex items-center justify-between">
+                    <h3 class="text-base font-medium text-gray-900 dark:text-white flex items-center">
+                        <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium 
+                            {% if server == 'plex' %}bg-orange-100 text-orange-800 dark:bg-orange-900/40 dark:text-orange-300
+                            {% elif server == 'jellyfin' %}bg-purple-100 text-purple-800 dark:bg-purple-900/40 dark:text-purple-300
+                            {% elif server == 'emby' %}bg-green-100 text-green-800 dark:bg-green-900/40 dark:text-green-300
+                            {% elif server == 'audiobookshelf' %}bg-blue-100 text-blue-800 dark:bg-blue-900/40 dark:text-blue-300
+                            {% elif server == 'romm' %}bg-indigo-100 text-indigo-800 dark:bg-indigo-900/40 dark:text-indigo-300
+                            {% else %}bg-gray-100 text-gray-800 dark:bg-gray-700 dark:text-gray-300{% endif %} mr-2">
+                            {{ server|capitalize }}
+                        </span>
+                        {{ _("Steps") }}
+                    </h3>
+                    <a href="{{ url_for('wizard.step', server=server, idx=0) }}" 
+                       target="_blank"
+                       class="inline-flex items-center p-2 text-gray-700 rounded-md hover:bg-gray-200 dark:text-gray-300 dark:hover:bg-gray-600 transition-colors"
+                       title="{{ _('Preview Wizard') }}">
+                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"></path>
+                        </svg>
+                    </a>
+                </div>
+            </div>
+            
+            <ol class="wizard-steps divide-y divide-gray-200 dark:divide-gray-700" 
+                data-server="{{ server }}" 
+                data-reorder-url="{{ url_for('wizard_admin.reorder_steps') }}">
+                {% for step in steps %}
+                <li class="flex items-center px-4 py-3 hover:bg-gray-50 dark:hover:bg-gray-700/30 transition-colors" data-id="{{ step.id }}">
+                    <svg class="drag w-5 h-5 cursor-grab text-gray-400 mr-3 hover:text-gray-600 dark:hover:text-gray-300" fill="currentColor" viewBox="0 0 20 20">
+                        <path d="M7 2a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM7 8a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM7 14a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM13 2a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM13 8a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM13 14a2 2 0 1 0 0 4 2 2 0 0 0 0-4z"/>
+                    </svg>
+                    
+                    <span class="flex-1 text-sm font-medium text-gray-900 dark:text-white">{{ step.title or _("Untitled") }}</span>
+                    
+                    <div class="flex items-center gap-2 ml-4">
+                        <button hx-get="{{ url_for('wizard_admin.edit_step', step_id=step.id) }}"
+                                hx-target="#step-modal" 
+                                hx-trigger="click"
+                                class="text-sm text-primary hover:text-amber-700 dark:text-primary_hover dark:hover:text-primary font-medium">
+                            {{ _("Edit") }}
+                        </button>
+                        <span class="text-gray-300 dark:text-gray-600">|</span>
+                        <form method="post" action="{{ url_for('wizard_admin.delete_step', step_id=step.id) }}" class="inline"
+                              hx-post="{{ url_for('wizard_admin.delete_step', step_id=step.id) }}"
+                              hx-target="#settings-content" 
+                              hx-swap="innerHTML"
+                              hx-confirm="{{ _('Are you sure you want to delete this step?') }}">
+                            <button type="submit" class="text-sm text-red-600 hover:text-red-800 dark:text-red-400 dark:hover:text-red-300 font-medium">
+                                {{ _("Delete") }}
+                            </button>
+                        </form>
+                    </div>
+                </li>
+                {% endfor %}
+            </ol>
+        </div>
+        {% endfor %}
+
+        <!-- Bundles Section -->
+        <div class="mt-12 space-y-6" id="bundles-section">
+            <div class="flex justify-between items-center">
+                <h3 class="text-lg font-medium text-gray-900 dark:text-white">{{ _("Wizard Bundles") }}</h3>
+            </div>
+
+            {% if not bundles %}
+            <div class="text-center py-8">
+                <svg class="mx-auto h-12 w-12 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"></path>
+                </svg>
+                <h3 class="mt-2 text-sm font-medium text-gray-900 dark:text-white">{{ _("No bundles found") }}</h3>
+                <p class="mt-1 text-sm text-gray-500 dark:text-gray-400">{{ _("Bundles help organize wizard steps into reusable groups.") }}</p>
+            </div>
+            {% endif %}
 
-              <span class="flex-1 text-sm font-medium text-gray-900 dark:text-white">{{ bs.step.title or _("Untitled") }}</span>
-            </li>
-          {% endfor %}
-        </ol>
+            {% for b in bundles %}
+            <div class="bg-white dark:bg-gray-800 shadow-sm rounded-lg overflow-hidden border border-gray-200 dark:border-gray-700">
+                <div class="px-4 py-5 sm:px-6 bg-gray-50 dark:bg-gray-700/50 border-b border-gray-200 dark:border-gray-700">
+                    <div class="flex items-center justify-between">
+                        <div>
+                            <h3 class="text-base font-medium text-gray-900 dark:text-white">{{ b.name }}</h3>
+                            {% if b.description %}
+                            <p class="mt-1 text-sm text-gray-500 dark:text-gray-400">{{ b.description }}</p>
+                            {% endif %}
+                        </div>
+                        <div class="flex items-center gap-2">
+                            <button hx-get="{{ url_for('wizard_admin.edit_bundle', bundle_id=b.id) }}"
+                                    hx-target="#step-modal" 
+                                    hx-trigger="click"
+                                    class="text-sm text-primary hover:text-amber-700 dark:text-primary_hover dark:hover:text-primary font-medium">
+                                {{ _("Edit") }}
+                            </button>
+                            <span class="text-gray-300 dark:text-gray-600">|</span>
+                            <form method="post" action="{{ url_for('wizard_admin.delete_bundle', bundle_id=b.id) }}" class="inline"
+                                  hx-post="{{ url_for('wizard_admin.delete_bundle', bundle_id=b.id) }}"
+                                  hx-target="#bundles-section" 
+                                  hx-swap="outerHTML"
+                                  hx-confirm="{{ _('Are you sure you want to delete this bundle?') }}">
+                                <button type="submit" class="text-sm text-red-600 hover:text-red-800 dark:text-red-400 dark:hover:text-red-300 font-medium">
+                                    {{ _("Delete") }}
+                                </button>
+                            </form>
+                        </div>
+                    </div>
+                </div>
 
-        <button hx-get="{{ url_for('wizard_admin.create_step', bundle_id=b.id, simple=1) }}"
-                hx-target="#step-modal" hx-trigger="click"
-                class="mt-3 px-2 py-1 text-xs rounded bg-secondary text-white">{{ _("Add step") }}</button>
-      </div>
-    {% endfor %}
-  </div>
-</section> 
\ No newline at end of file
+                <ol class="bundle-steps divide-y divide-gray-200 dark:divide-gray-700"
+                    data-bundle="{{ b.id }}" 
+                    data-reorder-url="{{ url_for('wizard_admin.reorder_bundle', bundle_id=b.id) }}">
+                    {% for bs in b.steps %}
+                    <li class="flex items-center px-4 py-3 hover:bg-gray-50 dark:hover:bg-gray-700/30 transition-colors" data-id="{{ bs.step.id }}">
+                        <svg class="drag w-5 h-5 cursor-grab text-gray-400 mr-3 hover:text-gray-600 dark:hover:text-gray-300" fill="currentColor" viewBox="0 0 20 20">
+                            <path d="M7 2a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM7 8a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM7 14a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM13 2a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM13 8a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM13 14a2 2 0 1 0 0 4 2 2 0 0 0 0-4z"/>
+                        </svg>
+                        <span class="flex-1 text-sm font-medium text-gray-900 dark:text-white">{{ bs.step.title or _("Untitled") }}</span>
+                    </li>
+                    {% endfor %}
+                </ol>
+
+                <div class="px-4 py-3 bg-gray-50 dark:bg-gray-700/50 border-t border-gray-200 dark:border-gray-700">
+                    <button hx-get="{{ url_for('wizard_admin.create_step', bundle_id=b.id, simple=1) }}"
+                            hx-target="#step-modal" 
+                            hx-trigger="click"
+                            class="inline-flex items-center px-3 py-1.5 border border-gray-300 dark:border-gray-600 text-xs font-medium rounded text-gray-700 dark:text-gray-300 bg-white dark:bg-gray-800 hover:bg-gray-50 dark:hover:bg-gray-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary dark:focus:ring-offset-gray-800">
+                        <svg class="w-3 h-3 mr-1" fill="currentColor" viewBox="0 0 20 20">
+                            <path fill-rule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clip-rule="evenodd"/>
+                        </svg>
+                        {{ _("Add Step") }}
+                    </button>
+                </div>
+            </div>
+            {% endfor %}
+        </div>
+    </div>
+</div> 
\ No newline at end of file
---FILE---
@@ -1,64 +1,143 @@
 {# templates/settings/wizard/bundles.html #}
 <div id="step-modal"></div>
-<section class="space-y-6">
-  {% set is_default = False %}
-  {% include 'settings/wizard/_sub_nav.html' with context %}
 
-  {% if not bundles %}
-    <p class="text-gray-600 dark:text-gray-300">{{ _("No bundles found.") }}</p>
-  {% endif %}
+{% set is_default = False %}
 
-  {% for b in bundles %}
-    <div class="border rounded-md p-4 dark:border-gray-700">
-      <div class="flex items-center justify-between mb-2">
-        <h2 class="text-lg font-semibold text-gray-800 dark:text-gray-100">{{ b.name }}</h2>
-        <span class="flex items-center gap-2">
-          <button hx-get="{{ url_for('wizard_admin.edit_bundle', bundle_id=b.id) }}"
-                  hx-target="#step-modal" hx-trigger="click"
-                  class="text-blue-600 hover:underline text-sm mr-2">{{ _("Edit") }}</button>
-          <form method="post" action="{{ url_for('wizard_admin.delete_bundle', bundle_id=b.id) }}" class="inline"
-                hx-post="{{ url_for('wizard_admin.delete_bundle', bundle_id=b.id) }}"
-                hx-target="#tab-body" hx-swap="innerHTML"
-                hx-confirm="{{ _('Are you sure you want to delete this bundle?') }}">
-            <button type="submit" class="text-red-600 hover:underline text-sm">{{ _("Delete") }}</button>
-          </form>
-        </span>
-      </div>
+<div class="max-w-4xl mx-auto animate__animated animate__fadeIn">
+    <!-- Page header -->
+    <div class="mb-6">
+        <h2 class="text-2xl font-bold text-gray-900 dark:text-white">{{ _("Setup Wizard") }}</h2>
+        <p class="mt-1 text-sm text-gray-600 dark:text-gray-400">{{ _("Customize the user onboarding experience") }}</p>
+    </div>
+
+    <!-- Sub-navigation tabs -->
+    <div class="mb-6 border-b border-gray-200 dark:border-gray-700">
+        <nav class="-mb-px flex space-x-8" aria-label="Tabs">
+            <a href="{{ url_for('wizard_admin.list_steps') }}"
+               class="{% if is_default %}border-primary text-primary{% else %}border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 dark:text-gray-400 dark:hover:text-gray-300{% endif %} whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm">
+                {{ _("Steps") }}
+            </a>
+            <a href="{{ url_for('wizard_admin.list_bundles') }}"
+               class="{% if not is_default %}border-primary text-primary{% else %}border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 dark:text-gray-400 dark:hover:text-gray-300{% endif %} whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm">
+                {{ _("Bundles") }}
+            </a>
+        </nav>
+    </div>
 
-      {% if b.description %}
-        <p class="text-sm text-gray-600 dark:text-gray-300 mb-3">{{ b.description }}</p>
-      {% endif %}
+    <!-- Bundles Section -->
+    <div class="space-y-6" id="bundles-section">
+        <div class="flex justify-between items-center">
+            <h3 class="text-lg font-medium text-gray-900 dark:text-white">{{ _("Wizard Bundles") }}</h3>
+            <button hx-get="{{ url_for('wizard_admin.create_bundle') }}"
+                    hx-target="#step-modal" 
+                    hx-trigger="click"
+                    class="inline-flex items-center px-3 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-primary hover:bg-amber-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary dark:focus:ring-offset-gray-800">
+                <svg class="w-4 h-4 mr-1.5" fill="currentColor" viewBox="0 0 20 20">
+                    <path fill-rule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clip-rule="evenodd"/>
+                </svg>
+                {{ _("Create Bundle") }}
+            </button>
+        </div>
 
-      <ol class="bundle-steps bg-white dark:bg-gray-800 rounded-lg border border-gray-200 dark:border-gray-700 divide-y divide-gray-200 dark:divide-gray-700"
-          data-bundle="{{ b.id }}" data-reorder-url="{{ url_for('wizard_admin.reorder_bundle', bundle_id=b.id) }}">
-        {% for bs in b.steps %}
-            <li class="flex items-center justify-between px-4 py-3" data-id="{{ bs.step.id }}">
-              <!-- drag handle -->
-              <svg class="drag w-4 h-4 cursor-grab text-gray-400 mr-3" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor"><path fill-rule="evenodd" d="M7 4a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0zM7 9a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0zM7 14a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0z" clip-rule="evenodd" /></svg>
+        {% if not bundles %}
+        <div class="text-center py-8">
+            <svg class="mx-auto h-12 w-12 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
+                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"></path>
+            </svg>
+            <h3 class="mt-2 text-sm font-medium text-gray-900 dark:text-white">{{ _("No bundles found") }}</h3>
+            <p class="mt-1 text-sm text-gray-500 dark:text-gray-400">{{ _("Create bundles to organize wizard steps into reusable groups.") }}</p>
+        </div>
+        {% endif %}
 
-              <span class="flex-1 text-sm font-medium text-gray-900 dark:text-white">{{ bs.step.title or _('Untitled') }}</span>
+        {% for b in bundles %}
+        <div class="bg-white dark:bg-gray-800 shadow-sm rounded-lg overflow-hidden border border-gray-200 dark:border-gray-700">
+            <div class="px-4 py-5 sm:px-6 bg-gray-50 dark:bg-gray-700/50 border-b border-gray-200 dark:border-gray-700">
+                <div class="flex items-center justify-between">
+                    <div>
+                        <h3 class="text-base font-medium text-gray-900 dark:text-white">{{ b.name }}</h3>
+                        {% if b.description %}
+                        <p class="mt-1 text-sm text-gray-500 dark:text-gray-400">{{ b.description }}</p>
+                        {% endif %}
+                    </div>
+                    <div class="flex items-center gap-2">
+                        <button hx-get="{{ url_for('wizard_admin.add_steps_modal', bundle_id=b.id) }}"
+                                hx-target="#step-modal" 
+                                hx-trigger="click"
+                                class="text-sm text-primary hover:text-amber-700 dark:text-primary_hover dark:hover:text-primary font-medium">
+                            {{ _("Add Steps") }}
+                        </button>
+                        <span class="text-gray-300 dark:text-gray-600">|</span>
+                        <button hx-get="{{ url_for('wizard_admin.edit_bundle', bundle_id=b.id) }}"
+                                hx-target="#step-modal" 
+                                hx-trigger="click"
+                                class="text-sm text-primary hover:text-amber-700 dark:text-primary_hover dark:hover:text-primary font-medium">
+                            {{ _("Edit") }}
+                        </button>
+                        <span class="text-gray-300 dark:text-gray-600">|</span>
+                        <form method="post" action="{{ url_for('wizard_admin.delete_bundle', bundle_id=b.id) }}" class="inline"
+                              hx-post="{{ url_for('wizard_admin.delete_bundle', bundle_id=b.id) }}"
+                              hx-target="#settings-content" 
+                              hx-swap="innerHTML"
+                              hx-confirm="{{ _('Are you sure you want to delete this bundle?') }}">
+                            <button type="submit" class="text-sm text-red-600 hover:text-red-800 dark:text-red-400 dark:hover:text-red-300 font-medium">
+                                {{ _("Delete") }}
+                            </button>
+                        </form>
+                    </div>
+                </div>
+            </div>
 
-              <span class="flex items-center gap-2">
-                <button hx-get="{{ url_for('wizard_admin.edit_step', step_id=bs.step.id) }}"
-                        hx-target="#step-modal" hx-trigger="click"
-                        class="text-blue-600 hover:underline text-sm mr-2">{{ _('Edit') }}</button>
-                <form method="post" action="{{ url_for('wizard_admin.delete_step', step_id=bs.step.id) }}" class="inline"
-                      hx-post="{{ url_for('wizard_admin.delete_step', step_id=bs.step.id) }}"
-                      hx-target="#tab-body" hx-swap="innerHTML"
-                      hx-confirm="{{ _('Are you sure you want to delete this step?') }}">
-                  <button type="submit" class="text-red-600 hover:underline text-sm">{{ _('Delete') }}</button>
-                </form>
-              </span>
+            <ol class="bundle-steps divide-y divide-gray-200 dark:divide-gray-700"
+                data-bundle="{{ b.id }}" 
+                data-reorder-url="{{ url_for('wizard_admin.reorder_bundle', bundle_id=b.id) }}">
+                {% for bs in b.steps %}
+                <li class="flex items-center px-4 py-3 hover:bg-gray-50 dark:hover:bg-gray-700/30 transition-colors" data-id="{{ bs.step.id }}">
+                    <svg class="drag w-5 h-5 cursor-grab text-gray-400 mr-3 hover:text-gray-600 dark:hover:text-gray-300" fill="currentColor" viewBox="0 0 20 20">
+                        <path d="M7 2a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM7 8a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM7 14a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM13 2a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM13 8a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM13 14a2 2 0 1 0 0 4 2 2 0 0 0 0-4z"/>
+                    </svg>
+                    
+                    <span class="flex-1 text-sm font-medium text-gray-900 dark:text-white">{{ bs.step.title or _('Untitled') }}</span>
+                    
+                    <div class="flex items-center gap-2 ml-4">
+                        <button hx-get="{{ url_for('wizard_admin.edit_step', step_id=bs.step.id) }}"
+                                hx-target="#step-modal" 
+                                hx-trigger="click"
+                                class="text-sm text-primary hover:text-amber-700 dark:text-primary_hover dark:hover:text-primary font-medium">
+                            {{ _('Edit') }}
+                        </button>
+                        <span class="text-gray-300 dark:text-gray-600">|</span>
+                        <form method="post" action="{{ url_for('wizard_admin.delete_step', step_id=bs.step.id) }}" class="inline"
+                              hx-post="{{ url_for('wizard_admin.delete_step', step_id=bs.step.id) }}"
+                              hx-target="#settings-content" 
+                              hx-swap="innerHTML"
+                              hx-confirm="{{ _('Are you sure you want to delete this step?') }}">
+                            <button type="submit" class="text-sm text-red-600 hover:text-red-800 dark:text-red-400 dark:hover:text-red-300 font-medium">
+                                {{ _('Delete') }}
+                            </button>
+                        </form>
+                    </div>
+                </li>
+                {% endfor %}
+            </ol>
 
-              <!-- grip icon on far right -->
-              <svg class="drag w-4 h-4 cursor-grab text-gray-400 ml-3" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor"><path fill-rule="evenodd" d="M7 4a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0zM7 9a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0zM7 14a1 1 0 112 0 1 1 0 01-2 0zm4 0a1 1 0 112 0 1 1 0 01-2 0z" clip-rule="evenodd" /></svg>
-            </li>
-          {% endfor %}
-      </ol>
+            {% if b.steps|length == 0 %}
+            <div class="px-4 py-3 text-center text-sm text-gray-500 dark:text-gray-400">
+                {{ _("No steps in this bundle yet") }}
+            </div>
+            {% endif %}
 
-      <button hx-get="{{ url_for('wizard_admin.create_step', bundle_id=b.id, simple=1) }}"
-              hx-target="#step-modal" hx-trigger="click"
-              class="mt-3 px-2 py-1 text-xs rounded bg-secondary text-white">{{ _("Add step") }}</button>
+            <div class="px-4 py-3 bg-gray-50 dark:bg-gray-700/50 border-t border-gray-200 dark:border-gray-700">
+                <button hx-get="{{ url_for('wizard_admin.create_step', bundle_id=b.id, simple=1) }}"
+                        hx-target="#step-modal" 
+                        hx-trigger="click"
+                        class="inline-flex items-center px-3 py-1.5 border border-gray-300 dark:border-gray-600 text-xs font-medium rounded text-gray-700 dark:text-gray-300 bg-white dark:bg-gray-800 hover:bg-gray-50 dark:hover:bg-gray-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary dark:focus:ring-offset-gray-800">
+                    <svg class="w-3 h-3 mr-1" fill="currentColor" viewBox="0 0 20 20">
+                        <path fill-rule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clip-rule="evenodd"/>
+                    </svg>
+                    {{ _("Create Step") }}
+                </button>
+            </div>
+        </div>
+        {% endfor %}
     </div>
-  {% endfor %}
-</section> 
\ No newline at end of file
+</div> 
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title accurately describes redesigning the settings page for mobile, and the code implements mobile-responsive features including fixed mobile header, sidebar navigation, and responsive layout changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title correctly states the mobile redesign goal, and the code changes add mobile-specific UI elements like mobile menu toggle, fixed header, and responsive sidebar navigation matching the description.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR is aligned. The title accurately describes redesigning the settings page for mobile elegance, and the code implements mobile-responsive design with fixed mobile header, sidebar navigation, and responsive layout changes. The empty description doesn't contradict the title.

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
