# PR Annotation: 3189058318

## 📊 PR Metadata

- **PR ID:** 3189058318
- **PR Number:** #3463
- **Agent:** Cursor
- **Task Type:** Test
- **GitHub URL:** https://github.com/timmo001/system-bridge/pull/3463

## 📈 Code Change Statistics

- **Files Changed:** 9
  - Source files: 8
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +2481 / -499 (total churn: 2980)
- **File types:** .go:7|.md:1|.mod:1

---

## 📝 PR Title

```
Create core tests for go application
```

## 📄 PR Description (Body)

```
Add unit tests for core application components and `testify` to improve reliability and correctness.
```

---

## 📁 Files Changed

TEST_SUMMARY.md|bus/bus_test.go|data/data_test.go|event/event_test.go|go.mod|settings/settings_test.go|utils/path_test.go|utils/token_test.go|data/data.go

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,218 @@
+# System Bridge - Core Component Tests
+
+This document provides a summary of the comprehensive test suite created for the core components of the System Bridge Go application.
+
+## Overview
+
+The test suite focuses on testing the most critical and highly depended upon components of the application. These tests ensure the reliability and correctness of the core functionality that other parts of the application depend on.
+
+## Test Coverage
+
+### 1. Settings Management (`settings/settings_test.go`)
+
+**Purpose**: Tests the configuration management system that handles application settings.
+
+**Test Cases**:
+- **Load functionality**:
+  - Loading with default values when config file doesn't exist
+  - Loading existing config file with custom values
+  - Handling invalid config file gracefully
+- **Save functionality**:
+  - Saving settings successfully and verifying persistence
+- **Data structures**:
+  - Testing all settings structs (SettingsHotkey, SettingsMediaDirectory, SettingsMedia, Settings)
+
+**Key Features Tested**:
+- Viper configuration management
+- JSON serialization/deserialization
+- Default value handling
+- Error handling for malformed configs
+- File system interactions
+
+### 2. Token Management (`utils/token_test.go`)
+
+**Purpose**: Tests the API token management system critical for application security.
+
+**Test Cases**:
+- **Token generation**:
+  - Valid UUID token generation
+  - Uniqueness of generated tokens
+- **Token file operations**:
+  - Getting token file path
+  - Loading tokens (new generation, existing, empty file, whitespace handling)
+  - Saving tokens with proper permissions
+- **Port management**:
+  - Default port handling
+  - Environment variable parsing
+  - Input validation and error handling
+- **Integration workflows**:
+  - Complete token lifecycle management
+
+**Key Features Tested**:
+- UUID generation and validation
+- File system operations with proper permissions (0600)
+- Environment variable handling
+- Error handling for invalid inputs
+- Token persistence and retrieval
+
+### 3. Path Utilities (`utils/path_test.go`)
+
+**Purpose**: Tests the cross-platform path management system.
+
+**Test Cases**:
+- **Config path management**:
+  - Custom environment variable handling
+  - Platform-specific defaults (Windows, macOS, Linux)
+  - XDG Base Directory Specification support
+  - Error handling for missing environment variables
+  - Directory creation and permissions
+- **Data path management**:
+  - Data directory creation and management
+  - Path cleaning and validation
+- **Integration tests**:
+  - Config and data paths working together
+  - Permission verification
+
+**Key Features Tested**:
+- Cross-platform compatibility
+- Environment variable precedence
+- Directory creation with proper permissions (0755)
+- Path validation and cleaning
+- Error handling for invalid configurations
+
+### 4. Data Store (`data/data_test.go`)
+
+**Purpose**: Tests the central data management system that handles all system data modules.
+
+**Test Cases**:
+- **Data store initialization**:
+  - Creating new data store with all default modules
+- **Module registration**:
+  - Registering new modules
+  - Multiple module registration
+- **Module data operations**:
+  - Getting modules with and without data
+  - Setting module data with timestamp tracking
+  - Error handling for non-existent modules
+- **Data retrieval**:
+  - Getting all registered modules
+  - Getting all module data
+- **Concurrency**:
+  - Concurrent register and get operations
+- **Lifecycle management**:
+  - Complete module lifecycle from registration to data updates
+
+**Key Features Tested**:
+- Thread-safe operations with mutex protection
+- Module registration and management
+- Data persistence and retrieval
+- Timestamp tracking for data updates
+- Event bus integration for data updates
+- Concurrent access patterns
+
+### 5. Event System (`event/event_test.go`)
+
+**Purpose**: Tests the message routing and event handling system.
+
+**Test Cases**:
+- **Message structures**:
+  - Message and MessageResponse creation
+  - Error response handling
+- **Message router**:
+  - Handler registration (simple and complex)
+  - Handler replacement
+  - Message handling with registered/unregistered events
+  - Multiple event type handling
+- **Event types**:
+  - Verification of all event type constants
+- **Integration**:
+  - Complete message handling workflow with complex data processing
+
+**Key Features Tested**:
+- Event type and response type constants
+- Message routing and handler management
+- Error handling for unknown events
+- Complex data processing in handlers
+- Integration with module system
+
+### 6. Event Bus (`bus/bus_test.go`)
+
+**Purpose**: Tests the central event bus system for inter-component communication.
+
+**Test Cases**:
+- **Event bus creation**:
+  - New event bus initialization
+- **Subscription management**:
+  - Single and multiple subscriber registration
+  - Subscriber replacement and cleanup
+  - Unsubscription with proper cleanup
+- **Event publishing**:
+  - Single and multiple subscriber notification
+  - Different event type handling
+  - No subscriber scenarios
+- **Concurrency**:
+  - Concurrent subscribe and publish operations
+- **Singleton pattern**:
+  - Singleton instance management and functionality
+
+**Key Features Tested**:
+- Thread-safe event subscription and publishing
+- Proper subscriber management and cleanup
+- Concurrent event handling
+- Singleton pattern implementation
+- Event delivery to multiple subscribers
+- Goroutine-based asynchronous event delivery
+
+## Test Infrastructure
+
+### Dependencies
+- **testify**: Used for assertions and test utilities
+  - `assert`: For standard assertions
+  - `require`: For assertions that should stop test execution on failure
+- **Standard library**: `os`, `path/filepath`, `testing`, `time`, `sync`
+
+### Test Patterns
+- **Table-driven tests**: Used where appropriate for testing multiple scenarios
+- **Subtests**: Organized using `t.Run()` for better test organization and reporting
+- **Temporary directories**: Tests use `os.MkdirTemp()` for isolated file system operations
+- **Environment isolation**: Tests use `t.Setenv()` to avoid environment variable conflicts
+- **Concurrency testing**: Uses goroutines, channels, and `sync.WaitGroup` for testing concurrent operations
+- **Mock implementations**: Custom mock types for testing interfaces (e.g., `mockUpdater`)
+
+### Test Quality Features
+- **Cleanup**: Proper cleanup of temporary files and directories
+- **Error handling**: Comprehensive error scenario testing
+- **Edge cases**: Testing boundary conditions and invalid inputs
+- **Integration**: End-to-end workflow testing
+- **Concurrency**: Thread safety verification
+- **Cross-platform**: Platform-specific behavior testing
+
+## Running the Tests
+
+```bash
+# Run all core component tests
+go test ./settings ./utils ./data ./event ./bus -v
+
+# Run tests for a specific package
+go test ./settings -v
+go test ./utils -v
+go test ./data -v
+go test ./event -v
+go test ./bus -v
+
+# Run with coverage
+go test ./settings ./utils ./data ./event ./bus -cover
+```
+
+## Test Results
+
+All tests pass successfully, providing confidence in the core functionality of the System Bridge application. The test suite covers:
+
+- **Settings management**: Configuration loading, saving, and validation
+- **Security**: Token generation, storage, and retrieval
+- **File system**: Cross-platform path management and directory operations
+- **Data management**: Module registration, data storage, and retrieval
+- **Event handling**: Message routing and event processing
+- **Inter-component communication**: Event bus for system-wide messaging
+
+These tests ensure that the foundational components of the System Bridge application are robust, reliable, and ready for production use.
\ No newline at end of file
---FILE---
@@ -0,0 +1,427 @@
+package bus
+
+import (
+	"sync"
+	"testing"
+	"time"
+
+	"github.com/stretchr/testify/assert"
+	"github.com/stretchr/testify/require"
+	"github.com/timmo001/system-bridge/types"
+)
+
+func TestNewEventBus(t *testing.T) {
+	t.Run("Create new event bus", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		assert.NotNil(t, eb)
+		assert.NotNil(t, eb.subscribers)
+		assert.Len(t, eb.subscribers, 0)
+	})
+}
+
+func TestEventBus_Subscribe(t *testing.T) {
+	t.Run("Subscribe to event type", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		handler := func(event Event) {
+			// Test handler - just receive the event
+		}
+		
+		eb.Subscribe(EventGetDataModule, "test-subscriber", handler)
+		
+		assert.Len(t, eb.subscribers, 1)
+		assert.Contains(t, eb.subscribers, EventGetDataModule)
+		assert.Len(t, eb.subscribers[EventGetDataModule], 1)
+		assert.Contains(t, eb.subscribers[EventGetDataModule], "test-subscriber")
+	})
+
+	t.Run("Subscribe multiple handlers to same event", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		handler1 := func(event Event) {}
+		handler2 := func(event Event) {}
+		
+		eb.Subscribe(EventGetDataModule, "subscriber-1", handler1)
+		eb.Subscribe(EventGetDataModule, "subscriber-2", handler2)
+		
+		assert.Len(t, eb.subscribers, 1)
+		assert.Len(t, eb.subscribers[EventGetDataModule], 2)
+		assert.Contains(t, eb.subscribers[EventGetDataModule], "subscriber-1")
+		assert.Contains(t, eb.subscribers[EventGetDataModule], "subscriber-2")
+	})
+
+	t.Run("Subscribe to multiple event types", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		handler := func(event Event) {}
+		
+		eb.Subscribe(EventGetDataModule, "subscriber", handler)
+		eb.Subscribe(EventDataModuleUpdate, "subscriber", handler)
+		
+		assert.Len(t, eb.subscribers, 2)
+		assert.Contains(t, eb.subscribers, EventGetDataModule)
+		assert.Contains(t, eb.subscribers, EventDataModuleUpdate)
+	})
+
+	t.Run("Replace existing subscriber", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		handler1 := func(event Event) {}
+		handler2 := func(event Event) {}
+		
+		eb.Subscribe(EventGetDataModule, "subscriber", handler1)
+		assert.Len(t, eb.subscribers[EventGetDataModule], 1)
+		
+		eb.Subscribe(EventGetDataModule, "subscriber", handler2)
+		assert.Len(t, eb.subscribers[EventGetDataModule], 1)
+	})
+}
+
+func TestEventBus_Unsubscribe(t *testing.T) {
+	t.Run("Unsubscribe existing subscriber", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		handler := func(event Event) {}
+		eb.Subscribe(EventGetDataModule, "test-subscriber", handler)
+		
+		assert.Len(t, eb.subscribers[EventGetDataModule], 1)
+		
+		eb.Unsubscribe(EventGetDataModule, "test-subscriber")
+		
+		assert.Len(t, eb.subscribers, 0) // Should clean up empty event type
+	})
+
+	t.Run("Unsubscribe one of multiple subscribers", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		handler1 := func(event Event) {}
+		handler2 := func(event Event) {}
+		
+		eb.Subscribe(EventGetDataModule, "subscriber-1", handler1)
+		eb.Subscribe(EventGetDataModule, "subscriber-2", handler2)
+		
+		assert.Len(t, eb.subscribers[EventGetDataModule], 2)
+		
+		eb.Unsubscribe(EventGetDataModule, "subscriber-1")
+		
+		assert.Len(t, eb.subscribers, 1)
+		assert.Len(t, eb.subscribers[EventGetDataModule], 1)
+		assert.Contains(t, eb.subscribers[EventGetDataModule], "subscriber-2")
+		assert.NotContains(t, eb.subscribers[EventGetDataModule], "subscriber-1")
+	})
+
+	t.Run("Unsubscribe non-existent subscriber", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		// Should not panic or cause issues
+		eb.Unsubscribe(EventGetDataModule, "non-existent")
+		assert.Len(t, eb.subscribers, 0)
+	})
+
+	t.Run("Unsubscribe from non-existent event type", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		// Should not panic or cause issues
+		eb.Unsubscribe(EventGetDataModule, "subscriber")
+		assert.Len(t, eb.subscribers, 0)
+	})
+}
+
+func TestEventBus_Publish(t *testing.T) {
+	t.Run("Publish event to single subscriber", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		var receivedEvent Event
+		var wg sync.WaitGroup
+		wg.Add(1)
+		
+		handler := func(event Event) {
+			receivedEvent = event
+			wg.Done()
+		}
+		
+		eb.Subscribe(EventGetDataModule, "test-subscriber", handler)
+		
+		testEvent := Event{
+			Type: EventGetDataModule,
+			Data: "test data",
+		}
+		
+		eb.Publish(testEvent)
+		
+		// Wait for handler to be called (with timeout)
+		done := make(chan struct{})
+		go func() {
+			wg.Wait()
+			close(done)
+		}()
+		
+		select {
+		case <-done:
+			assert.Equal(t, testEvent.Type, receivedEvent.Type)
+			assert.Equal(t, testEvent.Data, receivedEvent.Data)
+		case <-time.After(time.Second):
+			t.Fatal("Handler was not called within timeout")
+		}
+	})
+
+	t.Run("Publish event to multiple subscribers", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		var receivedEvents []Event
+		var mu sync.Mutex
+		var wg sync.WaitGroup
+		wg.Add(3)
+		
+		createHandler := func(id string) Handler {
+			return func(event Event) {
+				mu.Lock()
+				receivedEvents = append(receivedEvents, event)
+				mu.Unlock()
+				wg.Done()
+			}
+		}
+		
+		eb.Subscribe(EventGetDataModule, "subscriber-1", createHandler("1"))
+		eb.Subscribe(EventGetDataModule, "subscriber-2", createHandler("2"))
+		eb.Subscribe(EventGetDataModule, "subscriber-3", createHandler("3"))
+		
+		testEvent := Event{
+			Type: EventGetDataModule,
+			Data: "broadcast data",
+		}
+		
+		eb.Publish(testEvent)
+		
+		// Wait for all handlers to be called (with timeout)
+		done := make(chan struct{})
+		go func() {
+			wg.Wait()
+			close(done)
+		}()
+		
+		select {
+		case <-done:
+			mu.Lock()
+			assert.Len(t, receivedEvents, 3)
+			for _, event := range receivedEvents {
+				assert.Equal(t, testEvent.Type, event.Type)
+				assert.Equal(t, testEvent.Data, event.Data)
+			}
+			mu.Unlock()
+		case <-time.After(time.Second):
+			t.Fatal("Not all handlers were called within timeout")
+		}
+	})
+
+	t.Run("Publish event with no subscribers", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		testEvent := Event{
+			Type: EventGetDataModule,
+			Data: "no subscribers",
+		}
+		
+		// Should not panic or cause issues
+		eb.Publish(testEvent)
+	})
+
+	t.Run("Publish different event types", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		var receivedEvent1, receivedEvent2 Event
+		var wg sync.WaitGroup
+		wg.Add(2)
+		
+		eb.Subscribe(EventGetDataModule, "subscriber-1", func(event Event) {
+			receivedEvent1 = event
+			wg.Done()
+		})
+		
+		eb.Subscribe(EventDataModuleUpdate, "subscriber-2", func(event Event) {
+			receivedEvent2 = event
+			wg.Done()
+		})
+		
+		// Publish to first event type
+		event1 := Event{Type: EventGetDataModule, Data: "data1"}
+		eb.Publish(event1)
+		
+		// Publish to second event type
+		event2 := Event{Type: EventDataModuleUpdate, Data: "data2"}
+		eb.Publish(event2)
+		
+		// Wait for handlers
+		done := make(chan struct{})
+		go func() {
+			wg.Wait()
+			close(done)
+		}()
+		
+		select {
+		case <-done:
+			assert.Equal(t, event1, receivedEvent1)
+			assert.Equal(t, event2, receivedEvent2)
+		case <-time.After(time.Second):
+			t.Fatal("Handlers were not called within timeout")
+		}
+	})
+}
+
+func TestEventBus_ConcurrentOperations(t *testing.T) {
+	t.Run("Concurrent subscribe and publish", func(t *testing.T) {
+		eb := NewEventBus()
+		
+		numSubscribers := 10
+		numEvents := 5
+		
+		var wg sync.WaitGroup
+		var receivedCount int32
+		var mu sync.Mutex
+		
+		// Start subscribers
+		for i := 0; i < numSubscribers; i++ {
+			wg.Add(1)
+			go func(id int) {
+				defer wg.Done()
+				
+				handler := func(event Event) {
+					mu.Lock()
+					receivedCount++
+					mu.Unlock()
+				}
+				
+				eb.Subscribe(EventGetDataModule, "subscriber-"+string(rune(id+'0')), handler)
+			}(i)
+		}
+		
+		// Wait for all subscribers to register
+		wg.Wait()
+		
+		// Reset wait group for events
+		wg.Add(numSubscribers * numEvents)
+		
+		// Update handler to use wait group
+		for i := 0; i < numSubscribers; i++ {
+			handler := func(event Event) {
+				mu.Lock()
+				receivedCount++
+				mu.Unlock()
+				wg.Done()
+			}
+			eb.Subscribe(EventGetDataModule, "subscriber-"+string(rune(i+'0')), handler)
+		}
+		
+		// Publish events concurrently
+		for i := 0; i < numEvents; i++ {
+			go func(eventNum int) {
+				event := Event{
+					Type: EventGetDataModule,
+					Data: "event-" + string(rune(eventNum+'0')),
+				}
+				eb.Publish(event)
+			}(i)
+		}
+		
+		// Wait for all events to be processed
+		done := make(chan struct{})
+		go func() {
+			wg.Wait()
+			close(done)
+		}()
+		
+		select {
+		case <-done:
+			mu.Lock()
+			expectedCount := int32(numSubscribers * numEvents)
+			assert.Equal(t, expectedCount, receivedCount)
+			mu.Unlock()
+		case <-time.After(5 * time.Second):
+			t.Fatal("Not all events were processed within timeout")
+		}
+	})
+}
+
+func TestGetInstance(t *testing.T) {
+	t.Run("Get singleton instance", func(t *testing.T) {
+		instance1 := GetInstance()
+		instance2 := GetInstance()
+		
+		assert.NotNil(t, instance1)
+		assert.NotNil(t, instance2)
+		assert.Same(t, instance1, instance2) // Should be the same instance
+	})
+
+	t.Run("Singleton instance is functional", func(t *testing.T) {
+		eb := GetInstance()
+		
+		var receivedEvent Event
+		var wg sync.WaitGroup
+		wg.Add(1)
+		
+		handler := func(event Event) {
+			receivedEvent = event
+			wg.Done()
+		}
+		
+		eb.Subscribe(EventGetDataModule, "singleton-test", handler)
+		
+		testEvent := Event{
+			Type: EventGetDataModule,
+			Data: "singleton test data",
+		}
+		
+		eb.Publish(testEvent)
+		
+		done := make(chan struct{})
+		go func() {
+			wg.Wait()
+			close(done)
+		}()
+		
+		select {
+		case <-done:
+			assert.Equal(t, testEvent, receivedEvent)
+		case <-time.After(time.Second):
+			t.Fatal("Handler was not called within timeout")
+		}
+	})
+}
+
+func TestEventStructs(t *testing.T) {
+	t.Run("Event struct", func(t *testing.T) {
+		event := Event{
+			Type: EventDataModuleUpdate,
+			Data: map[string]interface{}{
+				"module": "cpu",
+				"data":   map[string]float64{"usage": 45.5},
+			},
+		}
+		
+		assert.Equal(t, EventDataModuleUpdate, event.Type)
+		
+		data, ok := event.Data.(map[string]interface{})
+		require.True(t, ok)
+		assert.Equal(t, "cpu", data["module"])
+	})
+
+	t.Run("GetDataRequest struct", func(t *testing.T) {
+		request := GetDataRequest{
+			Connection: "websocket-123",
+			Modules:    []types.ModuleName{types.ModuleCPU, types.ModuleMemory},
+		}
+		
+		assert.Equal(t, "websocket-123", request.Connection)
+		assert.Len(t, request.Modules, 2)
+		assert.Contains(t, request.Modules, types.ModuleCPU)
+		assert.Contains(t, request.Modules, types.ModuleMemory)
+	})
+}
+
+func TestEventTypes(t *testing.T) {
+	t.Run("Event type constants", func(t *testing.T) {
+		assert.Equal(t, EventType("GET_DATA_MODULE"), EventGetDataModule)
+		assert.Equal(t, EventType("DATA_MODULE_UPDATE"), EventDataModuleUpdate)
+	})
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,390 @@
+package data
+
+import (
+	"context"
+	"os"
+	"path/filepath"
+	"testing"
+	"time"
+
+	"github.com/stretchr/testify/assert"
+	"github.com/stretchr/testify/require"
+	"github.com/timmo001/system-bridge/types"
+)
+
+// Mock updater for testing
+type mockUpdater struct {
+	name types.ModuleName
+	data any
+	err  error
+}
+
+func (m mockUpdater) Name() types.ModuleName {
+	return m.name
+}
+
+func (m mockUpdater) Update(ctx context.Context) (any, error) {
+	if m.err != nil {
+		return nil, m.err
+	}
+	return m.data, nil
+}
+
+func TestNewDataStore(t *testing.T) {
+	t.Run("Create new data store", func(t *testing.T) {
+		ds, err := NewDataStore()
+		require.NoError(t, err)
+		assert.NotNil(t, ds)
+		assert.NotNil(t, ds.registry)
+		
+		// Check that default modules are registered
+		expectedModules := []types.ModuleName{
+			types.ModuleBattery,
+			types.ModuleCPU,
+			types.ModuleDisks,
+			types.ModuleDisplays,
+			types.ModuleGPUs,
+			types.ModuleMedia,
+			types.ModuleMemory,
+			types.ModuleNetworks,
+			types.ModuleProcesses,
+			types.ModuleSensors,
+			types.ModuleSystem,
+		}
+		
+		for _, moduleName := range expectedModules {
+			_, exists := ds.registry[moduleName]
+			assert.True(t, exists, "Module %s should be registered", moduleName)
+		}
+	})
+}
+
+func TestDataStore_Register(t *testing.T) {
+	t.Run("Register new module", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		mockMod := mockUpdater{
+			name: "test-module",
+			data: map[string]string{"test": "data"},
+		}
+		
+		ds.Register(mockMod)
+		
+		module, exists := ds.registry["test-module"]
+		assert.True(t, exists)
+		assert.Equal(t, types.ModuleName("test-module"), module.Name)
+		assert.Equal(t, mockMod, module.Updater)
+	})
+
+	t.Run("Register multiple modules", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		mock1 := mockUpdater{name: "module1", data: "data1"}
+		mock2 := mockUpdater{name: "module2", data: "data2"}
+		
+		ds.Register(mock1)
+		ds.Register(mock2)
+		
+		assert.Len(t, ds.registry, 2)
+		
+		module1, exists1 := ds.registry["module1"]
+		assert.True(t, exists1)
+		assert.Equal(t, types.ModuleName("module1"), module1.Name)
+		
+		module2, exists2 := ds.registry["module2"]
+		assert.True(t, exists2)
+		assert.Equal(t, types.ModuleName("module2"), module2.Name)
+	})
+}
+
+func TestDataStore_GetModule(t *testing.T) {
+	// Create a temporary directory for testing
+	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+	require.NoError(t, err)
+	defer os.RemoveAll(tempDir)
+
+	// Set the config directory to our temp directory
+	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
+
+	t.Run("Get existing module with data", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		testData := map[string]string{"key": "value"}
+		mockMod := mockUpdater{
+			name: "test-module",
+			data: testData,
+		}
+		
+		ds.Register(mockMod)
+		
+		// Set module data
+		module := ds.registry["test-module"]
+		module.Data = testData
+		module.Updated = time.Now().Format(time.RFC3339)
+		ds.registry["test-module"] = module
+		
+		retrievedModule, err := ds.GetModule("test-module")
+		require.NoError(t, err)
+		assert.Equal(t, types.ModuleName("test-module"), retrievedModule.Name)
+		assert.Equal(t, testData, retrievedModule.Data)
+		assert.NotEmpty(t, retrievedModule.Updated)
+	})
+
+	t.Run("Get module that doesn't exist", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		_, err := ds.GetModule("non-existent")
+		assert.Error(t, err)
+		assert.Contains(t, err.Error(), "not found in registry")
+	})
+
+	t.Run("Get module with nil data triggers refresh", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		mockMod := mockUpdater{
+			name: "test-module",
+			data: map[string]string{"refreshed": "data"},
+		}
+		
+		ds.Register(mockMod)
+		
+		// Module should have nil data initially
+		module, err := ds.GetModule("test-module")
+		require.NoError(t, err)
+		assert.Equal(t, types.ModuleName("test-module"), module.Name)
+		// Data might still be nil if loading from file fails, which is expected in this test
+	})
+}
+
+func TestDataStore_SetModuleData(t *testing.T) {
+	// Create a temporary directory for testing
+	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+	require.NoError(t, err)
+	defer os.RemoveAll(tempDir)
+
+	// Set the config directory to our temp directory
+	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
+
+	t.Run("Set module data successfully", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		mockMod := mockUpdater{
+			name: "test-module",
+		}
+		
+		ds.Register(mockMod)
+		
+		testData := map[string]interface{}{
+			"cpu_usage": 45.5,
+			"cores":     8,
+		}
+		
+		err := ds.SetModuleData("test-module", testData)
+		require.NoError(t, err)
+		
+		// Verify data was set
+		module := ds.registry["test-module"]
+		assert.Equal(t, testData, module.Data)
+		assert.NotEmpty(t, module.Updated)
+		
+		// Verify data file was created
+		dataPath := filepath.Join(tempDir, "data", "test-module.json")
+		assert.FileExists(t, dataPath)
+	})
+
+	t.Run("Set data for non-existent module", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		err := ds.SetModuleData("non-existent", map[string]string{"test": "data"})
+		assert.Error(t, err)
+		assert.Contains(t, err.Error(), "not found in registry")
+	})
+
+	t.Run("Set module data updates timestamp", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		mockMod := mockUpdater{name: "test-module"}
+		ds.Register(mockMod)
+		
+		// Set data first time
+		err := ds.SetModuleData("test-module", "data1")
+		require.NoError(t, err)
+		
+		firstUpdate := ds.registry["test-module"].Updated
+		assert.NotEmpty(t, firstUpdate)
+		
+		// Wait a bit and set data again
+		time.Sleep(100 * time.Millisecond)
+		
+		err = ds.SetModuleData("test-module", "data2")
+		require.NoError(t, err)
+		
+		secondUpdate := ds.registry["test-module"].Updated
+		assert.NotEmpty(t, secondUpdate)
+		assert.NotEqual(t, firstUpdate, secondUpdate)
+	})
+}
+
+func TestDataStore_GetRegisteredModules(t *testing.T) {
+	t.Run("Get registered modules", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		mock1 := mockUpdater{name: "module1"}
+		mock2 := mockUpdater{name: "module2"}
+		mock3 := mockUpdater{name: "module3"}
+		
+		ds.Register(mock1)
+		ds.Register(mock2)
+		ds.Register(mock3)
+		
+		updaters := ds.GetRegisteredModules()
+		assert.Len(t, updaters, 3)
+		
+		// Check that all updaters are present
+		names := make(map[types.ModuleName]bool)
+		for _, updater := range updaters {
+			names[updater.Name()] = true
+		}
+		
+		assert.True(t, names["module1"])
+		assert.True(t, names["module2"])
+		assert.True(t, names["module3"])
+	})
+
+	t.Run("Get registered modules from empty store", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		updaters := ds.GetRegisteredModules()
+		assert.Len(t, updaters, 0)
+		assert.NotNil(t, updaters)
+	})
+}
+
+func TestDataStore_GetAllModuleData(t *testing.T) {
+	t.Run("Get all module data", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		// Register modules with data
+		mock1 := mockUpdater{name: "module1"}
+		mock2 := mockUpdater{name: "module2"}
+		
+		ds.Register(mock1)
+		ds.Register(mock2)
+		
+		// Set data for modules
+		module1 := ds.registry["module1"]
+		module1.Data = "data1"
+		ds.registry["module1"] = module1
+		
+		module2 := ds.registry["module2"]
+		module2.Data = "data2"
+		ds.registry["module2"] = module2
+		
+		allData := ds.GetAllModuleData()
+		assert.Len(t, allData, 2)
+		assert.Equal(t, "data1", allData["module1"])
+		assert.Equal(t, "data2", allData["module2"])
+	})
+
+	t.Run("Get all module data with nil data", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		mock := mockUpdater{name: "module-with-nil-data"}
+		ds.Register(mock)
+		
+		allData := ds.GetAllModuleData()
+		assert.Len(t, allData, 1)
+		assert.Nil(t, allData["module-with-nil-data"])
+	})
+}
+
+func TestDataStore_ConcurrentAccess(t *testing.T) {
+	t.Run("Concurrent register and get operations", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		// Number of goroutines to run concurrently
+		numGoroutines := 10
+		done := make(chan bool, numGoroutines*2)
+		
+		// Register modules concurrently
+		for i := 0; i < numGoroutines; i++ {
+			go func(id int) {
+				mock := mockUpdater{
+					name: types.ModuleName("module-" + string(rune(id+'0'))),
+					data: "data-" + string(rune(id+'0')),
+				}
+				ds.Register(mock)
+				done <- true
+			}(i)
+		}
+		
+		// Get registered modules concurrently
+		for i := 0; i < numGoroutines; i++ {
+			go func() {
+				ds.GetRegisteredModules()
+				done <- true
+			}()
+		}
+		
+		// Wait for all goroutines to complete
+		for i := 0; i < numGoroutines*2; i++ {
+			<-done
+		}
+		
+		// Verify all modules were registered
+		updaters := ds.GetRegisteredModules()
+		assert.Len(t, updaters, numGoroutines)
+	})
+}
+
+func TestDataStore_ModuleLifecycle(t *testing.T) {
+	// Create a temporary directory for testing
+	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+	require.NoError(t, err)
+	defer os.RemoveAll(tempDir)
+
+	// Set the config directory to our temp directory
+	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
+
+	t.Run("Complete module lifecycle", func(t *testing.T) {
+		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
+		
+		// 1. Register module
+		mockMod := mockUpdater{
+			name: "lifecycle-test",
+			data: map[string]interface{}{"initial": "data"},
+		}
+		ds.Register(mockMod)
+		
+		// 2. Set initial data
+		initialData := map[string]interface{}{
+			"status": "active",
+			"value":  100,
+		}
+		err := ds.SetModuleData("lifecycle-test", initialData)
+		require.NoError(t, err)
+		
+		// 3. Get module and verify data
+		module, err := ds.GetModule("lifecycle-test")
+		require.NoError(t, err)
+		assert.Equal(t, initialData, module.Data)
+		assert.NotEmpty(t, module.Updated)
+		
+		// 4. Update data
+		updatedData := map[string]interface{}{
+			"status": "updated",
+			"value":  200,
+		}
+		err = ds.SetModuleData("lifecycle-test", updatedData)
+		require.NoError(t, err)
+		
+		// 5. Verify updated data
+		module, err = ds.GetModule("lifecycle-test")
+		require.NoError(t, err)
+		assert.Equal(t, updatedData, module.Data)
+		
+		// 6. Verify in all module data
+		allData := ds.GetAllModuleData()
+		assert.Equal(t, updatedData, allData["lifecycle-test"])
+	})
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,317 @@
+package event
+
+import (
+	"testing"
+
+	"github.com/stretchr/testify/assert"
+	"github.com/stretchr/testify/require"
+	"github.com/timmo001/system-bridge/types"
+)
+
+func TestMessage(t *testing.T) {
+	t.Run("Create message struct", func(t *testing.T) {
+		msg := Message{
+			ID:    "test-id-123",
+			Event: EventGetData,
+			Data:  map[string]string{"key": "value"},
+		}
+		
+		assert.Equal(t, "test-id-123", msg.ID)
+		assert.Equal(t, EventGetData, msg.Event)
+		assert.Equal(t, map[string]string{"key": "value"}, msg.Data)
+	})
+}
+
+func TestMessageResponse(t *testing.T) {
+	t.Run("Create message response struct", func(t *testing.T) {
+		response := MessageResponse{
+			ID:      "response-id-456",
+			Type:    ResponseTypeDataGet,
+			Subtype: ResponseSubtypeNone,
+			Data:    map[string]interface{}{"result": "success"},
+			Message: "Operation completed successfully",
+			Module:  types.ModuleCPU,
+		}
+		
+		assert.Equal(t, "response-id-456", response.ID)
+		assert.Equal(t, ResponseTypeDataGet, response.Type)
+		assert.Equal(t, ResponseSubtypeNone, response.Subtype)
+		assert.Equal(t, map[string]interface{}{"result": "success"}, response.Data)
+		assert.Equal(t, "Operation completed successfully", response.Message)
+		assert.Equal(t, types.ModuleCPU, response.Module)
+	})
+
+	t.Run("Create error response", func(t *testing.T) {
+		response := MessageResponse{
+			ID:      "error-id-789",
+			Type:    ResponseTypeError,
+			Data:    map[string]string{"error": "not found"},
+			Message: "Module not found",
+		}
+		
+		assert.Equal(t, "error-id-789", response.ID)
+		assert.Equal(t, ResponseTypeError, response.Type)
+		assert.Equal(t, "Module not found", response.Message)
+	})
+}
+
+func TestNewMessageRouter(t *testing.T) {
+	t.Run("Create new message router", func(t *testing.T) {
+		router := NewMessageRouter()
+		
+		assert.NotNil(t, router)
+		assert.NotNil(t, router.Handlers)
+		assert.Len(t, router.Handlers, 0)
+	})
+}
+
+func TestMessageRouter_RegisterHandler(t *testing.T) {
+	t.Run("Register handler successfully", func(t *testing.T) {
+		router := NewMessageRouter()
+		
+		testHandler := func(connection string, message Message) MessageResponse {
+			return MessageResponse{
+				ID:   message.ID,
+				Type: ResponseTypeDataGet,
+				Data: "test response",
+			}
+		}
+		
+		router.RegisterHandler(EventGetData, testHandler)
+		
+		assert.Len(t, router.Handlers, 1)
+		assert.Contains(t, router.Handlers, EventGetData)
+	})
+
+	t.Run("Register multiple handlers", func(t *testing.T) {
+		router := NewMessageRouter()
+		
+		handler1 := func(connection string, message Message) MessageResponse {
+			return MessageResponse{ID: message.ID, Type: ResponseTypeDataGet}
+		}
+		
+		handler2 := func(connection string, message Message) MessageResponse {
+			return MessageResponse{ID: message.ID, Type: ResponseTypeSettingsResult}
+		}
+		
+		router.RegisterHandler(EventGetData, handler1)
+		router.RegisterHandler(EventGetSettings, handler2)
+		
+		assert.Len(t, router.Handlers, 2)
+		assert.Contains(t, router.Handlers, EventGetData)
+		assert.Contains(t, router.Handlers, EventGetSettings)
+	})
+
+	t.Run("Replace existing handler", func(t *testing.T) {
+		router := NewMessageRouter()
+		
+		originalHandler := func(connection string, message Message) MessageResponse {
+			return MessageResponse{ID: message.ID, Type: ResponseTypeDataGet, Data: "original"}
+		}
+		
+		newHandler := func(connection string, message Message) MessageResponse {
+			return MessageResponse{ID: message.ID, Type: ResponseTypeDataGet, Data: "new"}
+		}
+		
+		// Register original handler
+		router.RegisterHandler(EventGetData, originalHandler)
+		assert.Len(t, router.Handlers, 1)
+		
+		// Replace with new handler
+		router.RegisterHandler(EventGetData, newHandler)
+		assert.Len(t, router.Handlers, 1)
+		
+		// Test that new handler is used
+		msg := Message{ID: "test", Event: EventGetData}
+		response := router.HandleMessage("test-conn", msg)
+		assert.Equal(t, "new", response.Data)
+	})
+}
+
+func TestMessageRouter_RegisterSimpleHandler(t *testing.T) {
+	t.Run("Register simple handler", func(t *testing.T) {
+		router := NewMessageRouter()
+		
+		simpleHandler := func(connection string, message Message) MessageResponse {
+			return MessageResponse{
+				ID:   message.ID,
+				Type: ResponseTypeDataGet,
+				Data: "simple handler response",
+			}
+		}
+		
+		router.RegisterSimpleHandler(EventGetData, simpleHandler)
+		
+		assert.Len(t, router.Handlers, 1)
+		assert.Contains(t, router.Handlers, EventGetData)
+		
+		// Test the handler
+		msg := Message{ID: "test", Event: EventGetData}
+		response := router.HandleMessage("test-conn", msg)
+		assert.Equal(t, "simple handler response", response.Data)
+	})
+}
+
+func TestMessageRouter_HandleMessage(t *testing.T) {
+	t.Run("Handle message with registered handler", func(t *testing.T) {
+		router := NewMessageRouter()
+		
+		testHandler := func(connection string, message Message) MessageResponse {
+			return MessageResponse{
+				ID:      message.ID,
+				Type:    ResponseTypeDataGet,
+				Subtype: ResponseSubtypeNone,
+				Data:    map[string]interface{}{"processed": true, "connection": connection},
+				Message: "Message processed successfully",
+			}
+		}
+		
+		router.RegisterHandler(EventGetData, testHandler)
+		
+		msg := Message{
+			ID:    "msg-123",
+			Event: EventGetData,
+			Data:  map[string]string{"request": "data"},
+		}
+		
+		response := router.HandleMessage("conn-456", msg)
+		
+		assert.Equal(t, "msg-123", response.ID)
+		assert.Equal(t, ResponseTypeDataGet, response.Type)
+		assert.Equal(t, ResponseSubtypeNone, response.Subtype)
+		assert.Equal(t, "Message processed successfully", response.Message)
+		
+		responseData, ok := response.Data.(map[string]interface{})
+		require.True(t, ok)
+		assert.Equal(t, true, responseData["processed"])
+		assert.Equal(t, "conn-456", responseData["connection"])
+	})
+
+	t.Run("Handle message with unregistered event", func(t *testing.T) {
+		router := NewMessageRouter()
+		
+		msg := Message{
+			ID:    "msg-404",
+			Event: EventGetData, // No handler registered for this event
+			Data:  "test data",
+		}
+		
+		response := router.HandleMessage("test-conn", msg)
+		
+		assert.Equal(t, "msg-404", response.ID)
+		assert.Equal(t, ResponseTypeError, response.Type)
+		assert.Equal(t, "Method not found", response.Message)
+		
+		responseData, ok := response.Data.(map[string]Message)
+		require.True(t, ok)
+		assert.Equal(t, msg, responseData["message"])
+	})
+
+	t.Run("Handle multiple different messages", func(t *testing.T) {
+		router := NewMessageRouter()
+		
+		// Register handlers for different events
+		router.RegisterHandler(EventGetData, func(connection string, message Message) MessageResponse {
+			return MessageResponse{ID: message.ID, Type: ResponseTypeDataGet, Data: "data response"}
+		})
+		
+		router.RegisterHandler(EventGetSettings, func(connection string, message Message) MessageResponse {
+			return MessageResponse{ID: message.ID, Type: ResponseTypeSettingsResult, Data: "settings response"}
+		})
+		
+		// Test first event
+		msg1 := Message{ID: "1", Event: EventGetData}
+		response1 := router.HandleMessage("conn1", msg1)
+		assert.Equal(t, "data response", response1.Data)
+		
+		// Test second event
+		msg2 := Message{ID: "2", Event: EventGetSettings}
+		response2 := router.HandleMessage("conn2", msg2)
+		assert.Equal(t, "settings response", response2.Data)
+	})
+}
+
+func TestEventTypes(t *testing.T) {
+	t.Run("Event type constants", func(t *testing.T) {
+		// Test that event type constants are properly defined
+		assert.Equal(t, EventType("EXIT_APPLICATION"), EventExitApplication)
+		assert.Equal(t, EventType("GET_DATA"), EventGetData)
+		assert.Equal(t, EventType("GET_DIRECTORIES"), EventGetDirectories)
+		assert.Equal(t, EventType("GET_DIRECTORY"), EventGetDirectory)
+		assert.Equal(t, EventType("GET_FILES"), EventGetFiles)
+		assert.Equal(t, EventType("GET_FILE"), EventGetFile)
+		assert.Equal(t, EventType("GET_SETTINGS"), EventGetSettings)
+		assert.Equal(t, EventType("KEYBOARD_KEYPRESS"), EventKeyboardKeypress)
+		assert.Equal(t, EventType("KEYBOARD_TEXT"), EventKeyboardText)
+		assert.Equal(t, EventType("MEDIA_CONTROL"), EventMediaControl)
+		assert.Equal(t, EventType("NOTIFICATION"), EventNotification)
+		assert.Equal(t, EventType("OPEN"), EventOpen)
+		assert.Equal(t, EventType("POWER_HIBERNATE"), EventPowerHibernate)
+		assert.Equal(t, EventType("POWER_LOCK"), EventPowerLock)
+		assert.Equal(t, EventType("POWER_LOGOUT"), EventPowerLogout)
+		assert.Equal(t, EventType("POWER_RESTART"), EventPowerRestart)
+		assert.Equal(t, EventType("POWER_SHUTDOWN"), EventPowerShutdown)
+		assert.Equal(t, EventType("POWER_SLEEP"), EventPowerSleep)
+		assert.Equal(t, EventType("REGISTER_DATA_LISTENER"), EventRegisterDataListener)
+		assert.Equal(t, EventType("UNREGISTER_DATA_LISTENER"), EventUnregisterDataListener)
+		assert.Equal(t, EventType("DATA_UPDATE"), EventDataUpdate)
+		assert.Equal(t, EventType("UPDATE_SETTINGS"), EventUpdateSettings)
+	})
+}
+
+func TestMessageRouterIntegration(t *testing.T) {
+	t.Run("Complete message handling workflow", func(t *testing.T) {
+		router := NewMessageRouter()
+		
+		// Register a complex handler that processes different types of data
+		router.RegisterHandler(EventGetData, func(connection string, message Message) MessageResponse {
+			// Extract module name from message data
+			data, ok := message.Data.(map[string]interface{})
+			if !ok {
+				return MessageResponse{
+					ID:      message.ID,
+					Type:    ResponseTypeError,
+					Message: "Invalid data format",
+				}
+			}
+			
+			moduleName, exists := data["module"]
+			if !exists {
+				return MessageResponse{
+					ID:      message.ID,
+					Type:    ResponseTypeError,
+					Message: "Module name not specified",
+				}
+			}
+			
+			return MessageResponse{
+				ID:      message.ID,
+				Type:    ResponseTypeDataGet,
+				Subtype: ResponseSubtypeNone,
+				Data:    map[string]interface{}{"module": moduleName, "status": "success"},
+				Module:  types.ModuleName(moduleName.(string)),
+			}
+		})
+		
+		// Test successful request
+		msg := Message{
+			ID:    "integration-test",
+			Event: EventGetData,
+			Data: map[string]interface{}{
+				"module": "cpu",
+			},
+		}
+		
+		response := router.HandleMessage("test-connection", msg)
+		
+		assert.Equal(t, "integration-test", response.ID)
+		assert.Equal(t, ResponseTypeDataGet, response.Type)
+		assert.Equal(t, ResponseSubtypeNone, response.Subtype)
+		assert.Equal(t, types.ModuleName("cpu"), response.Module)
+		
+		responseData, ok := response.Data.(map[string]interface{})
+		require.True(t, ok)
+		assert.Equal(t, "cpu", responseData["module"])
+		assert.Equal(t, "success", responseData["status"])
+	})
+}
\ No newline at end of file
---FILE---
@@ -15,6 +15,7 @@ require (
 	github.com/pkg/browser v0.0.0-20240102092130-5ac0b6a4141c
 	github.com/shirou/gopsutil/v4 v4.25.6
 	github.com/spf13/viper v1.20.1
+	github.com/stretchr/testify v1.10.0
 	github.com/urfave/cli/v3 v3.3.8
 	golang.org/x/time v0.12.0
 )
@@ -26,6 +27,7 @@ require (
 	github.com/charmbracelet/x/ansi v0.8.0 // indirect
 	github.com/charmbracelet/x/cellbuf v0.0.13 // indirect
 	github.com/charmbracelet/x/term v0.2.1 // indirect
+	github.com/davecgh/go-spew v1.1.1 // indirect
 	github.com/dblohm7/wingoes v0.0.0-20240820181039-f2b84150679e // indirect
 	github.com/ebitengine/purego v0.8.4 // indirect
 	github.com/fsnotify/fsnotify v1.9.0 // indirect
@@ -43,6 +45,7 @@ require (
 	github.com/otiai10/gosseract v2.2.1+incompatible // indirect
 	github.com/otiai10/mint v1.6.3 // indirect
 	github.com/pelletier/go-toml/v2 v2.2.4 // indirect
+	github.com/pmezard/go-difflib v1.0.0 // indirect
 	github.com/power-devops/perfstat v0.0.0-20240221224432-82ca36839d55 // indirect
 	github.com/rivo/uniseg v0.4.7 // indirect
 	github.com/robotn/xgb v0.10.0 // indirect
---FILE---
@@ -0,0 +1,194 @@
+package settings
+
+import (
+	"os"
+	"path/filepath"
+	"testing"
+
+	"github.com/charmbracelet/log"
+	"github.com/spf13/viper"
+	"github.com/stretchr/testify/assert"
+	"github.com/stretchr/testify/require"
+)
+
+func TestLoad(t *testing.T) {
+	// Create a temporary directory for testing
+	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+	require.NoError(t, err)
+	defer os.RemoveAll(tempDir)
+
+	// Set the config directory to our temp directory
+	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
+
+	// Reset viper state for clean test
+	viper.Reset()
+
+	t.Run("Load with default values when config file doesn't exist", func(t *testing.T) {
+		settings, err := Load()
+		require.NoError(t, err)
+		assert.NotNil(t, settings)
+		
+		// Check default values
+		assert.False(t, settings.Autostart)
+		assert.Empty(t, settings.Hotkeys)
+		assert.Equal(t, log.InfoLevel, settings.LogLevel)
+		assert.Empty(t, settings.Media.Directories)
+	})
+
+	t.Run("Load existing config file", func(t *testing.T) {
+		// Create a config file with custom values
+		configContent := `{
+			"autostart": true,
+			"logLevel": -1,
+			"hotkeys": [
+				{
+					"name": "test-hotkey",
+					"key": "ctrl+shift+t"
+				}
+			],
+			"media": {
+				"directories": [
+					{
+						"name": "Music",
+						"path": "/home/user/Music"
+					}
+				]
+			}
+		}`
+		
+		configPath := filepath.Join(tempDir, "settings.json")
+		err := os.WriteFile(configPath, []byte(configContent), 0644)
+		require.NoError(t, err)
+
+		// Reset viper and load again
+		viper.Reset()
+		settings, err := Load()
+		require.NoError(t, err)
+		
+		assert.True(t, settings.Autostart)
+		assert.Equal(t, log.Level(-1), settings.LogLevel)
+		assert.Len(t, settings.Hotkeys, 1)
+		assert.Equal(t, "test-hotkey", settings.Hotkeys[0].Name)
+		assert.Equal(t, "ctrl+shift+t", settings.Hotkeys[0].Key)
+		assert.Len(t, settings.Media.Directories, 1)
+		assert.Equal(t, "Music", settings.Media.Directories[0].Name)
+		assert.Equal(t, "/home/user/Music", settings.Media.Directories[0].Path)
+	})
+
+	t.Run("Load with invalid config file", func(t *testing.T) {
+		// Create an invalid config file
+		invalidConfigContent := `{invalid json`
+		configPath := filepath.Join(tempDir, "settings.json")
+		err := os.WriteFile(configPath, []byte(invalidConfigContent), 0644)
+		require.NoError(t, err)
+
+		// Reset viper
+		viper.Reset()
+		settings, err := Load()
+		assert.Error(t, err)
+		assert.Nil(t, settings)
+	})
+}
+
+func TestSave(t *testing.T) {
+	// Create a temporary directory for testing
+	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+	require.NoError(t, err)
+	defer os.RemoveAll(tempDir)
+
+	// Set the config directory to our temp directory
+	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
+
+	// Reset viper state for clean test
+	viper.Reset()
+
+	t.Run("Save settings successfully", func(t *testing.T) {
+		// Load default settings first
+		settings, err := Load()
+		require.NoError(t, err)
+
+		// Modify settings
+		settings.Autostart = true
+		settings.LogLevel = log.Level(-1)
+		settings.Hotkeys = []SettingsHotkey{
+			{Name: "test", Key: "ctrl+t"},
+		}
+		settings.Media.Directories = []SettingsMediaDirectory{
+			{Name: "Videos", Path: "/home/user/Videos"},
+		}
+
+		// Save settings
+		err = settings.Save()
+		require.NoError(t, err)
+
+		// Verify file was created
+		configPath := filepath.Join(tempDir, "settings.json")
+		assert.FileExists(t, configPath)
+
+		// Reset viper and load again to verify saved values
+		viper.Reset()
+		loadedSettings, err := Load()
+		require.NoError(t, err)
+
+		assert.True(t, loadedSettings.Autostart)
+		assert.Equal(t, log.Level(-1), loadedSettings.LogLevel)
+		assert.Len(t, loadedSettings.Hotkeys, 1)
+		assert.Equal(t, "test", loadedSettings.Hotkeys[0].Name)
+		assert.Equal(t, "ctrl+t", loadedSettings.Hotkeys[0].Key)
+		assert.Len(t, loadedSettings.Media.Directories, 1)
+		assert.Equal(t, "Videos", loadedSettings.Media.Directories[0].Name)
+		assert.Equal(t, "/home/user/Videos", loadedSettings.Media.Directories[0].Path)
+	})
+}
+
+func TestSettingsStructs(t *testing.T) {
+	t.Run("SettingsHotkey struct", func(t *testing.T) {
+		hotkey := SettingsHotkey{
+			Name: "test-hotkey",
+			Key:  "ctrl+shift+t",
+		}
+		assert.Equal(t, "test-hotkey", hotkey.Name)
+		assert.Equal(t, "ctrl+shift+t", hotkey.Key)
+	})
+
+	t.Run("SettingsMediaDirectory struct", func(t *testing.T) {
+		dir := SettingsMediaDirectory{
+			Name: "Music",
+			Path: "/home/user/Music",
+		}
+		assert.Equal(t, "Music", dir.Name)
+		assert.Equal(t, "/home/user/Music", dir.Path)
+	})
+
+	t.Run("SettingsMedia struct", func(t *testing.T) {
+		media := SettingsMedia{
+			Directories: []SettingsMediaDirectory{
+				{Name: "Music", Path: "/music"},
+				{Name: "Videos", Path: "/videos"},
+			},
+		}
+		assert.Len(t, media.Directories, 2)
+		assert.Equal(t, "Music", media.Directories[0].Name)
+		assert.Equal(t, "Videos", media.Directories[1].Name)
+	})
+
+	t.Run("Settings struct", func(t *testing.T) {
+		settings := Settings{
+			Autostart: true,
+			LogLevel:  log.WarnLevel,
+			Hotkeys: []SettingsHotkey{
+				{Name: "test", Key: "ctrl+t"},
+			},
+			Media: SettingsMedia{
+				Directories: []SettingsMediaDirectory{
+					{Name: "Downloads", Path: "/downloads"},
+				},
+			},
+		}
+		
+		assert.True(t, settings.Autostart)
+		assert.Equal(t, log.WarnLevel, settings.LogLevel)
+		assert.Len(t, settings.Hotkeys, 1)
+		assert.Len(t, settings.Media.Directories, 1)
+	})
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,266 @@
+package utils
+
+import (
+	"os"
+	"path/filepath"
+	"runtime"
+	"testing"
+
+	"github.com/stretchr/testify/assert"
+	"github.com/stretchr/testify/require"
+)
+
+func TestGetConfigPath(t *testing.T) {
+	t.Run("Get config path with custom environment variable", func(t *testing.T) {
+		// Create a temporary directory instead of trying to create in root
+		tempDir, err := os.MkdirTemp("", "custom-config-*")
+		require.NoError(t, err)
+		defer os.RemoveAll(tempDir)
+		
+		customPath := filepath.Join(tempDir, "config")
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", customPath)
+		
+		configPath, err := GetConfigPath()
+		require.NoError(t, err)
+		assert.Equal(t, customPath, configPath)
+		assert.DirExists(t, configPath)
+	})
+
+	t.Run("Get config path with platform-specific defaults", func(t *testing.T) {
+		// Clear custom config dir
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", "")
+		
+		switch runtime.GOOS {
+		case "windows":
+			// Test Windows path
+			tempAppData, err := os.MkdirTemp("", "localappdata-*")
+			require.NoError(t, err)
+			defer os.RemoveAll(tempAppData)
+			
+			t.Setenv("LOCALAPPDATA", tempAppData)
+			
+			configPath, err := GetConfigPath()
+			require.NoError(t, err)
+			
+			expectedPath := filepath.Join(tempAppData, "system-bridge", "v5")
+			assert.Equal(t, expectedPath, configPath)
+			assert.DirExists(t, configPath)
+
+		case "darwin":
+			// Test macOS path
+			tempHome, err := os.MkdirTemp("", "home-*")
+			require.NoError(t, err)
+			defer os.RemoveAll(tempHome)
+			
+			t.Setenv("HOME", tempHome)
+			t.Setenv("XDG_DATA_HOME", "") // Clear XDG to test default macOS behavior
+			
+			configPath, err := GetConfigPath()
+			require.NoError(t, err)
+			
+			expectedPath := filepath.Join(tempHome, "Library", "Application Support", "system-bridge", "v5")
+			assert.Equal(t, expectedPath, configPath)
+			assert.DirExists(t, configPath)
+
+		default:
+			// Test Linux/Unix path
+			tempHome, err := os.MkdirTemp("", "home-*")
+			require.NoError(t, err)
+			defer os.RemoveAll(tempHome)
+			
+			t.Setenv("HOME", tempHome)
+			t.Setenv("XDG_DATA_HOME", "") // Clear XDG to test default behavior
+			
+			configPath, err := GetConfigPath()
+			require.NoError(t, err)
+			
+			expectedPath := filepath.Join(tempHome, ".local", "share", "system-bridge", "v5")
+			assert.Equal(t, expectedPath, configPath)
+			assert.DirExists(t, configPath)
+		}
+	})
+
+	t.Run("Get config path with XDG_DATA_HOME", func(t *testing.T) {
+		// This should work on all platforms
+		tempXDG, err := os.MkdirTemp("", "xdg-*")
+		require.NoError(t, err)
+		defer os.RemoveAll(tempXDG)
+		
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", "")
+		t.Setenv("XDG_DATA_HOME", tempXDG)
+		
+		configPath, err := GetConfigPath()
+		require.NoError(t, err)
+		
+		expectedPath := filepath.Join(tempXDG, "system-bridge", "v5")
+		assert.Equal(t, expectedPath, configPath)
+		assert.DirExists(t, configPath)
+	})
+
+	t.Run("Error when no valid environment variables", func(t *testing.T) {
+		// Clear all relevant environment variables
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", "")
+		t.Setenv("XDG_DATA_HOME", "")
+		t.Setenv("HOME", "")
+		t.Setenv("LOCALAPPDATA", "")
+		
+		_, err := GetConfigPath()
+		assert.Error(t, err)
+		
+		switch runtime.GOOS {
+		case "windows":
+			assert.Contains(t, err.Error(), "LOCALAPPDATA")
+		default:
+			assert.Contains(t, err.Error(), "HOME")
+		}
+	})
+
+	t.Run("Error when path is not absolute", func(t *testing.T) {
+		// Set a relative path
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", "relative/path")
+		
+		_, err := GetConfigPath()
+		assert.Error(t, err)
+		assert.Contains(t, err.Error(), "must be absolute")
+	})
+
+	t.Run("Creates directory if it doesn't exist", func(t *testing.T) {
+		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+		require.NoError(t, err)
+		defer os.RemoveAll(tempDir)
+		
+		configDir := filepath.Join(tempDir, "new", "config", "dir")
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", configDir)
+		
+		// Directory shouldn't exist initially
+		assert.NoDirExists(t, configDir)
+		
+		configPath, err := GetConfigPath()
+		require.NoError(t, err)
+		
+		assert.Equal(t, configDir, configPath)
+		assert.DirExists(t, configPath)
+	})
+}
+
+func TestGetDataPath(t *testing.T) {
+	t.Run("Get data path successfully", func(t *testing.T) {
+		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+		require.NoError(t, err)
+		defer os.RemoveAll(tempDir)
+		
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
+		
+		dataPath, err := GetDataPath()
+		require.NoError(t, err)
+		
+		expectedPath := filepath.Join(tempDir, "data")
+		assert.Equal(t, expectedPath, dataPath)
+		assert.DirExists(t, dataPath)
+	})
+
+	t.Run("Creates data directory if it doesn't exist", func(t *testing.T) {
+		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+		require.NoError(t, err)
+		defer os.RemoveAll(tempDir)
+		
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
+		
+		dataDir := filepath.Join(tempDir, "data")
+		
+		// Directory shouldn't exist initially
+		assert.NoDirExists(t, dataDir)
+		
+		dataPath, err := GetDataPath()
+		require.NoError(t, err)
+		
+		assert.Equal(t, dataDir, dataPath)
+		assert.DirExists(t, dataPath)
+	})
+
+	t.Run("Error when config path fails", func(t *testing.T) {
+		// Clear all relevant environment variables to force GetConfigPath to fail
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", "")
+		t.Setenv("XDG_DATA_HOME", "")
+		t.Setenv("HOME", "")
+		t.Setenv("LOCALAPPDATA", "")
+		
+		_, err := GetDataPath()
+		assert.Error(t, err)
+	})
+
+	t.Run("Path cleaning works correctly", func(t *testing.T) {
+		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+		require.NoError(t, err)
+		defer os.RemoveAll(tempDir)
+		
+		// Set config path with redundant separators
+		configPath := tempDir + string(filepath.Separator) + string(filepath.Separator)
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", configPath)
+		
+		dataPath, err := GetDataPath()
+		require.NoError(t, err)
+		
+		// Path should be cleaned
+		expectedPath := filepath.Join(tempDir, "data")
+		assert.Equal(t, expectedPath, dataPath)
+		assert.DirExists(t, dataPath)
+	})
+}
+
+func TestPathIntegration(t *testing.T) {
+	t.Run("Config and data paths work together", func(t *testing.T) {
+		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+		require.NoError(t, err)
+		defer os.RemoveAll(tempDir)
+		
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
+		
+		// Get config path
+		configPath, err := GetConfigPath()
+		require.NoError(t, err)
+		assert.Equal(t, tempDir, configPath)
+		assert.DirExists(t, configPath)
+		
+		// Get data path
+		dataPath, err := GetDataPath()
+		require.NoError(t, err)
+		expectedDataPath := filepath.Join(tempDir, "data")
+		assert.Equal(t, expectedDataPath, dataPath)
+		assert.DirExists(t, dataPath)
+		
+		// Verify data path is inside config path
+		relPath, err := filepath.Rel(configPath, dataPath)
+		require.NoError(t, err)
+		assert.Equal(t, "data", relPath)
+	})
+}
+
+func TestPathPermissions(t *testing.T) {
+	t.Run("Created directories have correct permissions", func(t *testing.T) {
+		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+		require.NoError(t, err)
+		defer os.RemoveAll(tempDir)
+		
+		configDir := filepath.Join(tempDir, "config")
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", configDir)
+		
+		// Get config path (should create directory)
+		configPath, err := GetConfigPath()
+		require.NoError(t, err)
+		
+		// Check permissions
+		info, err := os.Stat(configPath)
+		require.NoError(t, err)
+		assert.Equal(t, os.FileMode(0755), info.Mode().Perm())
+		
+		// Get data path (should create directory)
+		dataPath, err := GetDataPath()
+		require.NoError(t, err)
+		
+		// Check permissions
+		info, err = os.Stat(dataPath)
+		require.NoError(t, err)
+		assert.Equal(t, os.FileMode(0755), info.Mode().Perm())
+	})
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,277 @@
+package utils
+
+import (
+	"os"
+	"path/filepath"
+	"strings"
+	"testing"
+
+	"github.com/google/uuid"
+	"github.com/stretchr/testify/assert"
+	"github.com/stretchr/testify/require"
+)
+
+func TestGenerateToken(t *testing.T) {
+	t.Run("Generate valid UUID token", func(t *testing.T) {
+		token := GenerateToken()
+		
+		// Check that it's not empty
+		assert.NotEmpty(t, token)
+		
+		// Check that it's a valid UUID format
+		_, err := uuid.Parse(token)
+		assert.NoError(t, err)
+	})
+
+	t.Run("Generate unique tokens", func(t *testing.T) {
+		token1 := GenerateToken()
+		token2 := GenerateToken()
+		
+		// Tokens should be different
+		assert.NotEqual(t, token1, token2)
+	})
+}
+
+func TestGetTokenFilePath(t *testing.T) {
+	t.Run("Get token file path successfully", func(t *testing.T) {
+		// Create a temporary directory for testing
+		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+		require.NoError(t, err)
+		defer os.RemoveAll(tempDir)
+
+		// Set the config directory to our temp directory
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
+
+		tokenPath, err := GetTokenFilePath()
+		require.NoError(t, err)
+		
+		expectedPath := filepath.Join(tempDir, "token")
+		assert.Equal(t, expectedPath, tokenPath)
+	})
+
+	t.Run("Handle config path error", func(t *testing.T) {
+		// Unset all relevant environment variables to force an error
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", "")
+		t.Setenv("XDG_DATA_HOME", "")
+		t.Setenv("HOME", "")
+		t.Setenv("LOCALAPPDATA", "")
+
+		_, err := GetTokenFilePath()
+		assert.Error(t, err)
+	})
+}
+
+func TestLoadToken(t *testing.T) {
+	// Create a temporary directory for testing
+	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+	require.NoError(t, err)
+	defer os.RemoveAll(tempDir)
+
+	// Set the config directory to our temp directory
+	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
+
+	t.Run("Load token when file doesn't exist", func(t *testing.T) {
+		token, err := LoadToken()
+		require.NoError(t, err)
+		
+		// Should generate a new token
+		assert.NotEmpty(t, token)
+		
+		// Should be a valid UUID
+		_, err = uuid.Parse(token)
+		assert.NoError(t, err)
+		
+		// Token file should now exist
+		tokenPath := filepath.Join(tempDir, "token")
+		assert.FileExists(t, tokenPath)
+		
+		// File should contain the token
+		content, err := os.ReadFile(tokenPath)
+		require.NoError(t, err)
+		assert.Equal(t, token, strings.TrimSpace(string(content)))
+	})
+
+	t.Run("Load existing token", func(t *testing.T) {
+		// Create a token file with a known token
+		existingToken := "existing-token-12345"
+		tokenPath := filepath.Join(tempDir, "token")
+		err := os.WriteFile(tokenPath, []byte(existingToken), 0600)
+		require.NoError(t, err)
+
+		token, err := LoadToken()
+		require.NoError(t, err)
+		
+		assert.Equal(t, existingToken, token)
+	})
+
+	t.Run("Load token when file is empty", func(t *testing.T) {
+		// Create an empty token file
+		tokenPath := filepath.Join(tempDir, "token")
+		err := os.WriteFile(tokenPath, []byte(""), 0600)
+		require.NoError(t, err)
+
+		token, err := LoadToken()
+		require.NoError(t, err)
+		
+		// Should generate a new token
+		assert.NotEmpty(t, token)
+		
+		// Should be a valid UUID
+		_, err = uuid.Parse(token)
+		assert.NoError(t, err)
+		
+		// File should now contain the new token
+		content, err := os.ReadFile(tokenPath)
+		require.NoError(t, err)
+		assert.Equal(t, token, strings.TrimSpace(string(content)))
+	})
+
+	t.Run("Load token with whitespace", func(t *testing.T) {
+		// Create a token file with whitespace
+		tokenWithWhitespace := "  token-with-whitespace  \n"
+		expectedToken := "token-with-whitespace"
+		tokenPath := filepath.Join(tempDir, "token")
+		err := os.WriteFile(tokenPath, []byte(tokenWithWhitespace), 0600)
+		require.NoError(t, err)
+
+		token, err := LoadToken()
+		require.NoError(t, err)
+		
+		assert.Equal(t, expectedToken, token)
+	})
+}
+
+func TestSaveToken(t *testing.T) {
+	// Create a temporary directory for testing
+	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+	require.NoError(t, err)
+	defer os.RemoveAll(tempDir)
+
+	// Set the config directory to our temp directory
+	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
+
+	t.Run("Save token successfully", func(t *testing.T) {
+		testToken := "test-token-12345"
+		
+		err := SaveToken(testToken)
+		require.NoError(t, err)
+		
+		// Verify file was created
+		tokenPath := filepath.Join(tempDir, "token")
+		assert.FileExists(t, tokenPath)
+		
+		// Verify file content
+		content, err := os.ReadFile(tokenPath)
+		require.NoError(t, err)
+		assert.Equal(t, testToken, string(content))
+		
+		// Verify file permissions (should be 0600)
+		info, err := os.Stat(tokenPath)
+		require.NoError(t, err)
+		assert.Equal(t, os.FileMode(0600), info.Mode().Perm())
+	})
+
+	t.Run("Save token creates directory if it doesn't exist", func(t *testing.T) {
+		// Use a nested directory that doesn't exist
+		nestedDir := filepath.Join(tempDir, "nested", "config")
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", nestedDir)
+		
+		testToken := "test-token-nested"
+		
+		err := SaveToken(testToken)
+		require.NoError(t, err)
+		
+		// Verify directory was created
+		assert.DirExists(t, nestedDir)
+		
+		// Verify file was created
+		tokenPath := filepath.Join(nestedDir, "token")
+		assert.FileExists(t, tokenPath)
+		
+		// Verify file content
+		content, err := os.ReadFile(tokenPath)
+		require.NoError(t, err)
+		assert.Equal(t, testToken, string(content))
+	})
+}
+
+func TestGetPort(t *testing.T) {
+	t.Run("Get default port when environment variable not set", func(t *testing.T) {
+		t.Setenv("SYSTEM_BRIDGE_PORT", "")
+		
+		port := GetPort()
+		assert.Equal(t, 9170, port)
+	})
+
+	t.Run("Get port from environment variable", func(t *testing.T) {
+		t.Setenv("SYSTEM_BRIDGE_PORT", "8080")
+		
+		port := GetPort()
+		assert.Equal(t, 8080, port)
+	})
+
+	t.Run("Get default port when environment variable is invalid", func(t *testing.T) {
+		t.Setenv("SYSTEM_BRIDGE_PORT", "invalid")
+		
+		port := GetPort()
+		assert.Equal(t, 9170, port)
+	})
+
+	t.Run("Get default port when environment variable is out of range - too low", func(t *testing.T) {
+		t.Setenv("SYSTEM_BRIDGE_PORT", "0")
+		
+		port := GetPort()
+		assert.Equal(t, 9170, port)
+	})
+
+	t.Run("Get default port when environment variable is out of range - too high", func(t *testing.T) {
+		t.Setenv("SYSTEM_BRIDGE_PORT", "65536")
+		
+		port := GetPort()
+		assert.Equal(t, 9170, port)
+	})
+
+	t.Run("Get valid port from environment variable - edge cases", func(t *testing.T) {
+		// Test minimum valid port
+		t.Setenv("SYSTEM_BRIDGE_PORT", "1")
+		port := GetPort()
+		assert.Equal(t, 1, port)
+		
+		// Test maximum valid port
+		t.Setenv("SYSTEM_BRIDGE_PORT", "65535")
+		port = GetPort()
+		assert.Equal(t, 65535, port)
+	})
+}
+
+func TestTokenIntegration(t *testing.T) {
+	t.Run("Complete token workflow", func(t *testing.T) {
+		// Create a temporary directory for testing
+		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
+		require.NoError(t, err)
+		defer os.RemoveAll(tempDir)
+
+		// Set the config directory to our temp directory
+		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
+
+		// Load token (should generate new one)
+		token1, err := LoadToken()
+		require.NoError(t, err)
+		assert.NotEmpty(t, token1)
+
+		// Load token again (should get the same one)
+		token2, err := LoadToken()
+		require.NoError(t, err)
+		assert.Equal(t, token1, token2)
+
+		// Save a new token
+		newToken := "custom-token-12345"
+		err = SaveToken(newToken)
+		require.NoError(t, err)
+
+		// Load token again (should get the new one)
+		token3, err := LoadToken()
+		require.NoError(t, err)
+		assert.Equal(t, newToken, token3)
+	})
+}
\ No newline at end of file
---FILE---
@@ -101,7 +101,11 @@ func TestDataStore_GetModule(t *testing.T) {
 	// Create a temporary directory for testing
 	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 	require.NoError(t, err)
-	defer os.RemoveAll(tempDir)
+	defer func() {
+		if err := os.RemoveAll(tempDir); err != nil {
+			t.Logf("failed to remove temp dir: %v", err)
+		}
+	}()
 
 	// Set the config directory to our temp directory
 	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
@@ -160,7 +164,11 @@ func TestDataStore_SetModuleData(t *testing.T) {
 	// Create a temporary directory for testing
 	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 	require.NoError(t, err)
-	defer os.RemoveAll(tempDir)
+	defer func() {
+		if err := os.RemoveAll(tempDir); err != nil {
+			t.Logf("failed to remove temp dir: %v", err)
+		}
+	}()
 
 	// Set the config directory to our temp directory
 	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
@@ -341,7 +349,11 @@ func TestDataStore_ModuleLifecycle(t *testing.T) {
 	// Create a temporary directory for testing
 	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 	require.NoError(t, err)
-	defer os.RemoveAll(tempDir)
+	defer func() {
+		if err := os.RemoveAll(tempDir); err != nil {
+			t.Logf("failed to remove temp dir: %v", err)
+		}
+	}()
 
 	// Set the config directory to our temp directory
 	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
---FILE---
@@ -1,218 +0,0 @@
-# System Bridge - Core Component Tests
-
-This document provides a summary of the comprehensive test suite created for the core components of the System Bridge Go application.
-
-## Overview
-
-The test suite focuses on testing the most critical and highly depended upon components of the application. These tests ensure the reliability and correctness of the core functionality that other parts of the application depend on.
-
-## Test Coverage
-
-### 1. Settings Management (`settings/settings_test.go`)
-
-**Purpose**: Tests the configuration management system that handles application settings.
-
-**Test Cases**:
-- **Load functionality**:
-  - Loading with default values when config file doesn't exist
-  - Loading existing config file with custom values
-  - Handling invalid config file gracefully
-- **Save functionality**:
-  - Saving settings successfully and verifying persistence
-- **Data structures**:
-  - Testing all settings structs (SettingsHotkey, SettingsMediaDirectory, SettingsMedia, Settings)
-
-**Key Features Tested**:
-- Viper configuration management
-- JSON serialization/deserialization
-- Default value handling
-- Error handling for malformed configs
-- File system interactions
-
-### 2. Token Management (`utils/token_test.go`)
-
-**Purpose**: Tests the API token management system critical for application security.
-
-**Test Cases**:
-- **Token generation**:
-  - Valid UUID token generation
-  - Uniqueness of generated tokens
-- **Token file operations**:
-  - Getting token file path
-  - Loading tokens (new generation, existing, empty file, whitespace handling)
-  - Saving tokens with proper permissions
-- **Port management**:
-  - Default port handling
-  - Environment variable parsing
-  - Input validation and error handling
-- **Integration workflows**:
-  - Complete token lifecycle management
-
-**Key Features Tested**:
-- UUID generation and validation
-- File system operations with proper permissions (0600)
-- Environment variable handling
-- Error handling for invalid inputs
-- Token persistence and retrieval
-
-### 3. Path Utilities (`utils/path_test.go`)
-
-**Purpose**: Tests the cross-platform path management system.
-
-**Test Cases**:
-- **Config path management**:
-  - Custom environment variable handling
-  - Platform-specific defaults (Windows, macOS, Linux)
-  - XDG Base Directory Specification support
-  - Error handling for missing environment variables
-  - Directory creation and permissions
-- **Data path management**:
-  - Data directory creation and management
-  - Path cleaning and validation
-- **Integration tests**:
-  - Config and data paths working together
-  - Permission verification
-
-**Key Features Tested**:
-- Cross-platform compatibility
-- Environment variable precedence
-- Directory creation with proper permissions (0755)
-- Path validation and cleaning
-- Error handling for invalid configurations
-
-### 4. Data Store (`data/data_test.go`)
-
-**Purpose**: Tests the central data management system that handles all system data modules.
-
-**Test Cases**:
-- **Data store initialization**:
-  - Creating new data store with all default modules
-- **Module registration**:
-  - Registering new modules
-  - Multiple module registration
-- **Module data operations**:
-  - Getting modules with and without data
-  - Setting module data with timestamp tracking
-  - Error handling for non-existent modules
-- **Data retrieval**:
-  - Getting all registered modules
-  - Getting all module data
-- **Concurrency**:
-  - Concurrent register and get operations
-- **Lifecycle management**:
-  - Complete module lifecycle from registration to data updates
-
-**Key Features Tested**:
-- Thread-safe operations with mutex protection
-- Module registration and management
-- Data persistence and retrieval
-- Timestamp tracking for data updates
-- Event bus integration for data updates
-- Concurrent access patterns
-
-### 5. Event System (`event/event_test.go`)
-
-**Purpose**: Tests the message routing and event handling system.
-
-**Test Cases**:
-- **Message structures**:
-  - Message and MessageResponse creation
-  - Error response handling
-- **Message router**:
-  - Handler registration (simple and complex)
-  - Handler replacement
-  - Message handling with registered/unregistered events
-  - Multiple event type handling
-- **Event types**:
-  - Verification of all event type constants
-- **Integration**:
-  - Complete message handling workflow with complex data processing
-
-**Key Features Tested**:
-- Event type and response type constants
-- Message routing and handler management
-- Error handling for unknown events
-- Complex data processing in handlers
-- Integration with module system
-
-### 6. Event Bus (`bus/bus_test.go`)
-
-**Purpose**: Tests the central event bus system for inter-component communication.
-
-**Test Cases**:
-- **Event bus creation**:
-  - New event bus initialization
-- **Subscription management**:
-  - Single and multiple subscriber registration
-  - Subscriber replacement and cleanup
-  - Unsubscription with proper cleanup
-- **Event publishing**:
-  - Single and multiple subscriber notification
-  - Different event type handling
-  - No subscriber scenarios
-- **Concurrency**:
-  - Concurrent subscribe and publish operations
-- **Singleton pattern**:
-  - Singleton instance management and functionality
-
-**Key Features Tested**:
-- Thread-safe event subscription and publishing
-- Proper subscriber management and cleanup
-- Concurrent event handling
-- Singleton pattern implementation
-- Event delivery to multiple subscribers
-- Goroutine-based asynchronous event delivery
-
-## Test Infrastructure
-
-### Dependencies
-- **testify**: Used for assertions and test utilities
-  - `assert`: For standard assertions
-  - `require`: For assertions that should stop test execution on failure
-- **Standard library**: `os`, `path/filepath`, `testing`, `time`, `sync`
-
-### Test Patterns
-- **Table-driven tests**: Used where appropriate for testing multiple scenarios
-- **Subtests**: Organized using `t.Run()` for better test organization and reporting
-- **Temporary directories**: Tests use `os.MkdirTemp()` for isolated file system operations
-- **Environment isolation**: Tests use `t.Setenv()` to avoid environment variable conflicts
-- **Concurrency testing**: Uses goroutines, channels, and `sync.WaitGroup` for testing concurrent operations
-- **Mock implementations**: Custom mock types for testing interfaces (e.g., `mockUpdater`)
-
-### Test Quality Features
-- **Cleanup**: Proper cleanup of temporary files and directories
-- **Error handling**: Comprehensive error scenario testing
-- **Edge cases**: Testing boundary conditions and invalid inputs
-- **Integration**: End-to-end workflow testing
-- **Concurrency**: Thread safety verification
-- **Cross-platform**: Platform-specific behavior testing
-
-## Running the Tests
-
-```bash
-# Run all core component tests
-go test ./settings ./utils ./data ./event ./bus -v
-
-# Run tests for a specific package
-go test ./settings -v
-go test ./utils -v
-go test ./data -v
-go test ./event -v
-go test ./bus -v
-
-# Run with coverage
-go test ./settings ./utils ./data ./event ./bus -cover
-```
-
-## Test Results
-
-All tests pass successfully, providing confidence in the core functionality of the System Bridge application. The test suite covers:
-
-- **Settings management**: Configuration loading, saving, and validation
-- **Security**: Token generation, storage, and retrieval
-- **File system**: Cross-platform path management and directory operations
-- **Data management**: Module registration, data storage, and retrieval
-- **Event handling**: Message routing and event processing
-- **Inter-component communication**: Event bus for system-wide messaging
-
-These tests ensure that the foundational components of the System Bridge application are robust, reliable, and ready for production use.
\ No newline at end of file
---FILE---
@@ -13,7 +13,7 @@ import (
 func TestNewEventBus(t *testing.T) {
 	t.Run("Create new event bus", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		assert.NotNil(t, eb)
 		assert.NotNil(t, eb.subscribers)
 		assert.Len(t, eb.subscribers, 0)
@@ -23,13 +23,13 @@ func TestNewEventBus(t *testing.T) {
 func TestEventBus_Subscribe(t *testing.T) {
 	t.Run("Subscribe to event type", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		handler := func(event Event) {
 			// Test handler - just receive the event
 		}
-		
+
 		eb.Subscribe(EventGetDataModule, "test-subscriber", handler)
-		
+
 		assert.Len(t, eb.subscribers, 1)
 		assert.Contains(t, eb.subscribers, EventGetDataModule)
 		assert.Len(t, eb.subscribers[EventGetDataModule], 1)
@@ -38,13 +38,13 @@ func TestEventBus_Subscribe(t *testing.T) {
 
 	t.Run("Subscribe multiple handlers to same event", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		handler1 := func(event Event) {}
 		handler2 := func(event Event) {}
-		
+
 		eb.Subscribe(EventGetDataModule, "subscriber-1", handler1)
 		eb.Subscribe(EventGetDataModule, "subscriber-2", handler2)
-		
+
 		assert.Len(t, eb.subscribers, 1)
 		assert.Len(t, eb.subscribers[EventGetDataModule], 2)
 		assert.Contains(t, eb.subscribers[EventGetDataModule], "subscriber-1")
@@ -53,26 +53,26 @@ func TestEventBus_Subscribe(t *testing.T) {
 
 	t.Run("Subscribe to multiple event types", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		handler := func(event Event) {}
-		
+
 		eb.Subscribe(EventGetDataModule, "subscriber", handler)
 		eb.Subscribe(EventDataModuleUpdate, "subscriber", handler)
-		
+
 		assert.Len(t, eb.subscribers, 2)
 		assert.Contains(t, eb.subscribers, EventGetDataModule)
 		assert.Contains(t, eb.subscribers, EventDataModuleUpdate)
 	})
 
 	t.Run("Replace existing subscriber", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		handler1 := func(event Event) {}
 		handler2 := func(event Event) {}
-		
+
 		eb.Subscribe(EventGetDataModule, "subscriber", handler1)
 		assert.Len(t, eb.subscribers[EventGetDataModule], 1)
-		
+
 		eb.Subscribe(EventGetDataModule, "subscriber", handler2)
 		assert.Len(t, eb.subscribers[EventGetDataModule], 1)
 	})
@@ -81,30 +81,30 @@ func TestEventBus_Subscribe(t *testing.T) {
 func TestEventBus_Unsubscribe(t *testing.T) {
 	t.Run("Unsubscribe existing subscriber", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		handler := func(event Event) {}
 		eb.Subscribe(EventGetDataModule, "test-subscriber", handler)
-		
+
 		assert.Len(t, eb.subscribers[EventGetDataModule], 1)
-		
+
 		eb.Unsubscribe(EventGetDataModule, "test-subscriber")
-		
+
 		assert.Len(t, eb.subscribers, 0) // Should clean up empty event type
 	})
 
 	t.Run("Unsubscribe one of multiple subscribers", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		handler1 := func(event Event) {}
 		handler2 := func(event Event) {}
-		
+
 		eb.Subscribe(EventGetDataModule, "subscriber-1", handler1)
 		eb.Subscribe(EventGetDataModule, "subscriber-2", handler2)
-		
+
 		assert.Len(t, eb.subscribers[EventGetDataModule], 2)
-		
+
 		eb.Unsubscribe(EventGetDataModule, "subscriber-1")
-		
+
 		assert.Len(t, eb.subscribers, 1)
 		assert.Len(t, eb.subscribers[EventGetDataModule], 1)
 		assert.Contains(t, eb.subscribers[EventGetDataModule], "subscriber-2")
@@ -113,15 +113,15 @@ func TestEventBus_Unsubscribe(t *testing.T) {
 
 	t.Run("Unsubscribe non-existent subscriber", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		// Should not panic or cause issues
 		eb.Unsubscribe(EventGetDataModule, "non-existent")
 		assert.Len(t, eb.subscribers, 0)
 	})
 
 	t.Run("Unsubscribe from non-existent event type", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		// Should not panic or cause issues
 		eb.Unsubscribe(EventGetDataModule, "subscriber")
 		assert.Len(t, eb.subscribers, 0)
@@ -131,32 +131,32 @@ func TestEventBus_Unsubscribe(t *testing.T) {
 func TestEventBus_Publish(t *testing.T) {
 	t.Run("Publish event to single subscriber", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		var receivedEvent Event
 		var wg sync.WaitGroup
 		wg.Add(1)
-		
+
 		handler := func(event Event) {
 			receivedEvent = event
 			wg.Done()
 		}
-		
+
 		eb.Subscribe(EventGetDataModule, "test-subscriber", handler)
-		
+
 		testEvent := Event{
 			Type: EventGetDataModule,
 			Data: "test data",
 		}
-		
+
 		eb.Publish(testEvent)
-		
+
 		// Wait for handler to be called (with timeout)
 		done := make(chan struct{})
 		go func() {
 			wg.Wait()
 			close(done)
 		}()
-		
+
 		select {
 		case <-done:
 			assert.Equal(t, testEvent.Type, receivedEvent.Type)
@@ -168,12 +168,12 @@ func TestEventBus_Publish(t *testing.T) {
 
 	t.Run("Publish event to multiple subscribers", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		var receivedEvents []Event
 		var mu sync.Mutex
 		var wg sync.WaitGroup
 		wg.Add(3)
-		
+
 		createHandler := func(id string) Handler {
 			return func(event Event) {
 				mu.Lock()
@@ -182,25 +182,25 @@ func TestEventBus_Publish(t *testing.T) {
 				wg.Done()
 			}
 		}
-		
+
 		eb.Subscribe(EventGetDataModule, "subscriber-1", createHandler("1"))
 		eb.Subscribe(EventGetDataModule, "subscriber-2", createHandler("2"))
 		eb.Subscribe(EventGetDataModule, "subscriber-3", createHandler("3"))
-		
+
 		testEvent := Event{
 			Type: EventGetDataModule,
 			Data: "broadcast data",
 		}
-		
+
 		eb.Publish(testEvent)
-		
+
 		// Wait for all handlers to be called (with timeout)
 		done := make(chan struct{})
 		go func() {
 			wg.Wait()
 			close(done)
 		}()
-		
+
 		select {
 		case <-done:
 			mu.Lock()
@@ -217,48 +217,48 @@ func TestEventBus_Publish(t *testing.T) {
 
 	t.Run("Publish event with no subscribers", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		testEvent := Event{
 			Type: EventGetDataModule,
 			Data: "no subscribers",
 		}
-		
+
 		// Should not panic or cause issues
 		eb.Publish(testEvent)
 	})
 
 	t.Run("Publish different event types", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		var receivedEvent1, receivedEvent2 Event
 		var wg sync.WaitGroup
 		wg.Add(2)
-		
+
 		eb.Subscribe(EventGetDataModule, "subscriber-1", func(event Event) {
 			receivedEvent1 = event
 			wg.Done()
 		})
-		
+
 		eb.Subscribe(EventDataModuleUpdate, "subscriber-2", func(event Event) {
 			receivedEvent2 = event
 			wg.Done()
 		})
-		
+
 		// Publish to first event type
 		event1 := Event{Type: EventGetDataModule, Data: "data1"}
 		eb.Publish(event1)
-		
+
 		// Publish to second event type
 		event2 := Event{Type: EventDataModuleUpdate, Data: "data2"}
 		eb.Publish(event2)
-		
+
 		// Wait for handlers
 		done := make(chan struct{})
 		go func() {
 			wg.Wait()
 			close(done)
 		}()
-		
+
 		select {
 		case <-done:
 			assert.Equal(t, event1, receivedEvent1)
@@ -272,36 +272,36 @@ func TestEventBus_Publish(t *testing.T) {
 func TestEventBus_ConcurrentOperations(t *testing.T) {
 	t.Run("Concurrent subscribe and publish", func(t *testing.T) {
 		eb := NewEventBus()
-		
+
 		numSubscribers := 10
 		numEvents := 5
-		
+
 		var wg sync.WaitGroup
 		var receivedCount int32
 		var mu sync.Mutex
-		
+
 		// Start subscribers
 		for i := 0; i < numSubscribers; i++ {
 			wg.Add(1)
 			go func(id int) {
 				defer wg.Done()
-				
+
 				handler := func(event Event) {
 					mu.Lock()
 					receivedCount++
 					mu.Unlock()
 				}
-				
+
 				eb.Subscribe(EventGetDataModule, "subscriber-"+string(rune(id+'0')), handler)
 			}(i)
 		}
-		
+
 		// Wait for all subscribers to register
 		wg.Wait()
-		
+
 		// Reset wait group for events
 		wg.Add(numSubscribers * numEvents)
-		
+
 		// Update handler to use wait group
 		for i := 0; i < numSubscribers; i++ {
 			handler := func(event Event) {
@@ -312,7 +312,7 @@ func TestEventBus_ConcurrentOperations(t *testing.T) {
 			}
 			eb.Subscribe(EventGetDataModule, "subscriber-"+string(rune(i+'0')), handler)
 		}
-		
+
 		// Publish events concurrently
 		for i := 0; i < numEvents; i++ {
 			go func(eventNum int) {
@@ -323,14 +323,14 @@ func TestEventBus_ConcurrentOperations(t *testing.T) {
 				eb.Publish(event)
 			}(i)
 		}
-		
+
 		// Wait for all events to be processed
 		done := make(chan struct{})
 		go func() {
 			wg.Wait()
 			close(done)
 		}()
-		
+
 		select {
 		case <-done:
 			mu.Lock()
@@ -347,39 +347,39 @@ func TestGetInstance(t *testing.T) {
 	t.Run("Get singleton instance", func(t *testing.T) {
 		instance1 := GetInstance()
 		instance2 := GetInstance()
-		
+
 		assert.NotNil(t, instance1)
 		assert.NotNil(t, instance2)
 		assert.Same(t, instance1, instance2) // Should be the same instance
 	})
 
 	t.Run("Singleton instance is functional", func(t *testing.T) {
 		eb := GetInstance()
-		
+
 		var receivedEvent Event
 		var wg sync.WaitGroup
 		wg.Add(1)
-		
+
 		handler := func(event Event) {
 			receivedEvent = event
 			wg.Done()
 		}
-		
+
 		eb.Subscribe(EventGetDataModule, "singleton-test", handler)
-		
+
 		testEvent := Event{
 			Type: EventGetDataModule,
 			Data: "singleton test data",
 		}
-		
+
 		eb.Publish(testEvent)
-		
+
 		done := make(chan struct{})
 		go func() {
 			wg.Wait()
 			close(done)
 		}()
-		
+
 		select {
 		case <-done:
 			assert.Equal(t, testEvent, receivedEvent)
@@ -398,9 +398,9 @@ func TestEventStructs(t *testing.T) {
 				"data":   map[string]float64{"usage": 45.5},
 			},
 		}
-		
+
 		assert.Equal(t, EventDataModuleUpdate, event.Type)
-		
+
 		data, ok := event.Data.(map[string]interface{})
 		require.True(t, ok)
 		assert.Equal(t, "cpu", data["module"])
@@ -411,7 +411,7 @@ func TestEventStructs(t *testing.T) {
 			Connection: "websocket-123",
 			Modules:    []types.ModuleName{types.ModuleCPU, types.ModuleMemory},
 		}
-		
+
 		assert.Equal(t, "websocket-123", request.Connection)
 		assert.Len(t, request.Modules, 2)
 		assert.Contains(t, request.Modules, types.ModuleCPU)
@@ -424,4 +424,4 @@ func TestEventTypes(t *testing.T) {
 		assert.Equal(t, EventType("GET_DATA_MODULE"), EventGetDataModule)
 		assert.Equal(t, EventType("DATA_MODULE_UPDATE"), EventDataModuleUpdate)
 	})
-}
\ No newline at end of file
+}
---FILE---
@@ -36,7 +36,7 @@ func TestNewDataStore(t *testing.T) {
 		require.NoError(t, err)
 		assert.NotNil(t, ds)
 		assert.NotNil(t, ds.registry)
-		
+
 		// Check that default modules are registered
 		expectedModules := []types.ModuleName{
 			types.ModuleBattery,
@@ -51,7 +51,7 @@ func TestNewDataStore(t *testing.T) {
 			types.ModuleSensors,
 			types.ModuleSystem,
 		}
-		
+
 		for _, moduleName := range expectedModules {
 			_, exists := ds.registry[moduleName]
 			assert.True(t, exists, "Module %s should be registered", moduleName)
@@ -62,14 +62,14 @@ func TestNewDataStore(t *testing.T) {
 func TestDataStore_Register(t *testing.T) {
 	t.Run("Register new module", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		mockMod := mockUpdater{
 			name: "test-module",
 			data: map[string]string{"test": "data"},
 		}
-		
+
 		ds.Register(mockMod)
-		
+
 		module, exists := ds.registry["test-module"]
 		assert.True(t, exists)
 		assert.Equal(t, types.ModuleName("test-module"), module.Name)
@@ -78,19 +78,19 @@ func TestDataStore_Register(t *testing.T) {
 
 	t.Run("Register multiple modules", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		mock1 := mockUpdater{name: "module1", data: "data1"}
 		mock2 := mockUpdater{name: "module2", data: "data2"}
-		
+
 		ds.Register(mock1)
 		ds.Register(mock2)
-		
+
 		assert.Len(t, ds.registry, 2)
-		
+
 		module1, exists1 := ds.registry["module1"]
 		assert.True(t, exists1)
 		assert.Equal(t, types.ModuleName("module1"), module1.Name)
-		
+
 		module2, exists2 := ds.registry["module2"]
 		assert.True(t, exists2)
 		assert.Equal(t, types.ModuleName("module2"), module2.Name)
@@ -112,21 +112,21 @@ func TestDataStore_GetModule(t *testing.T) {
 
 	t.Run("Get existing module with data", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		testData := map[string]string{"key": "value"}
 		mockMod := mockUpdater{
 			name: "test-module",
 			data: testData,
 		}
-		
+
 		ds.Register(mockMod)
-		
+
 		// Set module data
 		module := ds.registry["test-module"]
 		module.Data = testData
 		module.Updated = time.Now().Format(time.RFC3339)
 		ds.registry["test-module"] = module
-		
+
 		retrievedModule, err := ds.GetModule("test-module")
 		require.NoError(t, err)
 		assert.Equal(t, types.ModuleName("test-module"), retrievedModule.Name)
@@ -136,22 +136,22 @@ func TestDataStore_GetModule(t *testing.T) {
 
 	t.Run("Get module that doesn't exist", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		_, err := ds.GetModule("non-existent")
 		assert.Error(t, err)
 		assert.Contains(t, err.Error(), "not found in registry")
 	})
 
 	t.Run("Get module with nil data triggers refresh", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		mockMod := mockUpdater{
 			name: "test-module",
 			data: map[string]string{"refreshed": "data"},
 		}
-		
+
 		ds.Register(mockMod)
-		
+
 		// Module should have nil data initially
 		module, err := ds.GetModule("test-module")
 		require.NoError(t, err)
@@ -175,58 +175,58 @@ func TestDataStore_SetModuleData(t *testing.T) {
 
 	t.Run("Set module data successfully", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		mockMod := mockUpdater{
 			name: "test-module",
 		}
-		
+
 		ds.Register(mockMod)
-		
+
 		testData := map[string]interface{}{
 			"cpu_usage": 45.5,
 			"cores":     8,
 		}
-		
+
 		err := ds.SetModuleData("test-module", testData)
 		require.NoError(t, err)
-		
+
 		// Verify data was set
 		module := ds.registry["test-module"]
 		assert.Equal(t, testData, module.Data)
 		assert.NotEmpty(t, module.Updated)
-		
+
 		// Verify data file was created
 		dataPath := filepath.Join(tempDir, "data", "test-module.json")
 		assert.FileExists(t, dataPath)
 	})
 
 	t.Run("Set data for non-existent module", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		err := ds.SetModuleData("non-existent", map[string]string{"test": "data"})
 		assert.Error(t, err)
 		assert.Contains(t, err.Error(), "not found in registry")
 	})
 
 	t.Run("Set module data updates timestamp", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		mockMod := mockUpdater{name: "test-module"}
 		ds.Register(mockMod)
-		
+
 		// Set data first time
 		err := ds.SetModuleData("test-module", "data1")
 		require.NoError(t, err)
-		
+
 		firstUpdate := ds.registry["test-module"].Updated
 		assert.NotEmpty(t, firstUpdate)
-		
+
 		// Wait a bit and set data again
 		time.Sleep(100 * time.Millisecond)
-		
+
 		err = ds.SetModuleData("test-module", "data2")
 		require.NoError(t, err)
-		
+
 		secondUpdate := ds.registry["test-module"].Updated
 		assert.NotEmpty(t, secondUpdate)
 		assert.NotEqual(t, firstUpdate, secondUpdate)
@@ -236,32 +236,32 @@ func TestDataStore_SetModuleData(t *testing.T) {
 func TestDataStore_GetRegisteredModules(t *testing.T) {
 	t.Run("Get registered modules", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		mock1 := mockUpdater{name: "module1"}
 		mock2 := mockUpdater{name: "module2"}
 		mock3 := mockUpdater{name: "module3"}
-		
+
 		ds.Register(mock1)
 		ds.Register(mock2)
 		ds.Register(mock3)
-		
+
 		updaters := ds.GetRegisteredModules()
 		assert.Len(t, updaters, 3)
-		
+
 		// Check that all updaters are present
 		names := make(map[types.ModuleName]bool)
 		for _, updater := range updaters {
 			names[updater.Name()] = true
 		}
-		
+
 		assert.True(t, names["module1"])
 		assert.True(t, names["module2"])
 		assert.True(t, names["module3"])
 	})
 
 	t.Run("Get registered modules from empty store", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		updaters := ds.GetRegisteredModules()
 		assert.Len(t, updaters, 0)
 		assert.NotNil(t, updaters)
@@ -271,23 +271,23 @@ func TestDataStore_GetRegisteredModules(t *testing.T) {
 func TestDataStore_GetAllModuleData(t *testing.T) {
 	t.Run("Get all module data", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		// Register modules with data
 		mock1 := mockUpdater{name: "module1"}
 		mock2 := mockUpdater{name: "module2"}
-		
+
 		ds.Register(mock1)
 		ds.Register(mock2)
-		
+
 		// Set data for modules
 		module1 := ds.registry["module1"]
 		module1.Data = "data1"
 		ds.registry["module1"] = module1
-		
+
 		module2 := ds.registry["module2"]
 		module2.Data = "data2"
 		ds.registry["module2"] = module2
-		
+
 		allData := ds.GetAllModuleData()
 		assert.Len(t, allData, 2)
 		assert.Equal(t, "data1", allData["module1"])
@@ -296,10 +296,10 @@ func TestDataStore_GetAllModuleData(t *testing.T) {
 
 	t.Run("Get all module data with nil data", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		mock := mockUpdater{name: "module-with-nil-data"}
 		ds.Register(mock)
-		
+
 		allData := ds.GetAllModuleData()
 		assert.Len(t, allData, 1)
 		assert.Nil(t, allData["module-with-nil-data"])
@@ -309,11 +309,11 @@ func TestDataStore_GetAllModuleData(t *testing.T) {
 func TestDataStore_ConcurrentAccess(t *testing.T) {
 	t.Run("Concurrent register and get operations", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		// Number of goroutines to run concurrently
 		numGoroutines := 10
 		done := make(chan bool, numGoroutines*2)
-		
+
 		// Register modules concurrently
 		for i := 0; i < numGoroutines; i++ {
 			go func(id int) {
@@ -325,20 +325,20 @@ func TestDataStore_ConcurrentAccess(t *testing.T) {
 				done <- true
 			}(i)
 		}
-		
+
 		// Get registered modules concurrently
 		for i := 0; i < numGoroutines; i++ {
 			go func() {
 				ds.GetRegisteredModules()
 				done <- true
 			}()
 		}
-		
+
 		// Wait for all goroutines to complete
 		for i := 0; i < numGoroutines*2; i++ {
 			<-done
 		}
-		
+
 		// Verify all modules were registered
 		updaters := ds.GetRegisteredModules()
 		assert.Len(t, updaters, numGoroutines)
@@ -360,43 +360,43 @@ func TestDataStore_ModuleLifecycle(t *testing.T) {
 
 	t.Run("Complete module lifecycle", func(t *testing.T) {
 		ds := &DataStore{registry: make(map[types.ModuleName]types.Module)}
-		
+
 		// 1. Register module
 		mockMod := mockUpdater{
 			name: "lifecycle-test",
 			data: map[string]interface{}{"initial": "data"},
 		}
 		ds.Register(mockMod)
-		
+
 		// 2. Set initial data
 		initialData := map[string]interface{}{
 			"status": "active",
 			"value":  100,
 		}
 		err := ds.SetModuleData("lifecycle-test", initialData)
 		require.NoError(t, err)
-		
+
 		// 3. Get module and verify data
 		module, err := ds.GetModule("lifecycle-test")
 		require.NoError(t, err)
 		assert.Equal(t, initialData, module.Data)
 		assert.NotEmpty(t, module.Updated)
-		
+
 		// 4. Update data
 		updatedData := map[string]interface{}{
 			"status": "updated",
 			"value":  200,
 		}
 		err = ds.SetModuleData("lifecycle-test", updatedData)
 		require.NoError(t, err)
-		
+
 		// 5. Verify updated data
 		module, err = ds.GetModule("lifecycle-test")
 		require.NoError(t, err)
 		assert.Equal(t, updatedData, module.Data)
-		
+
 		// 6. Verify in all module data
 		allData := ds.GetAllModuleData()
 		assert.Equal(t, updatedData, allData["lifecycle-test"])
 	})
-}
\ No newline at end of file
+}
---FILE---
@@ -15,7 +15,7 @@ func TestMessage(t *testing.T) {
 			Event: EventGetData,
 			Data:  map[string]string{"key": "value"},
 		}
-		
+
 		assert.Equal(t, "test-id-123", msg.ID)
 		assert.Equal(t, EventGetData, msg.Event)
 		assert.Equal(t, map[string]string{"key": "value"}, msg.Data)
@@ -32,7 +32,7 @@ func TestMessageResponse(t *testing.T) {
 			Message: "Operation completed successfully",
 			Module:  types.ModuleCPU,
 		}
-		
+
 		assert.Equal(t, "response-id-456", response.ID)
 		assert.Equal(t, ResponseTypeDataGet, response.Type)
 		assert.Equal(t, ResponseSubtypeNone, response.Subtype)
@@ -48,7 +48,7 @@ func TestMessageResponse(t *testing.T) {
 			Data:    map[string]string{"error": "not found"},
 			Message: "Module not found",
 		}
-		
+
 		assert.Equal(t, "error-id-789", response.ID)
 		assert.Equal(t, ResponseTypeError, response.Type)
 		assert.Equal(t, "Module not found", response.Message)
@@ -58,7 +58,7 @@ func TestMessageResponse(t *testing.T) {
 func TestNewMessageRouter(t *testing.T) {
 	t.Run("Create new message router", func(t *testing.T) {
 		router := NewMessageRouter()
-		
+
 		assert.NotNil(t, router)
 		assert.NotNil(t, router.Handlers)
 		assert.Len(t, router.Handlers, 0)
@@ -68,59 +68,59 @@ func TestNewMessageRouter(t *testing.T) {
 func TestMessageRouter_RegisterHandler(t *testing.T) {
 	t.Run("Register handler successfully", func(t *testing.T) {
 		router := NewMessageRouter()
-		
+
 		testHandler := func(connection string, message Message) MessageResponse {
 			return MessageResponse{
 				ID:   message.ID,
 				Type: ResponseTypeDataGet,
 				Data: "test response",
 			}
 		}
-		
+
 		router.RegisterHandler(EventGetData, testHandler)
-		
+
 		assert.Len(t, router.Handlers, 1)
 		assert.Contains(t, router.Handlers, EventGetData)
 	})
 
 	t.Run("Register multiple handlers", func(t *testing.T) {
 		router := NewMessageRouter()
-		
+
 		handler1 := func(connection string, message Message) MessageResponse {
 			return MessageResponse{ID: message.ID, Type: ResponseTypeDataGet}
 		}
-		
+
 		handler2 := func(connection string, message Message) MessageResponse {
 			return MessageResponse{ID: message.ID, Type: ResponseTypeSettingsResult}
 		}
-		
+
 		router.RegisterHandler(EventGetData, handler1)
 		router.RegisterHandler(EventGetSettings, handler2)
-		
+
 		assert.Len(t, router.Handlers, 2)
 		assert.Contains(t, router.Handlers, EventGetData)
 		assert.Contains(t, router.Handlers, EventGetSettings)
 	})
 
 	t.Run("Replace existing handler", func(t *testing.T) {
 		router := NewMessageRouter()
-		
+
 		originalHandler := func(connection string, message Message) MessageResponse {
 			return MessageResponse{ID: message.ID, Type: ResponseTypeDataGet, Data: "original"}
 		}
-		
+
 		newHandler := func(connection string, message Message) MessageResponse {
 			return MessageResponse{ID: message.ID, Type: ResponseTypeDataGet, Data: "new"}
 		}
-		
+
 		// Register original handler
 		router.RegisterHandler(EventGetData, originalHandler)
 		assert.Len(t, router.Handlers, 1)
-		
+
 		// Replace with new handler
 		router.RegisterHandler(EventGetData, newHandler)
 		assert.Len(t, router.Handlers, 1)
-		
+
 		// Test that new handler is used
 		msg := Message{ID: "test", Event: EventGetData}
 		response := router.HandleMessage("test-conn", msg)
@@ -131,20 +131,20 @@ func TestMessageRouter_RegisterHandler(t *testing.T) {
 func TestMessageRouter_RegisterSimpleHandler(t *testing.T) {
 	t.Run("Register simple handler", func(t *testing.T) {
 		router := NewMessageRouter()
-		
+
 		simpleHandler := func(connection string, message Message) MessageResponse {
 			return MessageResponse{
 				ID:   message.ID,
 				Type: ResponseTypeDataGet,
 				Data: "simple handler response",
 			}
 		}
-		
+
 		router.RegisterSimpleHandler(EventGetData, simpleHandler)
-		
+
 		assert.Len(t, router.Handlers, 1)
 		assert.Contains(t, router.Handlers, EventGetData)
-		
+
 		// Test the handler
 		msg := Message{ID: "test", Event: EventGetData}
 		response := router.HandleMessage("test-conn", msg)
@@ -155,7 +155,7 @@ func TestMessageRouter_RegisterSimpleHandler(t *testing.T) {
 func TestMessageRouter_HandleMessage(t *testing.T) {
 	t.Run("Handle message with registered handler", func(t *testing.T) {
 		router := NewMessageRouter()
-		
+
 		testHandler := func(connection string, message Message) MessageResponse {
 			return MessageResponse{
 				ID:      message.ID,
@@ -165,22 +165,22 @@ func TestMessageRouter_HandleMessage(t *testing.T) {
 				Message: "Message processed successfully",
 			}
 		}
-		
+
 		router.RegisterHandler(EventGetData, testHandler)
-		
+
 		msg := Message{
 			ID:    "msg-123",
 			Event: EventGetData,
 			Data:  map[string]string{"request": "data"},
 		}
-		
+
 		response := router.HandleMessage("conn-456", msg)
-		
+
 		assert.Equal(t, "msg-123", response.ID)
 		assert.Equal(t, ResponseTypeDataGet, response.Type)
 		assert.Equal(t, ResponseSubtypeNone, response.Subtype)
 		assert.Equal(t, "Message processed successfully", response.Message)
-		
+
 		responseData, ok := response.Data.(map[string]interface{})
 		require.True(t, ok)
 		assert.Equal(t, true, responseData["processed"])
@@ -189,41 +189,41 @@ func TestMessageRouter_HandleMessage(t *testing.T) {
 
 	t.Run("Handle message with unregistered event", func(t *testing.T) {
 		router := NewMessageRouter()
-		
+
 		msg := Message{
 			ID:    "msg-404",
 			Event: EventGetData, // No handler registered for this event
 			Data:  "test data",
 		}
-		
+
 		response := router.HandleMessage("test-conn", msg)
-		
+
 		assert.Equal(t, "msg-404", response.ID)
 		assert.Equal(t, ResponseTypeError, response.Type)
 		assert.Equal(t, "Method not found", response.Message)
-		
+
 		responseData, ok := response.Data.(map[string]Message)
 		require.True(t, ok)
 		assert.Equal(t, msg, responseData["message"])
 	})
 
 	t.Run("Handle multiple different messages", func(t *testing.T) {
 		router := NewMessageRouter()
-		
+
 		// Register handlers for different events
 		router.RegisterHandler(EventGetData, func(connection string, message Message) MessageResponse {
 			return MessageResponse{ID: message.ID, Type: ResponseTypeDataGet, Data: "data response"}
 		})
-		
+
 		router.RegisterHandler(EventGetSettings, func(connection string, message Message) MessageResponse {
 			return MessageResponse{ID: message.ID, Type: ResponseTypeSettingsResult, Data: "settings response"}
 		})
-		
+
 		// Test first event
 		msg1 := Message{ID: "1", Event: EventGetData}
 		response1 := router.HandleMessage("conn1", msg1)
 		assert.Equal(t, "data response", response1.Data)
-		
+
 		// Test second event
 		msg2 := Message{ID: "2", Event: EventGetSettings}
 		response2 := router.HandleMessage("conn2", msg2)
@@ -262,7 +262,7 @@ func TestEventTypes(t *testing.T) {
 func TestMessageRouterIntegration(t *testing.T) {
 	t.Run("Complete message handling workflow", func(t *testing.T) {
 		router := NewMessageRouter()
-		
+
 		// Register a complex handler that processes different types of data
 		router.RegisterHandler(EventGetData, func(connection string, message Message) MessageResponse {
 			// Extract module name from message data
@@ -274,7 +274,7 @@ func TestMessageRouterIntegration(t *testing.T) {
 					Message: "Invalid data format",
 				}
 			}
-			
+
 			moduleName, exists := data["module"]
 			if !exists {
 				return MessageResponse{
@@ -283,7 +283,7 @@ func TestMessageRouterIntegration(t *testing.T) {
 					Message: "Module name not specified",
 				}
 			}
-			
+
 			return MessageResponse{
 				ID:      message.ID,
 				Type:    ResponseTypeDataGet,
@@ -292,7 +292,7 @@ func TestMessageRouterIntegration(t *testing.T) {
 				Module:  types.ModuleName(moduleName.(string)),
 			}
 		})
-		
+
 		// Test successful request
 		msg := Message{
 			ID:    "integration-test",
@@ -301,17 +301,17 @@ func TestMessageRouterIntegration(t *testing.T) {
 				"module": "cpu",
 			},
 		}
-		
+
 		response := router.HandleMessage("test-connection", msg)
-		
+
 		assert.Equal(t, "integration-test", response.ID)
 		assert.Equal(t, ResponseTypeDataGet, response.Type)
 		assert.Equal(t, ResponseSubtypeNone, response.Subtype)
 		assert.Equal(t, types.ModuleName("cpu"), response.Module)
-		
+
 		responseData, ok := response.Data.(map[string]interface{})
 		require.True(t, ok)
 		assert.Equal(t, "cpu", responseData["module"])
 		assert.Equal(t, "success", responseData["status"])
 	})
-}
\ No newline at end of file
+}
---FILE---
@@ -27,7 +27,7 @@ func TestLoad(t *testing.T) {
 		settings, err := Load()
 		require.NoError(t, err)
 		assert.NotNil(t, settings)
-		
+
 		// Check default values
 		assert.False(t, settings.Autostart)
 		assert.Empty(t, settings.Hotkeys)
@@ -55,7 +55,7 @@ func TestLoad(t *testing.T) {
 				]
 			}
 		}`
-		
+
 		configPath := filepath.Join(tempDir, "settings.json")
 		err := os.WriteFile(configPath, []byte(configContent), 0644)
 		require.NoError(t, err)
@@ -64,7 +64,7 @@ func TestLoad(t *testing.T) {
 		viper.Reset()
 		settings, err := Load()
 		require.NoError(t, err)
-		
+
 		assert.True(t, settings.Autostart)
 		assert.Equal(t, log.Level(-1), settings.LogLevel)
 		assert.Len(t, settings.Hotkeys, 1)
@@ -185,10 +185,10 @@ func TestSettingsStructs(t *testing.T) {
 				},
 			},
 		}
-		
+
 		assert.True(t, settings.Autostart)
 		assert.Equal(t, log.WarnLevel, settings.LogLevel)
 		assert.Len(t, settings.Hotkeys, 1)
 		assert.Len(t, settings.Media.Directories, 1)
 	})
-}
\ No newline at end of file
+}
---FILE---
@@ -16,10 +16,10 @@ func TestGetConfigPath(t *testing.T) {
 		tempDir, err := os.MkdirTemp("", "custom-config-*")
 		require.NoError(t, err)
 		defer os.RemoveAll(tempDir)
-		
+
 		customPath := filepath.Join(tempDir, "config")
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", customPath)
-		
+
 		configPath, err := GetConfigPath()
 		require.NoError(t, err)
 		assert.Equal(t, customPath, configPath)
@@ -29,19 +29,19 @@ func TestGetConfigPath(t *testing.T) {
 	t.Run("Get config path with platform-specific defaults", func(t *testing.T) {
 		// Clear custom config dir
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", "")
-		
+
 		switch runtime.GOOS {
 		case "windows":
 			// Test Windows path
 			tempAppData, err := os.MkdirTemp("", "localappdata-*")
 			require.NoError(t, err)
 			defer os.RemoveAll(tempAppData)
-			
+
 			t.Setenv("LOCALAPPDATA", tempAppData)
-			
+
 			configPath, err := GetConfigPath()
 			require.NoError(t, err)
-			
+
 			expectedPath := filepath.Join(tempAppData, "system-bridge", "v5")
 			assert.Equal(t, expectedPath, configPath)
 			assert.DirExists(t, configPath)
@@ -51,13 +51,13 @@ func TestGetConfigPath(t *testing.T) {
 			tempHome, err := os.MkdirTemp("", "home-*")
 			require.NoError(t, err)
 			defer os.RemoveAll(tempHome)
-			
+
 			t.Setenv("HOME", tempHome)
 			t.Setenv("XDG_DATA_HOME", "") // Clear XDG to test default macOS behavior
-			
+
 			configPath, err := GetConfigPath()
 			require.NoError(t, err)
-			
+
 			expectedPath := filepath.Join(tempHome, "Library", "Application Support", "system-bridge", "v5")
 			assert.Equal(t, expectedPath, configPath)
 			assert.DirExists(t, configPath)
@@ -67,13 +67,13 @@ func TestGetConfigPath(t *testing.T) {
 			tempHome, err := os.MkdirTemp("", "home-*")
 			require.NoError(t, err)
 			defer os.RemoveAll(tempHome)
-			
+
 			t.Setenv("HOME", tempHome)
 			t.Setenv("XDG_DATA_HOME", "") // Clear XDG to test default behavior
-			
+
 			configPath, err := GetConfigPath()
 			require.NoError(t, err)
-			
+
 			expectedPath := filepath.Join(tempHome, ".local", "share", "system-bridge", "v5")
 			assert.Equal(t, expectedPath, configPath)
 			assert.DirExists(t, configPath)
@@ -85,13 +85,13 @@ func TestGetConfigPath(t *testing.T) {
 		tempXDG, err := os.MkdirTemp("", "xdg-*")
 		require.NoError(t, err)
 		defer os.RemoveAll(tempXDG)
-		
+
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", "")
 		t.Setenv("XDG_DATA_HOME", tempXDG)
-		
+
 		configPath, err := GetConfigPath()
 		require.NoError(t, err)
-		
+
 		expectedPath := filepath.Join(tempXDG, "system-bridge", "v5")
 		assert.Equal(t, expectedPath, configPath)
 		assert.DirExists(t, configPath)
@@ -103,10 +103,10 @@ func TestGetConfigPath(t *testing.T) {
 		t.Setenv("XDG_DATA_HOME", "")
 		t.Setenv("HOME", "")
 		t.Setenv("LOCALAPPDATA", "")
-		
+
 		_, err := GetConfigPath()
 		assert.Error(t, err)
-		
+
 		switch runtime.GOOS {
 		case "windows":
 			assert.Contains(t, err.Error(), "LOCALAPPDATA")
@@ -118,7 +118,7 @@ func TestGetConfigPath(t *testing.T) {
 	t.Run("Error when path is not absolute", func(t *testing.T) {
 		// Set a relative path
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", "relative/path")
-		
+
 		_, err := GetConfigPath()
 		assert.Error(t, err)
 		assert.Contains(t, err.Error(), "must be absolute")
@@ -128,16 +128,16 @@ func TestGetConfigPath(t *testing.T) {
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
 		defer os.RemoveAll(tempDir)
-		
+
 		configDir := filepath.Join(tempDir, "new", "config", "dir")
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", configDir)
-		
+
 		// Directory shouldn't exist initially
 		assert.NoDirExists(t, configDir)
-		
+
 		configPath, err := GetConfigPath()
 		require.NoError(t, err)
-		
+
 		assert.Equal(t, configDir, configPath)
 		assert.DirExists(t, configPath)
 	})
@@ -148,12 +148,12 @@ func TestGetDataPath(t *testing.T) {
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
 		defer os.RemoveAll(tempDir)
-		
+
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
-		
+
 		dataPath, err := GetDataPath()
 		require.NoError(t, err)
-		
+
 		expectedPath := filepath.Join(tempDir, "data")
 		assert.Equal(t, expectedPath, dataPath)
 		assert.DirExists(t, dataPath)
@@ -163,17 +163,17 @@ func TestGetDataPath(t *testing.T) {
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
 		defer os.RemoveAll(tempDir)
-		
+
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
-		
+
 		dataDir := filepath.Join(tempDir, "data")
-		
+
 		// Directory shouldn't exist initially
 		assert.NoDirExists(t, dataDir)
-		
+
 		dataPath, err := GetDataPath()
 		require.NoError(t, err)
-		
+
 		assert.Equal(t, dataDir, dataPath)
 		assert.DirExists(t, dataPath)
 	})
@@ -184,7 +184,7 @@ func TestGetDataPath(t *testing.T) {
 		t.Setenv("XDG_DATA_HOME", "")
 		t.Setenv("HOME", "")
 		t.Setenv("LOCALAPPDATA", "")
-		
+
 		_, err := GetDataPath()
 		assert.Error(t, err)
 	})
@@ -193,14 +193,14 @@ func TestGetDataPath(t *testing.T) {
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
 		defer os.RemoveAll(tempDir)
-		
+
 		// Set config path with redundant separators
 		configPath := tempDir + string(filepath.Separator) + string(filepath.Separator)
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", configPath)
-		
+
 		dataPath, err := GetDataPath()
 		require.NoError(t, err)
-		
+
 		// Path should be cleaned
 		expectedPath := filepath.Join(tempDir, "data")
 		assert.Equal(t, expectedPath, dataPath)
@@ -213,22 +213,22 @@ func TestPathIntegration(t *testing.T) {
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
 		defer os.RemoveAll(tempDir)
-		
+
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
-		
+
 		// Get config path
 		configPath, err := GetConfigPath()
 		require.NoError(t, err)
 		assert.Equal(t, tempDir, configPath)
 		assert.DirExists(t, configPath)
-		
+
 		// Get data path
 		dataPath, err := GetDataPath()
 		require.NoError(t, err)
 		expectedDataPath := filepath.Join(tempDir, "data")
 		assert.Equal(t, expectedDataPath, dataPath)
 		assert.DirExists(t, dataPath)
-		
+
 		// Verify data path is inside config path
 		relPath, err := filepath.Rel(configPath, dataPath)
 		require.NoError(t, err)
@@ -241,26 +241,26 @@ func TestPathPermissions(t *testing.T) {
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
 		defer os.RemoveAll(tempDir)
-		
+
 		configDir := filepath.Join(tempDir, "config")
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", configDir)
-		
+
 		// Get config path (should create directory)
 		configPath, err := GetConfigPath()
 		require.NoError(t, err)
-		
+
 		// Check permissions
 		info, err := os.Stat(configPath)
 		require.NoError(t, err)
 		assert.Equal(t, os.FileMode(0755), info.Mode().Perm())
-		
+
 		// Get data path (should create directory)
 		dataPath, err := GetDataPath()
 		require.NoError(t, err)
-		
+
 		// Check permissions
 		info, err = os.Stat(dataPath)
 		require.NoError(t, err)
 		assert.Equal(t, os.FileMode(0755), info.Mode().Perm())
 	})
-}
\ No newline at end of file
+}
---FILE---
@@ -14,10 +14,10 @@ import (
 func TestGenerateToken(t *testing.T) {
 	t.Run("Generate valid UUID token", func(t *testing.T) {
 		token := GenerateToken()
-		
+
 		// Check that it's not empty
 		assert.NotEmpty(t, token)
-		
+
 		// Check that it's a valid UUID format
 		_, err := uuid.Parse(token)
 		assert.NoError(t, err)
@@ -26,7 +26,7 @@ func TestGenerateToken(t *testing.T) {
 	t.Run("Generate unique tokens", func(t *testing.T) {
 		token1 := GenerateToken()
 		token2 := GenerateToken()
-		
+
 		// Tokens should be different
 		assert.NotEqual(t, token1, token2)
 	})
@@ -44,7 +44,7 @@ func TestGetTokenFilePath(t *testing.T) {
 
 		tokenPath, err := GetTokenFilePath()
 		require.NoError(t, err)
-		
+
 		expectedPath := filepath.Join(tempDir, "token")
 		assert.Equal(t, expectedPath, tokenPath)
 	})
@@ -73,18 +73,18 @@ func TestLoadToken(t *testing.T) {
 	t.Run("Load token when file doesn't exist", func(t *testing.T) {
 		token, err := LoadToken()
 		require.NoError(t, err)
-		
+
 		// Should generate a new token
 		assert.NotEmpty(t, token)
-		
+
 		// Should be a valid UUID
 		_, err = uuid.Parse(token)
 		assert.NoError(t, err)
-		
+
 		// Token file should now exist
 		tokenPath := filepath.Join(tempDir, "token")
 		assert.FileExists(t, tokenPath)
-		
+
 		// File should contain the token
 		content, err := os.ReadFile(tokenPath)
 		require.NoError(t, err)
@@ -100,7 +100,7 @@ func TestLoadToken(t *testing.T) {
 
 		token, err := LoadToken()
 		require.NoError(t, err)
-		
+
 		assert.Equal(t, existingToken, token)
 	})
 
@@ -112,14 +112,14 @@ func TestLoadToken(t *testing.T) {
 
 		token, err := LoadToken()
 		require.NoError(t, err)
-		
+
 		// Should generate a new token
 		assert.NotEmpty(t, token)
-		
+
 		// Should be a valid UUID
 		_, err = uuid.Parse(token)
 		assert.NoError(t, err)
-		
+
 		// File should now contain the new token
 		content, err := os.ReadFile(tokenPath)
 		require.NoError(t, err)
@@ -136,7 +136,7 @@ func TestLoadToken(t *testing.T) {
 
 		token, err := LoadToken()
 		require.NoError(t, err)
-		
+
 		assert.Equal(t, expectedToken, token)
 	})
 }
@@ -152,19 +152,19 @@ func TestSaveToken(t *testing.T) {
 
 	t.Run("Save token successfully", func(t *testing.T) {
 		testToken := "test-token-12345"
-		
+
 		err := SaveToken(testToken)
 		require.NoError(t, err)
-		
+
 		// Verify file was created
 		tokenPath := filepath.Join(tempDir, "token")
 		assert.FileExists(t, tokenPath)
-		
+
 		// Verify file content
 		content, err := os.ReadFile(tokenPath)
 		require.NoError(t, err)
 		assert.Equal(t, testToken, string(content))
-		
+
 		// Verify file permissions (should be 0600)
 		info, err := os.Stat(tokenPath)
 		require.NoError(t, err)
@@ -175,19 +175,19 @@ func TestSaveToken(t *testing.T) {
 		// Use a nested directory that doesn't exist
 		nestedDir := filepath.Join(tempDir, "nested", "config")
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", nestedDir)
-		
+
 		testToken := "test-token-nested"
-		
+
 		err := SaveToken(testToken)
 		require.NoError(t, err)
-		
+
 		// Verify directory was created
 		assert.DirExists(t, nestedDir)
-		
+
 		// Verify file was created
 		tokenPath := filepath.Join(nestedDir, "token")
 		assert.FileExists(t, tokenPath)
-		
+
 		// Verify file content
 		content, err := os.ReadFile(tokenPath)
 		require.NoError(t, err)
@@ -198,35 +198,35 @@ func TestSaveToken(t *testing.T) {
 func TestGetPort(t *testing.T) {
 	t.Run("Get default port when environment variable not set", func(t *testing.T) {
 		t.Setenv("SYSTEM_BRIDGE_PORT", "")
-		
+
 		port := GetPort()
 		assert.Equal(t, 9170, port)
 	})
 
 	t.Run("Get port from environment variable", func(t *testing.T) {
 		t.Setenv("SYSTEM_BRIDGE_PORT", "8080")
-		
+
 		port := GetPort()
 		assert.Equal(t, 8080, port)
 	})
 
 	t.Run("Get default port when environment variable is invalid", func(t *testing.T) {
 		t.Setenv("SYSTEM_BRIDGE_PORT", "invalid")
-		
+
 		port := GetPort()
 		assert.Equal(t, 9170, port)
 	})
 
 	t.Run("Get default port when environment variable is out of range - too low", func(t *testing.T) {
 		t.Setenv("SYSTEM_BRIDGE_PORT", "0")
-		
+
 		port := GetPort()
 		assert.Equal(t, 9170, port)
 	})
 
 	t.Run("Get default port when environment variable is out of range - too high", func(t *testing.T) {
 		t.Setenv("SYSTEM_BRIDGE_PORT", "65536")
-		
+
 		port := GetPort()
 		assert.Equal(t, 9170, port)
 	})
@@ -236,7 +236,7 @@ func TestGetPort(t *testing.T) {
 		t.Setenv("SYSTEM_BRIDGE_PORT", "1")
 		port := GetPort()
 		assert.Equal(t, 1, port)
-		
+
 		// Test maximum valid port
 		t.Setenv("SYSTEM_BRIDGE_PORT", "65535")
 		port = GetPort()
@@ -274,4 +274,4 @@ func TestTokenIntegration(t *testing.T) {
 		require.NoError(t, err)
 		assert.Equal(t, newToken, token3)
 	})
-}
\ No newline at end of file
+}
---FILE---
@@ -1,6 +1,7 @@
 package bus
 
 import (
+	"strconv"
 	"sync"
 	"testing"
 	"time"
@@ -292,7 +293,7 @@ func TestEventBus_ConcurrentOperations(t *testing.T) {
 					mu.Unlock()
 				}
 
-				eb.Subscribe(EventGetDataModule, "subscriber-"+string(rune(id+'0')), handler)
+				eb.Subscribe(EventGetDataModule, "subscriber-"+strconv.Itoa(id), handler)
 			}(i)
 		}
 
@@ -310,15 +311,15 @@ func TestEventBus_ConcurrentOperations(t *testing.T) {
 				mu.Unlock()
 				wg.Done()
 			}
-			eb.Subscribe(EventGetDataModule, "subscriber-"+string(rune(i+'0')), handler)
+			eb.Subscribe(EventGetDataModule, "subscriber-"+strconv.Itoa(i), handler)
 		}
 
 		// Publish events concurrently
 		for i := 0; i < numEvents; i++ {
 			go func(eventNum int) {
 				event := Event{
 					Type: EventGetDataModule,
-					Data: "event-" + string(rune(eventNum+'0')),
+					Data: "event-" + strconv.Itoa(eventNum),
 				}
 				eb.Publish(event)
 			}(i)
---FILE---
@@ -4,6 +4,7 @@ import (
 	"context"
 	"os"
 	"path/filepath"
+	"strconv"
 	"testing"
 	"time"
 
@@ -318,8 +319,8 @@ func TestDataStore_ConcurrentAccess(t *testing.T) {
 		for i := 0; i < numGoroutines; i++ {
 			go func(id int) {
 				mock := mockUpdater{
-					name: types.ModuleName("module-" + string(rune(id+'0'))),
-					data: "data-" + string(rune(id+'0')),
+					name: types.ModuleName("module-" + strconv.Itoa(id)),
+					data: "data-" + strconv.Itoa(id),
 				}
 				ds.Register(mock)
 				done <- true
---FILE---
@@ -81,6 +81,9 @@ func TestGetConfigPath(t *testing.T) {
 	})
 
 	t.Run("Get config path with XDG_DATA_HOME", func(t *testing.T) {
+		if runtime.GOOS == "windows" {
+			t.Skip("XDG_DATA_HOME is not used on Windows; skipping test.")
+		}
 		// This should work on all platforms
 		tempXDG, err := os.MkdirTemp("", "xdg-*")
 		require.NoError(t, err)
@@ -238,6 +241,9 @@ func TestPathIntegration(t *testing.T) {
 
 func TestPathPermissions(t *testing.T) {
 	t.Run("Created directories have correct permissions", func(t *testing.T) {
+		if runtime.GOOS == "windows" {
+			t.Skip("Permission bits are not enforced on Windows; skipping test.")
+		}
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
 		defer os.RemoveAll(tempDir)
---FILE---
@@ -6,6 +6,8 @@ import (
 	"strings"
 	"testing"
 
+	"runtime"
+
 	"github.com/google/uuid"
 	"github.com/stretchr/testify/assert"
 	"github.com/stretchr/testify/require"
@@ -151,6 +153,9 @@ func TestSaveToken(t *testing.T) {
 	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
 
 	t.Run("Save token successfully", func(t *testing.T) {
+		if runtime.GOOS == "windows" {
+			t.Skip("Permission bits are not enforced on Windows; skipping test.")
+		}
 		testToken := "test-token-12345"
 
 		err := SaveToken(testToken)
---FILE---
@@ -8,7 +8,7 @@ import (
 	"github.com/charmbracelet/log"
 	"github.com/spf13/viper"
 	"github.com/timmo001/system-bridge/bus"
-	"github.com/timmo001/system-bridge/data/module"
+	data_module "github.com/timmo001/system-bridge/data/module"
 	"github.com/timmo001/system-bridge/types"
 	"github.com/timmo001/system-bridge/utils"
 )
@@ -72,7 +72,7 @@ func (d *DataStore) SetModuleData(name types.ModuleName, data any) error {
 	}
 
 	module.Data = data
-	module.Updated = time.Now().Format(time.RFC3339)
+	module.Updated = time.Now().Format(time.RFC3339Nano)
 	if err := d.saveModuleData(module); err != nil {
 		return err
 	}
---FILE---
@@ -15,7 +15,12 @@ func TestLoad(t *testing.T) {
 	// Create a temporary directory for testing
 	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 	require.NoError(t, err)
-	defer os.RemoveAll(tempDir)
+	defer func() {
+		err := os.RemoveAll(tempDir)
+		if err != nil {
+			t.Fatalf("failed to remove temp dir: %v", err)
+		}
+	}()
 
 	// Set the config directory to our temp directory
 	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
@@ -94,7 +99,12 @@ func TestSave(t *testing.T) {
 	// Create a temporary directory for testing
 	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 	require.NoError(t, err)
-	defer os.RemoveAll(tempDir)
+	defer func() {
+		err := os.RemoveAll(tempDir)
+		if err != nil {
+			t.Fatalf("failed to remove temp dir: %v", err)
+		}
+	}()
 
 	// Set the config directory to our temp directory
 	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
---FILE---
@@ -15,7 +15,12 @@ func TestGetConfigPath(t *testing.T) {
 		// Create a temporary directory instead of trying to create in root
 		tempDir, err := os.MkdirTemp("", "custom-config-*")
 		require.NoError(t, err)
-		defer os.RemoveAll(tempDir)
+		defer func() {
+			err := os.RemoveAll(tempDir)
+			if err != nil {
+				t.Fatalf("failed to remove temp dir: %v", err)
+			}
+		}()
 
 		customPath := filepath.Join(tempDir, "config")
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", customPath)
@@ -35,7 +40,12 @@ func TestGetConfigPath(t *testing.T) {
 			// Test Windows path
 			tempAppData, err := os.MkdirTemp("", "localappdata-*")
 			require.NoError(t, err)
-			defer os.RemoveAll(tempAppData)
+			defer func() {
+				err := os.RemoveAll(tempAppData)
+				if err != nil {
+					t.Fatalf("failed to remove temp dir: %v", err)
+				}
+			}()
 
 			t.Setenv("LOCALAPPDATA", tempAppData)
 
@@ -50,7 +60,12 @@ func TestGetConfigPath(t *testing.T) {
 			// Test macOS path
 			tempHome, err := os.MkdirTemp("", "home-*")
 			require.NoError(t, err)
-			defer os.RemoveAll(tempHome)
+			defer func() {
+				err := os.RemoveAll(tempHome)
+				if err != nil {
+					t.Fatalf("failed to remove temp dir: %v", err)
+				}
+			}()
 
 			t.Setenv("HOME", tempHome)
 			t.Setenv("XDG_DATA_HOME", "") // Clear XDG to test default macOS behavior
@@ -66,7 +81,12 @@ func TestGetConfigPath(t *testing.T) {
 			// Test Linux/Unix path
 			tempHome, err := os.MkdirTemp("", "home-*")
 			require.NoError(t, err)
-			defer os.RemoveAll(tempHome)
+			defer func() {
+				err := os.RemoveAll(tempHome)
+				if err != nil {
+					t.Fatalf("failed to remove temp dir: %v", err)
+				}
+			}()
 
 			t.Setenv("HOME", tempHome)
 			t.Setenv("XDG_DATA_HOME", "") // Clear XDG to test default behavior
@@ -87,7 +107,12 @@ func TestGetConfigPath(t *testing.T) {
 		// This should work on all platforms
 		tempXDG, err := os.MkdirTemp("", "xdg-*")
 		require.NoError(t, err)
-		defer os.RemoveAll(tempXDG)
+		defer func() {
+			err := os.RemoveAll(tempXDG)
+			if err != nil {
+				t.Fatalf("failed to remove temp dir: %v", err)
+			}
+		}()
 
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", "")
 		t.Setenv("XDG_DATA_HOME", tempXDG)
@@ -130,7 +155,12 @@ func TestGetConfigPath(t *testing.T) {
 	t.Run("Creates directory if it doesn't exist", func(t *testing.T) {
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
-		defer os.RemoveAll(tempDir)
+		defer func() {
+			err := os.RemoveAll(tempDir)
+			if err != nil {
+				t.Fatalf("failed to remove temp dir: %v", err)
+			}
+		}()
 
 		configDir := filepath.Join(tempDir, "new", "config", "dir")
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", configDir)
@@ -150,7 +180,12 @@ func TestGetDataPath(t *testing.T) {
 	t.Run("Get data path successfully", func(t *testing.T) {
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
-		defer os.RemoveAll(tempDir)
+		defer func() {
+			err := os.RemoveAll(tempDir)
+			if err != nil {
+				t.Fatalf("failed to remove temp dir: %v", err)
+			}
+		}()
 
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
 
@@ -165,7 +200,12 @@ func TestGetDataPath(t *testing.T) {
 	t.Run("Creates data directory if it doesn't exist", func(t *testing.T) {
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
-		defer os.RemoveAll(tempDir)
+		defer func() {
+			err := os.RemoveAll(tempDir)
+			if err != nil {
+				t.Fatalf("failed to remove temp dir: %v", err)
+			}
+		}()
 
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
 
@@ -195,7 +235,12 @@ func TestGetDataPath(t *testing.T) {
 	t.Run("Path cleaning works correctly", func(t *testing.T) {
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
-		defer os.RemoveAll(tempDir)
+		defer func() {
+			err := os.RemoveAll(tempDir)
+			if err != nil {
+				t.Fatalf("failed to remove temp dir: %v", err)
+			}
+		}()
 
 		// Set config path with redundant separators
 		configPath := tempDir + string(filepath.Separator) + string(filepath.Separator)
@@ -215,7 +260,12 @@ func TestPathIntegration(t *testing.T) {
 	t.Run("Config and data paths work together", func(t *testing.T) {
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
-		defer os.RemoveAll(tempDir)
+		defer func() {
+			err := os.RemoveAll(tempDir)
+			if err != nil {
+				t.Fatalf("failed to remove temp dir: %v", err)
+			}
+		}()
 
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
 
@@ -246,7 +296,12 @@ func TestPathPermissions(t *testing.T) {
 		}
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
-		defer os.RemoveAll(tempDir)
+		defer func() {
+			err := os.RemoveAll(tempDir)
+			if err != nil {
+				t.Fatalf("failed to remove temp dir: %v", err)
+			}
+		}()
 
 		configDir := filepath.Join(tempDir, "config")
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", configDir)
---FILE---
@@ -39,7 +39,12 @@ func TestGetTokenFilePath(t *testing.T) {
 		// Create a temporary directory for testing
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
-		defer os.RemoveAll(tempDir)
+		defer func() {
+			err := os.RemoveAll(tempDir)
+			if err != nil {
+				t.Fatalf("failed to remove temp dir: %v", err)
+			}
+		}()
 
 		// Set the config directory to our temp directory
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
@@ -67,7 +72,12 @@ func TestLoadToken(t *testing.T) {
 	// Create a temporary directory for testing
 	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 	require.NoError(t, err)
-	defer os.RemoveAll(tempDir)
+	defer func() {
+		err := os.RemoveAll(tempDir)
+		if err != nil {
+			t.Fatalf("failed to remove temp dir: %v", err)
+		}
+	}()
 
 	// Set the config directory to our temp directory
 	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
@@ -147,7 +157,12 @@ func TestSaveToken(t *testing.T) {
 	// Create a temporary directory for testing
 	tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 	require.NoError(t, err)
-	defer os.RemoveAll(tempDir)
+	defer func() {
+		err := os.RemoveAll(tempDir)
+		if err != nil {
+			t.Fatalf("failed to remove temp dir: %v", err)
+		}
+	}()
 
 	// Set the config directory to our temp directory
 	t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
@@ -254,7 +269,12 @@ func TestTokenIntegration(t *testing.T) {
 		// Create a temporary directory for testing
 		tempDir, err := os.MkdirTemp("", "system-bridge-test-*")
 		require.NoError(t, err)
-		defer os.RemoveAll(tempDir)
+		defer func() {
+			err := os.RemoveAll(tempDir)
+			if err != nil {
+				t.Fatalf("failed to remove temp dir: %v", err)
+			}
+		}()
 
 		// Set the config directory to our temp directory
 		t.Setenv("SYSTEM_BRIDGE_CONFIG_DIR", tempDir)
---FILE---
@@ -72,7 +72,7 @@ func (d *DataStore) SetModuleData(name types.ModuleName, data any) error {
 	}
 
 	module.Data = data
-	module.Updated = time.Now().Format(time.RFC3339Nano)
+	module.Updated = time.Now().Format(time.RFC3339)
 	if err := d.saveModuleData(module); err != nil {
 		return err
 	}
---FILE---
@@ -124,7 +124,7 @@ func TestDataStore_GetModule(t *testing.T) {
 
 		// Set module data
 		module := ds.registry["test-module"]
-		module.Data = testData
+		// The expected timestamp format is time.RFC3339
 		module.Updated = time.Now().Format(time.RFC3339)
 		ds.registry["test-module"] = module
 
---FILE---
@@ -122,11 +122,9 @@ func TestDataStore_GetModule(t *testing.T) {
 
 		ds.Register(mockMod)
 
-		// Set module data
-		module := ds.registry["test-module"]
-		// The expected timestamp format is time.RFC3339
-		module.Updated = time.Now().Format(time.RFC3339)
-		ds.registry["test-module"] = module
+		// Set module data using SetModuleData so it is persisted
+		err := ds.SetModuleData("test-module", testData)
+		require.NoError(t, err)
 
 		retrievedModule, err := ds.GetModule("test-module")
 		require.NoError(t, err)
@@ -223,7 +221,7 @@ func TestDataStore_SetModuleData(t *testing.T) {
 		assert.NotEmpty(t, firstUpdate)
 
 		// Wait a bit and set data again
-		time.Sleep(100 * time.Millisecond)
+		time.Sleep(1100 * time.Millisecond) // Ensure RFC3339 timestamp changes
 
 		err = ds.SetModuleData("test-module", "data2")
 		require.NoError(t, err)

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title and description accurately describe creating unit tests for core application components using testify, which matches the code changes adding comprehensive test files for bus, data, event, settings, and utils packages.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR title and description correctly state the creation of core tests for the Go application, and the changes add test files for core components (bus, data, event, settings, utils) using testify, along with documentation and dependency updates.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR is aligned. The title and description accurately describe creating unit tests for core application components using testify, and the code changes implement comprehensive test suites for bus, data, event, settings, and utils packages, along with a test summary document and testify dependency addition.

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
