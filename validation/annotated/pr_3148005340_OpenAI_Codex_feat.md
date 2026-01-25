# PR Annotation: 3148005340

## 📊 PR Metadata

- **PR ID:** 3148005340
- **PR Number:** #1293
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/android/wear-os-samples/pull/1293

## 📈 Code Change Statistics

- **Files Changed:** 28
  - Source files: 25
  - Test files: 0
  - Doc files: 0
  - Config files: 3
- **Lines:** +1832 / -6 (total churn: 1838)
- **File types:** .kt:17|.xml:5|.kts:3|.properties:2|.gitignore:1

---

## 📝 PR Title

```
Codex/generate pomodoro timer app for galaxy watch 6
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

PomodoroWatchApp/.gitignore|PomodoroWatchApp/app/build.gradle.kts|PomodoroWatchApp/app/src/main/AndroidManifest.xml|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/MainActivity.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/PomodoroApplication.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/TimerWorker.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/data/AppDatabase.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/data/Task.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/data/TaskDao.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/data/TimerState.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/data/TimerStateDao.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/di/AppModule.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/repository/TaskRepository.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/repository/TimerRepository.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/ui/screens/TaskListScreen.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/ui/screens/TimerScreen.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/ui/theme/Color.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/ui/theme/Theme.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/watchface/ComplicationDataSourceService.kt|PomodoroWatchApp/app/src/main/java/com/example/pomodorowatch/watchface/PomodoroWatchFaceService.kt|PomodoroWatchApp/app/src/main/res/values/strings.xml|PomodoroWatchApp/app/src/main/res/values/themes.xml|PomodoroWatchApp/app/src/main/res/xml/watch_face.xml|PomodoroWatchApp/build.gradle.kts|PomodoroWatchApp/gradle.properties|PomodoroWatchApp/gradle/wrapper/gradle-wrapper.properties|PomodoroWatchApp/settings.gradle.kts|WearTilesKotlin/.run/Messaging Tile.run.xml

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,4 @@
+*.apk
+*.ap_
+/build/
+/.gradle/
---FILE---
@@ -0,0 +1,64 @@
+plugins {
+    id("com.android.application")
+    id("org.jetbrains.kotlin.android")
+    id("dagger.hilt.android.plugin")
+    kotlin("kapt")
+}
+
+android {
+    namespace = "com.example.pomodorowatch"
+    compileSdk = 35
+
+    defaultConfig {
+        applicationId = "com.example.pomodorowatch"
+        minSdk = 26
+        targetSdk = 35
+        versionCode = 1
+        versionName = "1.0"
+    }
+
+    buildTypes {
+        release {
+            isMinifyEnabled = true
+            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
+        }
+    }
+
+    compileOptions {
+        sourceCompatibility = JavaVersion.VERSION_17
+        targetCompatibility = JavaVersion.VERSION_17
+    }
+    kotlinOptions {
+        jvmTarget = "17"
+    }
+    buildFeatures {
+        compose = true
+    }
+    composeOptions {
+        kotlinCompilerExtensionVersion = "1.5.10"
+    }
+    packagingOptions {
+        resources.excludes += "/META-INF/{AL2.0,LGPL2.1}"
+    }
+}
+
+dependencies {
+    implementation("androidx.core:core-ktx:1.12.0")
+    implementation("androidx.activity:activity-compose:1.8.2")
+    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.6.2")
+    implementation("androidx.wear.compose:compose-material:1.2.1")
+    implementation("androidx.wear.compose:compose-foundation:1.2.1")
+    implementation("androidx.navigation:navigation-compose:2.7.7")
+    implementation("androidx.hilt:hilt-navigation-compose:1.1.0")
+    implementation("androidx.room:room-runtime:2.6.1")
+    kapt("androidx.room:room-compiler:2.6.1")
+    implementation("androidx.room:room-ktx:2.6.1")
+    implementation("com.google.dagger:hilt-android:2.48")
+    kapt("com.google.dagger:hilt-compiler:2.48")
+    implementation("androidx.work:work-runtime-ktx:2.8.1")
+    implementation("androidx.hilt:hilt-work:1.1.0")
+    kapt("androidx.hilt:hilt-compiler:1.1.0")
+    implementation("androidx.compose.ui:ui:1.6.0")
+    implementation("androidx.compose.ui:ui-tooling-preview:1.6.0")
+    debugImplementation("androidx.compose.ui:ui-tooling:1.6.0")
+}
---FILE---
@@ -0,0 +1,34 @@
+<manifest xmlns:android="http://schemas.android.com/apk/res/android"
+    package="com.example.pomodorowatch">
+
+    <application
+        android:name=".PomodoroApplication"
+        android:allowBackup="true"
+        android:label="@string/app_name"
+        android:theme="@style/Theme.PomodoroWatch">
+        <activity
+            android:name=".MainActivity"
+            android:exported="true">
+            <intent-filter>
+                <action android:name="android.intent.action.MAIN" />
+                <category android:name="android.intent.category.LAUNCHER" />
+            </intent-filter>
+        </activity>
+        <service
+            android:name=".watchface.PomodoroWatchFaceService"
+            android:exported="true"
+            android:permission="android.permission.BIND_WALLPAPER">
+            <intent-filter>
+                <action android:name="android.service.wallpaper.WallpaperService" />
+                <category android:name="com.google.android.wearable.watchface.category.WATCH_FACE" />
+            </intent-filter>
+            <meta-data
+                android:name="android.service.wallpaper"
+                android:resource="@xml/watch_face" />
+        </service>
+        <service
+            android:name=".watchface.ComplicationDataSourceService"
+            android:permission="android.permission.BIND_COMPLICATION_PROVIDER"
+            android:exported="true" />
+    </application>
+</manifest>
---FILE---
@@ -0,0 +1,20 @@
+package com.example.pomodorowatch
+
+import android.os.Bundle
+import androidx.activity.ComponentActivity
+import androidx.activity.compose.setContent
+import dagger.hilt.android.AndroidEntryPoint
+import com.example.pomodorowatch.ui.theme.PomodoroTheme
+import com.example.pomodorowatch.ui.screens.TimerScreen
+
+@AndroidEntryPoint
+class MainActivity : ComponentActivity() {
+    override fun onCreate(savedInstanceState: Bundle?) {
+        super.onCreate(savedInstanceState)
+        setContent {
+            PomodoroTheme {
+                TimerScreen()
+            }
+        }
+    }
+}
---FILE---
@@ -0,0 +1,7 @@
+package com.example.pomodorowatch
+
+import android.app.Application
+import dagger.hilt.android.HiltAndroidApp
+
+@HiltAndroidApp
+class PomodoroApplication : Application()
---FILE---
@@ -0,0 +1,25 @@
+package com.example.pomodorowatch
+
+import android.content.Context
+import android.content.ComponentName
+import androidx.hilt.work.HiltWorker
+import androidx.work.CoroutineWorker
+import androidx.work.WorkerParameters
+import androidx.wear.watchface.complications.data.ComplicationData
+import androidx.wear.watchface.complications.data.ComplicationDataSourceUpdateRequester
+import com.example.pomodorowatch.watchface.ComplicationDataSourceService
+import dagger.assisted.Assisted
+import dagger.assisted.AssistedInject
+
+@HiltWorker
+class TimerWorker @AssistedInject constructor(
+    @Assisted context: Context,
+    @Assisted params: WorkerParameters
+) : CoroutineWorker(context, params) {
+    override suspend fun doWork(): Result {
+        ComplicationDataSourceUpdateRequester
+            .create(applicationContext, ComponentName(applicationContext, ComplicationDataSourceService::class.java))
+            .requestUpdateAll()
+        return Result.success()
+    }
+}
---FILE---
@@ -0,0 +1,10 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.Database
+import androidx.room.RoomDatabase
+
+@Database(entities = [Task::class, TimerState::class], version = 1)
+abstract class AppDatabase : RoomDatabase() {
+    abstract fun taskDao(): TaskDao
+    abstract fun timerStateDao(): TimerStateDao
+}
---FILE---
@@ -0,0 +1,11 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.Entity
+import androidx.room.PrimaryKey
+
+@Entity(tableName = "tasks")
+data class Task(
+    @PrimaryKey(autoGenerate = true) val id: Int = 0,
+    val name: String,
+    val completed: Boolean = false
+)
---FILE---
@@ -0,0 +1,19 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.*
+import kotlinx.coroutines.flow.Flow
+
+@Dao
+interface TaskDao {
+    @Query("SELECT * FROM tasks")
+    fun getTasks(): Flow<List<Task>>
+
+    @Insert(onConflict = OnConflictStrategy.REPLACE)
+    suspend fun insert(task: Task)
+
+    @Update
+    suspend fun update(task: Task)
+
+    @Delete
+    suspend fun delete(task: Task)
+}
---FILE---
@@ -0,0 +1,11 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.Entity
+import androidx.room.PrimaryKey
+
+@Entity(tableName = "timer_state")
+data class TimerState(
+    @PrimaryKey val id: Int = 0,
+    val remainingMillis: Long,
+    val isRunning: Boolean
+)
---FILE---
@@ -0,0 +1,20 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.Dao
+import androidx.room.Insert
+import androidx.room.OnConflictStrategy
+import androidx.room.Query
+import androidx.room.Update
+import kotlinx.coroutines.flow.Flow
+
+@Dao
+interface TimerStateDao {
+    @Query("SELECT * FROM timer_state WHERE id = 0")
+    fun observeState(): Flow<TimerState>
+
+    @Insert(onConflict = OnConflictStrategy.REPLACE)
+    suspend fun insert(state: TimerState)
+
+    @Update
+    suspend fun update(state: TimerState)
+}
---FILE---
@@ -0,0 +1,35 @@
+package com.example.pomodorowatch.di
+
+import android.content.Context
+import androidx.room.Room
+import com.example.pomodorowatch.data.AppDatabase
+import com.example.pomodorowatch.repository.TaskRepository
+import com.example.pomodorowatch.repository.TimerRepository
+import dagger.Module
+import dagger.Provides
+import dagger.hilt.InstallIn
+import dagger.hilt.android.qualifiers.ApplicationContext
+import dagger.hilt.components.SingletonComponent
+import javax.inject.Singleton
+
+@Module
+@InstallIn(SingletonComponent::class)
+object AppModule {
+
+    @Provides
+    @Singleton
+    fun provideDatabase(@ApplicationContext context: Context): AppDatabase =
+        Room.databaseBuilder(
+            context,
+            AppDatabase::class.java,
+            "pomodoro.db"
+        ).build()
+
+    @Provides
+    fun provideTaskRepository(db: AppDatabase): TaskRepository =
+        TaskRepository(db.taskDao())
+
+    @Provides
+    fun provideTimerRepository(db: AppDatabase): TimerRepository =
+        TimerRepository(db.timerStateDao())
+}
---FILE---
@@ -0,0 +1,12 @@
+package com.example.pomodorowatch.repository
+
+import com.example.pomodorowatch.data.Task
+import com.example.pomodorowatch.data.TaskDao
+import kotlinx.coroutines.flow.Flow
+
+class TaskRepository(private val dao: TaskDao) {
+    fun getTasks(): Flow<List<Task>> = dao.getTasks()
+    suspend fun addTask(task: Task) = dao.insert(task)
+    suspend fun updateTask(task: Task) = dao.update(task)
+    suspend fun deleteTask(task: Task) = dao.delete(task)
+}
---FILE---
@@ -0,0 +1,11 @@
+package com.example.pomodorowatch.repository
+
+import com.example.pomodorowatch.data.TimerState
+import com.example.pomodorowatch.data.TimerStateDao
+import kotlinx.coroutines.flow.Flow
+
+class TimerRepository(private val dao: TimerStateDao) {
+    fun observeState(): Flow<TimerState> = dao.observeState()
+    suspend fun saveState(state: TimerState) = dao.insert(state)
+    suspend fun updateState(state: TimerState) = dao.update(state)
+}
---FILE---
@@ -0,0 +1,78 @@
+package com.example.pomodorowatch.ui.screens
+
+import androidx.compose.foundation.layout.*
+import androidx.compose.foundation.lazy.LazyColumn
+import androidx.compose.foundation.lazy.items
+import androidx.compose.material3.*
+import androidx.compose.material.icons.Icons
+import androidx.compose.material.icons.filled.Delete
+import androidx.compose.runtime.*
+import androidx.compose.ui.Modifier
+import androidx.compose.ui.unit.dp
+import androidx.hilt.navigation.compose.hiltViewModel
+import androidx.lifecycle.ViewModel
+import androidx.lifecycle.viewModelScope
+import com.example.pomodorowatch.data.Task
+import com.example.pomodorowatch.repository.TaskRepository
+import dagger.hilt.android.lifecycle.HiltViewModel
+import kotlinx.coroutines.flow.MutableStateFlow
+import kotlinx.coroutines.flow.StateFlow
+import kotlinx.coroutines.launch
+import javax.inject.Inject
+
+@Composable
+fun TaskListScreen(viewModel: TaskListViewModel = hiltViewModel()) {
+    val tasks by viewModel.tasks.collectAsState(initial = emptyList())
+
+    Column(modifier = Modifier.fillMaxSize().padding(8.dp)) {
+        var text by remember { mutableStateOf("") }
+        Row {
+            TextField(value = text, onValueChange = { text = it }, modifier = Modifier.weight(1f))
+            Button(onClick = { viewModel.addTask(text); text = "" }) { Text("Add") }
+        }
+        Spacer(modifier = Modifier.height(8.dp))
+        LazyColumn {
+            items(tasks) { task ->
+                Row(verticalAlignment = Alignment.CenterVertically) {
+                    Checkbox(
+                        checked = task.completed,
+                        onCheckedChange = { viewModel.toggle(task) }
+                    )
+                    Text(task.name)
+                    Spacer(modifier = Modifier.weight(1f))
+                    IconButton(onClick = { viewModel.delete(task) }) {
+                        Icon(Icons.Filled.Delete, contentDescription = null)
+                    }
+                }
+            }
+        }
+    }
+}
+
+@HiltViewModel
+class TaskListViewModel @Inject constructor(
+    private val repository: TaskRepository
+) : ViewModel() {
+    private val _tasks = MutableStateFlow<List<Task>>(emptyList())
+    val tasks: StateFlow<List<Task>> = _tasks
+
+    init {
+        viewModelScope.launch {
+            repository.getTasks().collect { _tasks.value = it }
+        }
+    }
+
+    fun addTask(name: String) {
+        if (name.isNotBlank()) {
+            viewModelScope.launch { repository.addTask(Task(name = name)) }
+        }
+    }
+
+    fun toggle(task: Task) {
+        viewModelScope.launch { repository.updateTask(task.copy(completed = !task.completed)) }
+    }
+
+    fun delete(task: Task) {
+        viewModelScope.launch { repository.deleteTask(task) }
+    }
+}
---FILE---
@@ -0,0 +1,76 @@
+package com.example.pomodorowatch.ui.screens
+
+import androidx.compose.foundation.layout.*
+import androidx.compose.material3.Button
+import androidx.compose.material3.Text
+import androidx.compose.runtime.*
+import androidx.compose.ui.Alignment
+import androidx.compose.ui.Modifier
+import androidx.compose.ui.unit.dp
+import androidx.hilt.navigation.compose.hiltViewModel
+import androidx.lifecycle.ViewModel
+import androidx.lifecycle.viewModelScope
+import com.example.pomodorowatch.repository.TimerRepository
+import dagger.hilt.android.lifecycle.HiltViewModel
+import kotlinx.coroutines.delay
+import kotlinx.coroutines.launch
+import kotlinx.coroutines.flow.MutableStateFlow
+import kotlinx.coroutines.flow.StateFlow
+import com.example.pomodorowatch.data.TimerState
+import javax.inject.Inject
+
+@Composable
+fun TimerScreen(viewModel: TimerViewModel = hiltViewModel()) {
+    val state by viewModel.timerState.collectAsState()
+
+    Column(
+        modifier = Modifier.fillMaxSize(),
+        verticalArrangement = Arrangement.Center,
+        horizontalAlignment = Alignment.CenterHorizontally
+    ) {
+        Text(text = "Remaining: ${'$'}{state.remainingMillis / 1000}s")
+        Spacer(modifier = Modifier.height(8.dp))
+        Row {
+            Button(onClick = { viewModel.start() }) { Text("Start") }
+            Spacer(modifier = Modifier.width(4.dp))
+            Button(onClick = { viewModel.stop() }) { Text("Stop") }
+            Spacer(modifier = Modifier.width(4.dp))
+            Button(onClick = { viewModel.reset() }) { Text("Reset") }
+        }
+    }
+}
+
+@HiltViewModel
+class TimerViewModel @Inject constructor(
+    private val repository: TimerRepository
+) : ViewModel() {
+    private val defaultDuration = 25 * 60 * 1000L
+    private var _state = MutableStateFlow(TimerState(0, defaultDuration, false))
+    val timerState: StateFlow<TimerState> = _state
+
+    fun start() {
+        if (_state.value.isRunning) return
+        _state.value = _state.value.copy(isRunning = true)
+        tick()
+    }
+
+    fun stop() {
+        _state.value = _state.value.copy(isRunning = false)
+    }
+
+    fun reset() {
+        _state.value = TimerState(0, defaultDuration, false)
+    }
+
+    private fun tick() {
+        viewModelScope.launch {
+            while (_state.value.isRunning && _state.value.remainingMillis > 0) {
+                delay(1000)
+                _state.value = _state.value.copy(remainingMillis = _state.value.remainingMillis - 1000)
+            }
+            if (_state.value.remainingMillis <= 0) {
+                _state.value = _state.value.copy(isRunning = false)
+            }
+        }
+    }
+}
---FILE---
@@ -0,0 +1,6 @@
+package com.example.pomodorowatch.ui.theme
+
+import androidx.compose.ui.graphics.Color
+
+val RedPomodoro = Color(0xFFE57373)
+val GreenBreak = Color(0xFF81C784)
---FILE---
@@ -0,0 +1,18 @@
+package com.example.pomodorowatch.ui.theme
+
+import androidx.compose.material3.MaterialTheme
+import androidx.compose.material3.darkColorScheme
+import androidx.compose.runtime.Composable
+
+private val ColorScheme = darkColorScheme(
+    primary = RedPomodoro,
+    secondary = GreenBreak
+)
+
+@Composable
+fun PomodoroTheme(content: @Composable () -> Unit) {
+    MaterialTheme(
+        colorScheme = ColorScheme,
+        content = content
+    )
+}
---FILE---
@@ -0,0 +1,37 @@
+package com.example.pomodorowatch.watchface
+
+import androidx.wear.complications.datasource.ComplicationDataSourceService
+import androidx.wear.complications.datasource.ComplicationRequest
+import androidx.wear.complications.datasource.ComplicationRequestListener
+import androidx.wear.complications.data.ComplicationData
+import androidx.wear.complications.data.ComplicationType
+import androidx.wear.complications.data.RangedValueComplicationData
+import androidx.wear.complications.data.ComplicationText
+import kotlinx.coroutines.flow.first
+import kotlinx.coroutines.runBlocking
+import com.example.pomodorowatch.repository.TimerRepository
+import dagger.hilt.android.AndroidEntryPoint
+import javax.inject.Inject
+
+@AndroidEntryPoint
+class ComplicationDataSourceService : ComplicationDataSourceService() {
+    @Inject lateinit var timerRepository: TimerRepository
+
+    override fun onComplicationRequest(request: ComplicationRequest, listener: ComplicationRequestListener) {
+        val data = when (request.complicationType) {
+            ComplicationType.RANGED_VALUE -> createRangedValueData()
+            else -> null
+        }
+        if (data != null) listener.onComplicationData(data) else listener.onComplicationData(null)
+    }
+
+    private fun createRangedValueData(): ComplicationData {
+        val state = runBlocking { timerRepository.observeState().first() }
+        return RangedValueComplicationData.Builder(
+            value = state.remainingMillis / 1000f,
+            min = 0f,
+            max = 1500f,
+            text = ComplicationText.plainText("${'$'}{state.remainingMillis / 1000}s")
+        ).build()
+    }
+}
---FILE---
@@ -0,0 +1,54 @@
+package com.example.pomodorowatch.watchface
+
+import android.graphics.Rect
+import android.graphics.RectF
+import android.view.SurfaceHolder
+import androidx.compose.runtime.Composable
+import androidx.wear.watchface.CanvasType
+import androidx.wear.watchface.ComplicationSlotBounds
+import androidx.wear.watchface.ComplicationSlotsManager
+import androidx.wear.watchface.ComplicationType
+import androidx.wear.watchface.Renderer
+import androidx.wear.watchface.WatchFace
+import androidx.wear.watchface.WatchFaceService
+import androidx.wear.watchface.WatchState
+import androidx.wear.watchface.complications.data.ComplicationText
+import androidx.wear.watchface.style.CurrentUserStyleRepository
+import androidx.wear.watchface.style.UserStyleSchema
+import com.example.pomodorowatch.repository.TimerRepository
+import dagger.hilt.android.AndroidEntryPoint
+import javax.inject.Inject
+
+@AndroidEntryPoint
+class PomodoroWatchFaceService : WatchFaceService() {
+
+    @Inject lateinit var timerRepository: TimerRepository
+
+    override fun createUserStyleSchema() = UserStyleSchema(listOf())
+
+    override fun createComplicationSlotsManager(currentUserStyleRepository: CurrentUserStyleRepository): ComplicationSlotsManager {
+        val slot = androidx.wear.watchface.ComplicationSlot.createRoundRectComplicationSlotBuilder(
+            id = 1,
+            canvasComplicationFactory = { _, _ -> null },
+            supportedTypes = listOf(ComplicationType.RANGED_VALUE),
+            defaultDataSourcePolicy = null,
+            bounds = ComplicationSlotBounds(RectF(0.3f, 0.3f, 0.7f, 0.7f)),
+            screenReaderName = ComplicationText.plainText("Timer")
+        ).build()
+        return ComplicationSlotsManager(listOf(slot), currentUserStyleRepository)
+    }
+
+    override fun createWatchFace(
+        surfaceHolder: SurfaceHolder,
+        watchState: WatchState,
+        complicationSlotsManager: ComplicationSlotsManager,
+        currentUserStyleRepository: CurrentUserStyleRepository
+    ): WatchFace {
+        val renderer = object : Renderer.CanvasRenderer(surfaceHolder, currentUserStyleRepository, watchState, CanvasType.HARDWARE) {
+            override fun render(canvas: android.graphics.Canvas, bounds: Rect, zonedDateTime: java.time.ZonedDateTime) {
+                // draw nothing for now
+            }
+        }
+        return WatchFace(WatchFaceType.DIGITAL, renderer)
+    }
+}
---FILE---
@@ -0,0 +1,3 @@
+<resources>
+    <string name="app_name">Pomodoro Watch</string>
+</resources>
---FILE---
@@ -0,0 +1,3 @@
+<resources xmlns:tools="http://schemas.android.com/tools">
+    <style name="Theme.PomodoroWatch" parent="Theme.Material3.DayNight" />
+</resources>
---FILE---
@@ -0,0 +1,8 @@
+<?xml version="1.0" encoding="utf-8"?>
+<watch-face xmlns:android="http://schemas.android.com/apk/res/android"
+    xmlns:watchface="http://schemas.android.com/apk/res-auto">
+    <complication-slot
+        android:id="1"
+        watchface:bounds="10,10,90,90"
+        watchface:supportedTypes="RANGED_VALUE|SHORT_TEXT|LONG_TEXT|ICON" />
+</watch-face>
---FILE---
@@ -0,0 +1,15 @@
+buildscript {
+    repositories {
+        google()
+        mavenCentral()
+    }
+    dependencies {
+        classpath("com.google.dagger:hilt-android-gradle-plugin:2.48")
+    }
+}
+
+plugins {
+    id("com.android.application") apply false
+    id("org.jetbrains.kotlin.android") apply false
+    id("dagger.hilt.android.plugin") apply false
+}
---FILE---
@@ -0,0 +1,4 @@
+org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
+android.useAndroidX=true
+android.enableJetifier=true
+kotlin.code.style=official
---FILE---
@@ -0,0 +1,7 @@
+distributionBase=GRADLE_USER_HOME
+distributionPath=wrapper/dists
+distributionUrl=https\://services.gradle.org/distributions/gradle-8.1.0-bin.zip
+networkTimeout=10000
+validateDistributionUrl=true
+zipStoreBase=GRADLE_USER_HOME
+zipStorePath=wrapper/dists
---FILE---
@@ -0,0 +1,18 @@
+pluginManagement {
+    repositories {
+        gradlePluginPortal()
+        google()
+        mavenCentral()
+    }
+}
+
+dependencyResolutionManagement {
+    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
+    repositories {
+        google()
+        mavenCentral()
+    }
+}
+
+rootProject.name = "PomodoroWatchApp"
+include(":app")
---FILE---
@@ -0,0 +1,4 @@
+*.apk
+*.ap_
+/build/
+/.gradle/
---FILE---
@@ -0,0 +1,64 @@
+plugins {
+    id("com.android.application")
+    id("org.jetbrains.kotlin.android")
+    id("dagger.hilt.android.plugin")
+    kotlin("kapt")
+}
+
+android {
+    namespace = "com.example.pomodorowatch"
+    compileSdk = 35
+
+    defaultConfig {
+        applicationId = "com.example.pomodorowatch"
+        minSdk = 26
+        targetSdk = 35
+        versionCode = 1
+        versionName = "1.0"
+    }
+
+    buildTypes {
+        release {
+            isMinifyEnabled = true
+            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
+        }
+    }
+
+    compileOptions {
+        sourceCompatibility = JavaVersion.VERSION_17
+        targetCompatibility = JavaVersion.VERSION_17
+    }
+    kotlinOptions {
+        jvmTarget = "17"
+    }
+    buildFeatures {
+        compose = true
+    }
+    composeOptions {
+        kotlinCompilerExtensionVersion = "1.5.10"
+    }
+    packagingOptions {
+        resources.excludes += "/META-INF/{AL2.0,LGPL2.1}"
+    }
+}
+
+dependencies {
+    implementation("androidx.core:core-ktx:1.12.0")
+    implementation("androidx.activity:activity-compose:1.8.2")
+    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.6.2")
+    implementation("androidx.wear.compose:compose-material:1.2.1")
+    implementation("androidx.wear.compose:compose-foundation:1.2.1")
+    implementation("androidx.navigation:navigation-compose:2.7.7")
+    implementation("androidx.hilt:hilt-navigation-compose:1.1.0")
+    implementation("androidx.room:room-runtime:2.6.1")
+    kapt("androidx.room:room-compiler:2.6.1")
+    implementation("androidx.room:room-ktx:2.6.1")
+    implementation("com.google.dagger:hilt-android:2.48")
+    kapt("com.google.dagger:hilt-compiler:2.48")
+    implementation("androidx.work:work-runtime-ktx:2.8.1")
+    implementation("androidx.hilt:hilt-work:1.1.0")
+    kapt("androidx.hilt:hilt-compiler:1.1.0")
+    implementation("androidx.compose.ui:ui:1.6.0")
+    implementation("androidx.compose.ui:ui-tooling-preview:1.6.0")
+    debugImplementation("androidx.compose.ui:ui-tooling:1.6.0")
+}
---FILE---
@@ -0,0 +1,34 @@
+<manifest xmlns:android="http://schemas.android.com/apk/res/android"
+    package="com.example.pomodorowatch">
+
+    <application
+        android:name=".PomodoroApplication"
+        android:allowBackup="true"
+        android:label="@string/app_name"
+        android:theme="@style/Theme.PomodoroWatch">
+        <activity
+            android:name=".MainActivity"
+            android:exported="true">
+            <intent-filter>
+                <action android:name="android.intent.action.MAIN" />
+                <category android:name="android.intent.category.LAUNCHER" />
+            </intent-filter>
+        </activity>
+        <service
+            android:name=".watchface.PomodoroWatchFaceService"
+            android:exported="true"
+            android:permission="android.permission.BIND_WALLPAPER">
+            <intent-filter>
+                <action android:name="android.service.wallpaper.WallpaperService" />
+                <category android:name="com.google.android.wearable.watchface.category.WATCH_FACE" />
+            </intent-filter>
+            <meta-data
+                android:name="android.service.wallpaper"
+                android:resource="@xml/watch_face" />
+        </service>
+        <service
+            android:name=".watchface.ComplicationDataSourceService"
+            android:permission="android.permission.BIND_COMPLICATION_PROVIDER"
+            android:exported="true" />
+    </application>
+</manifest>
---FILE---
@@ -0,0 +1,20 @@
+package com.example.pomodorowatch
+
+import android.os.Bundle
+import androidx.activity.ComponentActivity
+import androidx.activity.compose.setContent
+import dagger.hilt.android.AndroidEntryPoint
+import com.example.pomodorowatch.ui.theme.PomodoroTheme
+import com.example.pomodorowatch.ui.screens.TimerScreen
+
+@AndroidEntryPoint
+class MainActivity : ComponentActivity() {
+    override fun onCreate(savedInstanceState: Bundle?) {
+        super.onCreate(savedInstanceState)
+        setContent {
+            PomodoroTheme {
+                TimerScreen()
+            }
+        }
+    }
+}
---FILE---
@@ -0,0 +1,7 @@
+package com.example.pomodorowatch
+
+import android.app.Application
+import dagger.hilt.android.HiltAndroidApp
+
+@HiltAndroidApp
+class PomodoroApplication : Application()
---FILE---
@@ -0,0 +1,25 @@
+package com.example.pomodorowatch
+
+import android.content.Context
+import android.content.ComponentName
+import androidx.hilt.work.HiltWorker
+import androidx.work.CoroutineWorker
+import androidx.work.WorkerParameters
+import androidx.wear.watchface.complications.data.ComplicationData
+import androidx.wear.watchface.complications.data.ComplicationDataSourceUpdateRequester
+import com.example.pomodorowatch.watchface.ComplicationDataSourceService
+import dagger.assisted.Assisted
+import dagger.assisted.AssistedInject
+
+@HiltWorker
+class TimerWorker @AssistedInject constructor(
+    @Assisted context: Context,
+    @Assisted params: WorkerParameters
+) : CoroutineWorker(context, params) {
+    override suspend fun doWork(): Result {
+        ComplicationDataSourceUpdateRequester
+            .create(applicationContext, ComponentName(applicationContext, ComplicationDataSourceService::class.java))
+            .requestUpdateAll()
+        return Result.success()
+    }
+}
---FILE---
@@ -0,0 +1,10 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.Database
+import androidx.room.RoomDatabase
+
+@Database(entities = [Task::class, TimerState::class], version = 1)
+abstract class AppDatabase : RoomDatabase() {
+    abstract fun taskDao(): TaskDao
+    abstract fun timerStateDao(): TimerStateDao
+}
---FILE---
@@ -0,0 +1,11 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.Entity
+import androidx.room.PrimaryKey
+
+@Entity(tableName = "tasks")
+data class Task(
+    @PrimaryKey(autoGenerate = true) val id: Int = 0,
+    val name: String,
+    val completed: Boolean = false
+)
---FILE---
@@ -0,0 +1,19 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.*
+import kotlinx.coroutines.flow.Flow
+
+@Dao
+interface TaskDao {
+    @Query("SELECT * FROM tasks")
+    fun getTasks(): Flow<List<Task>>
+
+    @Insert(onConflict = OnConflictStrategy.REPLACE)
+    suspend fun insert(task: Task)
+
+    @Update
+    suspend fun update(task: Task)
+
+    @Delete
+    suspend fun delete(task: Task)
+}
---FILE---
@@ -0,0 +1,11 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.Entity
+import androidx.room.PrimaryKey
+
+@Entity(tableName = "timer_state")
+data class TimerState(
+    @PrimaryKey val id: Int = 0,
+    val remainingMillis: Long,
+    val isRunning: Boolean
+)
---FILE---
@@ -0,0 +1,20 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.Dao
+import androidx.room.Insert
+import androidx.room.OnConflictStrategy
+import androidx.room.Query
+import androidx.room.Update
+import kotlinx.coroutines.flow.Flow
+
+@Dao
+interface TimerStateDao {
+    @Query("SELECT * FROM timer_state WHERE id = 0")
+    fun observeState(): Flow<TimerState>
+
+    @Insert(onConflict = OnConflictStrategy.REPLACE)
+    suspend fun insert(state: TimerState)
+
+    @Update
+    suspend fun update(state: TimerState)
+}
---FILE---
@@ -0,0 +1,35 @@
+package com.example.pomodorowatch.di
+
+import android.content.Context
+import androidx.room.Room
+import com.example.pomodorowatch.data.AppDatabase
+import com.example.pomodorowatch.repository.TaskRepository
+import com.example.pomodorowatch.repository.TimerRepository
+import dagger.Module
+import dagger.Provides
+import dagger.hilt.InstallIn
+import dagger.hilt.android.qualifiers.ApplicationContext
+import dagger.hilt.components.SingletonComponent
+import javax.inject.Singleton
+
+@Module
+@InstallIn(SingletonComponent::class)
+object AppModule {
+
+    @Provides
+    @Singleton
+    fun provideDatabase(@ApplicationContext context: Context): AppDatabase =
+        Room.databaseBuilder(
+            context,
+            AppDatabase::class.java,
+            "pomodoro.db"
+        ).build()
+
+    @Provides
+    fun provideTaskRepository(db: AppDatabase): TaskRepository =
+        TaskRepository(db.taskDao())
+
+    @Provides
+    fun provideTimerRepository(db: AppDatabase): TimerRepository =
+        TimerRepository(db.timerStateDao())
+}
---FILE---
@@ -0,0 +1,12 @@
+package com.example.pomodorowatch.repository
+
+import com.example.pomodorowatch.data.Task
+import com.example.pomodorowatch.data.TaskDao
+import kotlinx.coroutines.flow.Flow
+
+class TaskRepository(private val dao: TaskDao) {
+    fun getTasks(): Flow<List<Task>> = dao.getTasks()
+    suspend fun addTask(task: Task) = dao.insert(task)
+    suspend fun updateTask(task: Task) = dao.update(task)
+    suspend fun deleteTask(task: Task) = dao.delete(task)
+}
---FILE---
@@ -0,0 +1,11 @@
+package com.example.pomodorowatch.repository
+
+import com.example.pomodorowatch.data.TimerState
+import com.example.pomodorowatch.data.TimerStateDao
+import kotlinx.coroutines.flow.Flow
+
+class TimerRepository(private val dao: TimerStateDao) {
+    fun observeState(): Flow<TimerState> = dao.observeState()
+    suspend fun saveState(state: TimerState) = dao.insert(state)
+    suspend fun updateState(state: TimerState) = dao.update(state)
+}
---FILE---
@@ -0,0 +1,78 @@
+package com.example.pomodorowatch.ui.screens
+
+import androidx.compose.foundation.layout.*
+import androidx.compose.foundation.lazy.LazyColumn
+import androidx.compose.foundation.lazy.items
+import androidx.compose.material3.*
+import androidx.compose.material.icons.Icons
+import androidx.compose.material.icons.filled.Delete
+import androidx.compose.runtime.*
+import androidx.compose.ui.Modifier
+import androidx.compose.ui.unit.dp
+import androidx.hilt.navigation.compose.hiltViewModel
+import androidx.lifecycle.ViewModel
+import androidx.lifecycle.viewModelScope
+import com.example.pomodorowatch.data.Task
+import com.example.pomodorowatch.repository.TaskRepository
+import dagger.hilt.android.lifecycle.HiltViewModel
+import kotlinx.coroutines.flow.MutableStateFlow
+import kotlinx.coroutines.flow.StateFlow
+import kotlinx.coroutines.launch
+import javax.inject.Inject
+
+@Composable
+fun TaskListScreen(viewModel: TaskListViewModel = hiltViewModel()) {
+    val tasks by viewModel.tasks.collectAsState(initial = emptyList())
+
+    Column(modifier = Modifier.fillMaxSize().padding(8.dp)) {
+        var text by remember { mutableStateOf("") }
+        Row {
+            TextField(value = text, onValueChange = { text = it }, modifier = Modifier.weight(1f))
+            Button(onClick = { viewModel.addTask(text); text = "" }) { Text("Add") }
+        }
+        Spacer(modifier = Modifier.height(8.dp))
+        LazyColumn {
+            items(tasks) { task ->
+                Row(verticalAlignment = Alignment.CenterVertically) {
+                    Checkbox(
+                        checked = task.completed,
+                        onCheckedChange = { viewModel.toggle(task) }
+                    )
+                    Text(task.name)
+                    Spacer(modifier = Modifier.weight(1f))
+                    IconButton(onClick = { viewModel.delete(task) }) {
+                        Icon(Icons.Filled.Delete, contentDescription = null)
+                    }
+                }
+            }
+        }
+    }
+}
+
+@HiltViewModel
+class TaskListViewModel @Inject constructor(
+    private val repository: TaskRepository
+) : ViewModel() {
+    private val _tasks = MutableStateFlow<List<Task>>(emptyList())
+    val tasks: StateFlow<List<Task>> = _tasks
+
+    init {
+        viewModelScope.launch {
+            repository.getTasks().collect { _tasks.value = it }
+        }
+    }
+
+    fun addTask(name: String) {
+        if (name.isNotBlank()) {
+            viewModelScope.launch { repository.addTask(Task(name = name)) }
+        }
+    }
+
+    fun toggle(task: Task) {
+        viewModelScope.launch { repository.updateTask(task.copy(completed = !task.completed)) }
+    }
+
+    fun delete(task: Task) {
+        viewModelScope.launch { repository.deleteTask(task) }
+    }
+}
---FILE---
@@ -0,0 +1,76 @@
+package com.example.pomodorowatch.ui.screens
+
+import androidx.compose.foundation.layout.*
+import androidx.compose.material3.Button
+import androidx.compose.material3.Text
+import androidx.compose.runtime.*
+import androidx.compose.ui.Alignment
+import androidx.compose.ui.Modifier
+import androidx.compose.ui.unit.dp
+import androidx.hilt.navigation.compose.hiltViewModel
+import androidx.lifecycle.ViewModel
+import androidx.lifecycle.viewModelScope
+import com.example.pomodorowatch.repository.TimerRepository
+import dagger.hilt.android.lifecycle.HiltViewModel
+import kotlinx.coroutines.delay
+import kotlinx.coroutines.launch
+import kotlinx.coroutines.flow.MutableStateFlow
+import kotlinx.coroutines.flow.StateFlow
+import com.example.pomodorowatch.data.TimerState
+import javax.inject.Inject
+
+@Composable
+fun TimerScreen(viewModel: TimerViewModel = hiltViewModel()) {
+    val state by viewModel.timerState.collectAsState()
+
+    Column(
+        modifier = Modifier.fillMaxSize(),
+        verticalArrangement = Arrangement.Center,
+        horizontalAlignment = Alignment.CenterHorizontally
+    ) {
+        Text(text = "Remaining: ${'$'}{state.remainingMillis / 1000}s")
+        Spacer(modifier = Modifier.height(8.dp))
+        Row {
+            Button(onClick = { viewModel.start() }) { Text("Start") }
+            Spacer(modifier = Modifier.width(4.dp))
+            Button(onClick = { viewModel.stop() }) { Text("Stop") }
+            Spacer(modifier = Modifier.width(4.dp))
+            Button(onClick = { viewModel.reset() }) { Text("Reset") }
+        }
+    }
+}
+
+@HiltViewModel
+class TimerViewModel @Inject constructor(
+    private val repository: TimerRepository
+) : ViewModel() {
+    private val defaultDuration = 25 * 60 * 1000L
+    private var _state = MutableStateFlow(TimerState(0, defaultDuration, false))
+    val timerState: StateFlow<TimerState> = _state
+
+    fun start() {
+        if (_state.value.isRunning) return
+        _state.value = _state.value.copy(isRunning = true)
+        tick()
+    }
+
+    fun stop() {
+        _state.value = _state.value.copy(isRunning = false)
+    }
+
+    fun reset() {
+        _state.value = TimerState(0, defaultDuration, false)
+    }
+
+    private fun tick() {
+        viewModelScope.launch {
+            while (_state.value.isRunning && _state.value.remainingMillis > 0) {
+                delay(1000)
+                _state.value = _state.value.copy(remainingMillis = _state.value.remainingMillis - 1000)
+            }
+            if (_state.value.remainingMillis <= 0) {
+                _state.value = _state.value.copy(isRunning = false)
+            }
+        }
+    }
+}
---FILE---
@@ -0,0 +1,6 @@
+package com.example.pomodorowatch.ui.theme
+
+import androidx.compose.ui.graphics.Color
+
+val RedPomodoro = Color(0xFFE57373)
+val GreenBreak = Color(0xFF81C784)
---FILE---
@@ -0,0 +1,18 @@
+package com.example.pomodorowatch.ui.theme
+
+import androidx.compose.material3.MaterialTheme
+import androidx.compose.material3.darkColorScheme
+import androidx.compose.runtime.Composable
+
+private val ColorScheme = darkColorScheme(
+    primary = RedPomodoro,
+    secondary = GreenBreak
+)
+
+@Composable
+fun PomodoroTheme(content: @Composable () -> Unit) {
+    MaterialTheme(
+        colorScheme = ColorScheme,
+        content = content
+    )
+}
---FILE---
@@ -0,0 +1,37 @@
+package com.example.pomodorowatch.watchface
+
+import androidx.wear.complications.datasource.ComplicationDataSourceService
+import androidx.wear.complications.datasource.ComplicationRequest
+import androidx.wear.complications.datasource.ComplicationRequestListener
+import androidx.wear.complications.data.ComplicationData
+import androidx.wear.complications.data.ComplicationType
+import androidx.wear.complications.data.RangedValueComplicationData
+import androidx.wear.complications.data.ComplicationText
+import kotlinx.coroutines.flow.first
+import kotlinx.coroutines.runBlocking
+import com.example.pomodorowatch.repository.TimerRepository
+import dagger.hilt.android.AndroidEntryPoint
+import javax.inject.Inject
+
+@AndroidEntryPoint
+class ComplicationDataSourceService : ComplicationDataSourceService() {
+    @Inject lateinit var timerRepository: TimerRepository
+
+    override fun onComplicationRequest(request: ComplicationRequest, listener: ComplicationRequestListener) {
+        val data = when (request.complicationType) {
+            ComplicationType.RANGED_VALUE -> createRangedValueData()
+            else -> null
+        }
+        if (data != null) listener.onComplicationData(data) else listener.onComplicationData(null)
+    }
+
+    private fun createRangedValueData(): ComplicationData {
+        val state = runBlocking { timerRepository.observeState().first() }
+        return RangedValueComplicationData.Builder(
+            value = state.remainingMillis / 1000f,
+            min = 0f,
+            max = 1500f,
+            text = ComplicationText.plainText("${'$'}{state.remainingMillis / 1000}s")
+        ).build()
+    }
+}
---FILE---
@@ -0,0 +1,54 @@
+package com.example.pomodorowatch.watchface
+
+import android.graphics.Rect
+import android.graphics.RectF
+import android.view.SurfaceHolder
+import androidx.compose.runtime.Composable
+import androidx.wear.watchface.CanvasType
+import androidx.wear.watchface.ComplicationSlotBounds
+import androidx.wear.watchface.ComplicationSlotsManager
+import androidx.wear.watchface.ComplicationType
+import androidx.wear.watchface.Renderer
+import androidx.wear.watchface.WatchFace
+import androidx.wear.watchface.WatchFaceService
+import androidx.wear.watchface.WatchState
+import androidx.wear.watchface.complications.data.ComplicationText
+import androidx.wear.watchface.style.CurrentUserStyleRepository
+import androidx.wear.watchface.style.UserStyleSchema
+import com.example.pomodorowatch.repository.TimerRepository
+import dagger.hilt.android.AndroidEntryPoint
+import javax.inject.Inject
+
+@AndroidEntryPoint
+class PomodoroWatchFaceService : WatchFaceService() {
+
+    @Inject lateinit var timerRepository: TimerRepository
+
+    override fun createUserStyleSchema() = UserStyleSchema(listOf())
+
+    override fun createComplicationSlotsManager(currentUserStyleRepository: CurrentUserStyleRepository): ComplicationSlotsManager {
+        val slot = androidx.wear.watchface.ComplicationSlot.createRoundRectComplicationSlotBuilder(
+            id = 1,
+            canvasComplicationFactory = { _, _ -> null },
+            supportedTypes = listOf(ComplicationType.RANGED_VALUE),
+            defaultDataSourcePolicy = null,
+            bounds = ComplicationSlotBounds(RectF(0.3f, 0.3f, 0.7f, 0.7f)),
+            screenReaderName = ComplicationText.plainText("Timer")
+        ).build()
+        return ComplicationSlotsManager(listOf(slot), currentUserStyleRepository)
+    }
+
+    override fun createWatchFace(
+        surfaceHolder: SurfaceHolder,
+        watchState: WatchState,
+        complicationSlotsManager: ComplicationSlotsManager,
+        currentUserStyleRepository: CurrentUserStyleRepository
+    ): WatchFace {
+        val renderer = object : Renderer.CanvasRenderer(surfaceHolder, currentUserStyleRepository, watchState, CanvasType.HARDWARE) {
+            override fun render(canvas: android.graphics.Canvas, bounds: Rect, zonedDateTime: java.time.ZonedDateTime) {
+                // draw nothing for now
+            }
+        }
+        return WatchFace(WatchFaceType.DIGITAL, renderer)
+    }
+}
---FILE---
@@ -0,0 +1,3 @@
+<resources>
+    <string name="app_name">Pomodoro Watch</string>
+</resources>
---FILE---
@@ -0,0 +1,3 @@
+<resources xmlns:tools="http://schemas.android.com/tools">
+    <style name="Theme.PomodoroWatch" parent="Theme.Material3.DayNight" />
+</resources>
---FILE---
@@ -0,0 +1,8 @@
+<?xml version="1.0" encoding="utf-8"?>
+<watch-face xmlns:android="http://schemas.android.com/apk/res/android"
+    xmlns:watchface="http://schemas.android.com/apk/res-auto">
+    <complication-slot
+        android:id="1"
+        watchface:bounds="10,10,90,90"
+        watchface:supportedTypes="RANGED_VALUE|SHORT_TEXT|LONG_TEXT|ICON" />
+</watch-face>
---FILE---
@@ -0,0 +1,15 @@
+buildscript {
+    repositories {
+        google()
+        mavenCentral()
+    }
+    dependencies {
+        classpath("com.google.dagger:hilt-android-gradle-plugin:2.48")
+    }
+}
+
+plugins {
+    id("com.android.application") apply false
+    id("org.jetbrains.kotlin.android") apply false
+    id("dagger.hilt.android.plugin") apply false
+}
---FILE---
@@ -0,0 +1,4 @@
+org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
+android.useAndroidX=true
+android.enableJetifier=true
+kotlin.code.style=official
---FILE---
@@ -0,0 +1,7 @@
+distributionBase=GRADLE_USER_HOME
+distributionPath=wrapper/dists
+distributionUrl=https\://services.gradle.org/distributions/gradle-8.1.0-bin.zip
+networkTimeout=10000
+validateDistributionUrl=true
+zipStoreBase=GRADLE_USER_HOME
+zipStorePath=wrapper/dists
---FILE---
@@ -0,0 +1,18 @@
+pluginManagement {
+    repositories {
+        gradlePluginPortal()
+        google()
+        mavenCentral()
+    }
+}
+
+dependencyResolutionManagement {
+    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
+    repositories {
+        google()
+        mavenCentral()
+    }
+}
+
+rootProject.name = "PomodoroWatchApp"
+include(":app")
---FILE---
@@ -1,20 +1,18 @@
 <component name="ProjectRunConfigurationManager">
   <configuration default="false" name="Messaging Tile" type="AndroidTileConfigurationType" factoryName="AndroidTileConfigurationFactory" show_console_on_std_err="false" show_console_on_std_out="false">
-    <module name="SampleTiles.app" />
     <option name="allowRunningInParallel" value="false" />
     <option name="projectPathOnTarget" />
     <option name="selectedOptions">
       <list />
     </option>
     <LaunchOptions>
-      <option name="componentName" value="com.example.wear.tiles.messaging.MessagingTileService" />
+      <option name="componentName" />
     </LaunchOptions>
     <DeployOptions>
       <option name="pmInstallFlags" value="" />
     </DeployOptions>
     <method v="2">
       <option name="Make" enabled="true" />
-      <option name="Android.Gradle.BeforeRunTask" enabled="true" />
     </method>
   </configuration>
 </component>
\ No newline at end of file
---FILE---
@@ -0,0 +1,4 @@
+*.apk
+*.ap_
+/build/
+/.gradle/
---FILE---
@@ -0,0 +1,64 @@
+plugins {
+    id("com.android.application")
+    id("org.jetbrains.kotlin.android")
+    id("dagger.hilt.android.plugin")
+    kotlin("kapt")
+}
+
+android {
+    namespace = "com.example.pomodorowatch"
+    compileSdk = 35
+
+    defaultConfig {
+        applicationId = "com.example.pomodorowatch"
+        minSdk = 26
+        targetSdk = 35
+        versionCode = 1
+        versionName = "1.0"
+    }
+
+    buildTypes {
+        release {
+            isMinifyEnabled = true
+            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
+        }
+    }
+
+    compileOptions {
+        sourceCompatibility = JavaVersion.VERSION_17
+        targetCompatibility = JavaVersion.VERSION_17
+    }
+    kotlinOptions {
+        jvmTarget = "17"
+    }
+    buildFeatures {
+        compose = true
+    }
+    composeOptions {
+        kotlinCompilerExtensionVersion = "1.5.10"
+    }
+    packagingOptions {
+        resources.excludes += "/META-INF/{AL2.0,LGPL2.1}"
+    }
+}
+
+dependencies {
+    implementation("androidx.core:core-ktx:1.12.0")
+    implementation("androidx.activity:activity-compose:1.8.2")
+    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.6.2")
+    implementation("androidx.wear.compose:compose-material:1.2.1")
+    implementation("androidx.wear.compose:compose-foundation:1.2.1")
+    implementation("androidx.navigation:navigation-compose:2.7.7")
+    implementation("androidx.hilt:hilt-navigation-compose:1.1.0")
+    implementation("androidx.room:room-runtime:2.6.1")
+    kapt("androidx.room:room-compiler:2.6.1")
+    implementation("androidx.room:room-ktx:2.6.1")
+    implementation("com.google.dagger:hilt-android:2.48")
+    kapt("com.google.dagger:hilt-compiler:2.48")
+    implementation("androidx.work:work-runtime-ktx:2.8.1")
+    implementation("androidx.hilt:hilt-work:1.1.0")
+    kapt("androidx.hilt:hilt-compiler:1.1.0")
+    implementation("androidx.compose.ui:ui:1.6.0")
+    implementation("androidx.compose.ui:ui-tooling-preview:1.6.0")
+    debugImplementation("androidx.compose.ui:ui-tooling:1.6.0")
+}
---FILE---
@@ -0,0 +1,34 @@
+<manifest xmlns:android="http://schemas.android.com/apk/res/android"
+    package="com.example.pomodorowatch">
+
+    <application
+        android:name=".PomodoroApplication"
+        android:allowBackup="true"
+        android:label="@string/app_name"
+        android:theme="@style/Theme.PomodoroWatch">
+        <activity
+            android:name=".MainActivity"
+            android:exported="true">
+            <intent-filter>
+                <action android:name="android.intent.action.MAIN" />
+                <category android:name="android.intent.category.LAUNCHER" />
+            </intent-filter>
+        </activity>
+        <service
+            android:name=".watchface.PomodoroWatchFaceService"
+            android:exported="true"
+            android:permission="android.permission.BIND_WALLPAPER">
+            <intent-filter>
+                <action android:name="android.service.wallpaper.WallpaperService" />
+                <category android:name="com.google.android.wearable.watchface.category.WATCH_FACE" />
+            </intent-filter>
+            <meta-data
+                android:name="android.service.wallpaper"
+                android:resource="@xml/watch_face" />
+        </service>
+        <service
+            android:name=".watchface.ComplicationDataSourceService"
+            android:permission="android.permission.BIND_COMPLICATION_PROVIDER"
+            android:exported="true" />
+    </application>
+</manifest>
---FILE---
@@ -0,0 +1,20 @@
+package com.example.pomodorowatch
+
+import android.os.Bundle
+import androidx.activity.ComponentActivity
+import androidx.activity.compose.setContent
+import dagger.hilt.android.AndroidEntryPoint
+import com.example.pomodorowatch.ui.theme.PomodoroTheme
+import com.example.pomodorowatch.ui.screens.TimerScreen
+
+@AndroidEntryPoint
+class MainActivity : ComponentActivity() {
+    override fun onCreate(savedInstanceState: Bundle?) {
+        super.onCreate(savedInstanceState)
+        setContent {
+            PomodoroTheme {
+                TimerScreen()
+            }
+        }
+    }
+}
---FILE---
@@ -0,0 +1,7 @@
+package com.example.pomodorowatch
+
+import android.app.Application
+import dagger.hilt.android.HiltAndroidApp
+
+@HiltAndroidApp
+class PomodoroApplication : Application()
---FILE---
@@ -0,0 +1,25 @@
+package com.example.pomodorowatch
+
+import android.content.Context
+import android.content.ComponentName
+import androidx.hilt.work.HiltWorker
+import androidx.work.CoroutineWorker
+import androidx.work.WorkerParameters
+import androidx.wear.watchface.complications.data.ComplicationData
+import androidx.wear.watchface.complications.data.ComplicationDataSourceUpdateRequester
+import com.example.pomodorowatch.watchface.ComplicationDataSourceService
+import dagger.assisted.Assisted
+import dagger.assisted.AssistedInject
+
+@HiltWorker
+class TimerWorker @AssistedInject constructor(
+    @Assisted context: Context,
+    @Assisted params: WorkerParameters
+) : CoroutineWorker(context, params) {
+    override suspend fun doWork(): Result {
+        ComplicationDataSourceUpdateRequester
+            .create(applicationContext, ComponentName(applicationContext, ComplicationDataSourceService::class.java))
+            .requestUpdateAll()
+        return Result.success()
+    }
+}
---FILE---
@@ -0,0 +1,10 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.Database
+import androidx.room.RoomDatabase
+
+@Database(entities = [Task::class, TimerState::class], version = 1)
+abstract class AppDatabase : RoomDatabase() {
+    abstract fun taskDao(): TaskDao
+    abstract fun timerStateDao(): TimerStateDao
+}
---FILE---
@@ -0,0 +1,11 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.Entity
+import androidx.room.PrimaryKey
+
+@Entity(tableName = "tasks")
+data class Task(
+    @PrimaryKey(autoGenerate = true) val id: Int = 0,
+    val name: String,
+    val completed: Boolean = false
+)
---FILE---
@@ -0,0 +1,19 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.*
+import kotlinx.coroutines.flow.Flow
+
+@Dao
+interface TaskDao {
+    @Query("SELECT * FROM tasks")
+    fun getTasks(): Flow<List<Task>>
+
+    @Insert(onConflict = OnConflictStrategy.REPLACE)
+    suspend fun insert(task: Task)
+
+    @Update
+    suspend fun update(task: Task)
+
+    @Delete
+    suspend fun delete(task: Task)
+}
---FILE---
@@ -0,0 +1,11 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.Entity
+import androidx.room.PrimaryKey
+
+@Entity(tableName = "timer_state")
+data class TimerState(
+    @PrimaryKey val id: Int = 0,
+    val remainingMillis: Long,
+    val isRunning: Boolean
+)
---FILE---
@@ -0,0 +1,20 @@
+package com.example.pomodorowatch.data
+
+import androidx.room.Dao
+import androidx.room.Insert
+import androidx.room.OnConflictStrategy
+import androidx.room.Query
+import androidx.room.Update
+import kotlinx.coroutines.flow.Flow
+
+@Dao
+interface TimerStateDao {
+    @Query("SELECT * FROM timer_state WHERE id = 0")
+    fun observeState(): Flow<TimerState>
+
+    @Insert(onConflict = OnConflictStrategy.REPLACE)
+    suspend fun insert(state: TimerState)
+
+    @Update
+    suspend fun update(state: TimerState)
+}
---FILE---
@@ -0,0 +1,35 @@
+package com.example.pomodorowatch.di
+
+import android.content.Context
+import androidx.room.Room
+import com.example.pomodorowatch.data.AppDatabase
+import com.example.pomodorowatch.repository.TaskRepository
+import com.example.pomodorowatch.repository.TimerRepository
+import dagger.Module
+import dagger.Provides
+import dagger.hilt.InstallIn
+import dagger.hilt.android.qualifiers.ApplicationContext
+import dagger.hilt.components.SingletonComponent
+import javax.inject.Singleton
+
+@Module
+@InstallIn(SingletonComponent::class)
+object AppModule {
+
+    @Provides
+    @Singleton
+    fun provideDatabase(@ApplicationContext context: Context): AppDatabase =
+        Room.databaseBuilder(
+            context,
+            AppDatabase::class.java,
+            "pomodoro.db"
+        ).build()
+
+    @Provides
+    fun provideTaskRepository(db: AppDatabase): TaskRepository =
+        TaskRepository(db.taskDao())
+
+    @Provides
+    fun provideTimerRepository(db: AppDatabase): TimerRepository =
+        TimerRepository(db.timerStateDao())
+}
---FILE---
@@ -0,0 +1,12 @@
+package com.example.pomodorowatch.repository
+
+import com.example.pomodorowatch.data.Task
+import com.example.pomodorowatch.data.TaskDao
+import kotlinx.coroutines.flow.Flow
+
+class TaskRepository(private val dao: TaskDao) {
+    fun getTasks(): Flow<List<Task>> = dao.getTasks()
+    suspend fun addTask(task: Task) = dao.insert(task)
+    suspend fun updateTask(task: Task) = dao.update(task)
+    suspend fun deleteTask(task: Task) = dao.delete(task)
+}
---FILE---
@@ -0,0 +1,11 @@
+package com.example.pomodorowatch.repository
+
+import com.example.pomodorowatch.data.TimerState
+import com.example.pomodorowatch.data.TimerStateDao
+import kotlinx.coroutines.flow.Flow
+
+class TimerRepository(private val dao: TimerStateDao) {
+    fun observeState(): Flow<TimerState> = dao.observeState()
+    suspend fun saveState(state: TimerState) = dao.insert(state)
+    suspend fun updateState(state: TimerState) = dao.update(state)
+}
---FILE---
@@ -0,0 +1,78 @@
+package com.example.pomodorowatch.ui.screens
+
+import androidx.compose.foundation.layout.*
+import androidx.compose.foundation.lazy.LazyColumn
+import androidx.compose.foundation.lazy.items
+import androidx.compose.material3.*
+import androidx.compose.material.icons.Icons
+import androidx.compose.material.icons.filled.Delete
+import androidx.compose.runtime.*
+import androidx.compose.ui.Modifier
+import androidx.compose.ui.unit.dp
+import androidx.hilt.navigation.compose.hiltViewModel
+import androidx.lifecycle.ViewModel
+import androidx.lifecycle.viewModelScope
+import com.example.pomodorowatch.data.Task
+import com.example.pomodorowatch.repository.TaskRepository
+import dagger.hilt.android.lifecycle.HiltViewModel
+import kotlinx.coroutines.flow.MutableStateFlow
+import kotlinx.coroutines.flow.StateFlow
+import kotlinx.coroutines.launch
+import javax.inject.Inject
+
+@Composable
+fun TaskListScreen(viewModel: TaskListViewModel = hiltViewModel()) {
+    val tasks by viewModel.tasks.collectAsState(initial = emptyList())
+
+    Column(modifier = Modifier.fillMaxSize().padding(8.dp)) {
+        var text by remember { mutableStateOf("") }
+        Row {
+            TextField(value = text, onValueChange = { text = it }, modifier = Modifier.weight(1f))
+            Button(onClick = { viewModel.addTask(text); text = "" }) { Text("Add") }
+        }
+        Spacer(modifier = Modifier.height(8.dp))
+        LazyColumn {
+            items(tasks) { task ->
+                Row(verticalAlignment = Alignment.CenterVertically) {
+                    Checkbox(
+                        checked = task.completed,
+                        onCheckedChange = { viewModel.toggle(task) }
+                    )
+                    Text(task.name)
+                    Spacer(modifier = Modifier.weight(1f))
+                    IconButton(onClick = { viewModel.delete(task) }) {
+                        Icon(Icons.Filled.Delete, contentDescription = null)
+                    }
+                }
+            }
+        }
+    }
+}
+
+@HiltViewModel
+class TaskListViewModel @Inject constructor(
+    private val repository: TaskRepository
+) : ViewModel() {
+    private val _tasks = MutableStateFlow<List<Task>>(emptyList())
+    val tasks: StateFlow<List<Task>> = _tasks
+
+    init {
+        viewModelScope.launch {
+            repository.getTasks().collect { _tasks.value = it }
+        }
+    }
+
+    fun addTask(name: String) {
+        if (name.isNotBlank()) {
+            viewModelScope.launch { repository.addTask(Task(name = name)) }
+        }
+    }
+
+    fun toggle(task: Task) {
+        viewModelScope.launch { repository.updateTask(task.copy(completed = !task.completed)) }
+    }
+
+    fun delete(task: Task) {
+        viewModelScope.launch { repository.deleteTask(task) }
+    }
+}
---FILE---
@@ -0,0 +1,76 @@
+package com.example.pomodorowatch.ui.screens
+
+import androidx.compose.foundation.layout.*
+import androidx.compose.material3.Button
+import androidx.compose.material3.Text
+import androidx.compose.runtime.*
+import androidx.compose.ui.Alignment
+import androidx.compose.ui.Modifier
+import androidx.compose.ui.unit.dp
+import androidx.hilt.navigation.compose.hiltViewModel
+import androidx.lifecycle.ViewModel
+import androidx.lifecycle.viewModelScope
+import com.example.pomodorowatch.repository.TimerRepository
+import dagger.hilt.android.lifecycle.HiltViewModel
+import kotlinx.coroutines.delay
+import kotlinx.coroutines.launch
+import kotlinx.coroutines.flow.MutableStateFlow
+import kotlinx.coroutines.flow.StateFlow
+import com.example.pomodorowatch.data.TimerState
+import javax.inject.Inject
+
+@Composable
+fun TimerScreen(viewModel: TimerViewModel = hiltViewModel()) {
+    val state by viewModel.timerState.collectAsState()
+
+    Column(
+        modifier = Modifier.fillMaxSize(),
+        verticalArrangement = Arrangement.Center,
+        horizontalAlignment = Alignment.CenterHorizontally
+    ) {
+        Text(text = "Remaining: ${'$'}{state.remainingMillis / 1000}s")
+        Spacer(modifier = Modifier.height(8.dp))
+        Row {
+            Button(onClick = { viewModel.start() }) { Text("Start") }
+            Spacer(modifier = Modifier.width(4.dp))
+            Button(onClick = { viewModel.stop() }) { Text("Stop") }
+            Spacer(modifier = Modifier.width(4.dp))
+            Button(onClick = { viewModel.reset() }) { Text("Reset") }
+        }
+    }
+}
+
+@HiltViewModel
+class TimerViewModel @Inject constructor(
+    private val repository: TimerRepository
+) : ViewModel() {
+    private val defaultDuration = 25 * 60 * 1000L
+    private var _state = MutableStateFlow(TimerState(0, defaultDuration, false))
+    val timerState: StateFlow<TimerState> = _state
+
+    fun start() {
+        if (_state.value.isRunning) return
+        _state.value = _state.value.copy(isRunning = true)
+        tick()
+    }
+
+    fun stop() {
+        _state.value = _state.value.copy(isRunning = false)
+    }
+
+    fun reset() {
+        _state.value = TimerState(0, defaultDuration, false)
+    }
+
+    private fun tick() {
+        viewModelScope.launch {
+            while (_state.value.isRunning && _state.value.remainingMillis > 0) {
+                delay(1000)
+                _state.value = _state.value.copy(remainingMillis = _state.value.remainingMillis - 1000)
+            }
+            if (_state.value.remainingMillis <= 0) {
+                _state.value = _state.value.copy(isRunning = false)
+            }
+        }
+    }
+}
---FILE---
@@ -0,0 +1,6 @@
+package com.example.pomodorowatch.ui.theme
+
+import androidx.compose.ui.graphics.Color
+
+val RedPomodoro = Color(0xFFE57373)
+val GreenBreak = Color(0xFF81C784)
---FILE---
@@ -0,0 +1,18 @@
+package com.example.pomodorowatch.ui.theme
+
+import androidx.compose.material3.MaterialTheme
+import androidx.compose.material3.darkColorScheme
+import androidx.compose.runtime.Composable
+
+private val ColorScheme = darkColorScheme(
+    primary = RedPomodoro,
+    secondary = GreenBreak
+)
+
+@Composable
+fun PomodoroTheme(content: @Composable () -> Unit) {
+    MaterialTheme(
+        colorScheme = ColorScheme,
+        content = content
+    )
+}
---FILE---
@@ -0,0 +1,37 @@
+package com.example.pomodorowatch.watchface
+
+import androidx.wear.complications.datasource.ComplicationDataSourceService
+import androidx.wear.complications.datasource.ComplicationRequest
+import androidx.wear.complications.datasource.ComplicationRequestListener
+import androidx.wear.complications.data.ComplicationData
+import androidx.wear.complications.data.ComplicationType
+import androidx.wear.complications.data.RangedValueComplicationData
+import androidx.wear.complications.data.ComplicationText
+import kotlinx.coroutines.flow.first
+import kotlinx.coroutines.runBlocking
+import com.example.pomodorowatch.repository.TimerRepository
+import dagger.hilt.android.AndroidEntryPoint
+import javax.inject.Inject
+
+@AndroidEntryPoint
+class ComplicationDataSourceService : ComplicationDataSourceService() {
+    @Inject lateinit var timerRepository: TimerRepository
+
+    override fun onComplicationRequest(request: ComplicationRequest, listener: ComplicationRequestListener) {
+        val data = when (request.complicationType) {
+            ComplicationType.RANGED_VALUE -> createRangedValueData()
+            else -> null
+        }
+        if (data != null) listener.onComplicationData(data) else listener.onComplicationData(null)
+    }
+
+    private fun createRangedValueData(): ComplicationData {
+        val state = runBlocking { timerRepository.observeState().first() }
+        return RangedValueComplicationData.Builder(
+            value = state.remainingMillis / 1000f,
+            min = 0f,
+            max = 1500f,
+            text = ComplicationText.plainText("${'$'}{state.remainingMillis / 1000}s")
+        ).build()
+    }
+}
---FILE---
@@ -0,0 +1,54 @@
+package com.example.pomodorowatch.watchface
+
+import android.graphics.Rect
+import android.graphics.RectF
+import android.view.SurfaceHolder
+import androidx.compose.runtime.Composable
+import androidx.wear.watchface.CanvasType
+import androidx.wear.watchface.ComplicationSlotBounds
+import androidx.wear.watchface.ComplicationSlotsManager
+import androidx.wear.watchface.ComplicationType
+import androidx.wear.watchface.Renderer
+import androidx.wear.watchface.WatchFace
+import androidx.wear.watchface.WatchFaceService
+import androidx.wear.watchface.WatchState
+import androidx.wear.watchface.complications.data.ComplicationText
+import androidx.wear.watchface.style.CurrentUserStyleRepository
+import androidx.wear.watchface.style.UserStyleSchema
+import com.example.pomodorowatch.repository.TimerRepository
+import dagger.hilt.android.AndroidEntryPoint
+import javax.inject.Inject
+
+@AndroidEntryPoint
+class PomodoroWatchFaceService : WatchFaceService() {
+
+    @Inject lateinit var timerRepository: TimerRepository
+
+    override fun createUserStyleSchema() = UserStyleSchema(listOf())
+
+    override fun createComplicationSlotsManager(currentUserStyleRepository: CurrentUserStyleRepository): ComplicationSlotsManager {
+        val slot = androidx.wear.watchface.ComplicationSlot.createRoundRectComplicationSlotBuilder(
+            id = 1,
+            canvasComplicationFactory = { _, _ -> null },
+            supportedTypes = listOf(ComplicationType.RANGED_VALUE),
+            defaultDataSourcePolicy = null,
+            bounds = ComplicationSlotBounds(RectF(0.3f, 0.3f, 0.7f, 0.7f)),
+            screenReaderName = ComplicationText.plainText("Timer")
+        ).build()
+        return ComplicationSlotsManager(listOf(slot), currentUserStyleRepository)
+    }
+
+    override fun createWatchFace(
+        surfaceHolder: SurfaceHolder,
+        watchState: WatchState,
+        complicationSlotsManager: ComplicationSlotsManager,
+        currentUserStyleRepository: CurrentUserStyleRepository
+    ): WatchFace {
+        val renderer = object : Renderer.CanvasRenderer(surfaceHolder, currentUserStyleRepository, watchState, CanvasType.HARDWARE) {
+            override fun render(canvas: android.graphics.Canvas, bounds: Rect, zonedDateTime: java.time.ZonedDateTime) {
+                // draw nothing for now
+            }
+        }
+        return WatchFace(WatchFaceType.DIGITAL, renderer)
+    }
+}
---FILE---
@@ -0,0 +1,3 @@
+<resources>
+    <string name="app_name">Pomodoro Watch</string>
+</resources>
---FILE---
@@ -0,0 +1,3 @@
+<resources xmlns:tools="http://schemas.android.com/tools">
+    <style name="Theme.PomodoroWatch" parent="Theme.Material3.DayNight" />
+</resources>
---FILE---
@@ -0,0 +1,8 @@
+<?xml version="1.0" encoding="utf-8"?>
+<watch-face xmlns:android="http://schemas.android.com/apk/res/android"
+    xmlns:watchface="http://schemas.android.com/apk/res-auto">
+    <complication-slot
+        android:id="1"
+        watchface:bounds="10,10,90,90"
+        watchface:supportedTypes="RANGED_VALUE|SHORT_TEXT|LONG_TEXT|ICON" />
+</watch-face>
---FILE---
@@ -0,0 +1,15 @@
+buildscript {
+    repositories {
+        google()
+        mavenCentral()
+    }
+    dependencies {
+        classpath("com.google.dagger:hilt-android-gradle-plugin:2.48")
+    }
+}
+
+plugins {
+    id("com.android.application") apply false
+    id("org.jetbrains.kotlin.android") apply false
+    id("dagger.hilt.android.plugin") apply false
+}
---FILE---
@@ -0,0 +1,4 @@
+org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
+android.useAndroidX=true
+android.enableJetifier=true
+kotlin.code.style=official
---FILE---
@@ -0,0 +1,7 @@
+distributionBase=GRADLE_USER_HOME
+distributionPath=wrapper/dists
+distributionUrl=https\://services.gradle.org/distributions/gradle-8.1.0-bin.zip
+networkTimeout=10000
+validateDistributionUrl=true
+zipStoreBase=GRADLE_USER_HOME
+zipStorePath=wrapper/dists
---FILE---
@@ -0,0 +1,18 @@
+pluginManagement {
+    repositories {
+        gradlePluginPortal()
+        google()
+        mavenCentral()
+    }
+}
+
+dependencyResolutionManagement {
+    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
+    repositories {
+        google()
+        mavenCentral()
+    }
+}
+
+rootProject.name = "PomodoroWatchApp"
+include(":app")
---FILE---
@@ -1,20 +1,18 @@
 <component name="ProjectRunConfigurationManager">
   <configuration default="false" name="Messaging Tile" type="AndroidTileConfigurationType" factoryName="AndroidTileConfigurationFactory" show_console_on_std_err="false" show_console_on_std_out="false">
-    <module name="SampleTiles.app" />
     <option name="allowRunningInParallel" value="false" />
     <option name="projectPathOnTarget" />
     <option name="selectedOptions">
       <list />
     </option>
     <LaunchOptions>
-      <option name="componentName" value="com.example.wear.tiles.messaging.MessagingTileService" />
+      <option name="componentName" />
     </LaunchOptions>
     <DeployOptions>
       <option name="pmInstallFlags" value="" />
     </DeployOptions>
     <method v="2">
       <option name="Make" enabled="true" />
-      <option name="Android.Gradle.BeforeRunTask" enabled="true" />
     </method>
   </configuration>
 </component>
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description is completely empty, providing no information about the substantial code changes that create a complete Pomodoro timer app for Galaxy Watch 6.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** While the title accurately describes generating a pomodoro timer app, the description body is empty and fails to document the extensive implementation including timer functionality, task management, watch face integration, and database setup.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The title matches the code changes, but the empty description body omits all details about the implementation, making it a case of incomplete description that understates the scope of changes.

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

The PR description body is completely empty, providing no information about the extensive code changes that create a complete Pomodoro timer application with timer functionality, task management, watch face service, complications, Room database, Hilt dependency injection, and all necessary configuration files.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
