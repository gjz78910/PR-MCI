# PR Annotation: 3230823230

## 📊 PR Metadata

- **PR ID:** 3230823230
- **PR Number:** #38
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/creativetimofficial/notus-nextjs/pull/38

## 📈 Code Change Statistics

- **Files Changed:** 29
  - Source files: 22
  - Test files: 0
  - Doc files: 5
  - Config files: 2
- **Lines:** +5797 / -4001 (total churn: 9798)
- **File types:** .js:19|.md:4|.json:2|.css:2|.txt:1

---

## 📝 PR Title

```
Codex/update page layout and content
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

components/Cards/CardBarChart.js|components/Cards/CardLineChart.js|components/Dropdowns/IndexDropdown.js|components/Dropdowns/PagesDropdown.js|components/Navbars/AuthNavbar.js|components/Navbars/IndexNavbar.js|components/Sidebar/Sidebar.js|pages/auth/login.js|pages/landing.js|components/Footers/Footer.js|package.json|pages/_app.js|pages/index.js|styles/index.css|styles/tailwind.css|components/TikTokFeed.js|AGENTS.md|AI Coding New Workflow Your Practical Guide to Winning Contests.txt|CONTRIBUTING.md|LICENSE|Legacy_System_Integration_Architecture.md|README.md|components/CompanySection.js|components/FeatureItem.js|components/HeroSection.js|components/InfoSection.js|components/Stat.js|components/useScrollReveal.js|my-workflow.json

---

## 🔧 Code Patches (Full Diffs)

@@ -1,5 +1,5 @@
 import React from "react";
-import Chart from "chart.js";
+import Chart from "chart.js/auto";
 
 export default function CardBarChart() {
   React.useEffect(() => {
---FILE---
@@ -1,5 +1,5 @@
 import React from "react";
-import Chart from "chart.js";
+import Chart from "chart.js/auto";
 
 export default function CardLineChart() {
   React.useEffect(() => {
---FILE---
@@ -43,7 +43,7 @@ const IndexDropdown = () => {
         >
           Admin Layout
         </span>
-        <Link href="/admin/dashboard">
+        <Link href="/admin/dashboard" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -53,7 +53,7 @@ const IndexDropdown = () => {
             Dashboard
           </a>
         </Link>
-        <Link href="/admin/settings">
+        <Link href="/admin/settings" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -63,7 +63,7 @@ const IndexDropdown = () => {
             Settings
           </a>
         </Link>
-        <Link href="/admin/tables">
+        <Link href="/admin/tables" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -73,7 +73,7 @@ const IndexDropdown = () => {
             Tables
           </a>
         </Link>
-        <Link href="/admin/maps">
+        <Link href="/admin/maps" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -91,7 +91,7 @@ const IndexDropdown = () => {
         >
           Auth Layout
         </span>
-        <Link href="/auth/login">
+        <Link href="/auth/login" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -101,7 +101,7 @@ const IndexDropdown = () => {
             Login
           </a>
         </Link>
-        <Link href="/auth/register">
+        <Link href="/auth/register" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -119,7 +119,7 @@ const IndexDropdown = () => {
         >
           No Layout
         </span>
-        <Link href="/landing">
+        <Link href="/landing" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -129,7 +129,7 @@ const IndexDropdown = () => {
             Landing
           </a>
         </Link>
-        <Link href="/profile">
+        <Link href="/profile" legacyBehavior>
           <a
             href="#pablo"
             className={
---FILE---
@@ -43,7 +43,7 @@ const PagesDropdown = () => {
         >
           Admin Layout
         </span>
-        <Link href="/admin/dashboard">
+        <Link href="/admin/dashboard" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -53,7 +53,7 @@ const PagesDropdown = () => {
             Dashboard
           </a>
         </Link>
-        <Link href="/admin/settings">
+        <Link href="/admin/settings" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -63,7 +63,7 @@ const PagesDropdown = () => {
             Settings
           </a>
         </Link>
-        <Link href="/admin/tables">
+        <Link href="/admin/tables" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -73,7 +73,7 @@ const PagesDropdown = () => {
             Tables
           </a>
         </Link>
-        <Link href="/admin/maps">
+        <Link href="/admin/maps" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -91,7 +91,7 @@ const PagesDropdown = () => {
         >
           Auth Layout
         </span>
-        <Link href="/auth/login">
+        <Link href="/auth/login" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -101,7 +101,7 @@ const PagesDropdown = () => {
             Login
           </a>
         </Link>
-        <Link href="/auth/register">
+        <Link href="/auth/register" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -119,7 +119,7 @@ const PagesDropdown = () => {
         >
           No Layout
         </span>
-        <Link href="/landing">
+        <Link href="/landing" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -129,7 +129,7 @@ const PagesDropdown = () => {
             Landing
           </a>
         </Link>
-        <Link href="/profile">
+        <Link href="/profile" legacyBehavior>
           <a
             href="#pablo"
             className={
---FILE---
@@ -11,7 +11,7 @@ export default function Navbar(props) {
       <nav className="top-0 absolute z-50 w-full flex flex-wrap items-center justify-between px-2 py-3 navbar-expand-lg">
         <div className="container px-4 mx-auto flex flex-wrap items-center justify-between">
           <div className="w-full relative flex justify-between lg:w-auto lg:static lg:block lg:justify-start">
-            <Link href="/">
+            <Link href="/" legacyBehavior>
               <a
                 className="text-white text-sm font-bold leading-relaxed inline-block mr-4 py-2 whitespace-nowrap uppercase"
                 href="#pablo"
---FILE---
@@ -11,7 +11,7 @@ export default function Navbar(props) {
       <nav className="top-0 fixed z-50 w-full flex flex-wrap items-center justify-between px-2 py-3 navbar-expand-lg bg-white shadow">
         <div className="container px-4 mx-auto flex flex-wrap items-center justify-between">
           <div className="w-full relative flex justify-between lg:w-auto lg:static lg:block lg:justify-start">
-            <Link href="/">
+            <Link href="/" legacyBehavior>
               <a
                 className="text-blueGray-700 text-sm font-bold leading-relaxed inline-block mr-4 py-2 whitespace-nowrap uppercase"
                 href="#pablo"
---FILE---
@@ -21,7 +21,7 @@ export default function Sidebar() {
             <i className="fas fa-bars"></i>
           </button>
           {/* Brand */}
-          <Link href="/">
+          <Link href="/" legacyBehavior>
             <a
               href="#pablo"
               className="md:block text-left md:pb-2 text-blueGray-600 mr-0 inline-block whitespace-nowrap text-sm uppercase font-bold p-4 px-0"
@@ -49,7 +49,7 @@ export default function Sidebar() {
             <div className="md:min-w-full md:hidden block pb-4 mb-4 border-b border-solid border-blueGray-200">
               <div className="flex flex-wrap">
                 <div className="w-6/12">
-                  <Link href="/">
+                  <Link href="/" legacyBehavior>
                     <a
                       href="#pablo"
                       className="md:block text-left md:pb-2 text-blueGray-600 mr-0 inline-block whitespace-nowrap text-sm uppercase font-bold p-4 px-0"
@@ -90,7 +90,7 @@ export default function Sidebar() {
 
             <ul className="md:flex-col md:min-w-full flex flex-col list-none">
               <li className="items-center">
-                <Link href="/admin/dashboard">
+                <Link href="/admin/dashboard" legacyBehavior>
                   <a
                     href="#pablo"
                     className={
@@ -114,7 +114,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/admin/settings">
+                <Link href="/admin/settings" legacyBehavior>
                   <a
                     href="#pablo"
                     className={
@@ -138,7 +138,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/admin/tables">
+                <Link href="/admin/tables" legacyBehavior>
                   <a
                     href="#pablo"
                     className={
@@ -162,7 +162,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/admin/maps">
+                <Link href="/admin/maps" legacyBehavior>
                   <a
                     href="#pablo"
                     className={
@@ -196,7 +196,7 @@ export default function Sidebar() {
 
             <ul className="md:flex-col md:min-w-full flex flex-col list-none md:mb-4">
               <li className="items-center">
-                <Link href="/auth/login">
+                <Link href="/auth/login" legacyBehavior>
                   <a
                     href="#pablo"
                     className="text-blueGray-700 hover:text-blueGray-500 text-xs uppercase py-3 font-bold block"
@@ -208,7 +208,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/auth/register">
+                <Link href="/auth/register" legacyBehavior>
                   <a
                     href="#pablo"
                     className="text-blueGray-700 hover:text-blueGray-500 text-xs uppercase py-3 font-bold block"
@@ -230,7 +230,7 @@ export default function Sidebar() {
 
             <ul className="md:flex-col md:min-w-full flex flex-col list-none md:mb-4">
               <li className="items-center">
-                <Link href="/landing">
+                <Link href="/landing" legacyBehavior>
                   <a
                     href="#pablo"
                     className="text-blueGray-700 hover:text-blueGray-500 text-xs uppercase py-3 font-bold block"
@@ -242,7 +242,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/profile">
+                <Link href="/profile" legacyBehavior>
                   <a
                     href="#pablo"
                     className="text-blueGray-700 hover:text-blueGray-500 text-xs uppercase py-3 font-bold block"
---FILE---
@@ -103,7 +103,7 @@ export default function Login() {
                 </a>
               </div>
               <div className="w-1/2 text-right">
-                <Link href="/auth/register">
+                <Link href="/auth/register" legacyBehavior>
                   <a href="#pablo" className="text-blueGray-200">
                     <small>Create new account</small>
                   </a>
---FILE---
@@ -129,7 +129,7 @@ export default function Landing() {
                   good to go. Just make sure you enable them first via
                   JavaScript.
                 </p>
-                <Link href="/">
+                <Link href="/" legacyBehavior>
                   <a href="#pablo" className="font-bold text-blueGray-700 mt-8">
                     Check Notus NextJS!
                   </a>
---FILE---
@@ -1,5 +1,5 @@
 import React from "react";
-import Chart from "chart.js";
+import Chart from "chart.js/auto";
 
 export default function CardBarChart() {
   React.useEffect(() => {
---FILE---
@@ -1,5 +1,5 @@
 import React from "react";
-import Chart from "chart.js";
+import Chart from "chart.js/auto";
 
 export default function CardLineChart() {
   React.useEffect(() => {
---FILE---
@@ -43,7 +43,7 @@ const IndexDropdown = () => {
         >
           Admin Layout
         </span>
-        <Link href="/admin/dashboard">
+        <Link href="/admin/dashboard" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -53,7 +53,7 @@ const IndexDropdown = () => {
             Dashboard
           </a>
         </Link>
-        <Link href="/admin/settings">
+        <Link href="/admin/settings" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -63,7 +63,7 @@ const IndexDropdown = () => {
             Settings
           </a>
         </Link>
-        <Link href="/admin/tables">
+        <Link href="/admin/tables" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -73,7 +73,7 @@ const IndexDropdown = () => {
             Tables
           </a>
         </Link>
-        <Link href="/admin/maps">
+        <Link href="/admin/maps" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -91,7 +91,7 @@ const IndexDropdown = () => {
         >
           Auth Layout
         </span>
-        <Link href="/auth/login">
+        <Link href="/auth/login" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -101,7 +101,7 @@ const IndexDropdown = () => {
             Login
           </a>
         </Link>
-        <Link href="/auth/register">
+        <Link href="/auth/register" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -119,7 +119,7 @@ const IndexDropdown = () => {
         >
           No Layout
         </span>
-        <Link href="/landing">
+        <Link href="/landing" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -129,7 +129,7 @@ const IndexDropdown = () => {
             Landing
           </a>
         </Link>
-        <Link href="/profile">
+        <Link href="/profile" legacyBehavior>
           <a
             href="#pablo"
             className={
---FILE---
@@ -43,7 +43,7 @@ const PagesDropdown = () => {
         >
           Admin Layout
         </span>
-        <Link href="/admin/dashboard">
+        <Link href="/admin/dashboard" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -53,7 +53,7 @@ const PagesDropdown = () => {
             Dashboard
           </a>
         </Link>
-        <Link href="/admin/settings">
+        <Link href="/admin/settings" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -63,7 +63,7 @@ const PagesDropdown = () => {
             Settings
           </a>
         </Link>
-        <Link href="/admin/tables">
+        <Link href="/admin/tables" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -73,7 +73,7 @@ const PagesDropdown = () => {
             Tables
           </a>
         </Link>
-        <Link href="/admin/maps">
+        <Link href="/admin/maps" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -91,7 +91,7 @@ const PagesDropdown = () => {
         >
           Auth Layout
         </span>
-        <Link href="/auth/login">
+        <Link href="/auth/login" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -101,7 +101,7 @@ const PagesDropdown = () => {
             Login
           </a>
         </Link>
-        <Link href="/auth/register">
+        <Link href="/auth/register" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -119,7 +119,7 @@ const PagesDropdown = () => {
         >
           No Layout
         </span>
-        <Link href="/landing">
+        <Link href="/landing" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -129,7 +129,7 @@ const PagesDropdown = () => {
             Landing
           </a>
         </Link>
-        <Link href="/profile">
+        <Link href="/profile" legacyBehavior>
           <a
             href="#pablo"
             className={
---FILE---
@@ -11,7 +11,7 @@ export default function Navbar(props) {
       <nav className="top-0 absolute z-50 w-full flex flex-wrap items-center justify-between px-2 py-3 navbar-expand-lg">
         <div className="container px-4 mx-auto flex flex-wrap items-center justify-between">
           <div className="w-full relative flex justify-between lg:w-auto lg:static lg:block lg:justify-start">
-            <Link href="/">
+            <Link href="/" legacyBehavior>
               <a
                 className="text-white text-sm font-bold leading-relaxed inline-block mr-4 py-2 whitespace-nowrap uppercase"
                 href="#pablo"
---FILE---
@@ -11,7 +11,7 @@ export default function Navbar(props) {
       <nav className="top-0 fixed z-50 w-full flex flex-wrap items-center justify-between px-2 py-3 navbar-expand-lg bg-white shadow">
         <div className="container px-4 mx-auto flex flex-wrap items-center justify-between">
           <div className="w-full relative flex justify-between lg:w-auto lg:static lg:block lg:justify-start">
-            <Link href="/">
+            <Link href="/" legacyBehavior>
               <a
                 className="text-blueGray-700 text-sm font-bold leading-relaxed inline-block mr-4 py-2 whitespace-nowrap uppercase"
                 href="#pablo"
---FILE---
@@ -21,7 +21,7 @@ export default function Sidebar() {
             <i className="fas fa-bars"></i>
           </button>
           {/* Brand */}
-          <Link href="/">
+          <Link href="/" legacyBehavior>
             <a
               href="#pablo"
               className="md:block text-left md:pb-2 text-blueGray-600 mr-0 inline-block whitespace-nowrap text-sm uppercase font-bold p-4 px-0"
@@ -49,7 +49,7 @@ export default function Sidebar() {
             <div className="md:min-w-full md:hidden block pb-4 mb-4 border-b border-solid border-blueGray-200">
               <div className="flex flex-wrap">
                 <div className="w-6/12">
-                  <Link href="/">
+                  <Link href="/" legacyBehavior>
                     <a
                       href="#pablo"
                       className="md:block text-left md:pb-2 text-blueGray-600 mr-0 inline-block whitespace-nowrap text-sm uppercase font-bold p-4 px-0"
@@ -90,7 +90,7 @@ export default function Sidebar() {
 
             <ul className="md:flex-col md:min-w-full flex flex-col list-none">
               <li className="items-center">
-                <Link href="/admin/dashboard">
+                <Link href="/admin/dashboard" legacyBehavior>
                   <a
                     href="#pablo"
                     className={
@@ -114,7 +114,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/admin/settings">
+                <Link href="/admin/settings" legacyBehavior>
                   <a
                     href="#pablo"
                     className={
@@ -138,7 +138,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/admin/tables">
+                <Link href="/admin/tables" legacyBehavior>
                   <a
                     href="#pablo"
                     className={
@@ -162,7 +162,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/admin/maps">
+                <Link href="/admin/maps" legacyBehavior>
                   <a
                     href="#pablo"
                     className={
@@ -196,7 +196,7 @@ export default function Sidebar() {
 
             <ul className="md:flex-col md:min-w-full flex flex-col list-none md:mb-4">
               <li className="items-center">
-                <Link href="/auth/login">
+                <Link href="/auth/login" legacyBehavior>
                   <a
                     href="#pablo"
                     className="text-blueGray-700 hover:text-blueGray-500 text-xs uppercase py-3 font-bold block"
@@ -208,7 +208,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/auth/register">
+                <Link href="/auth/register" legacyBehavior>
                   <a
                     href="#pablo"
                     className="text-blueGray-700 hover:text-blueGray-500 text-xs uppercase py-3 font-bold block"
@@ -230,7 +230,7 @@ export default function Sidebar() {
 
             <ul className="md:flex-col md:min-w-full flex flex-col list-none md:mb-4">
               <li className="items-center">
-                <Link href="/landing">
+                <Link href="/landing" legacyBehavior>
                   <a
                     href="#pablo"
                     className="text-blueGray-700 hover:text-blueGray-500 text-xs uppercase py-3 font-bold block"
@@ -242,7 +242,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/profile">
+                <Link href="/profile" legacyBehavior>
                   <a
                     href="#pablo"
                     className="text-blueGray-700 hover:text-blueGray-500 text-xs uppercase py-3 font-bold block"
---FILE---
@@ -103,7 +103,7 @@ export default function Login() {
                 </a>
               </div>
               <div className="w-1/2 text-right">
-                <Link href="/auth/register">
+                <Link href="/auth/register" legacyBehavior>
                   <a href="#pablo" className="text-blueGray-200">
                     <small>Create new account</small>
                   </a>
---FILE---
@@ -129,7 +129,7 @@ export default function Landing() {
                   good to go. Just make sure you enable them first via
                   JavaScript.
                 </p>
-                <Link href="/">
+                <Link href="/" legacyBehavior>
                   <a href="#pablo" className="font-bold text-blueGray-700 mt-8">
                     Check Notus NextJS!
                   </a>
---FILE---
@@ -1,5 +1,5 @@
 import React from "react";
-import Chart from "chart.js";
+import Chart from "chart.js/auto";
 
 export default function CardBarChart() {
   React.useEffect(() => {
---FILE---
@@ -1,5 +1,5 @@
 import React from "react";
-import Chart from "chart.js";
+import Chart from "chart.js/auto";
 
 export default function CardLineChart() {
   React.useEffect(() => {
---FILE---
@@ -43,7 +43,7 @@ const IndexDropdown = () => {
         >
           Admin Layout
         </span>
-        <Link href="/admin/dashboard">
+        <Link href="/admin/dashboard" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -53,7 +53,7 @@ const IndexDropdown = () => {
             Dashboard
           </a>
         </Link>
-        <Link href="/admin/settings">
+        <Link href="/admin/settings" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -63,7 +63,7 @@ const IndexDropdown = () => {
             Settings
           </a>
         </Link>
-        <Link href="/admin/tables">
+        <Link href="/admin/tables" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -73,7 +73,7 @@ const IndexDropdown = () => {
             Tables
           </a>
         </Link>
-        <Link href="/admin/maps">
+        <Link href="/admin/maps" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -91,7 +91,7 @@ const IndexDropdown = () => {
         >
           Auth Layout
         </span>
-        <Link href="/auth/login">
+        <Link href="/auth/login" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -101,7 +101,7 @@ const IndexDropdown = () => {
             Login
           </a>
         </Link>
-        <Link href="/auth/register">
+        <Link href="/auth/register" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -119,7 +119,7 @@ const IndexDropdown = () => {
         >
           No Layout
         </span>
-        <Link href="/landing">
+        <Link href="/landing" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -129,7 +129,7 @@ const IndexDropdown = () => {
             Landing
           </a>
         </Link>
-        <Link href="/profile">
+        <Link href="/profile" legacyBehavior>
           <a
             href="#pablo"
             className={
---FILE---
@@ -43,7 +43,7 @@ const PagesDropdown = () => {
         >
           Admin Layout
         </span>
-        <Link href="/admin/dashboard">
+        <Link href="/admin/dashboard" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -53,7 +53,7 @@ const PagesDropdown = () => {
             Dashboard
           </a>
         </Link>
-        <Link href="/admin/settings">
+        <Link href="/admin/settings" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -63,7 +63,7 @@ const PagesDropdown = () => {
             Settings
           </a>
         </Link>
-        <Link href="/admin/tables">
+        <Link href="/admin/tables" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -73,7 +73,7 @@ const PagesDropdown = () => {
             Tables
           </a>
         </Link>
-        <Link href="/admin/maps">
+        <Link href="/admin/maps" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -91,7 +91,7 @@ const PagesDropdown = () => {
         >
           Auth Layout
         </span>
-        <Link href="/auth/login">
+        <Link href="/auth/login" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -101,7 +101,7 @@ const PagesDropdown = () => {
             Login
           </a>
         </Link>
-        <Link href="/auth/register">
+        <Link href="/auth/register" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -119,7 +119,7 @@ const PagesDropdown = () => {
         >
           No Layout
         </span>
-        <Link href="/landing">
+        <Link href="/landing" legacyBehavior>
           <a
             href="#pablo"
             className={
@@ -129,7 +129,7 @@ const PagesDropdown = () => {
             Landing
           </a>
         </Link>
-        <Link href="/profile">
+        <Link href="/profile" legacyBehavior>
           <a
             href="#pablo"
             className={
---FILE---
@@ -3,7 +3,7 @@ import React from "react";
 export default function Footer() {
   return (
     <>
-      <footer className="relative bg-blueGray-200 pt-8 pb-6">
+      <footer className="relative bg-gray-200 pt-8 pb-6">
         <div
           className="bottom-auto top-0 left-0 right-0 w-full absolute pointer-events-none overflow-hidden -mt-20 h-20"
           style={{ transform: "translateZ(0)" }}
@@ -18,7 +18,7 @@ export default function Footer() {
             y="0"
           >
             <polygon
-              className="text-blueGray-200 fill-current"
+              className="text-gray-200 fill-current"
               points="2560 0 2560 100 0 100"
             ></polygon>
           </svg>
@@ -27,7 +27,7 @@ export default function Footer() {
           <div className="flex flex-wrap text-center lg:text-left">
             <div className="w-full lg:w-6/12 px-4">
               <h4 className="text-3xl font-semibold">Let's keep in touch!</h4>
-              <h5 className="text-lg mt-0 mb-2 text-blueGray-600">
+              <h5 className="text-lg mt-0 mb-2 text-gray-300">
                 Find us on any of these platforms, we respond 1-2 business days.
               </h5>
               <div className="mt-6 lg:mb-0 mb-6">
@@ -50,7 +50,7 @@ export default function Footer() {
                   <i className="fab fa-dribbble"></i>
                 </button>
                 <button
-                  className="bg-white text-blueGray-800 shadow-lg font-normal h-10 w-10 items-center justify-center align-center rounded-full outline-none focus:outline-none mr-2"
+                  className="bg-white text-gray-800 shadow-lg font-normal h-10 w-10 items-center justify-center align-center rounded-full outline-none focus:outline-none mr-2"
                   type="button"
                 >
                   <i className="fab fa-github"></i>
@@ -60,77 +60,81 @@ export default function Footer() {
             <div className="w-full lg:w-6/12 px-4">
               <div className="flex flex-wrap items-top mb-6">
                 <div className="w-full lg:w-4/12 px-4 ml-auto">
-                  <span className="block uppercase text-blueGray-500 text-sm font-semibold mb-2">
+                  <span className="block uppercase text-gray-400 text-sm font-semibold mb-2">
                     Useful Links
                   </span>
                   <ul className="list-unstyled">
                     <li>
                       <a
-                        className="text-blueGray-600 hover:text-blueGray-800 font-semibold block pb-2 text-sm"
-                        href="https://www.creative-tim.com/presentation?ref=nnjs-footer"
+                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        href="https://japox.jp/"
+                        target="_blank"
+                        rel="noopener noreferrer"
                       >
                         About Us
                       </a>
                     </li>
                     <li>
                       <a
-                        className="text-blueGray-600 hover:text-blueGray-800 font-semibold block pb-2 text-sm"
-                        href="https://blog.creative-tim.com?ref=nnjs-footer"
+                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        href="https://www.japox.com/"
+                        target="_blank"
+                        rel="noopener noreferrer"
                       >
                         Blog
                       </a>
                     </li>
                     <li>
                       <a
-                        className="text-blueGray-600 hover:text-blueGray-800 font-semibold block pb-2 text-sm"
-                        href="https://www.github.com/creativetimofficial?ref=nnjs-footer"
+                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        href="https://www.japox.com/"
                       >
                         Github
                       </a>
                     </li>
                     <li>
                       <a
-                        className="text-blueGray-600 hover:text-blueGray-800 font-semibold block pb-2 text-sm"
-                        href="https://www.creative-tim.com/bootstrap-themes/free?ref=nnjs-footer"
+                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        href="https://japox.jp/"
                       >
                         Free Products
                       </a>
                     </li>
                   </ul>
                 </div>
                 <div className="w-full lg:w-4/12 px-4">
-                  <span className="block uppercase text-blueGray-500 text-sm font-semibold mb-2">
+                  <span className="block uppercase text-gray-400 text-sm font-semibold mb-2">
                     Other Resources
                   </span>
                   <ul className="list-unstyled">
                     <li>
                       <a
-                        className="text-blueGray-600 hover:text-blueGray-800 font-semibold block pb-2 text-sm"
-                        href="https://github.com/creativetimofficial/notus-nextjs/blob/main/LICENSE.md?ref=nnjs-footer"
+                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        href="https://japox.jp/"
                       >
                         MIT License
                       </a>
                     </li>
                     <li>
                       <a
-                        className="text-blueGray-600 hover:text-blueGray-800 font-semibold block pb-2 text-sm"
-                        href="https://creative-tim.com/terms?ref=nnjs-footer"
+                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        href="https://japox.jp/"
                       >
                         Terms & Conditions
                       </a>
                     </li>
                     <li>
                       <a
-                        className="text-blueGray-600 hover:text-blueGray-800 font-semibold block pb-2 text-sm"
-                        href="https://creative-tim.com/privacy?ref=nnjs-footer"
+                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        href="https://japox.jp/"
                       >
                         Privacy Policy
                       </a>
                     </li>
                     <li>
                       <a
-                        className="text-blueGray-600 hover:text-blueGray-800 font-semibold block pb-2 text-sm"
-                        href="https://creative-tim.com/contact-us?ref=nnjs-footer"
+                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        href="https://japox.jp/"
                       >
                         Contact Us
                       </a>
@@ -140,16 +144,18 @@ export default function Footer() {
               </div>
             </div>
           </div>
-          <hr className="my-6 border-blueGray-300" />
+          <hr className="my-6 border-gray-300" />
           <div className="flex flex-wrap items-center md:justify-between justify-center">
             <div className="w-full md:w-4/12 px-4 mx-auto text-center">
-              <div className="text-sm text-blueGray-500 font-semibold py-1">
-                Copyright © {new Date().getFullYear()} Notus NextJS by{" "}
+              <div className="text-sm text-gray-400 font-semibold py-1">
+                Copyright © {new Date().getFullYear()} JAPOX by{" "}
                 <a
-                  href="https://www.creative-tim.com?ref=nnjs-footer"
-                  className="text-blueGray-500 hover:text-blueGray-800"
+                  href="https://japox.jp/"
+                  className="text-gray-400 hover:text-gray-800"
+                  target="_blank"
+                  rel="noopener noreferrer"
                 >
-                  Creative Tim
+                  JAPOX
                 </a>
                 .
               </div>
---FILE---
@@ -11,7 +11,7 @@ export default function Navbar(props) {
       <nav className="top-0 absolute z-50 w-full flex flex-wrap items-center justify-between px-2 py-3 navbar-expand-lg">
         <div className="container px-4 mx-auto flex flex-wrap items-center justify-between">
           <div className="w-full relative flex justify-between lg:w-auto lg:static lg:block lg:justify-start">
-            <Link href="/">
+            <Link href="/" legacyBehavior>
               <a
                 className="text-white text-sm font-bold leading-relaxed inline-block mr-4 py-2 whitespace-nowrap uppercase"
                 href="#pablo"
@@ -37,10 +37,10 @@ export default function Navbar(props) {
             <ul className="flex flex-col lg:flex-row list-none mr-auto">
               <li className="flex items-center">
                 <a
-                  className="lg:text-white lg:hover:text-blueGray-200 text-blueGray-700 px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
+                  className="lg:text-white lg:hover:text-gray-200 text-gray-300 px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
                   href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/overview/notus?ref=nnjs-auth-navbar"
                 >
-                  <i className="lg:text-blueGray-200 text-blueGray-400 far fa-file-alt text-lg leading-lg mr-2" />{" "}
+                  <i className="lg:text-gray-200 text-gray-200 far fa-file-alt text-lg leading-lg mr-2" />{" "}
                   Docs
                 </a>
               </li>
@@ -51,40 +51,40 @@ export default function Navbar(props) {
               </li>
               <li className="flex items-center">
                 <a
-                  className="lg:text-white lg:hover:text-blueGray-200 text-blueGray-700 px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
+                  className="lg:text-white lg:hover:text-gray-200 text-gray-300 px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
                   href="https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fdemos.creative-tim.com%2Fnotus-nextjs%2F"
                   target="_blank"
                 >
-                  <i className="lg:text-blueGray-200 text-blueGray-400 fab fa-facebook text-lg leading-lg " />
+                  <i className="lg:text-gray-200 text-gray-200 fab fa-facebook text-lg leading-lg " />
                   <span className="lg:hidden inline-block ml-2">Share</span>
                 </a>
               </li>
 
               <li className="flex items-center">
                 <a
-                  className="lg:text-white lg:hover:text-blueGray-200 text-blueGray-700 px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
+                  className="lg:text-white lg:hover:text-gray-200 text-gray-300 px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
                   href="https://twitter.com/intent/tweet?url=https%3A%2F%2Fdemos.creative-tim.com%2Fnotus-nextjs%2F&text=Start%20your%20development%20with%20a%20Free%20Tailwind%20CSS%20and%20NextJS%20UI%20Kit%20and%20Admin.%20Let%20Notus%20NextJS%20amaze%20you%20with%20its%20cool%20features%20and%20build%20tools%20and%20get%20your%20project%20to%20a%20whole%20new%20level."
                   target="_blank"
                 >
-                  <i className="lg:text-blueGray-200 text-blueGray-400 fab fa-twitter text-lg leading-lg " />
+                  <i className="lg:text-gray-200 text-gray-200 fab fa-twitter text-lg leading-lg " />
                   <span className="lg:hidden inline-block ml-2">Tweet</span>
                 </a>
               </li>
 
               <li className="flex items-center">
                 <a
-                  className="lg:text-white lg:hover:text-blueGray-200 text-blueGray-700 px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
+                  className="lg:text-white lg:hover:text-gray-200 text-gray-300 px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
                   href="https://github.com/creativetimofficial/notus-nextjs?ref=nnjs-auth-navbar"
                   target="_blank"
                 >
-                  <i className="lg:text-blueGray-200 text-blueGray-400 fab fa-github text-lg leading-lg " />
+                  <i className="lg:text-gray-200 text-gray-200 fab fa-github text-lg leading-lg " />
                   <span className="lg:hidden inline-block ml-2">Star</span>
                 </a>
               </li>
 
               <li className="flex items-center">
                 <button
-                  className="bg-white text-blueGray-700 active:bg-blueGray-50 text-xs font-bold uppercase px-4 py-2 rounded shadow hover:shadow-md outline-none focus:outline-none lg:mr-1 lg:mb-0 ml-3 mb-3 ease-linear transition-all duration-150"
+                  className="bg-white text-gray-300 active:bg-gray-50 text-xs font-bold uppercase px-4 py-2 rounded shadow hover:shadow-md outline-none focus:outline-none lg:mr-1 lg:mb-0 ml-3 mb-3 ease-linear transition-all duration-150"
                   type="button"
                 >
                   <i className="fas fa-arrow-alt-circle-down"></i> Download
---FILE---
@@ -2,21 +2,20 @@ import React from "react";
 import Link from "next/link";
 // components
 
-import IndexDropdown from "components/Dropdowns/IndexDropdown.js";
 
 export default function Navbar(props) {
   const [navbarOpen, setNavbarOpen] = React.useState(false);
   return (
     <>
-      <nav className="top-0 fixed z-50 w-full flex flex-wrap items-center justify-between px-2 py-3 navbar-expand-lg bg-white shadow">
+      <nav className="top-0 fixed z-50 w-full flex flex-wrap items-center justify-between px-2 py-3 navbar-expand-lg bg-black shadow">
         <div className="container px-4 mx-auto flex flex-wrap items-center justify-between">
           <div className="w-full relative flex justify-between lg:w-auto lg:static lg:block lg:justify-start">
-            <Link href="/">
+            <Link href="/" legacyBehavior>
               <a
-                className="text-blueGray-700 text-sm font-bold leading-relaxed inline-block mr-4 py-2 whitespace-nowrap uppercase"
+                className="text-red-600 text-sm font-bold leading-relaxed inline-block mr-4 py-2 whitespace-nowrap uppercase"
                 href="#pablo"
               >
-                Notus NextJS
+                JAPOX
               </a>
             </Link>
             <button
@@ -29,67 +28,46 @@ export default function Navbar(props) {
           </div>
           <div
             className={
-              "lg:flex flex-grow items-center bg-white lg:bg-opacity-0 lg:shadow-none" +
+              "lg:flex flex-grow items-center bg-black lg:bg-opacity-0 lg:shadow-none" +
               (navbarOpen ? " block" : " hidden")
             }
             id="example-navbar-warning"
           >
             <ul className="flex flex-col lg:flex-row list-none mr-auto">
               <li className="flex items-center">
                 <a
-                  className="hover:text-blueGray-500 text-blueGray-700 px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
-                  href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/overview/notus?ref=nnjs-index-navbar"
+                  className="text-gray-300 hover:text-white px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
+                  href="https://japox.jp/"
+                  target="_blank"
+                  rel="noopener noreferrer"
                 >
-                  <i className="text-blueGray-400 far fa-file-alt text-lg leading-lg mr-2" />{" "}
-                  Docs
+                  <i className="text-gray-400 fas fa-info-circle text-lg leading-lg mr-2" />{" "}
+                  About
                 </a>
               </li>
             </ul>
             <ul className="flex flex-col lg:flex-row list-none lg:ml-auto">
-              <li className="flex items-center">
-                <IndexDropdown />
-              </li>
               <li className="flex items-center">
                 <a
-                  className="hover:text-blueGray-500 text-blueGray-700 px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
-                  href="https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fdemos.creative-tim.com%2Fnotus-nextjs%2F"
+                  className="text-gray-300 hover:text-white px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
+                  href="https://www.japox.com/"
                   target="_blank"
+                  rel="noopener noreferrer"
                 >
-                  <i className="text-blueGray-400 fab fa-facebook text-lg leading-lg " />
-                  <span className="lg:hidden inline-block ml-2">Share</span>
+                  <i className="text-gray-400 fas fa-shopping-cart text-lg leading-lg" />
+                  <span className="lg:hidden inline-block ml-2">Buy Cars</span>
                 </a>
               </li>
-
               <li className="flex items-center">
                 <a
-                  className="hover:text-blueGray-500 text-blueGray-700 px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
-                  href="https://twitter.com/intent/tweet?url=https%3A%2F%2Fdemos.creative-tim.com%2Fnotus-nextjs%2F&text=Start%20your%20development%20with%20a%20Free%20Tailwind%20CSS%20and%20NextJS%20UI%20Kit%20and%20Admin.%20Let%20Notus%20NextJS%20amaze%20you%20with%20its%20cool%20features%20and%20build%20tools%20and%20get%20your%20project%20to%20a%20whole%20new%20level."
+                  className="bg-red-600 hover:bg-red-700 text-white px-4 py-2 rounded text-xs font-bold uppercase shadow hover:shadow-lg flex items-center ml-3 mb-3 lg:mb-0"
+                  href="https://www.tiktok.com/@japox_corp"
                   target="_blank"
+                  rel="noopener noreferrer"
                 >
-                  <i className="text-blueGray-400 fab fa-twitter text-lg leading-lg " />
-                  <span className="lg:hidden inline-block ml-2">Tweet</span>
+                  <i className="fab fa-tiktok mr-2"></i> TikTok
                 </a>
               </li>
-
-              <li className="flex items-center">
-                <a
-                  className="hover:text-blueGray-500 text-blueGray-700 px-3 py-4 lg:py-2 flex items-center text-xs uppercase font-bold"
-                  href="https://github.com/creativetimofficial/notus-nextjs?ref=nnjs-index-navbar"
-                  target="_blank"
-                >
-                  <i className="text-blueGray-400 fab fa-github text-lg leading-lg " />
-                  <span className="lg:hidden inline-block ml-2">Star</span>
-                </a>
-              </li>
-
-              <li className="flex items-center">
-                <button
-                  className="bg-blueGray-700 text-white active:bg-blueGray-600 text-xs font-bold uppercase px-4 py-2 rounded shadow hover:shadow-lg outline-none focus:outline-none lg:mr-1 lg:mb-0 ml-3 mb-3 ease-linear transition-all duration-150"
-                  type="button"
-                >
-                  <i className="fas fa-arrow-alt-circle-down"></i> Download
-                </button>
-              </li>
             </ul>
           </div>
         </div>
---FILE---
@@ -21,7 +21,7 @@ export default function Sidebar() {
             <i className="fas fa-bars"></i>
           </button>
           {/* Brand */}
-          <Link href="/">
+          <Link href="/" legacyBehavior>
             <a
               href="#pablo"
               className="md:block text-left md:pb-2 text-blueGray-600 mr-0 inline-block whitespace-nowrap text-sm uppercase font-bold p-4 px-0"
@@ -49,7 +49,7 @@ export default function Sidebar() {
             <div className="md:min-w-full md:hidden block pb-4 mb-4 border-b border-solid border-blueGray-200">
               <div className="flex flex-wrap">
                 <div className="w-6/12">
-                  <Link href="/">
+                  <Link href="/" legacyBehavior>
                     <a
                       href="#pablo"
                       className="md:block text-left md:pb-2 text-blueGray-600 mr-0 inline-block whitespace-nowrap text-sm uppercase font-bold p-4 px-0"
@@ -90,7 +90,7 @@ export default function Sidebar() {
 
             <ul className="md:flex-col md:min-w-full flex flex-col list-none">
               <li className="items-center">
-                <Link href="/admin/dashboard">
+                <Link href="/admin/dashboard" legacyBehavior>
                   <a
                     href="#pablo"
                     className={
@@ -114,7 +114,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/admin/settings">
+                <Link href="/admin/settings" legacyBehavior>
                   <a
                     href="#pablo"
                     className={
@@ -138,7 +138,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/admin/tables">
+                <Link href="/admin/tables" legacyBehavior>
                   <a
                     href="#pablo"
                     className={
@@ -162,7 +162,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/admin/maps">
+                <Link href="/admin/maps" legacyBehavior>
                   <a
                     href="#pablo"
                     className={
@@ -196,7 +196,7 @@ export default function Sidebar() {
 
             <ul className="md:flex-col md:min-w-full flex flex-col list-none md:mb-4">
               <li className="items-center">
-                <Link href="/auth/login">
+                <Link href="/auth/login" legacyBehavior>
                   <a
                     href="#pablo"
                     className="text-blueGray-700 hover:text-blueGray-500 text-xs uppercase py-3 font-bold block"
@@ -208,7 +208,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/auth/register">
+                <Link href="/auth/register" legacyBehavior>
                   <a
                     href="#pablo"
                     className="text-blueGray-700 hover:text-blueGray-500 text-xs uppercase py-3 font-bold block"
@@ -230,7 +230,7 @@ export default function Sidebar() {
 
             <ul className="md:flex-col md:min-w-full flex flex-col list-none md:mb-4">
               <li className="items-center">
-                <Link href="/landing">
+                <Link href="/landing" legacyBehavior>
                   <a
                     href="#pablo"
                     className="text-blueGray-700 hover:text-blueGray-500 text-xs uppercase py-3 font-bold block"
@@ -242,7 +242,7 @@ export default function Sidebar() {
               </li>
 
               <li className="items-center">
-                <Link href="/profile">
+                <Link href="/profile" legacyBehavior>
                   <a
                     href="#pablo"
                     className="text-blueGray-700 hover:text-blueGray-500 text-xs uppercase py-3 font-bold block"
---FILE---
@@ -1,6 +1,6 @@
 {
   "name": "notus-nextjs",
-  "homepage": "https://demos.creative-tim.com/notus-nextjs",
+  "homepage": "https://www.japox.com/",
   "version": "1.1.0",
   "description": "Notus NextJS - A free Tailwind CSS, NextJS and React UI Kit and Admin by Creative Tim.",
   "repository": "https://github.com/creativetimofficial/notus-nextjs",
---FILE---
@@ -8,6 +8,7 @@ import PageChange from "components/PageChange/PageChange.js";
 
 import "@fortawesome/fontawesome-free/css/all.min.css";
 import "styles/tailwind.css";
+import "styles/index.css";
 
 Router.events.on("routeChangeStart", (url) => {
   console.log(`Loading: ${url}`);
@@ -31,21 +32,14 @@ export default class MyApp extends App {
     let comment = document.createComment(`
 
 =========================================================
-* Notus NextJS - v1.1.0 based on Tailwind Starter Kit by Creative Tim
+* JAPOX Landing Page - based on Tailwind CSS
 =========================================================
 
-* Product Page: https://www.creative-tim.com/product/notus-nextjs
-* Copyright 2021 Creative Tim (https://www.creative-tim.com)
-* Licensed under MIT (https://github.com/creativetimofficial/notus-nextjs/blob/main/LICENSE.md)
-
-* Tailwind Starter Kit Page: https://www.creative-tim.com/learning-lab/tailwind-starter-kit/presentation
-
-* Coded by Creative Tim
+* About: https://japox.jp/
+* Buy Cars: https://www.japox.com/
 
 =========================================================
 
-* The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
-
 `);
     document.insertBefore(comment, document.documentElement);
   }
@@ -70,7 +64,7 @@ export default class MyApp extends App {
             name="viewport"
             content="width=device-width, initial-scale=1, shrink-to-fit=no"
           />
-          <title>Notus NextJS by Creative Tim</title>
+          <title>JAPOX - Premium Japanese Performance</title>
           <script src="https://maps.googleapis.com/maps/api/js?key=YOUR_KEY_HERE"></script>
         </Head>
         <Layout>
---FILE---
@@ -103,7 +103,7 @@ export default function Login() {
                 </a>
               </div>
               <div className="w-1/2 text-right">
-                <Link href="/auth/register">
+                <Link href="/auth/register" legacyBehavior>
                   <a href="#pablo" className="text-blueGray-200">
                     <small>Create new account</small>
                   </a>
---FILE---
@@ -13,37 +13,30 @@ export default function Index() {
         <div className="container mx-auto items-center flex flex-wrap">
           <div className="w-full md:w-8/12 lg:w-6/12 xl:w-6/12 px-4">
             <div className="pt-32 sm:pt-0">
-              <h2 className="font-semibold text-4xl text-blueGray-600">
-                Notus NextJS - A beautiful extension for Tailwind CSS.
+              <h2 className="font-semibold text-4xl text-red-600">
+                JAPOX - Premium Japanese Performance
               </h2>
-              <p className="mt-4 text-lg leading-relaxed text-blueGray-500">
-                Notus NextJS is Free and Open Source. It does not change any of
-                the CSS from{" "}
-                <a
-                  href="https://tailwindcss.com/?ref=creativetim"
-                  className="text-blueGray-600"
-                  target="_blank"
-                  rel="noopener noreferrer"
-                >
-                  Tailwind CSS
-                </a>
-                . It features multiple HTML elements and it comes with dynamic
-                components for ReactJS, Vue and Angular.
+              <p className="mt-4 text-lg leading-relaxed text-gray-200">
+                JAPOX Corporation (ジャポックス株式会社) is Japan's most innovative
+                used car export company. Follow us on TikTok for the latest
+                vehicle updates and promotions.
               </p>
               <div className="mt-12">
                 <a
-                  href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/overview/notus?ref=nnjs-index"
+                  href="https://www.tiktok.com/@japox_corp"
                   target="_blank"
-                  className="get-started text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-blueGray-400 active:bg-blueGray-500 uppercase text-sm shadow hover:shadow-lg ease-linear transition-all duration-150"
+                  rel="noopener noreferrer"
+                  className="get-started text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-red-600 hover:bg-red-700 uppercase text-sm shadow hover:shadow-lg ease-linear transition-all duration-150"
                 >
-                  Get started
+                  Follow on TikTok
                 </a>
                 <a
-                  href="https://github.com/creativetimofficial/notus-nextjs?ref=nnjs-index"
-                  className="github-star ml-1 text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-blueGray-700 active:bg-blueGray-600 uppercase text-sm shadow hover:shadow-lg"
+                  href="https://www.japox.com/"
+                  className="github-star ml-1 text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-gray-700 active:bg-gray-600 uppercase text-sm shadow hover:shadow-lg"
                   target="_blank"
+                  rel="noopener noreferrer"
                 >
-                  Github Star
+                  Buy Cars
                 </a>
               </div>
             </div>
@@ -56,7 +49,7 @@ export default function Index() {
         />
       </section>
 
-      <section className="mt-48 md:mt-40 pb-40 relative bg-blueGray-100">
+      <section className="mt-48 md:mt-40 pb-40 relative bg-gray-900">
         <div
           className="-mt-20 top-0 bottom-auto left-0 right-0 w-full absolute h-20"
           style={{ transform: "translateZ(0)" }}
@@ -71,15 +64,15 @@ export default function Index() {
             y="0"
           >
             <polygon
-              className="text-blueGray-100 fill-current"
+              className="text-gray-800 fill-current"
               points="2560 0 2560 100 0 100"
             ></polygon>
           </svg>
         </div>
         <div className="container mx-auto">
           <div className="flex flex-wrap items-center">
             <div className="w-10/12 md:w-6/12 lg:w-4/12 px-12 md:px-4 mr-auto ml-auto -mt-32">
-              <div className="relative flex flex-col min-w-0 break-words bg-white w-full mb-6 shadow-lg rounded-lg bg-blueGray-700">
+              <div className="relative flex flex-col min-w-0 break-words bg-white w-full mb-6 shadow-lg rounded-lg bg-gray-800">
                 <img
                   alt="..."
                   src="https://images.unsplash.com/photo-1498050108023-c5249f4df085?ixlib=rb-1.2.1&ixid=eyJhcHBfaWQiOjEyMDd9&auto=format&fit=crop&w=700&q=80"
@@ -94,7 +87,7 @@ export default function Index() {
                   >
                     <polygon
                       points="-30,95 583,95 583,65"
-                      className="text-blueGray-700 fill-current"
+                      className="text-gray-800 fill-current"
                     ></polygon>
                   </svg>
                   <h4 className="text-xl font-bold text-white">
@@ -115,57 +108,47 @@ export default function Index() {
                 <div className="w-full md:w-6/12 px-4">
                   <div className="relative flex flex-col mt-4">
                     <div className="px-4 py-5 flex-auto">
-                      <div className="text-blueGray-500 p-3 text-center inline-flex items-center justify-center w-12 h-12 mb-5 shadow-lg rounded-full bg-white">
-                        <i className="fas fa-sitemap"></i>
+                      <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-12 h-12 mb-5 shadow-lg rounded-full bg-white">
+                        <i className="fab fa-tiktok"></i>
                       </div>
-                      <h6 className="text-xl mb-1 font-semibold">
-                        CSS Components
-                      </h6>
-                      <p className="mb-4 text-blueGray-500">
-                        Notus NextJS comes with a huge number of Fully Coded CSS
-                        components.
+                      <h6 className="text-xl mb-1 font-semibold">TikTok</h6>
+                      <p className="mb-4 text-gray-200">
+                        Follow our TikTok for vehicle showcases and promotions.
                       </p>
                     </div>
                   </div>
                   <div className="relative flex flex-col min-w-0">
                     <div className="px-4 py-5 flex-auto">
-                      <div className="text-blueGray-500 p-3 text-center inline-flex items-center justify-center w-12 h-12 mb-5 shadow-lg rounded-full bg-white">
-                        <i className="fas fa-drafting-compass"></i>
+                      <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-12 h-12 mb-5 shadow-lg rounded-full bg-white">
+                        <i className="fab fa-instagram"></i>
                       </div>
-                      <h6 className="text-xl mb-1 font-semibold">
-                        JavaScript Components
-                      </h6>
-                      <p className="mb-4 text-blueGray-500">
-                        We also feature many dynamic components for React,
-                        NextJS, Vue and Angular.
+                      <h6 className="text-xl mb-1 font-semibold">Instagram</h6>
+                      <p className="mb-4 text-gray-200">
+                        See behind-the-scenes photos and updates on Instagram.
                       </p>
                     </div>
                   </div>
                 </div>
                 <div className="w-full md:w-6/12 px-4">
                   <div className="relative flex flex-col min-w-0 mt-4">
                     <div className="px-4 py-5 flex-auto">
-                      <div className="text-blueGray-500 p-3 text-center inline-flex items-center justify-center w-12 h-12 mb-5 shadow-lg rounded-full bg-white">
-                        <i className="fas fa-newspaper"></i>
+                      <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-12 h-12 mb-5 shadow-lg rounded-full bg-white">
+                        <i className="fab fa-youtube"></i>
                       </div>
-                      <h6 className="text-xl mb-1 font-semibold">Pages</h6>
-                      <p className="mb-4 text-blueGray-500">
-                        This extension also comes with 3 sample pages. They are
-                        fully coded so you can start working instantly.
+                      <h6 className="text-xl mb-1 font-semibold">YouTube</h6>
+                      <p className="mb-4 text-gray-200">
+                        Watch in-depth vehicle reviews on our YouTube channel.
                       </p>
                     </div>
                   </div>
                   <div className="relative flex flex-col min-w-0">
                     <div className="px-4 py-5 flex-auto">
-                      <div className="text-blueGray-500 p-3 text-center inline-flex items-center justify-center w-12 h-12 mb-5 shadow-lg rounded-full bg-white">
-                        <i className="fas fa-file-alt"></i>
+                      <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-12 h-12 mb-5 shadow-lg rounded-full bg-white">
+                        <i className="fab fa-twitter"></i>
                       </div>
-                      <h6 className="text-xl mb-1 font-semibold">
-                        Documentation
-                      </h6>
-                      <p className="mb-4 text-blueGray-500">
-                        Built by developers for developers. You will love how
-                        easy is to to work with Notus NextJS.
+                      <h6 className="text-xl mb-1 font-semibold">X</h6>
+                      <p className="mb-4 text-gray-200">
+                        Follow our latest news and updates on X (Twitter).
                       </p>
                     </div>
                   </div>
@@ -178,47 +161,33 @@ export default function Index() {
         <div className="container mx-auto overflow-hidden pb-20">
           <div className="flex flex-wrap items-center">
             <div className="w-full md:w-4/12 px-12 md:px-4 ml-auto mr-auto mt-48">
-              <div className="text-blueGray-500 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
-                <i className="fas fa-sitemap text-xl"></i>
+              <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
+                <i className="fab fa-tiktok text-xl"></i>
               </div>
               <h3 className="text-3xl mb-2 font-semibold leading-normal">
-                CSS Components
+                Join our Community
               </h3>
-              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-blueGray-600">
-                Every element that you need in a product comes built in as a
-                component. All components fit perfectly with each other and can
-                have different colours.
+              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-300">
+                Stay connected with JAPOX across social media for the latest cars and company news.
               </p>
               <div className="block pb-6">
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Buttons
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Inputs
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Labels
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Menus
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Navbars
+                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
+                  TikTok
                 </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Pagination
+                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
+                  Instagram
                 </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Progressbars
+                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
+                  YouTube
                 </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Typography
+                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
+                  X
                 </span>
               </div>
               <a
                 href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/alerts/notus?ref=nnjs-index"
                 target="_blank"
-                className="font-bold text-blueGray-700 hover:text-blueGray-500 ease-linear transition-all duration-150"
+                className="font-bold text-gray-700 hover:text-gray-200 ease-linear transition-all duration-150"
               >
                 View All{" "}
                 <i className="fa fa-angle-double-right ml-1 leading-relaxed"></i>
@@ -299,7 +268,7 @@ export default function Index() {
                     href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/alerts/notus?ref=vtw-index"
                     target="_blank"
                   >
-                    <div className="bg-blueGray-700 shadow-lg rounded-lg text-center p-8 mt-8">
+                    <div className="bg-gray-700 shadow-lg rounded-lg text-center p-8 mt-8">
                       <img
                         alt="..."
                         className="shadow-md rounded-full max-w-full w-16 mx-auto p-2 bg-white"
@@ -362,51 +331,51 @@ export default function Index() {
             </div>
 
             <div className="w-full md:w-4/12 px-12 md:px-4 ml-auto mr-auto mt-48">
-              <div className="text-blueGray-500 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
+              <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
                 <i className="fas fa-drafting-compass text-xl"></i>
               </div>
               <h3 className="text-3xl mb-2 font-semibold leading-normal">
                 Javascript Components
               </h3>
-              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-blueGray-600">
+              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-300">
                 In order to create a great User Experience some components
                 require JavaScript. In this way you can manipulate the elements
                 on the page and give more options to your users.
               </p>
-              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-blueGray-600">
+              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-300">
                 We created a set of Components that are dynamic and come to help
                 you.
               </p>
               <div className="block pb-6">
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
+                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
                   Alerts
                 </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
+                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
                   Dropdowns
                 </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
+                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
                   Menus
                 </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
+                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
                   Modals
                 </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
+                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
                   Navbars
                 </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
+                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
                   Popovers
                 </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
+                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
                   Tabs
                 </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-white uppercase last:mr-0 mr-2 mt-2">
+                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
                   Tooltips
                 </span>
               </div>
               <a
                 href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/alerts/notus?ref=nnjs-index"
                 target="_blank"
-                className="font-bold text-blueGray-700 hover:text-blueGray-500 ease-linear transition-all duration-150"
+                className="font-bold text-gray-700 hover:text-gray-200 ease-linear transition-all duration-150"
               >
                 View all{" "}
                 <i className="fa fa-angle-double-right ml-1 leading-relaxed"></i>
@@ -419,13 +388,13 @@ export default function Index() {
           <div className="items-center flex flex-wrap">
             <div className="w-full md:w-5/12 ml-auto px-12 md:px-4">
               <div className="md:pr-12">
-                <div className="text-blueGray-500 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
+                <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
                   <i className="fas fa-file-alt text-xl"></i>
                 </div>
                 <h3 className="text-3xl font-semibold">
                   Complex Documentation
                 </h3>
-                <p className="mt-4 text-lg leading-relaxed text-blueGray-500">
+                <p className="mt-4 text-lg leading-relaxed text-gray-200">
                   This extension comes a lot of fully coded examples that help
                   you get started faster. You can adjust the colors and also the
                   programming language. You can change the text and images and
@@ -435,12 +404,12 @@ export default function Index() {
                   <li className="py-2">
                     <div className="flex items-center">
                       <div>
-                        <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-blueGray-50 mr-3">
+                        <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-gray-50 mr-3">
                           <i className="fas fa-fingerprint"></i>
                         </span>
                       </div>
                       <div>
-                        <h4 className="text-blueGray-500">
+                        <h4 className="text-gray-200">
                           Built by Developers for Developers
                         </h4>
                       </div>
@@ -449,12 +418,12 @@ export default function Index() {
                   <li className="py-2">
                     <div className="flex items-center">
                       <div>
-                        <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-blueGray-50 mr-3">
+                        <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-gray-50 mr-3">
                           <i className="fab fa-html5"></i>
                         </span>
                       </div>
                       <div>
-                        <h4 className="text-blueGray-500">
+                        <h4 className="text-gray-200">
                           Carefully crafted code for Components
                         </h4>
                       </div>
@@ -463,12 +432,12 @@ export default function Index() {
                   <li className="py-2">
                     <div className="flex items-center">
                       <div>
-                        <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-blueGray-50 mr-3">
+                        <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-gray-50 mr-3">
                           <i className="far fa-paper-plane"></i>
                         </span>
                       </div>
                       <div>
-                        <h4 className="text-blueGray-500">
+                        <h4 className="text-gray-200">
                           Dynamic Javascript Components
                         </h4>
                       </div>
@@ -494,17 +463,16 @@ export default function Index() {
 
         <div className="justify-center text-center flex flex-wrap mt-24">
           <div className="w-full md:w-6/12 px-12 md:px-4">
-            <h2 className="font-semibold text-4xl">Beautiful Example Pages</h2>
-            <p className="text-lg leading-relaxed mt-4 mb-4 text-blueGray-500">
-              Notus NextJS is a completly new product built using our past
-              experience in web templates. Take the examples we made for you and
-              start playing with them.
+            <h2 className="font-semibold text-4xl">Explore JAPOX</h2>
+            <p className="text-lg leading-relaxed mt-4 mb-4 text-gray-200">
+              Discover how JAPOX is revolutionizing Japanese used car exports
+              through technology and unmatched quality.
             </p>
           </div>
         </div>
       </section>
 
-      <section className="block relative z-1 bg-blueGray-600">
+      <section className="block relative z-1 bg-gray-600">
         <div className="container mx-auto">
           <div className="justify-center flex flex-wrap">
             <div className="w-full lg:w-12/12 px-4  -mt-24">
@@ -559,21 +527,21 @@ export default function Index() {
         </div>
       </section>
 
-      <section className="py-20 bg-blueGray-600 overflow-hidden">
+      <section className="py-20 bg-gray-600 overflow-hidden">
         <div className="container mx-auto pb-64">
           <div className="flex flex-wrap justify-center">
             <div className="w-full md:w-5/12 px-12 md:px-4 ml-auto mr-auto md:mt-64">
-              <div className="text-blueGray-500 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
+              <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
                 <i className="fas fa-code-branch text-xl"></i>
               </div>
               <h3 className="text-3xl mb-2 font-semibold leading-normal text-white">
                 Open Source
               </h3>
-              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-blueGray-400">
+              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-400">
                 Since{" "}
                 <a
                   href="https://tailwindcss.com/?ref=creative"
-                  className="text-blueGray-300"
+                  className="text-gray-300"
                   target="_blank"
                 >
                   Tailwind CSS
@@ -582,27 +550,27 @@ export default function Index() {
                 too. You can give this version a try to feel the design and also
                 test the quality of the code!
               </p>
-              <p className="text-lg font-light leading-relaxed mt-0 mb-4 text-blueGray-400">
+              <p className="text-lg font-light leading-relaxed mt-0 mb-4 text-gray-400">
                 Get it free on Github and please help us spread the news with a
                 Star!
               </p>
               <a
                 href="https://github.com/creativetimofficial/notus-nextjs?ref=nnjs-index"
                 target="_blank"
-                className="github-star mt-4 inline-block text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-blueGray-700 active:bg-blueGray-600 uppercase text-sm shadow hover:shadow-lg"
+                className="github-star mt-4 inline-block text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-gray-700 active:bg-gray-600 uppercase text-sm shadow hover:shadow-lg"
               >
                 Github Star
               </a>
             </div>
 
             <div className="w-full md:w-4/12 px-4 mr-auto ml-auto mt-32 relative">
-              <i className="fab fa-github text-blueGray-700 absolute text-55 -top-150-px -right-100 left-auto opacity-80"></i>
+              <i className="fab fa-github text-gray-700 absolute text-55 -top-150-px -right-100 left-auto opacity-80"></i>
             </div>
           </div>
         </div>
       </section>
 
-      <section className="pb-16 bg-blueGray-200 relative pt-32">
+      <section className="pb-16 bg-gray-200 relative pt-32">
         <div
           className="-mt-20 top-0 bottom-auto left-0 right-0 w-full absolute h-20"
           style={{ transform: "translateZ(0)" }}
@@ -617,7 +585,7 @@ export default function Index() {
             y="0"
           >
             <polygon
-              className="text-blueGray-200 fill-current"
+              className="text-gray-200 fill-current"
               points="2560 0 2560 100 0 100"
             ></polygon>
           </svg>
@@ -634,7 +602,7 @@ export default function Index() {
               <h3 className="font-semibold text-3xl">
                 Do you love this Starter Kit?
               </h3>
-              <p className="text-blueGray-500 text-lg leading-relaxed mt-4 mb-4">
+              <p className="text-gray-200 text-lg leading-relaxed mt-4 mb-4">
                 Cause if you do, it can be yours now. Hit the buttons below to
                 navigate to get the Free version for your next project. Build a
                 new web app or give an old project a new look!
@@ -643,14 +611,14 @@ export default function Index() {
                 <a
                   href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/overview/notus?ref=nnjs-index"
                   target="_blank"
-                  className="get-started text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-2 bg-blueGray-400 active:bg-blueGray-500 uppercase text-sm shadow hover:shadow-lg ease-linear transition-all duration-150"
+                  className="get-started text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-2 bg-gray-400 active:bg-gray-500 uppercase text-sm shadow hover:shadow-lg ease-linear transition-all duration-150"
                 >
                   Get started
                 </a>
                 <a
                   href="https://github.com/creativetimofficial/notus-nextjs?ref=nnjs-index"
                   target="_blank"
-                  className="github-star sm:ml-1 text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-blueGray-700 active:bg-blueGray-600 uppercase text-sm shadow hover:shadow-lg"
+                  className="github-star sm:ml-1 text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-gray-700 active:bg-gray-600 uppercase text-sm shadow hover:shadow-lg"
                 >
                   <i className="fab fa-github text-lg mr-1"></i>
                   <span>Help With a Star</span>
---FILE---
@@ -31,10 +31,11 @@ export default function Landing() {
                   <h1 className="text-white font-semibold text-5xl">
                     Your story starts with us.
                   </h1>
-                  <p className="mt-4 text-lg text-blueGray-200">
-                    This is a simple example of a Landing Page you can build
-                    using Notus NextJS. It features multiple CSS components
-                    based on the Tailwind CSS design system.
+                  <p className="mt-4 text-lg text-gray-200">
+                    Stay connected with JAPOX across all of our social media
+                    channels. Follow our TikTok for the latest car arrivals and
+                    behind-the-scenes videos, and join us on Instagram, X, and
+                    YouTube for more updates.
                   </p>
                 </div>
               </div>
@@ -54,14 +55,14 @@ export default function Landing() {
               y="0"
             >
               <polygon
-                className="text-blueGray-200 fill-current"
+                className="text-gray-200 fill-current"
                 points="2560 0 2560 100 0 100"
               ></polygon>
             </svg>
           </div>
         </div>
 
-        <section className="pb-20 bg-blueGray-200 -mt-24">
+        <section className="pb-20 bg-gray-200 -mt-24">
           <div className="container mx-auto px-4">
             <div className="flex flex-wrap">
               <div className="lg:pt-12 pt-6 w-full md:w-4/12 px-4 text-center">
@@ -71,7 +72,7 @@ export default function Landing() {
                       <i className="fas fa-award"></i>
                     </div>
                     <h6 className="text-xl font-semibold">Awarded Agency</h6>
-                    <p className="mt-2 mb-4 text-blueGray-500">
+                    <p className="mt-2 mb-4 text-gray-300">
                       Divide details about your product or agency work into
                       parts. A paragraph describing a feature will be enough.
                     </p>
@@ -86,7 +87,7 @@ export default function Landing() {
                       <i className="fas fa-retweet"></i>
                     </div>
                     <h6 className="text-xl font-semibold">Free Revisions</h6>
-                    <p className="mt-2 mb-4 text-blueGray-500">
+                    <p className="mt-2 mb-4 text-gray-300">
                       Keep you user engaged by providing meaningful information.
                       Remember that by this time, the user is curious.
                     </p>
@@ -101,7 +102,7 @@ export default function Landing() {
                       <i className="fas fa-fingerprint"></i>
                     </div>
                     <h6 className="text-xl font-semibold">Verified Company</h6>
-                    <p className="mt-2 mb-4 text-blueGray-500">
+                    <p className="mt-2 mb-4 text-gray-300">
                       Write a few lines about each one. A paragraph describing a
                       feature will be enough. Keep you user engaged!
                     </p>
@@ -112,32 +113,32 @@ export default function Landing() {
 
             <div className="flex flex-wrap items-center mt-32">
               <div className="w-full md:w-5/12 px-4 mr-auto ml-auto">
-                <div className="text-blueGray-500 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
+                <div className="text-gray-300 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
                   <i className="fas fa-user-friends text-xl"></i>
                 </div>
                 <h3 className="text-3xl mb-2 font-semibold leading-normal">
                   Working with us is a pleasure
                 </h3>
-                <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-blueGray-600">
+                <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-300">
                   Don't let your uses guess by attaching tooltips and popoves to
                   any element. Just make sure you enable them first via
                   JavaScript.
                 </p>
-                <p className="text-lg font-light leading-relaxed mt-0 mb-4 text-blueGray-600">
+                <p className="text-lg font-light leading-relaxed mt-0 mb-4 text-gray-300">
                   The kit comes with three pre-built pages to help you get
                   started faster. You can change the text and images and you're
                   good to go. Just make sure you enable them first via
                   JavaScript.
                 </p>
-                <Link href="/">
-                  <a href="#pablo" className="font-bold text-blueGray-700 mt-8">
+                <Link href="/" legacyBehavior>
+                  <a href="#pablo" className="font-bold text-gray-700 mt-8">
                     Check Notus NextJS!
                   </a>
                 </Link>
               </div>
 
               <div className="w-full md:w-4/12 px-4 mr-auto ml-auto">
-                <div className="relative flex flex-col min-w-0 break-words bg-white w-full mb-6 shadow-lg rounded-lg bg-blueGray-700">
+                <div className="relative flex flex-col min-w-0 break-words bg-white w-full mb-6 shadow-lg rounded-lg bg-gray-700">
                   <img
                     alt="..."
                     src="https://images.unsplash.com/photo-1522202176988-66273c2fd55f?ixlib=rb-1.2.1&ixid=eyJhcHBfaWQiOjEyMDd9&auto=format&fit=crop&w=1051&q=80"
@@ -152,7 +153,7 @@ export default function Landing() {
                     >
                       <polygon
                         points="-30,95 583,95 583,65"
-                        className="text-blueGray-700 fill-current"
+                        className="text-gray-700 fill-current"
                       ></polygon>
                     </svg>
                     <h4 className="text-xl font-bold text-white">
@@ -202,11 +203,11 @@ export default function Landing() {
               </div>
               <div className="w-full md:w-5/12 ml-auto mr-auto px-4">
                 <div className="md:pr-12">
-                  <div className="text-blueGray-500 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-blueGray-200">
+                  <div className="text-gray-300 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-gray-200">
                     <i className="fas fa-rocket text-xl"></i>
                   </div>
-                  <h3 className="text-3xl font-semibold">A growing company</h3>
-                  <p className="mt-4 text-lg leading-relaxed text-blueGray-500">
+                  <h3 className="text-3xl font-semibold">Join our community</h3>
+                  <p className="mt-4 text-lg leading-relaxed text-gray-300">
                     The extension comes with three pre-built pages to help you
                     get started faster. You can change the text and images and
                     you're good to go.
@@ -215,41 +216,41 @@ export default function Landing() {
                     <li className="py-2">
                       <div className="flex items-center">
                         <div>
-                          <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-blueGray-100 mr-3">
-                            <i className="fas fa-fingerprint"></i>
+                          <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-white bg-red-600 mr-3">
+                            <i className="fab fa-tiktok"></i>
                           </span>
                         </div>
                         <div>
-                          <h4 className="text-blueGray-500">
-                            Carefully crafted components
+                          <h4 className="text-gray-300">
+                            Follow us on TikTok for daily updates
                           </h4>
                         </div>
                       </div>
                     </li>
                     <li className="py-2">
                       <div className="flex items-center">
                         <div>
-                          <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-blueGray-100 mr-3">
-                            <i className="fab fa-html5"></i>
+                          <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-white bg-pink-500 mr-3">
+                            <i className="fab fa-instagram"></i>
                           </span>
                         </div>
                         <div>
-                          <h4 className="text-blueGray-500">
-                            Amazing page examples
+                          <h4 className="text-gray-300">
+                            Join us on Instagram and YouTube
                           </h4>
                         </div>
                       </div>
                     </li>
                     <li className="py-2">
                       <div className="flex items-center">
                         <div>
-                          <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-blueGray-500 bg-blueGray-100 mr-3">
-                            <i className="far fa-paper-plane"></i>
+                          <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-white bg-lightBlue-500 mr-3">
+                            <i className="fab fa-twitter"></i>
                           </span>
                         </div>
                         <div>
-                          <h4 className="text-blueGray-500">
-                            Dynamic components
+                          <h4 className="text-gray-300">
+                            Follow us on X and Facebook
                           </h4>
                         </div>
                       </div>
@@ -266,7 +267,7 @@ export default function Landing() {
             <div className="flex flex-wrap justify-center text-center mb-24">
               <div className="w-full lg:w-6/12 px-4">
                 <h2 className="text-4xl font-semibold">Here are our heroes</h2>
-                <p className="text-lg leading-relaxed m-4 text-blueGray-500">
+                <p className="text-lg leading-relaxed m-4 text-gray-300">
                   According to the National Oceanic and Atmospheric
                   Administration, Ted, Scambos, NSIDClead scentist, puts the
                   potentially record maximum.
@@ -283,7 +284,7 @@ export default function Landing() {
                   />
                   <div className="pt-6 text-center">
                     <h5 className="text-xl font-bold">Ryan Tompson</h5>
-                    <p className="mt-1 text-sm text-blueGray-400 uppercase font-semibold">
+                    <p className="mt-1 text-sm text-gray-400 uppercase font-semibold">
                       Web Developer
                     </p>
                     <div className="mt-6">
@@ -318,7 +319,7 @@ export default function Landing() {
                   />
                   <div className="pt-6 text-center">
                     <h5 className="text-xl font-bold">Romina Hadid</h5>
-                    <p className="mt-1 text-sm text-blueGray-400 uppercase font-semibold">
+                    <p className="mt-1 text-sm text-gray-400 uppercase font-semibold">
                       Marketing Specialist
                     </p>
                     <div className="mt-6">
@@ -347,7 +348,7 @@ export default function Landing() {
                   />
                   <div className="pt-6 text-center">
                     <h5 className="text-xl font-bold">Alexa Smith</h5>
-                    <p className="mt-1 text-sm text-blueGray-400 uppercase font-semibold">
+                    <p className="mt-1 text-sm text-gray-400 uppercase font-semibold">
                       UI/UX Designer
                     </p>
                     <div className="mt-6">
@@ -364,7 +365,7 @@ export default function Landing() {
                         <i className="fab fa-twitter"></i>
                       </button>
                       <button
-                        className="bg-blueGray-700 text-white w-8 h-8 rounded-full outline-none focus:outline-none mr-1 mb-1"
+                        className="bg-gray-700 text-white w-8 h-8 rounded-full outline-none focus:outline-none mr-1 mb-1"
                         type="button"
                       >
                         <i className="fab fa-instagram"></i>
@@ -382,7 +383,7 @@ export default function Landing() {
                   />
                   <div className="pt-6 text-center">
                     <h5 className="text-xl font-bold">Jenna Kardi</h5>
-                    <p className="mt-1 text-sm text-blueGray-400 uppercase font-semibold">
+                    <p className="mt-1 text-sm text-gray-400 uppercase font-semibold">
                       Founder and CEO
                     </p>
                     <div className="mt-6">
@@ -405,7 +406,7 @@ export default function Landing() {
                         <i className="fab fa-twitter"></i>
                       </button>
                       <button
-                        className="bg-blueGray-700 text-white w-8 h-8 rounded-full outline-none focus:outline-none mr-1 mb-1"
+                        className="bg-gray-700 text-white w-8 h-8 rounded-full outline-none focus:outline-none mr-1 mb-1"
                         type="button"
                       >
                         <i className="fab fa-instagram"></i>
@@ -418,7 +419,7 @@ export default function Landing() {
           </div>
         </section>
 
-        <section className="pb-20 relative block bg-blueGray-800">
+        <section className="pb-20 relative block bg-gray-800">
           <div
             className="bottom-auto top-0 left-0 right-0 w-full absolute pointer-events-none overflow-hidden -mt-20 h-20"
             style={{ transform: "translateZ(0)" }}
@@ -433,7 +434,7 @@ export default function Landing() {
               y="0"
             >
               <polygon
-                className="text-blueGray-800 fill-current"
+                className="text-gray-800 fill-current"
                 points="2560 0 2560 100 0 100"
               ></polygon>
             </svg>
@@ -445,7 +446,7 @@ export default function Landing() {
                 <h2 className="text-4xl font-semibold text-white">
                   Build something
                 </h2>
-                <p className="text-lg leading-relaxed mt-4 mb-4 text-blueGray-400">
+                <p className="text-lg leading-relaxed mt-4 mb-4 text-gray-400">
                   Put the potentially record low maximum sea ice extent tihs
                   year down to low ice. According to the National Oceanic and
                   Atmospheric Administration, Ted, Scambos.
@@ -454,102 +455,102 @@ export default function Landing() {
             </div>
             <div className="flex flex-wrap mt-12 justify-center">
               <div className="w-full lg:w-3/12 px-4 text-center">
-                <div className="text-blueGray-800 p-3 w-12 h-12 shadow-lg rounded-full bg-white inline-flex items-center justify-center">
+                <div className="text-gray-800 p-3 w-12 h-12 shadow-lg rounded-full bg-white inline-flex items-center justify-center">
                   <i className="fas fa-medal text-xl"></i>
                 </div>
                 <h6 className="text-xl mt-5 font-semibold text-white">
                   Excelent Services
                 </h6>
-                <p className="mt-2 mb-4 text-blueGray-400">
+                <p className="mt-2 mb-4 text-gray-400">
                   Some quick example text to build on the card title and make up
                   the bulk of the card's content.
                 </p>
               </div>
               <div className="w-full lg:w-3/12 px-4 text-center">
-                <div className="text-blueGray-800 p-3 w-12 h-12 shadow-lg rounded-full bg-white inline-flex items-center justify-center">
+                <div className="text-gray-800 p-3 w-12 h-12 shadow-lg rounded-full bg-white inline-flex items-center justify-center">
                   <i className="fas fa-poll text-xl"></i>
                 </div>
                 <h5 className="text-xl mt-5 font-semibold text-white">
                   Grow your market
                 </h5>
-                <p className="mt-2 mb-4 text-blueGray-400">
+                <p className="mt-2 mb-4 text-gray-400">
                   Some quick example text to build on the card title and make up
                   the bulk of the card's content.
                 </p>
               </div>
               <div className="w-full lg:w-3/12 px-4 text-center">
-                <div className="text-blueGray-800 p-3 w-12 h-12 shadow-lg rounded-full bg-white inline-flex items-center justify-center">
+                <div className="text-gray-800 p-3 w-12 h-12 shadow-lg rounded-full bg-white inline-flex items-center justify-center">
                   <i className="fas fa-lightbulb text-xl"></i>
                 </div>
                 <h5 className="text-xl mt-5 font-semibold text-white">
                   Launch time
                 </h5>
-                <p className="mt-2 mb-4 text-blueGray-400">
+                <p className="mt-2 mb-4 text-gray-400">
                   Some quick example text to build on the card title and make up
                   the bulk of the card's content.
                 </p>
               </div>
             </div>
           </div>
         </section>
-        <section className="relative block py-24 lg:pt-0 bg-blueGray-800">
+        <section className="relative block py-24 lg:pt-0 bg-gray-800">
           <div className="container mx-auto px-4">
             <div className="flex flex-wrap justify-center lg:-mt-64 -mt-48">
               <div className="w-full lg:w-6/12 px-4">
-                <div className="relative flex flex-col min-w-0 break-words w-full mb-6 shadow-lg rounded-lg bg-blueGray-200">
+                <div className="relative flex flex-col min-w-0 break-words w-full mb-6 shadow-lg rounded-lg bg-gray-200">
                   <div className="flex-auto p-5 lg:p-10">
                     <h4 className="text-2xl font-semibold">
                       Want to work with us?
                     </h4>
-                    <p className="leading-relaxed mt-1 mb-4 text-blueGray-500">
+                    <p className="leading-relaxed mt-1 mb-4 text-gray-300">
                       Complete this form and we will get back to you in 24
                       hours.
                     </p>
                     <div className="relative w-full mb-3 mt-8">
                       <label
-                        className="block uppercase text-blueGray-600 text-xs font-bold mb-2"
+                        className="block uppercase text-gray-300 text-xs font-bold mb-2"
                         htmlFor="full-name"
                       >
                         Full Name
                       </label>
                       <input
                         type="text"
-                        className="border-0 px-3 py-3 placeholder-blueGray-300 text-blueGray-600 bg-white rounded text-sm shadow focus:outline-none focus:ring w-full ease-linear transition-all duration-150"
+                        className="border-0 px-3 py-3 placeholder-gray-300 text-gray-300 bg-white rounded text-sm shadow focus:outline-none focus:ring w-full ease-linear transition-all duration-150"
                         placeholder="Full Name"
                       />
                     </div>
 
                     <div className="relative w-full mb-3">
                       <label
-                        className="block uppercase text-blueGray-600 text-xs font-bold mb-2"
+                        className="block uppercase text-gray-300 text-xs font-bold mb-2"
                         htmlFor="email"
                       >
                         Email
                       </label>
                       <input
                         type="email"
-                        className="border-0 px-3 py-3 placeholder-blueGray-300 text-blueGray-600 bg-white rounded text-sm shadow focus:outline-none focus:ring w-full ease-linear transition-all duration-150"
+                        className="border-0 px-3 py-3 placeholder-gray-300 text-gray-300 bg-white rounded text-sm shadow focus:outline-none focus:ring w-full ease-linear transition-all duration-150"
                         placeholder="Email"
                       />
                     </div>
 
                     <div className="relative w-full mb-3">
                       <label
-                        className="block uppercase text-blueGray-600 text-xs font-bold mb-2"
+                        className="block uppercase text-gray-300 text-xs font-bold mb-2"
                         htmlFor="message"
                       >
                         Message
                       </label>
                       <textarea
                         rows="4"
                         cols="80"
-                        className="border-0 px-3 py-3 placeholder-blueGray-300 text-blueGray-600 bg-white rounded text-sm shadow focus:outline-none focus:ring w-full"
+                        className="border-0 px-3 py-3 placeholder-gray-300 text-gray-300 bg-white rounded text-sm shadow focus:outline-none focus:ring w-full"
                         placeholder="Type a message..."
                       />
                     </div>
                     <div className="text-center mt-6">
                       <button
-                        className="bg-blueGray-800 text-white active:bg-blueGray-600 text-sm font-bold uppercase px-6 py-3 rounded shadow hover:shadow-lg outline-none focus:outline-none mr-1 mb-1 ease-linear transition-all duration-150"
+                        className="bg-gray-800 text-white active:bg-gray-600 text-sm font-bold uppercase px-6 py-3 rounded shadow hover:shadow-lg outline-none focus:outline-none mr-1 mb-1 ease-linear transition-all duration-150"
                         type="button"
                       >
                         Send Message
---FILE---
@@ -3,3 +3,7 @@
 @tailwind components;
 
 @tailwind utilities;
+
+body {
+  @apply bg-black text-white;
+}
---FILE---
@@ -3,7 +3,7 @@ import React from "react";
 export default function Footer() {
   return (
     <>
-      <footer className="relative bg-gray-200 pt-8 pb-6">
+      <footer className="relative bg-black pt-8 pb-6">
         <div
           className="bottom-auto top-0 left-0 right-0 w-full absolute pointer-events-none overflow-hidden -mt-20 h-20"
           style={{ transform: "translateZ(0)" }}
@@ -66,7 +66,7 @@ export default function Footer() {
                   <ul className="list-unstyled">
                     <li>
                       <a
-                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
                         href="https://japox.jp/"
                         target="_blank"
                         rel="noopener noreferrer"
@@ -76,7 +76,7 @@ export default function Footer() {
                     </li>
                     <li>
                       <a
-                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
                         href="https://www.japox.com/"
                         target="_blank"
                         rel="noopener noreferrer"
@@ -86,15 +86,15 @@ export default function Footer() {
                     </li>
                     <li>
                       <a
-                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
                         href="https://www.japox.com/"
                       >
                         Github
                       </a>
                     </li>
                     <li>
                       <a
-                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
                         href="https://japox.jp/"
                       >
                         Free Products
@@ -109,31 +109,31 @@ export default function Footer() {
                   <ul className="list-unstyled">
                     <li>
                       <a
-                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
                         href="https://japox.jp/"
                       >
                         MIT License
                       </a>
                     </li>
                     <li>
                       <a
-                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
                         href="https://japox.jp/"
                       >
                         Terms & Conditions
                       </a>
                     </li>
                     <li>
                       <a
-                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
                         href="https://japox.jp/"
                       >
                         Privacy Policy
                       </a>
                     </li>
                     <li>
                       <a
-                        className="text-gray-300 hover:text-gray-800 font-semibold block pb-2 text-sm"
+                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
                         href="https://japox.jp/"
                       >
                         Contact Us
@@ -151,7 +151,7 @@ export default function Footer() {
                 Copyright © {new Date().getFullYear()} JAPOX by{" "}
                 <a
                   href="https://japox.jp/"
-                  className="text-gray-400 hover:text-gray-800"
+                  className="text-gray-400 hover:text-white"
                   target="_blank"
                   rel="noopener noreferrer"
                 >
---FILE---
@@ -64,7 +64,7 @@ export default function Index() {
             y="0"
           >
             <polygon
-              className="text-gray-800 fill-current"
+              className="text-gray-300 fill-current"
               points="2560 0 2560 100 0 100"
             ></polygon>
           </svg>
@@ -87,7 +87,7 @@ export default function Index() {
                   >
                     <polygon
                       points="-30,95 583,95 583,65"
-                      className="text-gray-800 fill-current"
+                      className="text-gray-300 fill-current"
                     ></polygon>
                   </svg>
                   <h4 className="text-xl font-bold text-white">
@@ -187,7 +187,7 @@ export default function Index() {
               <a
                 href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/alerts/notus?ref=nnjs-index"
                 target="_blank"
-                className="font-bold text-gray-700 hover:text-gray-200 ease-linear transition-all duration-150"
+                className="font-bold text-gray-300 hover:text-white ease-linear transition-all duration-150"
               >
                 View All{" "}
                 <i className="fa fa-angle-double-right ml-1 leading-relaxed"></i>
@@ -375,7 +375,7 @@ export default function Index() {
               <a
                 href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/alerts/notus?ref=nnjs-index"
                 target="_blank"
-                className="font-bold text-gray-700 hover:text-gray-200 ease-linear transition-all duration-150"
+                className="font-bold text-gray-300 hover:text-white ease-linear transition-all duration-150"
               >
                 View all{" "}
                 <i className="fa fa-angle-double-right ml-1 leading-relaxed"></i>
@@ -564,13 +564,13 @@ export default function Index() {
             </div>
 
             <div className="w-full md:w-4/12 px-4 mr-auto ml-auto mt-32 relative">
-              <i className="fab fa-github text-gray-700 absolute text-55 -top-150-px -right-100 left-auto opacity-80"></i>
+              <i className="fab fa-github text-gray-600 absolute text-55 -top-150-px -right-100 left-auto opacity-80"></i>
             </div>
           </div>
         </div>
       </section>
 
-      <section className="pb-16 bg-gray-200 relative pt-32">
+      <section className="pb-16 bg-black relative pt-32">
         <div
           className="-mt-20 top-0 bottom-auto left-0 right-0 w-full absolute h-20"
           style={{ transform: "translateZ(0)" }}
---FILE---
@@ -62,7 +62,7 @@ export default function Landing() {
           </div>
         </div>
 
-        <section className="pb-20 bg-gray-200 -mt-24">
+        <section className="pb-20 bg-black -mt-24">
           <div className="container mx-auto px-4">
             <div className="flex flex-wrap">
               <div className="lg:pt-12 pt-6 w-full md:w-4/12 px-4 text-center">
@@ -131,7 +131,7 @@ export default function Landing() {
                   JavaScript.
                 </p>
                 <Link href="/" legacyBehavior>
-                  <a href="#pablo" className="font-bold text-gray-700 mt-8">
+                  <a href="#pablo" className="font-bold text-gray-300 mt-8">
                     Check Notus NextJS!
                   </a>
                 </Link>
@@ -153,7 +153,7 @@ export default function Landing() {
                     >
                       <polygon
                         points="-30,95 583,95 583,65"
-                        className="text-gray-700 fill-current"
+                        className="text-gray-300 fill-current"
                       ></polygon>
                     </svg>
                     <h4 className="text-xl font-bold text-white">
@@ -434,7 +434,7 @@ export default function Landing() {
               y="0"
             >
               <polygon
-                className="text-gray-800 fill-current"
+                className="text-gray-300 fill-current"
                 points="2560 0 2560 100 0 100"
               ></polygon>
             </svg>
---FILE---
@@ -6,4 +6,6 @@
 
 body {
   @apply bg-black text-white;
+  background: radial-gradient(circle at center, #111 0%, #000 100%);
+  background-attachment: fixed;
 }
---FILE---
@@ -9,11 +9,11 @@ export default function Index() {
   return (
     <>
       <IndexNavbar fixed />
-      <section className="header relative pt-16 items-center flex h-screen max-h-860-px">
+      <section className="header hero-bg relative pt-16 items-center flex h-screen max-h-860-px overflow-hidden">
         <div className="container mx-auto items-center flex flex-wrap">
           <div className="w-full md:w-8/12 lg:w-6/12 xl:w-6/12 px-4">
             <div className="pt-32 sm:pt-0">
-              <h2 className="font-semibold text-4xl text-red-600">
+              <h2 className="hero-title font-semibold text-4xl">
                 JAPOX - Premium Japanese Performance
               </h2>
               <p className="mt-4 text-lg leading-relaxed text-gray-200">
@@ -32,7 +32,7 @@ export default function Index() {
                 </a>
                 <a
                   href="https://www.japox.com/"
-                  className="github-star ml-1 text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-gray-700 active:bg-gray-600 uppercase text-sm shadow hover:shadow-lg"
+                  className="github-star ml-1 text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-gray-700 hover:bg-gray-600 active:bg-gray-500 uppercase text-sm shadow hover:shadow-lg"
                   target="_blank"
                   rel="noopener noreferrer"
                 >
@@ -167,7 +167,7 @@ export default function Index() {
               <h3 className="text-3xl mb-2 font-semibold leading-normal">
                 Join our Community
               </h3>
-              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-300">
+              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-200">
                 Stay connected with JAPOX across social media for the latest cars and company news.
               </p>
               <div className="block pb-6">
@@ -187,7 +187,7 @@ export default function Index() {
               <a
                 href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/alerts/notus?ref=nnjs-index"
                 target="_blank"
-                className="font-bold text-gray-300 hover:text-white ease-linear transition-all duration-150"
+                className="font-bold text-gray-200 hover:text-white ease-linear transition-all duration-150"
               >
                 View All{" "}
                 <i className="fa fa-angle-double-right ml-1 leading-relaxed"></i>
@@ -337,12 +337,12 @@ export default function Index() {
               <h3 className="text-3xl mb-2 font-semibold leading-normal">
                 Javascript Components
               </h3>
-              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-300">
+              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-200">
                 In order to create a great User Experience some components
                 require JavaScript. In this way you can manipulate the elements
                 on the page and give more options to your users.
               </p>
-              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-300">
+              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-200">
                 We created a set of Components that are dynamic and come to help
                 you.
               </p>
@@ -375,7 +375,7 @@ export default function Index() {
               <a
                 href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/alerts/notus?ref=nnjs-index"
                 target="_blank"
-                className="font-bold text-gray-300 hover:text-white ease-linear transition-all duration-150"
+                className="font-bold text-gray-200 hover:text-white ease-linear transition-all duration-150"
               >
                 View all{" "}
                 <i className="fa fa-angle-double-right ml-1 leading-relaxed"></i>
@@ -472,7 +472,7 @@ export default function Index() {
         </div>
       </section>
 
-      <section className="block relative z-1 bg-gray-600">
+      <section className="block relative z-1 bg-gray-800">
         <div className="container mx-auto">
           <div className="justify-center flex flex-wrap">
             <div className="w-full lg:w-12/12 px-4  -mt-24">
@@ -527,7 +527,7 @@ export default function Index() {
         </div>
       </section>
 
-      <section className="py-20 bg-gray-600 overflow-hidden">
+      <section className="py-20 bg-gray-800 overflow-hidden">
         <div className="container mx-auto pb-64">
           <div className="flex flex-wrap justify-center">
             <div className="w-full md:w-5/12 px-12 md:px-4 ml-auto mr-auto md:mt-64">
@@ -537,11 +537,11 @@ export default function Index() {
               <h3 className="text-3xl mb-2 font-semibold leading-normal text-white">
                 Open Source
               </h3>
-              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-400">
+              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-200">
                 Since{" "}
                 <a
                   href="https://tailwindcss.com/?ref=creative"
-                  className="text-gray-300"
+                  className="text-gray-200"
                   target="_blank"
                 >
                   Tailwind CSS
@@ -550,14 +550,14 @@ export default function Index() {
                 too. You can give this version a try to feel the design and also
                 test the quality of the code!
               </p>
-              <p className="text-lg font-light leading-relaxed mt-0 mb-4 text-gray-400">
+              <p className="text-lg font-light leading-relaxed mt-0 mb-4 text-gray-200">
                 Get it free on Github and please help us spread the news with a
                 Star!
               </p>
               <a
                 href="https://github.com/creativetimofficial/notus-nextjs?ref=nnjs-index"
                 target="_blank"
-                className="github-star mt-4 inline-block text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-gray-700 active:bg-gray-600 uppercase text-sm shadow hover:shadow-lg"
+                className="github-star mt-4 inline-block text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-gray-700 hover:bg-gray-600 active:bg-gray-500 uppercase text-sm shadow hover:shadow-lg"
               >
                 Github Star
               </a>
@@ -618,7 +618,7 @@ export default function Index() {
                 <a
                   href="https://github.com/creativetimofficial/notus-nextjs?ref=nnjs-index"
                   target="_blank"
-                  className="github-star sm:ml-1 text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-gray-700 active:bg-gray-600 uppercase text-sm shadow hover:shadow-lg"
+                  className="github-star sm:ml-1 text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-gray-700 hover:bg-gray-600 active:bg-gray-500 uppercase text-sm shadow hover:shadow-lg"
                 >
                   <i className="fab fa-github text-lg mr-1"></i>
                   <span>Help With a Star</span>
---FILE---
@@ -9,3 +9,14 @@ body {
   background: radial-gradient(circle at center, #111 0%, #000 100%);
   background-attachment: fixed;
 }
+.hero-bg {
+  background: linear-gradient(135deg, #000000 0%, #1a1a1a 25%, #2a2a2a 50%, #1a1a1a 75%, #000000 100%);
+}
+.hero-title {
+  text-shadow: 0 0 10px rgba(225,45,57,0.6);
+  animation: hero-glow 3s ease-in-out infinite alternate;
+}
+@keyframes hero-glow {
+  from { text-shadow: 0 0 10px rgba(225,45,57,0.6); }
+  to { text-shadow: 0 0 20px rgba(225,45,57,1); }
+}
---FILE---
@@ -49,582 +49,80 @@ export default function Index() {
         />
       </section>
 
-      <section className="mt-48 md:mt-40 pb-40 relative bg-gray-900">
-        <div
-          className="-mt-20 top-0 bottom-auto left-0 right-0 w-full absolute h-20"
-          style={{ transform: "translateZ(0)" }}
-        >
-          <svg
-            className="absolute bottom-0 overflow-hidden"
-            xmlns="http://www.w3.org/2000/svg"
-            preserveAspectRatio="none"
-            version="1.1"
-            viewBox="0 0 2560 100"
-            x="0"
-            y="0"
-          >
-            <polygon
-              className="text-gray-300 fill-current"
-              points="2560 0 2560 100 0 100"
-            ></polygon>
-          </svg>
-        </div>
-        <div className="container mx-auto">
-          <div className="flex flex-wrap items-center">
-            <div className="w-10/12 md:w-6/12 lg:w-4/12 px-12 md:px-4 mr-auto ml-auto -mt-32">
-              <div className="relative flex flex-col min-w-0 break-words bg-white w-full mb-6 shadow-lg rounded-lg bg-gray-800">
-                <img
-                  alt="..."
-                  src="https://images.unsplash.com/photo-1498050108023-c5249f4df085?ixlib=rb-1.2.1&ixid=eyJhcHBfaWQiOjEyMDd9&auto=format&fit=crop&w=700&q=80"
-                  className="w-full align-middle rounded-t-lg"
-                />
-                <blockquote className="relative p-8 mb-4">
-                  <svg
-                    preserveAspectRatio="none"
-                    xmlns="http://www.w3.org/2000/svg"
-                    viewBox="0 0 583 95"
-                    className="absolute left-0 w-full block h-95-px -top-94-px"
-                  >
-                    <polygon
-                      points="-30,95 583,95 583,65"
-                      className="text-gray-300 fill-current"
-                    ></polygon>
-                  </svg>
-                  <h4 className="text-xl font-bold text-white">
-                    Great for your awesome project
-                  </h4>
-                  <p className="text-md font-light mt-2 text-white">
-                    Putting together a page has never been easier than matching
-                    together pre-made components. From landing pages
-                    presentation to login areas, you can easily customise and
-                    built your pages.
-                  </p>
-                </blockquote>
-              </div>
-            </div>
-
-            <div className="w-full md:w-6/12 px-4">
-              <div className="flex flex-wrap">
-                <div className="w-full md:w-6/12 px-4">
-                  <div className="relative flex flex-col mt-4">
-                    <div className="px-4 py-5 flex-auto">
-                      <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-12 h-12 mb-5 shadow-lg rounded-full bg-white">
-                        <i className="fab fa-tiktok"></i>
-                      </div>
-                      <h6 className="text-xl mb-1 font-semibold">TikTok</h6>
-                      <p className="mb-4 text-gray-200">
-                        Follow our TikTok for vehicle showcases and promotions.
-                      </p>
-                    </div>
-                  </div>
-                  <div className="relative flex flex-col min-w-0">
-                    <div className="px-4 py-5 flex-auto">
-                      <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-12 h-12 mb-5 shadow-lg rounded-full bg-white">
-                        <i className="fab fa-instagram"></i>
-                      </div>
-                      <h6 className="text-xl mb-1 font-semibold">Instagram</h6>
-                      <p className="mb-4 text-gray-200">
-                        See behind-the-scenes photos and updates on Instagram.
-                      </p>
-                    </div>
-                  </div>
-                </div>
-                <div className="w-full md:w-6/12 px-4">
-                  <div className="relative flex flex-col min-w-0 mt-4">
-                    <div className="px-4 py-5 flex-auto">
-                      <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-12 h-12 mb-5 shadow-lg rounded-full bg-white">
-                        <i className="fab fa-youtube"></i>
-                      </div>
-                      <h6 className="text-xl mb-1 font-semibold">YouTube</h6>
-                      <p className="mb-4 text-gray-200">
-                        Watch in-depth vehicle reviews on our YouTube channel.
-                      </p>
-                    </div>
-                  </div>
-                  <div className="relative flex flex-col min-w-0">
-                    <div className="px-4 py-5 flex-auto">
-                      <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-12 h-12 mb-5 shadow-lg rounded-full bg-white">
-                        <i className="fab fa-twitter"></i>
-                      </div>
-                      <h6 className="text-xl mb-1 font-semibold">X</h6>
-                      <p className="mb-4 text-gray-200">
-                        Follow our latest news and updates on X (Twitter).
-                      </p>
-                    </div>
-                  </div>
-                </div>
-              </div>
-            </div>
-          </div>
-        </div>
-
-        <div className="container mx-auto overflow-hidden pb-20">
-          <div className="flex flex-wrap items-center">
-            <div className="w-full md:w-4/12 px-12 md:px-4 ml-auto mr-auto mt-48">
-              <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
-                <i className="fab fa-tiktok text-xl"></i>
-              </div>
-              <h3 className="text-3xl mb-2 font-semibold leading-normal">
-                Join our Community
-              </h3>
-              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-200">
-                Stay connected with JAPOX across social media for the latest cars and company news.
-              </p>
-              <div className="block pb-6">
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  TikTok
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Instagram
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  YouTube
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  X
-                </span>
+      <section className="py-20 bg-black">
+        <div className="container mx-auto px-4">
+          <div className="company-info mx-auto">
+            <h2 className="company-title">Premium Japanese Used Car Export</h2>
+            <p className="company-description">
+              JAPOX Corporation (ジャポックス株式会社) revolutionizes the global automobile trade through cutting-edge e-commerce and uncompromising quality.
+            </p>
+            <div className="stats-row">
+              <div className="stat-box">
+                <span className="stat-number">1.2M+</span>
+                <span className="stat-label">Annual Market Units</span>
               </div>
-              <a
-                href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/alerts/notus?ref=nnjs-index"
-                target="_blank"
-                className="font-bold text-gray-200 hover:text-white ease-linear transition-all duration-150"
-              >
-                View All{" "}
-                <i className="fa fa-angle-double-right ml-1 leading-relaxed"></i>
-              </a>
-            </div>
-
-            <div className="w-full md:w-5/12 px-4 mr-auto ml-auto mt-32">
-              <div className="relative flex flex-col min-w-0 w-full mb-6 mt-48 md:mt-0">
-                <img
-                  alt="..."
-                  src="/img/component-btn.png"
-                  className="w-full align-middle rounded absolute shadow-lg max-w-100-px left-145-px -top-29-px z-3"
-                />
-                <img
-                  alt="..."
-                  src="/img/component-profile-card.png"
-                  className="w-full align-middle rounded-lg absolute shadow-lg max-w-210-px left-260-px -top-160-px"
-                />
-                <img
-                  alt="..."
-                  src="/img/component-info-card.png"
-                  className="w-full align-middle rounded-lg absolute shadow-lg max-w-180-px left-40-px -top-225-px z-2"
-                />
-                <img
-                  alt="..."
-                  src="/img/component-info-2.png"
-                  className="w-full align-middle rounded-lg absolute shadow-2xl max-w-200-px -left-50-px top-25-px"
-                />
-                <img
-                  alt="..."
-                  src="/img/component-menu.png"
-                  className="w-full align-middle rounded absolute shadow-lg max-w-580-px -left-20-px top-210-px"
-                />
-                <img
-                  alt="..."
-                  src="/img/component-btn-pink.png"
-                  className="w-full align-middle rounded absolute shadow-xl max-w-120-px left-195-px top-95-px"
-                />
+              <div className="stat-box">
+                <span className="stat-number">4</span>
+                <span className="stat-label">Continents Served</span>
               </div>
-            </div>
-          </div>
-
-          <div className="flex flex-wrap items-center pt-32">
-            <div className="w-full md:w-6/12 px-4 mr-auto ml-auto mt-32">
-              <div className="justify-center flex flex-wrap relative">
-                <div className="my-4 w-full lg:w-6/12 px-4">
-                  <a
-                    href="https://www.creative-tim.com/learning-lab/tailwind/svelte/alerts/notus?ref=vtw-index"
-                    target="_blank"
-                  >
-                    <div className="bg-red-600 shadow-lg rounded-lg text-center p-8">
-                      <img
-                        alt="..."
-                        className="shadow-md rounded-full max-w-full w-16 mx-auto p-2 bg-white"
-                        src="https://raw.githubusercontent.com/creativetimofficial/public-assets/master/logos/svelte.jpg"
-                      />
-                      <p className="text-lg text-white mt-4 font-semibold">
-                        Svelte
-                      </p>
-                    </div>
-                  </a>
-                  <a
-                    href="https://www.creative-tim.com/learning-lab/tailwind/react/alerts/notus?ref=vtw-index"
-                    target="_blank"
-                  >
-                    <div className="bg-lightBlue-500 shadow-lg rounded-lg text-center p-8 mt-8">
-                      <img
-                        alt="..."
-                        className="shadow-md rounded-full max-w-full w-16 mx-auto p-2 bg-white"
-                        src="https://raw.githubusercontent.com/creativetimofficial/public-assets/master/logos/react.jpg"
-                      />
-                      <p className="text-lg text-white mt-4 font-semibold">
-                        ReactJS
-                      </p>
-                    </div>
-                  </a>
-                  <a
-                    href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/alerts/notus?ref=vtw-index"
-                    target="_blank"
-                  >
-                    <div className="bg-gray-700 shadow-lg rounded-lg text-center p-8 mt-8">
-                      <img
-                        alt="..."
-                        className="shadow-md rounded-full max-w-full w-16 mx-auto p-2 bg-white"
-                        src="https://raw.githubusercontent.com/creativetimofficial/public-assets/master/logos/nextjs.jpg"
-                      />
-                      <p className="text-lg text-white mt-4 font-semibold">
-                        NextJS
-                      </p>
-                    </div>
-                  </a>
-                </div>
-                <div className="my-4 w-full lg:w-6/12 px-4 lg:mt-16">
-                  <a
-                    href="https://www.creative-tim.com/learning-lab/tailwind/js/alerts/notus?ref=vtw-index"
-                    target="_blank"
-                  >
-                    <div className="bg-yellow-500 shadow-lg rounded-lg text-center p-8">
-                      <img
-                        alt="..."
-                        className="shadow-md rounded-full max-w-full w-16 mx-auto p-2 bg-white"
-                        src="https://raw.githubusercontent.com/creativetimofficial/public-assets/master/logos/js.png"
-                      />
-                      <p className="text-lg text-white mt-4 font-semibold">
-                        JavaScript
-                      </p>
-                    </div>
-                  </a>
-                  <a
-                    href="https://www.creative-tim.com/learning-lab/tailwind/angular/alerts/notus?ref=vtw-index"
-                    target="_blank"
-                  >
-                    <div className="bg-red-700 shadow-lg rounded-lg text-center p-8 mt-8">
-                      <img
-                        alt="..."
-                        className="shadow-md rounded-full max-w-full w-16 mx-auto p-2 bg-white"
-                        src="https://raw.githubusercontent.com/creativetimofficial/public-assets/master/logos/angular.jpg"
-                      />
-                      <p className="text-lg text-white mt-4 font-semibold">
-                        Angular
-                      </p>
-                    </div>
-                  </a>
-                  <a
-                    href="https://www.creative-tim.com/learning-lab/tailwind/vue/alerts/notus?ref=vtw-index"
-                    target="_blank"
-                  >
-                    <div className="bg-emerald-500 shadow-lg rounded-lg text-center p-8 mt-8">
-                      <img
-                        alt="..."
-                        className="shadow-md rounded-full max-w-full w-16 mx-auto p-2 bg-white"
-                        src="https://raw.githubusercontent.com/creativetimofficial/public-assets/master/logos/vue.jpg"
-                      />
-                      <p className="text-lg text-white mt-4 font-semibold">
-                        Vue.js
-                      </p>
-                    </div>
-                  </a>
-                </div>
+              <div className="stat-box">
+                <span className="stat-number">2021</span>
+                <span className="stat-label">Tokyo Gov Approved</span>
               </div>
             </div>
-
-            <div className="w-full md:w-4/12 px-12 md:px-4 ml-auto mr-auto mt-48">
-              <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
-                <i className="fas fa-drafting-compass text-xl"></i>
+            <div className="detailed-info">
+              <div className="info-section">
+                <h3>🏢 Company Heritage</h3>
+                <p>
+                  Founded to export vehicles beyond the reach of major trading companies, JAPOX now operates Japan's largest used car buying franchise.
+                </p>
               </div>
-              <h3 className="text-3xl mb-2 font-semibold leading-normal">
-                Javascript Components
-              </h3>
-              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-200">
-                In order to create a great User Experience some components
-                require JavaScript. In this way you can manipulate the elements
-                on the page and give more options to your users.
-              </p>
-              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-200">
-                We created a set of Components that are dynamic and come to help
-                you.
-              </p>
-              <div className="block pb-6">
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Alerts
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Dropdowns
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Menus
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Modals
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Navbars
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Popovers
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Tabs
-                </span>
-                <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-white uppercase last:mr-0 mr-2 mt-2">
-                  Tooltips
-                </span>
+              <div className="info-section">
+                <h3>🌍 Global Reach & Markets</h3>
+                <p>
+                  Delivering premium Japanese vehicles across Africa, Asia, South America and Central Asia, with a focus on sustainable transportation.
+                </p>
               </div>
-              <a
-                href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/alerts/notus?ref=nnjs-index"
-                target="_blank"
-                className="font-bold text-gray-200 hover:text-white ease-linear transition-all duration-150"
-              >
-                View all{" "}
-                <i className="fa fa-angle-double-right ml-1 leading-relaxed"></i>
-              </a>
-            </div>
-          </div>
-        </div>
-
-        <div className="container mx-auto px-4 pb-32 pt-48">
-          <div className="items-center flex flex-wrap">
-            <div className="w-full md:w-5/12 ml-auto px-12 md:px-4">
-              <div className="md:pr-12">
-                <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
-                  <i className="fas fa-file-alt text-xl"></i>
-                </div>
-                <h3 className="text-3xl font-semibold">
-                  Complex Documentation
-                </h3>
-                <p className="mt-4 text-lg leading-relaxed text-gray-200">
-                  This extension comes a lot of fully coded examples that help
-                  you get started faster. You can adjust the colors and also the
-                  programming language. You can change the text and images and
-                  you're good to go.
+              <div className="info-section">
+                <h3>⚙️ Technology Innovation</h3>
+                <p>
+                  Our proprietary platform connects overseas buyers directly with Japanese dealers for real-time auctions and full export support.
                 </p>
-                <ul className="list-none mt-6">
-                  <li className="py-2">
-                    <div className="flex items-center">
-                      <div>
-                        <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-gray-50 mr-3">
-                          <i className="fas fa-fingerprint"></i>
-                        </span>
-                      </div>
-                      <div>
-                        <h4 className="text-gray-200">
-                          Built by Developers for Developers
-                        </h4>
-                      </div>
-                    </div>
-                  </li>
-                  <li className="py-2">
-                    <div className="flex items-center">
-                      <div>
-                        <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-gray-50 mr-3">
-                          <i className="fab fa-html5"></i>
-                        </span>
-                      </div>
-                      <div>
-                        <h4 className="text-gray-200">
-                          Carefully crafted code for Components
-                        </h4>
-                      </div>
-                    </div>
-                  </li>
-                  <li className="py-2">
-                    <div className="flex items-center">
-                      <div>
-                        <span className="text-xs font-semibold inline-block py-1 px-2 uppercase rounded-full text-gray-200 bg-gray-50 mr-3">
-                          <i className="far fa-paper-plane"></i>
-                        </span>
-                      </div>
-                      <div>
-                        <h4 className="text-gray-200">
-                          Dynamic Javascript Components
-                        </h4>
-                      </div>
-                    </div>
-                  </li>
-                </ul>
               </div>
             </div>
-
-            <div className="w-full md:w-6/12 mr-auto px-4 pt-24 md:pt-0">
-              <img
-                alt="..."
-                className="max-w-full rounded-lg shadow-xl"
-                style={{
-                  transform:
-                    "scale(1) perspective(1040px) rotateY(-11deg) rotateX(2deg) rotate(2deg)",
-                }}
-                src="/img/documentation.png"
-              />
-            </div>
-          </div>
-        </div>
-
-        <div className="justify-center text-center flex flex-wrap mt-24">
-          <div className="w-full md:w-6/12 px-12 md:px-4">
-            <h2 className="font-semibold text-4xl">Explore JAPOX</h2>
-            <p className="text-lg leading-relaxed mt-4 mb-4 text-gray-200">
-              Discover how JAPOX is revolutionizing Japanese used car exports
-              through technology and unmatched quality.
-            </p>
-          </div>
-        </div>
-      </section>
-
-      <section className="block relative z-1 bg-gray-800">
-        <div className="container mx-auto">
-          <div className="justify-center flex flex-wrap">
-            <div className="w-full lg:w-12/12 px-4  -mt-24">
-              <div className="flex flex-wrap">
-                <div className="w-full lg:w-4/12 px-4">
-                  <h5 className="text-xl font-semibold pb-4 text-center">
-                    Login Page
-                  </h5>
-                  <Link href="/auth/login">
-                    <div className="hover:-mt-4 relative flex flex-col min-w-0 break-words bg-white w-full mb-6 shadow-lg rounded-lg ease-linear transition-all duration-150">
-                      <img
-                        alt="..."
-                        className="align-middle border-none max-w-full h-auto rounded-lg"
-                        src="/img/login.jpg"
-                      />
-                    </div>
-                  </Link>
-                </div>
-
-                <div className="w-full lg:w-4/12 px-4">
-                  <h5 className="text-xl font-semibold pb-4 text-center">
-                    Profile Page
-                  </h5>
-                  <Link href="/profile">
-                    <div className="hover:-mt-4 relative flex flex-col min-w-0 break-words bg-white w-full mb-6 shadow-lg rounded-lg ease-linear transition-all duration-150">
-                      <img
-                        alt="..."
-                        className="align-middle border-none max-w-full h-auto rounded-lg"
-                        src="/img/profile.jpg"
-                      />
-                    </div>
-                  </Link>
-                </div>
-
-                <div className="w-full lg:w-4/12 px-4">
-                  <h5 className="text-xl font-semibold pb-4 text-center">
-                    Landing Page
-                  </h5>
-                  <Link href="/landing">
-                    <div className="hover:-mt-4 relative flex flex-col min-w-0 break-words bg-white w-full mb-6 shadow-lg rounded-lg ease-linear transition-all duration-150">
-                      <img
-                        alt="..."
-                        className="align-middle border-none max-w-full h-auto rounded-lg"
-                        src="/img/landing.jpg"
-                      />
-                    </div>
-                  </Link>
-                </div>
+            <div className="features-grid">
+              <div className="feature-item">
+                <span className="feature-icon">🚗</span>
+                <div className="feature-title">Premium Inventory</div>
+                <div className="feature-text">Curated selection from Japan's top dealers</div>
               </div>
-            </div>
-          </div>
-        </div>
-      </section>
-
-      <section className="py-20 bg-gray-800 overflow-hidden">
-        <div className="container mx-auto pb-64">
-          <div className="flex flex-wrap justify-center">
-            <div className="w-full md:w-5/12 px-12 md:px-4 ml-auto mr-auto md:mt-64">
-              <div className="text-gray-200 p-3 text-center inline-flex items-center justify-center w-16 h-16 mb-6 shadow-lg rounded-full bg-white">
-                <i className="fas fa-code-branch text-xl"></i>
+              <div className="feature-item">
+                <span className="feature-icon">🔧</span>
+                <div className="feature-title">Expert Inspection</div>
+                <div className="feature-text">Licensed engineers ensure every vehicle meets our standards</div>
               </div>
-              <h3 className="text-3xl mb-2 font-semibold leading-normal text-white">
-                Open Source
-              </h3>
-              <p className="text-lg font-light leading-relaxed mt-4 mb-4 text-gray-200">
-                Since{" "}
-                <a
-                  href="https://tailwindcss.com/?ref=creative"
-                  className="text-gray-200"
-                  target="_blank"
-                >
-                  Tailwind CSS
-                </a>{" "}
-                is an open source project we wanted to continue this movement
-                too. You can give this version a try to feel the design and also
-                test the quality of the code!
-              </p>
-              <p className="text-lg font-light leading-relaxed mt-0 mb-4 text-gray-200">
-                Get it free on Github and please help us spread the news with a
-                Star!
-              </p>
-              <a
-                href="https://github.com/creativetimofficial/notus-nextjs?ref=nnjs-index"
-                target="_blank"
-                className="github-star mt-4 inline-block text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-gray-700 hover:bg-gray-600 active:bg-gray-500 uppercase text-sm shadow hover:shadow-lg"
-              >
-                Github Star
-              </a>
-            </div>
-
-            <div className="w-full md:w-4/12 px-4 mr-auto ml-auto mt-32 relative">
-              <i className="fab fa-github text-gray-600 absolute text-55 -top-150-px -right-100 left-auto opacity-80"></i>
-            </div>
-          </div>
-        </div>
-      </section>
-
-      <section className="pb-16 bg-black relative pt-32">
-        <div
-          className="-mt-20 top-0 bottom-auto left-0 right-0 w-full absolute h-20"
-          style={{ transform: "translateZ(0)" }}
-        >
-          <svg
-            className="absolute bottom-0 overflow-hidden"
-            xmlns="http://www.w3.org/2000/svg"
-            preserveAspectRatio="none"
-            version="1.1"
-            viewBox="0 0 2560 100"
-            x="0"
-            y="0"
-          >
-            <polygon
-              className="text-gray-200 fill-current"
-              points="2560 0 2560 100 0 100"
-            ></polygon>
-          </svg>
-        </div>
-
-        <div className="container mx-auto">
-          <div className="flex flex-wrap justify-center bg-white shadow-xl rounded-lg -mt-64 py-16 px-12 relative z-10">
-            <div className="w-full text-center lg:w-8/12">
-              <p className="text-4xl text-center">
-                <span role="img" aria-label="love">
-                  😍
-                </span>
-              </p>
-              <h3 className="font-semibold text-3xl">
-                Do you love this Starter Kit?
-              </h3>
-              <p className="text-gray-200 text-lg leading-relaxed mt-4 mb-4">
-                Cause if you do, it can be yours now. Hit the buttons below to
-                navigate to get the Free version for your next project. Build a
-                new web app or give an old project a new look!
-              </p>
-              <div className="sm:block flex flex-col mt-10">
-                <a
-                  href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/overview/notus?ref=nnjs-index"
-                  target="_blank"
-                  className="get-started text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-2 bg-gray-400 active:bg-gray-500 uppercase text-sm shadow hover:shadow-lg ease-linear transition-all duration-150"
-                >
-                  Get started
-                </a>
-                <a
-                  href="https://github.com/creativetimofficial/notus-nextjs?ref=nnjs-index"
-                  target="_blank"
-                  className="github-star sm:ml-1 text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-gray-700 hover:bg-gray-600 active:bg-gray-500 uppercase text-sm shadow hover:shadow-lg"
-                >
-                  <i className="fab fa-github text-lg mr-1"></i>
-                  <span>Help With a Star</span>
-                </a>
+              <div className="feature-item">
+                <span className="feature-icon">🌐</span>
+                <div className="feature-title">Digital Innovation</div>
+                <div className="feature-text">Cutting-edge platform connecting global buyers</div>
               </div>
-              <div className="text-center mt-16"></div>
+            </div>
+            <div className="social-links">
+              <a href="https://www.facebook.com/japanesecarexporterjapox" className="social-link" target="_blank" rel="noopener noreferrer">
+                <i className="fab fa-facebook-f"></i>
+              </a>
+              <a href="https://www.instagram.com/japox_corporation/" className="social-link" target="_blank" rel="noopener noreferrer">
+                <i className="fab fa-instagram"></i>
+              </a>
+              <a href="https://x.com/japox_corp" className="social-link" target="_blank" rel="noopener noreferrer">
+                <i className="fab fa-twitter"></i>
+              </a>
+              <a href="https://www.youtube.com/channel/UCy7vXAkmqBbiIVzr9WGehlA/featured" className="social-link" target="_blank" rel="noopener noreferrer">
+                <i className="fab fa-youtube"></i>
+              </a>
+              <a href="https://www.linkedin.com/company/japox-corporation/" className="social-link" target="_blank" rel="noopener noreferrer">
+                <i className="fab fa-linkedin-in"></i>
+              </a>
             </div>
           </div>
         </div>
---FILE---
@@ -20,3 +20,51 @@ body {
   from { text-shadow: 0 0 10px rgba(225,45,57,0.6); }
   to { text-shadow: 0 0 20px rgba(225,45,57,1); }
 }
+.company-info {
+  @apply max-w-3xl mx-auto p-8 bg-gray-900 bg-opacity-90 rounded-2xl border border-red-800 backdrop-blur;
+}
+.stats-row {
+  @apply grid grid-cols-1 sm:grid-cols-3 gap-4 my-6;
+}
+.stat-box {
+  @apply text-center p-4 bg-gray-800 bg-opacity-50 rounded-xl border border-red-800;
+}
+.stat-number {
+  @apply text-2xl font-bold text-red-600 block mb-1;
+}
+.stat-label {
+  @apply text-gray-400 text-xs uppercase;
+}
+.detailed-info {
+  @apply mt-6;
+}
+.info-section {
+  @apply mb-6 p-6 bg-gray-800 bg-opacity-60 rounded-lg border-l-4 border-red-600;
+}
+.info-section h3 {
+  @apply text-red-600 text-lg font-semibold mb-2;
+}
+.info-section p {
+  @apply text-gray-300 text-sm leading-relaxed;
+}
+.features-grid {
+  @apply grid grid-cols-1 md:grid-cols-3 gap-6 mt-8;
+}
+.feature-item {
+  @apply text-center p-4;
+}
+.feature-title {
+  @apply text-red-600 font-semibold mb-1;
+}
+.feature-text {
+  @apply text-gray-400 text-sm;
+}
+.social-links {
+  @apply flex justify-center gap-4 mt-8 flex-wrap;
+}
+.social-link {
+  @apply w-14 h-14 flex items-center justify-center rounded-2xl bg-gray-800 bg-opacity-50 border border-red-800 text-white transition-transform duration-200;
+}
+.social-link:hover {
+  @apply -translate-y-1 scale-105 bg-red-600;
+}
---FILE---
@@ -72,22 +72,31 @@ export default function Index() {
             </div>
             <div className="detailed-info">
               <div className="info-section">
-                <h3>🏢 Company Heritage</h3>
-                <p>
-                  Founded to export vehicles beyond the reach of major trading companies, JAPOX now operates Japan's largest used car buying franchise.
-                </p>
+                <div className="info-image">Image</div>
+                <div className="info-text">
+                  <h3>🏢 Company Heritage</h3>
+                  <p>
+                    Founded to export vehicles beyond the reach of major trading companies, JAPOX now operates Japan's largest used car buying franchise.
+                  </p>
+                </div>
               </div>
               <div className="info-section">
-                <h3>🌍 Global Reach & Markets</h3>
-                <p>
-                  Delivering premium Japanese vehicles across Africa, Asia, South America and Central Asia, with a focus on sustainable transportation.
-                </p>
+                <div className="info-image">Image</div>
+                <div className="info-text">
+                  <h3>🌍 Global Reach & Markets</h3>
+                  <p>
+                    Delivering premium Japanese vehicles across Africa, Asia, South America and Central Asia, with a focus on sustainable transportation.
+                  </p>
+                </div>
               </div>
               <div className="info-section">
-                <h3>⚙️ Technology Innovation</h3>
-                <p>
-                  Our proprietary platform connects overseas buyers directly with Japanese dealers for real-time auctions and full export support.
-                </p>
+                <div className="info-image">Image</div>
+                <div className="info-text">
+                  <h3>⚙️ Technology Innovation</h3>
+                  <p>
+                    Our proprietary platform connects overseas buyers directly with Japanese dealers for real-time auctions and full export support.
+                  </p>
+                </div>
               </div>
             </div>
             <div className="features-grid">
---FILE---
@@ -39,14 +39,23 @@ body {
   @apply mt-6;
 }
 .info-section {
-  @apply mb-6 p-6 bg-gray-800 bg-opacity-60 rounded-lg border-l-4 border-red-600;
+  @apply mb-6 p-6 bg-gray-800 bg-opacity-60 rounded-lg border-l-4 border-red-600 flex flex-col md:flex-row items-center;
+}
+.info-image {
+  @apply w-full md:w-1/3 h-32 md:h-40 mb-4 md:mb-0 md:mr-6 rounded-lg flex items-center justify-center bg-gray-700 bg-opacity-50 text-gray-400 text-sm;
+}
+.info-text {
+  @apply flex-1;
 }
 .info-section h3 {
   @apply text-red-600 text-lg font-semibold mb-2;
 }
 .info-section p {
   @apply text-gray-300 text-sm leading-relaxed;
 }
+.feature-icon {
+  @apply text-4xl mb-2 animate-pulse;
+}
 .features-grid {
   @apply grid grid-cols-1 md:grid-cols-3 gap-6 mt-8;
 }
---FILE---
@@ -131,7 +131,11 @@ export default function Landing() {
                   JavaScript.
                 </p>
                 <Link href="/" legacyBehavior>
+<<<<<<< HEAD
                   <a href="#pablo" className="font-bold text-gray-300 mt-8">
+=======
+                  <a href="#pablo" className="font-bold text-blueGray-700 mt-8">
+>>>>>>> main
                     Check Notus NextJS!
                   </a>
                 </Link>
---FILE---
@@ -50,8 +50,8 @@ export default function Index() {
       </section>
 
       <section className="py-20 bg-black">
-        <div className="container mx-auto px-4">
-          <div className="company-info mx-auto">
+        <div className="mx-auto px-4 max-w-none">
+          <div className="company-info w-full">
             <h2 className="company-title">Premium Japanese Used Car Export</h2>
             <p className="company-description">
               JAPOX Corporation (ジャポックス株式会社) revolutionizes the global automobile trade through cutting-edge e-commerce and uncompromising quality.
---FILE---
@@ -21,7 +21,8 @@ body {
   to { text-shadow: 0 0 20px rgba(225,45,57,1); }
 }
 .company-info {
-  @apply max-w-3xl mx-auto p-8 bg-gray-900 bg-opacity-90 rounded-2xl border border-red-800 backdrop-blur;
+  @apply w-full mx-auto py-12 px-6 lg:px-12 space-y-12 backdrop-blur max-w-none;
+  background: linear-gradient(135deg, #000000 0%, #1a1a1a 25%, #2a2a2a 50%, #1a1a1a 75%, #000000 100%);
 }
 .stats-row {
   @apply grid grid-cols-1 sm:grid-cols-3 gap-4 my-6;
@@ -33,16 +34,17 @@ body {
   @apply text-2xl font-bold text-red-600 block mb-1;
 }
 .stat-label {
-  @apply text-gray-400 text-xs uppercase;
+  @apply text-gray-200 text-xs uppercase;
 }
 .detailed-info {
-  @apply mt-6;
+  @apply mt-6 grid gap-6 grid-cols-1 lg:grid-cols-3;
 }
 .info-section {
-  @apply mb-6 p-6 bg-gray-800 bg-opacity-60 rounded-lg border-l-4 border-red-600 flex flex-col md:flex-row items-center;
+  @apply p-6 rounded-lg border-l-4 border-red-600 flex flex-col md:flex-row items-center transition-transform duration-300 transform hover:-translate-y-1;
+  background: linear-gradient(135deg, rgba(55,65,81,0.6) 0%, rgba(17,24,39,0.6) 100%);
 }
 .info-image {
-  @apply w-full md:w-1/3 h-32 md:h-40 mb-4 md:mb-0 md:mr-6 rounded-lg flex items-center justify-center bg-gray-700 bg-opacity-50 text-gray-400 text-sm;
+  @apply w-full md:w-1/3 h-32 md:h-40 mb-4 md:mb-0 md:mr-6 rounded-lg flex items-center justify-center bg-gray-700 bg-opacity-50 text-gray-300 text-sm;
 }
 .info-text {
   @apply flex-1;
@@ -51,7 +53,7 @@ body {
   @apply text-red-600 text-lg font-semibold mb-2;
 }
 .info-section p {
-  @apply text-gray-300 text-sm leading-relaxed;
+  @apply text-gray-100 text-sm leading-relaxed;
 }
 .feature-icon {
   @apply text-4xl mb-2 animate-pulse;
@@ -60,13 +62,14 @@ body {
   @apply grid grid-cols-1 md:grid-cols-3 gap-6 mt-8;
 }
 .feature-item {
-  @apply text-center p-4;
+  @apply text-center p-6 rounded-lg transition-transform duration-300 transform hover:-translate-y-1 shadow-lg;
+  background: linear-gradient(135deg, rgba(55,65,81,0.5) 0%, rgba(17,24,39,0.5) 100%);
 }
 .feature-title {
   @apply text-red-600 font-semibold mb-1;
 }
 .feature-text {
-  @apply text-gray-400 text-sm;
+  @apply text-gray-200 text-sm;
 }
 .social-links {
   @apply flex justify-center gap-4 mt-8 flex-wrap;
---FILE---
@@ -4009,19 +4009,36 @@ body {
 .company-info {
   margin-left: auto;
   margin-right: auto;
-  max-width: 48rem;
-  border-radius: 1rem;
-  border-width: 1px;
-  --tw-border-opacity: 1;
-  border-color: rgb(153 27 27 / var(--tw-border-opacity));
-  background-color: rgb(17 24 39 / var(--tw-bg-opacity));
-  --tw-bg-opacity: 0.9;
-  padding: 2rem;
+  max-width: 72rem;
+}
+
+.company-info > :not([hidden]) ~ :not([hidden]) {
+  --tw-space-y-reverse: 0;
+  margin-top: calc(3rem * calc(1 - var(--tw-space-y-reverse)));
+  margin-bottom: calc(3rem * var(--tw-space-y-reverse));
+}
+
+.company-info {
+  padding-top: 3rem;
+  padding-bottom: 3rem;
+  padding-left: 1.5rem;
+  padding-right: 1.5rem;
   --tw-backdrop-blur: blur(8px);
   -webkit-backdrop-filter: var(--tw-backdrop-blur) var(--tw-backdrop-brightness) var(--tw-backdrop-contrast) var(--tw-backdrop-grayscale) var(--tw-backdrop-hue-rotate) var(--tw-backdrop-invert) var(--tw-backdrop-opacity) var(--tw-backdrop-saturate) var(--tw-backdrop-sepia);
           backdrop-filter: var(--tw-backdrop-blur) var(--tw-backdrop-brightness) var(--tw-backdrop-contrast) var(--tw-backdrop-grayscale) var(--tw-backdrop-hue-rotate) var(--tw-backdrop-invert) var(--tw-backdrop-opacity) var(--tw-backdrop-saturate) var(--tw-backdrop-sepia);
 }
 
+@media (min-width: 1024px) {
+  .company-info {
+    padding-left: 3rem;
+    padding-right: 3rem;
+  }
+}
+
+.company-info {
+  background: linear-gradient(135deg, #000000 0%, #1a1a1a 25%, #2a2a2a 50%, #1a1a1a 75%, #000000 100%);
+}
+
 .stats-row {
   margin-top: 1.5rem;
   margin-bottom: 1.5rem;
@@ -4062,16 +4079,25 @@ body {
   line-height: 1rem;
   text-transform: uppercase;
   --tw-text-opacity: 1;
-  color: rgb(156 163 175 / var(--tw-text-opacity));
+  color: rgb(209 213 219 / var(--tw-text-opacity));
 }
 
 .detailed-info {
   margin-top: 1.5rem;
+  display: grid;
+  grid-template-columns: repeat(1, minmax(0, 1fr));
+  gap: 1.5rem;
+}
+
+@media (min-width: 1024px) {
+  .detailed-info {
+    grid-template-columns: repeat(3, minmax(0, 1fr));
+  }
 }
 
 .info-section {
-  margin-bottom: 1.5rem;
   display: flex;
+  transform: translate(var(--tw-translate-x), var(--tw-translate-y)) rotate(var(--tw-rotate)) skewX(var(--tw-skew-x)) skewY(var(--tw-skew-y)) scaleX(var(--tw-scale-x)) scaleY(var(--tw-scale-y));
   flex-direction: column;
   align-items: center;
   border-radius: 0.5rem;
@@ -4081,6 +4107,14 @@ body {
   background-color: rgb(31 41 55 / var(--tw-bg-opacity));
   --tw-bg-opacity: 0.6;
   padding: 1.5rem;
+  transition-property: transform;
+  transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
+  transition-duration: 300ms;
+}
+
+.info-section:hover {
+  --tw-translate-y: -0.25rem;
+  transform: translate(var(--tw-translate-x), var(--tw-translate-y)) rotate(var(--tw-rotate)) skewX(var(--tw-skew-x)) skewY(var(--tw-skew-y)) scaleX(var(--tw-scale-x)) scaleY(var(--tw-scale-y));
 }
 
 @media (min-width: 768px) {
@@ -4132,7 +4166,7 @@ body {
   line-height: 1.25rem;
   line-height: 1.625;
   --tw-text-opacity: 1;
-  color: rgb(209 213 219 / var(--tw-text-opacity));
+  color: rgb(229 231 235 / var(--tw-text-opacity));
 }
 
 .feature-icon {
@@ -4165,8 +4199,23 @@ body {
 }
 
 .feature-item {
-  padding: 1rem;
+  transform: translate(var(--tw-translate-x), var(--tw-translate-y)) rotate(var(--tw-rotate)) skewX(var(--tw-skew-x)) skewY(var(--tw-skew-y)) scaleX(var(--tw-scale-x)) scaleY(var(--tw-scale-y));
+  border-radius: 0.5rem;
+  background-color: rgb(31 41 55 / var(--tw-bg-opacity));
+  --tw-bg-opacity: 0.5;
+  padding: 1.5rem;
   text-align: center;
+  --tw-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1);
+  --tw-shadow-colored: 0 10px 15px -3px var(--tw-shadow-color), 0 4px 6px -4px var(--tw-shadow-color);
+  box-shadow: var(--tw-ring-offset-shadow, 0 0 #0000), var(--tw-ring-shadow, 0 0 #0000), var(--tw-shadow);
+  transition-property: transform;
+  transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
+  transition-duration: 300ms;
+}
+
+.feature-item:hover {
+  --tw-translate-y: -0.25rem;
+  transform: translate(var(--tw-translate-x), var(--tw-translate-y)) rotate(var(--tw-rotate)) skewX(var(--tw-skew-x)) skewY(var(--tw-skew-y)) scaleX(var(--tw-scale-x)) scaleY(var(--tw-scale-y));
 }
 
 .feature-title {
@@ -4180,7 +4229,7 @@ body {
   font-size: 0.875rem;
   line-height: 1.25rem;
   --tw-text-opacity: 1;
-  color: rgb(156 163 175 / var(--tw-text-opacity));
+  color: rgb(209 213 219 / var(--tw-text-opacity));
 }
 
 .social-links {
---FILE---
@@ -50,12 +50,11 @@ export default function Index() {
       </section>
 
       <section className="py-20 bg-black">
-        <div className="mx-auto px-4 max-w-none">
-          <div className="company-info w-full">
-            <h2 className="company-title">Premium Japanese Used Car Export</h2>
-            <p className="company-description">
-              JAPOX Corporation (ジャポックス株式会社) revolutionizes the global automobile trade through cutting-edge e-commerce and uncompromising quality.
-            </p>
+        <div className="company-info">
+          <h2 className="company-title">Premium Japanese Used Car Export</h2>
+          <p className="company-description">
+            JAPOX Corporation (ジャポックス株式会社) revolutionizes the global automobile trade through cutting-edge e-commerce and uncompromising quality.
+          </p>
             <div className="stats-row">
               <div className="stat-box">
                 <span className="stat-number">1.2M+</span>
@@ -134,7 +133,6 @@ export default function Index() {
               </a>
             </div>
           </div>
-        </div>
       </section>
       <Footer />
     </>
---FILE---
@@ -21,9 +21,16 @@ body {
   to { text-shadow: 0 0 20px rgba(225,45,57,1); }
 }
 .company-info {
-  @apply w-full mx-auto py-12 px-6 lg:px-12 space-y-12 backdrop-blur max-w-none;
+  @apply w-full py-16 px-6 lg:px-12 space-y-12 backdrop-blur;
   background: linear-gradient(135deg, #000000 0%, #1a1a1a 25%, #2a2a2a 50%, #1a1a1a 75%, #000000 100%);
 }
+.company-title {
+  @apply text-4xl md:text-5xl font-extrabold text-center text-transparent bg-clip-text;
+  background-image: linear-gradient(to right, #ffffff, #f87171);
+}
+.company-description {
+  @apply text-center text-gray-300 text-lg max-w-4xl mx-auto mt-4;
+}
 .stats-row {
   @apply grid grid-cols-1 sm:grid-cols-3 gap-4 my-6;
 }
@@ -40,8 +47,8 @@ body {
   @apply mt-6 grid gap-6 grid-cols-1 lg:grid-cols-3;
 }
 .info-section {
-  @apply p-6 rounded-lg border-l-4 border-red-600 flex flex-col md:flex-row items-center transition-transform duration-300 transform hover:-translate-y-1;
-  background: linear-gradient(135deg, rgba(55,65,81,0.6) 0%, rgba(17,24,39,0.6) 100%);
+  @apply p-6 rounded-xl shadow-lg flex flex-col md:flex-row items-center transition-transform duration-300 transform hover:-translate-y-1;
+  background: radial-gradient(circle at top left, rgba(55,65,81,0.7), rgba(17,24,39,0.7));
 }
 .info-image {
   @apply w-full md:w-1/3 h-32 md:h-40 mb-4 md:mb-0 md:mr-6 rounded-lg flex items-center justify-center bg-gray-700 bg-opacity-50 text-gray-300 text-sm;
@@ -53,7 +60,7 @@ body {
   @apply text-red-600 text-lg font-semibold mb-2;
 }
 .info-section p {
-  @apply text-gray-100 text-sm leading-relaxed;
+  @apply text-gray-200 text-sm leading-relaxed;
 }
 .feature-icon {
   @apply text-4xl mb-2 animate-pulse;
---FILE---
@@ -2,167 +2,28 @@ import React from "react";
 
 export default function Footer() {
   return (
-    <>
-      <footer className="relative bg-black pt-8 pb-6">
-        <div
-          className="bottom-auto top-0 left-0 right-0 w-full absolute pointer-events-none overflow-hidden -mt-20 h-20"
-          style={{ transform: "translateZ(0)" }}
+    <footer className="relative bg-black pt-8 pb-4">
+      <div className="bottom-auto top-0 left-0 right-0 w-full absolute pointer-events-none overflow-hidden -mt-20 h-20" style={{ transform: "translateZ(0)" }}>
+        <svg
+          className="absolute bottom-0 overflow-hidden"
+          xmlns="http://www.w3.org/2000/svg"
+          preserveAspectRatio="none"
+          viewBox="0 0 2560 100"
         >
-          <svg
-            className="absolute bottom-0 overflow-hidden"
-            xmlns="http://www.w3.org/2000/svg"
-            preserveAspectRatio="none"
-            version="1.1"
-            viewBox="0 0 2560 100"
-            x="0"
-            y="0"
-          >
-            <polygon
-              className="text-gray-200 fill-current"
-              points="2560 0 2560 100 0 100"
-            ></polygon>
-          </svg>
-        </div>
-        <div className="container mx-auto px-4">
-          <div className="flex flex-wrap text-center lg:text-left">
-            <div className="w-full lg:w-6/12 px-4">
-              <h4 className="text-3xl font-semibold">Let's keep in touch!</h4>
-              <h5 className="text-lg mt-0 mb-2 text-gray-300">
-                Find us on any of these platforms, we respond 1-2 business days.
-              </h5>
-              <div className="mt-6 lg:mb-0 mb-6">
-                <button
-                  className="bg-white text-lightBlue-400 shadow-lg font-normal h-10 w-10 items-center justify-center align-center rounded-full outline-none focus:outline-none mr-2"
-                  type="button"
-                >
-                  <i className="fab fa-twitter"></i>
-                </button>
-                <button
-                  className="bg-white text-lightBlue-600 shadow-lg font-normal h-10 w-10 items-center justify-center align-center rounded-full outline-none focus:outline-none mr-2"
-                  type="button"
-                >
-                  <i className="fab fa-facebook-square"></i>
-                </button>
-                <button
-                  className="bg-white text-pink-400 shadow-lg font-normal h-10 w-10 items-center justify-center align-center rounded-full outline-none focus:outline-none mr-2"
-                  type="button"
-                >
-                  <i className="fab fa-dribbble"></i>
-                </button>
-                <button
-                  className="bg-white text-gray-800 shadow-lg font-normal h-10 w-10 items-center justify-center align-center rounded-full outline-none focus:outline-none mr-2"
-                  type="button"
-                >
-                  <i className="fab fa-github"></i>
-                </button>
-              </div>
-            </div>
-            <div className="w-full lg:w-6/12 px-4">
-              <div className="flex flex-wrap items-top mb-6">
-                <div className="w-full lg:w-4/12 px-4 ml-auto">
-                  <span className="block uppercase text-gray-400 text-sm font-semibold mb-2">
-                    Useful Links
-                  </span>
-                  <ul className="list-unstyled">
-                    <li>
-                      <a
-                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
-                        href="https://japox.jp/"
-                        target="_blank"
-                        rel="noopener noreferrer"
-                      >
-                        About Us
-                      </a>
-                    </li>
-                    <li>
-                      <a
-                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
-                        href="https://www.japox.com/"
-                        target="_blank"
-                        rel="noopener noreferrer"
-                      >
-                        Blog
-                      </a>
-                    </li>
-                    <li>
-                      <a
-                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
-                        href="https://www.japox.com/"
-                      >
-                        Github
-                      </a>
-                    </li>
-                    <li>
-                      <a
-                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
-                        href="https://japox.jp/"
-                      >
-                        Free Products
-                      </a>
-                    </li>
-                  </ul>
-                </div>
-                <div className="w-full lg:w-4/12 px-4">
-                  <span className="block uppercase text-gray-400 text-sm font-semibold mb-2">
-                    Other Resources
-                  </span>
-                  <ul className="list-unstyled">
-                    <li>
-                      <a
-                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
-                        href="https://japox.jp/"
-                      >
-                        MIT License
-                      </a>
-                    </li>
-                    <li>
-                      <a
-                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
-                        href="https://japox.jp/"
-                      >
-                        Terms & Conditions
-                      </a>
-                    </li>
-                    <li>
-                      <a
-                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
-                        href="https://japox.jp/"
-                      >
-                        Privacy Policy
-                      </a>
-                    </li>
-                    <li>
-                      <a
-                        className="text-gray-300 hover:text-white font-semibold block pb-2 text-sm"
-                        href="https://japox.jp/"
-                      >
-                        Contact Us
-                      </a>
-                    </li>
-                  </ul>
-                </div>
-              </div>
-            </div>
-          </div>
-          <hr className="my-6 border-gray-300" />
-          <div className="flex flex-wrap items-center md:justify-between justify-center">
-            <div className="w-full md:w-4/12 px-4 mx-auto text-center">
-              <div className="text-sm text-gray-400 font-semibold py-1">
-                Copyright © {new Date().getFullYear()} JAPOX by{" "}
-                <a
-                  href="https://japox.jp/"
-                  className="text-gray-400 hover:text-white"
-                  target="_blank"
-                  rel="noopener noreferrer"
-                >
-                  JAPOX
-                </a>
-                .
-              </div>
-            </div>
+          <polygon className="text-gray-200 fill-current" points="2560 0 2560 100 0 100"></polygon>
+        </svg>
+      </div>
+      <div className="container mx-auto px-4">
+        <div className="w-full px-4 mx-auto text-center">
+          <div className="text-sm text-gray-400 font-semibold py-2">
+            Copyright © 2025 JAPOX by{' '}
+            <a href="https://japox.jp/" className="text-gray-400 hover:text-white" target="_blank" rel="noopener noreferrer">
+              JAPOX
+            </a>
+            .
           </div>
         </div>
-      </footer>
-    </>
+      </div>
+    </footer>
   );
 }
---FILE---
@@ -11,7 +11,7 @@ export default function Index() {
       <IndexNavbar fixed />
       <section className="header hero-bg relative pt-16 items-center flex h-screen max-h-860-px overflow-hidden">
         <div className="container mx-auto items-center flex flex-wrap">
-          <div className="w-full md:w-8/12 lg:w-6/12 xl:w-6/12 px-4">
+          <div className="w-full px-4 text-center">
             <div className="pt-32 sm:pt-0">
               <h2 className="hero-title font-semibold text-4xl">
                 JAPOX - Premium Japanese Performance
---FILE---
@@ -25,11 +25,11 @@ body {
   background: linear-gradient(135deg, #000000 0%, #1a1a1a 25%, #2a2a2a 50%, #1a1a1a 75%, #000000 100%);
 }
 .company-title {
-  @apply text-4xl md:text-5xl font-extrabold text-center text-transparent bg-clip-text;
+  @apply text-5xl md:text-6xl font-extrabold tracking-wide text-center text-transparent bg-clip-text;
   background-image: linear-gradient(to right, #ffffff, #f87171);
 }
 .company-description {
-  @apply text-center text-gray-300 text-lg max-w-4xl mx-auto mt-4;
+  @apply text-center text-gray-200 text-xl max-w-4xl mx-auto mt-4 font-medium drop-shadow;
 }
 .stats-row {
   @apply grid grid-cols-1 sm:grid-cols-3 gap-4 my-6;
@@ -47,8 +47,8 @@ body {
   @apply mt-6 grid gap-6 grid-cols-1 lg:grid-cols-3;
 }
 .info-section {
-  @apply p-6 rounded-xl shadow-lg flex flex-col md:flex-row items-center transition-transform duration-300 transform hover:-translate-y-1;
-  background: radial-gradient(circle at top left, rgba(55,65,81,0.7), rgba(17,24,39,0.7));
+  @apply p-6 rounded-2xl shadow-2xl flex flex-col md:flex-row items-center border-2 border-red-800 transition-transform duration-300 transform hover:-translate-y-1;
+  background: linear-gradient(135deg, rgba(55,65,81,0.6) 0%, rgba(17,24,39,0.6) 100%);
 }
 .info-image {
   @apply w-full md:w-1/3 h-32 md:h-40 mb-4 md:mb-0 md:mr-6 rounded-lg flex items-center justify-center bg-gray-700 bg-opacity-50 text-gray-300 text-sm;
---FILE---
@@ -1137,11 +1137,6 @@ select {
   margin-bottom: 1rem;
 }
 
-.my-6 {
-  margin-top: 1.5rem;
-  margin-bottom: 1.5rem;
-}
-
 .-ml-20 {
   margin-left: -5rem;
 }
@@ -3100,10 +3095,6 @@ select {
   padding-bottom: 0px;
 }
 
-.pb-2 {
-  padding-bottom: 0.5rem;
-}
-
 .pb-20 {
   padding-bottom: 5rem;
 }
@@ -3509,31 +3500,16 @@ select {
   color: rgb(79 70 229 / var(--tw-text-opacity));
 }
 
-.text-lightBlue-400 {
-  --tw-text-opacity: 1;
-  color: rgb(56 189 248 / var(--tw-text-opacity));
-}
-
 .text-lightBlue-500 {
   --tw-text-opacity: 1;
   color: rgb(14 165 233 / var(--tw-text-opacity));
 }
 
-.text-lightBlue-600 {
-  --tw-text-opacity: 1;
-  color: rgb(2 132 199 / var(--tw-text-opacity));
-}
-
 .text-orange-500 {
   --tw-text-opacity: 1;
   color: rgb(249 115 22 / var(--tw-text-opacity));
 }
 
-.text-pink-400 {
-  --tw-text-opacity: 1;
-  color: rgb(244 114 182 / var(--tw-text-opacity));
-}
-
 .text-red-500 {
   --tw-text-opacity: 1;
   color: rgb(239 68 68 / var(--tw-text-opacity));
@@ -4007,9 +3983,7 @@ body {
 }
 
 .company-info {
-  margin-left: auto;
-  margin-right: auto;
-  max-width: 72rem;
+  width: 100%;
 }
 
 .company-info > :not([hidden]) ~ :not([hidden]) {
@@ -4019,8 +3993,8 @@ body {
 }
 
 .company-info {
-  padding-top: 3rem;
-  padding-bottom: 3rem;
+  padding-top: 4rem;
+  padding-bottom: 4rem;
   padding-left: 1.5rem;
   padding-right: 1.5rem;
   --tw-backdrop-blur: blur(8px);
@@ -4039,6 +4013,43 @@ body {
   background: linear-gradient(135deg, #000000 0%, #1a1a1a 25%, #2a2a2a 50%, #1a1a1a 75%, #000000 100%);
 }
 
+.company-title {
+  -webkit-background-clip: text;
+          background-clip: text;
+  text-align: center;
+  font-size: 3rem;
+  line-height: 1;
+  font-weight: 800;
+  letter-spacing: 0.025em;
+  color: transparent;
+}
+
+@media (min-width: 768px) {
+  .company-title {
+    font-size: 3.75rem;
+    line-height: 1;
+  }
+}
+
+.company-title {
+  background-image: linear-gradient(to right, #ffffff, #f87171);
+}
+
+.company-description {
+  margin-left: auto;
+  margin-right: auto;
+  margin-top: 1rem;
+  max-width: 56rem;
+  text-align: center;
+  font-size: 1.25rem;
+  line-height: 1.75rem;
+  font-weight: 500;
+  --tw-text-opacity: 1;
+  color: rgb(229 231 235 / var(--tw-text-opacity));
+  --tw-drop-shadow: drop-shadow(0 1px 2px rgb(0 0 0 / 0.1)) drop-shadow(0 1px 1px rgb(0 0 0 / 0.06));
+  filter: var(--tw-blur) var(--tw-brightness) var(--tw-contrast) var(--tw-grayscale) var(--tw-hue-rotate) var(--tw-invert) var(--tw-saturate) var(--tw-sepia) var(--tw-drop-shadow);
+}
+
 .stats-row {
   margin-top: 1.5rem;
   margin-bottom: 1.5rem;
@@ -4079,7 +4090,7 @@ body {
   line-height: 1rem;
   text-transform: uppercase;
   --tw-text-opacity: 1;
-  color: rgb(209 213 219 / var(--tw-text-opacity));
+  color: rgb(229 231 235 / var(--tw-text-opacity));
 }
 
 .detailed-info {
@@ -4100,13 +4111,14 @@ body {
   transform: translate(var(--tw-translate-x), var(--tw-translate-y)) rotate(var(--tw-rotate)) skewX(var(--tw-skew-x)) skewY(var(--tw-skew-y)) scaleX(var(--tw-scale-x)) scaleY(var(--tw-scale-y));
   flex-direction: column;
   align-items: center;
-  border-radius: 0.5rem;
-  border-left-width: 4px;
+  border-radius: 1rem;
+  border-width: 2px;
   --tw-border-opacity: 1;
-  border-color: rgb(220 38 38 / var(--tw-border-opacity));
-  background-color: rgb(31 41 55 / var(--tw-bg-opacity));
-  --tw-bg-opacity: 0.6;
+  border-color: rgb(153 27 27 / var(--tw-border-opacity));
   padding: 1.5rem;
+  --tw-shadow: 0 25px 50px -12px rgb(0 0 0 / 0.25);
+  --tw-shadow-colored: 0 25px 50px -12px var(--tw-shadow-color);
+  box-shadow: var(--tw-ring-offset-shadow, 0 0 #0000), var(--tw-ring-shadow, 0 0 #0000), var(--tw-shadow);
   transition-property: transform;
   transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
   transition-duration: 300ms;
@@ -4123,6 +4135,10 @@ body {
   }
 }
 
+.info-section {
+  background: linear-gradient(135deg, rgba(55,65,81,0.6) 0%, rgba(17,24,39,0.6) 100%);
+}
+
 .info-image {
   margin-bottom: 1rem;
   display: flex;
@@ -4136,7 +4152,7 @@ body {
   font-size: 0.875rem;
   line-height: 1.25rem;
   --tw-text-opacity: 1;
-  color: rgb(156 163 175 / var(--tw-text-opacity));
+  color: rgb(209 213 219 / var(--tw-text-opacity));
 }
 
 @media (min-width: 768px) {
@@ -4201,8 +4217,6 @@ body {
 .feature-item {
   transform: translate(var(--tw-translate-x), var(--tw-translate-y)) rotate(var(--tw-rotate)) skewX(var(--tw-skew-x)) skewY(var(--tw-skew-y)) scaleX(var(--tw-scale-x)) scaleY(var(--tw-scale-y));
   border-radius: 0.5rem;
-  background-color: rgb(31 41 55 / var(--tw-bg-opacity));
-  --tw-bg-opacity: 0.5;
   padding: 1.5rem;
   text-align: center;
   --tw-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1);
@@ -4218,6 +4232,10 @@ body {
   transform: translate(var(--tw-translate-x), var(--tw-translate-y)) rotate(var(--tw-rotate)) skewX(var(--tw-skew-x)) skewY(var(--tw-skew-y)) scaleX(var(--tw-scale-x)) scaleY(var(--tw-scale-y));
 }
 
+.feature-item {
+  background: linear-gradient(135deg, rgba(55,65,81,0.5) 0%, rgba(17,24,39,0.5) 100%);
+}
+
 .feature-title {
   margin-bottom: 0.25rem;
   font-weight: 600;
@@ -4229,7 +4247,7 @@ body {
   font-size: 0.875rem;
   line-height: 1.25rem;
   --tw-text-opacity: 1;
-  color: rgb(209 213 219 / var(--tw-text-opacity));
+  color: rgb(229 231 235 / var(--tw-text-opacity));
 }
 
 .social-links {
@@ -4829,10 +4847,6 @@ body {
     padding-top: 1rem;
   }
 
-  .lg\:text-left {
-    text-align: left;
-  }
-
   .lg\:text-right {
     text-align: right;
   }
@@ -4885,10 +4899,6 @@ body {
     width: 33.333333%;
   }
 
-  .xl\:w-6\/12 {
-    width: 50%;
-  }
-
   .xl\:w-8\/12 {
     width: 66.666667%;
   }
---FILE---
@@ -7,7 +7,7 @@ export default function Navbar(props) {
   const [navbarOpen, setNavbarOpen] = React.useState(false);
   return (
     <>
-      <nav className="top-0 fixed z-50 w-full flex flex-wrap items-center justify-between px-2 py-3 navbar-expand-lg bg-black shadow">
+      <nav className="top-0 fixed z-50 w-full flex flex-wrap items-center justify-between px-2 py-3 navbar-expand-lg bg-gray-900 bg-opacity-90 backdrop-blur border-b border-red-800 shadow-lg">
         <div className="container px-4 mx-auto flex flex-wrap items-center justify-between">
           <div className="w-full relative flex justify-between lg:w-auto lg:static lg:block lg:justify-start">
             <Link href="/" legacyBehavior>
@@ -28,7 +28,7 @@ export default function Navbar(props) {
           </div>
           <div
             className={
-              "lg:flex flex-grow items-center bg-black lg:bg-opacity-0 lg:shadow-none" +
+              "lg:flex flex-grow items-center bg-gray-900 bg-opacity-90 backdrop-blur lg:bg-opacity-0 lg:shadow-none" +
               (navbarOpen ? " block" : " hidden")
             }
             id="example-navbar-warning"
---FILE---
@@ -10,7 +10,7 @@ export default function Index() {
     <>
       <IndexNavbar fixed />
       <section className="header hero-bg relative pt-16 items-center flex h-screen max-h-860-px overflow-hidden">
-        <div className="container mx-auto items-center flex flex-wrap">
+        <div className="w-full mx-auto flex flex-wrap justify-center px-4">
           <div className="w-full px-4 text-center">
             <div className="pt-32 sm:pt-0">
               <h2 className="hero-title font-semibold text-4xl">
@@ -42,11 +42,6 @@ export default function Index() {
             </div>
           </div>
         </div>
-        <img
-          className="absolute top-0 b-auto right-0 pt-16 sm:w-6/12 -mt-48 sm:mt-0 w-10/12 max-h-860-px"
-          src="/img/pattern_nextjs.png"
-          alt="..."
-        />
       </section>
 
       <section className="py-20 bg-black">
---FILE---
@@ -47,8 +47,8 @@ body {
   @apply mt-6 grid gap-6 grid-cols-1 lg:grid-cols-3;
 }
 .info-section {
-  @apply p-6 rounded-2xl shadow-2xl flex flex-col md:flex-row items-center border-2 border-red-800 transition-transform duration-300 transform hover:-translate-y-1;
-  background: linear-gradient(135deg, rgba(55,65,81,0.6) 0%, rgba(17,24,39,0.6) 100%);
+  @apply p-6 rounded-2xl shadow-2xl flex flex-col md:flex-row items-center border-2 border-red-700 transition-transform duration-300 transform hover:-translate-y-1;
+  background: linear-gradient(135deg, rgba(55,65,81,0.5) 0%, rgba(17,24,39,0.5) 100%);
 }
 .info-image {
   @apply w-full md:w-1/3 h-32 md:h-40 mb-4 md:mb-0 md:mr-6 rounded-lg flex items-center justify-center bg-gray-700 bg-opacity-50 text-gray-300 text-sm;
@@ -70,7 +70,7 @@ body {
 }
 .feature-item {
   @apply text-center p-6 rounded-lg transition-transform duration-300 transform hover:-translate-y-1 shadow-lg;
-  background: linear-gradient(135deg, rgba(55,65,81,0.5) 0%, rgba(17,24,39,0.5) 100%);
+  background: linear-gradient(135deg, rgba(55,65,81,0.4) 0%, rgba(17,24,39,0.4) 100%);
 }
 .feature-title {
   @apply text-red-600 font-semibold mb-1;
---FILE---
@@ -1528,10 +1528,6 @@ select {
   width: 2.5rem;
 }
 
-.w-10\/12 {
-  width: 83.333333%;
-}
-
 .w-12 {
   width: 3rem;
 }
@@ -2667,6 +2663,11 @@ select {
   border-color: rgb(209 213 219 / var(--tw-border-opacity));
 }
 
+.border-red-800 {
+  --tw-border-opacity: 1;
+  border-color: rgb(153 27 27 / var(--tw-border-opacity));
+}
+
 .border-transparent {
   border-color: transparent;
 }
@@ -2746,6 +2747,11 @@ select {
   background-color: rgb(31 41 55 / var(--tw-bg-opacity));
 }
 
+.bg-gray-900 {
+  --tw-bg-opacity: 1;
+  background-color: rgb(17 24 39 / var(--tw-bg-opacity));
+}
+
 .bg-indigo-500 {
   --tw-bg-opacity: 1;
   background-color: rgb(99 102 241 / var(--tw-bg-opacity));
@@ -2839,6 +2845,10 @@ select {
   --tw-bg-opacity: 0.5;
 }
 
+.bg-opacity-90 {
+  --tw-bg-opacity: 0.9;
+}
+
 .bg-none {
   background-image: none;
 }
@@ -4114,7 +4124,7 @@ body {
   border-radius: 1rem;
   border-width: 2px;
   --tw-border-opacity: 1;
-  border-color: rgb(153 27 27 / var(--tw-border-opacity));
+  border-color: rgb(185 28 28 / var(--tw-border-opacity));
   padding: 1.5rem;
   --tw-shadow: 0 25px 50px -12px rgb(0 0 0 / 0.25);
   --tw-shadow-colored: 0 25px 50px -12px var(--tw-shadow-color);
@@ -4136,7 +4146,7 @@ body {
 }
 
 .info-section {
-  background: linear-gradient(135deg, rgba(55,65,81,0.6) 0%, rgba(17,24,39,0.6) 100%);
+  background: linear-gradient(135deg, rgba(55,65,81,0.5) 0%, rgba(17,24,39,0.5) 100%);
 }
 
 .info-image {
@@ -4233,7 +4243,7 @@ body {
 }
 
 .feature-item {
-  background: linear-gradient(135deg, rgba(55,65,81,0.5) 0%, rgba(17,24,39,0.5) 100%);
+  background: linear-gradient(135deg, rgba(55,65,81,0.4) 0%, rgba(17,24,39,0.4) 100%);
 }
 
 .feature-title {
@@ -4553,10 +4563,6 @@ body {
     margin-top: 0px;
   }
 
-  .sm\:w-6\/12 {
-    width: 50%;
-  }
-
   .sm\:pt-0 {
     padding-top: 0px;
   }
---FILE---
@@ -0,0 +1,40 @@
+import React, { useEffect, useState } from "react";
+
+export default function TikTokFeed() {
+  const [videos, setVideos] = useState([]);
+
+  useEffect(() => {
+    async function loadVideos() {
+      try {
+        const res = await fetch(
+          "https://api.example.com/tiktok?user=japox_corp&api_key=YOUR_TIKTOK_API_KEY"
+        );
+        const data = await res.json();
+        if (data && Array.isArray(data.videos)) {
+          setVideos(data.videos);
+        }
+      } catch (err) {
+        console.error("Failed to load TikTok videos", err);
+      }
+    }
+    loadVideos();
+  }, []);
+
+  if (videos.length === 0) {
+    return <div className="text-gray-400">Loading videos...</div>;
+  }
+
+  return (
+    <div className="grid grid-cols-1 gap-4">
+      {videos.map((video) => (
+        <iframe
+          key={video.id}
+          src={video.embed_url}
+          className="w-full h-64 rounded-lg"
+          allow="autoplay; encrypted-media"
+        ></iframe>
+      ))}
+    </div>
+  );
+}
+
---FILE---
@@ -4,16 +4,17 @@ import Link from "next/link";
 
 import IndexNavbar from "components/Navbars/IndexNavbar.js";
 import Footer from "components/Footers/Footer.js";
+import TikTokFeed from "components/TikTokFeed";
 
 export default function Index() {
   return (
     <>
       <IndexNavbar fixed />
       <section className="header hero-bg relative pt-16 items-center flex h-screen max-h-860-px overflow-hidden">
-        <div className="w-full mx-auto flex flex-wrap justify-center px-4">
-          <div className="w-full px-4 text-center">
-            <div className="pt-32 sm:pt-0">
-              <h2 className="hero-title font-semibold text-4xl">
+        <div className="container mx-auto flex flex-wrap items-start px-4">
+          <div className="w-full md:w-6/12 px-4">
+            <div className="pt-32 sm:pt-0 text-left">
+              <h2 className="hero-title font-semibold text-4xl text-red-600">
                 JAPOX - Premium Japanese Performance
               </h2>
               <p className="mt-4 text-lg leading-relaxed text-gray-200">
@@ -41,10 +42,13 @@ export default function Index() {
               </div>
             </div>
           </div>
+          <div className="w-full md:w-6/12 px-4 mt-10 md:mt-32">
+            <TikTokFeed />
+          </div>
         </div>
       </section>
 
-      <section className="py-20 bg-black">
+      <section className="py-20 bg-gradient-to-b from-gray-900 via-gray-800 to-black">
         <div className="company-info">
           <h2 className="company-title">Premium Japanese Used Car Export</h2>
           <p className="company-description">
---FILE---
@@ -7,7 +7,7 @@ export default function Navbar(props) {
   const [navbarOpen, setNavbarOpen] = React.useState(false);
   return (
     <>
-      <nav className="top-0 fixed z-50 w-full flex flex-wrap items-center justify-between px-2 py-3 navbar-expand-lg bg-gray-900 bg-opacity-90 backdrop-blur border-b border-red-800 shadow-lg">
+      <nav className="top-0 fixed z-50 w-full flex flex-wrap items-center justify-between px-2 py-3 navbar-expand-lg bg-gray-900 backdrop-blur border-b border-red-800 shadow-lg">
         <div className="container px-4 mx-auto flex flex-wrap items-center justify-between">
           <div className="w-full relative flex justify-between lg:w-auto lg:static lg:block lg:justify-start">
             <Link href="/" legacyBehavior>
@@ -28,7 +28,7 @@ export default function Navbar(props) {
           </div>
           <div
             className={
-              "lg:flex flex-grow items-center bg-gray-900 bg-opacity-90 backdrop-blur lg:bg-opacity-0 lg:shadow-none" +
+              "lg:flex flex-grow items-center bg-gray-900 backdrop-blur lg:bg-opacity-0 lg:shadow-none" +
               (navbarOpen ? " block" : " hidden")
             }
             id="example-navbar-warning"
---FILE---
@@ -6,7 +6,7 @@
 
 body {
   @apply bg-black text-white;
-  background: radial-gradient(circle at center, #111 0%, #000 100%);
+  background: linear-gradient(135deg, #000000 0%, #1a1a1a 25%, #2a2a2a 50%, #1a1a1a 75%, #000000 100%);
   background-attachment: fixed;
 }
 .hero-bg {
---FILE---
@@ -2,17 +2,7 @@ import React from "react";
 
 export default function Footer() {
   return (
-    <footer className="relative bg-black pt-8 pb-4">
-      <div className="bottom-auto top-0 left-0 right-0 w-full absolute pointer-events-none overflow-hidden -mt-20 h-20" style={{ transform: "translateZ(0)" }}>
-        <svg
-          className="absolute bottom-0 overflow-hidden"
-          xmlns="http://www.w3.org/2000/svg"
-          preserveAspectRatio="none"
-          viewBox="0 0 2560 100"
-        >
-          <polygon className="text-gray-200 fill-current" points="2560 0 2560 100 0 100"></polygon>
-        </svg>
-      </div>
+    <footer className="relative bg-black pt-4 pb-4">
       <div className="container mx-auto px-4">
         <div className="w-full px-4 mx-auto text-center">
           <div className="text-sm text-gray-400 font-semibold py-2">
---FILE---
@@ -48,7 +48,7 @@ export default function Index() {
         </div>
       </section>
 
-      <section className="py-20 bg-gradient-to-b from-gray-900 via-gray-800 to-black">
+      <section className="py-20">
         <div className="company-info">
           <h2 className="company-title">Premium Japanese Used Car Export</h2>
           <p className="company-description">
---FILE---
@@ -10,7 +10,7 @@ body {
   background-attachment: fixed;
 }
 .hero-bg {
-  background: linear-gradient(135deg, #000000 0%, #1a1a1a 25%, #2a2a2a 50%, #1a1a1a 75%, #000000 100%);
+  background: transparent;
 }
 .hero-title {
   text-shadow: 0 0 10px rgba(225,45,57,0.6);
@@ -22,7 +22,7 @@ body {
 }
 .company-info {
   @apply w-full py-16 px-6 lg:px-12 space-y-12 backdrop-blur;
-  background: linear-gradient(135deg, #000000 0%, #1a1a1a 25%, #2a2a2a 50%, #1a1a1a 75%, #000000 100%);
+  background: transparent;
 }
 .company-title {
   @apply text-5xl md:text-6xl font-extrabold tracking-wide text-center text-transparent bg-clip-text;
---FILE---
@@ -0,0 +1,29 @@
+# Agent Guidelines
+
+Automated agents working in this repository should follow these rules:
+
+1. **Keep commits focused.** Each commit should represent a single change or fix.
+2. **Preserve marketing context.** All content should relate to JDM car enthusiasts in the U.S. market.
+3. **Test workflows locally.** Use `n8n` to verify any automation before committing.
+4. **Do not commit secrets.** API keys or private data must never be stored in the repo.
+5. **Use clear Markdown.** Documentation updates should be formatted with readable headings and lists.
+6. **Customize openrouter prompts.** Define tone, hashtags, and any ephemeral constraints directly in the prompt so that posts match the campaign style.
+7. **Follow integration guidelines.** When implementing data workflows or automation that interface with legacy systems, reference `Legacy_System_Integration_Architecture.md` for the recommended event-driven approach.
+
+## Platform Agents
+
+### TikTok
+- Schedule short-form videos with trending audio.
+- Monitor comments and engage with viewers.
+
+### Instagram
+- Publish car showcases and behind-the-scenes content.
+- Use hashtags relevant to the U.S. JDM community.
+
+### Google Ads
+- Target search terms used by U.S. JDM enthusiasts.
+- Optimize bids and keywords for best performance.
+
+### openrouter
+- Generate captions and ad copy using AI models.
+- Modify prompts in n8n workflows to match brand tone and ephemeral content needs.
---FILE---
@@ -0,0 +1,162 @@
+🚀 AI Coding New Workflow: Your Practical Guide to Winning Contests 🤖

+

+📈 Why This Workflow Matters

+Traditional vs. AI-powered:

+

+Old Way

+1️⃣ Read requirements

+2️⃣ Think in your head

+3️⃣ Write code

+4️⃣ Debug

+5️⃣ Finish

+

+New AI Way

+1️⃣ Organize requirements ✍️

+2️⃣ Let AI draft code 🤖

+3️⃣ Ask AI to explain unclear parts 🔍

+4️⃣ Improve the draft 🔧

+5️⃣ Ship higher-quality code 🚀

+

+It’s like riding an e-bike instead of a regular bike—same destination, way less effort! 🚴‍♂️⚡

+

+🔨 Workflow in Action

+Step 1: Define Requirements

+Task: “Detect inventory changes and post to social media.”

+

+User Features 📋

+

+Alert when stock ≤ 10

+

+Post new arrivals to Twitter/Instagram

+

+Record price-change history

+

+Tech Specs 🛠️

+

+Language: TypeScript

+

+Workflow: n8n

+

+APIs: Twitter, Instagram

+

+Constraints ⏱️

+

+Response within 3 s

+

+Always log errors

+

+Stay under API rate limits

+

+Step 2: Craft Effective Prompts

+❌ Bad: “Create inventory system”

+✅ Good:

+

+typescript

+コピーする

+編集する

+/**

+ * Implement handleStockEvent(evt: StockEvent): Result

+ * 

+ * Requirements:

+ * 1. Input: StockEvent (see type below)

+ * 2. Logic:

+ *    - Flag alert if stock ≤ 10

+ *    - Generate SNS message on NEW_ARRIVAL

+ *    - Log history on PRICE_CHANGE

+ * 3. Output: Result object

+ *

+ * interface StockEvent {

+ *   type: 'NEW_ARRIVAL' | 'STOCK_UPDATE' | 'PRICE_CHANGE';

+ *   vehicleId: string;

+ *   currentStock?: number;

+ *   previousPrice?: number;

+ *   currentPrice?: number;

+ * }

+ */

+Clear “blueprint” = better AI output! 🏗️

+

+Step 3: Use Caude for Code Understanding

+When you need to read teammate or library code:

+

+typescript

+コピーする

+編集する

+export async function processWebhook(payload: any, signature: string): Promise<void> {

+  const hmac = crypto.createHmac('sha256', process.env.WEBHOOK_SECRET!);

+  hmac.update(JSON.stringify(payload));

+  const expectedSignature = hmac.digest('hex');

+  if (signature !== expectedSignature) throw new Error('Invalid signature');

+  const event = parseEvent(payload);

+  await eventQueue.add(event.type, event);

+}

+Prompt Caude to:

+

+Explain each line in Japanese 📝

+

+Diagram the flow 🔄

+

+Describe security role 🔒

+

+Suggest improvements 🚀

+

+Then annotate the code with comments! 🖊️

+

+Step 4: Verify & Review

+Don’t trust AI blindly. Check:

+

+✅ Error handling

+

+✅ Edge cases

+

+✅ Performance

+

+✅ Security holes

+

+✅ Style guide compliance

+

+Example Fix:

+

+typescript

+コピーする

+編集する

+// Before (buggy)

+function calculateDiscount(price: number, rate: number): number {

+  return price * rate;

+}

+

+// After (validated & rounded)

+function calculateDiscount(price: number, rate: number): number {

+  if (price < 0 || rate < 0 || rate > 1) {

+    throw new Error('Invalid input');

+  }

+  const discounted = price * (1 - rate);

+  return Math.round(discounted * 100) / 100;

+}

+📅 Sample 1-Week Sprint

+Mon: Kick-off meeting + AI drafts 🏁

+

+Tue–Wed: Revise code, integrate with Caude, write tests ✔️

+

+Thu: Docs draft by AI, edit 📝

+

+⚠️ Common Pitfalls & Tips

+Over-reliance on AI

+

+Always understand the code! 🤓

+

+Vague prompts

+

+Be specific: inputs, outputs, constraints ✍️

+

+Huge tasks

+

+Break into smaller units 🧩

+

+🎯 Key Takeaways

+AI = Assistant, you’re still in charge 👩‍💻

+

+Understand before you ship 🧠

+

+Collaborate: use freed-up time to sync with teammates 🤝

+

+Good luck—go win that contest! 🏆
\ No newline at end of file
---FILE---
@@ -0,0 +1,21 @@
+# Contributing
+
+Thank you for considering a contribution to this marketing campaign project! The guidelines below help keep our workflow smooth and consistent.
+
+## How to Contribute
+
+1. **Fork the repository** and create a new branch for your changes.
+2. **Make your edits**, keeping commits small and focused.
+3. **Run any relevant tests or n8n workflows** to verify that your changes work.
+4. **Review the integration architecture** in `Legacy_System_Integration_Architecture.md` when modifying data sync or event handling code.
+5. **Open a pull request** describing your changes and link related issues if applicable.
+
+## Style
+
+- Use clear, concise Markdown for documentation.
+- Ensure any scripts or workflows are documented in the README or related files.
+- Reference `README.md` for tips on customizing openrouter settings.
+- Consult `Legacy_System_Integration_Architecture.md` before altering integration scripts or event workflow logic.
+- Never commit confidential credentials or private user data.
+
+We appreciate your help in improving the project!
---FILE---
@@ -0,0 +1,21 @@
+MIT License
+
+Copyright (c) 2025 Japox-corporation
+
+Permission is hereby granted, free of charge, to any person obtaining a copy
+of this software and associated documentation files (the "Software"), to deal
+in the Software without restriction, including without limitation the rights
+to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
+copies of the Software, and to permit persons to whom the Software is
+furnished to do so, subject to the following conditions:
+
+The above copyright notice and this permission notice shall be included in all
+copies or substantial portions of the Software.
+
+THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
+IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
+FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
+AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
+LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
+OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
+SOFTWARE.
---FILE---
@@ -0,0 +1,1127 @@
+# Legacy System Integration Architecture
+
+```html
+<!DOCTYPE html>
+<html lang='en'>
+<head>
+    <meta charset='UTF-8'>
+    <meta name='viewport' content='width=device-width, initial-scale=1.0'>
+    <title>Legacy System Integration Architecture</title>
+    <style>
+        * {
+            margin: 0;
+            padding: 0;
+            box-sizing: border-box;
+        }
+
+        :root {
+            --primary: #6366f1;
+            --secondary: #8b5cf6;
+            --accent: #ec4899;
+            --dark: #1e293b;
+            --light: #f1f5f9;
+            --success: #10b981;
+            --warning: #f59e0b;
+            --error: #ef4444;
+            --gradient: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
+        }
+
+        body {
+            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
+            background: #0f172a;
+            color: #e2e8f0;
+            overflow-x: hidden;
+            line-height: 1.6;
+        }
+
+        /* Navigation */
+        nav {
+            position: fixed;
+            top: 0;
+            left: 0;
+            right: 0;
+            background: rgba(15, 23, 42, 0.95);
+            backdrop-filter: blur(20px);
+            z-index: 1000;
+            padding: 1rem 2rem;
+            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
+        }
+
+        .nav-content {
+            max-width: 1400px;
+            margin: 0 auto;
+            display: flex;
+            justify-content: space-between;
+            align-items: center;
+        }
+
+        .nav-title {
+            font-size: 1.5rem;
+            font-weight: 700;
+            background: var(--gradient);
+            -webkit-background-clip: text;
+            -webkit-text-fill-color: transparent;
+        }
+
+        .nav-menu {
+            display: flex;
+            gap: 2rem;
+            list-style: none;
+        }
+
+        .nav-menu a {
+            color: #94a3b8;
+            text-decoration: none;
+            transition: all 0.3s ease;
+            position: relative;
+        }
+
+        .nav-menu a:hover {
+            color: var(--primary);
+        }
+
+        .nav-menu a.active {
+            color: white;
+        }
+
+        .nav-menu a.active::after {
+            content: '';
+            position: absolute;
+            bottom: -8px;
+            left: 0;
+            right: 0;
+            height: 2px;
+            background: var(--gradient);
+        }
+
+        /* Hero Section */
+        .hero {
+            min-height: 100vh;
+            display: flex;
+            align-items: center;
+            justify-content: center;
+            position: relative;
+            padding: 4rem 2rem;
+            background: radial-gradient(ellipse at top, #1e293b 0%, #0f172a 50%);
+        }
+
+        .hero-content {
+            text-align: center;
+            max-width: 900px;
+            z-index: 2;
+        }
+
+        .hero h1 {
+            font-size: clamp(2.5rem, 6vw, 5rem);
+            font-weight: 800;
+            margin-bottom: 1.5rem;
+            background: linear-gradient(to right, #60a5fa, #c084fc, #f472b6);
+            -webkit-background-clip: text;
+            -webkit-text-fill-color: transparent;
+            animation: fadeInUp 1s ease;
+        }
+
+        .hero-subtitle {
+            font-size: 1.5rem;
+            color: #94a3b8;
+            margin-bottom: 3rem;
+            animation: fadeInUp 1s ease 0.2s both;
+        }
+
+        .hero-grid {
+            display: grid;
+            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
+            gap: 1.5rem;
+            margin-top: 4rem;
+            animation: fadeInUp 1s ease 0.4s both;
+        }
+
+        .hero-card {
+            background: rgba(30, 41, 59, 0.5);
+            border: 1px solid rgba(255, 255, 255, 0.1);
+            border-radius: 1rem;
+            padding: 2rem;
+            transition: all 0.3s ease;
+            cursor: pointer;
+        }
+
+        .hero-card:hover {
+            transform: translateY(-5px);
+            background: rgba(30, 41, 59, 0.8);
+            border-color: var(--primary);
+            box-shadow: 0 20px 40px rgba(99, 102, 241, 0.3);
+        }
+
+        .hero-card-icon {
+            font-size: 3rem;
+            margin-bottom: 1rem;
+        }
+
+        /* Sections */
+        section {
+            padding: 5rem 2rem;
+            max-width: 1400px;
+            margin: 0 auto;
+        }
+
+        .section-header {
+            text-align: center;
+            margin-bottom: 4rem;
+        }
+
+        .section-title {
+            font-size: 3rem;
+            font-weight: 700;
+            margin-bottom: 1rem;
+            background: var(--gradient);
+            -webkit-background-clip: text;
+            -webkit-text-fill-color: transparent;
+        }
+
+        .section-subtitle {
+            font-size: 1.25rem;
+            color: #94a3b8;
+        }
+
+        /* Architecture Diagram */
+        .architecture-diagram {
+            background: rgba(30, 41, 59, 0.3);
+            border: 1px solid rgba(255, 255, 255, 0.1);
+            border-radius: 1.5rem;
+            padding: 3rem;
+            margin: 2rem 0;
+            position: relative;
+            overflow: hidden;
+        }
+
+        .flow-diagram {
+            display: flex;
+            align-items: center;
+            justify-content: space-between;
+            gap: 2rem;
+            flex-wrap: wrap;
+        }
+
+        .flow-box {
+            background: rgba(99, 102, 241, 0.1);
+            border: 2px solid var(--primary);
+            border-radius: 1rem;
+            padding: 1.5rem;
+            text-align: center;
+            flex: 1;
+            min-width: 200px;
+            transition: all 0.3s ease;
+            position: relative;
+        }
+
+        .flow-box:hover {
+            transform: scale(1.05);
+            background: rgba(99, 102, 241, 0.2);
+            box-shadow: 0 10px 30px rgba(99, 102, 241, 0.4);
+        }
+
+        .flow-arrow {
+            color: var(--primary);
+            font-size: 2rem;
+        }
+
+        /* Code Blocks */
+        .code-container {
+            background: #1e293b;
+            border-radius: 1rem;
+            margin: 2rem 0;
+            overflow: hidden;
+            border: 1px solid rgba(255, 255, 255, 0.1);
+        }
+
+        .code-header {
+            background: rgba(99, 102, 241, 0.1);
+            padding: 1rem 1.5rem;
+            display: flex;
+            justify-content: space-between;
+            align-items: center;
+            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
+        }
+
+        .code-lang {
+            color: var(--primary);
+            font-weight: 600;
+        }
+
+        .code-content {
+            padding: 1.5rem;
+            overflow-x: auto;
+        }
+
+        pre {
+            color: #e2e8f0;
+            font-family: 'Monaco', 'Menlo', monospace;
+            font-size: 0.9rem;
+            line-height: 1.5;
+        }
+
+        .keyword { color: #c084fc; }
+        .string { color: #86efac; }
+        .comment { color: #64748b; }
+        .function { color: #60a5fa; }
+
+        /* Features Grid */
+        .features-grid {
+            display: grid;
+            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
+            gap: 2rem;
+            margin-top: 3rem;
+        }
+
+        .feature-card {
+            background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(139, 92, 246, 0.1) 100%);
+            border: 1px solid rgba(255, 255, 255, 0.1);
+            border-radius: 1.5rem;
+            padding: 2rem;
+            transition: all 0.3s ease;
+            position: relative;
+            overflow: hidden;
+        }
+
+        .feature-card::before {
+            content: '';
+            position: absolute;
+            top: 0;
+            left: 0;
+            right: 0;
+            height: 3px;
+            background: var(--gradient);
+            transform: scaleX(0);
+            transition: transform 0.3s ease;
+        }
+
+        .feature-card:hover::before {
+            transform: scaleX(1);
+        }
+
+        .feature-card:hover {
+            transform: translateY(-5px);
+            box-shadow: 0 20px 40px rgba(99, 102, 241, 0.2);
+        }
+
+        .feature-icon {
+            width: 60px;
+            height: 60px;
+            background: var(--gradient);
+            border-radius: 1rem;
+            display: flex;
+            align-items: center;
+            justify-content: center;
+            font-size: 1.5rem;
+            margin-bottom: 1.5rem;
+        }
+
+        .feature-title {
+            font-size: 1.5rem;
+            font-weight: 600;
+            margin-bottom: 1rem;
+        }
+
+        .feature-description {
+            color: #94a3b8;
+            line-height: 1.8;
+        }
+
+        /* Timeline */
+        .timeline {
+            position: relative;
+            padding: 2rem 0;
+        }
+
+        .timeline::before {
+            content: '';
+            position: absolute;
+            left: 50%;
+            top: 0;
+            bottom: 0;
+            width: 2px;
+            background: linear-gradient(to bottom, transparent, var(--primary), transparent);
+            transform: translateX(-50%);
+        }
+
+        .timeline-item {
+            display: flex;
+            margin-bottom: 4rem;
+            position: relative;
+        }
+
+        .timeline-item:nth-child(even) {
+            flex-direction: row-reverse;
+        }
+
+        .timeline-content {
+            flex: 1;
+            padding: 2rem;
+            background: rgba(30, 41, 59, 0.5);
+            border: 1px solid rgba(255, 255, 255, 0.1);
+            border-radius: 1rem;
+            margin: 0 2rem;
+            position: relative;
+        }
+
+        .timeline-marker {
+            position: absolute;
+            left: 50%;
+            top: 2rem;
+            width: 20px;
+            height: 20px;
+            background: var(--gradient);
+            border-radius: 50%;
+            transform: translateX(-50%);
+            z-index: 1;
+        }
+
+        .timeline-phase {
+            color: var(--primary);
+            font-weight: 600;
+            margin-bottom: 0.5rem;
+        }
+
+        .timeline-title {
+            font-size: 1.5rem;
+            font-weight: 600;
+            margin-bottom: 1rem;
+        }
+
+        /* Animations */
+        @keyframes fadeInUp {
+            from {
+                opacity: 0;
+                transform: translateY(30px);
+            }
+            to {
+                opacity: 1;
+                transform: translateY(0);
+            }
+        }
+
+        @keyframes pulse {
+            0%, 100% { transform: scale(1); }
+            50% { transform: scale(1.05); }
+        }
+
+        .pulse {
+            animation: pulse 2s infinite;
+        }
+
+        /* Interactive Elements */
+        .tab-container {
+            margin: 2rem 0;
+        }
+
+        .tab-buttons {
+            display: flex;
+            gap: 1rem;
+            margin-bottom: 2rem;
+            flex-wrap: wrap;
+        }
+
+        .tab-button {
+            padding: 0.75rem 1.5rem;
+            background: rgba(99, 102, 241, 0.1);
+            border: 2px solid transparent;
+            border-radius: 0.5rem;
+            color: #94a3b8;
+            cursor: pointer;
+            transition: all 0.3s ease;
+        }
+
+        .tab-button:hover {
+            background: rgba(99, 102, 241, 0.2);
+            color: white;
+        }
+
+        .tab-button.active {
+            background: var(--gradient);
+            color: white;
+            border-color: var(--primary);
+        }
+
+        .tab-content {
+            display: none;
+            animation: fadeInUp 0.5s ease;
+        }
+
+        .tab-content.active {
+            display: block;
+        }
+
+        /* Responsive */
+        @media (max-width: 768px) {
+            .nav-menu {
+                display: none;
+            }
+
+            .timeline::before {
+                left: 2rem;
+            }
+
+            .timeline-item {
+                flex-direction: column !important;
+            }
+
+            .timeline-marker {
+                left: 2rem;
+            }
+
+            .flow-diagram {
+                flex-direction: column;
+            }
+
+            .flow-arrow {
+                transform: rotate(90deg);
+            }
+        }
+
+        /* Scroll Reveal */
+        .reveal {
+            opacity: 0;
+            transform: translateY(30px);
+            transition: all 0.8s ease;
+        }
+
+        .reveal.active {
+            opacity: 1;
+            transform: translateY(0);
+        }
+    </style>
+</head>
+<body>
+    <!-- Navigation -->
+    <nav>
+        <div class='nav-content'>
+            <div class='nav-title'>Legacy Integration Architecture</div>
+            <ul class='nav-menu'>
+                <li><a href='#home' class='nav-link active'>Home</a></li>
+                <li><a href='#architecture' class='nav-link'>Architecture</a></li>
+                <li><a href='#implementation' class='nav-link'>Implementation</a></li>
+                <li><a href='#patterns' class='nav-link'>Patterns</a></li>
+                <li><a href='#roadmap' class='nav-link'>Roadmap</a></li>
+            </ul>
+        </div>
+    </nav>
+
+    <!-- Hero Section -->
+    <section id='home' class='hero'>
+        <div class='hero-content'>
+            <h1>Legacy System Integration</h1>
+            <p class='hero-subtitle'>Seamlessly connect legacy systems with modern DDD architectures</p>
+            
+            <div class='hero-grid'>
+                <div class='hero-card' onclick="scrollToSection('architecture')">
+                    <div class='hero-card-icon'>🏗️</div>
+                    <h3>Event-Driven Architecture</h3>
+                    <p>Asynchronous, loosely coupled systems</p>
+                </div>
+                <div class='hero-card' onclick="scrollToSection('implementation')">
+                    <div class='hero-card-icon'>🛡️</div>
+                    <h3>Anti-Corruption Layer</h3>
+                    <p>Protect domain integrity</p>
+                </div>
+                <div class='hero-card' onclick="scrollToSection('patterns')">
+                    <div class='hero-card-icon'>⚡</div>
+                    <h3>High Performance</h3>
+                    <p>Batch processing & optimization</p>
+                </div>
+                <div class='hero-card' onclick="scrollToSection('roadmap')">
+                    <div class='hero-card-icon'>🚀</div>
+                    <h3>Phased Approach</h3>
+                    <p>Incremental implementation</p>
+                </div>
+            </div>
+        </div>
+    </section>
+
+    <!-- Architecture Overview -->
+    <section id='architecture' class='reveal'>
+        <div class='section-header'>
+            <h2 class='section-title'>Architecture Overview</h2>
+            <p class='section-subtitle'>Event-driven integration with domain protection</p>
+        </div>
+
+        <div class='architecture-diagram'>
+            <h3 style='text-align: center; margin-bottom: 2rem;'>High-Level Event Flow</h3>
+            <div class='flow-diagram'>
+                <div class='flow-box'>
+                    <h4>Legacy System</h4>
+                    <p>ERP, CRM, etc.</p>
+                </div>
+                <span class='flow-arrow'>→</span>
+                <div class='flow-box'>
+                    <h4>Event Publisher</h4>
+                    <p>Transform & Publish</p>
+                </div>
+                <span class='flow-arrow'>→</span>
+                <div class='flow-box pulse'>
+                    <h4>Event Bus</h4>
+                    <p>Message Broker</p>
+                </div>
+                <span class='flow-arrow'>→</span>
+                <div class='flow-box'>
+                    <h4>ACL</h4>
+                    <p>Anti-Corruption Layer</p>
+                </div>
+                <span class='flow-arrow'>→</span>
+                <div class='flow-box'>
+                    <h4>Domain</h4>
+                    <p>DDD Systems</p>
+                </div>
+            </div>
+        </div>
+
+        <div class='features-grid'>
+            <div class='feature-card'>
+                <div class='feature-icon'>🔗</div>
+                <h3 class='feature-title'>Loose Coupling</h3>
+                <p class='feature-description'>Systems remain independent with no direct dependencies. Changes in one system don't cascade to others.</p>
+            </div>
+            <div class='feature-card'>
+                <div class='feature-icon'>⏱️</div>
+                <h3 class='feature-title'>Asynchronous Processing</h3>
+                <p class='feature-description'>Legacy operations continue without waiting for downstream processing, ensuring high availability.</p>
+            </div>
+            <div class='feature-card'>
+                <div class='feature-icon'>🔒</div>
+                <h3 class='feature-title'>Event Immutability</h3>
+                <p class='feature-description'>Published events are never modified, providing a reliable audit trail and enabling replay.</p>
+            </div>
+            <div class='feature-card'>
+                <div class='feature-icon'>🔄</div>
+                <h3 class='feature-title'>Idempotency</h3>
+                <p class='feature-description'>Processing the same event multiple times produces identical results, ensuring reliability.</p>
+            </div>
+        </div>
+    </section>
+
+    <!-- Implementation Details -->
+    <section id='implementation' class='reveal'>
+        <div class='section-header'>
+            <h2 class='section-title'>Implementation Details</h2>
+            <p class='section-subtitle'>Code examples and patterns for production-ready integration</p>
+        </div>
+
+        <div class='tab-container'>
+            <div class='tab-buttons'>
+                <button class='tab-button active' onclick="showTab('event-structure')">Event Structure</button>
+                <button class='tab-button' onclick="showTab('acl-implementation')">ACL Implementation</button>
+                <button class='tab-button' onclick="showTab('event-handler')">Event Handler</button>
+                <button class='tab-button' onclick="showTab('error-handling')">Error Handling</button>
+            </div>
+
+            <div id='event-structure' class='tab-content active'>
+                <div class='code-container'>
+                    <div class='code-header'>
+                        <span class='code-lang'>TypeScript</span>
+                        <span>Legacy Event Structure</span>
+                    </div>
+                    <div class='code-content'>
+                        <pre><span class='keyword'>interface</span> <span class='function'>LegacyInventoryEvent</span> {
+  <span class='comment'>// Event metadata</span>
+  eventId: <span class='keyword'>string</span>;
+  eventType: <span class='string'>'INVENTORY_CREATED'</span> | <span class='string'>'INVENTORY_UPDATED'</span>;
+  timestamp: <span class='keyword'>Date</span>;
+  source: {
+    system: <span class='keyword'>string</span>;
+    version: <span class='keyword'>string</span>;
+  };
+  
+  <span class='comment'>// Payload with legacy data</span>
+  payload: {
+    itemCode: <span class='keyword'>string</span>;
+    itemType: <span class='keyword'>string</span>;
+    quantity: <span class='keyword'>number</span>;
+    location: {
+      warehouseCode: <span class='keyword'>string</span>;
+      section: <span class='keyword'>string</span>;
+    };
+    attributes: Record<<span class='keyword'>string</span>, <span class='keyword'>any</span>>;
+  };
+}</pre>
+                    </div>
+                </div>
+            </div>
+
+            <div id='acl-implementation' class='tab-content'>
+                <div class='code-container'>
+                    <div class='code-header'>
+                        <span class='code-lang'>TypeScript</span>
+                        <span>Anti-Corruption Layer</span>
+                    </div>
+                    <div class='code-content'>
+                        <pre><span class='keyword'>export class</span> <span class='function'>JapoxInventoryACL</span> {
+  <span class='keyword'>async</span> <span class='function'>translateInventoryEvent</span>(event: LegacyInventoryEvent) {
+    <span class='comment'>// Validate and normalize VIN</span>
+    <span class='keyword'>const</span> vin = <span class='keyword'>this</span>.validateAndNormalizeVIN(event.payload.attributes.vin);
+    
+    <span class='comment'>// Map legacy codes to domain IDs</span>
+    <span class='keyword'>const</span> dealer = <span class='keyword'>await this</span>.dealerRepository.findByLegacyCode(
+      event.payload.attributes.dealerCode
+    );
+    
+    <span class='comment'>// Convert units (miles to kilometers)</span>
+    <span class='keyword'>const</span> mileageInKm = <span class='keyword'>this</span>.conversionService.milesToKilometers(
+      event.payload.attributes.odometer
+    );
+    
+    <span class='comment'>// Return clean domain command</span>
+    <span class='keyword'>return</span> {
+      vin,
+      mileage: mileageInKm,
+      dealerId: dealer.id,
+      registrationType: <span class='string'>'SIMPLIFIED'</span>
+    };
+  }
+}</pre>
+                    </div>
+                </div>
+            </div>
+
+            <div id='event-handler' class='tab-content'>
+                <div class='code-container'>
+                    <div class='code-header'>
+                        <span class='code-lang'>TypeScript</span>
+                        <span>Event Handler with Idempotency</span>
+                    </div>
+                    <div class='code-content'>
+                        <pre><span class='keyword'>export class</span> <span class='function'>JapoxInventoryEventHandler</span> {
+  <span class='keyword'>async</span> <span class='function'>handleInventoryEvent</span>(event: LegacyInventoryEvent) {
+    <span class='comment'>// Idempotency check</span>
+    <span class='keyword'>if</span> (<span class='keyword'>await this</span>.eventStore.exists(event.eventId)) {
+      <span class='keyword'>return</span>; <span class='comment'>// Already processed</span>
+    }
+    
+    <span class='comment'>// Transform through ACL</span>
+    <span class='keyword'>const</span> command = <span class='keyword'>await this</span>.acl.translateInventoryEvent(event);
+    
+    <span class='comment'>// Execute domain logic</span>
+    <span class='keyword'>const</span> vehicle = <span class='keyword'>await this</span>.registerVehicle(command);
+    
+    <span class='comment'>// Trigger async assessment</span>
+    <span class='keyword'>await this</span>.triggerPriceAssessment(vehicle);
+    
+    <span class='comment'>// Mark as processed</span>
+    <span class='keyword'>await this</span>.eventStore.markAsProcessed(event.eventId);
+  }
+}</pre>
+                    </div>
+                </div>
+            </div>
+
+            <div id='error-handling' class='tab-content'>
+                <div class='code-container'>
+                    <div class='code-header'>
+                        <span class='code-lang'>TypeScript</span>
+                        <span>Dead Letter Queue with Retry</span>
+                    </div>
+                    <div class='code-content'>
+                        <pre><span class='keyword'>export class</span> <span class='function'>DeadLetterQueueManager</span> {
+  <span class='keyword'>async</span> <span class='function'>retryFailedEvent</span>(dlqEntryId: <span class='keyword'>string</span>) {
+    <span class='keyword'>const</span> entry = <span class='keyword'>await this</span>.dlqRepository.findById(dlqEntryId);
+    
+    <span class='comment'>// Check retry limit</span>
+    <span class='keyword'>if</span> (entry.retryCount >= entry.maxRetries) {
+      <span class='keyword'>await this</span>.markAsPermanentFailure(entry);
+      <span class='keyword'>return</span>;
+    }
+    
+    <span class='keyword'>try</span> {
+      <span class='comment'>// Retry with appropriate handler</span>
+      <span class='keyword'>await</span> handler.handleInventoryEvent(entry.originalEvent);
+      <span class='keyword'>await this</span>.dlqRepository.delete(dlqEntryId);
+    } <span class='keyword'>catch</span> (error) {
+      <span class='comment'>// Exponential backoff</span>
+      <span class='keyword'>const</span> delay = Math.pow(2, entry.retryCount) * 1000;
+      <span class='keyword'>await this</span>.scheduleRetry(entry, delay);
+    }
+  }
+}</pre>
+                    </div>
+                </div>
+            </div>
+        </div>
+    </section>
+
+    <!-- Advanced Patterns -->
+    <section id='patterns' class='reveal'>
+        <div class='section-header'>
+            <h2 class='section-title'>Advanced Patterns</h2>
+            <p class='section-subtitle'>Performance optimization and scalability techniques</p>
+        </div>
+
+        <div class='features-grid'>
+            <div class='feature-card'>
+                <div class='feature-icon'>📦</div>
+                <h3 class='feature-title'>Batch Processing</h3>
+                <p class='feature-description'>Process events in batches for improved throughput. Intelligent buffering with configurable batch sizes and time limits.</p>
+            </div>
+            <div class='feature-card'>
+                <div class='feature-icon'>🏊</div>
+                <h3 class='feature-title'>Connection Pooling</h3>
+                <p class='feature-description'>Reuse database and message broker connections. Automatic health checks and connection recycling.</p>
+            </div>
+            <div class='feature-card'>
+                <div class='feature-icon'>💾</div>
+                <h3 class='feature-title'>Smart Caching</h3>
+                <p class='feature-description'>Cache frequently accessed mappings and lookups. LRU eviction with configurable TTL.</p>
+            </div>
+            <div class='feature-card'>
+                <div class='feature-icon'>📊</div>
+                <h3 class='feature-title'>Monitoring & Metrics</h3>
+                <p class='feature-description'>Real-time processing metrics and anomaly detection. Automatic alerting for failures and slowdowns.</p>
+            </div>
+            <div class='feature-card'>
+                <div class='feature-icon'>🔄</div>
+                <h3 class='feature-title'>Circuit Breaker</h3>
+                <p class='feature-description'>Prevent cascading failures with automatic circuit breaking. Graceful degradation during outages.</p>
+            </div>
+            <div class='feature-card'>
+                <div class='feature-icon'>🎯</div>
+                <h3 class='feature-title'>Event Sourcing</h3>
+                <p class='feature-description'>Complete audit trail of all events. Enable replay and debugging capabilities.</p>
+            </div>
+        </div>
+    </section>
+
+    <!-- Implementation Roadmap -->
+    <section id='roadmap' class='reveal'>
+        <div class='section-header'>
+            <h2 class='section-title'>Implementation Roadmap</h2>
+            <p class='section-subtitle'>Phased approach for risk mitigation</p>
+        </div>
+
+        <div class='timeline'>
+            <div class='timeline-item'>
+                <div class='timeline-marker'></div>
+                <div class='timeline-content'>
+                    <div class='timeline-phase'>Phase 1 (Weeks 1-4)</div>
+                    <h3 class='timeline-title'>Read-Only Integration</h3>
+                    <ul>
+                        <li>Implement event consumption from legacy system</li>
+                        <li>Build Anti-Corruption Layer for data translation</li>
+                        <li>Create domain models in DDD systems</li>
+                        <li>Set up monitoring and alerting</li>
+                    </ul>
+                </div>
+            </div>
+
+            <div class='timeline-item'>
+                <div class='timeline-marker'></div>
+                <div class='timeline-content'>
+                    <div class='timeline-phase'>Phase 2 (Weeks 5-8)</div>
+                    <h3 class='timeline-title'>Bidirectional Sync</h3>
+                    <ul>
+                        <li>Implement reverse synchronization for inventory</li>
+                        <li>Add conflict resolution mechanisms</li>
+                        <li>Enhance error handling and recovery</li>
+                        <li>Performance testing and optimization</li>
+                    </ul>
+                </div>
+            </div>
+
+            <div class='timeline-item'>
+                <div class='timeline-marker'></div>
+                <div class='timeline-content'>
+                    <div class='timeline-phase'>Phase 3 (Weeks 9-12)</div>
+                    <h3 class='timeline-title'>Full Integration</h3>
+                    <ul>
+                        <li>Enable all data types for bidirectional sync</li>
+                        <li>Implement advanced features (caching, batching)</li>
+                        <li>Comprehensive integration testing</li>
+                        <li>Production deployment with gradual rollout</li>
+                    </ul>
+                </div>
+            </div>
+        </div>
+    </section>
+
+    <!-- Best Practices -->
+    <section id='practices' class='reveal'>
+        <div class='section-header'>
+            <h2 class='section-title'>Best Practices & Pitfalls</h2>
+            <p class='section-subtitle'>Learn from experience to avoid common mistakes</p>
+        </div>
+
+        <div class='architecture-diagram'>
+            <h3 style='color: var(--success); margin-bottom: 2rem;'>✅ Best Practices</h3>
+            <div class='features-grid' style='margin-bottom: 3rem;'>
+                <div class='feature-card' style='border-color: var(--success);'>
+                    <h4>Keep Events Simple</h4>
+                    <p>Events should contain minimal data - just enough to trigger necessary actions</p>
+                </div>
+                <div class='feature-card' style='border-color: var(--success);'>
+                    <h4>Version Everything</h4>
+                    <p>Both events and APIs need versioning for backward compatibility</p>
+                </div>
+                <div class='feature-card' style='border-color: var(--success);'>
+                    <h4>Monitor Continuously</h4>
+                    <p>Set up comprehensive monitoring before going to production</p>
+                </div>
+                <div class='feature-card' style='border-color: var(--success);'>
+                    <h4>Plan for Failure</h4>
+                    <p>Every component should handle failures gracefully</p>
+                </div>
+            </div>
+
+            <h3 style='color: var(--error); margin-bottom: 2rem;'>❌ Common Pitfalls</h3>
+            <div class='features-grid'>
+                <div class='feature-card' style='border-color: var(--error);'>
+                    <h4>Tight Coupling</h4>
+                    <p>Don't let legacy system details leak into your domain</p>
+                </div>
+                <div class='feature-card' style='border-color: var(--error);'>
+                    <h4>Synchronous Processing</h4>
+                    <p>Always prefer async to avoid blocking</p>
+                </div>
+                <div class='feature-card' style='border-color: var(--error);'>
+                    <h4>Missing Idempotency</h4>
+                    <p>Ensure events can be processed multiple times safely</p>
+                </div>
+                <div class='feature-card' style='border-color: var(--error);'>
+                    <h4>Performance Afterthought</h4>
+                    <p>Design for performance from the beginning</p>
+                </div>
+            </div>
+        </div>
+    </section>
+
+    <!-- Interactive Demo -->
+    <section id='demo' class='reveal'>
+        <div class='section-header'>
+            <h2 class='section-title'>Interactive Event Flow</h2>
+            <p class='section-subtitle'>See how events flow through the system</p>
+        </div>
+
+        <div class='architecture-diagram'>
+            <div id='demo-container' style='text-align: center; padding: 2rem;'>
+                <button onclick='startDemo()' style='padding: 1rem 2rem; background: var(--gradient); border: none; border-radius: 0.5rem; color: white; font-size: 1.1rem; cursor: pointer; margin-bottom: 2rem;'>
+                    Start Event Flow Demo
+                </button>
+                
+                <div id='demo-flow' style='display: none;'>
+                    <div class='flow-diagram' style='justify-content: center;'>
+                        <div class='flow-box' id='demo-legacy' style='opacity: 0.3;'>
+                            <h4>Legacy ERP</h4>
+                            <p id='demo-legacy-status'>Waiting...</p>
+                        </div>
+                        <span class='flow-arrow'>→</span>
+                        <div class='flow-box' id='demo-publisher' style='opacity: 0.3;'>
+                            <h4>Publisher</h4>
+                            <p id='demo-publisher-status'>Waiting...</p>
+                        </div>
+                        <span class='flow-arrow'>→</span>
+                        <div class='flow-box' id='demo-bus' style='opacity: 0.3;'>
+                            <h4>Event Bus</h4>
+                            <p id='demo-bus-status'>Waiting...</p>
+                        </div>
+                        <span class='flow-arrow'>→</span>
+                        <div class='flow-box' id='demo-acl' style='opacity: 0.3;'>
+                            <h4>ACL</h4>
+                            <p id='demo-acl-status'>Waiting...</p>
+                        </div>
+                        <span class='flow-arrow'>→</span>
+                        <div class='flow-box' id='demo-domain' style='opacity: 0.3;'>
+                            <h4>Domain</h4>
+                            <p id='demo-domain-status'>Waiting...</p>
+                        </div>
+                    </div>
+                    
+                    <div id='demo-log' style='margin-top: 2rem; text-align: left; background: rgba(30, 41, 59, 0.5); border-radius: 1rem; padding: 1.5rem; display: none;'>
+                        <h4 style='margin-bottom: 1rem;'>Event Log:</h4>
+                        <div id='demo-log-content' style='font-family: monospace; font-size: 0.9rem; line-height: 1.6;'></div>
+                    </div>
+                </div>
+            </div>
+        </div>
+    </section>
+
+    <script>
+        // Smooth scrolling
+        function scrollToSection(sectionId) {
+            const section = document.getElementById(sectionId);
+            section.scrollIntoView({ behavior: 'smooth' });
+        }
+
+        // Navigation active state
+        const sections = document.querySelectorAll('section');
+        const navLinks = document.querySelectorAll('.nav-link');
+
+        window.addEventListener('scroll', () => {
+            let current = '';
+            sections.forEach(section => {
+                const sectionTop = section.offsetTop;
+                const sectionHeight = section.clientHeight;
+                if (scrollY >= sectionTop - 100) {
+                    current = section.getAttribute('id');
+                }
+            });
+
+            navLinks.forEach(link => {
+                link.classList.remove('active');
+                if (link.getAttribute('href').slice(1) === current) {
+                    link.classList.add('active');
+                }
+            });
+        });
+
+        // Tab functionality
+        function showTab(tabId) {
+            const buttons = document.querySelectorAll('.tab-button');
+            const contents = document.querySelectorAll('.tab-content');
+            
+            buttons.forEach(btn => btn.classList.remove('active'));
+            contents.forEach(content => content.classList.remove('active'));
+            
+            event.target.classList.add('active');
+            document.getElementById(tabId).classList.add('active');
+        }
+
+        // Reveal on scroll
+        const reveals = document.querySelectorAll('.reveal');
+        
+        function checkReveal() {
+            reveals.forEach(element => {
+                const windowHeight = window.innerHeight;
+                const elementTop = element.getBoundingClientRect().top;
+                const elementVisible = 150;
+                
+                if (elementTop < windowHeight - elementVisible) {
+                    element.classList.add('active');
+                }
+            });
+        }
+
+        window.addEventListener('scroll', checkReveal);
+        checkReveal(); // Check on load
+
+        // Interactive Demo
+        async function startDemo() {
+            const button = event.target;
+            button.style.display = 'none';
+            document.getElementById('demo-flow').style.display = 'block';
+            document.getElementById('demo-log').style.display = 'block';
+            
+            const steps = [
+                {
+                    id: 'demo-legacy',
+                    status: 'Generating event...',
+                    log: '📤 Legacy ERP: Vehicle inventory event created
+   EventID: 550e8400-e29b-41d4-a716
+   Type: INVENTORY_CREATED
+   ItemCode: VH2024001234'
+                },
+                {
+                    id: 'demo-publisher',
+                    status: 'Publishing...',
+                    log: '
+🔄 Publisher: Transforming legacy format to standard event
+   Added metadata and timestamps
+   Validated required fields'
+                },
+                {
+                    id: 'demo-bus',
+                    status: 'Routing...',
+                    log: '
+📨 Event Bus: Message received and queued
+   Topic: inventory.events
+   Subscribers: 2 (JAPOX, Marketing)'
+                },
+                {
+                    id: 'demo-acl',
+                    status: 'Translating...',
+                    log: '
+🛡️ ACL: Translating to domain language
+   VIN normalized: JH4KA7650PC123456
+   Odometer: 45000 miles → 72420 km
+   Dealer mapped: DLR-001 → dealer-uuid-123'
+                },
+                {
+                    id: 'demo-domain',
+                    status: 'Processing...',
+                    log: '
+✅ Domain: Vehicle registered successfully
+   Created: Vehicle aggregate
+   Published: VehicleSimplifiedRegisteredEvent
+   Triggered: Async price assessment'
+                }
+            ];
+            
+            const logContent = document.getElementById('demo-log-content');
+            logContent.innerHTML = '';
+            
+            for (const step of steps) {
+                const element = document.getElementById(step.id);
+                element.style.opacity = '1';
+                element.style.background = 'rgba(99, 102, 241, 0.2)';
+                element.style.transform = 'scale(1.05)';
+                document.getElementById(step.id + '-status').textContent = step.status;
+                
+                // Add to log with typing effect
+                const lines = step.log.split('
+');
+                for (const line of lines) {
+                    await typeText(logContent, line + '
+', 20);
+                }
+                
+                await sleep(800);
+                
+                element.style.transform = 'scale(1)';
+                document.getElementById(step.id + '-status').textContent = 'Complete ✓';
+            }
+            
+            // Show completion
+            setTimeout(() => {
+                logContent.innerHTML += '
+🎉 <span style="color: var(--success);">Event processing completed successfully!</span>';
+                button.style.display = 'inline-block';
+                button.textContent = 'Run Demo Again';
+            }, 1000);
+        }
+        
+        function sleep(ms) {
+            return new Promise(resolve => setTimeout(resolve, ms));
+        }
+        
+        async function typeText(element, text, speed) {
+            const chars = text.split('');
+            for (const char of chars) {
+                element.innerHTML += char;
+                await sleep(speed);
+            }
+        }
+
+        // Add some particle effects for visual appeal
+        function createParticle() {
+            const particle = document.createElement('div');
+            particle.style.position = 'fixed';
+            particle.style.width = '4px';
+            particle.style.height = '4px';
+            particle.style.background = 'var(--primary)';
+            particle.style.borderRadius = '50%';
+            particle.style.pointerEvents = 'none';
+            particle.style.opacity = '0.6';
+            particle.style.left = Math.random() * window.innerWidth + 'px';
+            particle.style.top = '-10px';
+            document.body.appendChild(particle);
+            
+            const duration = Math.random() * 3000 + 2000;
+            particle.animate([
+                { transform: 'translateY(0) scale(1)', opacity: 0.6 },
+                { transform: `translateY(${window.innerHeight + 10}px) scale(0)`, opacity: 0 }
+            ], {
+                duration: duration,
+                easing: 'linear'
+            }).onfinish = () => particle.remove();
+        }
+        
+        // Create particles occasionally
+        setInterval(createParticle, 500);
+    </script>
+</body>
+</html>
+```
---FILE---
@@ -1,246 +1,46 @@
-# Notus NextJS <a href="https://twitter.com/intent/tweet?url=https%3A%2F%2Fdemos.creative-tim.com%2Fnotus-nextjs%2F&text=Start%20your%20development%20with%20a%20Free%20Tailwind%20CSS%20and%20NextJS%20UI%20Kit%20and%20Admin.%20Let%20Notus%20NextJS%20amaze%20you%20with%20its%20cool%20features%20and%20build%20tools%20and%20get%20your%20project%20to%20a%20whole%20new%20level." target="_blank">![Tweet](https://img.shields.io/twitter/url/http/shields.io.svg?style=social&logo=twitter)</a>
+# AI Marketing Campaign
 
-![version](https://img.shields.io/badge/version-1.1.0-blue.svg) ![license](https://img.shields.io/badge/license-MIT-blue.svg) <a href="https://github.com/creativetimofficial/notus-nextjs/issues?q=is%3Aopen+is%3Aissue" target="_blank">![GitHub issues open](https://img.shields.io/github/issues/creativetimofficial/notus-nextjs.svg)</a> <a href="https://github.com/creativetimofficial/notus-nextjs/issues?q=is%3Aissue+is%3Aclosed" target="_blank">![GitHub issues closed](https://img.shields.io/github/issues-closed-raw/creativetimofficial/notus-nextjs.svg)</a> <a href="https://gitter.im/creative-tim-general/Lobby" target="_blank">![Join the chat at https://gitter.im/NIT-dgp/General](https://badges.gitter.im/NIT-dgp/General.svg)</a> <a href="https://discord.gg/E4aHAQy" target="_blank">![Chat](https://img.shields.io/badge/chat-on%20discord-7289da.svg)</a>
+This project manages a marketing campaign targeting **JDM car enthusiasts** in the U.S. market. We automate content distribution across **TikTok**, **Instagram**, and **Google Ads** using workflow tools like **openrouter** and **n8n**. The website itself is built on top of [Notus NextJS](https://github.com/creativetimofficial/notus-nextjs) and has been customized for our campaign.
 
-![Notus NextJS](https://github.com/creativetimofficial/public-assets/blob/master/notus-nextjs/notus-nextjs.jpg?raw=true)
+## Repository Structure
 
-### A beautiful UI Kit and Admin for Tailwind CSS and NextJS.
+ - `AGENTS.md` – instructions for automated agents running campaign tasks.
+ - `scripts/` – optional automation scripts.
+ - `Legacy_System_Integration_Architecture.md` – event-driven approach for connecting legacy inventory systems.
 
-Start your development with a Free Tailwind CSS and NextJS UI Kit and Admin. Let Notus NextJS amaze you with its cool features and build tools and get your project to a whole new level.
+## Requirements
 
-Notus NextJS is Free and Open Source. It features multiple HTML and NextJS elements and it comes with dynamic components for NextJS.
+- [openrouter](https://openrouter.ai/) for AI-powered routing.
+- [n8n](https://n8n.io/) to orchestrate workflows.
 
-It is based on [Tailwind Starter Kit](https://www.creative-tim.com/learning-lab/tailwind-starter-kit/presentation?ref=nnjs-github-readme) by Creative Tim, and it is build with both presentation pages, and pages for an admin dashboard.
+## Getting Started
 
-Speed up your web development with a beautiful product made by <a href="https://creative-tim.com/" target="_blank">Creative Tim </a>.
-If you like bright and fresh colors, you will love this Free Tailwind CSS Template! It features a huge number of components that can help you create amazing websites.
+1. Clone this repository.
+2. Review the agent instructions in [`AGENTS.md`](AGENTS.md).
+3. Read [`Legacy_System_Integration_Architecture.md`](Legacy_System_Integration_Architecture.md) for details on integrating legacy inventory data.
+4. Customize campaign assets under `assets/` (create the folder if necessary).
+5. Use n8n to run the workflows that publish to TikTok, Instagram, and Google Ads.
 
-### Get Started
+## Automation
 
-- Install NodeJS **LTS** version from <a href="https://nodejs.org/en/?ref=creativetim">NodeJs Official Page</a>
-- Download the product on this page
-- Unzip the downloaded file to a folder in your computer
-- Open Terminal
-- Go to your file project (where you’ve unzipped the product)
-- (If you are on a linux based terminal) Simply run `npm run install:clean`
-- (If not) Run in terminal `npm install`
-- (If not) Run in terminal `npm run build:tailwind` (each time you add a new class, a class that does not exist in `src/assets/styles/tailwind.css`, you will need to run this command)
-- (If not) Run in terminal `npm run dev`
-- Navigate to https://localhost:3000
-- Check more about [Tailwind CSS](https://tailwindcss.com/?ref=creativetim)
+Integrate `openrouter` within your n8n workflows to generate captions and ad copy automatically. Adjust the prompt parameters to fit the brand voice and note when a post should be ephemeral (for example, limited-time TikTok videos).
 
-### Pages
+To customize which AI model is used, set environment variables recognized by openrouter in your n8n execution environment.
 
-If you want to get inspiration or just show something directly to your clients,
-you can jump start your development with our pre-built example pages. You will be able
-to quickly set up the basic structure for your web project.
+## Project History
 
-Here are all the page from the project:
-- [Presentation](https://demos.creative-tim.com/notus-nextjs/?ref=nnjs-github-readme)
-- Admin Samples
-  - [Dashboard](https://demos.creative-tim.com/notus-nextjs/admin/dashboard?ref=nnjs-github-readme)
-  - [Settings](https://demos.creative-tim.com/notus-nextjs/admin/settings?ref=nnjs-github-readme)
-  - [Tables](https://demos.creative-tim.com/notus-nextjs/admin/tables?ref=nnjs-github-readme)
-  - [Maps](https://demos.creative-tim.com/notus-nextjs/admin/maps?ref=nnjs-github-readme)
-- Authentication Samples
-  - [Login](https://demos.creative-tim.com/notus-nextjs/auth/login?ref=nnjs-github-readme)
-  - [Register](https://demos.creative-tim.com/notus-nextjs/auth/register?ref=nnjs-github-readme)
-- Presentation Samples
-  - [Landing](https://demos.creative-tim.com/notus-nextjs/landing?ref=nnjs-github-readme)
-  - [Profile](https://demos.creative-tim.com/notus-nextjs/profile?ref=nnjs-github-readme)
+Recent updates have focused on improving the look and feel of the site:
 
-
-### Fully Coded Components
-
-Notus NextJS is built with over frontend 120 components, giving you the freedom of choosing and combining. All components can take variations in colors, that you can easily modify using Tailwind CSS classes (NOTE: each time you add a new class, a class that does not exist in `src/assets/styles/tailwind.css`, you will need to compile again tailwind).
-
-You will save a lot of time going from prototyping to full-functional code, because all elements are implemented.
-This Free Tailwind CSS Template is coming with prebuilt examples, so the development process is seamless, switching from our pages to the real website is very easy to be done.
-
-Every element has multiple states for colors, styles, hover, focus, that you can easily access and use.
-
-
-### CSS Components
-
-Notus NextJS comes with 120 Fully Coded CSS elements, such as [Alerts](https://www.creative-tim.com/learning-lab/tailwind/nextjs/alerts/notus?ref=nnjs-github-readme), [Buttons](https://www.creative-tim.com/learning-lab/tailwind/nextjs/buttons/notus?ref=nnjs-github-readme), [Inputs](https://www.creative-tim.com/learning-lab/tailwind/nextjs/inputs/notus?ref=nnjs-github-readme) and many more.
-
-Please [check all of them here](https://www.creative-tim.com/learning-lab/tailwind/nextjs/alerts/notus?ref=nnjs-github-readme).
-
-### NextJS Components
-
-We also feature the following 18 dynamic components:
-- [Alerts](https://www.creative-tim.com/learning-lab/tailwind/nextjs/alerts/notus?ref=nnjs-github-readme)
-- [Popper for Menus](https://www.creative-tim.com/learning-lab/tailwind/nextjs/dropdowns/notus?ref=nnjs-github-readme)
-- [Menus](https://www.creative-tim.com/learning-lab/tailwind/nextjs/menus/notus?ref=nnjs-github-readme)
-- [Modals](https://www.creative-tim.com/learning-lab/tailwind/nextjs/modals/notus?ref=nnjs-github-readme)
-- [Navbars](https://www.creative-tim.com/learning-lab/tailwind/nextjs/navbar/notus?ref=nnjs-github-readme)
-- [Popper for popover content](https://www.creative-tim.com/learning-lab/tailwind/nextjs/popovers/notus?ref=nnjs-github-readme)
-- [Tabs](https://www.creative-tim.com/learning-lab/tailwind/nextjs/tabs/notus?ref=nnjs-github-readme)
-- [Popper for tooltips content](https://www.creative-tim.com/learning-lab/tailwind/nextjs/tooltips/notus?ref=nnjs-github-readme)
-
-
-## Table of Contents
-
-* [Versions](#versions)
-* [Documentation](#documentation)
-* [Quick Start](#quick-start)
-* [Deploy](#deploy)
-* [Files and folders](#files-and-folders)
-* [Browser Support](#browser-support)
-* [Reporting Issues](#reporting-issues)
-* [Licensing](#licensing)
-* [Useful Links](#useful-links)
-* [Resources](#resources)
-
-## Versions
-
-[<img src="https://github.com/creativetimofficial/public-assets/blob/master/logos/angular.jpg?raw=true" width="60" height="60" />](https://www.creative-tim.com/product/notus-angular?ref=nnjs-github-readme)[<img src="https://github.com/creativetimofficial/public-assets/blob/master/logos/js.png?raw=true" width="60" height="60" />](https://www.creative-tim.com/product/notus-js?ref=nnjs-github-readme)[<img src="https://github.com/creativetimofficial/public-assets/blob/master/logos/nextjs.jpg?raw=true" width="60" height="60" />](https://www.creative-tim.com/product/notus-nextjs?ref=nnjs-github-readme)[<img src="https://github.com/creativetimofficial/public-assets/blob/master/logos/react.jpg?raw=true" width="60" height="60" />](https://www.creative-tim.com/product/notus-react?ref=nnjs-github-readme)[<img src="https://github.com/creativetimofficial/public-assets/blob/master/logos/svelte.jpg?raw=true" width="60" height="60" />](https://www.creative-tim.com/product/notus-svelte?ref=nnjs-github-readme)[<img src="https://github.com/creativetimofficial/public-assets/blob/master/logos/vue.jpg?raw=true" width="60" height="60" />](https://www.creative-tim.com/product/vue-notus?ref=nnjs-github-readme)
-
-
-| Angular | JavaScript / HTML | NextJS | React | Svelte | VueJS |
-| :---: | :---: | :---: | :---: | :---: | :---: |
-| [![Notus Angular](https://github.com/creativetimofficial/public-assets/blob/master/notus-angular/notus-angular.jpg?raw=true)](https://www.creative-tim.com/product/notus-angular?ref=nnjs-github-readme)  | [![Notus JS](https://github.com/creativetimofficial/public-assets/blob/master/notus-js/notus-js.jpg?raw=true)](https://www.creative-tim.com/product/notus-js?ref=nnjs-github-readme)  | [![Notus NextJS](https://github.com/creativetimofficial/public-assets/blob/master/notus-nextjs/notus-nextjs.jpg?raw=true)](https://www.creative-tim.com/product/notus-nextjs?ref=nnjs-github-readme)  | [![Notus React](https://github.com/creativetimofficial/public-assets/blob/master/notus-react/notus-react.jpg?raw=true)](https://www.creative-tim.com/product/notus-react?ref=nnjs-github-readme)  | [![Notus Svelte](https://github.com/creativetimofficial/public-assets/blob/master/notus-svelte/notus-svelte.jpg?raw=true)](https://www.creative-tim.com/product/notus-svelte?ref=nnjs-github-readme)  | [![Vue Notus](https://github.com/creativetimofficial/public-assets/blob/master/vue-notus/vue-notus.jpg?raw=true)](https://www.creative-tim.com/product/vue-notus?ref=nnjs-github-readme)
-
-## Documentation
-The documentation for the Notus NextJS is hosted at our <a href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/overview/notus?ref=nnjs-readme" target="_blank">website</a>.
-
-## Quick start
-
-- <a href="https://www.creative-tim.com/product/notus-nextjs?ref=nnjs-github-readme" target="_blank">Download from Creative Tim</a>.
-- <a href="https://github.com/creativetimofficial/notus-nextjs" target="_blank">Check it on Github</a>.
-
-## Deploy
-:rocket: You can deploy your own version of the template to Genezio with one click:
-
-[![Deploy to Genezio](https://raw.githubusercontent.com/Genez-io/graphics/main/svg/deploy-button.svg)](https://app.genez.io/start/deploy?repository=https://github.com/creativetimofficial/notus-nextjs&utm_source=github&utm_medium=referral&utm_campaign=github-creativetim&utm_term=deploy-project&utm_content=button-head)
-
-## Files and Folder
-
-This is the project structure that you will get upon the download:
-```
-notus-nextjs
-.
-├── CHANGELOG.md
-├── ISSUE_TEMPLATE.md
-├── LICENSE.md
-├── README.md
-├── assets
-│   ├── img
-│   │   ├── brand
-│   │   │   └── favicon.ico
-│   │   ├── github.svg
-│   │   └── google.svg
-│   └── styles
-│       ├── index.css
-│       └── tailwind.css
-├── components
-│   ├── Cards
-│   │   ├── CardBarChart.js
-│   │   ├── CardLineChart.js
-│   │   ├── CardPageVisits.js
-│   │   ├── CardProfile.js
-│   │   ├── CardSettings.js
-│   │   ├── CardSocialTraffic.js
-│   │   ├── CardStats.js
-│   │   └── CardTable.js
-│   ├── Dropdowns
-│   │   ├── IndexDropdown.js
-│   │   ├── NotificationDropdown.js
-│   │   ├── PagesDropdown.js
-│   │   ├── TableDropdown.js
-│   │   └── UserDropdown.js
-│   ├── Footers
-│   │   ├── Footer.js
-│   │   ├── FooterAdmin.js
-│   │   └── FooterSmall.js
-│   ├── Headers
-│   │   └── HeaderStats.js
-│   ├── Maps
-│   │   └── MapExample.js
-│   ├── Navbars
-│   │   ├── AdminNavbar.js
-│   │   ├── AuthNavbar.js
-│   │   └── IndexNavbar.js
-│   ├── PageChange
-│   │   └── PageChange.js
-│   └── Sidebar
-│       └── Sidebar.js
-├── layouts
-│   ├── Admin.js
-│   └── Auth.js
-├── next.config.js
-├── package.json
-├── pages
-│   ├── 404.js
-│   ├── _app.js
-│   ├── _document.js
-│   ├── _error.js
-│   ├── admin
-│   │   ├── dashboard.js
-│   │   ├── maps.js
-│   │   ├── settings.js
-│   │   └── tables.js
-│   ├── auth
-│   │   ├── login.js
-│   │   └── register.js
-│   ├── index.js
-│   ├── landing.js
-│   └── profile.js
-└── tailwind.config.js
-```
-
-## Browser Support
-
-At present, we officially aim to support the last two versions of the following browsers:
-
-| Chrome | Firefox | Edge | Safari | Opera |
-|:---:|:---:|:---:|:---:|:---:|
-| <img src="https://github.com/creativetimofficial/public-assets/blob/master/logos/chrome-logo.png?raw=true" width="64" height="64"> | <img src="https://raw.githubusercontent.com/creativetimofficial/public-assets/master/logos/firefox-logo.png" width="64" height="64"> | <img src="https://raw.githubusercontent.com/creativetimofficial/public-assets/master/logos/edge-logo.png" width="64" height="64"> | <img src="https://raw.githubusercontent.com/creativetimofficial/public-assets/master/logos/safari-logo.png" width="64" height="64"> | <img src="https://raw.githubusercontent.com/creativetimofficial/public-assets/master/logos/opera-logo.png" width="64" height="64"> |
-
-## Reporting Issues
-
-We use GitHub Issues as the official bug tracker for the Notus NextJS. Here are some advices for our users that want to report an issue:
-
-1. Make sure that you are using the latest version of the Notus NextJS. Check the CHANGELOG from your dashboard on our <a href="https://www.creative-tim.com/?ref=nnjs-readme" target="_blank">website</a>.
-2. Providing us reproducible steps for the issue will shorten the time it takes for it to be fixed.
-3. Some issues may be browser specific, so specifying in what browser you encountered the issue might help.
-
-## Licensing
-
-- Copyright 2021 <a href="https://www.creative-tim.com/?ref=nnjs-readme" target="_blank">Creative Tim</a>
-
-- Licensed under <a href="https://github.com/creativetimofficial/notus-nextjs/blob/main/LICENSE.md" target="_blank">MIT</a>
-
-## Useful Links
-
-- <a href="https://www.youtube.com/channel/UCVyTG4sCw-rOvB9oHkzZD1w" target="_blank">Tutorials</a>
-- <a href="https://www.creative-tim.com/affiliates/new?ref=nnjs-readme" target="_blank">Affiliate Program</a> (earn money)
-- <a href="http://blog.creative-tim.com/?ref=nnjs-readme" target="_blank">Blog Creative Tim</a>
-- <a href="https://www.creative-tim.com/templates/free?ref=nnjs-readme" target="_blank">Free Products</a> from Creative Tim
-- <a href="https://www.creative-tim.com/templates/premium?ref=nnjs-readme" target="_blank">Premium Products</a> from Creative Tim
-- <a href="https://www.creative-tim.com/templates/react?ref=nnjs-readme" target="_blank">React Products</a> from Creative Tim
-- <a href="https://www.creative-tim.com/templates/angular?ref=nnjs-readme" target="_blank">Angular Products</a> from Creative Tim
-- <a href="https://www.creative-tim.com/templates/vuejs?ref=nnjs-readme" target="_blank">VueJS Products</a> from Creative Tim
-- <a href="https://www.creative-tim.com/templates?ref=nnjs-readme" target="_blank">More products</a> from Creative Tim
-- Check our Bundles <a href="https://www.creative-tim.com/bundles?ref=nnjs-readme" target="_blank">here</a>
-- Check our awesome builder <a href="https://www.creative-tim.com/builder/argon?ref=nnjs-readme" target="_blank">here</a>
-- Check Tailwind Starter Kit, the project behind this product <a href="https://www.creative-tim.com/learning-lab/tailwind-starter-kit/presentation?ref=nnjs-readme" target="_blank">here</a>
-
-### Social Media
-
-Twitter: <a href="https://twitter.com/CreativeTim" target="_blank">https://twitter.com/CreativeTim</a>
-
-Facebook: <a href="https://www.facebook.com/CreativeTim" target="_blank">https://www.facebook.com/CreativeTim</a>
-
-Dribbble: <a href="https://dribbble.com/creativetim" target="_blank">https://dribbble.com/creativetim</a>
-
-Instagram: <a href="https://www.instagram.com/creativetimofficial/" target="_blank">https://www.instagram.com/creativetimofficial/</a>
-
-
-## Resources
-- Demo: <a href="https://demos.creative-tim.com/notus-nextjs/?ref=nnjs-readme" target="_blank">https://demos.creative-tim.com/notus-nextjs/?ref=nnjs-readme</a>
-- Download Page: <a href="https://www.creative-tim.com/product/notus-nextjs?ref=nnjs-github-readme" target="_blank">https://www.creative-tim.com/product/notus-nextjs</a>
-- Documentation: <a href="https://www.creative-tim.com/learning-lab/tailwind/nextjs/overview/notus?ref=nnjs-readme" target="_blank">https://www.creative-tim.com/learning-lab/tailwind/nextjs/overview/notus?ref=nnjs-readme</a>
-- License Agreement: <a href="https://www.creative-tim.com/license?ref=nnjs-readme" target="_blank">https://www.creative-tim.com/license?ref=nnjs-readme</a>
-- Support: <a href="https://www.creative-tim.com/contact-us?ref=nnjs-readme" target="_blank">https://www.creative-tim.com/contact-us?ref=nnjs-readme</a>
-- Issues: <a href="https://github.com/creativetimofficial/notus-nextjs/issues" target="_blank">Github Issues Page</a>
+- Enhanced contrast and readability in both light and dark modes.
+- Refined the landing content layout with flexible boxes and animations.
+- Expanded the company section with image placeholders and social links.
+- Added a responsive hero section and placeholder ad area for popular cars.
+
+## Credits
+
+The site design is based on [Notus NextJS](https://github.com/creativetimofficial/notus-nextjs) by Creative Tim. This project modifies that template to focus on JDM car marketing in the U.S. market.
+
+
+## License
+
+This project is licensed under the MIT License. See [`LICENSE`](LICENSE) for details.
---FILE---
@@ -0,0 +1,86 @@
+import React from "react";
+import FeatureItem from "./FeatureItem";
+import InfoSection from "./InfoSection";
+import Stat from "./Stat";
+
+export default function CompanySection() {
+  return (
+    <section className="py-20">
+      <div className="container mx-auto px-4">
+        <h2 className="company-title">Premium Japanese Used Car Export</h2>
+        <p className="company-description">
+          JAPOX Corporation (ジャポックス株式会社) revolutionizes the global automobile trade through cutting-edge e-commerce and uncompromising quality.
+        </p>
+        <div className="flex flex-col md:flex-row mt-8">
+          <div className="md:w-8/12">
+            <div className="company-info">
+              <div className="stats-row">
+                <Stat number="1.2M+" label="Annual Market Units" />
+                <Stat number="4" label="Continents Served" />
+                <Stat number="2021" label="Tokyo Gov Approved" />
+              </div>
+              <div className="detailed-info">
+                <InfoSection
+                  icon="fa-building"
+                  title="Company Heritage"
+                  text="Founded to export vehicles beyond the reach of major trading companies, JAPOX now operates Japan's largest used car buying franchise."
+                />
+                <InfoSection
+                  icon="fa-globe-americas"
+                  title="Global Reach & Markets"
+                  text="Delivering premium Japanese vehicles across Africa, Asia, South America and Central Asia, with a focus on sustainable transportation."
+                />
+                <InfoSection
+                  icon="fa-cogs"
+                  title="Technology Innovation"
+                  text="Our proprietary platform connects overseas buyers directly with Japanese dealers for real-time auctions and full export support."
+                />
+              </div>
+              <div className="features-grid">
+                <FeatureItem
+                  icon="fas fa-car-side"
+                  title="Premium Inventory"
+                  text="Curated selection from Japan's top dealers"
+                />
+                <FeatureItem
+                  icon="fas fa-wrench"
+                  title="Expert Inspection"
+                  text="Licensed engineers ensure every vehicle meets our standards"
+                />
+                <FeatureItem
+                  icon="fas fa-network-wired"
+                  title="Digital Innovation"
+                  text="Cutting-edge platform connecting global buyers"
+                />
+              </div>
+            </div>
+          </div>
+          <aside className="md:w-4/12 md:pl-8 mt-10 md:mt-0">
+            <div className="ad-container">
+              <div>Most Popular Car</div>
+              <a href="#" className="ad-link">View Listing</a>
+            </div>
+          </aside>
+        </div>
+        <div className="social-links">
+          <a href="https://www.facebook.com/japanesecarexporterjapox" className="social-link" target="_blank" rel="noopener noreferrer">
+            <i className="fab fa-facebook-f"></i>
+          </a>
+          <a href="https://www.instagram.com/japox_corporation/" className="social-link" target="_blank" rel="noopener noreferrer">
+            <i className="fab fa-instagram"></i>
+          </a>
+          <a href="https://x.com/japox_corp" className="social-link" target="_blank" rel="noopener noreferrer">
+            <i className="fab fa-twitter"></i>
+          </a>
+          <a href="https://www.youtube.com/channel/UCy7vXAkmqBbiIVzr9WGehlA/featured" className="social-link" target="_blank" rel="noopener noreferrer">
+            <i className="fab fa-youtube"></i>
+          </a>
+          <a href="https://www.linkedin.com/company/japox-corporation/" className="social-link" target="_blank" rel="noopener noreferrer">
+            <i className="fab fa-linkedin-in"></i>
+          </a>
+        </div>
+      </div>
+    </section>
+  );
+}
+
---FILE---
@@ -0,0 +1,13 @@
+import React from "react";
+import useScrollReveal from "./useScrollReveal";
+
+export default function FeatureItem({ icon, title, text }) {
+  const revealRef = useScrollReveal();
+  return (
+    <div ref={revealRef} className="feature-item fade-up-scroll">
+      <i className={`${icon} feature-icon`} />
+      <div className="feature-title">{title}</div>
+      <div className="feature-text">{text}</div>
+    </div>
+  );
+}
---FILE---
@@ -0,0 +1,59 @@
+import React, { useEffect, useState } from "react";
+import TikTokFeed from "./TikTokFeed";
+
+export default function HeroSection() {
+  const [height, setHeight] = useState(0);
+
+  useEffect(() => {
+    function handleResize() {
+      setHeight(window.innerHeight);
+    }
+    handleResize();
+    window.addEventListener("resize", handleResize);
+    return () => window.removeEventListener("resize", handleResize);
+  }, []);
+
+  return (
+    <section
+      className="header hero-bg relative pt-16 items-center flex overflow-hidden"
+      style={{ minHeight: height }}
+    >
+      <div className="container mx-auto flex flex-wrap items-start px-4">
+        <div className="w-full md:w-6/12 px-4">
+          <div className="pt-32 sm:pt-0 text-left">
+            <h2 className="hero-title font-semibold text-4xl text-red-600">
+              JAPOX - Premium Japanese Performance
+            </h2>
+            <p className="mt-4 text-lg leading-relaxed text-gray-200">
+              JAPOX Corporation (ジャポックス株式会社) is Japan's most innovative
+              used car export company. Follow us on TikTok for the latest
+              vehicle updates and promotions.
+            </p>
+            <div className="mt-12">
+              <a
+                href="https://www.tiktok.com/@japox_corp"
+                target="_blank"
+                rel="noopener noreferrer"
+                className="get-started text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-red-600 hover:bg-red-700 uppercase text-sm shadow hover:shadow-lg ease-linear transition-all duration-150"
+              >
+                Follow on TikTok
+              </a>
+              <a
+                href="https://www.japox.com/"
+                className="github-star ml-1 text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-gray-700 hover:bg-gray-600 active:bg-gray-500 uppercase text-sm shadow hover:shadow-lg"
+                target="_blank"
+                rel="noopener noreferrer"
+              >
+                Buy Cars
+              </a>
+            </div>
+          </div>
+        </div>
+        <div className="w-full md:w-6/12 px-4 mt-10 md:mt-32">
+          <TikTokFeed />
+        </div>
+      </div>
+    </section>
+  );
+}
+
---FILE---
@@ -0,0 +1,14 @@
+import React from "react";
+import useScrollReveal from "./useScrollReveal";
+
+export default function InfoSection({ icon, title, text }) {
+  const revealRef = useScrollReveal();
+  return (
+    <div ref={revealRef} className="info-section fade-up-scroll">
+      <h3 className="flex items-center mb-2">
+        <i className={`fas ${icon} mr-2`} /> {title}
+      </h3>
+      <p className="info-text">{text}</p>
+    </div>
+  );
+}
---FILE---
@@ -0,0 +1,12 @@
+import React from "react";
+import useScrollReveal from "./useScrollReveal";
+
+export default function Stat({ number, label }) {
+  const revealRef = useScrollReveal();
+  return (
+    <div ref={revealRef} className="stat fade-up-scroll">
+      <span className="stat-number">{number}</span>
+      <span className="stat-label">{label}</span>
+    </div>
+  );
+}
---FILE---
@@ -0,0 +1,25 @@
+import { useEffect, useRef } from "react";
+
+export default function useScrollReveal() {
+  const ref = useRef(null);
+
+  useEffect(() => {
+    const node = ref.current;
+    if (!node) return;
+    const observer = new IntersectionObserver(
+      ([entry]) => {
+        if (entry.isIntersecting) {
+          node.classList.add("visible");
+        } else {
+          node.classList.remove("visible");
+        }
+      },
+      { threshold: 0.1 }
+    );
+
+    observer.observe(node);
+    return () => observer.disconnect();
+  }, []);
+
+  return ref;
+}
---FILE---
@@ -0,0 +1,378 @@
+{
+  "name": "My workflow",
+  "nodes": [
+    {
+      "parameters": {
+        "httpMethod": "POST",
+        "path": "b9aff7a1-6b5a-4fcd-a4f1-1caf9a0c2b4c",
+        "options": {}
+      },
+      "type": "n8n-nodes-base.webhook",
+      "typeVersion": 2,
+      "position": [
+        -40,
+        40
+      ],
+      "id": "0a508d04-afe0-43f5-a9cf-16f513c45e74",
+      "name": "Webhook",
+      "webhookId": "b9aff7a1-6b5a-4fcd-a4f1-1caf9a0c2b4c"
+    },
+    {
+      "parameters": {
+        "assignments": {
+          "assignments": [
+            {
+              "id": "a7badb13-2e77-4110-a275-e99dffb4b344",
+              "name": "body.rowValues",
+              "value": "={{ $json.body.rowValues }}",
+              "type": "array"
+            }
+          ]
+        },
+        "options": {}
+      },
+      "type": "n8n-nodes-base.set",
+      "typeVersion": 3.4,
+      "position": [
+        160,
+        40
+      ],
+      "id": "822204f5-55f0-49c0-bebc-4162ecaefcee",
+      "name": "Edit Fields"
+    },
+    {
+      "parameters": {
+        "jsCode": "// items is an array of all N car objects\nconst output = [];\n\nfor (const item of items) {\n  const r = item.json;\n  // build a single‐car prompt\n  const prompt = \n    `Create an engaging Facebook post summarizing this car listing:\\n\\n` +\n    `• ${r['0']} ${r['1']} ${r['2']} — ${r['7']} engine (${r['8']}), ` +\n    `${r['9']} ${r['10']}, color ${r['11']}, ` +\n    `seats: ${r['12'] + r['13']}, ${r['19']} km\\n` +\n    `Listing: ${r['3']}`;\n\n  output.push({ json: { prompt } });\n}\n\n// return one item _per_ car\nreturn output;\n"
+      },
+      "type": "n8n-nodes-base.code",
+      "typeVersion": 2,
+      "position": [
+        640,
+        40
+      ],
+      "id": "29734a29-d674-4b14-9cd7-bf474cc65d92",
+      "name": "Code1"
+    },
+    {
+      "parameters": {
+        "jsCode": "// pull the array of rows out of the payload\nconst rows = $json.body.rowValues;\n// return one workflow item per row\nreturn rows.map(row => ({ json: row }));"
+      },
+      "type": "n8n-nodes-base.code",
+      "typeVersion": 2,
+      "position": [
+        400,
+        40
+      ],
+      "id": "40ab0607-9965-4b20-9fa6-824cbba87bbb",
+      "name": "Code2"
+    },
+    {
+      "parameters": {
+        "options": {}
+      },
+      "type": "@n8n/n8n-nodes-langchain.lmChatOpenRouter",
+      "typeVersion": 1,
+      "position": [
+        860,
+        200
+      ],
+      "id": "37858f12-46a5-4c60-a30c-816157af46fe",
+      "name": "OpenRouter Chat Model",
+      "credentials": {
+        "openRouterApi": {
+          "id": "yd3uWhjwS6dhUDQT",
+          "name": "OpenRouter account"
+        }
+      }
+    },
+    {
+      "parameters": {
+        "promptType": "define",
+        "text": "={{ $json.prompt }}",
+        "options": {}
+      },
+      "type": "@n8n/n8n-nodes-langchain.agent",
+      "typeVersion": 2,
+      "position": [
+        860,
+        40
+      ],
+      "id": "feb67e37-c409-4838-98c0-54efcc500197",
+      "name": "AI Agent"
+    },
+    {
+      "parameters": {
+        "method": "POST",
+        "url": "https://openrouter.ai/",
+        "options": {}
+      },
+      "type": "n8n-nodes-base.httpRequestTool",
+      "typeVersion": 4.2,
+      "position": [
+        1020,
+        220
+      ],
+      "id": "6a9bfd7d-3006-4a84-a4de-568183e2bd7f",
+      "name": "HTTP Request"
+    },
+    {
+      "parameters": {
+        "modelId": {
+          "__rl": true,
+          "value": "gpt-3.5-turbo",
+          "mode": "list",
+          "cachedResultName": "GPT-3.5-TURBO"
+        },
+        "messages": {
+          "values": [
+            {
+              "content": "You are a friendly automotive copywriter who turns raw car-listing data into punchy Facebook posts.",
+              "role": "system"
+            },
+            {
+              "content": "={{ $json.prompt }}"
+            }
+          ]
+        },
+        "options": {}
+      },
+      "type": "@n8n/n8n-nodes-langchain.openAi",
+      "typeVersion": 1.8,
+      "position": [
+        860,
+        580
+      ],
+      "id": "e336c669-01da-4638-bebd-f5723d50ea26",
+      "name": "OpenAI",
+      "credentials": {
+        "openAiApi": {
+          "id": "rXhdNaPjAjJeeGht",
+          "name": "OpenAi account"
+        }
+      }
+    },
+    {
+      "parameters": {
+        "httpMethod": "POST",
+        "path": "b9aff7a1-6b5a-4fcd-a4f1-1caf9a0c2b4c",
+        "options": {}
+      },
+      "type": "n8n-nodes-base.webhook",
+      "typeVersion": 2,
+      "position": [
+        -40,
+        580
+      ],
+      "id": "79adcec3-877f-4376-9000-36d88db5ccfb",
+      "name": "Webhook1",
+      "webhookId": "b9aff7a1-6b5a-4fcd-a4f1-1caf9a0c2b4c"
+    },
+    {
+      "parameters": {
+        "assignments": {
+          "assignments": [
+            {
+              "id": "a7badb13-2e77-4110-a275-e99dffb4b344",
+              "name": "body.rowValues",
+              "value": "={{ $json.body.rowValues }}",
+              "type": "array"
+            }
+          ]
+        },
+        "options": {}
+      },
+      "type": "n8n-nodes-base.set",
+      "typeVersion": 3.4,
+      "position": [
+        160,
+        580
+      ],
+      "id": "4de7e79f-1705-4e1b-be4e-18c4bfae5d51",
+      "name": "Edit Fields1"
+    },
+    {
+      "parameters": {
+        "jsCode": "// items is an array of all N car objects\nconst output = [];\n\nfor (const item of items) {\n  const r = item.json;\n  // build a single‐car prompt\n  const prompt = \n    `Create an engaging Facebook post summarizing this car listing:\\n\\n` +\n    `• ${r['0']} ${r['1']} ${r['2']} — ${r['7']} engine (${r['8']}), ` +\n    `${r['9']} ${r['10']}, color ${r['11']}, ` +\n    `seats: ${r['12'] + r['13']}, ${r['19']} km\\n` +\n    `Listing: ${r['3']}`;\n\n  output.push({ json: { prompt } });\n}\n\n// return one item _per_ car\nreturn output;\n"
+      },
+      "type": "n8n-nodes-base.code",
+      "typeVersion": 2,
+      "position": [
+        640,
+        580
+      ],
+      "id": "c585236f-f001-48b8-864f-021d4c9a70a0",
+      "name": "Code"
+    },
+    {
+      "parameters": {
+        "jsCode": "// pull the array of rows out of the payload\nconst rows = $json.body.rowValues;\n// return one workflow item per row\nreturn rows.map(row => ({ json: row }));"
+      },
+      "type": "n8n-nodes-base.code",
+      "typeVersion": 2,
+      "position": [
+        400,
+        580
+      ],
+      "id": "013e7aca-6209-4bd9-a45d-ec7170f6b5fe",
+      "name": "Code3"
+    },
+    {
+      "parameters": {
+        "url": "https://n8n.srv859191.hstgr.cloud/rest/workflows",
+        "sendHeaders": true,
+        "headerParameters": {
+          "parameters": [
+            {
+              "name": "X-N8N-API-KEY",
+              "value": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzM2NmOTkyOS01OWZjLTQ5NTctYjNlYi1mY2Q0YzFiMjEwYTUiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzUxMzQ1MjY5LCJleHAiOjE3NTkwOTY4MDB9.t6u6neQ3Ryo8wHSknTcXTBDkoBVUwsN748a4AZMnBXU"
+            }
+          ]
+        },
+        "options": {}
+      },
+      "type": "n8n-nodes-base.httpRequest",
+      "typeVersion": 4.2,
+      "position": [
+        1220,
+        40
+      ],
+      "id": "d0b790c2-6c85-4b70-aff3-b464761b87e5",
+      "name": "HTTP Request1"
+    }
+  ],
+  "pinData": {},
+  "connections": {
+    "Webhook": {
+      "main": [
+        [
+          {
+            "node": "Edit Fields",
+            "type": "main",
+            "index": 0
+          }
+        ]
+      ]
+    },
+    "Edit Fields": {
+      "main": [
+        [
+          {
+            "node": "Code2",
+            "type": "main",
+            "index": 0
+          }
+        ]
+      ]
+    },
+    "Code1": {
+      "main": [
+        [
+          {
+            "node": "AI Agent",
+            "type": "main",
+            "index": 0
+          }
+        ]
+      ]
+    },
+    "Code2": {
+      "main": [
+        [
+          {
+            "node": "Code1",
+            "type": "main",
+            "index": 0
+          }
+        ]
+      ]
+    },
+    "OpenRouter Chat Model": {
+      "ai_languageModel": [
+        [
+          {
+            "node": "AI Agent",
+            "type": "ai_languageModel",
+            "index": 0
+          }
+        ]
+      ]
+    },
+    "HTTP Request": {
+      "ai_tool": [
+        [
+          {
+            "node": "AI Agent",
+            "type": "ai_tool",
+            "index": 0
+          }
+        ]
+      ]
+    },
+    "Webhook1": {
+      "main": [
+        [
+          {
+            "node": "Edit Fields1",
+            "type": "main",
+            "index": 0
+          }
+        ]
+      ]
+    },
+    "Edit Fields1": {
+      "main": [
+        [
+          {
+            "node": "Code3",
+            "type": "main",
+            "index": 0
+          }
+        ]
+      ]
+    },
+    "Code3": {
+      "main": [
+        [
+          {
+            "node": "Code",
+            "type": "main",
+            "index": 0
+          }
+        ]
+      ]
+    },
+    "Code": {
+      "main": [
+        [
+          {
+            "node": "OpenAI",
+            "type": "main",
+            "index": 0
+          }
+        ]
+      ]
+    },
+    "AI Agent": {
+      "main": [
+        [
+          {
+            "node": "HTTP Request1",
+            "type": "main",
+            "index": 0
+          }
+        ]
+      ]
+    }
+  },
+  "active": false,
+  "settings": {
+    "executionOrder": "v1"
+  },
+  "versionId": "59303121-6b3c-4b45-af19-1e946dd268ed",
+  "meta": {
+    "templateCredsSetupCompleted": true,
+    "instanceId": "a8fb6d5f3579301cab195632c10a2aca68fa756b07fd51ea8a476ee3ade2d713"
+  },
+  "id": "MsUrDnSNx3nXMbip",
+  "tags": []
+}
---FILE---
@@ -1,138 +1,17 @@
 /* eslint-disable react/jsx-no-target-blank */
 import React from "react";
-import Link from "next/link";
 
 import IndexNavbar from "components/Navbars/IndexNavbar.js";
 import Footer from "components/Footers/Footer.js";
-import TikTokFeed from "components/TikTokFeed";
+import HeroSection from "components/HeroSection";
+import CompanySection from "components/CompanySection";
 
 export default function Index() {
   return (
     <>
       <IndexNavbar fixed />
-      <section className="header hero-bg relative pt-16 items-center flex h-screen max-h-860-px overflow-hidden">
-        <div className="container mx-auto flex flex-wrap items-start px-4">
-          <div className="w-full md:w-6/12 px-4">
-            <div className="pt-32 sm:pt-0 text-left">
-              <h2 className="hero-title font-semibold text-4xl text-red-600">
-                JAPOX - Premium Japanese Performance
-              </h2>
-              <p className="mt-4 text-lg leading-relaxed text-gray-200">
-                JAPOX Corporation (ジャポックス株式会社) is Japan's most innovative
-                used car export company. Follow us on TikTok for the latest
-                vehicle updates and promotions.
-              </p>
-              <div className="mt-12">
-                <a
-                  href="https://www.tiktok.com/@japox_corp"
-                  target="_blank"
-                  rel="noopener noreferrer"
-                  className="get-started text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-red-600 hover:bg-red-700 uppercase text-sm shadow hover:shadow-lg ease-linear transition-all duration-150"
-                >
-                  Follow on TikTok
-                </a>
-                <a
-                  href="https://www.japox.com/"
-                  className="github-star ml-1 text-white font-bold px-6 py-4 rounded outline-none focus:outline-none mr-1 mb-1 bg-gray-700 hover:bg-gray-600 active:bg-gray-500 uppercase text-sm shadow hover:shadow-lg"
-                  target="_blank"
-                  rel="noopener noreferrer"
-                >
-                  Buy Cars
-                </a>
-              </div>
-            </div>
-          </div>
-          <div className="w-full md:w-6/12 px-4 mt-10 md:mt-32">
-            <TikTokFeed />
-          </div>
-        </div>
-      </section>
-
-      <section className="py-20">
-        <div className="company-info">
-          <h2 className="company-title">Premium Japanese Used Car Export</h2>
-          <p className="company-description">
-            JAPOX Corporation (ジャポックス株式会社) revolutionizes the global automobile trade through cutting-edge e-commerce and uncompromising quality.
-          </p>
-            <div className="stats-row">
-              <div className="stat-box">
-                <span className="stat-number">1.2M+</span>
-                <span className="stat-label">Annual Market Units</span>
-              </div>
-              <div className="stat-box">
-                <span className="stat-number">4</span>
-                <span className="stat-label">Continents Served</span>
-              </div>
-              <div className="stat-box">
-                <span className="stat-number">2021</span>
-                <span className="stat-label">Tokyo Gov Approved</span>
-              </div>
-            </div>
-            <div className="detailed-info">
-              <div className="info-section">
-                <div className="info-image">Image</div>
-                <div className="info-text">
-                  <h3>🏢 Company Heritage</h3>
-                  <p>
-                    Founded to export vehicles beyond the reach of major trading companies, JAPOX now operates Japan's largest used car buying franchise.
-                  </p>
-                </div>
-              </div>
-              <div className="info-section">
-                <div className="info-image">Image</div>
-                <div className="info-text">
-                  <h3>🌍 Global Reach & Markets</h3>
-                  <p>
-                    Delivering premium Japanese vehicles across Africa, Asia, South America and Central Asia, with a focus on sustainable transportation.
-                  </p>
-                </div>
-              </div>
-              <div className="info-section">
-                <div className="info-image">Image</div>
-                <div className="info-text">
-                  <h3>⚙️ Technology Innovation</h3>
-                  <p>
-                    Our proprietary platform connects overseas buyers directly with Japanese dealers for real-time auctions and full export support.
-                  </p>
-                </div>
-              </div>
-            </div>
-            <div className="features-grid">
-              <div className="feature-item">
-                <span className="feature-icon">🚗</span>
-                <div className="feature-title">Premium Inventory</div>
-                <div className="feature-text">Curated selection from Japan's top dealers</div>
-              </div>
-              <div className="feature-item">
-                <span className="feature-icon">🔧</span>
-                <div className="feature-title">Expert Inspection</div>
-                <div className="feature-text">Licensed engineers ensure every vehicle meets our standards</div>
-              </div>
-              <div className="feature-item">
-                <span className="feature-icon">🌐</span>
-                <div className="feature-title">Digital Innovation</div>
-                <div className="feature-text">Cutting-edge platform connecting global buyers</div>
-              </div>
-            </div>
-            <div className="social-links">
-              <a href="https://www.facebook.com/japanesecarexporterjapox" className="social-link" target="_blank" rel="noopener noreferrer">
-                <i className="fab fa-facebook-f"></i>
-              </a>
-              <a href="https://www.instagram.com/japox_corporation/" className="social-link" target="_blank" rel="noopener noreferrer">
-                <i className="fab fa-instagram"></i>
-              </a>
-              <a href="https://x.com/japox_corp" className="social-link" target="_blank" rel="noopener noreferrer">
-                <i className="fab fa-twitter"></i>
-              </a>
-              <a href="https://www.youtube.com/channel/UCy7vXAkmqBbiIVzr9WGehlA/featured" className="social-link" target="_blank" rel="noopener noreferrer">
-                <i className="fab fa-youtube"></i>
-              </a>
-              <a href="https://www.linkedin.com/company/japox-corporation/" className="social-link" target="_blank" rel="noopener noreferrer">
-                <i className="fab fa-linkedin-in"></i>
-              </a>
-            </div>
-          </div>
-      </section>
+      <HeroSection />
+      <CompanySection />
       <Footer />
     </>
   );
---FILE---
@@ -131,11 +131,7 @@ export default function Landing() {
                   JavaScript.
                 </p>
                 <Link href="/" legacyBehavior>
-<<<<<<< HEAD
                   <a href="#pablo" className="font-bold text-gray-300 mt-8">
-=======
-                  <a href="#pablo" className="font-bold text-blueGray-700 mt-8">
->>>>>>> main
                     Check Notus NextJS!
                   </a>
                 </Link>
---FILE---
@@ -34,8 +34,8 @@ body {
 .stats-row {
   @apply grid grid-cols-1 sm:grid-cols-3 gap-4 my-6;
 }
-.stat-box {
-  @apply text-center p-4 bg-gray-800 bg-opacity-50 rounded-xl border border-red-800;
+.stat {
+  @apply text-center p-2;
 }
 .stat-number {
   @apply text-2xl font-bold text-red-600 block mb-1;
@@ -44,17 +44,17 @@ body {
   @apply text-gray-200 text-xs uppercase;
 }
 .detailed-info {
-  @apply mt-6 grid gap-6 grid-cols-1 lg:grid-cols-3;
+  @apply mt-6 grid gap-6 grid-cols-1 md:grid-cols-2;
 }
-.info-section {
-  @apply p-6 rounded-2xl shadow-2xl flex flex-col md:flex-row items-center border-2 border-red-700 transition-transform duration-300 transform hover:-translate-y-1;
-  background: linear-gradient(135deg, rgba(55,65,81,0.5) 0%, rgba(17,24,39,0.5) 100%);
+
+.detailed-info .info-section:last-child {
+  @apply md:col-span-2;
 }
-.info-image {
-  @apply w-full md:w-1/3 h-32 md:h-40 mb-4 md:mb-0 md:mr-6 rounded-lg flex items-center justify-center bg-gray-700 bg-opacity-50 text-gray-300 text-sm;
+.info-section {
+  @apply p-4;
 }
 .info-text {
-  @apply flex-1;
+  @apply text-gray-200 text-sm leading-relaxed;
 }
 .info-section h3 {
   @apply text-red-600 text-lg font-semibold mb-2;
@@ -69,8 +69,7 @@ body {
   @apply grid grid-cols-1 md:grid-cols-3 gap-6 mt-8;
 }
 .feature-item {
-  @apply text-center p-6 rounded-lg transition-transform duration-300 transform hover:-translate-y-1 shadow-lg;
-  background: linear-gradient(135deg, rgba(55,65,81,0.4) 0%, rgba(17,24,39,0.4) 100%);
+  @apply text-center p-4 transition-transform duration-300 transform hover:-translate-y-1;
 }
 .feature-title {
   @apply text-red-600 font-semibold mb-1;
@@ -87,3 +86,20 @@ body {
 .social-link:hover {
   @apply -translate-y-1 scale-105 bg-red-600;
 }
+.fade-up-scroll {
+  opacity: 0;
+  transform: translateY(20px);
+  transition: opacity 0.6s ease-out, transform 0.6s ease-out;
+}
+
+.fade-up-scroll.visible {
+  opacity: 1;
+  transform: translateY(0);
+}
+
+.ad-container {
+  @apply flex items-center justify-center w-full h-64 rounded-lg border border-gray-700 bg-gray-800 bg-opacity-50 text-gray-300;
+}
+.ad-link {
+  @apply text-red-400 underline hover:text-red-300 mt-2 block;
+}
---FILE---
@@ -414,8 +414,7 @@ video {
 }
 
 [type='text'],[type='email'],[type='url'],[type='password'],[type='number'],[type='date'],[type='datetime-local'],[type='month'],[type='search'],[type='tel'],[type='time'],[type='week'],[multiple],textarea,select {
-  -webkit-appearance: none;
-          appearance: none;
+  appearance: none;
   background-color: #fff;
   border-color: #6b7280;
   border-width: 1px;
@@ -481,8 +480,7 @@ select {
 }
 
 [type='checkbox'],[type='radio'] {
-  -webkit-appearance: none;
-          appearance: none;
+  appearance: none;
   padding: 0;
   -webkit-print-color-adjust: exact;
           print-color-adjust: exact;
@@ -730,8 +728,7 @@ select {
 }
 
 .form-input,.form-textarea,.form-select,.form-multiselect {
-  -webkit-appearance: none;
-          appearance: none;
+  appearance: none;
   background-color: #fff;
   border-color: #6b7280;
   border-width: 1px;
@@ -787,8 +784,7 @@ select {
 }
 
 .form-checkbox,.form-radio {
-  -webkit-appearance: none;
-          appearance: none;
+  appearance: none;
   padding: 0;
   -webkit-print-color-adjust: exact;
           print-color-adjust: exact;
@@ -996,7 +992,6 @@ select {
 }
 
 .sticky {
-  position: -webkit-sticky;
   position: sticky;
 }
 
@@ -1480,6 +1475,10 @@ select {
   height: 600px;
 }
 
+.h-64 {
+  height: 16rem;
+}
+
 .h-8 {
   height: 2rem;
 }
@@ -1500,14 +1499,6 @@ select {
   height: 100%;
 }
 
-.h-screen {
-  height: 100vh;
-}
-
-.max-h-860-px {
-  max-height: 860px;
-}
-
 .min-h-screen {
   min-height: 100vh;
 }
@@ -1848,8 +1839,7 @@ select {
 }
 
 .appearance-none {
-  -webkit-appearance: none;
-          appearance: none;
+  appearance: none;
 }
 
 .columns-1 {
@@ -2148,6 +2138,10 @@ select {
   justify-items: stretch;
 }
 
+.gap-4 {
+  gap: 1rem;
+}
+
 .gap-6 {
   gap: 1.5rem;
 }
@@ -2845,10 +2839,6 @@ select {
   --tw-bg-opacity: 0.5;
 }
 
-.bg-opacity-90 {
-  --tw-bg-opacity: 0.9;
-}
-
 .bg-none {
   background-image: none;
 }
@@ -3173,6 +3163,10 @@ select {
   padding-top: 8rem;
 }
 
+.pt-4 {
+  padding-top: 1rem;
+}
+
 .pt-6 {
   padding-top: 1.5rem;
 }
@@ -3541,48 +3535,39 @@ select {
 }
 
 .underline {
-  -webkit-text-decoration-line: underline;
-          text-decoration-line: underline;
+  text-decoration-line: underline;
 }
 
 .overline {
-  -webkit-text-decoration-line: overline;
-          text-decoration-line: overline;
+  text-decoration-line: overline;
 }
 
 .line-through {
-  -webkit-text-decoration-line: line-through;
-          text-decoration-line: line-through;
+  text-decoration-line: line-through;
 }
 
 .no-underline {
-  -webkit-text-decoration-line: none;
-          text-decoration-line: none;
+  text-decoration-line: none;
 }
 
 .decoration-solid {
-  -webkit-text-decoration-style: solid;
-          text-decoration-style: solid;
+  text-decoration-style: solid;
 }
 
 .decoration-double {
-  -webkit-text-decoration-style: double;
-          text-decoration-style: double;
+  text-decoration-style: double;
 }
 
 .decoration-dotted {
-  -webkit-text-decoration-style: dotted;
-          text-decoration-style: dotted;
+  text-decoration-style: dotted;
 }
 
 .decoration-dashed {
-  -webkit-text-decoration-style: dashed;
-          text-decoration-style: dashed;
+  text-decoration-style: dashed;
 }
 
 .decoration-wavy {
-  -webkit-text-decoration-style: wavy;
-          text-decoration-style: wavy;
+  text-decoration-style: wavy;
 }
 
 .antialiased {
@@ -3902,17 +3887,17 @@ select {
 }
 
 .\!transition {
-  transition-property: color, background-color, border-color, fill, stroke, opacity, box-shadow, transform, filter, -webkit-text-decoration-color, -webkit-backdrop-filter !important;
+  transition-property: color, background-color, border-color, text-decoration-color, fill, stroke, opacity, box-shadow, transform, filter, -webkit-backdrop-filter !important;
   transition-property: color, background-color, border-color, text-decoration-color, fill, stroke, opacity, box-shadow, transform, filter, backdrop-filter !important;
-  transition-property: color, background-color, border-color, text-decoration-color, fill, stroke, opacity, box-shadow, transform, filter, backdrop-filter, -webkit-text-decoration-color, -webkit-backdrop-filter !important;
+  transition-property: color, background-color, border-color, text-decoration-color, fill, stroke, opacity, box-shadow, transform, filter, backdrop-filter, -webkit-backdrop-filter !important;
   transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1) !important;
   transition-duration: 150ms !important;
 }
 
 .transition {
-  transition-property: color, background-color, border-color, fill, stroke, opacity, box-shadow, transform, filter, -webkit-text-decoration-color, -webkit-backdrop-filter;
+  transition-property: color, background-color, border-color, text-decoration-color, fill, stroke, opacity, box-shadow, transform, filter, -webkit-backdrop-filter;
   transition-property: color, background-color, border-color, text-decoration-color, fill, stroke, opacity, box-shadow, transform, filter, backdrop-filter;
-  transition-property: color, background-color, border-color, text-decoration-color, fill, stroke, opacity, box-shadow, transform, filter, backdrop-filter, -webkit-text-decoration-color, -webkit-backdrop-filter;
+  transition-property: color, background-color, border-color, text-decoration-color, fill, stroke, opacity, box-shadow, transform, filter, backdrop-filter, -webkit-backdrop-filter;
   transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
   transition-duration: 150ms;
 }
@@ -3969,12 +3954,12 @@ body {
   background-color: rgb(0 0 0 / var(--tw-bg-opacity));
   --tw-text-opacity: 1;
   color: rgb(255 255 255 / var(--tw-text-opacity));
-  background: radial-gradient(circle at center, #111 0%, #000 100%);
+  background: linear-gradient(135deg, #000000 0%, #1a1a1a 25%, #2a2a2a 50%, #1a1a1a 75%, #000000 100%);
   background-attachment: fixed;
 }
 
 .hero-bg {
-  background: linear-gradient(135deg, #000000 0%, #1a1a1a 25%, #2a2a2a 50%, #1a1a1a 75%, #000000 100%);
+  background: transparent;
 }
 
 .hero-title {
@@ -4020,7 +4005,7 @@ body {
 }
 
 .company-info {
-  background: linear-gradient(135deg, #000000 0%, #1a1a1a 25%, #2a2a2a 50%, #1a1a1a 75%, #000000 100%);
+  background: transparent;
 }
 
 .company-title {
@@ -4074,14 +4059,8 @@ body {
   }
 }
 
-.stat-box {
-  border-radius: 0.75rem;
-  border-width: 1px;
-  --tw-border-opacity: 1;
-  border-color: rgb(153 27 27 / var(--tw-border-opacity));
-  background-color: rgb(31 41 55 / var(--tw-bg-opacity));
-  --tw-bg-opacity: 0.5;
-  padding: 1rem;
+.stat {
+  padding: 0.5rem;
   text-align: center;
 }
 
@@ -4110,72 +4089,26 @@ body {
   gap: 1.5rem;
 }
 
-@media (min-width: 1024px) {
+@media (min-width: 768px) {
   .detailed-info {
-    grid-template-columns: repeat(3, minmax(0, 1fr));
+    grid-template-columns: repeat(2, minmax(0, 1fr));
   }
-}
-
-.info-section {
-  display: flex;
-  transform: translate(var(--tw-translate-x), var(--tw-translate-y)) rotate(var(--tw-rotate)) skewX(var(--tw-skew-x)) skewY(var(--tw-skew-y)) scaleX(var(--tw-scale-x)) scaleY(var(--tw-scale-y));
-  flex-direction: column;
-  align-items: center;
-  border-radius: 1rem;
-  border-width: 2px;
-  --tw-border-opacity: 1;
-  border-color: rgb(185 28 28 / var(--tw-border-opacity));
-  padding: 1.5rem;
-  --tw-shadow: 0 25px 50px -12px rgb(0 0 0 / 0.25);
-  --tw-shadow-colored: 0 25px 50px -12px var(--tw-shadow-color);
-  box-shadow: var(--tw-ring-offset-shadow, 0 0 #0000), var(--tw-ring-shadow, 0 0 #0000), var(--tw-shadow);
-  transition-property: transform;
-  transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
-  transition-duration: 300ms;
-}
 
-.info-section:hover {
-  --tw-translate-y: -0.25rem;
-  transform: translate(var(--tw-translate-x), var(--tw-translate-y)) rotate(var(--tw-rotate)) skewX(var(--tw-skew-x)) skewY(var(--tw-skew-y)) scaleX(var(--tw-scale-x)) scaleY(var(--tw-scale-y));
-}
-
-@media (min-width: 768px) {
-  .info-section {
-    flex-direction: row;
+  .detailed-info .info-section:last-child {
+    grid-column: span 2 / span 2;
   }
 }
 
 .info-section {
-  background: linear-gradient(135deg, rgba(55,65,81,0.5) 0%, rgba(17,24,39,0.5) 100%);
+  padding: 1rem;
 }
 
-.info-image {
-  margin-bottom: 1rem;
-  display: flex;
-  height: 8rem;
-  width: 100%;
-  align-items: center;
-  justify-content: center;
-  border-radius: 0.5rem;
-  background-color: rgb(55 65 81 / var(--tw-bg-opacity));
-  --tw-bg-opacity: 0.5;
+.info-text {
   font-size: 0.875rem;
   line-height: 1.25rem;
+  line-height: 1.625;
   --tw-text-opacity: 1;
-  color: rgb(209 213 219 / var(--tw-text-opacity));
-}
-
-@media (min-width: 768px) {
-  .info-image {
-    margin-bottom: 0px;
-    margin-right: 1.5rem;
-    height: 10rem;
-    width: 33.333333%;
-  }
-}
-
-.info-text {
-  flex: 1 1 0%;
+  color: rgb(229 231 235 / var(--tw-text-opacity));
 }
 
 .info-section h3 {
@@ -4226,12 +4159,8 @@ body {
 
 .feature-item {
   transform: translate(var(--tw-translate-x), var(--tw-translate-y)) rotate(var(--tw-rotate)) skewX(var(--tw-skew-x)) skewY(var(--tw-skew-y)) scaleX(var(--tw-scale-x)) scaleY(var(--tw-scale-y));
-  border-radius: 0.5rem;
-  padding: 1.5rem;
+  padding: 1rem;
   text-align: center;
-  --tw-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1);
-  --tw-shadow-colored: 0 10px 15px -3px var(--tw-shadow-color), 0 4px 6px -4px var(--tw-shadow-color);
-  box-shadow: var(--tw-ring-offset-shadow, 0 0 #0000), var(--tw-ring-shadow, 0 0 #0000), var(--tw-shadow);
   transition-property: transform;
   transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
   transition-duration: 300ms;
@@ -4242,10 +4171,6 @@ body {
   transform: translate(var(--tw-translate-x), var(--tw-translate-y)) rotate(var(--tw-rotate)) skewX(var(--tw-skew-x)) skewY(var(--tw-skew-y)) scaleX(var(--tw-scale-x)) scaleY(var(--tw-scale-y));
 }
 
-.feature-item {
-  background: linear-gradient(135deg, rgba(55,65,81,0.4) 0%, rgba(17,24,39,0.4) 100%);
-}
-
 .feature-title {
   margin-bottom: 0.25rem;
   font-weight: 600;
@@ -4296,6 +4221,46 @@ body {
   background-color: rgb(220 38 38 / var(--tw-bg-opacity));
 }
 
+.fade-up-scroll {
+  opacity: 0;
+  transform: translateY(20px);
+  transition: opacity 0.6s ease-out, transform 0.6s ease-out;
+}
+
+.fade-up-scroll.visible {
+  opacity: 1;
+  transform: translateY(0);
+}
+
+.ad-container {
+  display: flex;
+  height: 16rem;
+  width: 100%;
+  align-items: center;
+  justify-content: center;
+  border-radius: 0.5rem;
+  border-width: 1px;
+  --tw-border-opacity: 1;
+  border-color: rgb(55 65 81 / var(--tw-border-opacity));
+  background-color: rgb(31 41 55 / var(--tw-bg-opacity));
+  --tw-bg-opacity: 0.5;
+  --tw-text-opacity: 1;
+  color: rgb(209 213 219 / var(--tw-text-opacity));
+}
+
+.ad-link {
+  margin-top: 0.5rem;
+  display: block;
+  --tw-text-opacity: 1;
+  color: rgb(248 113 113 / var(--tw-text-opacity));
+  text-decoration-line: underline;
+}
+
+.ad-link:hover {
+  --tw-text-opacity: 1;
+  color: rgb(252 165 165 / var(--tw-text-opacity));
+}
+
 @media (min-width: 640px) {
   .sm\:container {
     width: 100%;
@@ -4568,8 +4533,7 @@ body {
   }
 
   .sm\:underline {
-    -webkit-text-decoration-line: underline;
-            text-decoration-line: underline;
+    text-decoration-line: underline;
   }
 }
 
@@ -4602,6 +4566,14 @@ body {
     margin-left: 16rem;
   }
 
+  .md\:mt-0 {
+    margin-top: 0px;
+  }
+
+  .md\:mt-32 {
+    margin-top: 8rem;
+  }
+
   .md\:mt-4 {
     margin-top: 1rem;
   }
@@ -4699,6 +4671,10 @@ body {
     padding-bottom: 0.5rem;
   }
 
+  .md\:pl-8 {
+    padding-left: 2rem;
+  }
+
   .md\:pr-12 {
     padding-right: 3rem;
   }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description is completely empty while code includes substantial changes: 29 files with +5797/-4001 lines including new landing page components, Next.js compatibility fixes, Chart.js updates, and styling changes that go beyond simple layout updates.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Empty description fails to document extensive changes including new components (TikTokFeed, HeroSection, CompanySection, etc.), Next.js Link legacyBehavior fixes, Chart.js import updates, and major styling modifications, making the title's generic "update page layout and content" insufficient.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the empty description combined with a generic title fails to capture the scope of changes: new landing page components, Next.js compatibility fixes for Link components, Chart.js import updates, extensive CSS modifications, and documentation updates across 29 files with nearly 10,000 lines of churn.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [x] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [x] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

The PR description is completely empty, and the title "Codex/update page layout and content" is generic and understated. The actual changes include: (1) adding multiple new components (TikTokFeed, HeroSection, CompanySection, FeatureItem, InfoSection, Stat, useScrollReveal hook), (2) Next.js compatibility fixes (adding legacyBehavior to Link components throughout), (3) Chart.js import updates (chart.js/auto), (4) extensive CSS/styling changes including new fade-up-scroll animations and ad-container styles, (5) documentation file updates (AGENTS.md, CONTRIBUTING.md, README.md, etc.), and (6) package.json updates. With 29 files changed and +5797/-4001 lines, the empty description and generic title significantly understate the scope of changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
