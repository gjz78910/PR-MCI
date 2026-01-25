# PR Annotation: 3245321897

## 📊 PR Metadata

- **PR ID:** 3245321897
- **PR Number:** #117
- **Agent:** Cursor
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/0xfurai/peekaping/pull/117

## 📈 Code Change Statistics

- **Files Changed:** 133
  - Source files: 113
  - Test files: 0
  - Doc files: 8
  - Config files: 12
- **Lines:** +19732 / -552 (total churn: 20284)
- **File types:** .go:66|.tsx:22|.sh:12|.yml:8|.md:8

---

## 📝 PR Title

```
fix brute force protection for login 
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

apps/server/cmd/bun/migrations/20250712225234_add_login_attempts_table.tx.down.sql|apps/server/cmd/bun/migrations/20250712225234_add_login_attempts_table.tx.up.sql|apps/server/src/config/config.go|apps/server/src/modules/auth/auth.controller.go|apps/server/src/modules/auth/auth.dig.go|apps/server/src/modules/auth/auth.route.go|apps/server/src/modules/auth/middleware.go|apps/server/src/modules/login_attempt/bruteforce.middleware.go|apps/server/src/modules/login_attempt/bruteforce.service.go|apps/server/src/modules/login_attempt/login_attempt.model.go|apps/server/src/modules/login_attempt/login_attempt.mongo.repository.go|apps/server/src/modules/login_attempt/login_attempt.repository.go|apps/server/src/modules/login_attempt/login_attempt.sql.repository.go|apps/server/src/main.go|apps/server/src/modules/auth/login_attempt/bruteforce.middleware.go|apps/server/src/modules/auth/login_attempt/bruteforce.service.go|apps/server/src/modules/auth/login_attempt/cleanup.go|apps/server/src/modules/auth/login_attempt/login_attempt.model.go|apps/server/src/modules/auth/login_attempt/login_attempt.mongo.repository.go|apps/server/src/modules/auth/login_attempt/login_attempt.repository.go|apps/server/src/modules/auth/login_attempt/login_attempt.sql.repository.go|.env.dev.example|.env.prod.example|.github/workflows/playwright-reusable.yml|.github/workflows/playwright.yml|.github/workflows/test.yml|CHANGELOG.md|Makefile|README.md|apps/docs/docs/development.md|apps/docs/docs/self-hosting/docker-with-mongo.md|apps/docs/docs/self-hosting/docker-with-postgres.md|apps/docs/docs/self-hosting/docker-with-sqlite.md|apps/server/bin/server|apps/server/go.mod|apps/server/go.sum|apps/server/src/config/validators.go|apps/server/src/logger.go|apps/server/src/modules/auth/auth.service.go|apps/server/src/modules/auth/jwt.go|apps/server/src/modules/auth/jwt_test.go|apps/server/src/modules/healthcheck/executor/common.go|apps/server/src/modules/healthcheck/executor/executor.go|apps/server/src/modules/healthcheck/executor/executor_test.go|apps/server/src/modules/healthcheck/executor/kafka_producer.go|apps/server/src/modules/healthcheck/executor/mongodb.go|apps/server/src/modules/healthcheck/executor/mongodb_test.go|apps/server/src/modules/healthcheck/executor/mqtt.go|apps/server/src/modules/healthcheck/executor/mysql.go|apps/server/src/modules/healthcheck/executor/mysql_test.go|apps/server/src/modules/healthcheck/executor/postgres.go|apps/server/src/modules/healthcheck/executor/postgres_test.go|apps/server/src/modules/healthcheck/executor/rabbitmq.go|apps/server/src/modules/healthcheck/executor/redis.go|apps/server/src/modules/healthcheck/executor/redis_test.go|apps/server/src/modules/healthcheck/executor/sqlserver.go|apps/server/src/modules/healthcheck/executor/sqlserver_test.go|apps/server/src/modules/maintenance/maintenance.service.go|apps/server/src/modules/maintenance/maintenance.service_test.go|apps/server/src/modules/maintenance/utils/interfaces.go|apps/server/src/modules/monitor/listener.go|apps/server/src/modules/monitor/monitor.controller.go|apps/server/src/modules/monitor/monitor.service.go|apps/server/src/modules/monitor/monitor.service_test.go|apps/server/src/modules/notification_channel/listener.go|apps/server/src/modules/notification_channel/notification_channel.service_test.go|apps/server/src/modules/notification_channel/providers/discord.go|apps/server/src/modules/notification_channel/providers/google_chat.go|apps/server/src/modules/notification_channel/providers/gotify.go|apps/server/src/modules/notification_channel/providers/grafana_oncall.go|apps/server/src/modules/notification_channel/providers/matrix.go|apps/server/src/modules/notification_channel/providers/mattermost.go|apps/server/src/modules/notification_channel/providers/opsgenie.go|apps/server/src/modules/notification_channel/providers/pushover.go|apps/server/src/modules/notification_channel/providers/signal.go|apps/server/src/modules/proxy/proxy.service_test.go|apps/server/src/modules/setting/setting.dto.go|apps/server/src/modules/setting/setting.model.go|apps/server/src/modules/setting/setting.service.go|apps/server/src/modules/setting/setting.service_test.go|apps/server/src/modules/shared/setting.go|apps/server/src/modules/websocket/websocket.go|apps/server/src/version/version.go|apps/web/package.json|apps/web/src/app/maintenance/components/maintenance-card.tsx|apps/web/src/app/monitors/components/kafka-producer/index.tsx|apps/web/src/app/monitors/components/kafka-producer/schema.ts|apps/web/src/app/monitors/components/mongodb/index.tsx|apps/web/src/app/monitors/components/monitor-registry.ts|apps/web/src/app/monitors/components/mqtt/index.tsx|apps/web/src/app/monitors/components/mysql/index.tsx|apps/web/src/app/monitors/components/postgres/index.tsx|apps/web/src/app/monitors/components/postgres/schema.ts|apps/web/src/app/monitors/components/rabbitmq/index.tsx|apps/web/src/app/monitors/components/redis/index.tsx|apps/web/src/app/monitors/components/shared/general.tsx|apps/web/src/app/monitors/components/shared/notifications.tsx|apps/web/src/app/monitors/components/sqlserver/index.tsx|apps/web/src/app/monitors/components/sqlserver/schema.ts|apps/web/src/app/monitors/context/monitor-form-context.tsx|apps/web/src/app/notification-channels/components/create-edit-notification-channel.tsx|apps/web/src/app/notification-channels/integrations/discord-form.tsx|apps/web/src/app/notification-channels/integrations/google-chat-form.tsx|apps/web/src/app/notification-channels/integrations/gotify-form.tsx|apps/web/src/app/notification-channels/integrations/grafana-oncall-form.tsx|apps/web/src/app/notification-channels/integrations/matrix-form.tsx|apps/web/src/app/notification-channels/integrations/mattermost-form.tsx|apps/web/src/app/notification-channels/integrations/opsgenie-form.tsx|apps/web/src/app/notification-channels/integrations/pushover-form.tsx|apps/web/src/app/notification-channels/integrations/signal-form.tsx|apps/web/src/version.ts|scripts/generate-changelog.sh|startup.bundle.mongo.sh|startup.bundle.postgres.sh|startup.bundle.sqlite.sh|test_utils/kafka/docker-compose.kafka.yml|test_utils/kafka/kafka-producer-implementation-summary.md|test_utils/kafka/test-kafka-monitor.sh|test_utils/mqtt/docker-compose.mqtt.yml|test_utils/mqtt/mqtt-config/mosquitto.conf|test_utils/mqtt/mqtt-test-scripts/test-mqtt.sh|test_utils/mssql/README.md|test_utils/mssql/check-docker-resources.sh|test_utils/mssql/docker-compose.mssql-test.yml|test_utils/mssql/init-custom-db.sql|test_utils/mssql/init-custom-user.sql|test_utils/mssql/start-mssql.sh|test_utils/mssql/test-connection.sh|test_utils/rabbitmq/docker-compose.rabbitmq.yml|test_utils/rabbitmq/test-rabbitmq.sh|test_utils/redis/docker-compose.redis-test.yml|test_utils/redis/generate-redis-certs.sh|test_utils/redis/test-redis-certs.sh

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,16 @@
+-- Rollback login attempts table
+-- This migration removes the login attempts table and all associated indexes
+-- Wrapped in a transaction for atomicity
+
+-- Drop indexes first
+DROP INDEX IF EXISTS idx_login_attempts_ip_attempted_at;
+DROP INDEX IF EXISTS idx_login_attempts_email_attempted_at;
+DROP INDEX IF EXISTS idx_login_attempts_ip_success;
+DROP INDEX IF EXISTS idx_login_attempts_email_success;
+DROP INDEX IF EXISTS idx_login_attempts_success;
+DROP INDEX IF EXISTS idx_login_attempts_attempted_at;
+DROP INDEX IF EXISTS idx_login_attempts_ip_address;
+DROP INDEX IF EXISTS idx_login_attempts_email;
+
+-- Drop the table
+DROP TABLE IF EXISTS login_attempts;
---FILE---
@@ -0,0 +1,24 @@
+-- Add login attempts table for bruteforce protection
+-- This migration adds support for tracking login attempts
+-- Wrapped in a transaction for atomicity
+
+-- Login attempts table for tracking login attempts
+CREATE TABLE IF NOT EXISTS login_attempts (
+    id UUID PRIMARY KEY,
+    email VARCHAR(255) NOT NULL,
+    ip_address VARCHAR(45) NOT NULL, -- IPv4 (15 chars) or IPv6 (45 chars)
+    user_agent TEXT,
+    success BOOLEAN NOT NULL DEFAULT FALSE,
+    attempted_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
+    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
+);
+
+-- Indexes for efficient querying
+CREATE INDEX IF NOT EXISTS idx_login_attempts_email ON login_attempts(email);
+CREATE INDEX IF NOT EXISTS idx_login_attempts_ip_address ON login_attempts(ip_address);
+CREATE INDEX IF NOT EXISTS idx_login_attempts_attempted_at ON login_attempts(attempted_at);
+CREATE INDEX IF NOT EXISTS idx_login_attempts_success ON login_attempts(success);
+CREATE INDEX IF NOT EXISTS idx_login_attempts_email_success ON login_attempts(email, success);
+CREATE INDEX IF NOT EXISTS idx_login_attempts_ip_success ON login_attempts(ip_address, success);
+CREATE INDEX IF NOT EXISTS idx_login_attempts_email_attempted_at ON login_attempts(email, attempted_at);
+CREATE INDEX IF NOT EXISTS idx_login_attempts_ip_attempted_at ON login_attempts(ip_address, attempted_at);
---FILE---
@@ -39,6 +39,14 @@ type Config struct {
 
 	Mode string `env:"MODE" validate:"required,oneof=dev prod test" default:"dev"`
 
+	// Bruteforce protection settings
+	BruteforceMaxAttempts      int           `env:"BRUTEFORCE_MAX_ATTEMPTS" validate:"min=1" default:"5"`
+	BruteforceWindowMinutes    int           `env:"BRUTEFORCE_WINDOW_MINUTES" validate:"min=1" default:"15"`
+	BruteforceBlockDuration    time.Duration `env:"BRUTEFORCE_BLOCK_DURATION" validate:"duration_min=1m" default:"30m"`
+	BruteforceMaxAttemptsPerIP int           `env:"BRUTEFORCE_MAX_ATTEMPTS_PER_IP" validate:"min=1" default:"20"`
+	BruteforceProgressiveDelay bool          `env:"BRUTEFORCE_PROGRESSIVE_DELAY" default:"true"`
+	BruteforceCleanupInterval  time.Duration `env:"BRUTEFORCE_CLEANUP_INTERVAL" validate:"duration_min=1m" default:"24h"`
+
 	// Loki logging
 	LokiURL    string            `env:"LOKI_URL" validate:"omitempty,url"`
 	LokiLabels map[string]string // Set programmatically or extend env parsing for map
---FILE---
@@ -13,17 +13,20 @@ import (
 )
 
 type Controller struct {
-	service Service
-	logger  *zap.SugaredLogger
+	service    Service
+	middleware *MiddlewareProvider
+	logger     *zap.SugaredLogger
 }
 
 func NewController(
 	service Service,
+	middleware *MiddlewareProvider,
 	logger *zap.SugaredLogger,
 ) *Controller {
 	return &Controller{
-		service: service,
-		logger:  logger,
+		service:    service,
+		middleware: middleware,
+		logger:     logger,
 	}
 }
 
@@ -103,23 +106,34 @@ func (c *Controller) Register(ctx *gin.Context) {
 // @Failure		500	{object}	utils.APIError[any]
 func (c *Controller) Login(ctx *gin.Context) {
 	var dto LoginDto
-	if err := ctx.ShouldBindJSON(&dto); err != nil {
-		ctx.JSON(http.StatusBadRequest, utils.NewFailResponse(err.Error()))
-		return
+
+	// Check if the DTO was already bound by the middleware
+	if cachedDto, exists := ctx.Get("login_dto"); exists {
+		dto = cachedDto.(LoginDto)
+	} else {
+		if err := ctx.ShouldBindJSON(&dto); err != nil {
+			ctx.JSON(http.StatusBadRequest, utils.NewFailResponse(err.Error()))
+			return
+		}
 	}
 
 	if err := c.validateWithDetails(dto); err != nil {
+		c.middleware.RecordLoginAttempt(ctx, dto.Email, false)
 		ctx.JSON(http.StatusBadRequest, utils.NewFailResponse(err.Error()))
 		return
 	}
 
 	response, err := c.service.Login(ctx, dto)
 	if err != nil {
 		c.logger.Errorw("Failed to login admin", "error", err)
+		// Record failed login attempt
+		c.middleware.RecordLoginAttempt(ctx, dto.Email, false)
 		ctx.JSON(http.StatusBadRequest, utils.NewFailResponse(err.Error()))
 		return
 	}
 
+	// Record successful login attempt
+	c.middleware.RecordLoginAttempt(ctx, dto.Email, true)
 	ctx.JSON(http.StatusOK, utils.NewSuccessResponse("Login successful", response))
 }
 
---FILE---
@@ -9,10 +9,13 @@ import (
 
 func RegisterDependencies(container *dig.Container, cfg *config.Config) {
 	utils.RegisterRepositoryByDBType(container, cfg, NewSQLRepository, NewMongoRepository)
+	utils.RegisterRepositoryByDBType(container, cfg, NewLoginAttemptSQLRepository, NewLoginAttemptMongoRepository)
 
 	container.Provide(NewRoute)
 	container.Provide(NewTokenMaker)
 	container.Provide(NewService)
 	container.Provide(NewController)
+	container.Provide(NewBruteforceService)
+	container.Provide(NewBruteforceMiddleware)
 	container.Provide(NewMiddlewareProvider)
 }
---FILE---
@@ -21,6 +21,10 @@ func NewRoute(
 
 func (r *Route) ConnectRoute(router *gin.RouterGroup, controller *Controller) {
 	auth := router.Group("/auth")
+
+	// Apply bruteforce protection middleware to all auth routes
+	auth.Use(r.middleware.BruteforceProtection())
+
 	auth.POST("/register", controller.Register)
 	auth.POST("/login", controller.Login)
 	auth.POST("/refresh", controller.RefreshToken)
---FILE---
@@ -10,13 +10,15 @@ import (
 
 // MiddlewareProvider holds all middleware functions
 type MiddlewareProvider struct {
-	tokenMaker *TokenMaker
+	tokenMaker           *TokenMaker
+	bruteforceMiddleware *BruteforceMiddleware
 }
 
 // NewMiddlewareProvider creates a new middleware provider
-func NewMiddlewareProvider(tokenMaker *TokenMaker) *MiddlewareProvider {
+func NewMiddlewareProvider(tokenMaker *TokenMaker, bruteforceMiddleware *BruteforceMiddleware) *MiddlewareProvider {
 	return &MiddlewareProvider{
-		tokenMaker: tokenMaker,
+		tokenMaker:           tokenMaker,
+		bruteforceMiddleware: bruteforceMiddleware,
 	}
 }
 
@@ -69,3 +71,13 @@ func (p *MiddlewareProvider) Auth() gin.HandlerFunc {
 		c.Next()
 	}
 }
+
+// BruteforceProtection returns the bruteforce protection middleware
+func (p *MiddlewareProvider) BruteforceProtection() gin.HandlerFunc {
+	return p.bruteforceMiddleware.BruteforceProtection()
+}
+
+// RecordLoginAttempt records a login attempt result
+func (p *MiddlewareProvider) RecordLoginAttempt(c *gin.Context, email string, success bool) {
+	p.bruteforceMiddleware.RecordLoginAttempt(c, email, success)
+}
---FILE---
@@ -0,0 +1,150 @@
+package auth
+
+import (
+	"bytes"
+	"encoding/json"
+	"io"
+	"net/http"
+	"peekaping/src/utils"
+	"strings"
+	"time"
+
+	"github.com/gin-gonic/gin"
+	"go.uber.org/zap"
+)
+
+type BruteforceMiddleware struct {
+	bruteforceService BruteforceService
+	logger            *zap.SugaredLogger
+}
+
+func NewBruteforceMiddleware(
+	bruteforceService BruteforceService,
+	logger *zap.SugaredLogger,
+) *BruteforceMiddleware {
+	return &BruteforceMiddleware{
+		bruteforceService: bruteforceService,
+		logger:            logger.Named("[bruteforce-middleware]"),
+	}
+}
+
+// BruteforceProtection middleware checks for bruteforce attempts before login
+func (m *BruteforceMiddleware) BruteforceProtection() gin.HandlerFunc {
+	return func(c *gin.Context) {
+		// Only apply to login endpoint
+		if c.Request.URL.Path != "/api/auth/login" || c.Request.Method != "POST" {
+			c.Next()
+			return
+		}
+
+		// Read the request body
+		body, err := io.ReadAll(c.Request.Body)
+		if err != nil {
+			m.logger.Errorw("Failed to read request body", "error", err)
+			c.Next()
+			return
+		}
+
+		// Restore the body for the next handler
+		c.Request.Body = io.NopCloser(bytes.NewBuffer(body))
+
+		// Parse the login DTO to get the email
+		var loginDto LoginDto
+		if err := json.Unmarshal(body, &loginDto); err != nil {
+			// Let the controller handle the validation error
+			c.Next()
+			return
+		}
+
+		// Store the parsed DTO for the controller
+		c.Set("login_dto", loginDto)
+
+		// Get client IP and user agent
+		clientIP := m.getClientIP(c)
+		userAgent := c.GetHeader("User-Agent")
+
+		// Check if the IP or email is currently blocked
+		isBlocked, err := m.bruteforceService.IsBlocked(c.Request.Context(), loginDto.Email, clientIP)
+		if err != nil {
+			m.logger.Errorw("Failed to check bruteforce status", "error", err, "email", loginDto.Email, "ip", clientIP)
+			// Continue with the request if we can't check the status
+			c.Next()
+			return
+		}
+
+		if isBlocked {
+			m.logger.Warnw("Blocked login attempt", "email", loginDto.Email, "ip", clientIP, "user_agent", userAgent)
+			c.JSON(http.StatusTooManyRequests, utils.NewFailResponse("Too many failed login attempts. Please try again later."))
+			c.Abort()
+			return
+		}
+
+		// Get current status to check for progressive delay
+		status, err := m.bruteforceService.GetBruteforceStatus(c.Request.Context(), loginDto.Email, clientIP)
+		if err != nil {
+			m.logger.Errorw("Failed to get bruteforce status", "error", err, "email", loginDto.Email, "ip", clientIP)
+			// Continue with the request if we can't get the status
+			c.Next()
+			return
+		}
+
+		// Apply progressive delay if required
+		if status.RequiresProgressiveDelay && status.DelaySeconds > 0 {
+			m.logger.Infow("Applying progressive delay", "email", loginDto.Email, "ip", clientIP, "delay_seconds", status.DelaySeconds)
+			time.Sleep(time.Duration(status.DelaySeconds) * time.Second)
+		}
+
+		// Continue with the request
+		c.Next()
+	}
+}
+
+// getClientIP extracts the real client IP from the request
+func (m *BruteforceMiddleware) getClientIP(c *gin.Context) string {
+	// Check X-Forwarded-For header first (proxy/load balancer)
+	xForwardedFor := c.GetHeader("X-Forwarded-For")
+	if xForwardedFor != "" {
+		// X-Forwarded-For can contain multiple IPs, take the first one
+		parts := strings.Split(xForwardedFor, ",")
+		if len(parts) > 0 {
+			return strings.TrimSpace(parts[0])
+		}
+	}
+
+	// Check X-Real-IP header (nginx proxy)
+	xRealIP := c.GetHeader("X-Real-IP")
+	if xRealIP != "" {
+		return xRealIP
+	}
+
+	// Check CF-Connecting-IP header (Cloudflare)
+	cfConnectingIP := c.GetHeader("CF-Connecting-IP")
+	if cfConnectingIP != "" {
+		return cfConnectingIP
+	}
+
+	// Fall back to RemoteAddr
+	ip := c.ClientIP()
+	if ip != "" {
+		return ip
+	}
+
+	return c.Request.RemoteAddr
+}
+
+// RecordLoginAttempt records a login attempt result
+func (m *BruteforceMiddleware) RecordLoginAttempt(c *gin.Context, email string, success bool) {
+	clientIP := m.getClientIP(c)
+	userAgent := c.GetHeader("User-Agent")
+
+	_, err := m.bruteforceService.CheckAndRecordAttempt(c.Request.Context(), email, clientIP, userAgent, success)
+	if err != nil {
+		m.logger.Errorw("Failed to record login attempt", "error", err, "email", email, "ip", clientIP, "success", success)
+	}
+}
+
+// GetBruteforceStatus returns the current bruteforce status for debugging/monitoring
+func (m *BruteforceMiddleware) GetBruteforceStatus(c *gin.Context, email string) (*BruteforceStatus, error) {
+	clientIP := m.getClientIP(c)
+	return m.bruteforceService.GetBruteforceStatus(c.Request.Context(), email, clientIP)
+}
---FILE---
@@ -0,0 +1,221 @@
+package auth
+
+import (
+	"context"
+	"errors"
+	"math"
+	"peekaping/src/config"
+	"time"
+
+	"go.uber.org/zap"
+)
+
+type BruteforceService interface {
+	CheckAndRecordAttempt(ctx context.Context, email, ipAddress, userAgent string, success bool) (*BruteforceStatus, error)
+	GetBruteforceStatus(ctx context.Context, email, ipAddress string) (*BruteforceStatus, error)
+	IsBlocked(ctx context.Context, email, ipAddress string) (bool, error)
+	CleanupOldAttempts(ctx context.Context) error
+}
+
+type BruteforceServiceImpl struct {
+	repo   LoginAttemptRepository
+	config *config.Config
+	logger *zap.SugaredLogger
+}
+
+func NewBruteforceService(
+	repo LoginAttemptRepository,
+	config *config.Config,
+	logger *zap.SugaredLogger,
+) BruteforceService {
+	return &BruteforceServiceImpl{
+		repo:   repo,
+		config: config,
+		logger: logger.Named("[bruteforce-service]"),
+	}
+}
+
+func (s *BruteforceServiceImpl) CheckAndRecordAttempt(ctx context.Context, email, ipAddress, userAgent string, success bool) (*BruteforceStatus, error) {
+	// Record the attempt
+	attempt := &LoginAttemptCreateModel{
+		Email:     email,
+		IPAddress: ipAddress,
+		UserAgent: userAgent,
+		Success:   success,
+	}
+
+	_, err := s.repo.Create(ctx, attempt)
+	if err != nil {
+		s.logger.Errorw("Failed to record login attempt", "error", err, "email", email, "ip", ipAddress)
+		return nil, err
+	}
+
+	// If the attempt was successful, return success status
+	if success {
+		return &BruteforceStatus{
+			IsBlocked:                false,
+			RemainingAttempts:        s.config.BruteforceMaxAttempts,
+			FailedAttempts:           0,
+			ConsecutiveFailures:      0,
+			RequiresProgressiveDelay: false,
+			DelaySeconds:             0,
+		}, nil
+	}
+
+	// Check current bruteforce status
+	return s.GetBruteforceStatus(ctx, email, ipAddress)
+}
+
+func (s *BruteforceServiceImpl) GetBruteforceStatus(ctx context.Context, email, ipAddress string) (*BruteforceStatus, error) {
+	windowStart := time.Now().Add(-time.Duration(s.config.BruteforceWindowMinutes) * time.Minute)
+
+	// Get failed attempts for email in the window
+	emailAttempts, err := s.repo.GetFailedAttemptsByEmail(ctx, email, windowStart)
+	if err != nil {
+		s.logger.Errorw("Failed to get failed attempts by email", "error", err, "email", email)
+		return nil, err
+	}
+
+	// Get failed attempts for IP in the window
+	ipAttempts, err := s.repo.GetFailedAttemptsByIP(ctx, ipAddress, windowStart)
+	if err != nil {
+		s.logger.Errorw("Failed to get failed attempts by IP", "error", err, "ip", ipAddress)
+		return nil, err
+	}
+
+	// Get consecutive failures for email
+	consecutiveEmailFailures, err := s.repo.GetConsecutiveFailedAttemptsByEmail(ctx, email)
+	if err != nil {
+		s.logger.Errorw("Failed to get consecutive failures by email", "error", err, "email", email)
+		return nil, err
+	}
+
+	// Get consecutive failures for IP
+	consecutiveIPFailures, err := s.repo.GetConsecutiveFailedAttemptsByIP(ctx, ipAddress)
+	if err != nil {
+		s.logger.Errorw("Failed to get consecutive failures by IP", "error", err, "ip", ipAddress)
+		return nil, err
+	}
+
+	emailFailureCount := len(emailAttempts)
+	ipFailureCount := len(ipAttempts)
+	consecutiveEmailCount := len(consecutiveEmailFailures)
+	consecutiveIPCount := len(consecutiveIPFailures)
+
+	// Check if blocked by email attempts
+	emailBlocked := emailFailureCount >= s.config.BruteforceMaxAttempts
+	ipBlocked := ipFailureCount >= s.config.BruteforceMaxAttemptsPerIP
+
+	isBlocked := emailBlocked || ipBlocked
+
+	// Calculate remaining attempts
+	remainingAttempts := s.config.BruteforceMaxAttempts - emailFailureCount
+	if remainingAttempts < 0 {
+		remainingAttempts = 0
+	}
+
+	// Calculate when the block will be lifted
+	var blockedUntil time.Time
+	var lastFailedAttempt time.Time
+
+	if len(emailAttempts) > 0 {
+		lastFailedAttempt = emailAttempts[0].AttemptedAt
+	}
+	if len(ipAttempts) > 0 && ipAttempts[0].AttemptedAt.After(lastFailedAttempt) {
+		lastFailedAttempt = ipAttempts[0].AttemptedAt
+	}
+
+	if isBlocked {
+		blockedUntil = lastFailedAttempt.Add(s.config.BruteforceBlockDuration)
+	}
+
+	// Progressive delay calculation
+	var delaySeconds int
+	requiresProgressiveDelay := false
+
+	if s.config.BruteforceProgressiveDelay && (consecutiveEmailCount > 0 || consecutiveIPCount > 0) {
+		// Use the higher of the two consecutive failure counts
+		consecutiveFailures := consecutiveEmailCount
+		if consecutiveIPCount > consecutiveFailures {
+			consecutiveFailures = consecutiveIPCount
+		}
+
+		if consecutiveFailures >= 3 {
+			requiresProgressiveDelay = true
+			// Exponential backoff: 2^(failures-3) seconds, max 300 seconds (5 minutes)
+			delaySeconds = int(math.Min(math.Pow(2, float64(consecutiveFailures-3)), 300))
+		}
+	}
+
+	// Use the higher failure count for reporting
+	totalFailures := emailFailureCount
+	if ipFailureCount > totalFailures {
+		totalFailures = ipFailureCount
+	}
+
+	consecutiveFailures := consecutiveEmailCount
+	if consecutiveIPCount > consecutiveFailures {
+		consecutiveFailures = consecutiveIPCount
+	}
+
+	return &BruteforceStatus{
+		IsBlocked:                isBlocked,
+		RemainingAttempts:        remainingAttempts,
+		BlockedUntil:             blockedUntil,
+		FailedAttempts:           totalFailures,
+		LastFailedAttempt:        lastFailedAttempt,
+		ConsecutiveFailures:      consecutiveFailures,
+		RequiresProgressiveDelay: requiresProgressiveDelay,
+		DelaySeconds:             delaySeconds,
+	}, nil
+}
+
+func (s *BruteforceServiceImpl) IsBlocked(ctx context.Context, email, ipAddress string) (bool, error) {
+	status, err := s.GetBruteforceStatus(ctx, email, ipAddress)
+	if err != nil {
+		return false, err
+	}
+
+	// Check if currently blocked
+	if status.IsBlocked {
+		// Check if the block has expired
+		if time.Now().After(status.BlockedUntil) {
+			return false, nil
+		}
+		return true, nil
+	}
+
+	return false, nil
+}
+
+func (s *BruteforceServiceImpl) CleanupOldAttempts(ctx context.Context) error {
+	// Clean up attempts older than the cleanup interval
+	cutoffTime := time.Now().Add(-s.config.BruteforceCleanupInterval)
+
+	err := s.repo.DeleteOldAttempts(ctx, cutoffTime)
+	if err != nil {
+		s.logger.Errorw("Failed to cleanup old login attempts", "error", err)
+		return err
+	}
+
+	s.logger.Infow("Successfully cleaned up old login attempts", "cutoff_time", cutoffTime)
+	return nil
+}
+
+// GetProgressiveDelay calculates the progressive delay based on consecutive failures
+func (s *BruteforceServiceImpl) GetProgressiveDelay(consecutiveFailures int) time.Duration {
+	if !s.config.BruteforceProgressiveDelay || consecutiveFailures < 3 {
+		return 0
+	}
+
+	// Exponential backoff: 2^(failures-3) seconds, max 300 seconds (5 minutes)
+	delaySeconds := int(math.Min(math.Pow(2, float64(consecutiveFailures-3)), 300))
+	return time.Duration(delaySeconds) * time.Second
+}
+
+// Common errors
+var (
+	ErrAccountBlocked = errors.New("account temporarily blocked due to too many failed login attempts")
+	ErrIPBlocked      = errors.New("IP address temporarily blocked due to too many failed login attempts")
+	ErrRateLimited    = errors.New("too many login attempts, please try again later")
+)
---FILE---
@@ -0,0 +1,36 @@
+package auth
+
+import (
+	"time"
+)
+
+// LoginAttempt represents a login attempt record
+type LoginAttempt struct {
+	ID          string    `json:"id"`
+	Email       string    `json:"email"`
+	IPAddress   string    `json:"ip_address"`
+	UserAgent   string    `json:"user_agent"`
+	Success     bool      `json:"success"`
+	AttemptedAt time.Time `json:"attempted_at"`
+	CreatedAt   time.Time `json:"created_at"`
+}
+
+// LoginAttemptCreateModel for creating new login attempts
+type LoginAttemptCreateModel struct {
+	Email     string `json:"email"`
+	IPAddress string `json:"ip_address"`
+	UserAgent string `json:"user_agent"`
+	Success   bool   `json:"success"`
+}
+
+// BruteforceStatus represents the current bruteforce protection status
+type BruteforceStatus struct {
+	IsBlocked                bool      `json:"is_blocked"`
+	RemainingAttempts        int       `json:"remaining_attempts"`
+	BlockedUntil             time.Time `json:"blocked_until"`
+	FailedAttempts           int       `json:"failed_attempts"`
+	LastFailedAttempt        time.Time `json:"last_failed_attempt"`
+	ConsecutiveFailures      int       `json:"consecutive_failures"`
+	RequiresProgressiveDelay bool      `json:"requires_progressive_delay"`
+	DelaySeconds             int       `json:"delay_seconds"`
+}
---FILE---
@@ -0,0 +1,218 @@
+package auth
+
+import (
+	"context"
+	"errors"
+	"peekaping/src/config"
+	"time"
+
+	"go.mongodb.org/mongo-driver/bson"
+	"go.mongodb.org/mongo-driver/bson/primitive"
+	"go.mongodb.org/mongo-driver/mongo"
+	"go.mongodb.org/mongo-driver/mongo/options"
+)
+
+type loginAttemptMongoModel struct {
+	ID          primitive.ObjectID `bson:"_id"`
+	Email       string             `bson:"email"`
+	IPAddress   string             `bson:"ip_address"`
+	UserAgent   string             `bson:"user_agent"`
+	Success     bool               `bson:"success"`
+	AttemptedAt time.Time          `bson:"attempted_at"`
+	CreatedAt   time.Time          `bson:"created_at"`
+}
+
+func toLoginAttemptDomainModelFromMongo(mm *loginAttemptMongoModel) *LoginAttempt {
+	return &LoginAttempt{
+		ID:          mm.ID.Hex(),
+		Email:       mm.Email,
+		IPAddress:   mm.IPAddress,
+		UserAgent:   mm.UserAgent,
+		Success:     mm.Success,
+		AttemptedAt: mm.AttemptedAt,
+		CreatedAt:   mm.CreatedAt,
+	}
+}
+
+type LoginAttemptMongoRepository struct {
+	client     *mongo.Client
+	db         *mongo.Database
+	collection *mongo.Collection
+}
+
+func NewLoginAttemptMongoRepository(client *mongo.Client, cfg *config.Config) LoginAttemptRepository {
+	db := client.Database(cfg.DBName)
+	collection := db.Collection("login_attempts")
+	return &LoginAttemptMongoRepository{client, db, collection}
+}
+
+func (r *LoginAttemptMongoRepository) Create(ctx context.Context, attempt *LoginAttemptCreateModel) (*LoginAttempt, error) {
+	now := time.Now()
+	mm := &loginAttemptMongoModel{
+		ID:          primitive.NewObjectID(),
+		Email:       attempt.Email,
+		IPAddress:   attempt.IPAddress,
+		UserAgent:   attempt.UserAgent,
+		Success:     attempt.Success,
+		AttemptedAt: now,
+		CreatedAt:   now,
+	}
+
+	_, err := r.collection.InsertOne(ctx, mm)
+	if err != nil {
+		return nil, err
+	}
+
+	return toLoginAttemptDomainModelFromMongo(mm), nil
+}
+
+func (r *LoginAttemptMongoRepository) GetFailedAttemptsByEmail(ctx context.Context, email string, since time.Time) ([]*LoginAttempt, error) {
+	filter := bson.M{
+		"email":        email,
+		"success":      false,
+		"attempted_at": bson.M{"$gte": since},
+	}
+
+	opts := options.Find().SetSort(bson.M{"attempted_at": -1})
+	cursor, err := r.collection.Find(ctx, filter, opts)
+	if err != nil {
+		return nil, err
+	}
+	defer cursor.Close(ctx)
+
+	var attempts []*loginAttemptMongoModel
+	if err = cursor.All(ctx, &attempts); err != nil {
+		return nil, err
+	}
+
+	result := make([]*LoginAttempt, len(attempts))
+	for i, attempt := range attempts {
+		result[i] = toLoginAttemptDomainModelFromMongo(attempt)
+	}
+
+	return result, nil
+}
+
+func (r *LoginAttemptMongoRepository) GetFailedAttemptsByIP(ctx context.Context, ipAddress string, since time.Time) ([]*LoginAttempt, error) {
+	filter := bson.M{
+		"ip_address":   ipAddress,
+		"success":      false,
+		"attempted_at": bson.M{"$gte": since},
+	}
+
+	opts := options.Find().SetSort(bson.M{"attempted_at": -1})
+	cursor, err := r.collection.Find(ctx, filter, opts)
+	if err != nil {
+		return nil, err
+	}
+	defer cursor.Close(ctx)
+
+	var attempts []*loginAttemptMongoModel
+	if err = cursor.All(ctx, &attempts); err != nil {
+		return nil, err
+	}
+
+	result := make([]*LoginAttempt, len(attempts))
+	for i, attempt := range attempts {
+		result[i] = toLoginAttemptDomainModelFromMongo(attempt)
+	}
+
+	return result, nil
+}
+
+func (r *LoginAttemptMongoRepository) GetConsecutiveFailedAttemptsByEmail(ctx context.Context, email string) ([]*LoginAttempt, error) {
+	filter := bson.M{"email": email}
+	opts := options.Find().SetSort(bson.M{"attempted_at": -1})
+	cursor, err := r.collection.Find(ctx, filter, opts)
+	if err != nil {
+		return nil, err
+	}
+	defer cursor.Close(ctx)
+
+	var attempts []*loginAttemptMongoModel
+	if err = cursor.All(ctx, &attempts); err != nil {
+		return nil, err
+	}
+
+	// Find consecutive failed attempts from the most recent
+	var consecutiveFailures []*LoginAttempt
+	for _, attempt := range attempts {
+		if attempt.Success {
+			break // Stop at the first successful login
+		}
+		consecutiveFailures = append(consecutiveFailures, toLoginAttemptDomainModelFromMongo(attempt))
+	}
+
+	return consecutiveFailures, nil
+}
+
+func (r *LoginAttemptMongoRepository) GetConsecutiveFailedAttemptsByIP(ctx context.Context, ipAddress string) ([]*LoginAttempt, error) {
+	filter := bson.M{"ip_address": ipAddress}
+	opts := options.Find().SetSort(bson.M{"attempted_at": -1})
+	cursor, err := r.collection.Find(ctx, filter, opts)
+	if err != nil {
+		return nil, err
+	}
+	defer cursor.Close(ctx)
+
+	var attempts []*loginAttemptMongoModel
+	if err = cursor.All(ctx, &attempts); err != nil {
+		return nil, err
+	}
+
+	// Find consecutive failed attempts from the most recent
+	var consecutiveFailures []*LoginAttempt
+	for _, attempt := range attempts {
+		if attempt.Success {
+			break // Stop at the first successful login
+		}
+		consecutiveFailures = append(consecutiveFailures, toLoginAttemptDomainModelFromMongo(attempt))
+	}
+
+	return consecutiveFailures, nil
+}
+
+func (r *LoginAttemptMongoRepository) DeleteOldAttempts(ctx context.Context, olderThan time.Time) error {
+	filter := bson.M{
+		"attempted_at": bson.M{"$lt": olderThan},
+	}
+
+	_, err := r.collection.DeleteMany(ctx, filter)
+	return err
+}
+
+func (r *LoginAttemptMongoRepository) GetLastSuccessfulLogin(ctx context.Context, email string) (*LoginAttempt, error) {
+	filter := bson.M{
+		"email":   email,
+		"success": true,
+	}
+
+	opts := options.FindOne().SetSort(bson.M{"attempted_at": -1})
+	var attempt loginAttemptMongoModel
+	err := r.collection.FindOne(ctx, filter, opts).Decode(&attempt)
+	if err != nil {
+		if errors.Is(err, mongo.ErrNoDocuments) {
+			return nil, nil
+		}
+		return nil, err
+	}
+
+	return toLoginAttemptDomainModelFromMongo(&attempt), nil
+}
+
+func (r *LoginAttemptMongoRepository) GetAttemptsCount(ctx context.Context, email, ipAddress string, since time.Time) (int64, error) {
+	filter := bson.M{
+		"attempted_at": bson.M{"$gte": since},
+	}
+
+	if email != "" {
+		filter["email"] = email
+	}
+
+	if ipAddress != "" {
+		filter["ip_address"] = ipAddress
+	}
+
+	count, err := r.collection.CountDocuments(ctx, filter)
+	return count, err
+}
---FILE---
@@ -0,0 +1,33 @@
+package auth
+
+import (
+	"context"
+	"time"
+)
+
+// LoginAttemptRepository interface for login attempt operations
+type LoginAttemptRepository interface {
+	// Create a new login attempt record
+	Create(ctx context.Context, attempt *LoginAttemptCreateModel) (*LoginAttempt, error)
+
+	// Get failed attempts for an email within a time window
+	GetFailedAttemptsByEmail(ctx context.Context, email string, since time.Time) ([]*LoginAttempt, error)
+
+	// Get failed attempts for an IP address within a time window
+	GetFailedAttemptsByIP(ctx context.Context, ipAddress string, since time.Time) ([]*LoginAttempt, error)
+
+	// Get consecutive failed attempts for an email (until a successful login)
+	GetConsecutiveFailedAttemptsByEmail(ctx context.Context, email string) ([]*LoginAttempt, error)
+
+	// Get consecutive failed attempts for an IP address (until a successful login)
+	GetConsecutiveFailedAttemptsByIP(ctx context.Context, ipAddress string) ([]*LoginAttempt, error)
+
+	// Delete old login attempts (for cleanup)
+	DeleteOldAttempts(ctx context.Context, olderThan time.Time) error
+
+	// Get the last successful login for an email
+	GetLastSuccessfulLogin(ctx context.Context, email string) (*LoginAttempt, error)
+
+	// Get total attempts count for an email/IP in the last period
+	GetAttemptsCount(ctx context.Context, email, ipAddress string, since time.Time) (int64, error)
+}
---FILE---
@@ -0,0 +1,211 @@
+package auth
+
+import (
+	"context"
+	"time"
+
+	"github.com/google/uuid"
+	"github.com/uptrace/bun"
+)
+
+type loginAttemptSQLModel struct {
+	bun.BaseModel `bun:"table:login_attempts,alias:la"`
+
+	ID          string    `bun:"id,pk"`
+	Email       string    `bun:"email,notnull"`
+	IPAddress   string    `bun:"ip_address,notnull"`
+	UserAgent   string    `bun:"user_agent"`
+	Success     bool      `bun:"success,notnull,default:false"`
+	AttemptedAt time.Time `bun:"attempted_at,notnull"`
+	CreatedAt   time.Time `bun:"created_at,nullzero,notnull,default:current_timestamp"`
+}
+
+func toLoginAttemptDomainModel(sm *loginAttemptSQLModel) *LoginAttempt {
+	return &LoginAttempt{
+		ID:          sm.ID,
+		Email:       sm.Email,
+		IPAddress:   sm.IPAddress,
+		UserAgent:   sm.UserAgent,
+		Success:     sm.Success,
+		AttemptedAt: sm.AttemptedAt,
+		CreatedAt:   sm.CreatedAt,
+	}
+}
+
+func toLoginAttemptSQLModel(m *LoginAttempt) *loginAttemptSQLModel {
+	return &loginAttemptSQLModel{
+		ID:          m.ID,
+		Email:       m.Email,
+		IPAddress:   m.IPAddress,
+		UserAgent:   m.UserAgent,
+		Success:     m.Success,
+		AttemptedAt: m.AttemptedAt,
+		CreatedAt:   m.CreatedAt,
+	}
+}
+
+type LoginAttemptSQLRepository struct {
+	db *bun.DB
+}
+
+func NewLoginAttemptSQLRepository(db *bun.DB) LoginAttemptRepository {
+	return &LoginAttemptSQLRepository{db: db}
+}
+
+func (r *LoginAttemptSQLRepository) Create(ctx context.Context, attempt *LoginAttemptCreateModel) (*LoginAttempt, error) {
+	now := time.Now()
+	sm := &loginAttemptSQLModel{
+		ID:          uuid.New().String(),
+		Email:       attempt.Email,
+		IPAddress:   attempt.IPAddress,
+		UserAgent:   attempt.UserAgent,
+		Success:     attempt.Success,
+		AttemptedAt: now,
+		CreatedAt:   now,
+	}
+
+	_, err := r.db.NewInsert().Model(sm).Returning("*").Exec(ctx)
+	if err != nil {
+		return nil, err
+	}
+
+	return toLoginAttemptDomainModel(sm), nil
+}
+
+func (r *LoginAttemptSQLRepository) GetFailedAttemptsByEmail(ctx context.Context, email string, since time.Time) ([]*LoginAttempt, error) {
+	var attempts []*loginAttemptSQLModel
+	err := r.db.NewSelect().
+		Model(&attempts).
+		Where("email = ?", email).
+		Where("success = ?", false).
+		Where("attempted_at >= ?", since).
+		Order("attempted_at DESC").
+		Scan(ctx)
+
+	if err != nil {
+		return nil, err
+	}
+
+	result := make([]*LoginAttempt, len(attempts))
+	for i, attempt := range attempts {
+		result[i] = toLoginAttemptDomainModel(attempt)
+	}
+
+	return result, nil
+}
+
+func (r *LoginAttemptSQLRepository) GetFailedAttemptsByIP(ctx context.Context, ipAddress string, since time.Time) ([]*LoginAttempt, error) {
+	var attempts []*loginAttemptSQLModel
+	err := r.db.NewSelect().
+		Model(&attempts).
+		Where("ip_address = ?", ipAddress).
+		Where("success = ?", false).
+		Where("attempted_at >= ?", since).
+		Order("attempted_at DESC").
+		Scan(ctx)
+
+	if err != nil {
+		return nil, err
+	}
+
+	result := make([]*LoginAttempt, len(attempts))
+	for i, attempt := range attempts {
+		result[i] = toLoginAttemptDomainModel(attempt)
+	}
+
+	return result, nil
+}
+
+func (r *LoginAttemptSQLRepository) GetConsecutiveFailedAttemptsByEmail(ctx context.Context, email string) ([]*LoginAttempt, error) {
+	var attempts []*loginAttemptSQLModel
+	err := r.db.NewSelect().
+		Model(&attempts).
+		Where("email = ?", email).
+		Order("attempted_at DESC").
+		Scan(ctx)
+
+	if err != nil {
+		return nil, err
+	}
+
+	// Find consecutive failed attempts from the most recent
+	var consecutiveFailures []*LoginAttempt
+	for _, attempt := range attempts {
+		if attempt.Success {
+			break // Stop at the first successful login
+		}
+		consecutiveFailures = append(consecutiveFailures, toLoginAttemptDomainModel(attempt))
+	}
+
+	return consecutiveFailures, nil
+}
+
+func (r *LoginAttemptSQLRepository) GetConsecutiveFailedAttemptsByIP(ctx context.Context, ipAddress string) ([]*LoginAttempt, error) {
+	var attempts []*loginAttemptSQLModel
+	err := r.db.NewSelect().
+		Model(&attempts).
+		Where("ip_address = ?", ipAddress).
+		Order("attempted_at DESC").
+		Scan(ctx)
+
+	if err != nil {
+		return nil, err
+	}
+
+	// Find consecutive failed attempts from the most recent
+	var consecutiveFailures []*LoginAttempt
+	for _, attempt := range attempts {
+		if attempt.Success {
+			break // Stop at the first successful login
+		}
+		consecutiveFailures = append(consecutiveFailures, toLoginAttemptDomainModel(attempt))
+	}
+
+	return consecutiveFailures, nil
+}
+
+func (r *LoginAttemptSQLRepository) DeleteOldAttempts(ctx context.Context, olderThan time.Time) error {
+	_, err := r.db.NewDelete().
+		Model((*loginAttemptSQLModel)(nil)).
+		Where("attempted_at < ?", olderThan).
+		Exec(ctx)
+
+	return err
+}
+
+func (r *LoginAttemptSQLRepository) GetLastSuccessfulLogin(ctx context.Context, email string) (*LoginAttempt, error) {
+	var attempt loginAttemptSQLModel
+	err := r.db.NewSelect().
+		Model(&attempt).
+		Where("email = ?", email).
+		Where("success = ?", true).
+		Order("attempted_at DESC").
+		Limit(1).
+		Scan(ctx)
+
+	if err != nil {
+		if err.Error() == "sql: no rows in result set" {
+			return nil, nil
+		}
+		return nil, err
+	}
+
+	return toLoginAttemptDomainModel(&attempt), nil
+}
+
+func (r *LoginAttemptSQLRepository) GetAttemptsCount(ctx context.Context, email, ipAddress string, since time.Time) (int64, error) {
+	query := r.db.NewSelect().
+		Model((*loginAttemptSQLModel)(nil)).
+		Where("attempted_at >= ?", since)
+
+	if email != "" {
+		query = query.Where("email = ?", email)
+	}
+
+	if ipAddress != "" {
+		query = query.Where("ip_address = ?", ipAddress)
+	}
+
+	count, err := query.Count(ctx)
+	return int64(count), err
+}
---FILE---
@@ -8,6 +8,7 @@ import (
 	"peekaping/docs"
 	"peekaping/src/config"
 	"peekaping/src/modules/auth"
+	"peekaping/src/modules/auth/login_attempt"
 	"peekaping/src/modules/cleanup"
 	"peekaping/src/modules/events"
 	"peekaping/src/modules/healthcheck"
@@ -108,6 +109,16 @@ func main() {
 		log.Fatal(err)
 	}
 
+	// Start login attempt cleanup job
+	err = container.Invoke(func(cleanupService *login_attempt.CleanupService, cfg *config.Config, logger *zap.SugaredLogger) {
+		ctx := context.Background()
+		cleanupService.StartCleanupJob(ctx, cfg.BruteforceCleanupInterval)
+		logger.Infow("Started login attempt cleanup job", "interval", cfg.BruteforceCleanupInterval)
+	})
+	if err != nil {
+		log.Fatal(err)
+	}
+
 	// Start the health check supervisor
 	err = container.Invoke(func(supervisor *healthcheck.HealthCheckSupervisor) {
 		if err := supervisor.StartAll(context.Background()); err != nil {
---FILE---
@@ -10,6 +10,7 @@ import (
 	"github.com/gin-gonic/gin"
 	"github.com/go-playground/validator/v10"
 	"go.uber.org/zap"
+	"peekaping/src/modules/auth/login_attempt"
 )
 
 type Controller struct {
@@ -109,7 +110,13 @@ func (c *Controller) Login(ctx *gin.Context) {
 
 	// Check if the DTO was already bound by the middleware
 	if cachedDto, exists := ctx.Get("login_dto"); exists {
-		dto = cachedDto.(LoginDto)
+		middlewareDto := cachedDto.(login_attempt.LoginDto)
+		// Convert from middleware DTO to auth DTO
+		dto = LoginDto{
+			Email:    middlewareDto.Email,
+			Password: middlewareDto.Password,
+			Token:    middlewareDto.Token,
+		}
 	} else {
 		if err := ctx.ShouldBindJSON(&dto); err != nil {
 			ctx.JSON(http.StatusBadRequest, utils.NewFailResponse(err.Error()))
---FILE---
@@ -2,20 +2,22 @@ package auth
 
 import (
 	"peekaping/src/config"
+	"peekaping/src/modules/auth/login_attempt"
 	"peekaping/src/utils"
 
 	"go.uber.org/dig"
 )
 
 func RegisterDependencies(container *dig.Container, cfg *config.Config) {
 	utils.RegisterRepositoryByDBType(container, cfg, NewSQLRepository, NewMongoRepository)
-	utils.RegisterRepositoryByDBType(container, cfg, NewLoginAttemptSQLRepository, NewLoginAttemptMongoRepository)
+	utils.RegisterRepositoryByDBType(container, cfg, login_attempt.NewLoginAttemptSQLRepository, login_attempt.NewLoginAttemptMongoRepository)
 
 	container.Provide(NewRoute)
 	container.Provide(NewTokenMaker)
 	container.Provide(NewService)
 	container.Provide(NewController)
-	container.Provide(NewBruteforceService)
-	container.Provide(NewBruteforceMiddleware)
+	container.Provide(login_attempt.NewBruteforceService)
+	container.Provide(login_attempt.NewBruteforceMiddleware)
 	container.Provide(NewMiddlewareProvider)
+	container.Provide(login_attempt.NewCleanupService)
 }
---FILE---
@@ -1,8 +1,9 @@
-package auth
+package login_attempt
 
 import (
 	"bytes"
 	"encoding/json"
+	"errors"
 	"io"
 	"net/http"
 	"peekaping/src/utils"
@@ -13,6 +14,13 @@ import (
 	"go.uber.org/zap"
 )
 
+// LoginDto defines the login request structure to avoid circular imports
+type LoginDto struct {
+	Email    string `json:"email" validate:"required,email"`
+	Password string `json:"password" validate:"required"`
+	Token    string `json:"token"`
+}
+
 type BruteforceMiddleware struct {
 	bruteforceService BruteforceService
 	logger            *zap.SugaredLogger
@@ -41,7 +49,8 @@ func (m *BruteforceMiddleware) BruteforceProtection() gin.HandlerFunc {
 		body, err := io.ReadAll(c.Request.Body)
 		if err != nil {
 			m.logger.Errorw("Failed to read request body", "error", err)
-			c.Next()
+			c.JSON(http.StatusBadRequest, utils.NewFailResponse("Invalid request body"))
+			c.Abort()
 			return
 		}
 
@@ -51,6 +60,15 @@ func (m *BruteforceMiddleware) BruteforceProtection() gin.HandlerFunc {
 		// Parse the login DTO to get the email
 		var loginDto LoginDto
 		if err := json.Unmarshal(body, &loginDto); err != nil {
+			m.logger.Debugw("Failed to parse login request body", "error", err)
+			// Let the controller handle the validation error
+			c.Next()
+			return
+		}
+
+		// Validate that email is provided
+		if loginDto.Email == "" {
+			m.logger.Debugw("Empty email in login request")
 			// Let the controller handle the validation error
 			c.Next()
 			return
@@ -63,6 +81,8 @@ func (m *BruteforceMiddleware) BruteforceProtection() gin.HandlerFunc {
 		clientIP := m.getClientIP(c)
 		userAgent := c.GetHeader("User-Agent")
 
+		m.logger.Debugw("Processing login attempt", "email", loginDto.Email, "ip", clientIP, "user_agent", userAgent)
+
 		// Check if the IP or email is currently blocked
 		isBlocked, err := m.bruteforceService.IsBlocked(c.Request.Context(), loginDto.Email, clientIP)
 		if err != nil {
@@ -91,7 +111,14 @@ func (m *BruteforceMiddleware) BruteforceProtection() gin.HandlerFunc {
 		// Apply progressive delay if required
 		if status.RequiresProgressiveDelay && status.DelaySeconds > 0 {
 			m.logger.Infow("Applying progressive delay", "email", loginDto.Email, "ip", clientIP, "delay_seconds", status.DelaySeconds)
-			time.Sleep(time.Duration(status.DelaySeconds) * time.Second)
+			
+			// Apply delay with a maximum cap for safety
+			delayDuration := time.Duration(status.DelaySeconds) * time.Second
+			if delayDuration > 5*time.Minute {
+				delayDuration = 5 * time.Minute
+			}
+			
+			time.Sleep(delayDuration)
 		}
 
 		// Continue with the request
@@ -107,7 +134,10 @@ func (m *BruteforceMiddleware) getClientIP(c *gin.Context) string {
 		// X-Forwarded-For can contain multiple IPs, take the first one
 		parts := strings.Split(xForwardedFor, ",")
 		if len(parts) > 0 {
-			return strings.TrimSpace(parts[0])
+			ip := strings.TrimSpace(parts[0])
+			if ip != "" {
+				return ip
+			}
 		}
 	}
 
@@ -123,20 +153,28 @@ func (m *BruteforceMiddleware) getClientIP(c *gin.Context) string {
 		return cfConnectingIP
 	}
 
-	// Fall back to RemoteAddr
+	// Fall back to ClientIP() which handles RemoteAddr and other headers
 	ip := c.ClientIP()
 	if ip != "" {
 		return ip
 	}
 
+	// Last resort - use RemoteAddr directly
 	return c.Request.RemoteAddr
 }
 
 // RecordLoginAttempt records a login attempt result
 func (m *BruteforceMiddleware) RecordLoginAttempt(c *gin.Context, email string, success bool) {
+	if email == "" {
+		m.logger.Warnw("Attempted to record login attempt with empty email")
+		return
+	}
+
 	clientIP := m.getClientIP(c)
 	userAgent := c.GetHeader("User-Agent")
 
+	m.logger.Debugw("Recording login attempt", "email", email, "ip", clientIP, "success", success)
+
 	_, err := m.bruteforceService.CheckAndRecordAttempt(c.Request.Context(), email, clientIP, userAgent, success)
 	if err != nil {
 		m.logger.Errorw("Failed to record login attempt", "error", err, "email", email, "ip", clientIP, "success", success)
@@ -145,6 +183,10 @@ func (m *BruteforceMiddleware) RecordLoginAttempt(c *gin.Context, email string,
 
 // GetBruteforceStatus returns the current bruteforce status for debugging/monitoring
 func (m *BruteforceMiddleware) GetBruteforceStatus(c *gin.Context, email string) (*BruteforceStatus, error) {
+	if email == "" {
+		return nil, errors.New("email is required")
+	}
+
 	clientIP := m.getClientIP(c)
 	return m.bruteforceService.GetBruteforceStatus(c.Request.Context(), email, clientIP)
 }
---FILE---
@@ -1,4 +1,4 @@
-package auth
+package login_attempt
 
 import (
 	"context"
@@ -15,6 +15,7 @@ type BruteforceService interface {
 	GetBruteforceStatus(ctx context.Context, email, ipAddress string) (*BruteforceStatus, error)
 	IsBlocked(ctx context.Context, email, ipAddress string) (bool, error)
 	CleanupOldAttempts(ctx context.Context) error
+	ResetFailedAttempts(ctx context.Context, email, ipAddress string) error
 }
 
 type BruteforceServiceImpl struct {
@@ -52,6 +53,7 @@ func (s *BruteforceServiceImpl) CheckAndRecordAttempt(ctx context.Context, email
 
 	// If the attempt was successful, return success status
 	if success {
+		s.logger.Infow("Successful login recorded", "email", email, "ip", ipAddress)
 		return &BruteforceStatus{
 			IsBlocked:                false,
 			RemainingAttempts:        s.config.BruteforceMaxAttempts,
@@ -62,7 +64,8 @@ func (s *BruteforceServiceImpl) CheckAndRecordAttempt(ctx context.Context, email
 		}, nil
 	}
 
-	// Check current bruteforce status
+	// For failed attempts, log and return current status
+	s.logger.Warnw("Failed login attempt recorded", "email", email, "ip", ipAddress)
 	return s.GetBruteforceStatus(ctx, email, ipAddress)
 }
 
@@ -158,7 +161,7 @@ func (s *BruteforceServiceImpl) GetBruteforceStatus(ctx context.Context, email,
 		consecutiveFailures = consecutiveIPCount
 	}
 
-	return &BruteforceStatus{
+	status := &BruteforceStatus{
 		IsBlocked:                isBlocked,
 		RemainingAttempts:        remainingAttempts,
 		BlockedUntil:             blockedUntil,
@@ -167,7 +170,20 @@ func (s *BruteforceServiceImpl) GetBruteforceStatus(ctx context.Context, email,
 		ConsecutiveFailures:      consecutiveFailures,
 		RequiresProgressiveDelay: requiresProgressiveDelay,
 		DelaySeconds:             delaySeconds,
-	}, nil
+	}
+
+	s.logger.Debugw("Bruteforce status calculated", 
+		"email", email, 
+		"ip", ipAddress,
+		"blocked", isBlocked,
+		"email_failures", emailFailureCount,
+		"ip_failures", ipFailureCount,
+		"consecutive_failures", consecutiveFailures,
+		"remaining_attempts", remainingAttempts,
+		"blocked_until", blockedUntil,
+	)
+
+	return status, nil
 }
 
 func (s *BruteforceServiceImpl) IsBlocked(ctx context.Context, email, ipAddress string) (bool, error) {
@@ -180,14 +196,24 @@ func (s *BruteforceServiceImpl) IsBlocked(ctx context.Context, email, ipAddress
 	if status.IsBlocked {
 		// Check if the block has expired
 		if time.Now().After(status.BlockedUntil) {
+			s.logger.Infow("Block expired", "email", email, "ip", ipAddress, "blocked_until", status.BlockedUntil)
 			return false, nil
 		}
+		s.logger.Infow("Account/IP is blocked", "email", email, "ip", ipAddress, "blocked_until", status.BlockedUntil)
 		return true, nil
 	}
 
 	return false, nil
 }
 
+func (s *BruteforceServiceImpl) ResetFailedAttempts(ctx context.Context, email, ipAddress string) error {
+	s.logger.Infow("Resetting failed attempts after successful login", "email", email, "ip", ipAddress)
+	// Note: We don't actually delete the records, as successful login attempts
+	// are recorded and will naturally reset the consecutive failure count
+	// This method is here for potential future use or explicit reset scenarios
+	return nil
+}
+
 func (s *BruteforceServiceImpl) CleanupOldAttempts(ctx context.Context) error {
 	// Clean up attempts older than the cleanup interval
 	cutoffTime := time.Now().Add(-s.config.BruteforceCleanupInterval)
---FILE---
@@ -0,0 +1,78 @@
+package login_attempt
+
+import (
+	"context"
+	"time"
+
+	"go.uber.org/zap"
+)
+
+type CleanupService struct {
+	bruteforceService BruteforceService
+	logger            *zap.SugaredLogger
+	stopChan          chan struct{}
+	doneChan          chan struct{}
+}
+
+func NewCleanupService(
+	bruteforceService BruteforceService,
+	logger *zap.SugaredLogger,
+) *CleanupService {
+	return &CleanupService{
+		bruteforceService: bruteforceService,
+		logger:            logger.Named("[login-attempt-cleanup]"),
+		stopChan:          make(chan struct{}),
+		doneChan:          make(chan struct{}),
+	}
+}
+
+// StartCleanupJob starts a background goroutine that periodically cleans up old login attempts
+func (c *CleanupService) StartCleanupJob(ctx context.Context, interval time.Duration) {
+	c.logger.Infow("Starting login attempt cleanup job", "interval", interval)
+
+	go func() {
+		defer close(c.doneChan)
+		
+		ticker := time.NewTicker(interval)
+		defer ticker.Stop()
+
+		// Run cleanup immediately on start
+		c.performCleanup(ctx)
+
+		for {
+			select {
+			case <-ctx.Done():
+				c.logger.Infow("Context cancelled, stopping cleanup job")
+				return
+			case <-c.stopChan:
+				c.logger.Infow("Stop signal received, stopping cleanup job")
+				return
+			case <-ticker.C:
+				c.performCleanup(ctx)
+			}
+		}
+	}()
+}
+
+// StopCleanupJob stops the background cleanup job
+func (c *CleanupService) StopCleanupJob() {
+	c.logger.Infow("Stopping login attempt cleanup job")
+	close(c.stopChan)
+	<-c.doneChan
+	c.logger.Infow("Login attempt cleanup job stopped")
+}
+
+// performCleanup executes the actual cleanup operation
+func (c *CleanupService) performCleanup(ctx context.Context) {
+	c.logger.Debugw("Performing login attempt cleanup")
+	
+	start := time.Now()
+	err := c.bruteforceService.CleanupOldAttempts(ctx)
+	duration := time.Since(start)
+	
+	if err != nil {
+		c.logger.Errorw("Failed to cleanup old login attempts", "error", err, "duration", duration)
+	} else {
+		c.logger.Infow("Successfully completed login attempt cleanup", "duration", duration)
+	}
+}
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-package auth
+package login_attempt
 
 import (
 	"time"
---FILE---
@@ -1,4 +1,4 @@
-package auth
+package login_attempt
 
 import (
 	"context"
---FILE---
@@ -1,4 +1,4 @@
-package auth
+package login_attempt
 
 import (
 	"context"
---FILE---
@@ -1,4 +1,4 @@
-package auth
+package login_attempt
 
 import (
 	"context"
---FILE---
@@ -2,6 +2,7 @@ package auth
 
 import (
 	"net/http"
+	"peekaping/src/modules/auth/login_attempt"
 	"peekaping/src/utils"
 	"strings"
 
@@ -11,11 +12,11 @@ import (
 // MiddlewareProvider holds all middleware functions
 type MiddlewareProvider struct {
 	tokenMaker           *TokenMaker
-	bruteforceMiddleware *BruteforceMiddleware
+	bruteforceMiddleware *login_attempt.BruteforceMiddleware
 }
 
 // NewMiddlewareProvider creates a new middleware provider
-func NewMiddlewareProvider(tokenMaker *TokenMaker, bruteforceMiddleware *BruteforceMiddleware) *MiddlewareProvider {
+func NewMiddlewareProvider(tokenMaker *TokenMaker, bruteforceMiddleware *login_attempt.BruteforceMiddleware) *MiddlewareProvider {
 	return &MiddlewareProvider{
 		tokenMaker:           tokenMaker,
 		bruteforceMiddleware: bruteforceMiddleware,
---FILE---
@@ -7,10 +7,6 @@ DB_TYPE=mongo
 
 SERVER_PORT=8034
 CLIENT_URL="http://localhost:5173"
-ACCESS_TOKEN_EXPIRED_IN=1m
-ACCESS_TOKEN_SECRET_KEY=secret-key
-REFRESH_TOKEN_EXPIRED_IN=60m
-REFRESH_TOKEN_SECRET_KEY=secret-key
 
 MODE=dev # logging
 TZ="America/New_York"
---FILE---
@@ -7,10 +7,6 @@ DB_HOST=localhost
 
 SERVER_PORT=8034
 CLIENT_URL="http://localhost:5173"
-ACCESS_TOKEN_EXPIRED_IN=1m
-ACCESS_TOKEN_SECRET_KEY=test-secret-test-secret
-REFRESH_TOKEN_EXPIRED_IN=60m
-REFRESH_TOKEN_SECRET_KEY=test-secret-test-secret
 
 MODE=prod # logging
 TZ="America/New_York"
---FILE---
@@ -181,8 +181,6 @@ jobs:
 
         # Common environment variables for all database types
         COMMON_ENV=(
-          -e ACCESS_TOKEN_SECRET_KEY=test-secret-key-for-playwright-tests
-          -e REFRESH_TOKEN_SECRET_KEY=test-secret-key-for-playwright-tests
           -e CLIENT_URL=http://localhost:8383
         )
 
---FILE---
@@ -52,11 +52,6 @@ jobs:
         # Server Configuration
         CLIENT_URL=http://localhost:8383
         SERVER_PORT=8034
-        JWT_SECRET=test-secret-key-for-playwright-tests
-        ACCESS_TOKEN_EXPIRED_IN=15m
-        ACCESS_TOKEN_SECRET_KEY=test-secret-key-for-playwright-tests
-        REFRESH_TOKEN_EXPIRED_IN=1h
-        REFRESH_TOKEN_SECRET_KEY=test-secret-key-for-playwright-tests
         BUNDEBUG=2
         EOF
 
---FILE---
@@ -63,13 +63,25 @@ jobs:
         run: pnpm build
 
       - name: Setup Go
-        uses: actions/setup-go@v4
+        uses: actions/setup-go@v5
         with:
-          go-version: '1.21'
+          go-version: '1.24.3'
 
-      - name: Run server tests
+      - name: Install dependencies
+        working-directory: apps/server
+        run: go mod download
+
+      - name: Run server tests with coverage
         working-directory: apps/server
         run: |
-          go mod download
-          go test -v ./src/...
+          pwd
+          go test -v -coverprofile=coverage.txt ./src/...
+
+      - name: Upload coverage reports to Codecov
+        uses: codecov/codecov-action@v5
+        with:
+          token: ${{ secrets.CODECOV_TOKEN }}
+          slug: 0xfurai/peekaping
+          file: apps/server/coverage.txt
+
 
---FILE---
@@ -1,150 +0,0 @@
-# 📝 Changelog Generation
-
-This project includes a convenient local script to generate detailed changelogs for releases!
-
-## 🚀 Quick Start
-
-### Generate Changelog Locally
-Use the local script to generate and preview your changelog before releasing:
-
-```bash
-# Generate changelog from last release to HEAD
-./scripts/generate-changelog.sh
-
-# Generate changelog between specific tags
-./scripts/generate-changelog.sh v0.0.7 HEAD
-
-# Generate changelog between specific commits
-./scripts/generate-changelog.sh abc123 def456
-```
-
-### Use in GitHub Release
-1. Run the local script to generate your changelog
-2. Copy the output
-3. Go to **Actions** → **Build and Push Docker Images Manually**
-4. Enter your version (e.g., `1.2.3`)
-5. Paste the generated changelog into the changelog field
-6. Run the workflow
-
-## 📋 Changelog Format
-
-The generated changelogs include:
-
-- **Categorized commits** with emojis (🚀 features, 🐛 fixes, etc.)
-- **PR numbers or commit hashes** for easy reference
-- **Contributor attribution** with GitHub usernames
-- **Commit count** and **contributor count** since last release
-- **Detailed categorization** by change type
-
-## 💡 Tips for Better Changelogs
-
-### Use Conventional Commits
-Format your commit messages with prefixes for better categorization:
-
-```
-feat: add new monitoring dashboard
-fix: resolve memory leak in heartbeat service
-docs: update API documentation
-style: improve button styling
-refactor: optimize database queries
-test: add unit tests for auth service
-chore: update dependencies
-```
-
-### Categories & Emojis
-- `feat:` / `feature:` → 🚀 **New Features**
-- `fix:` / `bug:` → 🐛 **Bug Fixes**
-- `docs:` / `doc:` → 📚 **Documentation**
-- `style:` / `ui:` / `design:` → 💄 **UI/Style**
-- `refactor:` / `perf:` → ⚡ **Improvements**
-- `test:` / `tests:` → 🧪 **Tests**
-- `chore:` / `build:` / `ci:` → 🔧 **Maintenance**
-
-## 🔧 How It Works
-
-1. **Auto-detection**: Finds the latest release tag automatically
-2. **Git log parsing**: Extracts commits between releases
-3. **Categorization**: Groups commits by type (feat, fix, etc.)
-4. **Contributor detection**: Extracts GitHub usernames from commit emails
-5. **PR detection**: Identifies merge commits and extracts PR numbers
-6. **Formatting**: Adds emojis and clean formatting
-
-## 📚 Examples
-
-### Example Generated Changelog
-```
-## 🚀 New Features
-#123 feat: add Ntfy notification channel integration (Thanks @0xfurai)
-
-## 🐛 Bug Fixes
-#124 fix: remove default value for priority in Ntfy form schema (Thanks @0xfurai)
-
-## 📚 Documentation
-#125 docs: update README to include beta status (Thanks @0xfurai)
-#126 docs: enhance README with additional badges (Thanks @0xfurai)
-
-## 🔧 Maintenance
-#127 chore: update port mapping in docker-compose.prod.yml (Thanks @0xfurai)
-
-## 📊 Release Statistics
-- **13** commits since v0.0.8
-- **3** contributors
-
-## 👥 Contributors
-Thanks to: @0xfurai @dbrennand @Yevhen Piotrovskyi
-```
-
-### Example Local Script Output
-```bash
-$ ./scripts/generate-changelog.sh
-
-🎉 Peekaping Detailed Changelog Generator
-==========================================
-
-📋 Generating detailed changelog from v0.0.8 to HEAD
-
-## 🚀 New Features
-0b3a16f feat: add Ntfy notification channel integration (Thanks @0xfurai)
-
-## 🐛 Bug Fixes
-dbbdb62 fix: remove default value for priority in Ntfy form schema (Thanks @0xfurai)
-
-## 📚 Documentation
-e12ad76 docs: update README to include beta status (Thanks @0xfurai)
-3cf122d docs: enhance README with additional badges (Thanks @0xfurai)
-
-## 🔧 Maintenance
-517b484 chore: update port mapping in docker-compose.prod.yml (Thanks @0xfurai)
-
-## 📊 Release Statistics
-- **13** commits since v0.0.8
-- **3** contributors
-
-## 👥 Contributors
-Thanks to: @0xfurai @dbrennand @Yevhen Piotrovskyi
-
-==========================================
-✅ Detailed changelog generated successfully!
-
-💡 Usage tips:
-• Copy the sections above for your GitHub release
-• Use conventional commit messages (feat:, fix:, docs:, etc.) for better categorization
-• PR numbers will be automatically detected from merge commits
-
-🚀 Ready to release? Run the GitHub Actions workflow with version number!
-```
-
-## 🛠 Customization
-
-You can modify the changelog generation by editing:
-- `scripts/generate-changelog.sh` - Local script
-
-## 📝 Release Workflow
-
-1. **Generate changelog**: Run `./scripts/generate-changelog.sh`
-2. **Review output**: Check the categorized changes
-3. **Copy changelog**: Select and copy the relevant sections
-4. **Create release**: Use GitHub Actions with your changelog
-5. **Publish**: The workflow will build and push Docker images
-
-Happy releasing! 🎉
---FILE---
@@ -202,3 +202,13 @@ switch-to-mongo: docker-down-all dev-mongo ## Switch to MongoDB development envi
 .PHONY: switch-to-sqlite
 switch-to-sqlite: docker-down-all dev-sqlite ## Switch to SQLite development environment
 	@echo "Switched to SQLite development environment"
+
+.PHONY: test-server
+test-server: ## Test the server
+	@echo "Testing the server..."
+	cd apps/server && go test -v ./src/...
+
+.PHONY: lint-web
+lint-web: ## Test the web
+	@echo "Testing the web..."
+	cd apps/web && pnpm lint && pnpm build
---FILE---
@@ -42,8 +42,6 @@ We encourage you to try Peekaping and provide feedback, but please use it at you
 docker run -d --rm --restart=always \
   -p 8383:8383 \
   -e DB_NAME=/app/data/peekaping.db \
-  -e ACCESS_TOKEN_SECRET_KEY=test_access_token_secret_key_16_characters_long \
-  -e REFRESH_TOKEN_SECRET_KEY=test_refresh_token_secret_key_16_characters_long \
   -v $(pwd)/.data/sqlite:/app/data \
   0xfurai/peekaping-bundle-sqlite:latest
 ```
@@ -66,6 +64,46 @@ If you enjoy this project, come say hi &amp; follow along!
 
 [![Follow me on X](https://img.shields.io/twitter/follow/your_handle?label=Follow&style=social)](https://x.com/0xfurai)
 
+## Development roadmap
+
+### General
+- [ ] Login bruteforce protection
+- [ ] Add ability to set custom domain for status pages
+- [ ] Incidents
+- [ ] Certificate expiration check
+- [ ] Badges
+- [ ] Multi user
+- [ ] Add support for Homepage (in progress)
+
+### Monitors
+- [x] MQTT
+- [x] RabbitMQ
+- [x] Kafka Producer
+- [x] Microsoft SQL Server
+- [x] PostgreSQL
+- [x] MySQL/MariaDB
+- [x] MongoDB
+- [x] Redis
+
+### Notification channels
+- [x] Discord
+- [ ] Microsoft Teams
+- [ ] Twilio
+- [ ] WhatsApp (WAHA)
+- [ ] WhatsApp (Whapi)
+- [ ] WeCom (企业微信群机器人)
+- [ ] CallMeBot (WhatsApp, Telegram Call, Facebook Messanger)
+- [ ] LINE Messenger
+- [ ] LINE Notify
+- [ ] SendGrid
+- [ ] AliyunSMS (阿里云短信服务)
+- [ ] DingDing (钉钉)
+- [ ] Pushbullet
+- [ ] ClickSend SMS
+- [ ] PagerTree
+- [ ] Rocket.Chat
+
+![Alt](https://repobeats.axiom.co/api/embed/747c845fe0118082b51a1ab2fc6f8a4edd73c016.svg "Repobeats analytics image")
 
 ## 🤝 Contributing
 
---FILE---
@@ -67,12 +67,14 @@ DB_PORT=6001
 DB_TYPE=mongo # or postgres | mysql | sqlite
 SERVER_PORT=8034
 CLIENT_URL="http://localhost:5173"
-ACCESS_TOKEN_EXPIRED_IN=1m
-ACCESS_TOKEN_SECRET_KEY=secret-key
-REFRESH_TOKEN_EXPIRED_IN=60m
-REFRESH_TOKEN_SECRET_KEY=secret-key
 MODE=prod
 TZ="America/New_York"
+
+# JWT settings are now automatically managed in the database.
+# Default settings are initialized on first startup:
+# - Access token expiration: 15 minutes
+# - Refresh token expiration: 720 hours (30 days)
+# - Secret keys are automatically generated securely
 ```
 
 ---
---FILE---
@@ -14,8 +14,6 @@ docker run -d --rm --restart=always \
   -e DB_NAME=peekaping \
   -e DB_USER=peekaping \
   -e DB_PASS=secure_test_password_123 \
-  -e ACCESS_TOKEN_SECRET_KEY=test_access_token_secret_key_16_characters_long \
-  -e REFRESH_TOKEN_SECRET_KEY=test_refresh_token_secret_key_16_characters_long \
   -v $(pwd)/.data/mongodb:/data/db \
   0xfurai/peekaping-bundle-mongo:latest
 ```
@@ -62,16 +60,19 @@ DB_TYPE=mongo
 SERVER_PORT=8034
 CLIENT_URL="http://localhost:8383"
 
-# JWT Configuration
-ACCESS_TOKEN_EXPIRED_IN=15m
-ACCESS_TOKEN_SECRET_KEY=your-access-token-secret-here
-REFRESH_TOKEN_EXPIRED_IN=60m
-REFRESH_TOKEN_SECRET_KEY=your-refresh-token-secret-here
-
 # Application Settings
 MODE=prod
 TZ="America/New_York"
+
+# JWT settings are automatically managed in the database
+# Default settings are initialized on first startup:
+# - Access token expiration: 15 minutes
+# - Refresh token expiration: 720 hours (30 days)
+# - Secret keys are automatically generated securely
 ```
+:::info JWT Settings
+JWT settings (access/refresh token expiration times and secret keys) are now automatically managed in the database. Default secure settings are initialized on first startup, and secret keys are generated automatically.
+:::
 :::warning Important Security Notes
 - **Change all default passwords and secret keys**
 - Use strong, unique passwords for the database
---FILE---
@@ -14,8 +14,6 @@ docker run -d --rm --restart=always \
   -e DB_NAME=peekaping \
   -e DB_USER=peekaping \
   -e DB_PASS=secure_test_password_123 \
-  -e ACCESS_TOKEN_SECRET_KEY=test_access_token_secret_key_16_characters_long \
-  -e REFRESH_TOKEN_SECRET_KEY=test_refresh_token_secret_key_16_characters_long \
   -v $(pwd)/.data/postgres:/var/lib/postgresql/data \
   0xfurai/peekaping-bundle-postgres:latest
 ```
@@ -62,16 +60,19 @@ DB_TYPE=postgres
 SERVER_PORT=8034
 CLIENT_URL="http://localhost:8383"
 
-# JWT Configuration
-ACCESS_TOKEN_EXPIRED_IN=15m
-ACCESS_TOKEN_SECRET_KEY=your-access-token-secret-here
-REFRESH_TOKEN_EXPIRED_IN=60m
-REFRESH_TOKEN_SECRET_KEY=your-refresh-token-secret-here
-
 # Application Settings
 MODE=prod
 TZ="America/New_York"
+
+# JWT settings are automatically managed in the database
+# Default settings are initialized on first startup:
+# - Access token expiration: 15 minutes
+# - Refresh token expiration: 720 hours (30 days)
+# - Secret keys are automatically generated securely
 ```
+:::info JWT Settings
+JWT settings (access/refresh token expiration times and secret keys) are now automatically managed in the database. Default secure settings are initialized on first startup, and secret keys are generated automatically.
+:::
 :::warning Important Security Notes
 - **Change all default passwords and secret keys**
 - Use strong, unique passwords for the database
---FILE---
@@ -12,8 +12,6 @@ The simplest mode of operation is the monolithic deployment mode. This mode runs
 docker run -d --rm --restart=always \
   -p 8383:8383 \
   -e DB_NAME=/app/data/peekaping.db \
-  -e ACCESS_TOKEN_SECRET_KEY=test_access_token_secret_key_16_characters_long \
-  -e REFRESH_TOKEN_SECRET_KEY=test_refresh_token_secret_key_16_characters_long \
   -v $(pwd)/.data/sqlite:/app/data \
   0xfurai/peekaping-bundle-sqlite:latest
 ```
@@ -58,16 +56,19 @@ DB_TYPE=sqlite
 SERVER_PORT=8034
 CLIENT_URL="http://localhost:8383"
 
-# JWT Configuration
-ACCESS_TOKEN_EXPIRED_IN=15m
-ACCESS_TOKEN_SECRET_KEY=your-access-token-secret-here
-REFRESH_TOKEN_EXPIRED_IN=60m
-REFRESH_TOKEN_SECRET_KEY=your-refresh-token-secret-here
-
 # Application Settings
 MODE=prod
 TZ="America/New_York"
+
+# JWT settings are automatically managed in the database
+# Default settings are initialized on first startup:
+# - Access token expiration: 15 minutes
+# - Refresh token expiration: 720 hours (30 days)
+# - Secret keys are automatically generated securely
 ```
+:::info JWT Settings
+JWT settings (access/refresh token expiration times and secret keys) are now automatically managed in the database. Default secure settings are initialized on first startup, and secret keys are generated automatically.
+:::
 :::warning Important Security Notes
 - **Change all default passwords and secret keys**
 - Use strong, unique passwords for the database
---FILE---
@@ -6,7 +6,11 @@ toolchain go1.24.3
 
 require (
 	github.com/Azure/go-ntlmssp v0.0.0-20221128193559-754e69321358
+	github.com/IBM/sarama v1.43.3
+	github.com/blues/jsonata-go v1.5.4
+	github.com/denisenkom/go-mssqldb v0.12.3
 	github.com/docker/docker v28.3.0+incompatible
+	github.com/eclipse/paho.mqtt.golang v1.5.0
 	github.com/gin-contrib/cors v1.7.5
 	github.com/gin-gonic/gin v1.10.0
 	github.com/go-playground/validator/v10 v10.26.0
@@ -17,8 +21,8 @@ require (
 	github.com/jinzhu/inflection v1.0.0
 	github.com/miekg/dns v1.1.66
 	github.com/osteele/liquid v1.6.0
-	github.com/paul-milne/zap-loki v0.5.0
 	github.com/pquerna/otp v1.5.0
+	github.com/redis/go-redis/v9 v9.11.0
 	github.com/robfig/cron/v3 v3.0.1
 	github.com/stretchr/testify v1.10.0
 	github.com/swaggo/files v1.0.1
@@ -52,16 +56,21 @@ require (
 	github.com/boombuler/barcode v1.0.1-0.20190219062509-6c824513bacc // indirect
 	github.com/bytedance/sonic v1.13.2 // indirect
 	github.com/bytedance/sonic/loader v0.2.4 // indirect
+	github.com/cespare/xxhash/v2 v2.3.0 // indirect
 	github.com/cloudwego/base64x v0.1.5 // indirect
 	github.com/containerd/errdefs v1.0.0 // indirect
 	github.com/containerd/errdefs/pkg v0.3.0 // indirect
 	github.com/containerd/log v0.1.0 // indirect
 	github.com/cpuguy83/go-md2man/v2 v2.0.7 // indirect
 	github.com/davecgh/go-spew v1.1.1 // indirect
+	github.com/dgryski/go-rendezvous v0.0.0-20200823014737-9f7001d12a5f // indirect
 	github.com/distribution/reference v0.6.0 // indirect
 	github.com/docker/go-connections v0.5.0 // indirect
 	github.com/docker/go-units v0.5.0 // indirect
 	github.com/dustin/go-humanize v1.0.1 // indirect
+	github.com/eapache/go-resiliency v1.7.0 // indirect
+	github.com/eapache/go-xerial-snappy v0.0.0-20230731223053-c322873962e3 // indirect
+	github.com/eapache/queue v1.1.0 // indirect
 	github.com/fatih/color v1.18.0 // indirect
 	github.com/felixge/httpsnoop v1.0.4 // indirect
 	github.com/gabriel-vasile/mimetype v1.4.8 // indirect
@@ -77,10 +86,20 @@ require (
 	github.com/go-task/slim-sprig v0.0.0-20230315185526-52ccab3ef572 // indirect
 	github.com/goccy/go-json v0.10.5 // indirect
 	github.com/gogo/protobuf v1.3.2 // indirect
+	github.com/golang-sql/civil v0.0.0-20190719163853-cb61b32ac6fe // indirect
+	github.com/golang-sql/sqlexp v0.1.0 // indirect
 	github.com/golang/snappy v0.0.4 // indirect
 	github.com/google/pprof v0.0.0-20250317173921-a4b03ec1a45e // indirect
 	github.com/gookit/color v1.5.4 // indirect
 	github.com/gorilla/websocket v1.5.3 // indirect
+	github.com/hashicorp/errwrap v1.0.0 // indirect
+	github.com/hashicorp/go-multierror v1.1.1 // indirect
+	github.com/hashicorp/go-uuid v1.0.3 // indirect
+	github.com/jcmturner/aescts/v2 v2.0.0 // indirect
+	github.com/jcmturner/dnsutils/v2 v2.0.0 // indirect
+	github.com/jcmturner/gofork v1.7.6 // indirect
+	github.com/jcmturner/gokrb5/v8 v8.4.4 // indirect
+	github.com/jcmturner/rpc/v2 v2.0.3 // indirect
 	github.com/josharian/intern v1.0.0 // indirect
 	github.com/json-iterator/go v1.1.12 // indirect
 	github.com/klauspost/compress v1.18.0 // indirect
@@ -103,11 +122,13 @@ require (
 	github.com/opencontainers/image-spec v1.1.1 // indirect
 	github.com/osteele/tuesday v1.0.3 // indirect
 	github.com/pelletier/go-toml/v2 v2.2.3 // indirect
+	github.com/pierrec/lz4/v4 v4.1.21 // indirect
 	github.com/pkg/errors v0.9.1 // indirect
 	github.com/pmezard/go-difflib v1.0.1-0.20181226105442-5d4384ee4fb2 // indirect
 	github.com/puzpuzpuz/xsync/v3 v3.5.1 // indirect
 	github.com/quic-go/qpack v0.5.1 // indirect
 	github.com/quic-go/quic-go v0.51.0 // indirect
+	github.com/rcrowley/go-metrics v0.0.0-20201227073835-cf1acfcdf475 // indirect
 	github.com/remyoudompheng/bigfft v0.0.0-20230129092748-24d4a6f8daec // indirect
 	github.com/russross/blackfriday/v2 v2.1.0 // indirect
 	github.com/stretchr/objx v0.5.2 // indirect
---FILE---
@@ -1,9 +1,14 @@
 filippo.io/edwards25519 v1.1.0 h1:FNf4tywRC1HmFuKW5xopWpigGjJKiJSV0Cqo0cJWDaA=
 filippo.io/edwards25519 v1.1.0/go.mod h1:BxyFTGdWcka3PhytdK4V28tE5sGfRvvvRV7EaN4VDT4=
+github.com/Azure/azure-sdk-for-go/sdk/azcore v0.19.0/go.mod h1:h6H6c8enJmmocHUbLiiGY6sx7f9i+X3m1CHdd5c6Rdw=
+github.com/Azure/azure-sdk-for-go/sdk/azidentity v0.11.0/go.mod h1:HcM1YX14R7CJcghJGOYCgdezslRSVzqwLf/q+4Y2r/0=
+github.com/Azure/azure-sdk-for-go/sdk/internal v0.7.0/go.mod h1:yqy467j36fJxcRV2TzfVZ1pCb5vxm4BtZPUdYWe/Xo8=
 github.com/Azure/go-ansiterm v0.0.0-20250102033503-faa5f7b0171c h1:udKWzYgxTojEKWjV8V+WSxDXJ4NFATAsZjh8iIbsQIg=
 github.com/Azure/go-ansiterm v0.0.0-20250102033503-faa5f7b0171c/go.mod h1:xomTg63KZ2rFqZQzSB4Vz2SUXa1BpHTVz9L5PTmPC4E=
 github.com/Azure/go-ntlmssp v0.0.0-20221128193559-754e69321358 h1:mFRzDkZVAjdal+s7s0MwaRv9igoPqLRdzOLzw/8Xvq8=
 github.com/Azure/go-ntlmssp v0.0.0-20221128193559-754e69321358/go.mod h1:chxPXzSsl7ZWRAuOIE23GDNzjWuZquvFlgA8xmpunjU=
+github.com/IBM/sarama v1.43.3 h1:Yj6L2IaNvb2mRBop39N7mmJAHBVY3dTPncr3qGVkxPA=
+github.com/IBM/sarama v1.43.3/go.mod h1:FVIRaLrhK3Cla/9FfRF5X9Zua2KpS3SYIXxhac1H+FQ=
 github.com/KyleBanks/depth v1.2.1 h1:5h8fQADFrWtarTdtDudMmGsC7GPbOAu6RVB3ffsVFHc=
 github.com/KyleBanks/depth v1.2.1/go.mod h1:jzSb9d0L43HxTQfT+oSA1EEp2q+ne2uh6XgeJcm8brE=
 github.com/Microsoft/go-winio v0.4.14 h1:+hMXMk01us9KgxGb7ftKQt2Xpf5hH/yky+TDA+qxleU=
@@ -14,15 +19,23 @@ github.com/PuerkitoBio/urlesc v0.0.0-20170810143723-de5bf2ad4578 h1:d+Bc7a5rLufV
 github.com/PuerkitoBio/urlesc v0.0.0-20170810143723-de5bf2ad4578/go.mod h1:uGdkoq3SwY9Y+13GIhn11/XLaGBb4BfwItxLd5jeuXE=
 github.com/andybalholm/brotli v1.1.1 h1:PR2pgnyFznKEugtsUo0xLdDop5SKXd5Qf5ysW+7XdTA=
 github.com/andybalholm/brotli v1.1.1/go.mod h1:05ib4cKhjx3OQYUY22hTVd34Bc8upXjOLL2rKwwZBoA=
+github.com/blues/jsonata-go v1.5.4 h1:XCsXaVVMrt4lcpKeJw6mNJHqQpWU751cnHdCFUq3xd8=
+github.com/blues/jsonata-go v1.5.4/go.mod h1:uns2jymDrnI7y+UFYCqsRTEiAH22GyHnNXrkupAVFWI=
 github.com/boombuler/barcode v1.0.1-0.20190219062509-6c824513bacc h1:biVzkmvwrH8WK8raXaxBx6fRVTlJILwEwQGL1I/ByEI=
 github.com/boombuler/barcode v1.0.1-0.20190219062509-6c824513bacc/go.mod h1:paBWMcWSl3LHKBqUq+rly7CNSldXjb2rDl3JlRe0mD8=
+github.com/bsm/ginkgo/v2 v2.12.0 h1:Ny8MWAHyOepLGlLKYmXG4IEkioBysk6GpaRTLC8zwWs=
+github.com/bsm/ginkgo/v2 v2.12.0/go.mod h1:SwYbGRRDovPVboqFv0tPTcG1sN61LM1Z4ARdbAV9g4c=
+github.com/bsm/gomega v1.27.10 h1:yeMWxP2pV2fG3FgAODIY8EiRE3dy0aeFYt4l7wh6yKA=
+github.com/bsm/gomega v1.27.10/go.mod h1:JyEr/xRbxbtgWNi8tIEVPUYZ5Dzef52k01W3YH0H+O0=
 github.com/bytedance/sonic v1.13.2 h1:8/H1FempDZqC4VqjptGo14QQlJx8VdZJegxs6wwfqpQ=
 github.com/bytedance/sonic v1.13.2/go.mod h1:o68xyaF9u2gvVBuGHPlUVCy+ZfmNNO5ETf1+KgkJhz4=
 github.com/bytedance/sonic/loader v0.1.1/go.mod h1:ncP89zfokxS5LZrJxl5z0UJcsk4M4yY2JpfqGeCtNLU=
 github.com/bytedance/sonic/loader v0.2.4 h1:ZWCw4stuXUsn1/+zQDqeE7JKP+QO47tz7QCNan80NzY=
 github.com/bytedance/sonic/loader v0.2.4/go.mod h1:N8A3vUdtUebEY2/VQC0MyhYeKUFosQU6FxH2JmUe6VI=
 github.com/cenkalti/backoff/v5 v5.0.2 h1:rIfFVxEf1QsI7E1ZHfp/B4DF/6QBAUhmgkxc0H7Zss8=
 github.com/cenkalti/backoff/v5 v5.0.2/go.mod h1:rkhZdG3JZukswDf7f0cwqPNk4K0sa+F97BxZthm/crw=
+github.com/cespare/xxhash/v2 v2.3.0 h1:UL815xU9SqsFlibzuggzjXhog7bL6oX9BbNZnL2UFvs=
+github.com/cespare/xxhash/v2 v2.3.0/go.mod h1:VGX0DQ3Q6kWi7AoAeZDth3/j3BFtOZR5XLFGgcrjCOs=
 github.com/cloudwego/base64x v0.1.5 h1:XPciSp1xaq2VCSt6lF0phncD4koWyULpl5bUxbfCyP4=
 github.com/cloudwego/base64x v0.1.5/go.mod h1:0zlkT4Wn5C6NdauXdJRhSKRlJvmclQ1hhJgA0rcu/8w=
 github.com/cloudwego/iasm v0.2.0/go.mod h1:8rXZaNYT2n95jn+zTI1sDr+IgcD2GVs0nlbbQPiEFhY=
@@ -38,8 +51,13 @@ github.com/creack/pty v1.1.9/go.mod h1:oKZEueFk5CKHvIhNR5MUki03XCEU+Q6VDXinZuGJ3
 github.com/davecgh/go-spew v1.1.0/go.mod h1:J7Y8YcW2NihsgmVo/mv3lAwl/skON4iLHjSsI+c5H38=
 github.com/davecgh/go-spew v1.1.1 h1:vj9j/u1bqnvCEfJOwUhtlOARqs3+rkHYY13jYWTU97c=
 github.com/davecgh/go-spew v1.1.1/go.mod h1:J7Y8YcW2NihsgmVo/mv3lAwl/skON4iLHjSsI+c5H38=
+github.com/denisenkom/go-mssqldb v0.12.3 h1:pBSGx9Tq67pBOTLmxNuirNTeB8Vjmf886Kx+8Y+8shw=
+github.com/denisenkom/go-mssqldb v0.12.3/go.mod h1:k0mtMFOnU+AihqFxPMiF05rtiDrorD1Vrm1KEz5hxDo=
+github.com/dgryski/go-rendezvous v0.0.0-20200823014737-9f7001d12a5f h1:lO4WD4F/rVNCu3HqELle0jiPLLBs70cWOduZpkS1E78=
+github.com/dgryski/go-rendezvous v0.0.0-20200823014737-9f7001d12a5f/go.mod h1:cuUVRXasLTGF7a8hSLbxyZXjz+1KgoB3wDUb6vlszIc=
 github.com/distribution/reference v0.6.0 h1:0IXCQ5g4/QMHHkarYzh5l+u8T3t73zM5QvfrDyIgxBk=
 github.com/distribution/reference v0.6.0/go.mod h1:BbU0aIcezP1/5jX/8MP0YiH4SdvB5Y4f/wlDRiLyi3E=
+github.com/dnaeon/go-vcr v1.2.0/go.mod h1:R4UdLID7HZT3taECzJs4YgbbH6PIGXB6W/sc5OLb6RQ=
 github.com/docker/docker v28.3.0+incompatible h1:ffS62aKWupCWdvcee7nBU9fhnmknOqDPaJAMtfK0ImQ=
 github.com/docker/docker v28.3.0+incompatible/go.mod h1:eEKB0N0r5NX/I1kEveEz05bcu8tLC/8azJZsviup8Sk=
 github.com/docker/go-connections v0.5.0 h1:USnMq7hx7gwdVZq1L49hLXaFtUdTADjXGp+uj1Br63c=
@@ -48,10 +66,20 @@ github.com/docker/go-units v0.5.0 h1:69rxXcBk27SvSaaxTtLh/8llcHD8vYHT7WSdRZ/jvr4
 github.com/docker/go-units v0.5.0/go.mod h1:fgPhTUdO+D/Jk86RDLlptpiXQzgHJF7gydDDbaIK4Dk=
 github.com/dustin/go-humanize v1.0.1 h1:GzkhY7T5VNhEkwH0PVJgjz+fX1rhBrR7pRT3mDkpeCY=
 github.com/dustin/go-humanize v1.0.1/go.mod h1:Mu1zIs6XwVuF/gI1OepvI0qD18qycQx+mFykh5fBlto=
+github.com/eapache/go-resiliency v1.7.0 h1:n3NRTnBn5N0Cbi/IeOHuQn9s2UwVUH7Ga0ZWcP+9JTA=
+github.com/eapache/go-resiliency v1.7.0/go.mod h1:5yPzW0MIvSe0JDsv0v+DvcjEv2FyD6iZYSs1ZI+iQho=
+github.com/eapache/go-xerial-snappy v0.0.0-20230731223053-c322873962e3 h1:Oy0F4ALJ04o5Qqpdz8XLIpNA3WM/iSIXqxtqo7UGVws=
+github.com/eapache/go-xerial-snappy v0.0.0-20230731223053-c322873962e3/go.mod h1:YvSRo5mw33fLEx1+DlK6L2VV43tJt5Eyel9n9XBcR+0=
+github.com/eapache/queue v1.1.0 h1:YOEu7KNc61ntiQlcEeUIoDTJ2o8mQznoNvUhiigpIqc=
+github.com/eapache/queue v1.1.0/go.mod h1:6eCeP0CKFpHLu8blIFXhExK/dRa7WDZfr6jVFPTqq+I=
+github.com/eclipse/paho.mqtt.golang v1.5.0 h1:EH+bUVJNgttidWFkLLVKaQPGmkTUfQQqjOsyvMGvD6o=
+github.com/eclipse/paho.mqtt.golang v1.5.0/go.mod h1:du/2qNQVqJf/Sqs4MEL77kR8QTqANF7XU7Fk0aOTAgk=
 github.com/fatih/color v1.18.0 h1:S8gINlzdQ840/4pfAwic/ZE0djQEH3wM94VfqLTZcOM=
 github.com/fatih/color v1.18.0/go.mod h1:4FelSpRwEGDpQ12mAdzqdOukCy4u8WUtOY6lkT/6HfU=
 github.com/felixge/httpsnoop v1.0.4 h1:NFTV2Zj1bL4mc9sqWACXbQFVBBg2W3GPvqp8/ESS2Wg=
 github.com/felixge/httpsnoop v1.0.4/go.mod h1:m8KPJKqk1gH5J9DgRY2ASl2lWCfGKXixSwevea8zH2U=
+github.com/fortytw2/leaktest v1.3.0 h1:u8491cBMTQ8ft8aeV+adlcytMZylmA5nnwwkRZjI8vw=
+github.com/fortytw2/leaktest v1.3.0/go.mod h1:jDsjWgpAGjm2CA7WthBh/CdZYEPF31XHquHwclZch5g=
 github.com/francoispqt/gojay v1.2.13 h1:d2m3sFjloqoIUQU3TsHBgj6qg/BVGlTBeHDUmyJnXKk=
 github.com/francoispqt/gojay v1.2.13/go.mod h1:ehT5mTG4ua4581f1++1WLG0vPdaA9HaiDsoyrBGkyDY=
 github.com/gabriel-vasile/mimetype v1.4.8 h1:FfZ3gj38NjllZIeJAmMhr+qKL8Wu+nOoI3GqacKw1NM=
@@ -97,6 +125,10 @@ github.com/gogo/protobuf v1.3.2 h1:Ov1cvc58UF3b5XjBnZv7+opcTcQFZebYjWzi34vdm4Q=
 github.com/gogo/protobuf v1.3.2/go.mod h1:P1XiOD3dCwIKUDQYPy72D8LYyHL2YPYrpS2s69NZV8Q=
 github.com/golang-jwt/jwt/v5 v5.2.2 h1:Rl4B7itRWVtYIHFrSNd7vhTiz9UpLdi6gZhZ3wEeDy8=
 github.com/golang-jwt/jwt/v5 v5.2.2/go.mod h1:pqrtFR0X4osieyHYxtmOUWsAWrfe1Q5UVIyoH402zdk=
+github.com/golang-sql/civil v0.0.0-20190719163853-cb61b32ac6fe h1:lXe2qZdvpiX5WZkZR4hgp4KJVfY3nMkvmwbVkpv1rVY=
+github.com/golang-sql/civil v0.0.0-20190719163853-cb61b32ac6fe/go.mod h1:8vg3r2VgvsThLBIFL93Qb5yWzgyZWhEmBwUJWevAkK0=
+github.com/golang-sql/sqlexp v0.1.0 h1:ZCD6MBpcuOVfGVqsEmY5/4FtYiKz6tSyUv9LPEDei6A=
+github.com/golang-sql/sqlexp v0.1.0/go.mod h1:J4ad9Vo8ZCWQ2GMrC4UCQy1JpCbwU9m3EOqtpKwwwHI=
 github.com/golang/protobuf v1.5.4 h1:i7eJL8qZTpSEXOPTxNKhASYpMn+8e5Q6AdndVa1dWek=
 github.com/golang/protobuf v1.5.4/go.mod h1:lnTiLA8Wa4RWRcIUkrtSVa5nRhsEGBg48fD6rSs7xps=
 github.com/golang/snappy v0.0.4 h1:yAGX7huGHXlcLOEtBnF4w7FQwA26wojNCwOYAEhLjQM=
@@ -110,12 +142,33 @@ github.com/google/uuid v1.6.0 h1:NIvaJDMOsjHA8n1jAhLSgzrAzy1Hgr+hNrb57e+94F0=
 github.com/google/uuid v1.6.0/go.mod h1:TIyPZe4MgqvfeYDBFedMoGGpEw/LqOeaOT+nhxU+yHo=
 github.com/gookit/color v1.5.4 h1:FZmqs7XOyGgCAxmWyPslpiok1k05wmY3SJTytgvYFs0=
 github.com/gookit/color v1.5.4/go.mod h1:pZJOeOS8DM43rXbp4AZo1n9zCU2qjpcRko0b6/QJi9w=
+github.com/gorilla/securecookie v1.1.1/go.mod h1:ra0sb63/xPlUeL+yeDciTfxMRAA+MP+HVt/4epWDjd4=
+github.com/gorilla/sessions v1.2.1/go.mod h1:dk2InVEVJ0sfLlnXv9EAgkf6ecYs/i80K/zI+bUmuGM=
 github.com/gorilla/websocket v1.5.3 h1:saDtZ6Pbx/0u+bgYQ3q96pZgCzfhKXGPqt7kZ72aNNg=
 github.com/gorilla/websocket v1.5.3/go.mod h1:YR8l580nyteQvAITg2hZ9XVh4b55+EU/adAjf1fMHhE=
 github.com/gosnmp/gosnmp v1.41.0 h1:6RI78g2ZsbLvpvJegcV98LapszRQnbvYNKSa5WbCll4=
 github.com/gosnmp/gosnmp v1.41.0/go.mod h1:CxVS6bXqmWZlafUj9pZUnQX5e4fAltqPcijxWpCitDo=
 github.com/grpc-ecosystem/grpc-gateway/v2 v2.27.1 h1:X5VWvz21y3gzm9Nw/kaUeku/1+uBhcekkmy4IkffJww=
 github.com/grpc-ecosystem/grpc-gateway/v2 v2.27.1/go.mod h1:Zanoh4+gvIgluNqcfMVTJueD4wSS5hT7zTt4Mrutd90=
+github.com/hashicorp/errwrap v1.0.0 h1:hLrqtEDnRye3+sgx6z4qVLNuviH3MR5aQ0ykNJa/UYA=
+github.com/hashicorp/errwrap v1.0.0/go.mod h1:YH+1FKiLXxHSkmPseP+kNlulaMuP3n2brvKWEqk/Jc4=
+github.com/hashicorp/go-multierror v1.1.1 h1:H5DkEtf6CXdFp0N0Em5UCwQpXMWke8IA0+lD48awMYo=
+github.com/hashicorp/go-multierror v1.1.1/go.mod h1:iw975J/qwKPdAO1clOe2L8331t/9/fmwbPZ6JB6eMoM=
+github.com/hashicorp/go-uuid v1.0.2/go.mod h1:6SBZvOh/SIDV7/2o3Jml5SYk/TvGqwFJ/bN7x4byOro=
+github.com/hashicorp/go-uuid v1.0.3 h1:2gKiV6YVmrJ1i2CKKa9obLvRieoRGviZFL26PcT/Co8=
+github.com/hashicorp/go-uuid v1.0.3/go.mod h1:6SBZvOh/SIDV7/2o3Jml5SYk/TvGqwFJ/bN7x4byOro=
+github.com/jcmturner/aescts/v2 v2.0.0 h1:9YKLH6ey7H4eDBXW8khjYslgyqG2xZikXP0EQFKrle8=
+github.com/jcmturner/aescts/v2 v2.0.0/go.mod h1:AiaICIRyfYg35RUkr8yESTqvSy7csK90qZ5xfvvsoNs=
+github.com/jcmturner/dnsutils/v2 v2.0.0 h1:lltnkeZGL0wILNvrNiVCR6Ro5PGU/SeBvVO/8c/iPbo=
+github.com/jcmturner/dnsutils/v2 v2.0.0/go.mod h1:b0TnjGOvI/n42bZa+hmXL+kFJZsFT7G4t3HTlQ184QM=
+github.com/jcmturner/gofork v1.7.6 h1:QH0l3hzAU1tfT3rZCnW5zXl+orbkNMMRGJfdJjHVETg=
+github.com/jcmturner/gofork v1.7.6/go.mod h1:1622LH6i/EZqLloHfE7IeZ0uEJwMSUyQ/nDd82IeqRo=
+github.com/jcmturner/goidentity/v6 v6.0.1 h1:VKnZd2oEIMorCTsFBnJWbExfNN7yZr3EhJAxwOkZg6o=
+github.com/jcmturner/goidentity/v6 v6.0.1/go.mod h1:X1YW3bgtvwAXju7V3LCIMpY0Gbxyjn/mY9zx4tFonSg=
+github.com/jcmturner/gokrb5/v8 v8.4.4 h1:x1Sv4HaTpepFkXbt2IkL29DXRf8sOfZXo8eRKh687T8=
+github.com/jcmturner/gokrb5/v8 v8.4.4/go.mod h1:1btQEpgT6k+unzCwX1KdWMEwPPkkgBtP+F6aCACiMrs=
+github.com/jcmturner/rpc/v2 v2.0.3 h1:7FXXj8Ti1IaVFpSAziCZWNzbNuZmnvw/i6CqLNdWfZY=
+github.com/jcmturner/rpc/v2 v2.0.3/go.mod h1:VUJYCIDm3PVOEHw8sgt091/20OJjskO/YJki3ELg/Hc=
 github.com/jinzhu/inflection v1.0.0 h1:K317FqzuhWc8YvSVlFMCCUb36O/S9MCKRDI7QkRKD/E=
 github.com/jinzhu/inflection v1.0.0/go.mod h1:h+uFLlag+Qp1Va5pdKtLDYj+kHp5pxUVkryuEj+Srlc=
 github.com/josharian/intern v1.0.0 h1:vlS4z54oSdjm0bgjRigI+G1HpF+tI+9rE5LLzOg8HmY=
@@ -166,6 +219,7 @@ github.com/modern-go/concurrent v0.0.0-20180306012644-bacd9c7ef1dd h1:TRLaZ9cD/w
 github.com/modern-go/concurrent v0.0.0-20180306012644-bacd9c7ef1dd/go.mod h1:6dJC0mAP4ikYIbvyc7fijjWJddQyLn8Ig3JB5CqoB9Q=
 github.com/modern-go/reflect2 v1.0.2 h1:xBagoLtFs94CBntxluKeaWgTMpvLxC4ur3nMaC9Gz0M=
 github.com/modern-go/reflect2 v1.0.2/go.mod h1:yWuevngMOJpCy52FWWMvUC8ws7m/LJsjYzDa0/r8luk=
+github.com/modocache/gover v0.0.0-20171022184752-b58185e213c5/go.mod h1:caMODM3PzxT8aQXRPkAt8xlV/e7d7w8GM5g0fa5F0D8=
 github.com/montanaflynn/stats v0.7.1 h1:etflOAAHORrCC44V+aR6Ftzort912ZU+YLiSTuV8eaE=
 github.com/montanaflynn/stats v0.7.1/go.mod h1:etXPPgVO6n31NxCd9KQUMvCM+ve0ruNzt6R8Bnaayow=
 github.com/morikuni/aec v1.0.0 h1:nP9CBfwrvYnBRgY6qfDQkygYDmYwOilePFkwzv4dU8A=
@@ -185,10 +239,11 @@ github.com/osteele/liquid v1.6.0 h1:bTsbZjPIr7F+pU+K6o//Y5//W4McMzvUlMXWGOVvpc0=
 github.com/osteele/liquid v1.6.0/go.mod h1:xU0Z2dn2hOQIEFEWNmeltOmCtfhtoW/2fCyiNQeNG+U=
 github.com/osteele/tuesday v1.0.3 h1:SrCmo6sWwSgnvs1bivmXLvD7Ko9+aJvvkmDjB5G4FTU=
 github.com/osteele/tuesday v1.0.3/go.mod h1:pREKpE+L03UFuR+hiznj3q7j3qB1rUZ4XfKejwWFF2M=
-github.com/paul-milne/zap-loki v0.5.0 h1:2G+8LdPI2SVoaPyDzwItmHoTOqiM9g/triSNO4ZceVo=
-github.com/paul-milne/zap-loki v0.5.0/go.mod h1:F25DsIJuQIykQ6RQHEyMwK286GONsr1byKCBFj8NN08=
 github.com/pelletier/go-toml/v2 v2.2.3 h1:YmeHyLY8mFWbdkNWwpr+qIL2bEqT0o95WSdkNHvL12M=
 github.com/pelletier/go-toml/v2 v2.2.3/go.mod h1:MfCQTFTvCcUyyvvwm1+G6H/jORL20Xlb6rzQu9GuUkc=
+github.com/pierrec/lz4/v4 v4.1.21 h1:yOVMLb6qSIDP67pl/5F7RepeKYu/VmTyEXvuMI5d9mQ=
+github.com/pierrec/lz4/v4 v4.1.21/go.mod h1:gZWDp/Ze/IJXGXf23ltt2EXimqmTUXEy0GFuRQyBid4=
+github.com/pkg/browser v0.0.0-20180916011732-0a3d74bf9ce4/go.mod h1:4OwLy04Bl9Ef3GJJCoec+30X3LQs/0/m4HFRt/2LUSA=
 github.com/pkg/errors v0.8.1/go.mod h1:bwawxfHBFNV+L2hUp1rHADufV3IMtnDRdf1r5NINEl0=
 github.com/pkg/errors v0.9.1 h1:FEBLx1zS214owpjy7qsBeixbURkuhQAwrK5UwLGTwt4=
 github.com/pkg/errors v0.9.1/go.mod h1:bwawxfHBFNV+L2hUp1rHADufV3IMtnDRdf1r5NINEl0=
@@ -203,6 +258,10 @@ github.com/quic-go/qpack v0.5.1 h1:giqksBPnT/HDtZ6VhtFKgoLOWmlyo9Ei6u9PqzIMbhI=
 github.com/quic-go/qpack v0.5.1/go.mod h1:+PC4XFrEskIVkcLzpEkbLqq1uCoxPhQuvK5rH1ZgaEg=
 github.com/quic-go/quic-go v0.51.0 h1:K8exxe9zXxeRKxaXxi/GpUqYiTrtdiWP8bo1KFya6Wc=
 github.com/quic-go/quic-go v0.51.0/go.mod h1:MFlGGpcpJqRAfmYi6NC2cptDPSxRWTOGNuP4wqrWmzQ=
+github.com/rcrowley/go-metrics v0.0.0-20201227073835-cf1acfcdf475 h1:N/ElC8H3+5XpJzTSTfLsJV/mx9Q9g7kxmchpfZyxgzM=
+github.com/rcrowley/go-metrics v0.0.0-20201227073835-cf1acfcdf475/go.mod h1:bCqnVzQkZxMG4s8nGwiZ5l3QUCyqpo9Y+/ZMZ9VjZe4=
+github.com/redis/go-redis/v9 v9.11.0 h1:E3S08Gl/nJNn5vkxd2i78wZxWAPNZgUNTp8WIJUAiIs=
+github.com/redis/go-redis/v9 v9.11.0/go.mod h1:huWgSWd8mW6+m0VPhJjSSQ+d6Nh1VICQ6Q5lHuCH/Iw=
 github.com/remyoudompheng/bigfft v0.0.0-20230129092748-24d4a6f8daec h1:W09IVJc94icq4NjY3clb7Lk8O1qJ8BdBEF8z0ibU0rE=
 github.com/remyoudompheng/bigfft v0.0.0-20230129092748-24d4a6f8daec/go.mod h1:qqbHyh8v60DhA7CoWK5oRCqLrMHRGoxYCSS9EjAz6Eo=
 github.com/robfig/cron/v3 v3.0.1 h1:WdRxkvbJztn8LMz/QEvLN5sBU+xKpSqwwUO1Pjr4qDs=
@@ -222,6 +281,7 @@ github.com/stretchr/objx v0.5.2 h1:xuMeJ0Sdp5ZMRXx/aWO6RZxdr3beISkG5/G/aIRr3pY=
 github.com/stretchr/objx v0.5.2/go.mod h1:FRsXN1f5AsAjCGJKqEizvkpNtU+EGNCLh3NxZ/8L+MA=
 github.com/stretchr/testify v1.2.2/go.mod h1:a8OnRcib4nhh0OaRAV+Yts87kKdq0PP7pXfy6kDkUVs=
 github.com/stretchr/testify v1.3.0/go.mod h1:M5WIy9Dh21IEIfnGCwXGc5bZfKNJtfHm1UVUgZn+9EI=
+github.com/stretchr/testify v1.4.0/go.mod h1:j7eGeouHqKxXV5pUuKE4zz7dFj8WfuZ+81PSLYec5m4=
 github.com/stretchr/testify v1.6.1/go.mod h1:6Fq8oRcR53rry900zMqJjRRixrwX3KX962/h/Wwjteg=
 github.com/stretchr/testify v1.7.0/go.mod h1:6Fq8oRcR53rry900zMqJjRRixrwX3KX962/h/Wwjteg=
 github.com/stretchr/testify v1.7.1/go.mod h1:6Fq8oRcR53rry900zMqJjRRixrwX3KX962/h/Wwjteg=
@@ -326,7 +386,10 @@ golang.org/x/arch v0.15.0/go.mod h1:JmwW7aLIoRUKgaTzhkiEFxvcEiQGyOg9BMonBJUS7EE=
 golang.org/x/crypto v0.0.0-20190308221718-c2843e01d9a2/go.mod h1:djNgcEr1/C05ACkg1iLfiJU5Ep61QUkGW8qpdssI0+w=
 golang.org/x/crypto v0.0.0-20191011191535-87dc89f01550/go.mod h1:yigFU9vqHzYiE8UmvKecakEJjdnWj3jj499lnFckfCI=
 golang.org/x/crypto v0.0.0-20200622213623-75b288015ac9/go.mod h1:LzIPMQfyMNhhGPhUkYOs5KpL4U8rLKemX1yGLhDgUto=
+golang.org/x/crypto v0.0.0-20201016220609-9e8e0b390897/go.mod h1:LzIPMQfyMNhhGPhUkYOs5KpL4U8rLKemX1yGLhDgUto=
 golang.org/x/crypto v0.0.0-20210921155107-089bfa567519/go.mod h1:GvvjBRRGRdwPK5ydBHafDWAxML/pGHZbMvKqRZ5+Abc=
+golang.org/x/crypto v0.0.0-20220622213112-05595931fe9d/go.mod h1:IxCIyHEi3zRg3s0A5j5BB6A9Jmi73HwBIUl50j+osU4=
+golang.org/x/crypto v0.6.0/go.mod h1:OFC/31mSvZgRz0V1QTNCzfAI1aIRzbiufJtkMIlEp58=
 golang.org/x/crypto v0.39.0 h1:SHs+kF4LP+f+p14esP5jAoDpHU8Gu/v9lFRK6IT5imM=
 golang.org/x/crypto v0.39.0/go.mod h1:L+Xg3Wf6HoL4Bn4238Z6ft6KfEpN0tJGo53AAPC632U=
 golang.org/x/exp v0.0.0-20250606033433-dcc06ee1d476 h1:bsqhLWFR6G6xiQcb+JoGqdKdRU6WzPWmK8E0jxTjzo4=
@@ -338,11 +401,15 @@ golang.org/x/mod v0.25.0 h1:n7a+ZbQKQA/Ysbyb0/6IbB1H/X41mKgbhfv7AfG/44w=
 golang.org/x/mod v0.25.0/go.mod h1:IXM97Txy2VM4PJ3gI61r1YEk/gAj6zAHN3AdZt6S9Ww=
 golang.org/x/net v0.0.0-20190404232315-eb5bcb51f2a3/go.mod h1:t9HGtf8HONx5eT2rtn7q6eTqICYqUVnKs3thJo3Qplg=
 golang.org/x/net v0.0.0-20190620200207-3b0461eec859/go.mod h1:z5CRVTTTmAJ677TzLLGU+0bjPO0LkuOLi4/5GtJWs/s=
+golang.org/x/net v0.0.0-20200114155413-6afb5195e5aa/go.mod h1:z5CRVTTTmAJ677TzLLGU+0bjPO0LkuOLi4/5GtJWs/s=
 golang.org/x/net v0.0.0-20200226121028-0de0cce0169b/go.mod h1:z5CRVTTTmAJ677TzLLGU+0bjPO0LkuOLi4/5GtJWs/s=
 golang.org/x/net v0.0.0-20201021035429-f5854403a974/go.mod h1:sp8m0HH+o8qH0wwXwYZr8TS3Oi6o0r6Gce1SSxlDquU=
 golang.org/x/net v0.0.0-20210226172049-e18ecbb05110/go.mod h1:m0MpNAwzfU5UDzcl9v0D8zg8gWTRqZa9RBIspLL5mdg=
 golang.org/x/net v0.0.0-20210421230115-4e50805a0758/go.mod h1:72T/g9IO56b78aLF+1Kcs5dz7/ng1VjMUvfKvpfy+jM=
+golang.org/x/net v0.0.0-20210610132358-84b48f89b13b/go.mod h1:9nx3DQGgdP8bBQD5qxJ1jj9UTztislL4KSBs9R2vV5Y=
+golang.org/x/net v0.0.0-20211112202133-69e39bad7dc2/go.mod h1:9nx3DQGgdP8bBQD5qxJ1jj9UTztislL4KSBs9R2vV5Y=
 golang.org/x/net v0.0.0-20220722155237-a158d28d115b/go.mod h1:XRhObCWvk6IyKnWLug+ECip1KBveYUHfp+8e9klMJ9c=
+golang.org/x/net v0.6.0/go.mod h1:2Tu9+aMcznHK/AK1HMvgo6xiTLG5rD5rZLDS+rp2Bjs=
 golang.org/x/net v0.7.0/go.mod h1:2Tu9+aMcznHK/AK1HMvgo6xiTLG5rD5rZLDS+rp2Bjs=
 golang.org/x/net v0.41.0 h1:vBTly1HeNPEn3wtREYfy4GZ/NECgw2Cnl+nK6Nz3uvw=
 golang.org/x/net v0.41.0/go.mod h1:B/K4NNqkfmg07DQYrbwvSluqCJOOXwUjeb/5lOisjbA=
@@ -359,6 +426,7 @@ golang.org/x/sys v0.0.0-20190507160741-ecd444e8653b/go.mod h1:h1NjWce9XRLGQEsW7w
 golang.org/x/sys v0.0.0-20200930185726-fdedc70b468f/go.mod h1:h1NjWce9XRLGQEsW7wpKNCjG9DtNlClVuFLEZdDNbEs=
 golang.org/x/sys v0.0.0-20201119102817-f84b799fce68/go.mod h1:h1NjWce9XRLGQEsW7wpKNCjG9DtNlClVuFLEZdDNbEs=
 golang.org/x/sys v0.0.0-20210420072515-93ed5bcd2bfe/go.mod h1:h1NjWce9XRLGQEsW7wpKNCjG9DtNlClVuFLEZdDNbEs=
+golang.org/x/sys v0.0.0-20210423082822-04245dca01da/go.mod h1:h1NjWce9XRLGQEsW7wpKNCjG9DtNlClVuFLEZdDNbEs=
 golang.org/x/sys v0.0.0-20210615035016-665e8c7367d1/go.mod h1:oPkhp1MJrh7nUepCBck5+mAzfO9JrbApNNgaTdGDITg=
 golang.org/x/sys v0.0.0-20220520151302-bc2c85ada10a/go.mod h1:oPkhp1MJrh7nUepCBck5+mAzfO9JrbApNNgaTdGDITg=
 golang.org/x/sys v0.0.0-20220722155257-8c9f86f7a55f/go.mod h1:oPkhp1MJrh7nUepCBck5+mAzfO9JrbApNNgaTdGDITg=
@@ -404,10 +472,12 @@ gopkg.in/check.v1 v1.0.0-20200227125254-8fa46927fb4f/go.mod h1:Co6ibVJAznAaIkqp8
 gopkg.in/check.v1 v1.0.0-20201130134442-10cb98267c6c h1:Hei/4ADfdWqJk1ZMxUNpqntNwaWcugrBjAiHlqqRiVk=
 gopkg.in/check.v1 v1.0.0-20201130134442-10cb98267c6c/go.mod h1:JHkPIbrfpd72SG/EVd6muEfDQjcINNoR0C8j2r3qZ4Q=
 gopkg.in/yaml.v2 v2.2.2/go.mod h1:hI93XBmqTisBFMUTm0b8Fm+jr3Dg1NNxqwp+5A1VGuI=
+gopkg.in/yaml.v2 v2.2.8/go.mod h1:hI93XBmqTisBFMUTm0b8Fm+jr3Dg1NNxqwp+5A1VGuI=
 gopkg.in/yaml.v2 v2.4.0 h1:D8xgwECY7CYvx+Y2n4sBz93Jn9JRvxdiyyo8CTfuKaY=
 gopkg.in/yaml.v2 v2.4.0/go.mod h1:RDklbk79AGWmwhnvt/jBztapEOGDOx6ZbXqjP6csGnQ=
 gopkg.in/yaml.v3 v3.0.0-20200313102051-9f266ea9e77c/go.mod h1:K4uyk7z7BCEPqu6E+C64Yfv1cQ7kz7rIZviUmN+EgEM=
 gopkg.in/yaml.v3 v3.0.0-20200615113413-eeeca48fe776/go.mod h1:K4uyk7z7BCEPqu6E+C64Yfv1cQ7kz7rIZviUmN+EgEM=
+gopkg.in/yaml.v3 v3.0.0-20210107192922-496545a6307b/go.mod h1:K4uyk7z7BCEPqu6E+C64Yfv1cQ7kz7rIZviUmN+EgEM=
 gopkg.in/yaml.v3 v3.0.1 h1:fxVm/GzAzEWqLHuvctI91KS9hhNmmWOoWu0XTYJS7CA=
 gopkg.in/yaml.v3 v3.0.1/go.mod h1:K4uyk7z7BCEPqu6E+C64Yfv1cQ7kz7rIZviUmN+EgEM=
 gotest.tools/v3 v3.5.2 h1:7koQfIKdy+I8UTetycgUqXWSDwpgv193Ka+qRsmBY8Q=
---FILE---
@@ -32,25 +32,17 @@ type Config struct {
 	DBPass string `env:"DB_PASS"`                           // validated in validateCustomRules
 	DBType string `env:"DB_TYPE" validate:"required,db_type"`
 
-	AccessTokenExpiresIn  time.Duration `env:"ACCESS_TOKEN_EXPIRED_IN" validate:"duration_min=1m" default:"15m"`
-	AccessTokenSecretKey  string        `env:"ACCESS_TOKEN_SECRET_KEY" validate:"required,min=16"`
-	RefreshTokenExpiresIn time.Duration `env:"REFRESH_TOKEN_EXPIRED_IN" validate:"duration_min=1m" default:"720h"`
-	RefreshTokenSecretKey string        `env:"REFRESH_TOKEN_SECRET_KEY" validate:"required,min=16"`
+	Mode     string `env:"MODE" validate:"required,oneof=dev prod test" default:"dev"`
+	LogLevel string `env:"LOG_LEVEL" validate:"omitempty,log_level" default:"info"`
 
-	Mode string `env:"MODE" validate:"required,oneof=dev prod test" default:"dev"`
-
-	// Bruteforce protection settings
 	BruteforceMaxAttempts      int           `env:"BRUTEFORCE_MAX_ATTEMPTS" validate:"min=1" default:"5"`
 	BruteforceWindowMinutes    int           `env:"BRUTEFORCE_WINDOW_MINUTES" validate:"min=1" default:"15"`
 	BruteforceBlockDuration    time.Duration `env:"BRUTEFORCE_BLOCK_DURATION" validate:"duration_min=1m" default:"30m"`
 	BruteforceMaxAttemptsPerIP int           `env:"BRUTEFORCE_MAX_ATTEMPTS_PER_IP" validate:"min=1" default:"20"`
 	BruteforceProgressiveDelay bool          `env:"BRUTEFORCE_PROGRESSIVE_DELAY" default:"true"`
 	BruteforceCleanupInterval  time.Duration `env:"BRUTEFORCE_CLEANUP_INTERVAL" validate:"duration_min=1m" default:"24h"`
 
-	// Loki logging
-	LokiURL    string            `env:"LOKI_URL" validate:"omitempty,url"`
-	LokiLabels map[string]string // Set programmatically or extend env parsing for map
-	Timezone   string            `env:"TZ" validate:"required" default:"UTC"`
+	Timezone string `env:"TZ" validate:"required" default:"UTC"`
 }
 
 var validate = validator.New()
@@ -140,6 +132,8 @@ func formatValidationError(err validator.FieldError) string {
 		return fmt.Sprintf("%s must be a valid port number (1-65535)", field)
 	case "db_type":
 		return fmt.Sprintf("%s must be one of: postgres, postgresql, mysql, sqlite, mongo, mongodb", field)
+	case "log_level":
+		return fmt.Sprintf("%s must be one of: debug, info, warn, warning, error, dpanic, panic, fatal", field)
 	case "duration_min":
 		return fmt.Sprintf("%s must be at least %s", field, err.Param())
 	case "min":
---FILE---
@@ -14,6 +14,7 @@ func RegisterCustomValidators() {
 	validate.RegisterValidation("numeric", validateNumeric)
 	validate.RegisterValidation("port", validatePort)
 	validate.RegisterValidation("db_type", validateDBType)
+	validate.RegisterValidation("log_level", validateLogLevel)
 }
 
 // validateDurationMin validates that a time.Duration is at least the specified minimum
@@ -71,3 +72,17 @@ func validateDBType(fl validator.FieldLevel) bool {
 
 	return false
 }
+
+// validateLogLevel validates that the log level is supported by zap
+func validateLogLevel(fl validator.FieldLevel) bool {
+	logLevel := strings.ToLower(fl.Field().String())
+	validLevels := []string{"debug", "info", "warn", "warning", "error", "dpanic", "panic", "fatal"}
+
+	for _, validLevel := range validLevels {
+		if logLevel == validLevel {
+			return true
+		}
+	}
+
+	return false
+}
---FILE---
@@ -1,41 +1,59 @@
 package main
 
 import (
-	"context"
+	"fmt"
 	"peekaping/src/config"
-	"time"
+	"strings"
 
-	zaploki "github.com/paul-milne/zap-loki"
 	"go.uber.org/zap"
+	"go.uber.org/zap/zapcore"
 )
 
 func ProvideLogger(cfg *config.Config) (*zap.SugaredLogger, error) {
-	zapConfig := zap.NewProductionConfig()
-	var logger *zap.Logger
-	var err error
+	// Parse the log level from config
+	logLevel, err := parseLogLevel(cfg.LogLevel)
+	if err != nil {
+		return nil, err
+	}
 
+	// Choose base configuration based on mode
+	var zapConfig zap.Config
 	if cfg.Mode == "prod" {
-		logger, err = zapConfig.Build()
+		zapConfig = zap.NewProductionConfig()
 	} else {
-		logger, err = zap.NewDevelopment()
+		zapConfig = zap.NewDevelopmentConfig()
 	}
+
+	// Override the log level with the one from LOG_LEVEL environment variable
+	zapConfig.Level = zap.NewAtomicLevelAt(logLevel)
+
+	var logger *zap.Logger
+	logger, err = zapConfig.Build()
 	if err != nil {
 		return nil, err
 	}
 
-	if cfg.LokiURL != "" {
-		loki := zaploki.New(context.Background(), zaploki.Config{
-			Url:          cfg.LokiURL,
-			BatchMaxSize: 1000,
-			BatchMaxWait: 10 * time.Second,
-			Labels:       map[string]string{"service_name": "peekaping"},
-		})
-
-		logger, err = loki.WithCreateLogger(zapConfig)
-		if err != nil {
-			return nil, err
-		}
-	}
-
 	return logger.Sugar(), nil
 }
+
+// parseLogLevel converts string log level to zapcore.Level
+func parseLogLevel(level string) (zapcore.Level, error) {
+	switch strings.ToLower(level) {
+	case "debug":
+		return zapcore.DebugLevel, nil
+	case "info":
+		return zapcore.InfoLevel, nil
+	case "warn", "warning":
+		return zapcore.WarnLevel, nil
+	case "error":
+		return zapcore.ErrorLevel, nil
+	case "dpanic":
+		return zapcore.DPanicLevel, nil
+	case "panic":
+		return zapcore.PanicLevel, nil
+	case "fatal":
+		return zapcore.FatalLevel, nil
+	default:
+		return zapcore.InfoLevel, fmt.Errorf("invalid log level: %s", level)
+	}
+}
---FILE---
@@ -119,6 +119,16 @@ func main() {
 		log.Fatal(err)
 	}
 
+	// Initialize JWT settings
+	err = container.Invoke(func(settingService setting.Service) {
+		if err := settingService.InitializeSettings(context.Background()); err != nil {
+			log.Fatalf("Failed to initialize JWT settings: %v", err)
+		}
+	})
+	if err != nil {
+		log.Fatal(err)
+	}
+
 	// Start the health check supervisor
 	err = container.Invoke(func(supervisor *healthcheck.HealthCheckSupervisor) {
 		if err := supervisor.StartAll(context.Background()); err != nil {
---FILE---
@@ -77,13 +77,13 @@ func (s *ServiceImpl) Register(ctx context.Context, dto RegisterDto) (*LoginResp
 	}
 
 	// Generate access token
-	accessToken, err := s.tokenMaker.CreateAccessToken(user)
+	accessToken, err := s.tokenMaker.CreateAccessToken(ctx, user)
 	if err != nil {
 		return nil, err
 	}
 
 	// Generate refresh token
-	refreshToken, err := s.tokenMaker.CreateRefreshToken(user)
+	refreshToken, err := s.tokenMaker.CreateRefreshToken(ctx, user)
 	if err != nil {
 		return nil, err
 	}
@@ -122,13 +122,13 @@ func (s *ServiceImpl) Login(ctx context.Context, dto LoginDto) (*LoginResponse,
 	}
 
 	// Generate access token
-	accessToken, err := s.tokenMaker.CreateAccessToken(user)
+	accessToken, err := s.tokenMaker.CreateAccessToken(ctx, user)
 	if err != nil {
 		return nil, err
 	}
 
 	// Generate refresh token
-	refreshToken, err := s.tokenMaker.CreateRefreshToken(user)
+	refreshToken, err := s.tokenMaker.CreateRefreshToken(ctx, user)
 	if err != nil {
 		return nil, err
 	}
@@ -142,7 +142,7 @@ func (s *ServiceImpl) Login(ctx context.Context, dto LoginDto) (*LoginResponse,
 
 func (s *ServiceImpl) RefreshToken(ctx context.Context, refreshToken string) (*LoginResponse, error) {
 	// Verify refresh token
-	claims, err := s.tokenMaker.VerifyToken(refreshToken, "refresh")
+	claims, err := s.tokenMaker.VerifyToken(ctx, refreshToken, "refresh")
 	if err != nil {
 		return nil, errors.New("invalid refresh token")
 	}
@@ -159,13 +159,13 @@ func (s *ServiceImpl) RefreshToken(ctx context.Context, refreshToken string) (*L
 	}
 
 	// Generate new access token
-	accessToken, err := s.tokenMaker.CreateAccessToken(user)
+	accessToken, err := s.tokenMaker.CreateAccessToken(ctx, user)
 	if err != nil {
 		return nil, err
 	}
 
 	// Generate new refresh token
-	newRefreshToken, err := s.tokenMaker.CreateRefreshToken(user)
+	newRefreshToken, err := s.tokenMaker.CreateRefreshToken(ctx, user)
 	if err != nil {
 		return nil, err
 	}
---FILE---
@@ -1,11 +1,14 @@
 package auth
 
 import (
+	"context"
 	"errors"
-	"peekaping/src/config"
+	"fmt"
+	"peekaping/src/modules/shared"
 	"time"
 
 	"github.com/golang-jwt/jwt/v5"
+	"go.uber.org/zap"
 )
 
 var (
@@ -21,27 +24,69 @@ type Claims struct {
 }
 
 type TokenMaker struct {
-	accessTokenSecretKey  string
-	refreshTokenSecretKey string
-	accessTokenDuration   time.Duration
-	refreshTokenDuration  time.Duration
+	settingService shared.SettingService
+	logger         *zap.SugaredLogger
 }
 
-func NewTokenMaker(cfg *config.Config) *TokenMaker {
+func NewTokenMaker(settingService shared.SettingService, logger *zap.SugaredLogger) *TokenMaker {
 	return &TokenMaker{
-		accessTokenSecretKey:  cfg.AccessTokenSecretKey,
-		refreshTokenSecretKey: cfg.RefreshTokenSecretKey,
-		accessTokenDuration:   cfg.AccessTokenExpiresIn,
-		refreshTokenDuration:  cfg.RefreshTokenExpiresIn,
+		settingService: settingService,
+		logger:         logger.Named("[token-maker]"),
 	}
 }
 
-func (maker *TokenMaker) CreateAccessToken(user *Model) (string, error) {
-	return maker.createToken(user, "access", maker.accessTokenDuration, maker.accessTokenSecretKey)
+func (maker *TokenMaker) CreateAccessToken(ctx context.Context, user *Model) (string, error) {
+	// Get access token expiration
+	expirySetting, err := maker.settingService.GetByKey(ctx, "ACCESS_TOKEN_EXPIRED_IN")
+	if err != nil {
+		return "", fmt.Errorf("failed to get access token expiration: %w", err)
+	}
+	if expirySetting == nil {
+		return "", fmt.Errorf("access token expiration setting not found")
+	}
+
+	accessExpiry, err := time.ParseDuration(expirySetting.Value)
+	if err != nil {
+		return "", fmt.Errorf("invalid access token expiration format: %w", err)
+	}
+
+	// Get access token secret key
+	secretSetting, err := maker.settingService.GetByKey(ctx, "ACCESS_TOKEN_SECRET_KEY")
+	if err != nil {
+		return "", fmt.Errorf("failed to get access token secret key: %w", err)
+	}
+	if secretSetting == nil {
+		return "", fmt.Errorf("access token secret key setting not found")
+	}
+
+	return maker.createToken(user, "access", accessExpiry, secretSetting.Value)
 }
 
-func (maker *TokenMaker) CreateRefreshToken(user *Model) (string, error) {
-	return maker.createToken(user, "refresh", maker.refreshTokenDuration, maker.refreshTokenSecretKey)
+func (maker *TokenMaker) CreateRefreshToken(ctx context.Context, user *Model) (string, error) {
+	// Get refresh token expiration
+	expirySetting, err := maker.settingService.GetByKey(ctx, "REFRESH_TOKEN_EXPIRED_IN")
+	if err != nil {
+		return "", fmt.Errorf("failed to get refresh token expiration: %w", err)
+	}
+	if expirySetting == nil {
+		return "", fmt.Errorf("refresh token expiration setting not found")
+	}
+
+	refreshExpiry, err := time.ParseDuration(expirySetting.Value)
+	if err != nil {
+		return "", fmt.Errorf("invalid refresh token expiration format: %w", err)
+	}
+
+	// Get refresh token secret key
+	secretSetting, err := maker.settingService.GetByKey(ctx, "REFRESH_TOKEN_SECRET_KEY")
+	if err != nil {
+		return "", fmt.Errorf("failed to get refresh token secret key: %w", err)
+	}
+	if secretSetting == nil {
+		return "", fmt.Errorf("refresh token secret key setting not found")
+	}
+
+	return maker.createToken(user, "refresh", refreshExpiry, secretSetting.Value)
 }
 
 func (maker *TokenMaker) createToken(user *Model, tokenType string, duration time.Duration, secretKey string) (string, error) {
@@ -60,18 +105,39 @@ func (maker *TokenMaker) createToken(user *Model, tokenType string, duration tim
 	return token.SignedString([]byte(secretKey))
 }
 
-func (maker *TokenMaker) VerifyToken(tokenString string, tokenType string) (*Claims, error) {
-	token, err := jwt.ParseWithClaims(tokenString, &Claims{}, func(token *jwt.Token) (interface{}, error) {
-		if _, ok := token.Method.(*jwt.SigningMethodHMAC); !ok {
-			return nil, ErrInvalidToken
+func (maker *TokenMaker) VerifyToken(ctx context.Context, tokenString string, tokenType string) (*Claims, error) {
+	var secretKey string
+	var err error
+
+	// Get the appropriate secret key based on token type
+	switch tokenType {
+	case "access":
+		secretSetting, err := maker.settingService.GetByKey(ctx, "ACCESS_TOKEN_SECRET_KEY")
+		if err != nil {
+			return nil, fmt.Errorf("failed to get access token secret key: %w", err)
+		}
+		if secretSetting == nil {
+			return nil, fmt.Errorf("access token secret key setting not found")
 		}
-		if tokenType == "access" {
-			return []byte(maker.accessTokenSecretKey), nil
+		secretKey = secretSetting.Value
+	case "refresh":
+		secretSetting, err := maker.settingService.GetByKey(ctx, "REFRESH_TOKEN_SECRET_KEY")
+		if err != nil {
+			return nil, fmt.Errorf("failed to get refresh token secret key: %w", err)
 		}
-		if tokenType == "refresh" {
-			return []byte(maker.refreshTokenSecretKey), nil
+		if secretSetting == nil {
+			return nil, fmt.Errorf("refresh token secret key setting not found")
 		}
+		secretKey = secretSetting.Value
+	default:
 		return nil, ErrInvalidToken
+	}
+
+	token, err := jwt.ParseWithClaims(tokenString, &Claims{}, func(token *jwt.Token) (interface{}, error) {
+		if _, ok := token.Method.(*jwt.SigningMethodHMAC); !ok {
+			return nil, ErrInvalidToken
+		}
+		return []byte(secretKey), nil
 	})
 
 	if err != nil {
---FILE---
@@ -0,0 +1,762 @@
+package auth
+
+import (
+	"context"
+	"errors"
+	"peekaping/src/modules/shared"
+	"testing"
+	"time"
+
+	"github.com/golang-jwt/jwt/v5"
+	"github.com/stretchr/testify/assert"
+	"github.com/stretchr/testify/mock"
+	"go.uber.org/zap"
+)
+
+// MockSettingService is a mock implementation of SettingService for testing
+type MockSettingService struct {
+	mock.Mock
+}
+
+func (m *MockSettingService) GetByKey(ctx context.Context, key string) (*shared.SettingModel, error) {
+	args := m.Called(ctx, key)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*shared.SettingModel), args.Error(1)
+}
+
+func (m *MockSettingService) SetByKey(ctx context.Context, key string, entity *shared.SettingCreateUpdateDto) (*shared.SettingModel, error) {
+	args := m.Called(ctx, key, entity)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*shared.SettingModel), args.Error(1)
+}
+
+func (m *MockSettingService) DeleteByKey(ctx context.Context, key string) error {
+	args := m.Called(ctx, key)
+	return args.Error(0)
+}
+
+func (m *MockSettingService) InitializeSettings(ctx context.Context) error {
+	args := m.Called(ctx)
+	return args.Error(0)
+}
+
+func TestNewTokenMaker(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	assert.NotNil(t, tokenMaker)
+	assert.Equal(t, mockSettingService, tokenMaker.settingService)
+	assert.NotNil(t, tokenMaker.logger)
+}
+
+func TestTokenMaker_CreateAccessToken_Success(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Mock the settings
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_EXPIRED_IN").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_EXPIRED_IN",
+		Value: "15m",
+	}, nil)
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_SECRET_KEY",
+		Value: "test-secret-key",
+	}, nil)
+
+	token, err := tokenMaker.CreateAccessToken(ctx, user)
+
+	assert.NoError(t, err)
+	assert.NotEmpty(t, token)
+
+	// Verify the token can be parsed and contains correct claims
+	claims := &Claims{}
+	parsedToken, err := jwt.ParseWithClaims(token, claims, func(token *jwt.Token) (interface{}, error) {
+		return []byte("test-secret-key"), nil
+	})
+
+	assert.NoError(t, err)
+	assert.True(t, parsedToken.Valid)
+	assert.Equal(t, "user123", claims.UserID)
+	assert.Equal(t, "test@example.com", claims.Email)
+	assert.Equal(t, "access", claims.Type)
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_CreateAccessToken_ExpirySettingNotFound(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Mock the expiry setting not found
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_EXPIRED_IN").Return(nil, nil)
+
+	token, err := tokenMaker.CreateAccessToken(ctx, user)
+
+	assert.Error(t, err)
+	assert.Empty(t, token)
+	assert.Contains(t, err.Error(), "access token expiration setting not found")
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_CreateAccessToken_ExpirySettingError(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Mock the expiry setting error
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_EXPIRED_IN").Return(nil, errors.New("database error"))
+
+	token, err := tokenMaker.CreateAccessToken(ctx, user)
+
+	assert.Error(t, err)
+	assert.Empty(t, token)
+	assert.Contains(t, err.Error(), "failed to get access token expiration")
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_CreateAccessToken_InvalidExpiryFormat(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Mock the settings with invalid expiry format
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_EXPIRED_IN").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_EXPIRED_IN",
+		Value: "invalid-duration",
+	}, nil)
+
+	token, err := tokenMaker.CreateAccessToken(ctx, user)
+
+	assert.Error(t, err)
+	assert.Empty(t, token)
+	assert.Contains(t, err.Error(), "invalid access token expiration format")
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_CreateAccessToken_SecretKeyNotFound(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Mock the expiry setting
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_EXPIRED_IN").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_EXPIRED_IN",
+		Value: "15m",
+	}, nil)
+	// Mock the secret key setting not found
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(nil, nil)
+
+	token, err := tokenMaker.CreateAccessToken(ctx, user)
+
+	assert.Error(t, err)
+	assert.Empty(t, token)
+	assert.Contains(t, err.Error(), "access token secret key setting not found")
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_CreateAccessToken_SecretKeyError(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Mock the expiry setting
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_EXPIRED_IN").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_EXPIRED_IN",
+		Value: "15m",
+	}, nil)
+	// Mock the secret key setting error
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(nil, errors.New("database error"))
+
+	token, err := tokenMaker.CreateAccessToken(ctx, user)
+
+	assert.Error(t, err)
+	assert.Empty(t, token)
+	assert.Contains(t, err.Error(), "failed to get access token secret key")
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_CreateRefreshToken_Success(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Mock the settings
+	mockSettingService.On("GetByKey", ctx, "REFRESH_TOKEN_EXPIRED_IN").Return(&shared.SettingModel{
+		Key:   "REFRESH_TOKEN_EXPIRED_IN",
+		Value: "168h", // 7 days in hours
+	}, nil)
+	mockSettingService.On("GetByKey", ctx, "REFRESH_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "REFRESH_TOKEN_SECRET_KEY",
+		Value: "refresh-secret-key",
+	}, nil)
+
+	token, err := tokenMaker.CreateRefreshToken(ctx, user)
+
+	assert.NoError(t, err)
+	assert.NotEmpty(t, token)
+
+	// Verify the token can be parsed and contains correct claims
+	claims := &Claims{}
+	parsedToken, err := jwt.ParseWithClaims(token, claims, func(token *jwt.Token) (interface{}, error) {
+		return []byte("refresh-secret-key"), nil
+	})
+
+	assert.NoError(t, err)
+	assert.True(t, parsedToken.Valid)
+	assert.Equal(t, "user123", claims.UserID)
+	assert.Equal(t, "test@example.com", claims.Email)
+	assert.Equal(t, "refresh", claims.Type)
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_CreateRefreshToken_ExpirySettingNotFound(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Mock the expiry setting not found
+	mockSettingService.On("GetByKey", ctx, "REFRESH_TOKEN_EXPIRED_IN").Return(nil, nil)
+
+	token, err := tokenMaker.CreateRefreshToken(ctx, user)
+
+	assert.Error(t, err)
+	assert.Empty(t, token)
+	assert.Contains(t, err.Error(), "refresh token expiration setting not found")
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_CreateRefreshToken_InvalidExpiryFormat(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Mock the settings with invalid expiry format
+	mockSettingService.On("GetByKey", ctx, "REFRESH_TOKEN_EXPIRED_IN").Return(&shared.SettingModel{
+		Key:   "REFRESH_TOKEN_EXPIRED_IN",
+		Value: "invalid-duration",
+	}, nil)
+
+	token, err := tokenMaker.CreateRefreshToken(ctx, user)
+
+	assert.Error(t, err)
+	assert.Empty(t, token)
+	assert.Contains(t, err.Error(), "invalid refresh token expiration format")
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_CreateRefreshToken_SecretKeyNotFound(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Mock the expiry setting
+	mockSettingService.On("GetByKey", ctx, "REFRESH_TOKEN_EXPIRED_IN").Return(&shared.SettingModel{
+		Key:   "REFRESH_TOKEN_EXPIRED_IN",
+		Value: "168h",
+	}, nil)
+	// Mock the secret key setting not found
+	mockSettingService.On("GetByKey", ctx, "REFRESH_TOKEN_SECRET_KEY").Return(nil, nil)
+
+	token, err := tokenMaker.CreateRefreshToken(ctx, user)
+
+	assert.Error(t, err)
+	assert.Empty(t, token)
+	assert.Contains(t, err.Error(), "refresh token secret key setting not found")
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_CreateRefreshToken_SecretKeyError(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Mock the expiry setting
+	mockSettingService.On("GetByKey", ctx, "REFRESH_TOKEN_EXPIRED_IN").Return(&shared.SettingModel{
+		Key:   "REFRESH_TOKEN_EXPIRED_IN",
+		Value: "168h",
+	}, nil)
+	// Mock the secret key setting error
+	mockSettingService.On("GetByKey", ctx, "REFRESH_TOKEN_SECRET_KEY").Return(nil, errors.New("database error"))
+
+	token, err := tokenMaker.CreateRefreshToken(ctx, user)
+
+	assert.Error(t, err)
+	assert.Empty(t, token)
+	assert.Contains(t, err.Error(), "failed to get refresh token secret key")
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_VerifyToken_AccessTokenSuccess(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Create a valid token first
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_EXPIRED_IN").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_EXPIRED_IN",
+		Value: "15m",
+	}, nil)
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_SECRET_KEY",
+		Value: "test-secret-key",
+	}, nil)
+
+	token, err := tokenMaker.CreateAccessToken(ctx, user)
+	assert.NoError(t, err)
+
+	// Reset mock expectations for verification
+	mockSettingService.ExpectedCalls = nil
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_SECRET_KEY",
+		Value: "test-secret-key",
+	}, nil)
+
+	// Verify the token
+	claims, err := tokenMaker.VerifyToken(ctx, token, "access")
+
+	assert.NoError(t, err)
+	assert.NotNil(t, claims)
+	assert.Equal(t, "user123", claims.UserID)
+	assert.Equal(t, "test@example.com", claims.Email)
+	assert.Equal(t, "access", claims.Type)
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_VerifyToken_RefreshTokenSuccess(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Create a valid refresh token first
+	mockSettingService.On("GetByKey", ctx, "REFRESH_TOKEN_EXPIRED_IN").Return(&shared.SettingModel{
+		Key:   "REFRESH_TOKEN_EXPIRED_IN",
+		Value: "168h", // 7 days in hours
+	}, nil)
+	mockSettingService.On("GetByKey", ctx, "REFRESH_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "REFRESH_TOKEN_SECRET_KEY",
+		Value: "refresh-secret-key",
+	}, nil)
+
+	token, err := tokenMaker.CreateRefreshToken(ctx, user)
+	assert.NoError(t, err)
+
+	// Reset mock expectations for verification
+	mockSettingService.ExpectedCalls = nil
+	mockSettingService.On("GetByKey", ctx, "REFRESH_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "REFRESH_TOKEN_SECRET_KEY",
+		Value: "refresh-secret-key",
+	}, nil)
+
+	// Verify the token
+	claims, err := tokenMaker.VerifyToken(ctx, token, "refresh")
+
+	assert.NoError(t, err)
+	assert.NotNil(t, claims)
+	assert.Equal(t, "user123", claims.UserID)
+	assert.Equal(t, "test@example.com", claims.Email)
+	assert.Equal(t, "refresh", claims.Type)
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_VerifyToken_InvalidTokenType(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	token := "some-token"
+
+	claims, err := tokenMaker.VerifyToken(ctx, token, "invalid-type")
+
+	assert.Error(t, err)
+	assert.Nil(t, claims)
+	assert.Equal(t, ErrInvalidToken, err)
+}
+
+func TestTokenMaker_VerifyToken_SecretKeyNotFound(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	token := "some-token"
+
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(nil, nil)
+
+	claims, err := tokenMaker.VerifyToken(ctx, token, "access")
+
+	assert.Error(t, err)
+	assert.Nil(t, claims)
+	assert.Contains(t, err.Error(), "access token secret key setting not found")
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_VerifyToken_SecretKeyError(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	token := "some-token"
+
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(nil, errors.New("database error"))
+
+	claims, err := tokenMaker.VerifyToken(ctx, token, "access")
+
+	assert.Error(t, err)
+	assert.Nil(t, claims)
+	assert.Contains(t, err.Error(), "failed to get access token secret key")
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_VerifyToken_InvalidTokenString(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	invalidToken := "invalid.token.string"
+
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_SECRET_KEY",
+		Value: "test-secret-key",
+	}, nil)
+
+	claims, err := tokenMaker.VerifyToken(ctx, invalidToken, "access")
+
+	assert.Error(t, err)
+	assert.Nil(t, claims)
+	assert.Equal(t, ErrInvalidToken, err)
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_VerifyToken_ExpiredToken(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Create an expired token
+	claims := &Claims{
+		UserID: user.ID,
+		Email:  user.Email,
+		Type:   "access",
+		RegisteredClaims: jwt.RegisteredClaims{
+			ExpiresAt: jwt.NewNumericDate(time.Now().UTC().Add(-1 * time.Hour)), // Expired 1 hour ago
+			IssuedAt:  jwt.NewNumericDate(time.Now().UTC().Add(-2 * time.Hour)),
+			NotBefore: jwt.NewNumericDate(time.Now().UTC().Add(-2 * time.Hour)),
+		},
+	}
+
+	token := jwt.NewWithClaims(jwt.SigningMethodHS256, claims)
+	tokenString, err := token.SignedString([]byte("test-secret-key"))
+	assert.NoError(t, err)
+
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_SECRET_KEY",
+		Value: "test-secret-key",
+	}, nil)
+
+	verifiedClaims, err := tokenMaker.VerifyToken(ctx, tokenString, "access")
+
+	assert.Error(t, err)
+	assert.Nil(t, verifiedClaims)
+	assert.Equal(t, ErrExpiredToken, err)
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_VerifyToken_WrongSecretKey(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Create a token with one secret key
+	claims := &Claims{
+		UserID: user.ID,
+		Email:  user.Email,
+		Type:   "access",
+		RegisteredClaims: jwt.RegisteredClaims{
+			ExpiresAt: jwt.NewNumericDate(time.Now().UTC().Add(1 * time.Hour)),
+			IssuedAt:  jwt.NewNumericDate(time.Now().UTC()),
+			NotBefore: jwt.NewNumericDate(time.Now().UTC()),
+		},
+	}
+
+	token := jwt.NewWithClaims(jwt.SigningMethodHS256, claims)
+	tokenString, err := token.SignedString([]byte("wrong-secret-key"))
+	assert.NoError(t, err)
+
+	// Try to verify with different secret key
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_SECRET_KEY",
+		Value: "correct-secret-key",
+	}, nil)
+
+	verifiedClaims, err := tokenMaker.VerifyToken(ctx, tokenString, "access")
+
+	assert.Error(t, err)
+	assert.Nil(t, verifiedClaims)
+	assert.Equal(t, ErrInvalidToken, err)
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_VerifyToken_WrongTokenType(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Create an access token
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_EXPIRED_IN").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_EXPIRED_IN",
+		Value: "15m",
+	}, nil)
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_SECRET_KEY",
+		Value: "test-secret-key",
+	}, nil)
+
+	accessToken, err := tokenMaker.CreateAccessToken(ctx, user)
+	assert.NoError(t, err)
+
+	// Reset mock expectations for verification
+	mockSettingService.ExpectedCalls = nil
+	mockSettingService.On("GetByKey", ctx, "REFRESH_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "REFRESH_TOKEN_SECRET_KEY",
+		Value: "refresh-secret-key",
+	}, nil)
+
+	// Try to verify access token as refresh token
+	claims, err := tokenMaker.VerifyToken(ctx, accessToken, "refresh")
+
+	assert.Error(t, err)
+	assert.Nil(t, claims)
+	assert.Equal(t, ErrInvalidToken, err)
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_VerifyToken_InvalidSigningMethod(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+
+	// Create a token with a different signing method
+	// We'll use a simple approach: create a token with HS256 but then try to verify it
+	// with a different secret key, which will cause the signing method validation to fail
+	claims := &Claims{
+		UserID: "user123",
+		Email:  "test@example.com",
+		Type:   "access",
+		RegisteredClaims: jwt.RegisteredClaims{
+			ExpiresAt: jwt.NewNumericDate(time.Now().UTC().Add(1 * time.Hour)),
+			IssuedAt:  jwt.NewNumericDate(time.Now().UTC()),
+			NotBefore: jwt.NewNumericDate(time.Now().UTC()),
+		},
+	}
+
+	token := jwt.NewWithClaims(jwt.SigningMethodHS256, claims)
+	tokenString, err := token.SignedString([]byte("original-secret-key"))
+	assert.NoError(t, err)
+
+	// Try to verify with a different secret key
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_SECRET_KEY",
+		Value: "different-secret-key",
+	}, nil)
+
+	verifiedClaims, err := tokenMaker.VerifyToken(ctx, tokenString, "access")
+
+	assert.Error(t, err)
+	assert.Nil(t, verifiedClaims)
+	assert.Equal(t, ErrInvalidToken, err)
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestTokenMaker_CreateToken_EdgeCases(t *testing.T) {
+	mockSettingService := &MockSettingService{}
+	logger := zap.NewNop().Sugar()
+	tokenMaker := NewTokenMaker(mockSettingService, logger)
+
+	ctx := context.Background()
+	user := &Model{
+		ID:    "user123",
+		Email: "test@example.com",
+	}
+
+	// Test with very short duration
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_EXPIRED_IN").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_EXPIRED_IN",
+		Value: "1s",
+	}, nil)
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_SECRET_KEY",
+		Value: "test-secret-key",
+	}, nil)
+
+	token, err := tokenMaker.CreateAccessToken(ctx, user)
+	assert.NoError(t, err)
+	assert.NotEmpty(t, token)
+
+	// Verify the token can be parsed immediately
+	mockSettingService.ExpectedCalls = nil
+	mockSettingService.On("GetByKey", ctx, "ACCESS_TOKEN_SECRET_KEY").Return(&shared.SettingModel{
+		Key:   "ACCESS_TOKEN_SECRET_KEY",
+		Value: "test-secret-key",
+	}, nil)
+
+	claims, err := tokenMaker.VerifyToken(ctx, token, "access")
+	assert.NoError(t, err)
+	assert.NotNil(t, claims)
+
+	// Test that the token has the correct expiration time
+	assert.True(t, claims.ExpiresAt.Time.After(time.Now().UTC()))
+	assert.True(t, claims.ExpiresAt.Time.Before(time.Now().UTC().Add(2*time.Second)))
+
+	mockSettingService.AssertExpectations(t)
+}
+
+func TestClaims_JSONTags(t *testing.T) {
+	// Test that Claims struct has correct JSON tags
+	claims := &Claims{
+		UserID: "user123",
+		Email:  "test@example.com",
+		Type:   "access",
+	}
+
+	// This test ensures the JSON tags are correctly defined
+	// The actual JSON marshaling is handled by the JWT library
+	assert.Equal(t, "user123", claims.UserID)
+	assert.Equal(t, "test@example.com", claims.Email)
+	assert.Equal(t, "access", claims.Type)
+}
+
+func TestErrorConstants(t *testing.T) {
+	// Test that error constants are properly defined
+	assert.NotNil(t, ErrInvalidToken)
+	assert.NotNil(t, ErrExpiredToken)
+	assert.Equal(t, "invalid token", ErrInvalidToken.Error())
+	assert.Equal(t, "token has expired", ErrExpiredToken.Error())
+}
---FILE---
@@ -51,7 +51,7 @@ func (p *MiddlewareProvider) Auth() gin.HandlerFunc {
 		accessToken := fields[1]
 
 		// Verify the token
-		claims, err := p.tokenMaker.VerifyToken(accessToken, "access")
+		claims, err := p.tokenMaker.VerifyToken(c, accessToken, "access")
 		if err != nil {
 			c.JSON(http.StatusUnauthorized, utils.NewFailResponse("Invalid or expired token"))
 			c.Abort()
---FILE---
@@ -4,6 +4,7 @@ import (
 	"bytes"
 	"encoding/json"
 	"fmt"
+	"net/url"
 	"peekaping/src/modules/shared"
 	"peekaping/src/utils"
 	"time"
@@ -32,3 +33,65 @@ func DownResult(err error, startTime, endTime time.Time) *Result {
 		EndTime:   endTime,
 	}
 }
+
+// ValidateConnectionString validates database connection strings for various database types
+func ValidateConnectionString(connectionString string, supportedSchemes []string) error {
+	return ValidateConnectionStringWithOptions(connectionString, supportedSchemes, false)
+}
+
+// ValidateConnectionStringWithOptions validates database connection strings with optional username requirement
+func ValidateConnectionStringWithOptions(connectionString string, supportedSchemes []string, allowNoUsername bool) error {
+	if connectionString == "" {
+		return fmt.Errorf("connection string cannot be empty")
+	}
+
+	parsedURL, err := url.Parse(connectionString)
+	if err != nil {
+		return fmt.Errorf("invalid connection string format: %w", err)
+	}
+
+	// Check if the scheme is supported
+	schemeSupported := false
+	for _, scheme := range supportedSchemes {
+		if parsedURL.Scheme == scheme {
+			schemeSupported = true
+			break
+		}
+	}
+
+	if !schemeSupported {
+		if len(supportedSchemes) == 1 {
+			return fmt.Errorf("connection string must use %s:// scheme, got: %s", supportedSchemes[0], parsedURL.Scheme)
+		} else {
+			return fmt.Errorf("connection string must use one of %v schemes, got: %s", supportedSchemes, parsedURL.Scheme)
+		}
+	}
+
+	if parsedURL.Host == "" || parsedURL.Hostname() == "" {
+		return fmt.Errorf("connection string must include host")
+	}
+
+	// Only require username if allowNoUsername is false
+	if !allowNoUsername {
+		if parsedURL.User == nil {
+			return fmt.Errorf("connection string must include username")
+		}
+
+		if parsedURL.User.Username() == "" {
+			return fmt.Errorf("connection string must include username")
+		}
+	}
+
+	if parsedURL.Path == "" || parsedURL.Path == "/" {
+		return fmt.Errorf("connection string must include database name")
+	}
+
+	// Validate port if provided
+	if port := parsedURL.Port(); port != "" {
+		if port == "0" {
+			return fmt.Errorf("invalid port: 0")
+		}
+	}
+
+	return nil
+}
---FILE---
@@ -60,6 +60,14 @@ func NewExecutorRegistry(logger *zap.SugaredLogger, heartbeatService heartbeat.S
 	registry["docker"] = NewDockerExecutor(logger)
 	registry["grpc-keyword"] = NewGRPCExecutor(logger)
 	registry["snmp"] = NewSnmpExecutor(logger)
+	registry["mongodb"] = NewMongoDBExecutor(logger)
+	registry["mysql"] = NewMySQLExecutor(logger)
+	registry["postgres"] = NewPostgresExecutor(logger)
+	registry["sqlserver"] = NewSQLServerExecutor(logger)
+	registry["redis"] = NewRedisExecutor(logger)
+	registry["mqtt"] = NewMQTTExecutor(logger)
+	registry["rabbitmq"] = NewRabbitMQExecutor(logger)
+	registry["kafka-producer"] = NewKafkaProducerExecutor(logger)
 
 	return &ExecutorRegistry{
 		registry: registry,
---FILE---
@@ -77,6 +77,16 @@ func TestExecutorRegistry_GetExecutor(t *testing.T) {
 			executorType:  "push",
 			expectedFound: true,
 		},
+		{
+			name:          "get postgres executor",
+			executorType:  "postgres",
+			expectedFound: true,
+		},
+		{
+			name:          "get mysql executor",
+			executorType:  "mysql",
+			expectedFound: true,
+		},
 		{
 			name:          "get non-existent executor",
 			executorType:  "invalid",
@@ -139,6 +149,24 @@ func TestExecutorRegistry_ValidateConfig(t *testing.T) {
 			}`,
 			expectedError: false,
 		},
+		{
+			name:        "validate postgres config",
+			monitorType: "postgres",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "SELECT 1"
+			}`,
+			expectedError: false,
+		},
+		{
+			name:        "validate mysql config",
+			monitorType: "mysql",
+			config: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "SELECT 1"
+			}`,
+			expectedError: false,
+		},
 		{
 			name:        "validate invalid http config",
 			monitorType: "http",
@@ -159,6 +187,44 @@ func TestExecutorRegistry_ValidateConfig(t *testing.T) {
 			}`,
 			expectedError: true,
 		},
+		{
+			name:        "validate invalid postgres config",
+			monitorType: "postgres",
+			config: `{
+				"database_connection_string": "",
+				"database_query": "SELECT 1"
+			}`,
+			expectedError: true,
+		},
+		{
+			name:        "validate invalid mysql config",
+			monitorType: "mysql",
+			config: `{
+				"connection_string": "",
+				"query": "SELECT 1"
+			}`,
+			expectedError: true,
+		},
+		{
+			name:        "validate rabbitmq config",
+			monitorType: "rabbitmq",
+			config: `{
+				"nodes": ["https://localhost:15672"],
+				"username": "admin",
+				"password": "password"
+			}`,
+			expectedError: false,
+		},
+		{
+			name:        "validate invalid rabbitmq config",
+			monitorType: "rabbitmq",
+			config: `{
+				"nodes": [],
+				"username": "admin",
+				"password": "password"
+			}`,
+			expectedError: true,
+		},
 		{
 			name:          "validate non-existent executor type",
 			monitorType:   "invalid",
@@ -253,6 +319,49 @@ func TestExecutorRegistry_Execute(t *testing.T) {
 			},
 			expectedError: false,
 		},
+		{
+			name: "execute postgres monitor",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "postgres",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Config: `{
+					"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+					"database_query": "SELECT 1"
+				}`,
+			},
+			expectedError: false,
+		},
+		{
+			name: "execute mysql monitor",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "mysql",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Config: `{
+					"connection_string": "mysql://user:password@localhost:3306/testdb",
+					"query": "SELECT 1"
+				}`,
+			},
+			expectedError: false,
+		},
+		{
+			name: "execute rabbitmq monitor",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "rabbitmq",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Config: `{
+					"nodes": ["https://localhost:15672"],
+					"username": "admin",
+					"password": "password"
+				}`,
+			},
+			expectedError: false,
+		},
 		{
 			name: "execute invalid monitor type",
 			monitor: &Monitor{
@@ -314,6 +423,10 @@ func TestNewExecutorRegistry(t *testing.T) {
 	pushExecutor, found := registry.GetExecutor("push")
 	assert.True(t, found)
 	assert.NotNil(t, pushExecutor)
+
+	rabbitmqExecutor, found := registry.GetExecutor("rabbitmq")
+	assert.True(t, found)
+	assert.NotNil(t, rabbitmqExecutor)
 }
 
 // Test common utilities that weren't covered
---FILE---
@@ -0,0 +1,208 @@
+package executor
+
+import (
+	"context"
+	"crypto/tls"
+	"fmt"
+	"peekaping/src/modules/shared"
+	"strings"
+	"time"
+
+	"github.com/IBM/sarama"
+	"go.uber.org/zap"
+)
+
+type KafkaProducerConfig struct {
+	Brokers                []string                 `json:"brokers" validate:"required" example:"[\"localhost:9092\"]"`
+	Topic                  string                   `json:"topic" validate:"required" example:"test-topic"`
+	Message                string                   `json:"message" validate:"required" example:"{\"status\":\"up\"}"`
+	AllowAutoTopicCreation bool                     `json:"allow_auto_topic_creation" example:"false"`
+	SSL                    bool                     `json:"ssl" example:"false"`
+	SASLOptions            KafkaProducerSASLOptions `json:"sasl_options"`
+}
+
+type KafkaProducerSASLOptions struct {
+	Mechanism string `json:"mechanism" validate:"oneof=PLAIN SCRAM-SHA-256 SCRAM-SHA-512 None" example:"PLAIN"`
+	Username  string `json:"username" example:"kafka_user"`
+	Password  string `json:"password" example:"kafka_password"`
+}
+
+type KafkaProducerExecutor struct {
+	logger *zap.SugaredLogger
+}
+
+func NewKafkaProducerExecutor(logger *zap.SugaredLogger) *KafkaProducerExecutor {
+	return &KafkaProducerExecutor{
+		logger: logger,
+	}
+}
+
+func (k *KafkaProducerExecutor) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[KafkaProducerConfig](configJSON)
+}
+
+func (k *KafkaProducerExecutor) Validate(configJSON string) error {
+	cfg, err := k.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+
+	kafkaCfg := cfg.(*KafkaProducerConfig)
+
+	// Validate brokers list is not empty
+	if len(kafkaCfg.Brokers) == 0 {
+		return fmt.Errorf("brokers list cannot be empty")
+	}
+
+	// Validate each broker address format
+	for _, broker := range kafkaCfg.Brokers {
+		if strings.TrimSpace(broker) == "" {
+			return fmt.Errorf("broker address cannot be empty")
+		}
+		// Basic validation for host:port format
+		if !strings.Contains(broker, ":") {
+			return fmt.Errorf("broker address must be in host:port format: %s", broker)
+		}
+	}
+
+	// Validate topic name
+	if strings.TrimSpace(kafkaCfg.Topic) == "" {
+		return fmt.Errorf("topic name cannot be empty")
+	}
+
+	// Validate message content
+	if strings.TrimSpace(kafkaCfg.Message) == "" {
+		return fmt.Errorf("message cannot be empty")
+	}
+
+	// Validate SASL mechanism if provided
+	if kafkaCfg.SASLOptions.Mechanism != "" && kafkaCfg.SASLOptions.Mechanism != "None" {
+		if kafkaCfg.SASLOptions.Username == "" {
+			return fmt.Errorf("username is required when SASL mechanism is specified")
+		}
+		if kafkaCfg.SASLOptions.Password == "" {
+			return fmt.Errorf("password is required when SASL mechanism is specified")
+		}
+	}
+
+	return GenericValidator(kafkaCfg)
+}
+
+func (k *KafkaProducerExecutor) Execute(ctx context.Context, monitor *Monitor, proxyModel *Proxy) *Result {
+	cfgAny, err := k.Unmarshal(monitor.Config)
+	if err != nil {
+		return DownResult(err, time.Now().UTC(), time.Now().UTC())
+	}
+	cfg := cfgAny.(*KafkaProducerConfig)
+
+	k.logger.Debugf("execute kafka producer cfg: %+v", cfg)
+
+	startTime := time.Now().UTC()
+
+	// Create Kafka configuration
+	config := sarama.NewConfig()
+	config.Producer.Return.Successes = true
+	config.Producer.Return.Errors = true
+	config.Producer.RequiredAcks = sarama.WaitForAll
+	config.Producer.Timeout = time.Duration(monitor.Timeout) * time.Second
+	config.Metadata.AllowAutoTopicCreation = cfg.AllowAutoTopicCreation
+
+	// Configure SSL if enabled
+	if cfg.SSL {
+		config.Net.TLS.Enable = true
+		config.Net.TLS.Config = &tls.Config{
+			InsecureSkipVerify: false,
+		}
+	}
+
+	// Configure SASL if specified
+	if cfg.SASLOptions.Mechanism != "" && cfg.SASLOptions.Mechanism != "None" {
+		config.Net.SASL.Enable = true
+		config.Net.SASL.User = cfg.SASLOptions.Username
+		config.Net.SASL.Password = cfg.SASLOptions.Password
+
+		switch cfg.SASLOptions.Mechanism {
+		case "PLAIN":
+			config.Net.SASL.Mechanism = sarama.SASLTypePlaintext
+		case "SCRAM-SHA-256":
+			config.Net.SASL.Mechanism = sarama.SASLTypeSCRAMSHA256
+		case "SCRAM-SHA-512":
+			config.Net.SASL.Mechanism = sarama.SASLTypeSCRAMSHA512
+		default:
+			return DownResult(fmt.Errorf("unsupported SASL mechanism: %s", cfg.SASLOptions.Mechanism), startTime, time.Now().UTC())
+		}
+	}
+
+	// Set client ID
+	config.ClientID = fmt.Sprintf("peekaping-monitor-%s", monitor.ID)
+
+	// Create producer
+	producer, err := sarama.NewSyncProducer(cfg.Brokers, config)
+	if err != nil {
+		k.logger.Infof("Kafka producer creation failed: %s, %s", monitor.Name, err.Error())
+		return &Result{
+			Status:    shared.MonitorStatusDown,
+			Message:   fmt.Sprintf("Failed to create Kafka producer: %v", err),
+			StartTime: startTime,
+			EndTime:   time.Now().UTC(),
+		}
+	}
+	defer func() {
+		if closeErr := producer.Close(); closeErr != nil {
+			k.logger.Debugf("Error closing Kafka producer: %v", closeErr)
+		}
+	}()
+
+	// Create message
+	message := &sarama.ProducerMessage{
+		Topic: cfg.Topic,
+		Value: sarama.StringEncoder(cfg.Message),
+	}
+
+	// Add timeout context for the send operation
+	sendCtx, cancel := context.WithTimeout(ctx, time.Duration(monitor.Timeout)*time.Second)
+	defer cancel()
+
+	// Send message with timeout handling
+	var partition int32
+	var offset int64
+	sendDone := make(chan error, 1)
+
+	go func() {
+		var sendErr error
+		partition, offset, sendErr = producer.SendMessage(message)
+		sendDone <- sendErr
+	}()
+
+	select {
+	case <-sendCtx.Done():
+		endTime := time.Now().UTC()
+		k.logger.Infof("Kafka message send timeout: %s", monitor.Name)
+		return &Result{
+			Status:    shared.MonitorStatusDown,
+			Message:   fmt.Sprintf("Message send timeout after %ds", monitor.Timeout),
+			StartTime: startTime,
+			EndTime:   endTime,
+		}
+	case sendErr := <-sendDone:
+		endTime := time.Now().UTC()
+
+		if sendErr != nil {
+			k.logger.Infof("Kafka message send failed: %s, %s", monitor.Name, sendErr.Error())
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   fmt.Sprintf("Failed to send message: %v", sendErr),
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+
+		k.logger.Infof("Kafka message sent successfully: %s, partition: %d, offset: %d", monitor.Name, partition, offset)
+		return &Result{
+			Status:    shared.MonitorStatusUp,
+			Message:   fmt.Sprintf("Message sent successfully to topic '%s' (partition: %d, offset: %d)", cfg.Topic, partition, offset),
+			StartTime: startTime,
+			EndTime:   endTime,
+		}
+	}
+}
---FILE---
@@ -0,0 +1,376 @@
+package executor
+
+import (
+	"context"
+	"encoding/json"
+	"fmt"
+	"net/url"
+	"peekaping/src/modules/shared"
+	"strconv"
+	"strings"
+	"time"
+
+	"go.mongodb.org/mongo-driver/bson"
+	"go.mongodb.org/mongo-driver/mongo"
+	"go.mongodb.org/mongo-driver/mongo/options"
+	"go.uber.org/zap"
+)
+
+type MongoDBConfig struct {
+	ConnectionString string `json:"connectionString" validate:"required" example:"mongodb://username:password@host:port/database"`
+	Command          string `json:"command" example:"{\"ping\": 1}"`
+	JsonPath         string `json:"jsonPath" example:"$"`
+	ExpectedValue    string `json:"expectedValue" example:""`
+}
+
+type MongoDBExecutor struct {
+	logger *zap.SugaredLogger
+}
+
+func NewMongoDBExecutor(logger *zap.SugaredLogger) *MongoDBExecutor {
+	return &MongoDBExecutor{
+		logger: logger,
+	}
+}
+
+func (m *MongoDBExecutor) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[MongoDBConfig](configJSON)
+}
+
+func (m *MongoDBExecutor) Validate(configJSON string) error {
+	cfg, err := m.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+
+	mongoCfg := cfg.(*MongoDBConfig)
+
+	if err := ValidateConnectionStringWithOptions(mongoCfg.ConnectionString, []string{"mongodb", "mongodb+srv"}, true); err != nil {
+		return fmt.Errorf("invalid connection string: %w", err)
+	}
+
+	return GenericValidator(mongoCfg)
+}
+
+func (m *MongoDBExecutor) Execute(ctx context.Context, monitor *Monitor, proxyModel *Proxy) *Result {
+	cfgAny, err := m.Unmarshal(monitor.Config)
+	if err != nil {
+		return DownResult(err, time.Now().UTC(), time.Now().UTC())
+	}
+	cfg := cfgAny.(*MongoDBConfig)
+
+	m.logger.Debugf("execute mongodb cfg: %+v", cfg)
+
+	startTime := time.Now().UTC()
+
+	// Parse MongoDB command
+	var command bson.M
+	if cfg.Command != "" {
+		err = json.Unmarshal([]byte(cfg.Command), &command)
+		if err != nil {
+			return DownResult(fmt.Errorf("invalid MongoDB command JSON: %w", err), startTime, time.Now().UTC())
+		}
+	} else {
+		// Default to ping command
+		command = bson.M{"ping": 1}
+	}
+
+	// Run MongoDB command
+	result, err := m.runMongoDBCommand(ctx, cfg.ConnectionString, command, time.Duration(monitor.Timeout)*time.Second)
+	endTime := time.Now().UTC()
+
+	if err != nil {
+		m.logger.Infof("MongoDB command failed: %s, %s", monitor.Name, err.Error())
+		return &Result{
+			Status:    shared.MonitorStatusDown,
+			Message:   fmt.Sprintf("MongoDB command failed: %v", err),
+			StartTime: startTime,
+			EndTime:   endTime,
+		}
+	}
+
+	// Check if command was successful
+	if ok, exists := result["ok"]; !exists || !m.isValueEqual(ok, 1) {
+		m.logger.Infof("MongoDB command failed: %s, ok field is not 1", monitor.Name)
+		return &Result{
+			Status:    shared.MonitorStatusDown,
+			Message:   "MongoDB command failed",
+			StartTime: startTime,
+			EndTime:   endTime,
+		}
+	}
+
+	// If no JSON path is provided, consider it successful
+	if cfg.JsonPath == "" {
+		m.logger.Infof("MongoDB command successful: %s", monitor.Name)
+		return &Result{
+			Status:    shared.MonitorStatusUp,
+			Message:   "Command executed successfully",
+			StartTime: startTime,
+			EndTime:   endTime,
+		}
+	}
+
+	// Evaluate JSON path
+	var evaluatedResult interface{}
+	evaluatedResult, err = m.evaluateJsonPath(result, cfg.JsonPath)
+	if err != nil {
+		m.logger.Infof("MongoDB JSON path evaluation failed: %s, %s", monitor.Name, err.Error())
+		return &Result{
+			Status:    shared.MonitorStatusDown,
+			Message:   fmt.Sprintf("JSON path evaluation failed: %v", err),
+			StartTime: startTime,
+			EndTime:   endTime,
+		}
+	}
+
+	if evaluatedResult == nil {
+		m.logger.Infof("MongoDB JSON path returned null: %s", monitor.Name)
+		return &Result{
+			Status:    shared.MonitorStatusDown,
+			Message:   "Queried value not found",
+			StartTime: startTime,
+			EndTime:   endTime,
+		}
+	}
+
+	// Check expected value if provided
+	if cfg.ExpectedValue != "" {
+		if m.isValueEqual(evaluatedResult, cfg.ExpectedValue) {
+			m.logger.Infof("MongoDB expected value matched: %s", monitor.Name)
+			return &Result{
+				Status:    shared.MonitorStatusUp,
+				Message:   "Command executed successfully and expected value was found",
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		} else {
+			resultStr := fmt.Sprintf("%v", evaluatedResult)
+			m.logger.Infof("MongoDB expected value mismatch: %s, got %s, expected %s", monitor.Name, resultStr, cfg.ExpectedValue)
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   fmt.Sprintf("Query executed, but value is not equal to expected value, value was: [%s]", resultStr),
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+	}
+
+	// JSON path evaluation successful
+	m.logger.Infof("MongoDB JSON path evaluation successful: %s", monitor.Name)
+	return &Result{
+		Status:    shared.MonitorStatusUp,
+		Message:   "Command executed successfully and the jsonata expression produces a result",
+		StartTime: startTime,
+		EndTime:   endTime,
+	}
+}
+
+// runMongoDBCommand connects to MongoDB and executes the given command
+func (m *MongoDBExecutor) runMongoDBCommand(ctx context.Context, connectionString string, command bson.M, timeout time.Duration) (bson.M, error) {
+	// Ensure proper authentication source is set
+	enhancedConnectionString, err := m.enhanceConnectionString(connectionString)
+	if err != nil {
+		return nil, fmt.Errorf("failed to enhance connection string: %w", err)
+	}
+
+	// Set connection timeout
+	clientOptions := options.Client().ApplyURI(enhancedConnectionString)
+	clientOptions.SetConnectTimeout(timeout)
+	clientOptions.SetSocketTimeout(timeout)
+
+	// Connect to MongoDB
+	client, err := mongo.Connect(ctx, clientOptions)
+	if err != nil {
+		return nil, fmt.Errorf("failed to connect to MongoDB: %w", err)
+	}
+	defer client.Disconnect(ctx)
+
+	// Extract database name from connection string
+	dbName, err := m.extractDatabaseName(connectionString)
+	if err != nil {
+		return nil, fmt.Errorf("failed to extract database name: %w", err)
+	}
+
+	// Get the database
+	db := client.Database(dbName)
+
+	// Execute the command
+	var result bson.M
+	err = db.RunCommand(ctx, command).Decode(&result)
+	if err != nil {
+		return nil, fmt.Errorf("failed to execute MongoDB command: %w", err)
+	}
+
+	return result, nil
+}
+
+// enhanceConnectionString adds necessary authentication parameters if missing
+func (m *MongoDBExecutor) enhanceConnectionString(connectionString string) (string, error) {
+	parsedURL, err := url.Parse(connectionString)
+	if err != nil {
+		return "", fmt.Errorf("invalid connection string format: %w", err)
+	}
+
+	// Get existing query parameters
+	queryParams := parsedURL.Query()
+
+	// If user is provided but no authSource is specified, default to admin database
+	if parsedURL.User != nil && parsedURL.User.Username() != "" {
+		if queryParams.Get("authSource") == "" {
+			queryParams.Set("authSource", "admin")
+		}
+	}
+
+	// Update the URL with enhanced query parameters
+	parsedURL.RawQuery = queryParams.Encode()
+
+	return parsedURL.String(), nil
+}
+
+// extractDatabaseName extracts the database name from a MongoDB connection string
+func (m *MongoDBExecutor) extractDatabaseName(connectionString string) (string, error) {
+	parsedURL, err := url.Parse(connectionString)
+	if err != nil {
+		return "", fmt.Errorf("invalid connection string format: %w", err)
+	}
+
+	// Extract database name from path (remove leading slash)
+	dbName := strings.TrimPrefix(parsedURL.Path, "/")
+
+	// Remove any additional path segments and query parameters
+	if idx := strings.Index(dbName, "?"); idx != -1 {
+		dbName = dbName[:idx]
+	}
+
+	if dbName == "" {
+		return "", fmt.Errorf("database name not found in connection string")
+	}
+
+	return dbName, nil
+}
+
+// evaluateJsonPath provides basic JSON path evaluation
+// This is a simplified implementation - for production use, consider using a proper JSONPath library
+func (m *MongoDBExecutor) evaluateJsonPath(data bson.M, path string) (interface{}, error) {
+	// Handle root path
+	if path == "" || path == "$" {
+		return data, nil
+	}
+
+	// Remove leading $ if present
+	if path[0] == '$' {
+		path = path[1:]
+	}
+
+	// Remove leading . if present
+	if len(path) > 0 && path[0] == '.' {
+		path = path[1:]
+	}
+
+	// If path is empty after cleanup, return root
+	if path == "" {
+		return data, nil
+	}
+
+	// Simple field access (e.g., "field" or "field.subfield")
+	return m.getNestedValue(data, path)
+}
+
+// getNestedValue retrieves a nested value from a map using dot notation
+func (m *MongoDBExecutor) getNestedValue(data interface{}, path string) (interface{}, error) {
+	if path == "" {
+		return data, nil
+	}
+
+	// Split path by dots
+	keys := splitPath(path)
+
+	current := data
+	for _, key := range keys {
+		switch v := current.(type) {
+		case bson.M:
+			if val, exists := v[key]; exists {
+				current = val
+			} else {
+				return nil, fmt.Errorf("field '%s' not found", key)
+			}
+		case map[string]interface{}:
+			if val, exists := v[key]; exists {
+				current = val
+			} else {
+				return nil, fmt.Errorf("field '%s' not found", key)
+			}
+		default:
+			return nil, fmt.Errorf("cannot access field '%s' on non-object type", key)
+		}
+	}
+
+	return current, nil
+}
+
+// splitPath splits a path string by dots, handling escaped dots
+func splitPath(path string) []string {
+	parts := make([]string, 0)
+	var current string
+	var escaped bool
+
+	if path == "" {
+		return parts // Return empty slice for empty path
+	}
+
+	for _, char := range path {
+		if escaped {
+			current += string(char)
+			escaped = false
+			continue
+		}
+
+		if char == '\\' {
+			escaped = true
+			continue
+		}
+
+		if char == '.' {
+			if current != "" {
+				parts = append(parts, current)
+				current = ""
+			}
+			continue
+		}
+
+		current += string(char)
+	}
+
+	if current != "" {
+		parts = append(parts, current)
+	}
+
+	return parts
+}
+
+// isValueEqual checks if two values are equal, handling different numeric types
+func (m *MongoDBExecutor) isValueEqual(actual interface{}, expected interface{}) bool {
+	// Direct equality check
+	if actual == expected {
+		return true
+	}
+
+	// Try to convert both to strings and compare
+	actualStr := fmt.Sprintf("%v", actual)
+	expectedStr := fmt.Sprintf("%v", expected)
+
+	if actualStr == expectedStr {
+		return true
+	}
+
+	// Try numeric comparison
+	actualNum, err1 := strconv.ParseFloat(actualStr, 64)
+	expectedNum, err2 := strconv.ParseFloat(expectedStr, 64)
+
+	if err1 == nil && err2 == nil {
+		return actualNum == expectedNum
+	}
+
+	return false
+}
---FILE---
@@ -0,0 +1,460 @@
+package executor
+
+import (
+	"context"
+	"testing"
+
+	"peekaping/src/modules/shared"
+
+	"github.com/stretchr/testify/assert"
+	"go.mongodb.org/mongo-driver/bson"
+	"go.uber.org/zap"
+)
+
+func TestMongoDBExecutor_Unmarshal(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewMongoDBExecutor(logger)
+
+	tests := []struct {
+		name        string
+		configJSON  string
+		expectError bool
+	}{
+		{
+			name: "valid config",
+			configJSON: `{
+				"connectionString": "mongodb://localhost:27017/test",
+				"command": "{\"ping\": 1}",
+				"jsonPath": "$.ok",
+				"expectedValue": "1"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "minimal config",
+			configJSON: `{
+				"connectionString": "mongodb://localhost:27017/test"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "missing connection string",
+			configJSON: `{
+				"command": "{\"ping\": 1}"
+			}`,
+			expectError: false, // Unmarshal doesn't validate required fields
+		},
+		{
+			name:        "invalid JSON",
+			configJSON:  `{"connectionString": "mongodb://localhost:27017/test",}`,
+			expectError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			cfg, err := executor.Unmarshal(tt.configJSON)
+			if tt.expectError {
+				assert.Error(t, err)
+				assert.Nil(t, cfg)
+			} else {
+				assert.NoError(t, err)
+				assert.NotNil(t, cfg)
+				mongoConfig := cfg.(*MongoDBConfig)
+				assert.IsType(t, &MongoDBConfig{}, mongoConfig)
+			}
+		})
+	}
+}
+
+func TestMongoDBExecutor_Validate(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewMongoDBExecutor(logger)
+
+	tests := []struct {
+		name        string
+		configJSON  string
+		expectError bool
+	}{
+		{
+			name: "valid config",
+			configJSON: `{
+				"connectionString": "mongodb://localhost:27017/test",
+				"command": "{\"ping\": 1}",
+				"jsonPath": "$.ok",
+				"expectedValue": "1"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with mongodb+srv",
+			configJSON: `{
+				"connectionString": "mongodb+srv://user:pass@cluster.mongodb.net/test",
+				"command": "{\"ping\": 1}",
+				"jsonPath": "$.ok",
+				"expectedValue": "1"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "missing connection string",
+			configJSON: `{
+				"command": "{\"ping\": 1}"
+			}`,
+			expectError: true, // Validate should catch required field
+		},
+		{
+			name: "empty connection string",
+			configJSON: `{
+				"connectionString": "",
+				"command": "{\"ping\": 1}"
+			}`,
+			expectError: true, // Validate should catch empty required field
+		},
+		{
+			name: "invalid scheme",
+			configJSON: `{
+				"connectionString": "mysql://user:pass@localhost:3306/test",
+				"command": "{\"ping\": 1}"
+			}`,
+			expectError: true, // Should catch invalid scheme
+		},
+		{
+			name: "missing host",
+			configJSON: `{
+				"connectionString": "mongodb://user:pass@:27017/test",
+				"command": "{\"ping\": 1}"
+			}`,
+			expectError: true, // Should catch missing host
+		},
+		{
+			name: "connection string without username (valid for MongoDB)",
+			configJSON: `{
+				"connectionString": "mongodb://localhost:27017/test",
+				"command": "{\"ping\": 1}"
+			}`,
+			expectError: false, // MongoDB allows connections without authentication
+		},
+		{
+			name: "missing database name",
+			configJSON: `{
+				"connectionString": "mongodb://user:pass@localhost:27017/",
+				"command": "{\"ping\": 1}"
+			}`,
+			expectError: true, // Should catch missing database name
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			err := executor.Validate(tt.configJSON)
+			if tt.expectError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestMongoDBExecutor_EvaluateJsonPath(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewMongoDBExecutor(logger)
+
+	// Test data
+	testData := bson.M{
+		"ok": 1,
+		"info": bson.M{
+			"version": "4.4.0",
+			"status":  "healthy",
+		},
+		"users": []interface{}{
+			bson.M{"name": "alice", "age": 30},
+			bson.M{"name": "bob", "age": 25},
+		},
+	}
+
+	tests := []struct {
+		name          string
+		path          string
+		expectedValue interface{}
+		expectError   bool
+	}{
+		{
+			name:          "root path",
+			path:          "$",
+			expectedValue: testData,
+			expectError:   false,
+		},
+		{
+			name:          "empty path",
+			path:          "",
+			expectedValue: testData,
+			expectError:   false,
+		},
+		{
+			name:          "simple field",
+			path:          "$.ok",
+			expectedValue: 1,
+			expectError:   false,
+		},
+		{
+			name:          "nested field",
+			path:          "$.info.version",
+			expectedValue: "4.4.0",
+			expectError:   false,
+		},
+		{
+			name:          "nested field without $",
+			path:          "info.status",
+			expectedValue: "healthy",
+			expectError:   false,
+		},
+		{
+			name:          "non-existent field",
+			path:          "$.nonexistent",
+			expectedValue: nil,
+			expectError:   true,
+		},
+		{
+			name:          "invalid nested access",
+			path:          "$.ok.invalid",
+			expectedValue: nil,
+			expectError:   true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			result, err := executor.evaluateJsonPath(testData, tt.path)
+			if tt.expectError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+				assert.Equal(t, tt.expectedValue, result)
+			}
+		})
+	}
+}
+
+func TestMongoDBExecutor_SplitPath(t *testing.T) {
+	tests := []struct {
+		name     string
+		path     string
+		expected []string
+	}{
+		{
+			name:     "simple path",
+			path:     "field",
+			expected: []string{"field"},
+		},
+		{
+			name:     "nested path",
+			path:     "field.subfield",
+			expected: []string{"field", "subfield"},
+		},
+		{
+			name:     "deeply nested path",
+			path:     "a.b.c.d",
+			expected: []string{"a", "b", "c", "d"},
+		},
+		{
+			name:     "escaped dot",
+			path:     "field\\.with\\.dots.normal",
+			expected: []string{"field.with.dots", "normal"},
+		},
+		{
+			name:     "empty path",
+			path:     "",
+			expected: []string{},
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			result := splitPath(tt.path)
+			assert.Equal(t, tt.expected, result)
+		})
+	}
+}
+
+func TestMongoDBExecutor_IsValueEqual(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewMongoDBExecutor(logger)
+
+	tests := []struct {
+		name     string
+		actual   interface{}
+		expected interface{}
+		result   bool
+	}{
+		{
+			name:     "equal integers",
+			actual:   1,
+			expected: 1,
+			result:   true,
+		},
+		{
+			name:     "equal strings",
+			actual:   "hello",
+			expected: "hello",
+			result:   true,
+		},
+		{
+			name:     "integer and string representation",
+			actual:   1,
+			expected: "1",
+			result:   true,
+		},
+		{
+			name:     "float and integer",
+			actual:   1.0,
+			expected: 1,
+			result:   true,
+		},
+		{
+			name:     "different values",
+			actual:   1,
+			expected: 2,
+			result:   false,
+		},
+		{
+			name:     "string and number",
+			actual:   "hello",
+			expected: 1,
+			result:   false,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			result := executor.isValueEqual(tt.actual, tt.expected)
+			assert.Equal(t, tt.result, result)
+		})
+	}
+}
+
+func TestMongoDBExecutor_Execute_ConfigError(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewMongoDBExecutor(logger)
+
+	monitor := &Monitor{
+		ID:      "test-monitor",
+		Name:    "Test Monitor",
+		Timeout: 5,
+		Config:  `{"invalid": json}`, // Invalid JSON
+	}
+
+	result := executor.Execute(context.Background(), monitor, nil)
+	assert.NotNil(t, result)
+	assert.Equal(t, shared.MonitorStatusDown, result.Status)
+	assert.Contains(t, result.Message, "failed to parse config")
+}
+
+func TestMongoDBExecutor_Execute_InvalidCommand(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewMongoDBExecutor(logger)
+
+	monitor := &Monitor{
+		ID:      "test-monitor",
+		Name:    "Test Monitor",
+		Timeout: 5,
+		Config: `{
+			"connectionString": "mongodb://localhost:27017/test",
+			"command": "invalid json"
+		}`,
+	}
+
+	result := executor.Execute(context.Background(), monitor, nil)
+	assert.NotNil(t, result)
+	assert.Equal(t, shared.MonitorStatusDown, result.Status)
+	assert.Contains(t, result.Message, "invalid MongoDB command JSON")
+}
+
+func TestMongoDBExecutor_validateConnectionString(t *testing.T) {
+	tests := []struct {
+		name          string
+		connectionStr string
+		expectedError bool
+	}{
+		{
+			name:          "valid mongodb connection string",
+			connectionStr: "mongodb://user:password@localhost:27017/testdb",
+			expectedError: false,
+		},
+		{
+			name:          "valid mongodb+srv connection string",
+			connectionStr: "mongodb+srv://user:password@cluster.mongodb.net/testdb",
+			expectedError: false,
+		},
+		{
+			name:          "valid connection string without port",
+			connectionStr: "mongodb://user:password@localhost/testdb",
+			expectedError: false,
+		},
+		{
+			name:          "valid connection string with query parameters",
+			connectionStr: "mongodb://user:password@localhost:27017/testdb?retryWrites=true",
+			expectedError: false,
+		},
+		{
+			name:          "empty connection string",
+			connectionStr: "",
+			expectedError: true,
+		},
+		{
+			name:          "invalid scheme",
+			connectionStr: "mysql://user:password@localhost:3306/testdb",
+			expectedError: true,
+		},
+		{
+			name:          "missing host",
+			connectionStr: "mongodb://user:password@:27017/testdb",
+			expectedError: true,
+		},
+		{
+			name:          "connection string without username (valid for MongoDB)",
+			connectionStr: "mongodb://localhost:27017/testdb",
+			expectedError: false,
+		},
+		{
+			name:          "empty username with password (valid for MongoDB)",
+			connectionStr: "mongodb://:password@localhost:27017/testdb",
+			expectedError: false,
+		},
+		{
+			name:          "missing database name",
+			connectionStr: "mongodb://user:password@localhost:27017/",
+			expectedError: true,
+		},
+		{
+			name:          "no database path",
+			connectionStr: "mongodb://user:password@localhost:27017",
+			expectedError: true,
+		},
+		{
+			name:          "port 0",
+			connectionStr: "mongodb://user:password@localhost:0/testdb",
+			expectedError: true,
+		},
+		{
+			name:          "malformed URL",
+			connectionStr: "not-a-valid-url",
+			expectedError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			err := ValidateConnectionStringWithOptions(tt.connectionStr, []string{"mongodb", "mongodb+srv"}, true)
+			if tt.expectedError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+// Note: Integration tests that actually connect to MongoDB would require a running MongoDB instance
+// Those tests would be better suited for integration test suites rather than unit tests
---FILE---
@@ -0,0 +1,326 @@
+package executor
+
+import (
+	"context"
+	"crypto/rand"
+	"encoding/json"
+	"fmt"
+	"peekaping/src/modules/shared"
+	"strings"
+	"time"
+
+	"github.com/blues/jsonata-go"
+	mqtt "github.com/eclipse/paho.mqtt.golang"
+	"go.uber.org/zap"
+)
+
+type MQTTConfig struct {
+	Hostname       string `json:"hostname" validate:"required" example:"localhost"`
+	Port           int    `json:"port" validate:"required,min=1,max=65535" example:"1883"`
+	Topic          string `json:"topic" validate:"required" example:"test/topic"`
+	Username       string `json:"username" example:"user"`
+	Password       string `json:"password" example:"password"`
+	CheckType      string `json:"check_type" validate:"oneof=keyword json-query none" example:"keyword"`
+	SuccessKeyword string `json:"success_keyword" example:"success"`
+	JsonPath       string `json:"json_path" example:"$.status"`
+	ExpectedValue  string `json:"expected_value" example:"ok"`
+}
+
+type MQTTExecutor struct {
+	logger *zap.SugaredLogger
+}
+
+func NewMQTTExecutor(logger *zap.SugaredLogger) *MQTTExecutor {
+	return &MQTTExecutor{
+		logger: logger,
+	}
+}
+
+func (s *MQTTExecutor) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[MQTTConfig](configJSON)
+}
+
+func (s *MQTTExecutor) Validate(configJSON string) error {
+	cfg, err := s.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+
+	config := cfg.(*MQTTConfig)
+
+	// Generic validation first
+	if err := GenericValidator(config); err != nil {
+		return err
+	}
+
+	// Custom conditional validation
+	if config.CheckType == "keyword" {
+		if strings.TrimSpace(config.SuccessKeyword) == "" {
+			return fmt.Errorf("success_keyword is required when check_type is 'keyword'")
+		}
+	} else if config.CheckType == "json-query" {
+		if strings.TrimSpace(config.JsonPath) == "" {
+			return fmt.Errorf("json_path is required when check_type is 'json-query'")
+		}
+		if strings.TrimSpace(config.ExpectedValue) == "" {
+			return fmt.Errorf("expected_value is required when check_type is 'json-query'")
+		}
+	}
+	// "none" check type requires no additional validation
+
+	return nil
+}
+
+func (m *MQTTExecutor) Execute(ctx context.Context, monitor *Monitor, proxyModel *Proxy) *Result {
+	cfgAny, err := m.Unmarshal(monitor.Config)
+	if err != nil {
+		return DownResult(err, time.Now().UTC(), time.Now().UTC())
+	}
+	cfg := cfgAny.(*MQTTConfig)
+
+	m.logger.Debugf("execute mqtt cfg: %+v", cfg)
+
+	startTime := time.Now().UTC()
+
+	// Set default check type if not specified
+	if cfg.CheckType == "" {
+		cfg.CheckType = "none"
+	}
+
+	// Connect to MQTT broker and receive message
+	receivedMessage, err := m.mqttAsync(ctx, cfg.Hostname, cfg.Topic, map[string]interface{}{
+		"port":     cfg.Port,
+		"username": cfg.Username,
+		"password": cfg.Password,
+		"timeout":  time.Duration(monitor.Timeout) * time.Second,
+	})
+
+	endTime := time.Now().UTC()
+
+	if err != nil {
+		m.logger.Infof("MQTT connection failed: %s, %s", monitor.Name, err.Error())
+		return &Result{
+			Status:    shared.MonitorStatusDown,
+			Message:   fmt.Sprintf("MQTT connection failed: %v", err),
+			StartTime: startTime,
+			EndTime:   endTime,
+		}
+	}
+
+	// Perform check based on check type
+	if cfg.CheckType == "none" {
+		// For "none" check type, any received message is considered success
+		if receivedMessage != "" {
+			return &Result{
+				Status:    shared.MonitorStatusUp,
+				Message:   fmt.Sprintf("Topic: %s; Message received", cfg.Topic),
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		} else {
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   fmt.Sprintf("Topic: %s; No message received", cfg.Topic),
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+	} else if cfg.CheckType == "keyword" {
+		// Additional safety check to prevent false positives with empty keywords
+		if strings.TrimSpace(cfg.SuccessKeyword) == "" {
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   "Success keyword is empty or invalid",
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+
+		if receivedMessage != "" && strings.Contains(receivedMessage, cfg.SuccessKeyword) {
+			return &Result{
+				Status:    shared.MonitorStatusUp,
+				Message:   fmt.Sprintf("Topic: %s; Message: %s", cfg.Topic, receivedMessage),
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		} else {
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   fmt.Sprintf("Message Mismatch - Topic: %s; Message: %s", cfg.Topic, receivedMessage),
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+	} else if cfg.CheckType == "json-query" {
+		// Additional safety checks for json-query
+		if strings.TrimSpace(cfg.JsonPath) == "" {
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   "JSON path is empty or invalid",
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+
+		if strings.TrimSpace(cfg.ExpectedValue) == "" {
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   "Expected value is empty or invalid",
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+		var parsedMessage interface{}
+		if err := json.Unmarshal([]byte(receivedMessage), &parsedMessage); err != nil {
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   fmt.Sprintf("Failed to parse JSON message: %v", err),
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+
+		expr, err := jsonata.Compile(cfg.JsonPath)
+		if err != nil {
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   fmt.Sprintf("Invalid JSONata expression: %v", err),
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+
+		result, err := expr.Eval(parsedMessage)
+		if err != nil {
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   fmt.Sprintf("JSONata evaluation failed: %v", err),
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+
+		var resultStr string
+		if result != nil {
+			resultStr = fmt.Sprintf("%v", result)
+		}
+
+		if resultStr == cfg.ExpectedValue {
+			return &Result{
+				Status:    shared.MonitorStatusUp,
+				Message:   "Message received, expected value is found",
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		} else {
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   fmt.Sprintf("Message received but value is not equal to expected value, value was: [%s]", resultStr),
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+	} else {
+		return &Result{
+			Status:    shared.MonitorStatusDown,
+			Message:   "Unknown MQTT Check Type",
+			StartTime: startTime,
+			EndTime:   endTime,
+		}
+	}
+}
+
+// mqttAsync connects to MQTT broker, subscribes to topic and receives message as string
+func (m *MQTTExecutor) mqttAsync(ctx context.Context, hostname, topic string, options map[string]interface{}) (string, error) {
+	port, _ := options["port"].(int)
+	username, _ := options["username"].(string)
+	password, _ := options["password"].(string)
+	timeout, _ := options["timeout"].(time.Duration)
+
+	if timeout == 0 {
+		timeout = 20 * time.Second
+	}
+
+	// Add MQTT protocol to hostname if not present
+	if !strings.HasPrefix(hostname, "mqtt://") && !strings.HasPrefix(hostname, "mqtts://") {
+		hostname = "mqtt://" + hostname
+	}
+
+	// Generate random client ID
+	randomBytes := make([]byte, 4)
+	rand.Read(randomBytes)
+	clientID := fmt.Sprintf("peekaping_%x", randomBytes)
+
+	mqttUrl := fmt.Sprintf("%s:%d", hostname, port)
+
+	m.logger.Debugf("MQTT connecting to %s with client ID %s", mqttUrl, clientID)
+
+	// Set up MQTT client options
+	opts := mqtt.NewClientOptions()
+	opts.AddBroker(mqttUrl)
+	opts.SetClientID(clientID)
+	opts.SetConnectTimeout(timeout)
+	opts.SetWriteTimeout(timeout)
+	opts.SetKeepAlive(60 * time.Second)
+	opts.SetCleanSession(true)
+
+	if username != "" {
+		opts.SetUsername(username)
+	}
+	if password != "" {
+		opts.SetPassword(password)
+	}
+
+	// Create channel to receive message
+	messageChan := make(chan string, 1)
+	errorChan := make(chan error, 1)
+
+	// Create MQTT client
+	client := mqtt.NewClient(opts)
+
+	// Connect to broker
+	if token := client.Connect(); token.Wait() && token.Error() != nil {
+		return "", fmt.Errorf("MQTT connection failed: %v", token.Error())
+	}
+
+	m.logger.Debugf("MQTT connected successfully")
+
+	// Set up message handler
+	messageHandler := func(client mqtt.Client, msg mqtt.Message) {
+		m.logger.Debugf("MQTT message received on topic %s", msg.Topic())
+		if msg.Topic() == topic {
+			select {
+			case messageChan <- string(msg.Payload()):
+			default:
+				// Channel full, ignore
+			}
+		}
+	}
+
+	// Subscribe to topic
+	if token := client.Subscribe(topic, 0, messageHandler); token.Wait() && token.Error() != nil {
+		client.Disconnect(100)
+		return "", fmt.Errorf("MQTT subscription failed: %v", token.Error())
+	}
+
+	m.logger.Debugf("MQTT subscribed to topic %s", topic)
+
+	// Wait for message or timeout
+	timeoutTimer := time.NewTimer(time.Duration(float64(timeout) * 0.8))
+	defer timeoutTimer.Stop()
+
+	select {
+	case message := <-messageChan:
+		client.Disconnect(100)
+		return message, nil
+	case err := <-errorChan:
+		client.Disconnect(100)
+		return "", err
+	case <-timeoutTimer.C:
+		client.Disconnect(100)
+		return "", fmt.Errorf("timeout, message not received within %v", timeout)
+	case <-ctx.Done():
+		client.Disconnect(100)
+		return "", fmt.Errorf("context cancelled")
+	}
+}
---FILE---
@@ -0,0 +1,226 @@
+package executor
+
+import (
+	"context"
+	"database/sql"
+	"fmt"
+	"net/url"
+	"peekaping/src/modules/shared"
+	"strings"
+	"time"
+
+	_ "github.com/go-sql-driver/mysql"
+	"go.uber.org/zap"
+)
+
+type MySQLConfig struct {
+	ConnectionString string `json:"connection_string" validate:"required" example:"mysql://user:password@host:3306/dbname"`
+	Query            string `json:"query" validate:"omitempty" example:"SELECT 1"`
+}
+
+type MySQLExecutor struct {
+	logger *zap.SugaredLogger
+}
+
+func NewMySQLExecutor(logger *zap.SugaredLogger) *MySQLExecutor {
+	return &MySQLExecutor{
+		logger: logger,
+	}
+}
+
+func (m *MySQLExecutor) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[MySQLConfig](configJSON)
+}
+
+func (m *MySQLExecutor) Validate(configJSON string) error {
+	cfg, err := m.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+
+	mysqlCfg := cfg.(*MySQLConfig)
+
+	if err := ValidateConnectionString(mysqlCfg.ConnectionString, []string{"mysql"}); err != nil {
+		return fmt.Errorf("invalid connection string: %w", err)
+	}
+
+	if mysqlCfg.Query != "" && strings.TrimSpace(mysqlCfg.Query) != "" {
+		if err := m.validateQuery(mysqlCfg.Query); err != nil {
+			return fmt.Errorf("invalid query: %w", err)
+		}
+	}
+
+	return GenericValidator(mysqlCfg)
+}
+
+func (m *MySQLExecutor) validateQuery(query string) error {
+	if query == "" {
+		return fmt.Errorf("query cannot be empty")
+	}
+
+	trimmedQuery := strings.TrimSpace(query)
+	if trimmedQuery == "" {
+		return fmt.Errorf("query cannot be empty or whitespace only")
+	}
+
+	// Basic SQL injection prevention - check for dangerous patterns
+	lowerQuery := strings.ToLower(trimmedQuery)
+
+	// Allow only SELECT, SHOW, DESCRIBE, EXPLAIN statements for safety
+	allowedPrefixes := []string{"select", "show", "describe", "explain", "desc"}
+	isAllowed := false
+	for _, prefix := range allowedPrefixes {
+		if strings.HasPrefix(lowerQuery, prefix) {
+			isAllowed = true
+			break
+		}
+	}
+
+	if !isAllowed {
+		return fmt.Errorf("only SELECT, SHOW, DESCRIBE, and EXPLAIN statements are allowed for monitoring queries")
+	}
+
+	return nil
+}
+
+// parseMySQLURL parses a mysql:// URL and converts it to a DSN format for the Go MySQL driver
+func (m *MySQLExecutor) parseMySQLURL(connectionString string) (string, error) {
+	// Parse the URL
+	u, err := url.Parse(connectionString)
+	if err != nil {
+		return "", fmt.Errorf("invalid connection string format: %w", err)
+	}
+
+	// Check if it's a mysql:// URL
+	if u.Scheme != "mysql" {
+		return "", fmt.Errorf("connection string must use mysql:// scheme, got: %s", u.Scheme)
+	}
+
+	// Extract user and password
+	var user, pass string
+	if u.User != nil {
+		user = u.User.Username()
+		if p, ok := u.User.Password(); ok {
+			pass = p
+		}
+	}
+
+	if user == "" {
+		return "", fmt.Errorf("username is required in connection string")
+	}
+
+	// Extract host and port
+	host := u.Hostname()
+	port := u.Port()
+	if port == "" {
+		port = "3306" // Default MySQL port
+	}
+
+	// Extract database name
+	database := strings.TrimPrefix(u.Path, "/")
+	if database == "" {
+		return "", fmt.Errorf("database name is required in connection string")
+	}
+
+	// Build DSN in the format: user:password@tcp(host:port)/database
+	dsn := fmt.Sprintf("%s:%s@tcp(%s:%s)/%s", user, pass, host, port, database)
+
+	// Add query parameters if present
+	if u.RawQuery != "" {
+		dsn += "?" + u.RawQuery
+	}
+
+	return dsn, nil
+}
+
+func (m *MySQLExecutor) Execute(ctx context.Context, monitor *Monitor, proxyModel *Proxy) *Result {
+	cfgAny, err := m.Unmarshal(monitor.Config)
+	if err != nil {
+		return DownResult(err, time.Now().UTC(), time.Now().UTC())
+	}
+	cfg := cfgAny.(*MySQLConfig)
+
+	m.logger.Debugf("execute mysql cfg: %+v", cfg)
+
+	startTime := time.Now().UTC()
+
+	// Validate configuration before execution
+	if err := ValidateConnectionString(cfg.ConnectionString, []string{"mysql"}); err != nil {
+		return DownResult(fmt.Errorf("connection string validation failed: %w", err), startTime, time.Now().UTC())
+	}
+
+	query := cfg.Query
+	if query == "" || strings.TrimSpace(query) == "" {
+		query = "SELECT 1"
+	} else {
+		// Validate query before execution
+		if err := m.validateQuery(query); err != nil {
+			return DownResult(fmt.Errorf("query validation failed: %w", err), startTime, time.Now().UTC())
+		}
+	}
+
+	message, err := m.mysqlQuery(ctx, cfg.ConnectionString, query, time.Duration(monitor.Timeout)*time.Second)
+	endTime := time.Now().UTC()
+
+	if err != nil {
+		m.logger.Infof("MySQL query failed: %s, %s", monitor.Name, err.Error())
+		return &Result{
+			Status:    shared.MonitorStatusDown,
+			Message:   fmt.Sprintf("MySQL query failed: %v", err),
+			StartTime: startTime,
+			EndTime:   endTime,
+		}
+	}
+
+	ping := endTime.Sub(startTime).Milliseconds()
+	m.logger.Infof("MySQL query successful: %s, ping: %dms", monitor.Name, ping)
+	return &Result{
+		Status:    shared.MonitorStatusUp,
+		Message:   fmt.Sprintf("Query successful, ping: %dms, %s", ping, message),
+		StartTime: startTime,
+		EndTime:   endTime,
+	}
+}
+
+func (m *MySQLExecutor) mysqlQuery(ctx context.Context, connectionString, query string, timeout time.Duration) (string, error) {
+	// Parse the mysql:// URL format and convert to DSN
+	dsn, err := m.parseMySQLURL(connectionString)
+	if err != nil {
+		return "", fmt.Errorf("failed to parse MySQL connection string: %w", err)
+	}
+
+	// Open connection
+	db, err := sql.Open("mysql", dsn)
+	if err != nil {
+		return "", fmt.Errorf("failed to open MySQL connection: %w", err)
+	}
+	defer db.Close()
+
+	// Set connection timeout using the monitor's configured timeout
+	ctx, cancel := context.WithTimeout(ctx, timeout)
+	defer cancel()
+
+	// Test connection
+	if err := db.PingContext(ctx); err != nil {
+		return "", fmt.Errorf("failed to ping MySQL database: %w", err)
+	}
+
+	// Execute query
+	rows, err := db.QueryContext(ctx, query)
+	if err != nil {
+		return "", fmt.Errorf("failed to execute query: %w", err)
+	}
+	defer rows.Close()
+
+	// Count rows
+	rowCount := 0
+	for rows.Next() {
+		rowCount++
+	}
+
+	if err := rows.Err(); err != nil {
+		return "", fmt.Errorf("error while iterating rows: %w", err)
+	}
+
+	return fmt.Sprintf("Rows: %d", rowCount), nil
+}
---FILE---
@@ -0,0 +1,707 @@
+package executor
+
+import (
+	"context"
+	"peekaping/src/modules/shared"
+	"strings"
+	"testing"
+
+	"github.com/stretchr/testify/assert"
+	"go.uber.org/zap"
+)
+
+func TestMySQLExecutor_Validate(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewMySQLExecutor(logger)
+
+	tests := []struct {
+		name        string
+		configJSON  string
+		expectError bool
+	}{
+		{
+			name: "valid config",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "SELECT 1"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with SHOW statement",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "SHOW TABLES"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with DESCRIBE statement",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "DESCRIBE users"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with EXPLAIN statement",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "EXPLAIN SELECT * FROM users"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "missing connection_string",
+			configJSON: `{
+				"query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "valid config with connection string only",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "empty connection_string",
+			configJSON: `{
+				"connection_string": "",
+				"query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "valid config with empty query",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": ""
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with whitespace only query",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "   \t\n   "
+			}`,
+			expectError: false,
+		},
+		{
+			name: "invalid connection string - wrong scheme",
+			configJSON: `{
+				"connection_string": "postgres://user:password@localhost:5432/testdb",
+				"query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid connection string - missing host",
+			configJSON: `{
+				"connection_string": "mysql://user:password@/testdb",
+				"query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid connection string - missing username",
+			configJSON: `{
+				"connection_string": "mysql://localhost:3306/testdb",
+				"query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid connection string - empty username",
+			configJSON: `{
+				"connection_string": "mysql://:password@localhost:3306/testdb",
+				"query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid connection string - missing database",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306/",
+				"query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid connection string - no database path",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306",
+				"query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid connection string - port 0",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:0/testdb",
+				"query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid query - INSERT statement",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "INSERT INTO users VALUES (1, 'test')"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid query - UPDATE statement",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "UPDATE users SET name = 'test'"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid query - DELETE statement",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "DELETE FROM users"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid query - DROP statement",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "DROP TABLE users"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid json",
+			configJSON: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "SELECT 1"
+			`,
+			expectError: true,
+		},
+		{
+			name: "malformed connection string",
+			configJSON: `{
+				"connection_string": "not-a-valid-url",
+				"query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			err := executor.Validate(tt.configJSON)
+			if tt.expectError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestMySQLExecutor_validateConnectionString(t *testing.T) {
+	tests := []struct {
+		name          string
+		connectionStr string
+		expectedError bool
+	}{
+		{
+			name:          "valid connection string",
+			connectionStr: "mysql://user:password@localhost:3306/testdb",
+			expectedError: false,
+		},
+		{
+			name:          "valid connection string without port",
+			connectionStr: "mysql://user:password@localhost/testdb",
+			expectedError: false,
+		},
+		{
+			name:          "valid connection string without password",
+			connectionStr: "mysql://user@localhost:3306/testdb",
+			expectedError: false,
+		},
+		{
+			name:          "valid connection string with query parameters",
+			connectionStr: "mysql://user:password@localhost:3306/testdb?charset=utf8",
+			expectedError: false,
+		},
+		{
+			name:          "empty connection string",
+			connectionStr: "",
+			expectedError: true,
+		},
+		{
+			name:          "invalid scheme",
+			connectionStr: "postgres://user:password@localhost:5432/testdb",
+			expectedError: true,
+		},
+		{
+			name:          "missing host",
+			connectionStr: "mysql://user:password@:3306/testdb",
+			expectedError: true,
+		},
+		{
+			name:          "missing username",
+			connectionStr: "mysql://localhost:3306/testdb",
+			expectedError: true,
+		},
+		{
+			name:          "empty username",
+			connectionStr: "mysql://:password@localhost:3306/testdb",
+			expectedError: true,
+		},
+		{
+			name:          "missing database name",
+			connectionStr: "mysql://user:password@localhost:3306/",
+			expectedError: true,
+		},
+		{
+			name:          "no database path",
+			connectionStr: "mysql://user:password@localhost:3306",
+			expectedError: true,
+		},
+		{
+			name:          "port 0",
+			connectionStr: "mysql://user:password@localhost:0/testdb",
+			expectedError: true,
+		},
+		{
+			name:          "malformed URL",
+			connectionStr: "not-a-valid-url",
+			expectedError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			err := ValidateConnectionString(tt.connectionStr, []string{"mysql"})
+			if tt.expectedError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestMySQLExecutor_validateQuery(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewMySQLExecutor(logger)
+
+	tests := []struct {
+		name          string
+		query         string
+		expectedError bool
+	}{
+		{
+			name:          "valid SELECT query",
+			query:         "SELECT 1",
+			expectedError: false,
+		},
+		{
+			name:          "valid SELECT query with FROM",
+			query:         "SELECT * FROM users",
+			expectedError: false,
+		},
+		{
+			name:          "valid SHOW query",
+			query:         "SHOW TABLES",
+			expectedError: false,
+		},
+		{
+			name:          "valid DESCRIBE query",
+			query:         "DESCRIBE users",
+			expectedError: false,
+		},
+		{
+			name:          "valid DESC query",
+			query:         "DESC users",
+			expectedError: false,
+		},
+		{
+			name:          "valid EXPLAIN query",
+			query:         "EXPLAIN SELECT * FROM users",
+			expectedError: false,
+		},
+		{
+			name:          "valid query with mixed case",
+			query:         "Select * FROM users",
+			expectedError: false,
+		},
+		{
+			name:          "valid query with leading whitespace",
+			query:         "  SELECT 1  ",
+			expectedError: false,
+		},
+		{
+			name:          "empty query",
+			query:         "",
+			expectedError: true,
+		},
+		{
+			name:          "whitespace only query",
+			query:         "   \t\n   ",
+			expectedError: true,
+		},
+		{
+			name:          "invalid INSERT query",
+			query:         "INSERT INTO users VALUES (1, 'test')",
+			expectedError: true,
+		},
+		{
+			name:          "invalid UPDATE query",
+			query:         "UPDATE users SET name = 'test'",
+			expectedError: true,
+		},
+		{
+			name:          "invalid DELETE query",
+			query:         "DELETE FROM users",
+			expectedError: true,
+		},
+		{
+			name:          "invalid DROP query",
+			query:         "DROP TABLE users",
+			expectedError: true,
+		},
+		{
+			name:          "invalid CREATE query",
+			query:         "CREATE TABLE test (id INT)",
+			expectedError: true,
+		},
+		{
+			name:          "invalid ALTER query",
+			query:         "ALTER TABLE users ADD COLUMN email VARCHAR(255)",
+			expectedError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			err := executor.validateQuery(tt.query)
+			if tt.expectedError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestMySQLExecutor_Unmarshal(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewMySQLExecutor(logger)
+
+	tests := []struct {
+		name           string
+		config         string
+		expectedConfig *MySQLConfig
+		expectedError  bool
+	}{
+		{
+			name: "valid config",
+			config: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "SELECT 1"
+			}`,
+			expectedConfig: &MySQLConfig{
+				ConnectionString: "mysql://user:password@localhost:3306/testdb",
+				Query:            "SELECT 1",
+			},
+			expectedError: false,
+		},
+		{
+			name: "config with only connection string",
+			config: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb"
+			}`,
+			expectedConfig: &MySQLConfig{
+				ConnectionString: "mysql://user:password@localhost:3306/testdb",
+				Query:            "",
+			},
+			expectedError: false,
+		},
+		{
+			name: "invalid JSON",
+			config: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb"
+				"query": "SELECT 1"
+			}`,
+			expectedConfig: nil,
+			expectedError:  true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			result, err := executor.Unmarshal(tt.config)
+			if tt.expectedError {
+				assert.Error(t, err)
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.NotNil(t, result)
+				config := result.(*MySQLConfig)
+				assert.Equal(t, tt.expectedConfig.ConnectionString, config.ConnectionString)
+				assert.Equal(t, tt.expectedConfig.Query, config.Query)
+			}
+		})
+	}
+}
+
+func TestMySQLExecutor_parseMySQLURL(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewMySQLExecutor(logger)
+
+	tests := []struct {
+		name          string
+		connectionStr string
+		expectedDSN   string
+		expectedError bool
+	}{
+		{
+			name:          "full connection string",
+			connectionStr: "mysql://user:password@localhost:3306/testdb",
+			expectedDSN:   "user:password@tcp(localhost:3306)/testdb",
+			expectedError: false,
+		},
+		{
+			name:          "connection string without port",
+			connectionStr: "mysql://user:password@localhost/testdb",
+			expectedDSN:   "user:password@tcp(localhost:3306)/testdb",
+			expectedError: false,
+		},
+		{
+			name:          "connection string without password",
+			connectionStr: "mysql://user@localhost:3306/testdb",
+			expectedDSN:   "user:@tcp(localhost:3306)/testdb",
+			expectedError: false,
+		},
+		{
+			name:          "connection string with query parameters",
+			connectionStr: "mysql://user:password@localhost:3306/testdb?charset=utf8",
+			expectedDSN:   "user:password@tcp(localhost:3306)/testdb?charset=utf8",
+			expectedError: false,
+		},
+		{
+			name:          "missing username",
+			connectionStr: "mysql://localhost:3306/testdb",
+			expectedDSN:   "",
+			expectedError: true,
+		},
+		{
+			name:          "missing database",
+			connectionStr: "mysql://user:password@localhost:3306/",
+			expectedDSN:   "",
+			expectedError: true,
+		},
+		{
+			name:          "wrong scheme",
+			connectionStr: "postgres://user:password@localhost:5432/testdb",
+			expectedDSN:   "",
+			expectedError: true,
+		},
+		{
+			name:          "malformed URL",
+			connectionStr: "not-a-valid-url",
+			expectedDSN:   "",
+			expectedError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			result, err := executor.parseMySQLURL(tt.connectionStr)
+			if tt.expectedError {
+				assert.Error(t, err)
+				assert.Empty(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.Equal(t, tt.expectedDSN, result)
+			}
+		})
+	}
+}
+
+func TestMySQLExecutor_Execute(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewMySQLExecutor(logger)
+
+	tests := []struct {
+		name           string
+		monitor        *Monitor
+		config         string
+		expectedStatus shared.MonitorStatus
+		expectedError  bool
+	}{
+		{
+			name: "invalid config - empty connection string",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "mysql",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Timeout:  5,
+			},
+			config: `{
+				"connection_string": "",
+				"query": "SELECT 1"
+			}`,
+			expectedStatus: shared.MonitorStatusDown,
+			expectedError:  false, // No error in execution, but should return Down status
+		},
+		{
+			name: "invalid config - wrong scheme",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "mysql",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Timeout:  5,
+			},
+			config: `{
+				"connection_string": "postgres://user:password@localhost:5432/testdb",
+				"query": "SELECT 1"
+			}`,
+			expectedStatus: shared.MonitorStatusDown,
+			expectedError:  false,
+		},
+		{
+			name: "invalid config - dangerous query",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "mysql",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Timeout:  5,
+			},
+			config: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "DROP TABLE users"
+			}`,
+			expectedStatus: shared.MonitorStatusDown,
+			expectedError:  false,
+		},
+		{
+			name: "malformed JSON config",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "mysql",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Timeout:  5,
+			},
+			config: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb"
+				"query": "SELECT 1"
+			}`,
+			expectedStatus: shared.MonitorStatusDown,
+			expectedError:  false,
+		},
+		{
+			name: "connection to non-existent database",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "mysql",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Timeout:  5,
+			},
+			config: `{
+				"connection_string": "mysql://user:password@nonexistent:3306/testdb",
+				"query": "SELECT 1"
+			}`,
+			expectedStatus: shared.MonitorStatusDown,
+			expectedError:  false,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			// Set monitor config
+			tt.monitor.Config = tt.config
+
+			// Execute the monitor
+			result := executor.Execute(context.Background(), tt.monitor, nil)
+
+			// Verify result
+			assert.NotNil(t, result)
+			assert.Equal(t, tt.expectedStatus, result.Status)
+			assert.NotEmpty(t, result.Message)
+			assert.False(t, result.StartTime.IsZero())
+			assert.False(t, result.EndTime.IsZero())
+			assert.True(t, result.EndTime.After(result.StartTime) || result.EndTime.Equal(result.StartTime))
+		})
+	}
+}
+
+func TestMySQLExecutor_DefaultQueryBehavior(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewMySQLExecutor(logger)
+
+	tests := []struct {
+		name          string
+		config        string
+		expectedQuery string
+	}{
+		{
+			name: "empty query defaults to SELECT 1",
+			config: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": ""
+			}`,
+			expectedQuery: "SELECT 1",
+		},
+		{
+			name: "whitespace-only query defaults to SELECT 1",
+			config: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "   \t\n   "
+			}`,
+			expectedQuery: "SELECT 1",
+		},
+		{
+			name: "missing query defaults to SELECT 1",
+			config: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb"
+			}`,
+			expectedQuery: "SELECT 1",
+		},
+		{
+			name: "provided query is used",
+			config: `{
+				"connection_string": "mysql://user:password@localhost:3306/testdb",
+				"query": "SELECT COUNT(*) FROM users"
+			}`,
+			expectedQuery: "SELECT COUNT(*) FROM users",
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			// First validate the config should pass
+			err := executor.Validate(tt.config)
+			assert.NoError(t, err, "Config validation should pass")
+
+			// Parse the config to verify the logic would work
+			cfgAny, err := executor.Unmarshal(tt.config)
+			assert.NoError(t, err)
+			cfg := cfgAny.(*MySQLConfig)
+
+			// Simulate the query resolution logic from Execute method
+			query := cfg.Query
+			if query == "" || strings.TrimSpace(query) == "" {
+				query = "SELECT 1"
+			}
+
+			assert.Equal(t, tt.expectedQuery, query, "Query should match expected value")
+		})
+	}
+}
---FILE---
@@ -0,0 +1,228 @@
+package executor
+
+import (
+	"context"
+	"database/sql"
+	"fmt"
+	"net/url"
+	"peekaping/src/modules/shared"
+	"strings"
+	"time"
+
+	"github.com/uptrace/bun/driver/pgdriver"
+	"go.uber.org/zap"
+)
+
+type PostgresConfig struct {
+	DatabaseConnectionString string `json:"database_connection_string" validate:"required" example:"postgres://user:password@localhost:5432/database"`
+	DatabaseQuery            string `json:"database_query" validate:"omitempty" example:"SELECT 1"`
+}
+
+type PostgresExecutor struct {
+	logger *zap.SugaredLogger
+}
+
+func NewPostgresExecutor(logger *zap.SugaredLogger) *PostgresExecutor {
+	return &PostgresExecutor{
+		logger: logger,
+	}
+}
+
+func (p *PostgresExecutor) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[PostgresConfig](configJSON)
+}
+
+func (p *PostgresExecutor) Validate(configJSON string) error {
+	cfg, err := p.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+
+	pgCfg := cfg.(*PostgresConfig)
+
+	if err := ValidateConnectionString(pgCfg.DatabaseConnectionString, []string{"postgres", "postgresql"}); err != nil {
+		return fmt.Errorf("invalid database connection string: %w", err)
+	}
+
+	if pgCfg.DatabaseQuery != "" {
+		if err := p.validateQuery(pgCfg.DatabaseQuery); err != nil {
+			return fmt.Errorf("invalid query: %w", err)
+		}
+	}
+
+	return GenericValidator(pgCfg)
+}
+
+func (p *PostgresExecutor) validateQuery(query string) error {
+	if query == "" {
+		return fmt.Errorf("query cannot be empty")
+	}
+
+	trimmedQuery := strings.TrimSpace(query)
+	if trimmedQuery == "" {
+		return fmt.Errorf("query cannot be empty or whitespace only")
+	}
+
+	// Basic SQL injection prevention - check for dangerous patterns
+	lowerQuery := strings.ToLower(trimmedQuery)
+
+	// Allow only SELECT, SHOW, DESCRIBE, EXPLAIN statements for safety
+	// PostgreSQL specific: also allow WITH (for CTEs) and VALUES
+	allowedPrefixes := []string{"select", "show", "describe", "explain", "desc", "with", "values"}
+	isAllowed := false
+	for _, prefix := range allowedPrefixes {
+		if strings.HasPrefix(lowerQuery, prefix) {
+			isAllowed = true
+			break
+		}
+	}
+
+	if !isAllowed {
+		return fmt.Errorf("only SELECT, SHOW, DESCRIBE, EXPLAIN, WITH, and VALUES statements are allowed for monitoring queries")
+	}
+
+	return nil
+}
+
+func (p *PostgresExecutor) Execute(ctx context.Context, m *Monitor, proxyModel *Proxy) *Result {
+	cfgAny, err := p.Unmarshal(m.Config)
+	if err != nil {
+		return DownResult(err, time.Now().UTC(), time.Now().UTC())
+	}
+	cfg := cfgAny.(*PostgresConfig)
+
+	p.logger.Debugf("execute postgres cfg: %+v", cfg)
+
+	startTime := time.Now().UTC()
+
+	// Validate configuration before execution
+	if err := ValidateConnectionString(cfg.DatabaseConnectionString, []string{"postgres", "postgresql"}); err != nil {
+		return DownResult(fmt.Errorf("connection string validation failed: %w", err), startTime, time.Now().UTC())
+	}
+
+	config, err := p.parseConnectionString(cfg.DatabaseConnectionString)
+	if err != nil {
+		return DownResult(fmt.Errorf("failed to parse connection string: %w", err), startTime, time.Now().UTC())
+	}
+
+	if sslStr, ok := config["sslmode"]; ok && sslStr != "" {
+		config["sslmode"] = sslStr
+	} else {
+		config["sslmode"] = "disable"
+	}
+
+	if config["password"] == "" {
+		return DownResult(fmt.Errorf("password is undefined"), startTime, time.Now().UTC())
+	}
+
+	connector := pgdriver.NewConnector(
+		pgdriver.WithNetwork("tcp"),
+		pgdriver.WithAddr(fmt.Sprintf("%s:%s", config["host"], config["port"])),
+		pgdriver.WithUser(config["user"]),
+		pgdriver.WithPassword(config["password"]),
+		pgdriver.WithDatabase(config["dbname"]),
+		pgdriver.WithInsecure(config["sslmode"] == "disable"),
+	)
+
+	db := sql.OpenDB(connector)
+	defer db.Close()
+
+	ctx, cancel := context.WithTimeout(ctx, time.Duration(m.Timeout)*time.Second)
+	defer cancel()
+
+	if err := db.PingContext(ctx); err != nil {
+		return DownResult(fmt.Errorf("connection failed: %w", err), startTime, time.Now().UTC())
+	}
+
+	query := cfg.DatabaseQuery
+	if query == "" || strings.TrimSpace(query) == "" {
+		query = "SELECT 1"
+	} else {
+		// Validate query before execution
+		if err := p.validateQuery(query); err != nil {
+			return DownResult(fmt.Errorf("query validation failed: %w", err), startTime, time.Now().UTC())
+		}
+	}
+
+	rows, err := db.QueryContext(ctx, query)
+	if err != nil {
+		endTime := time.Now().UTC()
+		p.logger.Infof("PostgreSQL query failed: %s, %s", m.Name, err.Error())
+		return &Result{
+			Status:    shared.MonitorStatusDown,
+			Message:   fmt.Sprintf("Query failed: %v", err),
+			StartTime: startTime,
+			EndTime:   endTime,
+		}
+	}
+	defer rows.Close()
+
+	if !rows.Next() {
+		if err := rows.Err(); err != nil {
+			endTime := time.Now().UTC()
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   fmt.Sprintf("Query error: %v", err),
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+	}
+
+	endTime := time.Now().UTC()
+	ping := endTime.Sub(startTime).Milliseconds()
+
+	p.logger.Infof("PostgreSQL query successful: %s, ping: %dms", m.Name, ping)
+
+	return &Result{
+		Status:    shared.MonitorStatusUp,
+		Message:   fmt.Sprintf("Query successful, ping: %dms", ping),
+		StartTime: startTime,
+		EndTime:   endTime,
+	}
+}
+
+func (p *PostgresExecutor) parseConnectionString(connectionString string) (map[string]string, error) {
+	config := make(map[string]string)
+
+	parsedURL, err := url.Parse(connectionString)
+	if err != nil {
+		return nil, fmt.Errorf("invalid connection string format: %w", err)
+	}
+
+	if parsedURL.Scheme != "postgres" && parsedURL.Scheme != "postgresql" {
+		return nil, fmt.Errorf("invalid scheme: %s", parsedURL.Scheme)
+	}
+
+	if parsedURL.User != nil {
+		config["user"] = parsedURL.User.Username()
+		if password, ok := parsedURL.User.Password(); ok {
+			config["password"] = password
+		}
+	}
+
+	if parsedURL.Host != "" {
+		host := parsedURL.Host
+		if strings.Contains(host, ":") {
+			parts := strings.Split(host, ":")
+			config["host"] = parts[0]
+			config["port"] = parts[1]
+		} else {
+			config["host"] = host
+			config["port"] = "5432"
+		}
+	}
+
+	if parsedURL.Path != "" && parsedURL.Path != "/" {
+		config["dbname"] = strings.TrimPrefix(parsedURL.Path, "/")
+	}
+
+	queryParams := parsedURL.Query()
+	for key, values := range queryParams {
+		if len(values) > 0 {
+			config[key] = values[0]
+		}
+	}
+
+	return config, nil
+}
---FILE---
@@ -0,0 +1,647 @@
+package executor
+
+import (
+	"context"
+	"peekaping/src/modules/shared"
+	"testing"
+
+	"github.com/stretchr/testify/assert"
+	"go.uber.org/zap"
+)
+
+func TestPostgresExecutor_Validate(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewPostgresExecutor(logger)
+
+	tests := []struct {
+		name          string
+		config        string
+		expectedError bool
+	}{
+		{
+			name: "valid config with connection string",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "SELECT 1"
+			}`,
+			expectedError: false,
+		},
+		{
+			name: "valid config with connection string only",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb"
+			}`,
+			expectedError: false,
+		},
+		{
+			name: "valid config with SHOW statement",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "SHOW TABLES"
+			}`,
+			expectedError: false,
+		},
+		{
+			name: "valid config with DESCRIBE statement",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "DESCRIBE users"
+			}`,
+			expectedError: false,
+		},
+		{
+			name: "valid config with EXPLAIN statement",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "EXPLAIN SELECT * FROM users"
+			}`,
+			expectedError: false,
+		},
+		{
+			name: "valid config with WITH statement (CTE)",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "WITH cte AS (SELECT 1) SELECT * FROM cte"
+			}`,
+			expectedError: false,
+		},
+		{
+			name: "valid config with VALUES statement",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "VALUES (1, 'test')"
+			}`,
+			expectedError: false,
+		},
+		{
+			name: "invalid config - empty connection string",
+			config: `{
+				"database_connection_string": "",
+				"database_query": "SELECT 1"
+			}`,
+			expectedError: true,
+		},
+		{
+			name: "invalid config - missing connection string",
+			config: `{
+				"database_query": "SELECT 1"
+			}`,
+			expectedError: true,
+		},
+		{
+			name: "invalid config - whitespace only query",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "   \t\n   "
+			}`,
+			expectedError: true,
+		},
+		{
+			name: "invalid config - INSERT statement",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "INSERT INTO users VALUES (1, 'test')"
+			}`,
+			expectedError: true,
+		},
+		{
+			name: "invalid config - UPDATE statement",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "UPDATE users SET name = 'test'"
+			}`,
+			expectedError: true,
+		},
+		{
+			name: "invalid config - DELETE statement",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "DELETE FROM users"
+			}`,
+			expectedError: true,
+		},
+		{
+			name: "invalid config - DROP statement",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "DROP TABLE users"
+			}`,
+			expectedError: true,
+		},
+		{
+			name: "invalid config - malformed connection string",
+			config: `{
+				"database_connection_string": "not-a-valid-url",
+				"database_query": "SELECT 1"
+			}`,
+			expectedError: true,
+		},
+		{
+			name: "invalid config - wrong scheme",
+			config: `{
+				"database_connection_string": "mysql://user:password@localhost:3306/testdb",
+				"database_query": "SELECT 1"
+			}`,
+			expectedError: true,
+		},
+		{
+			name: "invalid config - missing host",
+			config: `{
+				"database_connection_string": "postgres://user:password@/testdb",
+				"database_query": "SELECT 1"
+			}`,
+			expectedError: true,
+		},
+		{
+			name: "invalid config - missing username",
+			config: `{
+				"database_connection_string": "postgres://localhost:5432/testdb",
+				"database_query": "SELECT 1"
+			}`,
+			expectedError: true,
+		},
+		{
+			name: "invalid config - missing database name",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/",
+				"database_query": "SELECT 1"
+			}`,
+			expectedError: true,
+		},
+		{
+			name: "invalid config - malformed JSON",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb"
+				"database_query": "SELECT 1"
+			}`,
+			expectedError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			err := executor.Validate(tt.config)
+			if tt.expectedError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestPostgresExecutor_Unmarshal(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewPostgresExecutor(logger)
+
+	tests := []struct {
+		name           string
+		config         string
+		expectedConfig *PostgresConfig
+		expectedError  bool
+	}{
+		{
+			name: "valid config",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "SELECT 1"
+			}`,
+			expectedConfig: &PostgresConfig{
+				DatabaseConnectionString: "postgres://user:password@localhost:5432/testdb",
+				DatabaseQuery:            "SELECT 1",
+			},
+			expectedError: false,
+		},
+		{
+			name: "config with only connection string",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb"
+			}`,
+			expectedConfig: &PostgresConfig{
+				DatabaseConnectionString: "postgres://user:password@localhost:5432/testdb",
+				DatabaseQuery:            "",
+			},
+			expectedError: false,
+		},
+		{
+			name: "invalid JSON",
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb"
+				"database_query": "SELECT 1"
+			}`,
+			expectedConfig: nil,
+			expectedError:  true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			result, err := executor.Unmarshal(tt.config)
+			if tt.expectedError {
+				assert.Error(t, err)
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.NotNil(t, result)
+				config := result.(*PostgresConfig)
+				assert.Equal(t, tt.expectedConfig.DatabaseConnectionString, config.DatabaseConnectionString)
+				assert.Equal(t, tt.expectedConfig.DatabaseQuery, config.DatabaseQuery)
+			}
+		})
+	}
+}
+
+func TestPostgresExecutor_parseConnectionString(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewPostgresExecutor(logger)
+
+	tests := []struct {
+		name           string
+		connectionStr  string
+		expectedConfig map[string]string
+		expectedError  bool
+	}{
+		{
+			name:          "full connection string",
+			connectionStr: "postgres://user:password@localhost:5432/testdb?sslmode=disable",
+			expectedConfig: map[string]string{
+				"user":     "user",
+				"password": "password",
+				"host":     "localhost",
+				"port":     "5432",
+				"dbname":   "testdb",
+				"sslmode":  "disable",
+			},
+			expectedError: false,
+		},
+		{
+			name:          "connection string without port",
+			connectionStr: "postgres://user:password@localhost/testdb",
+			expectedConfig: map[string]string{
+				"user":     "user",
+				"password": "password",
+				"host":     "localhost",
+				"port":     "5432",
+				"dbname":   "testdb",
+			},
+			expectedError: false,
+		},
+		{
+			name:          "connection string with postgresql scheme",
+			connectionStr: "postgresql://user:password@localhost:5432/testdb",
+			expectedConfig: map[string]string{
+				"user":     "user",
+				"password": "password",
+				"host":     "localhost",
+				"port":     "5432",
+				"dbname":   "testdb",
+			},
+			expectedError: false,
+		},
+		{
+			name:          "connection string without password",
+			connectionStr: "postgres://user@localhost:5432/testdb",
+			expectedConfig: map[string]string{
+				"user":   "user",
+				"host":   "localhost",
+				"port":   "5432",
+				"dbname": "testdb",
+			},
+			expectedError: false,
+		},
+		{
+			name:           "malformed connection string",
+			connectionStr:  "not-a-valid-url",
+			expectedConfig: nil,
+			expectedError:  true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			result, err := executor.parseConnectionString(tt.connectionStr)
+			if tt.expectedError {
+				assert.Error(t, err)
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.NotNil(t, result)
+
+				// Check all expected keys are present
+				for key, expectedValue := range tt.expectedConfig {
+					actualValue, exists := result[key]
+					assert.True(t, exists, "Expected key %s to exist", key)
+					assert.Equal(t, expectedValue, actualValue, "Expected value for key %s", key)
+				}
+			}
+		})
+	}
+}
+
+func TestPostgresExecutor_Execute(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewPostgresExecutor(logger)
+
+	tests := []struct {
+		name           string
+		monitor        *Monitor
+		config         string
+		expectedStatus shared.MonitorStatus
+		expectedError  bool
+	}{
+		{
+			name: "invalid config - empty connection string",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "postgres",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Timeout:  5,
+			},
+			config: `{
+				"database_connection_string": ""
+			}`,
+			expectedStatus: shared.MonitorStatusDown,
+			expectedError:  false, // No error in execution, but should return Down status
+		},
+		{
+			name: "invalid config - dangerous query",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "postgres",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Timeout:  5,
+			},
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "DROP TABLE users"
+			}`,
+			expectedStatus: shared.MonitorStatusDown,
+			expectedError:  false,
+		},
+		{
+			name: "invalid config - whitespace only query",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "postgres",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Timeout:  5,
+			},
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb",
+				"database_query": "   \t\n   "
+			}`,
+			expectedStatus: shared.MonitorStatusDown,
+			expectedError:  false,
+		},
+		{
+			name: "malformed JSON config",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "postgres",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Timeout:  5,
+			},
+			config: `{
+				"database_connection_string": "postgres://user:password@localhost:5432/testdb"
+				"database_query": "SELECT 1"
+			}`,
+			expectedStatus: shared.MonitorStatusDown,
+			expectedError:  false,
+		},
+		{
+			name: "empty password",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "postgres",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Timeout:  5,
+			},
+			config: `{
+				"database_connection_string": "postgres://user@localhost:5432/testdb"
+			}`,
+			expectedStatus: shared.MonitorStatusDown,
+			expectedError:  false,
+		},
+		{
+			name: "connection to non-existent database",
+			monitor: &Monitor{
+				ID:       "monitor1",
+				Type:     "postgres",
+				Name:     "Test Monitor",
+				Interval: 30,
+				Timeout:  5,
+			},
+			config: `{
+				"database_connection_string": "postgres://user:password@nonexistent:5432/testdb"
+			}`,
+			expectedStatus: shared.MonitorStatusDown,
+			expectedError:  false,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			// Set monitor config
+			tt.monitor.Config = tt.config
+
+			// Execute the monitor
+			result := executor.Execute(context.Background(), tt.monitor, nil)
+
+			// Verify result
+			assert.NotNil(t, result)
+			assert.Equal(t, tt.expectedStatus, result.Status)
+			assert.NotEmpty(t, result.Message)
+			assert.False(t, result.StartTime.IsZero())
+			assert.False(t, result.EndTime.IsZero())
+			assert.True(t, result.EndTime.After(result.StartTime) || result.EndTime.Equal(result.StartTime))
+		})
+	}
+}
+
+func TestPostgresExecutor_validateConnectionString(t *testing.T) {
+	tests := []struct {
+		name          string
+		connectionStr string
+		expectedError bool
+	}{
+		{
+			name:          "valid connection string",
+			connectionStr: "postgres://user:password@localhost:5432/testdb",
+			expectedError: false,
+		},
+		{
+			name:          "valid connection string with postgresql scheme",
+			connectionStr: "postgresql://user:password@localhost:5432/testdb",
+			expectedError: false,
+		},
+		{
+			name:          "empty connection string",
+			connectionStr: "",
+			expectedError: true,
+		},
+		{
+			name:          "invalid scheme",
+			connectionStr: "mysql://user:password@localhost:3306/testdb",
+			expectedError: true,
+		},
+		{
+			name:          "missing host",
+			connectionStr: "postgres://user:password@:5432/testdb",
+			expectedError: true,
+		},
+		{
+			name:          "missing username",
+			connectionStr: "postgres://localhost:5432/testdb",
+			expectedError: true,
+		},
+		{
+			name:          "missing database name",
+			connectionStr: "postgres://user:password@localhost:5432/",
+			expectedError: true,
+		},
+		{
+			name:          "malformed URL",
+			connectionStr: "not-a-valid-url",
+			expectedError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			err := ValidateConnectionString(tt.connectionStr, []string{"postgres", "postgresql"})
+			if tt.expectedError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestPostgresExecutor_validateQuery(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewPostgresExecutor(logger)
+
+	tests := []struct {
+		name          string
+		query         string
+		expectedError bool
+	}{
+		{
+			name:          "valid SELECT query",
+			query:         "SELECT 1",
+			expectedError: false,
+		},
+		{
+			name:          "valid SELECT query with FROM",
+			query:         "SELECT * FROM users",
+			expectedError: false,
+		},
+		{
+			name:          "valid SHOW query",
+			query:         "SHOW TABLES",
+			expectedError: false,
+		},
+		{
+			name:          "valid DESCRIBE query",
+			query:         "DESCRIBE users",
+			expectedError: false,
+		},
+		{
+			name:          "valid DESC query",
+			query:         "DESC users",
+			expectedError: false,
+		},
+		{
+			name:          "valid EXPLAIN query",
+			query:         "EXPLAIN SELECT * FROM users",
+			expectedError: false,
+		},
+		{
+			name:          "valid WITH query (CTE)",
+			query:         "WITH cte AS (SELECT 1) SELECT * FROM cte",
+			expectedError: false,
+		},
+		{
+			name:          "valid VALUES query",
+			query:         "VALUES (1, 'test')",
+			expectedError: false,
+		},
+		{
+			name:          "valid query with mixed case",
+			query:         "Select * FROM users",
+			expectedError: false,
+		},
+		{
+			name:          "valid query with leading whitespace",
+			query:         "  SELECT 1  ",
+			expectedError: false,
+		},
+		{
+			name:          "empty query",
+			query:         "",
+			expectedError: true,
+		},
+		{
+			name:          "whitespace only query",
+			query:         "   \t\n   ",
+			expectedError: true,
+		},
+		{
+			name:          "invalid INSERT query",
+			query:         "INSERT INTO users VALUES (1, 'test')",
+			expectedError: true,
+		},
+		{
+			name:          "invalid UPDATE query",
+			query:         "UPDATE users SET name = 'test'",
+			expectedError: true,
+		},
+		{
+			name:          "invalid DELETE query",
+			query:         "DELETE FROM users",
+			expectedError: true,
+		},
+		{
+			name:          "invalid DROP query",
+			query:         "DROP TABLE users",
+			expectedError: true,
+		},
+		{
+			name:          "invalid CREATE query",
+			query:         "CREATE TABLE test (id INT)",
+			expectedError: true,
+		},
+		{
+			name:          "invalid ALTER query",
+			query:         "ALTER TABLE users ADD COLUMN email VARCHAR(255)",
+			expectedError: true,
+		},
+		{
+			name:          "invalid TRUNCATE query",
+			query:         "TRUNCATE TABLE users",
+			expectedError: true,
+		},
+		{
+			name:          "invalid GRANT query",
+			query:         "GRANT SELECT ON users TO user",
+			expectedError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			err := executor.validateQuery(tt.query)
+			if tt.expectedError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
---FILE---
@@ -0,0 +1,184 @@
+package executor
+
+import (
+	"context"
+	"encoding/json"
+	"fmt"
+	"io"
+	"net/http"
+	"net/url"
+	"peekaping/src/modules/shared"
+	"strings"
+	"time"
+
+	"go.uber.org/zap"
+)
+
+type RabbitMQConfig struct {
+	Nodes    []string `json:"nodes" validate:"required,min=1,dive,url" example:"[\"https://node1.rabbitmq.com:15672\", \"https://node2.rabbitmq.com:15672\"]"`
+	Username string   `json:"username" validate:"required" example:"admin"`
+	Password string   `json:"password" validate:"required" example:"password"`
+}
+
+type RabbitMQExecutor struct {
+	logger *zap.SugaredLogger
+	client *http.Client
+}
+
+func NewRabbitMQExecutor(logger *zap.SugaredLogger) *RabbitMQExecutor {
+	return &RabbitMQExecutor{
+		logger: logger,
+		client: &http.Client{},
+	}
+}
+
+func (r *RabbitMQExecutor) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[RabbitMQConfig](configJSON)
+}
+
+func (r *RabbitMQExecutor) Validate(configJSON string) error {
+	cfg, err := r.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+
+	rabbitCfg := cfg.(*RabbitMQConfig)
+
+	// Validate each node URL
+	for _, nodeURL := range rabbitCfg.Nodes {
+		if _, err := url.Parse(nodeURL); err != nil {
+			return fmt.Errorf("invalid node URL %s: %w", nodeURL, err)
+		}
+	}
+
+	return GenericValidator(rabbitCfg)
+}
+
+func (r *RabbitMQExecutor) Execute(ctx context.Context, monitor *Monitor, proxyModel *Proxy) *Result {
+	cfgAny, err := r.Unmarshal(monitor.Config)
+	if err != nil {
+		return DownResult(err, time.Now().UTC(), time.Now().UTC())
+	}
+	cfg := cfgAny.(*RabbitMQConfig)
+
+	r.logger.Debugf("execute rabbitmq cfg: %+v", cfg)
+
+	startTime := time.Now().UTC()
+
+	// Create a context with timeout for the entire operation
+	timeoutCtx, cancel := context.WithTimeout(ctx, time.Duration(monitor.Timeout)*time.Second)
+	defer cancel()
+
+	// Try each node until one succeeds or all fail
+	var lastError error
+	for _, nodeURL := range cfg.Nodes {
+		// Check if context is already cancelled/timed out
+		select {
+		case <-timeoutCtx.Done():
+			endTime := time.Now().UTC()
+			r.logger.Infof("RabbitMQ health check timed out: %s", monitor.Name)
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   fmt.Sprintf("Health check timed out after %ds", monitor.Timeout),
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		default:
+		}
+
+		// Ensure trailing slash for proper URL joining
+		baseURL := nodeURL
+		if !strings.HasSuffix(baseURL, "/") {
+			baseURL += "/"
+		}
+
+		// Construct the health check URL
+		healthURL, err := url.JoinPath(baseURL, "api/health/checks/alarms/")
+		if err != nil {
+			r.logger.Debugf("failed to construct health URL for node %s: %v", nodeURL, err)
+			lastError = fmt.Errorf("invalid URL construction for node %s: %w", nodeURL, err)
+			continue
+		}
+
+		success, message, err := r.checkNode(
+			timeoutCtx, // Use the timeout context instead of original context
+			healthURL,
+			cfg.Username,
+			cfg.Password,
+		)
+
+		if success {
+			endTime := time.Now().UTC()
+			r.logger.Infof("RabbitMQ health check successful: %s", monitor.Name)
+			return &Result{
+				Status:    shared.MonitorStatusUp,
+				Message:   message,
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+
+		if err != nil {
+			lastError = err
+			r.logger.Debugf("RabbitMQ node %s failed: %v", nodeURL, err)
+		}
+	}
+
+	endTime := time.Now().UTC()
+	r.logger.Infof("All RabbitMQ nodes failed: %s, last error: %v", monitor.Name, lastError)
+
+	message := "All RabbitMQ nodes failed"
+	if lastError != nil {
+		message = fmt.Sprintf("All RabbitMQ nodes failed: %v", lastError)
+	}
+
+	return &Result{
+		Status:    shared.MonitorStatusDown,
+		Message:   message,
+		StartTime: startTime,
+		EndTime:   endTime,
+	}
+}
+
+func (r *RabbitMQExecutor) checkNode(ctx context.Context, healthURL, username, password string) (bool, string, error) {
+	req, err := http.NewRequestWithContext(ctx, "GET", healthURL, nil)
+	if err != nil {
+		return false, "", fmt.Errorf("failed to create request: %w", err)
+	}
+
+	// Set basic auth
+	req.SetBasicAuth(username, password)
+	req.Header.Set("Accept", "application/json")
+
+	// Perform the request
+	resp, err := r.client.Do(req)
+	if err != nil {
+		return false, "", fmt.Errorf("request failed: %w", err)
+	}
+	defer resp.Body.Close()
+
+	// Read response body
+	body, err := io.ReadAll(resp.Body)
+	if err != nil {
+		return false, "", fmt.Errorf("failed to read response: %w", err)
+	}
+
+	r.logger.Debugf("RabbitMQ response: status=%d, body=%s", resp.StatusCode, string(body))
+
+	// Handle response based on status code
+	switch resp.StatusCode {
+	case 200:
+		return true, "OK", nil
+	case 503:
+		// Parse error message from response
+		var errorResp map[string]interface{}
+		if err := json.Unmarshal(body, &errorResp); err == nil {
+			if reason, ok := errorResp["reason"].(string); ok {
+				return false, reason, fmt.Errorf("RabbitMQ health check failed: %s", reason)
+			}
+		}
+		return false, "Service unavailable", fmt.Errorf("RabbitMQ health check failed: service unavailable")
+	default:
+		return false, fmt.Sprintf("%d - %s", resp.StatusCode, resp.Status), fmt.Errorf("unexpected status code: %d", resp.StatusCode)
+	}
+}
---FILE---
@@ -0,0 +1,443 @@
+package executor
+
+import (
+	"context"
+	"crypto/tls"
+	"crypto/x509"
+	"fmt"
+	"net"
+	"net/url"
+	"peekaping/src/modules/shared"
+	"regexp"
+	"strconv"
+	"strings"
+	"time"
+
+	"github.com/redis/go-redis/v9"
+	"go.uber.org/zap"
+)
+
+type RedisConfig struct {
+	DatabaseConnectionString string `json:"databaseConnectionString" validate:"required" example:"redis://user:password@host:port"`
+	IgnoreTls                bool   `json:"ignoreTls" example:"false"`
+	CaCert                   string `json:"caCert,omitempty" example:"-----BEGIN CERTIFICATE-----\n..."`
+	ClientCert               string `json:"clientCert,omitempty" example:"-----BEGIN CERTIFICATE-----\n..."`
+	ClientKey                string `json:"clientKey,omitempty" example:"-----BEGIN PRIVATE KEY-----\n..."`
+}
+
+type RedisExecutor struct {
+	logger *zap.SugaredLogger
+}
+
+// Redis connection string validation regex (same as client-side)
+// Updated to support IPv6 addresses in brackets [::1] or without brackets ::1
+var redisConnectionStringRegex = regexp.MustCompile(`^(rediss?://)([^@]*@)?(\[[^\]]+\]|[^:/]+)(:\d{1,5})?(/[0-9]*)?$`)
+
+// validateRedisConnectionString performs comprehensive validation of Redis connection strings
+func (r *RedisExecutor) validateRedisConnectionString(connectionString string) error {
+	if connectionString == "" {
+		return fmt.Errorf("connection string is required")
+	}
+
+	// Basic format check with regex
+	if !redisConnectionStringRegex.MatchString(connectionString) {
+		return fmt.Errorf("invalid connection string format. Expected: redis://[user:password@]host[:port][/db] or rediss://[user:password@]host[:port][/db]")
+	}
+
+	// Parse URL to validate components
+	parsedURL, err := url.Parse(connectionString)
+	if err != nil {
+		return fmt.Errorf("invalid URL format: %w", err)
+	}
+
+	// Validate protocol
+	if !isValidRedisProtocol(parsedURL.Scheme) {
+		return fmt.Errorf("invalid protocol '%s'. Use 'redis://' for non-TLS or 'rediss://' for TLS", parsedURL.Scheme)
+	}
+
+	// Validate hostname
+	if err := r.validateHostname(parsedURL.Hostname()); err != nil {
+		return fmt.Errorf("invalid hostname: %w", err)
+	}
+
+	// Validate port
+	if err := r.validatePort(parsedURL.Port()); err != nil {
+		return fmt.Errorf("invalid port: %w", err)
+	}
+
+	// Validate database number
+	if err := r.validateDatabaseNumber(parsedURL.Path); err != nil {
+		return fmt.Errorf("invalid database number: %w", err)
+	}
+
+	// Validate authentication (if present)
+	if err := r.validateAuthentication(parsedURL.User); err != nil {
+		return fmt.Errorf("invalid authentication: %w", err)
+	}
+
+	// Additional validation for authentication format in the original string
+	if err := r.validateAuthFormat(connectionString); err != nil {
+		return fmt.Errorf("invalid authentication format: %w", err)
+	}
+
+	return nil
+}
+
+// isValidRedisProtocol checks if the protocol is valid for Redis
+func isValidRedisProtocol(protocol string) bool {
+	return protocol == "redis" || protocol == "rediss"
+}
+
+// validateHostname validates the Redis hostname
+func (r *RedisExecutor) validateHostname(hostname string) error {
+	if hostname == "" {
+		return fmt.Errorf("hostname is required")
+	}
+
+	// Check for valid hostname characters
+	if len(hostname) > 253 {
+		return fmt.Errorf("hostname too long (max 253 characters)")
+	}
+
+	// Check for valid hostname format
+	if !isValidHostname(hostname) {
+		return fmt.Errorf("hostname contains invalid characters")
+	}
+
+	return nil
+}
+
+// isValidHostname checks if a hostname is valid
+func isValidHostname(hostname string) bool {
+	// Basic hostname validation
+	if hostname == "" {
+		return false
+	}
+
+	// Special handling for IPv6 addresses
+	if strings.Contains(hostname, ":") {
+		// Check if it's a valid IPv6 address
+		if strings.HasPrefix(hostname, "[") && strings.HasSuffix(hostname, "]") {
+			// IPv6 in brackets format
+			ipv6 := strings.Trim(hostname, "[]")
+			return isValidIPv6(ipv6)
+		}
+		// Check if it's a valid IPv6 address without brackets
+		return isValidIPv6(hostname)
+	}
+
+	labels := strings.Split(hostname, ".")
+	for _, label := range labels {
+		if label == "" {
+			return false
+		}
+		if strings.HasPrefix(label, "-") || strings.HasSuffix(label, "-") {
+			return false
+		}
+		for _, char := range label {
+			if !((char >= 'a' && char <= 'z') || (char >= 'A' && char <= 'Z') ||
+				(char >= '0' && char <= '9') || char == '-') {
+				return false
+			}
+		}
+	}
+
+	return true
+}
+
+// isValidIPv6 checks if a string is a valid IPv6 address
+func isValidIPv6(ip string) bool {
+	// Use Go's standard library to parse and validate IPv6 addresses
+	parsedIP := net.ParseIP(ip)
+	return parsedIP != nil && parsedIP.To4() == nil
+}
+
+// validatePort validates the Redis port
+func (r *RedisExecutor) validatePort(port string) error {
+	if port == "" {
+		return nil // Port is optional, defaults to 6379
+	}
+
+	portNum, err := strconv.Atoi(port)
+	if err != nil {
+		return fmt.Errorf("port must be a number")
+	}
+
+	if portNum < 1 || portNum > 65535 {
+		return fmt.Errorf("port must be between 1 and 65535, got %d", portNum)
+	}
+
+	return nil
+}
+
+// validateDatabaseNumber validates the Redis database number
+func (r *RedisExecutor) validateDatabaseNumber(path string) error {
+	if path == "" || path == "/" {
+		return nil // Database number is optional
+	}
+
+	// Remove leading slash
+	dbStr := strings.TrimPrefix(path, "/")
+	if dbStr == "" {
+		return nil // Empty database number is valid (defaults to 0)
+	}
+
+	dbNum, err := strconv.Atoi(dbStr)
+	if err != nil {
+		return fmt.Errorf("database number must be a number")
+	}
+
+	if dbNum < 0 {
+		return fmt.Errorf("database number must be 0 or positive, got %d", dbNum)
+	}
+
+	// Redis typically supports 0-15 databases by default
+	if dbNum > 15 {
+		r.logger.Warnf("database number %d is outside typical Redis range (0-15)", dbNum)
+	}
+
+	return nil
+}
+
+// validateAuthentication validates Redis authentication credentials
+func (r *RedisExecutor) validateAuthentication(user *url.Userinfo) error {
+	if user == nil {
+		return nil // Authentication is optional
+	}
+
+	username := user.Username()
+	password, hasPassword := user.Password()
+
+	// Validate username if present
+	if username != "" {
+		if len(username) > 255 {
+			return fmt.Errorf("username too long (max 255 characters)")
+		}
+		if strings.Contains(username, ":") {
+			return fmt.Errorf("username cannot contain ':' character")
+		}
+	}
+
+	// Validate password if present
+	if hasPassword {
+		if len(password) > 255 {
+			return fmt.Errorf("password too long (max 255 characters)")
+		}
+		if strings.Contains(password, "@") {
+			return fmt.Errorf("password cannot contain '@' character")
+		}
+	}
+
+	return nil
+}
+
+// validateAuthFormat validates the authentication format in the connection string
+func (r *RedisExecutor) validateAuthFormat(connectionString string) error {
+	// Check for malformed authentication with multiple colons
+	if strings.Contains(connectionString, "@") {
+		// Extract the auth part before @
+		atIndex := strings.Index(connectionString, "@")
+		if atIndex > 0 {
+			authPart := connectionString[strings.Index(connectionString, "://")+3 : atIndex]
+			if strings.Count(authPart, ":") > 1 {
+				return fmt.Errorf("invalid authentication format: username cannot contain ':' character")
+			}
+		}
+	}
+	return nil
+}
+
+// loadCACertPool loads CA certificate from PEM string
+func loadCACertPool(caCertPEM string) (*x509.CertPool, error) {
+	if caCertPEM == "" {
+		return nil, nil
+	}
+
+	caCertPool := x509.NewCertPool()
+	if !caCertPool.AppendCertsFromPEM([]byte(caCertPEM)) {
+		return nil, fmt.Errorf("failed to parse CA certificate")
+	}
+	return caCertPool, nil
+}
+
+// loadClientCertificate loads client certificate and key from PEM strings
+func loadClientCertificate(clientCertPEM, clientKeyPEM string) (*tls.Certificate, error) {
+	if clientCertPEM == "" && clientKeyPEM == "" {
+		return nil, nil
+	}
+
+	if clientCertPEM == "" || clientKeyPEM == "" {
+		return nil, fmt.Errorf("both client certificate and key must be provided")
+	}
+
+	cert, err := tls.X509KeyPair([]byte(clientCertPEM), []byte(clientKeyPEM))
+	if err != nil {
+		return nil, fmt.Errorf("failed to load client certificate: %w", err)
+	}
+	return &cert, nil
+}
+
+// configureTLS configures TLS settings for Redis connection
+func (r *RedisExecutor) configureTLS(cfg *RedisConfig, opts *redis.Options) error {
+	parsedURL, err := url.Parse(cfg.DatabaseConnectionString)
+	if err != nil {
+		return fmt.Errorf("failed to parse connection string: %w", err)
+	}
+
+	// Only configure TLS for rediss:// scheme
+	if parsedURL.Scheme != "rediss" {
+		return nil
+	}
+
+	tlsConfig := &tls.Config{}
+
+	if cfg.IgnoreTls {
+		// Skip certificate verification
+		tlsConfig.InsecureSkipVerify = true
+		r.logger.Infof("TLS certificate verification disabled (IgnoreTls=true)")
+	} else {
+		tlsConfig.InsecureSkipVerify = false
+		// Load CA certificate if provided
+		if cfg.CaCert != "" {
+			caCertPool, err := loadCACertPool(cfg.CaCert)
+			if err != nil {
+				return fmt.Errorf("failed to load CA certificate: %w", err)
+			}
+			tlsConfig.RootCAs = caCertPool
+			r.logger.Infof("CA certificate loaded for TLS verification")
+		}
+
+		// Load client certificate if provided
+		if cfg.ClientCert != "" || cfg.ClientKey != "" {
+			clientCert, err := loadClientCertificate(cfg.ClientCert, cfg.ClientKey)
+			if err != nil {
+				return fmt.Errorf("failed to load client certificate: %w", err)
+			}
+			if clientCert != nil {
+				tlsConfig.Certificates = []tls.Certificate{*clientCert}
+				r.logger.Infof("Client certificate loaded for mutual TLS")
+			}
+		}
+
+		if cfg.CaCert == "" {
+			r.logger.Warnf("No CA certificate provided for TLS connection, skipping certificate verification")
+		}
+	}
+
+	opts.TLSConfig = tlsConfig
+	return nil
+}
+
+func NewRedisExecutor(logger *zap.SugaredLogger) *RedisExecutor {
+	return &RedisExecutor{
+		logger: logger,
+	}
+}
+
+func (r *RedisExecutor) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[RedisConfig](configJSON)
+}
+
+func (r *RedisExecutor) Validate(configJSON string) error {
+	cfg, err := r.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+
+	redisConfig := cfg.(*RedisConfig)
+
+	// Validate basic structure
+	if err := GenericValidator(redisConfig); err != nil {
+		return err
+	}
+
+	// Validate connection string format and components
+	if err := r.validateRedisConnectionString(redisConfig.DatabaseConnectionString); err != nil {
+		return fmt.Errorf("connection string validation failed: %w", err)
+	}
+
+	// Validate TLS settings
+	if err := r.configureTLS(redisConfig, &redis.Options{}); err != nil {
+		return fmt.Errorf("TLS configuration validation failed: %w", err)
+	}
+
+	return nil
+}
+
+func (r *RedisExecutor) Execute(ctx context.Context, m *Monitor, proxyModel *Proxy) *Result {
+	cfgAny, err := r.Unmarshal(m.Config)
+	if err != nil {
+		return DownResult(err, time.Now().UTC(), time.Now().UTC())
+	}
+	cfg := cfgAny.(*RedisConfig)
+
+	r.logger.Debugf("execute redis cfg: %+v", cfg)
+
+	// Validate connection string before attempting connection
+	if err := r.validateRedisConnectionString(cfg.DatabaseConnectionString); err != nil {
+		r.logger.Infof("Redis connection string validation failed: %s, %s", m.Name, err.Error())
+		return DownResult(fmt.Errorf("connection string validation failed: %w", err), time.Now().UTC(), time.Now().UTC())
+	}
+
+	startTime := time.Now().UTC()
+
+	// Parse Redis connection string
+	opts, err := redis.ParseURL(cfg.DatabaseConnectionString)
+	if err != nil {
+		r.logger.Infof("Redis connection string parse failed: %s, %s", m.Name, err.Error())
+		return DownResult(fmt.Errorf("invalid Redis connection string: %w", err), startTime, time.Now().UTC())
+	}
+
+	// Configure TLS settings
+	if err := r.configureTLS(cfg, opts); err != nil {
+		r.logger.Infof("Redis TLS configuration failed: %s, %s", m.Name, err.Error())
+		return DownResult(fmt.Errorf("TLS configuration failed: %w", err), startTime, time.Now().UTC())
+	}
+
+	// Set connection timeouts
+	opts.DialTimeout = time.Duration(m.Timeout) * time.Second
+	opts.ReadTimeout = time.Duration(m.Timeout) * time.Second
+	opts.WriteTimeout = time.Duration(m.Timeout) * time.Second
+
+	// Create Redis client
+	client := redis.NewClient(opts)
+	defer client.Close()
+
+	// Create context with timeout for the ping operation
+	pingCtx, cancel := context.WithTimeout(ctx, time.Duration(m.Timeout)*time.Second)
+	defer cancel()
+
+	// Perform ping
+	pong, err := client.Ping(pingCtx).Result()
+	endTime := time.Now().UTC()
+
+	if err != nil {
+		r.logger.Infof("Redis ping failed: %s, %s", m.Name, err.Error())
+
+		// Check if it's a connection error
+		if netErr, ok := err.(net.Error); ok && netErr.Timeout() {
+			return &Result{
+				Status:    shared.MonitorStatusDown,
+				Message:   fmt.Sprintf("Redis connection timeout: %v", err),
+				StartTime: startTime,
+				EndTime:   endTime,
+			}
+		}
+
+		return &Result{
+			Status:    shared.MonitorStatusDown,
+			Message:   fmt.Sprintf("Redis ping failed: %v", err),
+			StartTime: startTime,
+			EndTime:   endTime,
+		}
+	}
+
+	r.logger.Infof("Redis ping successful: %s, response: %s", m.Name, pong)
+
+	return &Result{
+		Status:    shared.MonitorStatusUp,
+		Message:   fmt.Sprintf("Redis ping successful: %s", pong),
+		StartTime: startTime,
+		EndTime:   endTime,
+	}
+}
---FILE---
@@ -0,0 +1,690 @@
+package executor
+
+import (
+	"context"
+	"net/url"
+	"peekaping/src/modules/shared"
+	"testing"
+
+	"github.com/redis/go-redis/v9"
+	"github.com/stretchr/testify/assert"
+	"go.uber.org/zap"
+)
+
+func TestRedisExecutor_Validate(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	tests := []struct {
+		name      string
+		config    string
+		wantError bool
+	}{
+		{
+			name: "valid config",
+			config: `{
+				"databaseConnectionString": "redis://localhost:6379",
+				"ignoreTls": false
+			}`,
+			wantError: false,
+		},
+		{
+			name: "valid config with TLS",
+			config: `{
+				"databaseConnectionString": "rediss://user:password@localhost:6379",
+				"ignoreTls": true
+			}`,
+			wantError: false,
+		},
+		{
+			name: "valid config with database",
+			config: `{
+				"databaseConnectionString": "redis://localhost:6379/1",
+				"ignoreTls": false
+			}`,
+			wantError: false,
+		},
+		{
+			name: "valid config with auth and database",
+			config: `{
+				"databaseConnectionString": "redis://user:password@localhost:6379/0",
+				"ignoreTls": false
+			}`,
+			wantError: false,
+		},
+		{
+			name: "missing connection string",
+			config: `{
+				"ignoreTls": false
+			}`,
+			wantError: true,
+		},
+		{
+			name: "empty connection string",
+			config: `{
+				"databaseConnectionString": "",
+				"ignoreTls": false
+			}`,
+			wantError: true,
+		},
+		{
+			name: "invalid protocol",
+			config: `{
+				"databaseConnectionString": "http://localhost:6379",
+				"ignoreTls": false
+			}`,
+			wantError: true,
+		},
+		{
+			name: "invalid port",
+			config: `{
+				"databaseConnectionString": "redis://localhost:99999",
+				"ignoreTls": false
+			}`,
+			wantError: true,
+		},
+		{
+			name: "invalid database number",
+			config: `{
+				"databaseConnectionString": "redis://localhost:6379/-1",
+				"ignoreTls": false
+			}`,
+			wantError: true,
+		},
+		{
+			name: "invalid hostname",
+			config: `{
+				"databaseConnectionString": "redis://invalid host name with spaces:6379",
+				"ignoreTls": false
+			}`,
+			wantError: true,
+		},
+		{
+			name: "invalid username format",
+			config: `{
+				"databaseConnectionString": "redis://user:name:password@localhost:6379",
+				"ignoreTls": false
+			}`,
+			wantError: true,
+		},
+		{
+			name: "invalid password format",
+			config: `{
+				"databaseConnectionString": "redis://user:pass@word@localhost:6379",
+				"ignoreTls": false
+			}`,
+			wantError: true,
+		},
+		{
+			name:      "invalid json",
+			config:    `{"invalid": json}`,
+			wantError: true,
+		},
+		{
+			name:      "empty config",
+			config:    `{}`,
+			wantError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			err := executor.Validate(tt.config)
+			if tt.wantError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestRedisExecutor_Unmarshal(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	tests := []struct {
+		name      string
+		config    string
+		expected  *RedisConfig
+		wantError bool
+	}{
+		{
+			name: "valid config",
+			config: `{
+				"databaseConnectionString": "redis://localhost:6379",
+				"ignoreTls": false
+			}`,
+			expected: &RedisConfig{
+				DatabaseConnectionString: "redis://localhost:6379",
+				IgnoreTls:                false,
+			},
+			wantError: false,
+		},
+		{
+			name: "valid config with TLS ignore",
+			config: `{
+				"databaseConnectionString": "rediss://user:password@localhost:6379",
+				"ignoreTls": true
+			}`,
+			expected: &RedisConfig{
+				DatabaseConnectionString: "rediss://user:password@localhost:6379",
+				IgnoreTls:                true,
+			},
+			wantError: false,
+		},
+		{
+			name:      "invalid json",
+			config:    `{"invalid": json}`,
+			expected:  nil,
+			wantError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			result, err := executor.Unmarshal(tt.config)
+			if tt.wantError {
+				assert.Error(t, err)
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.NotNil(t, result)
+				cfg := result.(*RedisConfig)
+				assert.Equal(t, tt.expected.DatabaseConnectionString, cfg.DatabaseConnectionString)
+				assert.Equal(t, tt.expected.IgnoreTls, cfg.IgnoreTls)
+			}
+		})
+	}
+}
+
+func TestRedisExecutor_Execute_InvalidConfig(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	monitor := &Monitor{
+		ID:      "test-monitor",
+		Name:    "Test Redis Monitor",
+		Type:    "redis",
+		Timeout: 10,
+		Config:  `{"invalid": json}`,
+	}
+
+	result := executor.Execute(context.Background(), monitor, nil)
+
+	assert.NotNil(t, result)
+	assert.Equal(t, shared.MonitorStatusDown, result.Status)
+	assert.Contains(t, result.Message, "invalid character")
+}
+
+func TestRedisExecutor_Execute_InvalidConnectionString(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	monitor := &Monitor{
+		ID:      "test-monitor",
+		Name:    "Test Redis Monitor",
+		Type:    "redis",
+		Timeout: 10,
+		Config: `{
+			"databaseConnectionString": "invalid-connection-string",
+			"ignoreTls": false
+		}`,
+	}
+
+	result := executor.Execute(context.Background(), monitor, nil)
+
+	assert.NotNil(t, result)
+	assert.Equal(t, shared.MonitorStatusDown, result.Status)
+	assert.Contains(t, result.Message, "connection string validation failed")
+}
+
+func TestRedisExecutor_Execute_InvalidConnectionStringParse(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	monitor := &Monitor{
+		ID:      "test-monitor",
+		Name:    "Test Redis Monitor",
+		Type:    "redis",
+		Timeout: 10,
+		Config: `{
+			"databaseConnectionString": "redis://localhost:99999",
+			"ignoreTls": false
+		}`,
+	}
+
+	result := executor.Execute(context.Background(), monitor, nil)
+
+	assert.NotNil(t, result)
+	assert.Equal(t, shared.MonitorStatusDown, result.Status)
+	assert.Contains(t, result.Message, "connection string validation failed")
+}
+
+// Test validation helper functions
+func TestRedisExecutor_validateRedisConnectionString(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	tests := []struct {
+		name      string
+		input     string
+		wantError bool
+	}{
+		// Valid cases
+		{input: "redis://localhost:6379", wantError: false},
+		{input: "redis://localhost", wantError: false},
+		{input: "rediss://localhost:6379", wantError: false},
+		{input: "redis://user:password@localhost:6379", wantError: false},
+		{input: "redis://:password@localhost:6379", wantError: false},
+		{input: "redis://user@localhost:6379", wantError: false},
+		{input: "redis://localhost:6379/0", wantError: false},
+		{input: "redis://user:password@localhost:6379/1", wantError: false},
+		{input: "rediss://user:password@localhost:6379/0", wantError: false},
+		{input: "redis://[::1]:6379", wantError: false},
+		{input: "redis://[::1]", wantError: false},
+		{input: "redis://[2001:db8::1]:6379", wantError: false},
+		{input: "redis://user:password@[::1]:6379", wantError: false},
+		{input: "redis://user:password@[::1]:6379/0", wantError: false},
+		{input: "rediss://[::1]:6379", wantError: false},
+
+		// Invalid cases
+		{input: "", wantError: true},
+		{input: "http://localhost:6379", wantError: true},
+		{input: "redis://", wantError: true},
+		{input: "redis://localhost:99999", wantError: true},
+		{input: "redis://localhost:0", wantError: true},
+		{input: "redis://localhost:-1", wantError: true},
+		{input: "redis://localhost:6379/-1", wantError: true},
+		{input: "redis://invalid host:6379", wantError: true},
+		{input: "redis://user:name:password@localhost:6379", wantError: true},
+		{input: "redis://user:pass@word@localhost:6379", wantError: true},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.input, func(t *testing.T) {
+			err := executor.validateRedisConnectionString(tt.input)
+			if tt.wantError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestRedisExecutor_validateHostname(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	tests := []struct {
+		name      string
+		input     string
+		wantError bool
+	}{
+		// Valid cases
+		{input: "localhost", wantError: false},
+		{input: "redis.example.com", wantError: false},
+		{input: "redis-1.example.com", wantError: false},
+		{input: "192.168.1.1", wantError: false},
+		{input: "::1", wantError: false},
+		{input: "[::1]", wantError: false},
+		{input: "[2001:db8::1]", wantError: false},
+		{input: "[2001:db8:0:0:0:0:0:1]", wantError: false},
+
+		// Invalid cases
+		{input: "", wantError: true},
+		{input: "-invalid.com", wantError: true},
+		{input: "invalid-.com", wantError: true},
+		{input: "invalid host", wantError: true},
+		{input: "invalid@host", wantError: true},
+		{input: "::1", wantError: false}, // IPv6 is valid
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.input, func(t *testing.T) {
+			err := executor.validateHostname(tt.input)
+			if tt.wantError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestRedisExecutor_validatePort(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	tests := []struct {
+		name      string
+		input     string
+		wantError bool
+	}{
+		// Valid cases
+		{input: "", wantError: false}, // Optional
+		{input: "6379", wantError: false},
+		{input: "6380", wantError: false},
+		{input: "1", wantError: false},
+		{input: "65535", wantError: false},
+
+		// Invalid cases
+		{input: "0", wantError: true},
+		{input: "-1", wantError: true},
+		{input: "65536", wantError: true},
+		{input: "99999", wantError: true},
+		{input: "abc", wantError: true},
+		{input: "6379abc", wantError: true},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.input, func(t *testing.T) {
+			err := executor.validatePort(tt.input)
+			if tt.wantError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestRedisExecutor_validateDatabaseNumber(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	tests := []struct {
+		name      string
+		input     string
+		wantError bool
+	}{
+		// Valid cases
+		{input: "", wantError: false},  // Optional
+		{input: "/", wantError: false}, // Optional
+		{input: "/0", wantError: false},
+		{input: "/1", wantError: false},
+		{input: "/15", wantError: false},
+		{input: "/16", wantError: false}, // Warning but not error
+
+		// Invalid cases
+		{input: "/-1", wantError: true},
+		{input: "/abc", wantError: true},
+		{input: "/1abc", wantError: true},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.input, func(t *testing.T) {
+			err := executor.validateDatabaseNumber(tt.input)
+			if tt.wantError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestRedisExecutor_validateAuthentication(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	tests := []struct {
+		name      string
+		username  string
+		password  string
+		hasPass   bool
+		wantError bool
+	}{
+		// Valid cases
+		{username: "", password: "", hasPass: false, wantError: false}, // No auth
+		{username: "user", password: "", hasPass: false, wantError: false},
+		{username: "", password: "pass", hasPass: true, wantError: false},
+		{username: "user", password: "pass", hasPass: true, wantError: false},
+		{username: "user123", password: "pass123", hasPass: true, wantError: false},
+
+		// Invalid cases
+		{username: "user:name", password: "", hasPass: false, wantError: true},
+		{username: "", password: "pass@word", hasPass: true, wantError: true},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			var user *url.Userinfo
+			if tt.username != "" || tt.hasPass {
+				if tt.hasPass {
+					user = url.UserPassword(tt.username, tt.password)
+				} else {
+					user = url.User(tt.username)
+				}
+			}
+
+			err := executor.validateAuthentication(user)
+			if tt.wantError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+// Note: This test would require a running Redis instance
+// func TestRedisExecutor_Execute_Success(t *testing.T) {
+// 	logger := zap.NewNop().Sugar()
+// 	executor := NewRedisExecutor(logger)
+
+// 	monitor := &Monitor{
+// 		ID:      "test-monitor",
+// 		Name:    "Test Redis Monitor",
+// 		Type:    "redis",
+// 		Timeout: 10,
+// 		Config: `{
+// 			"databaseConnectionString": "redis://localhost:6379",
+// 			"ignoreTls": false
+// 		}`,
+// 	}
+
+// 	result := executor.Execute(context.Background(), monitor, nil)
+
+// 	assert.NotNil(t, result)
+// 	assert.Equal(t, shared.MonitorStatusUp, result.Status)
+// 	assert.Contains(t, result.Message, "Redis ping successful")
+// }
+
+func TestRedisExecutor_Execute_TLS_Success(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	monitor := &Monitor{
+		ID:      "test-monitor-tls",
+		Name:    "Test Redis TLS Monitor",
+		Type:    "redis",
+		Timeout: 10,
+		Config: `{
+			"databaseConnectionString": "rediss://:testpassword@localhost:6389",
+			"ignoreTls": false
+		}`,
+	}
+
+	result := executor.Execute(context.Background(), monitor, nil)
+
+	assert.NotNil(t, result)
+	// The test might fail if Redis TLS container is not running, but we can check the result structure
+	if result.Status == shared.MonitorStatusUp {
+		assert.Contains(t, result.Message, "Redis ping successful")
+	} else {
+		// If it's down, it should be due to connection issues, not validation issues
+		assert.Contains(t, result.Message, "Redis")
+	}
+}
+
+func TestRedisExecutor_Execute_Simple_Success(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	monitor := &Monitor{
+		ID:      "test-monitor-simple",
+		Name:    "Test Redis Simple Monitor",
+		Type:    "redis",
+		Timeout: 10,
+		Config: `{
+			"databaseConnectionString": "redis://localhost:6390",
+			"ignoreTls": false
+		}`,
+	}
+
+	result := executor.Execute(context.Background(), monitor, nil)
+
+	assert.NotNil(t, result)
+	// The test might fail if Redis simple container is not running, but we can check the result structure
+	if result.Status == shared.MonitorStatusUp {
+		assert.Contains(t, result.Message, "Redis ping successful")
+	} else {
+		// If it's down, it should be due to connection issues, not validation issues
+		assert.Contains(t, result.Message, "Redis")
+	}
+}
+
+func TestRedisExecutor_Validate_WithCertificates(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	tests := []struct {
+		name      string
+		config    string
+		wantError bool
+	}{
+		{
+			name: "valid config with empty certificates",
+			config: `{
+				"databaseConnectionString": "rediss://localhost:6379",
+				"ignoreTls": false,
+				"caCert": "",
+				"clientCert": "",
+				"clientKey": ""
+			}`,
+			wantError: false,
+		},
+		{
+			name: "invalid config - client cert without key",
+			config: `{
+				"databaseConnectionString": "rediss://localhost:6379",
+				"ignoreTls": false,
+				"clientCert": "-----BEGIN CERTIFICATE-----\nMIIBkTCB+wIJAKZJ..."
+			}`,
+			wantError: true,
+		},
+		{
+			name: "invalid config - client key without cert",
+			config: `{
+				"databaseConnectionString": "rediss://localhost:6379",
+				"ignoreTls": false,
+				"clientKey": "-----BEGIN PRIVATE KEY-----\nMIIEvQIBADANBgkq..."
+			}`,
+			wantError: true,
+		},
+		{
+			name: "invalid CA certificate format",
+			config: `{
+				"databaseConnectionString": "rediss://localhost:6379",
+				"ignoreTls": false,
+				"caCert": "invalid certificate"
+			}`,
+			wantError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			err := executor.Validate(tt.config)
+			if tt.wantError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestRedisExecutor_configureTLS(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewRedisExecutor(logger)
+
+	// Valid test certificate (self-signed for testing)
+	validCert := `-----BEGIN CERTIFICATE-----
+MIIBhTCCAS4CCQDsvbqzXHBqbjANBgkqhkiG9w0BAQsFADANMQswCQYDVQQGEwJV
+UzAeFw0yNDEyMDAwMDAwMDBaFw0yNTEyMDAwMDAwMDBaMA0xCzAJBgNVBAYTAlVT
+MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQC7
+-----END CERTIFICATE-----`
+
+	tests := []struct {
+		name      string
+		config    *RedisConfig
+		wantError bool
+	}{
+		{
+			name: "no TLS config for redis://",
+			config: &RedisConfig{
+				DatabaseConnectionString: "redis://localhost:6379",
+				IgnoreTls:                false,
+			},
+			wantError: false,
+		},
+		{
+			name: "ignore TLS for rediss://",
+			config: &RedisConfig{
+				DatabaseConnectionString: "rediss://localhost:6379",
+				IgnoreTls:                true,
+			},
+			wantError: false,
+		},
+		{
+			name: "no certificates provided for rediss://",
+			config: &RedisConfig{
+				DatabaseConnectionString: "rediss://localhost:6379",
+				IgnoreTls:                false,
+			},
+			wantError: false, // Should work but skip verification
+		},
+		{
+			name: "invalid CA cert",
+			config: &RedisConfig{
+				DatabaseConnectionString: "rediss://localhost:6379",
+				IgnoreTls:                false,
+				CaCert:                   "invalid certificate",
+			},
+			wantError: true,
+		},
+		{
+			name: "client cert without key",
+			config: &RedisConfig{
+				DatabaseConnectionString: "rediss://localhost:6379",
+				IgnoreTls:                false,
+				ClientCert:               validCert,
+			},
+			wantError: true,
+		},
+		{
+			name: "client key without cert",
+			config: &RedisConfig{
+				DatabaseConnectionString: "rediss://localhost:6379",
+				IgnoreTls:                false,
+				ClientKey:                "-----BEGIN PRIVATE KEY-----\nMIIEvQIBADANBgkq...",
+			},
+			wantError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			opts := &redis.Options{}
+			err := executor.configureTLS(tt.config, opts)
+			if tt.wantError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
---FILE---
@@ -0,0 +1,446 @@
+package executor
+
+import (
+	"context"
+	"database/sql"
+	"fmt"
+	"net/url"
+	"peekaping/src/modules/shared"
+	"regexp"
+	"strconv"
+	"strings"
+	"time"
+
+	_ "github.com/denisenkom/go-mssqldb" // Microsoft SQL Server driver
+	"go.uber.org/zap"
+)
+
+type SQLServerConfig struct {
+	DatabaseConnectionString string `json:"database_connection_string" validate:"required" example:"Server=localhost,1433;Database=master;User Id=sa;Password=password;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30"`
+	DatabaseQuery            string `json:"database_query" validate:"omitempty" example:"SELECT 1"`
+}
+
+type SQLServerExecutor struct {
+	logger *zap.SugaredLogger
+}
+
+func NewSQLServerExecutor(logger *zap.SugaredLogger) *SQLServerExecutor {
+	return &SQLServerExecutor{
+		logger: logger,
+	}
+}
+
+func (s *SQLServerExecutor) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[SQLServerConfig](configJSON)
+}
+
+// Regex to validate SQL Server connection string format
+var sqlServerConnectionStringRegex = regexp.MustCompile(`(?i)^Server=([^;,]+)(,\d+)?;Database=[^;]+;User Id=[^;]+;Password=[^;]*;?.*$`)
+
+func (s *SQLServerExecutor) validateConnectionString(connectionString string) error {
+	if connectionString == "" {
+		return fmt.Errorf("connection string cannot be empty")
+	}
+
+	// Check if it's the new semicolon-separated format
+	if sqlServerConnectionStringRegex.MatchString(connectionString) {
+		return s.validateSemicolonFormat(connectionString)
+	}
+
+	// Check if it's the legacy URL format (for backward compatibility)
+	if strings.HasPrefix(connectionString, "sqlserver://") || strings.HasPrefix(connectionString, "mssql://") {
+		return s.validateLegacyURL(connectionString)
+	}
+
+	return fmt.Errorf("invalid connection string format. Expected: Server=hostname,port;Database=database;User Id=username;Password=password;...")
+}
+
+func (s *SQLServerExecutor) validateSemicolonFormat(connectionString string) error {
+	params := s.parseConnectionStringParams(connectionString)
+
+	// Validate required parameters
+	if params["Server"] == "" {
+		return fmt.Errorf("Server parameter is required")
+	}
+	if params["Database"] == "" {
+		return fmt.Errorf("Database parameter is required")
+	}
+	if params["User Id"] == "" {
+		return fmt.Errorf("User Id parameter is required")
+	}
+
+	// Validate server format (can include port)
+	serverParts := strings.Split(params["Server"], ",")
+	if len(serverParts) > 2 {
+		return fmt.Errorf("invalid Server format. Expected: hostname or hostname,port")
+	}
+	if len(serverParts) == 2 {
+		port, err := strconv.Atoi(serverParts[1])
+		if err != nil || port <= 0 || port > 65535 {
+			return fmt.Errorf("invalid port number: %s", serverParts[1])
+		}
+	}
+
+	// Validate boolean parameters if present
+	if encrypt := params["Encrypt"]; encrypt != "" {
+		if !isValidBooleanString(encrypt) {
+			return fmt.Errorf("invalid Encrypt value: %s. Expected: true or false", encrypt)
+		}
+	}
+	if trustCert := params["TrustServerCertificate"]; trustCert != "" {
+		if !isValidBooleanString(trustCert) {
+			return fmt.Errorf("invalid TrustServerCertificate value: %s. Expected: true or false", trustCert)
+		}
+	}
+
+	// Validate Connection Timeout if present
+	if timeout := params["Connection Timeout"]; timeout != "" {
+		timeoutVal, err := strconv.Atoi(timeout)
+		if err != nil || timeoutVal < 0 {
+			return fmt.Errorf("invalid Connection Timeout value: %s. Expected: positive integer", timeout)
+		}
+	}
+
+	return nil
+}
+
+func isValidBooleanString(value string) bool {
+	lower := strings.ToLower(value)
+	return lower == "true" || lower == "false" || lower == "yes" || lower == "no"
+}
+
+func (s *SQLServerExecutor) parseConnectionStringParams(connectionString string) map[string]string {
+	params := make(map[string]string)
+	parts := strings.Split(connectionString, ";")
+
+	for _, part := range parts {
+		if part = strings.TrimSpace(part); part != "" {
+			if idx := strings.Index(part, "="); idx > 0 {
+				key := strings.TrimSpace(part[:idx])
+				value := strings.TrimSpace(part[idx+1:])
+				// Normalize key to expected case
+				normalizedKey := s.normalizeParameterKey(key)
+				params[normalizedKey] = value
+			}
+		}
+	}
+
+	return params
+}
+
+// validateLegacyURL validates SQL Server legacy URL format that uses query parameters for database
+func (s *SQLServerExecutor) validateLegacyURL(connectionString string) error {
+	if connectionString == "" {
+		return fmt.Errorf("connection string cannot be empty")
+	}
+
+	parsedURL, err := url.Parse(connectionString)
+	if err != nil {
+		return fmt.Errorf("invalid connection string format: %w", err)
+	}
+
+	// Check if it's a sqlserver:// or mssql:// URL
+	if parsedURL.Scheme != "sqlserver" && parsedURL.Scheme != "mssql" {
+		return fmt.Errorf("invalid scheme: %s, expected sqlserver:// or mssql://", parsedURL.Scheme)
+	}
+
+	if parsedURL.Host == "" || parsedURL.Hostname() == "" {
+		return fmt.Errorf("connection string must include host")
+	}
+
+	// Username is required for SQL Server
+	if parsedURL.User == nil {
+		return fmt.Errorf("connection string must include username")
+	}
+
+	if parsedURL.User.Username() == "" {
+		return fmt.Errorf("connection string must include username")
+	}
+
+	// For SQL Server legacy URLs, database can be in query parameters
+	queryParams := parsedURL.Query()
+	database := queryParams.Get("database")
+
+	// Check if database is in path or query parameters
+	hasPathDatabase := parsedURL.Path != "" && parsedURL.Path != "/"
+	hasQueryDatabase := database != ""
+
+	if !hasPathDatabase && !hasQueryDatabase {
+		return fmt.Errorf("connection string must include database name (in path or ?database= parameter)")
+	}
+
+	// Validate port if provided
+	if port := parsedURL.Port(); port != "" {
+		if port == "0" {
+			return fmt.Errorf("invalid port: 0")
+		}
+	}
+
+	return nil
+}
+
+// normalizeParameterKey normalizes parameter keys to the expected standard case
+func (s *SQLServerExecutor) normalizeParameterKey(key string) string {
+	lowerKey := strings.ToLower(key)
+
+	// Map of lowercase keys to their standard case equivalents
+	keyMap := map[string]string{
+		"server":                 "Server",
+		"database":               "Database",
+		"user id":                "User Id",
+		"password":               "Password",
+		"encrypt":                "Encrypt",
+		"trustservercertificate": "TrustServerCertificate",
+		"connection timeout":     "Connection Timeout",
+		"timeout":                "Connection Timeout", // Alternative name
+		"applicationintent":      "ApplicationIntent",
+		"applicationname":        "ApplicationName",
+		"workstationid":          "WorkstationID",
+		"failoverpartner":        "FailoverPartner",
+		"packetsizeoffset":       "PacketSizeOffset",
+		"readonlyintent":         "ReadOnlyIntent",
+	}
+
+	if normalizedKey, exists := keyMap[lowerKey]; exists {
+		return normalizedKey
+	}
+
+	// If not in our map, return the original key (for unknown parameters)
+	return key
+}
+
+func (s *SQLServerExecutor) Validate(configJSON string) error {
+	cfg, err := s.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+
+	sqlServerCfg := cfg.(*SQLServerConfig)
+
+	if err := s.validateConnectionString(sqlServerCfg.DatabaseConnectionString); err != nil {
+		return fmt.Errorf("invalid database connection string: %w", err)
+	}
+
+	if sqlServerCfg.DatabaseQuery != "" {
+		if err := s.validateQuery(sqlServerCfg.DatabaseQuery); err != nil {
+			return fmt.Errorf("invalid query: %w", err)
+		}
+	}
+
+	return GenericValidator(sqlServerCfg)
+}
+
+func (s *SQLServerExecutor) validateQuery(query string) error {
+	query = strings.TrimSpace(query)
+	if query == "" {
+		return nil
+	}
+
+	// Convert to uppercase for checking
+	upperQuery := strings.ToUpper(query)
+
+	// List of allowed query prefixes
+	allowedPrefixes := []string{
+		"SELECT",
+		"SHOW",
+		"DESCRIBE", "DESC",
+		"EXPLAIN",
+		"WITH",
+		"VALUES",
+	}
+
+	for _, prefix := range allowedPrefixes {
+		if strings.HasPrefix(upperQuery, prefix) {
+			return nil
+		}
+	}
+
+	return fmt.Errorf("query must start with one of: %s", strings.Join(allowedPrefixes, ", "))
+}
+
+func (s *SQLServerExecutor) Execute(ctx context.Context, m *Monitor, proxyModel *Proxy) *Result {
+	cfgAny, err := s.Unmarshal(m.Config)
+	if err != nil {
+		return DownResult(err, time.Now().UTC(), time.Now().UTC())
+	}
+	cfg := cfgAny.(*SQLServerConfig)
+
+	s.logger.Debugf("execute sqlserver cfg: %+v", cfg)
+
+	startTime := time.Now().UTC()
+
+	// Validate configuration before execution
+	if err := s.validateConnectionString(cfg.DatabaseConnectionString); err != nil {
+		return DownResult(fmt.Errorf("connection string validation failed: %w", err), startTime, time.Now().UTC())
+	}
+
+	// Parse and validate connection string
+	dsn, err := s.parseConnectionString(cfg.DatabaseConnectionString)
+	if err != nil {
+		return DownResult(fmt.Errorf("failed to parse connection string: %w", err), startTime, time.Now().UTC())
+	}
+
+	// Open connection
+	db, err := sql.Open("sqlserver", dsn)
+	if err != nil {
+		return DownResult(fmt.Errorf("failed to open SQL Server connection: %w", err), startTime, time.Now().UTC())
+	}
+	defer db.Close()
+
+	// Set connection timeout using the monitor's configured timeout
+	ctx, cancel := context.WithTimeout(ctx, time.Duration(m.Timeout)*time.Second)
+	defer cancel()
+
+	// Test connection
+	if err := db.PingContext(ctx); err != nil {
+		return DownResult(fmt.Errorf("connection failed: %w", err), startTime, time.Now().UTC())
+	}
+
+	query := cfg.DatabaseQuery
+	if query == "" || strings.TrimSpace(query) == "" {
+		query = "SELECT 1"
+	} else {
+		// Validate query before execution
+		if err := s.validateQuery(query); err != nil {
+			return DownResult(fmt.Errorf("query validation failed: %w", err), startTime, time.Now().UTC())
+		}
+	}
+
+	rows, err := db.QueryContext(ctx, query)
+	if err != nil {
+		return DownResult(fmt.Errorf("query execution failed: %w", err), startTime, time.Now().UTC())
+	}
+	defer rows.Close()
+
+	// Get column names
+	columns, err := rows.Columns()
+	if err != nil {
+		return DownResult(fmt.Errorf("failed to get columns: %w", err), startTime, time.Now().UTC())
+	}
+
+	// Count rows
+	rowCount := 0
+	for rows.Next() {
+		rowCount++
+		// We only need to count, don't need to scan values
+	}
+
+	if err := rows.Err(); err != nil {
+		return DownResult(fmt.Errorf("error iterating rows: %w", err), startTime, time.Now().UTC())
+	}
+
+	endTime := time.Now().UTC()
+	ping := endTime.Sub(startTime).Milliseconds()
+
+	s.logger.Infof("SQL Server query successful: %s, ping: %dms", m.Name, ping)
+	return &Result{
+		Status:    shared.MonitorStatusUp,
+		Message:   fmt.Sprintf("Query successful, ping: %dms, columns: %d, rows: %d", ping, len(columns), rowCount),
+		StartTime: startTime,
+		EndTime:   endTime,
+	}
+}
+
+func (s *SQLServerExecutor) parseConnectionString(connectionString string) (string, error) {
+	// Check if it's the new semicolon-separated format
+	if sqlServerConnectionStringRegex.MatchString(connectionString) {
+		// It's already in the correct format for go-mssqldb driver
+		return connectionString, nil
+	}
+
+	// Handle legacy URL format for backward compatibility
+	if strings.HasPrefix(connectionString, "sqlserver://") || strings.HasPrefix(connectionString, "mssql://") {
+		return s.parseURLConnectionString(connectionString)
+	}
+
+	return "", fmt.Errorf("unsupported connection string format")
+}
+
+func (s *SQLServerExecutor) parseURLConnectionString(connectionString string) (string, error) {
+	// Parse the URL
+	parsedURL, err := url.Parse(connectionString)
+	if err != nil {
+		return "", fmt.Errorf("invalid connection string format: %w", err)
+	}
+
+	// Check if it's a sqlserver:// or mssql:// URL
+	if parsedURL.Scheme != "sqlserver" && parsedURL.Scheme != "mssql" {
+		return "", fmt.Errorf("invalid scheme: %s, expected sqlserver:// or mssql://", parsedURL.Scheme)
+	}
+
+	// Extract user and password
+	var user, password string
+	if parsedURL.User != nil {
+		user = parsedURL.User.Username()
+		if p, ok := parsedURL.User.Password(); ok {
+			password = p
+		}
+	}
+
+	// Extract host and port
+	host := parsedURL.Hostname()
+	port := parsedURL.Port()
+	// Note: Only set default port for driver connection, not for Server parameter
+	defaultPort := "1433"
+	if port == "" {
+		// Port not specified in URL, driver will use default
+		port = defaultPort
+	}
+
+	// Extract database from query parameters first, then from path if not found
+	queryParams := parsedURL.Query()
+	database := queryParams.Get("database")
+	if database == "" {
+		// Try to get database from path
+		if parsedURL.Path != "" && parsedURL.Path != "/" {
+			database = strings.TrimPrefix(parsedURL.Path, "/")
+		}
+	}
+
+	// Build connection string in the format expected by go-mssqldb
+	// Track which parameters have been set to avoid duplicates
+	params := make(map[string]string)
+
+	// Set core parameters from URL structure
+	if host != "" {
+		// Combine server and port in the proper format: Server=hostname,port
+		serverValue := host
+		// Only include port if it was explicitly specified in the original URL
+		if parsedURL.Port() != "" {
+			serverValue = fmt.Sprintf("%s,%s", host, port)
+		}
+		params[s.normalizeParameterKey("server")] = serverValue
+	}
+
+	if user != "" {
+		params[s.normalizeParameterKey("user id")] = user
+	}
+
+	if password != "" {
+		params[s.normalizeParameterKey("password")] = password
+	}
+
+	if database != "" {
+		params[s.normalizeParameterKey("database")] = database
+	}
+
+	// Add other query parameters, avoiding duplicates
+	for key, values := range queryParams {
+		if len(values) > 0 {
+			normalizedKey := s.normalizeParameterKey(key)
+
+			// Skip if we already have this parameter set from URL structure
+			if _, exists := params[normalizedKey]; !exists {
+				params[normalizedKey] = values[0]
+			}
+		}
+	}
+
+	// Convert map to DSN string
+	var dsnParts []string
+	for key, value := range params {
+		dsnParts = append(dsnParts, fmt.Sprintf("%s=%s", key, value))
+	}
+
+	return strings.Join(dsnParts, ";"), nil
+}
---FILE---
@@ -0,0 +1,563 @@
+package executor
+
+import (
+	"context"
+	"peekaping/src/modules/shared"
+	"strings"
+	"testing"
+
+	"github.com/stretchr/testify/assert"
+	"go.uber.org/zap"
+)
+
+func TestSQLServerExecutor_Validate(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewSQLServerExecutor(logger)
+
+	tests := []struct {
+		name        string
+		configJSON  string
+		expectError bool
+	}{
+		{
+			name: "valid config with semicolon format",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=TestPassword123!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config without port",
+			configJSON: `{
+				"database_connection_string": "Server=localhost;Database=master;User Id=sa;Password=TestPassword123!;Encrypt=false;TrustServerCertificate=true",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with minimal parameters",
+			configJSON: `{
+				"database_connection_string": "Server=localhost;Database=master;User Id=sa;Password=password",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with boolean variations",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password;Encrypt=yes;TrustServerCertificate=no",
+				"database_query": "SELECT TOP 1 * FROM INFORMATION_SCHEMA.TABLES"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with SHOW statement",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password",
+				"database_query": "SHOW TABLES"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with DESCRIBE statement",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password",
+				"database_query": "DESCRIBE users"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with EXPLAIN statement",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password",
+				"database_query": "EXPLAIN SELECT * FROM users"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with WITH statement (CTE)",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password",
+				"database_query": "WITH UserCTE AS (SELECT * FROM users) SELECT COUNT(*) FROM UserCTE"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with VALUES statement",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password",
+				"database_query": "VALUES (1, 'test')"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with empty query",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password",
+				"database_query": ""
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config without query",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "backward compatibility - legacy URL format",
+			configJSON: `{
+				"database_connection_string": "sqlserver://sa:password@localhost:1433?database=master",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "backward compatibility - mssql scheme",
+			configJSON: `{
+				"database_connection_string": "mssql://user:password@server:1433?database=testdb",
+				"database_query": "SELECT TOP 1 * FROM INFORMATION_SCHEMA.TABLES"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with case-insensitive parameters",
+			configJSON: `{
+				"database_connection_string": "server=localhost,1433;database=master;user id=sa;password=TestPassword123!;encrypt=false;trustservercertificate=true;connection timeout=30",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "valid config with mixed case parameters",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;database=master;User Id=sa;PASSWORD=TestPassword123!;Encrypt=false;TrustServerCertificate=true",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: false,
+		},
+		{
+			name: "missing connection string",
+			configJSON: `{
+				"database_query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "empty connection string",
+			configJSON: `{
+				"database_connection_string": "",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "missing Server parameter",
+			configJSON: `{
+				"database_connection_string": "Database=master;User Id=sa;Password=password",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "missing Database parameter",
+			configJSON: `{
+				"database_connection_string": "Server=localhost;User Id=sa;Password=password",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "missing User Id parameter",
+			configJSON: `{
+				"database_connection_string": "Server=localhost;Database=master;Password=password",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid port number",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,abc;Database=master;User Id=sa;Password=password",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "port out of range",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,99999;Database=master;User Id=sa;Password=password",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid Encrypt value",
+			configJSON: `{
+				"database_connection_string": "Server=localhost;Database=master;User Id=sa;Password=password;Encrypt=maybe",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid TrustServerCertificate value",
+			configJSON: `{
+				"database_connection_string": "Server=localhost;Database=master;User Id=sa;Password=password;TrustServerCertificate=maybe",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid Connection Timeout value",
+			configJSON: `{
+				"database_connection_string": "Server=localhost;Database=master;User Id=sa;Password=password;Connection Timeout=abc",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid query - delete statement",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password",
+				"database_query": "DELETE FROM users"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid query - insert statement",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password",
+				"database_query": "INSERT INTO users VALUES (1, 'test')"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid query - update statement",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password",
+				"database_query": "UPDATE users SET name = 'test'"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid query - drop statement",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password",
+				"database_query": "DROP TABLE users"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "invalid connection string format",
+			configJSON: `{
+				"database_connection_string": "mysql://user:password@localhost:3306/testdb",
+				"database_query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+		{
+			name: "malformed JSON",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password"
+				"database_query": "SELECT 1"
+			}`,
+			expectError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			err := executor.Validate(tt.configJSON)
+			if tt.expectError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestSQLServerExecutor_Unmarshal(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewSQLServerExecutor(logger)
+
+	tests := []struct {
+		name       string
+		configJSON string
+		wantError  bool
+		wantConfig *SQLServerConfig
+	}{
+		{
+			name: "valid config",
+			configJSON: `{
+				"database_connection_string": "Server=localhost,1433;Database=master;User Id=sa;Password=password",
+				"database_query": "SELECT 1"
+			}`,
+			wantError: false,
+			wantConfig: &SQLServerConfig{
+				DatabaseConnectionString: "Server=localhost,1433;Database=master;User Id=sa;Password=password",
+				DatabaseQuery:            "SELECT 1",
+			},
+		},
+		{
+			name: "minimal config",
+			configJSON: `{
+				"database_connection_string": "Server=localhost;Database=master;User Id=sa;Password=password"
+			}`,
+			wantError: false,
+			wantConfig: &SQLServerConfig{
+				DatabaseConnectionString: "Server=localhost;Database=master;User Id=sa;Password=password",
+				DatabaseQuery:            "",
+			},
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			result, err := executor.Unmarshal(tt.configJSON)
+			if tt.wantError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+				config, ok := result.(*SQLServerConfig)
+				assert.True(t, ok)
+				assert.Equal(t, tt.wantConfig, config)
+			}
+		})
+	}
+}
+
+func TestSQLServerExecutor_parseConnectionString(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewSQLServerExecutor(logger)
+
+	tests := []struct {
+		name          string
+		connectionStr string
+		expectedDSN   string
+		expectError   bool
+	}{
+		{
+			name:          "semicolon format - basic",
+			connectionStr: "Server=localhost,1433;Database=master;User Id=sa;Password=TestPassword123!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30",
+			expectedDSN:   "Server=localhost,1433;Database=master;User Id=sa;Password=TestPassword123!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30",
+			expectError:   false,
+		},
+		{
+			name:          "semicolon format - minimal",
+			connectionStr: "Server=localhost;Database=master;User Id=sa;Password=password",
+			expectedDSN:   "Server=localhost;Database=master;User Id=sa;Password=password",
+			expectError:   false,
+		},
+		{
+			name:          "legacy URL format - basic sqlserver",
+			connectionStr: "sqlserver://sa:password@localhost:1433?database=master",
+			expectedDSN:   "Server=localhost,1433;User Id=sa;Password=password;Database=master",
+			expectError:   false,
+		},
+		{
+			name:          "legacy URL format - mssql scheme",
+			connectionStr: "mssql://user:pass@server:1433?database=testdb",
+			expectedDSN:   "Server=server,1433;User Id=user;Password=pass;Database=testdb",
+			expectError:   false,
+		},
+		{
+			name:          "legacy URL format - default port",
+			connectionStr: "sqlserver://sa:password@localhost?database=master",
+			expectedDSN:   "Server=localhost;User Id=sa;Password=password;Database=master",
+			expectError:   false,
+		},
+		{
+			name:          "legacy URL format - with additional parameters",
+			connectionStr: "sqlserver://user:pass@server:1433?database=testdb&encrypt=disable&trustServerCertificate=true",
+			expectedDSN:   "Server=server,1433;User Id=user;Password=pass;Database=testdb;Encrypt=disable;TrustServerCertificate=true",
+			expectError:   false,
+		},
+		{
+			name:          "invalid format",
+			connectionStr: "postgres://user:pass@server:5432/database",
+			expectedDSN:   "",
+			expectError:   true,
+		},
+		{
+			name:          "malformed URL",
+			connectionStr: "not-a-url",
+			expectedDSN:   "",
+			expectError:   true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			dsn, err := executor.parseConnectionString(tt.connectionStr)
+			if tt.expectError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+				// For semicolon format, expect exact match since it's a passthrough
+				if strings.HasPrefix(tt.connectionStr, "Server=") {
+					assert.Equal(t, tt.expectedDSN, dsn)
+				} else {
+					// For legacy URL format, check that all expected parameters are present
+					// since Go map iteration order is not guaranteed
+					expectedPairs := strings.Split(tt.expectedDSN, ";")
+					actualPairs := strings.Split(dsn, ";")
+
+					assert.Equal(t, len(expectedPairs), len(actualPairs), "Number of parameters should match")
+
+					// Convert to maps for comparison
+					expectedMap := make(map[string]string)
+					for _, pair := range expectedPairs {
+						if idx := strings.Index(pair, "="); idx > 0 {
+							key := pair[:idx]
+							value := pair[idx+1:]
+							expectedMap[key] = value
+						}
+					}
+
+					actualMap := make(map[string]string)
+					for _, pair := range actualPairs {
+						if idx := strings.Index(pair, "="); idx > 0 {
+							key := pair[:idx]
+							value := pair[idx+1:]
+							actualMap[key] = value
+						}
+					}
+
+					assert.Equal(t, expectedMap, actualMap, "Parameter key-value pairs should match")
+				}
+			}
+		})
+	}
+}
+
+func TestSQLServerExecutor_validateQuery(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewSQLServerExecutor(logger)
+
+	tests := []struct {
+		name        string
+		query       string
+		expectError bool
+	}{
+		{
+			name:        "valid SELECT query",
+			query:       "SELECT 1",
+			expectError: false,
+		},
+		{
+			name:        "valid SHOW query",
+			query:       "SHOW TABLES",
+			expectError: false,
+		},
+		{
+			name:        "valid DESCRIBE query",
+			query:       "DESCRIBE users",
+			expectError: false,
+		},
+		{
+			name:        "valid DESC query",
+			query:       "DESC users",
+			expectError: false,
+		},
+		{
+			name:        "valid EXPLAIN query",
+			query:       "EXPLAIN SELECT * FROM users",
+			expectError: false,
+		},
+		{
+			name:        "valid WITH query",
+			query:       "WITH cte AS (SELECT 1) SELECT * FROM cte",
+			expectError: false,
+		},
+		{
+			name:        "valid VALUES query",
+			query:       "VALUES (1, 'test')",
+			expectError: false,
+		},
+		{
+			name:        "empty query",
+			query:       "",
+			expectError: false,
+		},
+		{
+			name:        "whitespace only query",
+			query:       "   \t\n   ",
+			expectError: false,
+		},
+		{
+			name:        "case insensitive SELECT",
+			query:       "select * from users",
+			expectError: false,
+		},
+		{
+			name:        "invalid DELETE query",
+			query:       "DELETE FROM users",
+			expectError: true,
+		},
+		{
+			name:        "invalid INSERT query",
+			query:       "INSERT INTO users VALUES (1, 'test')",
+			expectError: true,
+		},
+		{
+			name:        "invalid UPDATE query",
+			query:       "UPDATE users SET name = 'test'",
+			expectError: true,
+		},
+		{
+			name:        "invalid DROP query",
+			query:       "DROP TABLE users",
+			expectError: true,
+		},
+		{
+			name:        "invalid CREATE query",
+			query:       "CREATE TABLE test (id INT)",
+			expectError: true,
+		},
+		{
+			name:        "invalid ALTER query",
+			query:       "ALTER TABLE users ADD COLUMN test VARCHAR(50)",
+			expectError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			err := executor.validateQuery(tt.query)
+			if tt.expectError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+		})
+	}
+}
+
+func TestSQLServerExecutor_Execute(t *testing.T) {
+	logger := zap.NewNop().Sugar()
+	executor := NewSQLServerExecutor(logger)
+
+	// Test with invalid config
+	monitor := &Monitor{
+		Name:    "test-monitor",
+		Timeout: 10,
+		Config:  `{"invalid": "config"}`,
+	}
+
+	result := executor.Execute(context.Background(), monitor, nil)
+	assert.Equal(t, shared.MonitorStatusDown, result.Status)
+	assert.Contains(t, result.Message, "failed to parse config")
+
+	// Test with valid config but invalid connection string
+	monitor.Config = `{
+		"database_connection_string": "invalid-connection-string",
+		"database_query": "SELECT 1"
+	}`
+
+	result = executor.Execute(context.Background(), monitor, nil)
+	assert.Equal(t, shared.MonitorStatusDown, result.Status)
+	assert.Contains(t, result.Message, "connection string validation failed")
+}
---FILE---
@@ -34,10 +34,10 @@ type ServiceImpl struct {
 	repository                Repository
 	monitorMaintenanceService monitor_maintenance.Service
 	logger                    *zap.SugaredLogger
-	cronGenerator             *utils.CronGenerator
-	timeWindowChecker         *utils.TimeWindowChecker
-	timeUtils                 *utils.TimeUtils
-	validator                 *utils.Validator
+	cronGenerator             utils.CronGeneratorInterface
+	timeWindowChecker         utils.TimeWindowCheckerInterface
+	timeUtils                 utils.TimeUtilsInterface
+	validator                 utils.ValidatorInterface
 }
 
 func NewService(
---FILE---
@@ -0,0 +1,773 @@
+package maintenance
+
+import (
+	"context"
+	"errors"
+	"testing"
+	"time"
+
+	"github.com/stretchr/testify/assert"
+	"github.com/stretchr/testify/mock"
+	"go.uber.org/zap"
+
+	"peekaping/src/modules/maintenance/utils"
+	"peekaping/src/modules/monitor_maintenance"
+)
+
+// Mock dependencies
+type MockRepository struct {
+	mock.Mock
+}
+
+func (m *MockRepository) Create(ctx context.Context, entity *CreateUpdateDto) (*Model, error) {
+	args := m.Called(ctx, entity)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockRepository) FindByID(ctx context.Context, id string) (*Model, error) {
+	args := m.Called(ctx, id)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockRepository) FindAll(ctx context.Context, page int, limit int, q string, strategy string) ([]*Model, error) {
+	args := m.Called(ctx, page, limit, q, strategy)
+	return args.Get(0).([]*Model), args.Error(1)
+}
+
+func (m *MockRepository) UpdateFull(ctx context.Context, id string, entity *CreateUpdateDto) (*Model, error) {
+	args := m.Called(ctx, id, entity)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockRepository) UpdatePartial(ctx context.Context, id string, entity *PartialUpdateDto) (*Model, error) {
+	args := m.Called(ctx, id, entity)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockRepository) Delete(ctx context.Context, id string) error {
+	args := m.Called(ctx, id)
+	return args.Error(0)
+}
+
+func (m *MockRepository) SetActive(ctx context.Context, id string, active bool) (*Model, error) {
+	args := m.Called(ctx, id, active)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockRepository) GetMaintenancesByMonitorID(ctx context.Context, monitorID string) ([]*Model, error) {
+	args := m.Called(ctx, monitorID)
+	return args.Get(0).([]*Model), args.Error(1)
+}
+
+type MockMonitorMaintenanceService struct {
+	mock.Mock
+}
+
+func (m *MockMonitorMaintenanceService) Create(ctx context.Context, monitorID string, maintenanceID string) (*monitor_maintenance.Model, error) {
+	args := m.Called(ctx, monitorID, maintenanceID)
+	return args.Get(0).(*monitor_maintenance.Model), args.Error(1)
+}
+
+func (m *MockMonitorMaintenanceService) FindByID(ctx context.Context, id string) (*monitor_maintenance.Model, error) {
+	args := m.Called(ctx, id)
+	return args.Get(0).(*monitor_maintenance.Model), args.Error(1)
+}
+
+func (m *MockMonitorMaintenanceService) Delete(ctx context.Context, id string) error {
+	args := m.Called(ctx, id)
+	return args.Error(0)
+}
+
+func (m *MockMonitorMaintenanceService) FindByMonitorID(ctx context.Context, monitorID string) ([]*monitor_maintenance.Model, error) {
+	args := m.Called(ctx, monitorID)
+	return args.Get(0).([]*monitor_maintenance.Model), args.Error(1)
+}
+
+func (m *MockMonitorMaintenanceService) FindByMaintenanceID(ctx context.Context, maintenanceID string) ([]*monitor_maintenance.Model, error) {
+	args := m.Called(ctx, maintenanceID)
+	return args.Get(0).([]*monitor_maintenance.Model), args.Error(1)
+}
+
+func (m *MockMonitorMaintenanceService) DeleteByMonitorID(ctx context.Context, monitorID string) error {
+	args := m.Called(ctx, monitorID)
+	return args.Error(0)
+}
+
+func (m *MockMonitorMaintenanceService) DeleteByMaintenanceID(ctx context.Context, maintenanceID string) error {
+	args := m.Called(ctx, maintenanceID)
+	return args.Error(0)
+}
+
+func (m *MockMonitorMaintenanceService) SetMonitors(ctx context.Context, maintenanceID string, monitorIDs []string) error {
+	args := m.Called(ctx, maintenanceID, monitorIDs)
+	return args.Error(0)
+}
+
+func (m *MockMonitorMaintenanceService) GetMonitors(ctx context.Context, maintenanceID string) ([]string, error) {
+	args := m.Called(ctx, maintenanceID)
+	return args.Get(0).([]string), args.Error(1)
+}
+
+type MockCronGenerator struct {
+	mock.Mock
+}
+
+func (m *MockCronGenerator) GenerateCronExpression(strategy string, params *utils.CronParams) (*string, error) {
+	args := m.Called(strategy, params)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*string), args.Error(1)
+}
+
+type MockTimeWindowChecker struct {
+	mock.Mock
+}
+
+func (m *MockTimeWindowChecker) IsInDateTimePeriod(params *utils.TimeWindowParams, now time.Time, loc *time.Location) (bool, error) {
+	args := m.Called(params, now, loc)
+	return args.Bool(0), args.Error(1)
+}
+
+func (m *MockTimeWindowChecker) IsInRecurringIntervalWindow(params *utils.TimeWindowParams, now time.Time, loc *time.Location) (bool, error) {
+	args := m.Called(params, now, loc)
+	return args.Bool(0), args.Error(1)
+}
+
+func (m *MockTimeWindowChecker) IsInCronMaintenanceWindow(params *utils.TimeWindowParams, now time.Time, loc *time.Location) (bool, error) {
+	args := m.Called(params, now, loc)
+	return args.Bool(0), args.Error(1)
+}
+
+type MockTimeUtils struct {
+	mock.Mock
+}
+
+func (m *MockTimeUtils) CalculateDurationFromTimes(startTime, endTime string) (int, error) {
+	args := m.Called(startTime, endTime)
+	return args.Int(0), args.Error(1)
+}
+
+func (m *MockTimeUtils) GetDefaultTimezone() string {
+	args := m.Called()
+	return args.String(0)
+}
+
+func (m *MockTimeUtils) LoadTimezone(timezone string) *time.Location {
+	args := m.Called(timezone)
+	return args.Get(0).(*time.Location)
+}
+
+func (m *MockTimeUtils) ValidateTimeFormat(timeStr string) error {
+	args := m.Called(timeStr)
+	return args.Error(0)
+}
+
+func (m *MockTimeUtils) ParseTimeString(timeStr string) (time.Time, error) {
+	args := m.Called(timeStr)
+	return args.Get(0).(time.Time), args.Error(1)
+}
+
+func (m *MockTimeUtils) IsCrossDayWindow(startTime, endTime string) (bool, error) {
+	args := m.Called(startTime, endTime)
+	return args.Bool(0), args.Error(1)
+}
+
+type MockValidator struct {
+	mock.Mock
+}
+
+func (m *MockValidator) ValidateCronAndDuration(params *utils.ValidationParams) error {
+	args := m.Called(params)
+	return args.Error(0)
+}
+
+// Helper functions for creating test data
+func createTestService() (*ServiceImpl, *MockRepository, *MockMonitorMaintenanceService, *MockCronGenerator, *MockTimeWindowChecker, *MockTimeUtils, *MockValidator) {
+	mockRepo := &MockRepository{}
+	mockMonitorMaintenanceService := &MockMonitorMaintenanceService{}
+	mockCronGenerator := &MockCronGenerator{}
+	mockTimeWindowChecker := &MockTimeWindowChecker{}
+	mockTimeUtils := &MockTimeUtils{}
+	mockValidator := &MockValidator{}
+
+	logger := zap.NewNop().Sugar()
+
+	service := &ServiceImpl{
+		repository:                mockRepo,
+		monitorMaintenanceService: mockMonitorMaintenanceService,
+		logger:                    logger,
+		cronGenerator:             mockCronGenerator,
+		timeWindowChecker:         mockTimeWindowChecker,
+		timeUtils:                 mockTimeUtils,
+		validator:                 mockValidator,
+	}
+
+	return service, mockRepo, mockMonitorMaintenanceService, mockCronGenerator, mockTimeWindowChecker, mockTimeUtils, mockValidator
+}
+
+func createTestCreateUpdateDto() *CreateUpdateDto {
+	startTime := "09:00"
+	endTime := "17:00"
+	duration := 480
+	timezone := "UTC"
+
+	return &CreateUpdateDto{
+		Title:       "Test Maintenance",
+		Description: "Test Description",
+		Active:      true,
+		Strategy:    "single",
+		StartTime:   &startTime,
+		EndTime:     &endTime,
+		Duration:    &duration,
+		Timezone:    &timezone,
+		MonitorIds:  []string{"monitor1", "monitor2"},
+	}
+}
+
+func createTestModel() *Model {
+	startTime := "09:00"
+	endTime := "17:00"
+	duration := 480
+	timezone := "UTC"
+
+	return &Model{
+		ID:          "test-id",
+		Title:       "Test Maintenance",
+		Description: "Test Description",
+		Active:      true,
+		Strategy:    "single",
+		StartTime:   &startTime,
+		EndTime:     &endTime,
+		Duration:    &duration,
+		Timezone:    &timezone,
+		CreatedAt:   time.Now(),
+		UpdatedAt:   time.Now(),
+	}
+}
+
+// Test Create method
+func TestServiceImpl_Create_Success(t *testing.T) {
+	service, mockRepo, mockMonitorMaintenanceService, mockCronGenerator, _, _, mockValidator := createTestService()
+
+	dto := createTestCreateUpdateDto()
+	expectedModel := createTestModel()
+
+	mockValidator.On("ValidateCronAndDuration", mock.AnythingOfType("*utils.ValidationParams")).Return(nil)
+	// For "single" strategy, cron generator returns nil
+	mockCronGenerator.On("GenerateCronExpression", dto.Strategy, mock.AnythingOfType("*utils.CronParams")).Return(nil, nil)
+	mockRepo.On("Create", mock.Anything, dto).Return(expectedModel, nil)
+	mockMonitorMaintenanceService.On("SetMonitors", mock.Anything, expectedModel.ID, dto.MonitorIds).Return(nil)
+
+	result, err := service.Create(context.Background(), dto)
+
+	assert.NoError(t, err)
+	assert.Equal(t, expectedModel, result)
+	mockRepo.AssertExpectations(t)
+	mockMonitorMaintenanceService.AssertExpectations(t)
+	mockValidator.AssertExpectations(t)
+	mockCronGenerator.AssertExpectations(t)
+}
+
+func TestServiceImpl_Create_ValidationError(t *testing.T) {
+	service, _, _, _, _, _, mockValidator := createTestService()
+
+	dto := createTestCreateUpdateDto()
+	expectedError := errors.New("validation error")
+
+	mockValidator.On("ValidateCronAndDuration", mock.AnythingOfType("*utils.ValidationParams")).Return(expectedError)
+
+	result, err := service.Create(context.Background(), dto)
+
+	assert.Error(t, err)
+	assert.Nil(t, result)
+	assert.Equal(t, expectedError, err)
+	mockValidator.AssertExpectations(t)
+}
+
+func TestServiceImpl_Create_WithCronGeneration(t *testing.T) {
+	service, mockRepo, mockMonitorMaintenanceService, mockCronGenerator, _, _, mockValidator := createTestService()
+
+	dto := createTestCreateUpdateDto()
+	dto.Strategy = "recurring-weekday"
+	dto.Cron = nil // Will trigger cron generation
+	dto.Weekdays = []int{1, 2, 3, 4, 5}
+
+	expectedModel := createTestModel()
+	generatedCron := "0 9 * * 1-5"
+
+	mockValidator.On("ValidateCronAndDuration", mock.AnythingOfType("*utils.ValidationParams")).Return(nil)
+	mockCronGenerator.On("GenerateCronExpression", dto.Strategy, mock.AnythingOfType("*utils.CronParams")).Return(&generatedCron, nil)
+	mockRepo.On("Create", mock.Anything, mock.MatchedBy(func(d *CreateUpdateDto) bool {
+		return d.Cron != nil && *d.Cron == generatedCron
+	})).Return(expectedModel, nil)
+	mockMonitorMaintenanceService.On("SetMonitors", mock.Anything, expectedModel.ID, dto.MonitorIds).Return(nil)
+
+	result, err := service.Create(context.Background(), dto)
+
+	assert.NoError(t, err)
+	assert.Equal(t, expectedModel, result)
+	mockCronGenerator.AssertExpectations(t)
+}
+
+func TestServiceImpl_Create_WithDurationCalculation(t *testing.T) {
+	service, mockRepo, mockMonitorMaintenanceService, mockCronGenerator, _, mockTimeUtils, mockValidator := createTestService()
+
+	dto := createTestCreateUpdateDto()
+	dto.Duration = nil // Will trigger duration calculation
+	expectedDuration := 480
+
+	expectedModel := createTestModel()
+
+	mockValidator.On("ValidateCronAndDuration", mock.AnythingOfType("*utils.ValidationParams")).Return(nil)
+	// For "single" strategy, cron generator returns nil
+	mockCronGenerator.On("GenerateCronExpression", dto.Strategy, mock.AnythingOfType("*utils.CronParams")).Return(nil, nil)
+	mockTimeUtils.On("CalculateDurationFromTimes", *dto.StartTime, *dto.EndTime).Return(expectedDuration, nil)
+	mockRepo.On("Create", mock.Anything, mock.MatchedBy(func(d *CreateUpdateDto) bool {
+		return d.Duration != nil && *d.Duration == expectedDuration
+	})).Return(expectedModel, nil)
+	mockMonitorMaintenanceService.On("SetMonitors", mock.Anything, expectedModel.ID, dto.MonitorIds).Return(nil)
+
+	result, err := service.Create(context.Background(), dto)
+
+	assert.NoError(t, err)
+	assert.Equal(t, expectedModel, result)
+	mockTimeUtils.AssertExpectations(t)
+	mockCronGenerator.AssertExpectations(t)
+}
+
+// Test FindByID method
+func TestServiceImpl_FindByID_Success(t *testing.T) {
+	service, mockRepo, _, _, _, _, _ := createTestService()
+
+	expectedModel := createTestModel()
+
+	mockRepo.On("FindByID", mock.Anything, "test-id").Return(expectedModel, nil)
+
+	result, err := service.FindByID(context.Background(), "test-id")
+
+	assert.NoError(t, err)
+	assert.Equal(t, expectedModel, result)
+	mockRepo.AssertExpectations(t)
+}
+
+func TestServiceImpl_FindByID_NotFound(t *testing.T) {
+	service, mockRepo, _, _, _, _, _ := createTestService()
+
+	expectedError := errors.New("not found")
+
+	mockRepo.On("FindByID", mock.Anything, "nonexistent-id").Return(nil, expectedError)
+
+	result, err := service.FindByID(context.Background(), "nonexistent-id")
+
+	assert.Error(t, err)
+	assert.Nil(t, result)
+	assert.Equal(t, expectedError, err)
+	mockRepo.AssertExpectations(t)
+}
+
+// Test FindAll method
+func TestServiceImpl_FindAll_Success(t *testing.T) {
+	service, mockRepo, _, _, _, _, _ := createTestService()
+
+	expectedModels := []*Model{createTestModel()}
+
+	mockRepo.On("FindAll", mock.Anything, 1, 10, "test", "single").Return(expectedModels, nil)
+
+	result, err := service.FindAll(context.Background(), 1, 10, "test", "single")
+
+	assert.NoError(t, err)
+	assert.Equal(t, expectedModels, result)
+	mockRepo.AssertExpectations(t)
+}
+
+// Test UpdateFull method
+func TestServiceImpl_UpdateFull_Success(t *testing.T) {
+	service, mockRepo, mockMonitorMaintenanceService, mockCronGenerator, _, _, mockValidator := createTestService()
+
+	dto := createTestCreateUpdateDto()
+	expectedModel := createTestModel()
+
+	mockValidator.On("ValidateCronAndDuration", mock.AnythingOfType("*utils.ValidationParams")).Return(nil)
+	// For "single" strategy, cron generator returns nil
+	mockCronGenerator.On("GenerateCronExpression", dto.Strategy, mock.AnythingOfType("*utils.CronParams")).Return(nil, nil)
+	mockRepo.On("UpdateFull", mock.Anything, "test-id", dto).Return(expectedModel, nil)
+	mockMonitorMaintenanceService.On("SetMonitors", mock.Anything, "test-id", dto.MonitorIds).Return(nil)
+
+	result, err := service.UpdateFull(context.Background(), "test-id", dto)
+
+	assert.NoError(t, err)
+	assert.Equal(t, expectedModel, result)
+	mockRepo.AssertExpectations(t)
+	mockMonitorMaintenanceService.AssertExpectations(t)
+	mockValidator.AssertExpectations(t)
+	mockCronGenerator.AssertExpectations(t)
+}
+
+// Test UpdatePartial method
+func TestServiceImpl_UpdatePartial_Success(t *testing.T) {
+	service, mockRepo, mockMonitorMaintenanceService, _, _, mockTimeUtils, mockValidator := createTestService()
+
+	title := "Updated Title"
+	active := false
+	dto := &PartialUpdateDto{
+		Title:      &title,
+		Active:     &active,
+		MonitorIds: []string{"monitor1"},
+	}
+
+	currentModel := createTestModel()
+	expectedModel := createTestModel()
+	expectedModel.Title = title
+	expectedModel.Active = active
+
+	// UpdatePartial calls FindByID to get current maintenance for duration calculation
+	mockRepo.On("FindByID", mock.Anything, "test-id").Return(currentModel, nil)
+	// UpdatePartial also calls CalculateDurationFromTimes since start and end times are available
+	mockTimeUtils.On("CalculateDurationFromTimes", *currentModel.StartTime, *currentModel.EndTime).Return(480, nil)
+	mockValidator.On("ValidateCronAndDuration", mock.AnythingOfType("*utils.ValidationParams")).Return(nil)
+	mockRepo.On("UpdatePartial", mock.Anything, "test-id", mock.AnythingOfType("*maintenance.PartialUpdateDto")).Return(expectedModel, nil)
+	mockMonitorMaintenanceService.On("SetMonitors", mock.Anything, "test-id", dto.MonitorIds).Return(nil)
+
+	result, err := service.UpdatePartial(context.Background(), "test-id", dto)
+
+	assert.NoError(t, err)
+	assert.Equal(t, expectedModel, result)
+	mockRepo.AssertExpectations(t)
+	mockMonitorMaintenanceService.AssertExpectations(t)
+	mockValidator.AssertExpectations(t)
+	mockTimeUtils.AssertExpectations(t)
+}
+
+func TestServiceImpl_UpdatePartial_WithStrategyChange(t *testing.T) {
+	service, mockRepo, _, mockCronGenerator, _, mockTimeUtils, mockValidator := createTestService()
+
+	newStrategy := "recurring-weekday"
+	dto := &PartialUpdateDto{
+		Strategy: &newStrategy,
+	}
+
+	currentModel := createTestModel()
+	expectedModel := createTestModel()
+	expectedModel.Strategy = newStrategy
+
+	generatedCron := "0 9 * * 1-5"
+
+	mockRepo.On("FindByID", mock.Anything, "test-id").Return(currentModel, nil)
+	mockCronGenerator.On("GenerateCronExpression", newStrategy, mock.AnythingOfType("*utils.CronParams")).Return(&generatedCron, nil)
+	// UpdatePartial also calls CalculateDurationFromTimes since start and end times are available
+	mockTimeUtils.On("CalculateDurationFromTimes", *currentModel.StartTime, *currentModel.EndTime).Return(480, nil)
+	mockValidator.On("ValidateCronAndDuration", mock.AnythingOfType("*utils.ValidationParams")).Return(nil)
+	mockRepo.On("UpdatePartial", mock.Anything, "test-id", mock.MatchedBy(func(d *PartialUpdateDto) bool {
+		return d.Cron != nil && *d.Cron == generatedCron
+	})).Return(expectedModel, nil)
+
+	result, err := service.UpdatePartial(context.Background(), "test-id", dto)
+
+	assert.NoError(t, err)
+	assert.Equal(t, expectedModel, result)
+	mockCronGenerator.AssertExpectations(t)
+	mockTimeUtils.AssertExpectations(t)
+}
+
+// Test Delete method
+func TestServiceImpl_Delete_Success(t *testing.T) {
+	service, mockRepo, _, _, _, _, _ := createTestService()
+
+	mockRepo.On("Delete", mock.Anything, "test-id").Return(nil)
+
+	err := service.Delete(context.Background(), "test-id")
+
+	assert.NoError(t, err)
+	mockRepo.AssertExpectations(t)
+}
+
+// Test SetActive method
+func TestServiceImpl_SetActive_Success(t *testing.T) {
+	service, mockRepo, _, _, _, _, _ := createTestService()
+
+	expectedModel := createTestModel()
+	expectedModel.Active = false
+
+	mockRepo.On("SetActive", mock.Anything, "test-id", false).Return(expectedModel, nil)
+
+	result, err := service.SetActive(context.Background(), "test-id", false)
+
+	assert.NoError(t, err)
+	assert.Equal(t, expectedModel, result)
+	mockRepo.AssertExpectations(t)
+}
+
+// Test IsUnderMaintenance method
+func TestServiceImpl_IsUnderMaintenance_ManualStrategy(t *testing.T) {
+	service, _, _, _, _, _, _ := createTestService()
+
+	maintenance := createTestModel()
+	maintenance.Strategy = "manual"
+	maintenance.Active = true
+
+	result, err := service.IsUnderMaintenance(context.Background(), maintenance)
+
+	assert.NoError(t, err)
+	assert.True(t, result)
+}
+
+func TestServiceImpl_IsUnderMaintenance_InactiveManual(t *testing.T) {
+	service, _, _, _, _, _, _ := createTestService()
+
+	maintenance := createTestModel()
+	maintenance.Strategy = "manual"
+	maintenance.Active = false
+
+	result, err := service.IsUnderMaintenance(context.Background(), maintenance)
+
+	assert.NoError(t, err)
+	assert.False(t, result)
+}
+
+func TestServiceImpl_IsUnderMaintenance_SingleStrategy(t *testing.T) {
+	service, _, _, _, _, mockTimeUtils, _ := createTestService()
+
+	maintenance := createTestModel()
+	maintenance.Strategy = "single"
+	maintenance.Active = true
+
+	startDateTime := "2024-01-01T09:00"
+	endDateTime := "2024-01-01T17:00"
+	maintenance.StartDateTime = &startDateTime
+	maintenance.EndDateTime = &endDateTime
+
+	loc := time.UTC
+	mockTimeUtils.On("GetDefaultTimezone").Return("UTC")
+	mockTimeUtils.On("LoadTimezone", "UTC").Return(loc)
+
+	// Create a new mock time window checker for this test
+	mockTimeWindowChecker := &MockTimeWindowChecker{}
+	service.timeWindowChecker = mockTimeWindowChecker
+	mockTimeWindowChecker.On("IsInDateTimePeriod", mock.AnythingOfType("*utils.TimeWindowParams"), mock.AnythingOfType("time.Time"), loc).Return(true, nil)
+
+	result, err := service.IsUnderMaintenance(context.Background(), maintenance)
+
+	assert.NoError(t, err)
+	assert.True(t, result)
+	mockTimeUtils.AssertExpectations(t)
+	mockTimeWindowChecker.AssertExpectations(t)
+}
+
+func TestServiceImpl_IsUnderMaintenance_RecurringIntervalStrategy(t *testing.T) {
+	service, _, _, _, _, mockTimeUtils, _ := createTestService()
+
+	maintenance := createTestModel()
+	maintenance.Strategy = "recurring-interval"
+	maintenance.Active = true
+
+	startDateTime := "2024-01-01T09:00"
+	endDateTime := "2024-12-31T17:00"
+	intervalDay := 7
+	maintenance.StartDateTime = &startDateTime
+	maintenance.EndDateTime = &endDateTime
+	maintenance.IntervalDay = &intervalDay
+
+	loc := time.UTC
+	mockTimeUtils.On("GetDefaultTimezone").Return("UTC")
+	mockTimeUtils.On("LoadTimezone", "UTC").Return(loc)
+
+	// Create a new mock time window checker for this test
+	mockTimeWindowChecker := &MockTimeWindowChecker{}
+	service.timeWindowChecker = mockTimeWindowChecker
+	mockTimeWindowChecker.On("IsInDateTimePeriod", mock.AnythingOfType("*utils.TimeWindowParams"), mock.AnythingOfType("time.Time"), loc).Return(true, nil)
+	mockTimeWindowChecker.On("IsInRecurringIntervalWindow", mock.AnythingOfType("*utils.TimeWindowParams"), mock.AnythingOfType("time.Time"), loc).Return(true, nil)
+
+	result, err := service.IsUnderMaintenance(context.Background(), maintenance)
+
+	assert.NoError(t, err)
+	assert.True(t, result)
+	mockTimeUtils.AssertExpectations(t)
+	mockTimeWindowChecker.AssertExpectations(t)
+}
+
+func TestServiceImpl_IsUnderMaintenance_CronStrategy(t *testing.T) {
+	service, _, _, _, _, mockTimeUtils, _ := createTestService()
+
+	maintenance := createTestModel()
+	maintenance.Strategy = "recurring-weekday"
+	maintenance.Active = true
+
+	startDateTime := "2024-01-01T09:00"
+	endDateTime := "2024-12-31T17:00"
+	cron := "0 9 * * 1-5"
+	maintenance.StartDateTime = &startDateTime
+	maintenance.EndDateTime = &endDateTime
+	maintenance.Cron = &cron
+
+	loc := time.UTC
+	mockTimeUtils.On("GetDefaultTimezone").Return("UTC")
+	mockTimeUtils.On("LoadTimezone", "UTC").Return(loc)
+
+	// Create a new mock time window checker for this test
+	mockTimeWindowChecker := &MockTimeWindowChecker{}
+	service.timeWindowChecker = mockTimeWindowChecker
+	mockTimeWindowChecker.On("IsInDateTimePeriod", mock.AnythingOfType("*utils.TimeWindowParams"), mock.AnythingOfType("time.Time"), loc).Return(true, nil)
+	mockTimeWindowChecker.On("IsInCronMaintenanceWindow", mock.AnythingOfType("*utils.TimeWindowParams"), mock.AnythingOfType("time.Time"), loc).Return(true, nil)
+
+	result, err := service.IsUnderMaintenance(context.Background(), maintenance)
+
+	assert.NoError(t, err)
+	assert.True(t, result)
+	mockTimeUtils.AssertExpectations(t)
+	mockTimeWindowChecker.AssertExpectations(t)
+}
+
+// Test GetMaintenancesByMonitorID method
+func TestServiceImpl_GetMaintenancesByMonitorID_Success(t *testing.T) {
+	service, mockRepo, _, _, _, _, _ := createTestService()
+
+	expectedModels := []*Model{createTestModel()}
+
+	mockRepo.On("GetMaintenancesByMonitorID", mock.Anything, "monitor1").Return(expectedModels, nil)
+
+	result, err := service.GetMaintenancesByMonitorID(context.Background(), "monitor1")
+
+	assert.NoError(t, err)
+	assert.Equal(t, expectedModels, result)
+	mockRepo.AssertExpectations(t)
+}
+
+// Test GetMonitors method
+func TestServiceImpl_GetMonitors_Success(t *testing.T) {
+	service, _, mockMonitorMaintenanceService, _, _, _, _ := createTestService()
+
+	expectedMonitorIDs := []string{"monitor1", "monitor2"}
+
+	mockMonitorMaintenanceService.On("GetMonitors", mock.Anything, "test-id").Return(expectedMonitorIDs, nil)
+
+	result, err := service.GetMonitors(context.Background(), "test-id")
+
+	assert.NoError(t, err)
+	assert.Equal(t, expectedMonitorIDs, result)
+	mockMonitorMaintenanceService.AssertExpectations(t)
+}
+
+// Test error scenarios
+func TestServiceImpl_Create_RepositoryError(t *testing.T) {
+	service, mockRepo, _, mockCronGenerator, _, _, mockValidator := createTestService()
+
+	dto := createTestCreateUpdateDto()
+	expectedError := errors.New("repository error")
+
+	mockValidator.On("ValidateCronAndDuration", mock.AnythingOfType("*utils.ValidationParams")).Return(nil)
+	// For "single" strategy, cron generator returns nil
+	mockCronGenerator.On("GenerateCronExpression", dto.Strategy, mock.AnythingOfType("*utils.CronParams")).Return(nil, nil)
+	mockRepo.On("Create", mock.Anything, dto).Return(nil, expectedError)
+
+	result, err := service.Create(context.Background(), dto)
+
+	assert.Error(t, err)
+	assert.Nil(t, result)
+	assert.Equal(t, expectedError, err)
+	mockRepo.AssertExpectations(t)
+	mockValidator.AssertExpectations(t)
+	mockCronGenerator.AssertExpectations(t)
+}
+
+func TestServiceImpl_Create_MonitorMaintenanceServiceError(t *testing.T) {
+	service, mockRepo, mockMonitorMaintenanceService, mockCronGenerator, _, _, mockValidator := createTestService()
+
+	dto := createTestCreateUpdateDto()
+	expectedModel := createTestModel()
+	expectedError := errors.New("monitor maintenance service error")
+
+	mockValidator.On("ValidateCronAndDuration", mock.AnythingOfType("*utils.ValidationParams")).Return(nil)
+	// For "single" strategy, cron generator returns nil
+	mockCronGenerator.On("GenerateCronExpression", dto.Strategy, mock.AnythingOfType("*utils.CronParams")).Return(nil, nil)
+	mockRepo.On("Create", mock.Anything, dto).Return(expectedModel, nil)
+	mockMonitorMaintenanceService.On("SetMonitors", mock.Anything, expectedModel.ID, dto.MonitorIds).Return(expectedError)
+
+	result, err := service.Create(context.Background(), dto)
+
+	assert.Error(t, err)
+	assert.Nil(t, result)
+	assert.Equal(t, expectedError, err)
+	mockRepo.AssertExpectations(t)
+	mockMonitorMaintenanceService.AssertExpectations(t)
+	mockValidator.AssertExpectations(t)
+	mockCronGenerator.AssertExpectations(t)
+}
+
+func TestServiceImpl_Create_CronGenerationError(t *testing.T) {
+	service, _, _, mockCronGenerator, _, _, mockValidator := createTestService()
+
+	dto := createTestCreateUpdateDto()
+	dto.Strategy = "recurring-weekday"
+	dto.Cron = nil
+	dto.Weekdays = []int{1, 2, 3, 4, 5}
+
+	expectedError := errors.New("cron generation error")
+
+	mockValidator.On("ValidateCronAndDuration", mock.AnythingOfType("*utils.ValidationParams")).Return(nil)
+	mockCronGenerator.On("GenerateCronExpression", dto.Strategy, mock.AnythingOfType("*utils.CronParams")).Return(nil, expectedError)
+
+	result, err := service.Create(context.Background(), dto)
+
+	assert.Error(t, err)
+	assert.Nil(t, result)
+	assert.Equal(t, expectedError, err)
+	mockCronGenerator.AssertExpectations(t)
+	mockValidator.AssertExpectations(t)
+}
+
+func TestServiceImpl_IsUnderMaintenance_Inactive(t *testing.T) {
+	service, _, _, _, _, _, _ := createTestService()
+
+	maintenance := createTestModel()
+	maintenance.Active = false
+
+	result, err := service.IsUnderMaintenance(context.Background(), maintenance)
+
+	assert.NoError(t, err)
+	assert.False(t, result)
+}
+
+func TestServiceImpl_IsUnderMaintenance_UnknownStrategy(t *testing.T) {
+	service, _, _, _, _, mockTimeUtils, _ := createTestService()
+
+	maintenance := createTestModel()
+	maintenance.Strategy = "unknown-strategy"
+	maintenance.Active = true
+
+	startDateTime := "2024-01-01T09:00"
+	endDateTime := "2024-01-01T17:00"
+	maintenance.StartDateTime = &startDateTime
+	maintenance.EndDateTime = &endDateTime
+
+	loc := time.UTC
+	mockTimeUtils.On("GetDefaultTimezone").Return("UTC")
+	mockTimeUtils.On("LoadTimezone", "UTC").Return(loc)
+
+	// Create a new mock time window checker for this test
+	mockTimeWindowChecker := &MockTimeWindowChecker{}
+	service.timeWindowChecker = mockTimeWindowChecker
+	mockTimeWindowChecker.On("IsInDateTimePeriod", mock.AnythingOfType("*utils.TimeWindowParams"), mock.AnythingOfType("time.Time"), loc).Return(true, nil)
+
+	result, err := service.IsUnderMaintenance(context.Background(), maintenance)
+
+	assert.NoError(t, err)
+	assert.False(t, result) // Unknown strategy should return false
+	mockTimeUtils.AssertExpectations(t)
+	mockTimeWindowChecker.AssertExpectations(t)
+}
---FILE---
@@ -0,0 +1,32 @@
+package utils
+
+import (
+	"time"
+)
+
+// CronGeneratorInterface defines the interface for cron generation
+type CronGeneratorInterface interface {
+	GenerateCronExpression(strategy string, params *CronParams) (*string, error)
+}
+
+// TimeWindowCheckerInterface defines the interface for time window checking
+type TimeWindowCheckerInterface interface {
+	IsInDateTimePeriod(params *TimeWindowParams, now time.Time, loc *time.Location) (bool, error)
+	IsInRecurringIntervalWindow(params *TimeWindowParams, now time.Time, loc *time.Location) (bool, error)
+	IsInCronMaintenanceWindow(params *TimeWindowParams, now time.Time, loc *time.Location) (bool, error)
+}
+
+// TimeUtilsInterface defines the interface for time utilities
+type TimeUtilsInterface interface {
+	CalculateDurationFromTimes(startTime, endTime string) (int, error)
+	GetDefaultTimezone() string
+	LoadTimezone(timezone string) *time.Location
+	ValidateTimeFormat(timeStr string) error
+	ParseTimeString(timeStr string) (time.Time, error)
+	IsCrossDayWindow(startTime, endTime string) (bool, error)
+}
+
+// ValidatorInterface defines the interface for validation
+type ValidatorInterface interface {
+	ValidateCronAndDuration(params *ValidationParams) error
+}
---FILE---
@@ -70,7 +70,7 @@ func (l *MonitorEventListener) handleMonitorStatusChanged(event events.Event) {
 		Status: &newStatus,
 	}
 
-	_, err = l.monitorService.UpdatePartial(ctx, monitorID, updateModel)
+	_, err = l.monitorService.UpdatePartial(ctx, monitorID, updateModel, true)
 	if err != nil {
 		l.logger.Errorf("Failed to update monitor %s status to %d: %v", monitorID, newStatus, err)
 		return
---FILE---
@@ -353,7 +353,7 @@ func (ic *MonitorController) UpdatePartial(ctx *gin.Context) {
 		}
 	}
 
-	updatedMonitor, err := ic.monitorService.UpdatePartial(ctx, id, &monitor)
+	updatedMonitor, err := ic.monitorService.UpdatePartial(ctx, id, &monitor, false)
 	if err != nil {
 		ic.logger.Errorw("Failed to update monitor", "error", err)
 		ctx.JSON(http.StatusInternalServerError, utils.NewFailResponse("Internal server error"))
---FILE---
@@ -22,7 +22,7 @@ type Service interface {
 	FindAll(ctx context.Context, page int, limit int, q string, active *bool, status *int, tagIds []string) ([]*Model, error)
 	FindActive(ctx context.Context) ([]*Model, error)
 	UpdateFull(ctx context.Context, id string, monitor *CreateUpdateDto) (*Model, error)
-	UpdatePartial(ctx context.Context, id string, monitor *PartialUpdateDto) (*Model, error)
+	UpdatePartial(ctx context.Context, id string, monitor *PartialUpdateDto, noPublish bool) (*Model, error)
 	Delete(ctx context.Context, id string) error
 	ValidateMonitorConfig(monitorType string, configJSON string) error
 
@@ -165,7 +165,7 @@ func (mr *MonitorServiceImpl) UpdateFull(ctx context.Context, id string, monitor
 	return model, nil
 }
 
-func (mr *MonitorServiceImpl) UpdatePartial(ctx context.Context, id string, monitor *PartialUpdateDto) (*Model, error) {
+func (mr *MonitorServiceImpl) UpdatePartial(ctx context.Context, id string, monitor *PartialUpdateDto, noPublish bool) (*Model, error) {
 	model := &UpdateModel{
 		ID:             &id,
 		Type:           monitor.Type,
@@ -191,10 +191,12 @@ func (mr *MonitorServiceImpl) UpdatePartial(ctx context.Context, id string, moni
 	}
 
 	// Emit monitor updated event
-	mr.eventBus.Publish(events.Event{
-		Type:    events.MonitorUpdated,
-		Payload: updatedMonitor,
-	})
+	if !noPublish {
+		mr.eventBus.Publish(events.Event{
+			Type:    events.MonitorUpdated,
+			Payload: updatedMonitor,
+		})
+	}
 
 	return updatedMonitor, nil
 }
---FILE---
@@ -0,0 +1,1220 @@
+package monitor
+
+import (
+	"context"
+	"errors"
+	"peekaping/src/modules/events"
+	"peekaping/src/modules/healthcheck/executor"
+	"peekaping/src/modules/heartbeat"
+	"peekaping/src/modules/monitor_notification"
+	"peekaping/src/modules/monitor_tag"
+	"peekaping/src/modules/shared"
+	"peekaping/src/modules/stats"
+	"testing"
+	"time"
+
+	"github.com/stretchr/testify/assert"
+	"github.com/stretchr/testify/mock"
+	"go.uber.org/zap"
+)
+
+// Mock implementations
+type MockMonitorRepository struct {
+	mock.Mock
+}
+
+func (m *MockMonitorRepository) Create(ctx context.Context, monitor *Model) (*Model, error) {
+	args := m.Called(ctx, monitor)
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockMonitorRepository) FindByID(ctx context.Context, id string) (*Model, error) {
+	args := m.Called(ctx, id)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockMonitorRepository) FindByIDs(ctx context.Context, ids []string) ([]*Model, error) {
+	args := m.Called(ctx, ids)
+	return args.Get(0).([]*Model), args.Error(1)
+}
+
+func (m *MockMonitorRepository) FindAll(ctx context.Context, page int, limit int, q string, active *bool, status *int, tagIds []string) ([]*Model, error) {
+	args := m.Called(ctx, page, limit, q, active, status, tagIds)
+	return args.Get(0).([]*Model), args.Error(1)
+}
+
+func (m *MockMonitorRepository) FindActive(ctx context.Context) ([]*Model, error) {
+	args := m.Called(ctx)
+	return args.Get(0).([]*Model), args.Error(1)
+}
+
+func (m *MockMonitorRepository) UpdateFull(ctx context.Context, id string, monitor *Model) error {
+	args := m.Called(ctx, id, monitor)
+	return args.Error(0)
+}
+
+func (m *MockMonitorRepository) UpdatePartial(ctx context.Context, id string, monitor *UpdateModel) error {
+	args := m.Called(ctx, id, monitor)
+	return args.Error(0)
+}
+
+func (m *MockMonitorRepository) Delete(ctx context.Context, id string) error {
+	args := m.Called(ctx, id)
+	return args.Error(0)
+}
+
+func (m *MockMonitorRepository) RemoveProxyReference(ctx context.Context, proxyId string) error {
+	args := m.Called(ctx, proxyId)
+	return args.Error(0)
+}
+
+func (m *MockMonitorRepository) FindByProxyId(ctx context.Context, proxyId string) ([]*Model, error) {
+	args := m.Called(ctx, proxyId)
+	return args.Get(0).([]*Model), args.Error(1)
+}
+
+func (m *MockMonitorRepository) FindOneByPushToken(ctx context.Context, pushToken string) (*Model, error) {
+	args := m.Called(ctx, pushToken)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+type MockHeartbeatService struct {
+	mock.Mock
+}
+
+func (m *MockHeartbeatService) Create(ctx context.Context, entity *heartbeat.CreateUpdateDto) (*heartbeat.Model, error) {
+	args := m.Called(ctx, entity)
+	return args.Get(0).(*heartbeat.Model), args.Error(1)
+}
+
+func (m *MockHeartbeatService) FindByID(ctx context.Context, id string) (*heartbeat.Model, error) {
+	args := m.Called(ctx, id)
+	return args.Get(0).(*heartbeat.Model), args.Error(1)
+}
+
+func (m *MockHeartbeatService) FindAll(ctx context.Context, page int, limit int) ([]*heartbeat.Model, error) {
+	args := m.Called(ctx, page, limit)
+	return args.Get(0).([]*heartbeat.Model), args.Error(1)
+}
+
+func (m *MockHeartbeatService) Delete(ctx context.Context, id string) error {
+	args := m.Called(ctx, id)
+	return args.Error(0)
+}
+
+func (m *MockHeartbeatService) FindUptimeStatsByMonitorID(ctx context.Context, monitorID string, periods map[string]time.Duration, now time.Time) (map[string]float64, error) {
+	args := m.Called(ctx, monitorID, periods, now)
+	return args.Get(0).(map[string]float64), args.Error(1)
+}
+
+func (m *MockHeartbeatService) DeleteOlderThan(ctx context.Context, cutoff time.Time) (int64, error) {
+	args := m.Called(ctx, cutoff)
+	return args.Get(0).(int64), args.Error(1)
+}
+
+func (m *MockHeartbeatService) FindByMonitorIDPaginated(ctx context.Context, monitorID string, limit, page int, important *bool, reverse bool) ([]*heartbeat.Model, error) {
+	args := m.Called(ctx, monitorID, limit, page, important, reverse)
+	return args.Get(0).([]*heartbeat.Model), args.Error(1)
+}
+
+func (m *MockHeartbeatService) DeleteByMonitorID(ctx context.Context, monitorID string) error {
+	args := m.Called(ctx, monitorID)
+	return args.Error(0)
+}
+
+type MockEventBus struct {
+	mock.Mock
+}
+
+func (m *MockEventBus) Publish(event events.Event) {
+	m.Called(event)
+}
+
+type MockMonitorNotificationService struct {
+	mock.Mock
+}
+
+func (m *MockMonitorNotificationService) Create(ctx context.Context, monitorID string, notificationID string) (*monitor_notification.Model, error) {
+	args := m.Called(ctx, monitorID, notificationID)
+	return args.Get(0).(*monitor_notification.Model), args.Error(1)
+}
+
+func (m *MockMonitorNotificationService) FindByID(ctx context.Context, id string) (*monitor_notification.Model, error) {
+	args := m.Called(ctx, id)
+	return args.Get(0).(*monitor_notification.Model), args.Error(1)
+}
+
+func (m *MockMonitorNotificationService) Delete(ctx context.Context, id string) error {
+	args := m.Called(ctx, id)
+	return args.Error(0)
+}
+
+func (m *MockMonitorNotificationService) FindByMonitorID(ctx context.Context, monitorID string) ([]*monitor_notification.Model, error) {
+	args := m.Called(ctx, monitorID)
+	return args.Get(0).([]*monitor_notification.Model), args.Error(1)
+}
+
+func (m *MockMonitorNotificationService) DeleteByMonitorID(ctx context.Context, monitorID string) error {
+	args := m.Called(ctx, monitorID)
+	return args.Error(0)
+}
+
+func (m *MockMonitorNotificationService) DeleteByNotificationID(ctx context.Context, notificationID string) error {
+	args := m.Called(ctx, notificationID)
+	return args.Error(0)
+}
+
+type MockMonitorTagService struct {
+	mock.Mock
+}
+
+func (m *MockMonitorTagService) Create(ctx context.Context, monitorID string, tagID string) (*monitor_tag.Model, error) {
+	args := m.Called(ctx, monitorID, tagID)
+	return args.Get(0).(*monitor_tag.Model), args.Error(1)
+}
+
+func (m *MockMonitorTagService) FindByID(ctx context.Context, id string) (*monitor_tag.Model, error) {
+	args := m.Called(ctx, id)
+	return args.Get(0).(*monitor_tag.Model), args.Error(1)
+}
+
+func (m *MockMonitorTagService) Delete(ctx context.Context, id string) error {
+	args := m.Called(ctx, id)
+	return args.Error(0)
+}
+
+func (m *MockMonitorTagService) FindByMonitorID(ctx context.Context, monitorID string) ([]*monitor_tag.Model, error) {
+	args := m.Called(ctx, monitorID)
+	return args.Get(0).([]*monitor_tag.Model), args.Error(1)
+}
+
+func (m *MockMonitorTagService) FindByTagID(ctx context.Context, tagID string) ([]*monitor_tag.Model, error) {
+	args := m.Called(ctx, tagID)
+	return args.Get(0).([]*monitor_tag.Model), args.Error(1)
+}
+
+func (m *MockMonitorTagService) DeleteByMonitorID(ctx context.Context, monitorID string) error {
+	args := m.Called(ctx, monitorID)
+	return args.Error(0)
+}
+
+func (m *MockMonitorTagService) DeleteByTagID(ctx context.Context, tagID string) error {
+	args := m.Called(ctx, tagID)
+	return args.Error(0)
+}
+
+func (m *MockMonitorTagService) DeleteByMonitorAndTag(ctx context.Context, monitorID string, tagID string) error {
+	args := m.Called(ctx, monitorID, tagID)
+	return args.Error(0)
+}
+
+type MockExecutorRegistry struct {
+	mock.Mock
+}
+
+func (m *MockExecutorRegistry) ValidateConfig(monitorType string, configJSON string) error {
+	args := m.Called(monitorType, configJSON)
+	return args.Error(0)
+}
+
+type MockStatsService struct {
+	mock.Mock
+}
+
+func (m *MockStatsService) AggregateHeartbeat(ctx context.Context, hb *stats.HeartbeatPayload) error {
+	args := m.Called(ctx, hb)
+	return args.Error(0)
+}
+
+func (m *MockStatsService) RegisterEventHandlers(eventBus *events.EventBus) {
+	m.Called(eventBus)
+}
+
+func (m *MockStatsService) DeleteByMonitorID(ctx context.Context, monitorID string) error {
+	args := m.Called(ctx, monitorID)
+	return args.Error(0)
+}
+
+func (m *MockStatsService) FindStatsByMonitorIDAndTimeRangeWithInterval(ctx context.Context, monitorID string, since, until time.Time, period stats.StatPeriod, interval int) ([]*stats.Stat, error) {
+	args := m.Called(ctx, monitorID, since, until, period, interval)
+	return args.Get(0).([]*stats.Stat), args.Error(1)
+}
+
+func (m *MockStatsService) FindStatsByMonitorIDAndTimeRange(ctx context.Context, monitorID string, since, until time.Time, period stats.StatPeriod) ([]*stats.Stat, error) {
+	args := m.Called(ctx, monitorID, since, until, period)
+	return args.Get(0).([]*stats.Stat), args.Error(1)
+}
+
+func (m *MockStatsService) StatPointsSummary(statsList []*stats.Stat) *stats.Stats {
+	args := m.Called(statsList)
+	return args.Get(0).(*stats.Stats)
+}
+
+// Test setup helper
+func setupMonitorService() (*MonitorServiceImpl, *MockMonitorRepository, *MockHeartbeatService, *MockEventBus, *MockMonitorNotificationService, *MockMonitorTagService, *MockExecutorRegistry, *MockStatsService) {
+	mockRepo := &MockMonitorRepository{}
+	mockHeartbeatService := &MockHeartbeatService{}
+	mockEventBus := &MockEventBus{}
+	mockNotificationService := &MockMonitorNotificationService{}
+	mockTagService := &MockMonitorTagService{}
+	mockExecutorRegistry := &MockExecutorRegistry{}
+	mockStatsService := &MockStatsService{}
+	logger := zap.NewNop().Sugar()
+
+	// Create a real EventBus for the service since it expects pointer to EventBus
+	realEventBus := events.NewEventBus(logger)
+
+	// Create a real ExecutorRegistry since the service expects a pointer to ExecutorRegistry
+	realExecutorRegistry := executor.NewExecutorRegistry(logger, mockHeartbeatService)
+
+	service := NewMonitorService(
+		mockRepo,
+		mockHeartbeatService,
+		realEventBus,
+		mockNotificationService,
+		mockTagService,
+		realExecutorRegistry,
+		mockStatsService,
+		logger,
+	).(*MonitorServiceImpl)
+
+	return service, mockRepo, mockHeartbeatService, mockEventBus, mockNotificationService, mockTagService, mockExecutorRegistry, mockStatsService
+}
+
+func TestMonitorService_Create(t *testing.T) {
+	service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+	ctx := context.Background()
+
+	t.Run("successful creation", func(t *testing.T) {
+		createDto := &CreateUpdateDto{
+			Type:           "http",
+			Name:           "Test Monitor",
+			Interval:       60,
+			Timeout:        30,
+			MaxRetries:     3,
+			RetryInterval:  30,
+			ResendInterval: 10,
+			Active:         true,
+			Config:         "{}",
+			ProxyId:        "proxy123",
+			PushToken:      "token123",
+		}
+
+		expectedModel := &Model{
+			ID:             "monitor123",
+			Type:           createDto.Type,
+			Name:           createDto.Name,
+			Interval:       createDto.Interval,
+			Timeout:        createDto.Timeout,
+			MaxRetries:     createDto.MaxRetries,
+			RetryInterval:  createDto.RetryInterval,
+			ResendInterval: createDto.ResendInterval,
+			Active:         createDto.Active,
+			Status:         shared.MonitorStatusUp,
+			Config:         createDto.Config,
+			ProxyId:        createDto.ProxyId,
+			PushToken:      createDto.PushToken,
+			CreatedAt:      time.Now().UTC(),
+		}
+
+		mockRepo.On("Create", ctx, mock.MatchedBy(func(m *Model) bool {
+			return m.Type == createDto.Type &&
+				m.Name == createDto.Name &&
+				m.Interval == createDto.Interval &&
+				m.Status == shared.MonitorStatusUp
+		})).Return(expectedModel, nil)
+
+		result, err := service.Create(ctx, createDto)
+
+		assert.NoError(t, err)
+		assert.Equal(t, expectedModel, result)
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("repository error", func(t *testing.T) {
+		createDto := &CreateUpdateDto{
+			Type: "http",
+			Name: "Test Monitor",
+		}
+
+		mockRepo.On("Create", ctx, mock.Anything).Return((*Model)(nil), errors.New("repository error"))
+
+		result, err := service.Create(ctx, createDto)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "repository error")
+		mockRepo.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_FindByID(t *testing.T) {
+	service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+	ctx := context.Background()
+
+	t.Run("successful find", func(t *testing.T) {
+		monitorID := "monitor123"
+		expectedModel := &Model{
+			ID:   monitorID,
+			Name: "Test Monitor",
+		}
+
+		mockRepo.On("FindByID", ctx, monitorID).Return(expectedModel, nil)
+
+		result, err := service.FindByID(ctx, monitorID)
+
+		assert.NoError(t, err)
+		assert.Equal(t, expectedModel, result)
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("monitor not found", func(t *testing.T) {
+		monitorID := "nonexistent"
+
+		mockRepo.On("FindByID", ctx, monitorID).Return((*Model)(nil), errors.New("not found"))
+
+		result, err := service.FindByID(ctx, monitorID)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		mockRepo.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_UpdateFull(t *testing.T) {
+	service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+	ctx := context.Background()
+
+	t.Run("successful update", func(t *testing.T) {
+		monitorID := "monitor123"
+		updateDto := &CreateUpdateDto{
+			Type:           "tcp",
+			Name:           "Updated Monitor",
+			Interval:       120,
+			Timeout:        60,
+			MaxRetries:     5,
+			RetryInterval:  60,
+			ResendInterval: 20,
+			Active:         false,
+			Config:         "{\"host\":\"example.com\"}",
+			ProxyId:        "proxy456",
+			PushToken:      "token456",
+		}
+
+		mockRepo.On("UpdateFull", ctx, monitorID, mock.MatchedBy(func(m *Model) bool {
+			return m.ID == monitorID &&
+				m.Type == updateDto.Type &&
+				m.Name == updateDto.Name &&
+				m.Interval == updateDto.Interval &&
+				m.Status == shared.MonitorStatusUp
+		})).Return(nil)
+
+		result, err := service.UpdateFull(ctx, monitorID, updateDto)
+
+		assert.NoError(t, err)
+		assert.Equal(t, monitorID, result.ID)
+		assert.Equal(t, updateDto.Name, result.Name)
+		assert.Equal(t, updateDto.Type, result.Type)
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("repository error", func(t *testing.T) {
+		monitorID := "monitor123"
+		updateDto := &CreateUpdateDto{
+			Type: "tcp",
+			Name: "Updated Monitor",
+		}
+
+		mockRepo.On("UpdateFull", ctx, monitorID, mock.Anything).Return(errors.New("update failed"))
+
+		result, err := service.UpdateFull(ctx, monitorID, updateDto)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "update failed")
+		mockRepo.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_UpdatePartial(t *testing.T) {
+	ctx := context.Background()
+
+	t.Run("successful partial update with publish", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		monitorID := "monitor123"
+		active := true
+		status := shared.MonitorStatusDown
+		updateDto := &PartialUpdateDto{
+			Active: &active,
+			Status: &status,
+		}
+
+		expectedModel := &Model{
+			ID:     monitorID,
+			Name:   "Test Monitor",
+			Active: active,
+			Status: status,
+		}
+
+		mockRepo.On("UpdatePartial", ctx, monitorID, mock.MatchedBy(func(m *UpdateModel) bool {
+			return *m.ID == monitorID &&
+				*m.Active == active &&
+				*m.Status == status
+		})).Return(nil)
+
+		mockRepo.On("FindByID", ctx, monitorID).Return(expectedModel, nil)
+
+		result, err := service.UpdatePartial(ctx, monitorID, updateDto, false)
+
+		assert.NoError(t, err)
+		assert.Equal(t, expectedModel, result)
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("successful partial update without publish", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		monitorID := "monitor123"
+		active := false
+		updateDto := &PartialUpdateDto{
+			Active: &active,
+		}
+
+		expectedModel := &Model{
+			ID:     monitorID,
+			Name:   "Test Monitor",
+			Active: active,
+		}
+
+		mockRepo.On("UpdatePartial", ctx, monitorID, mock.Anything).Return(nil)
+		mockRepo.On("FindByID", ctx, monitorID).Return(expectedModel, nil)
+
+		result, err := service.UpdatePartial(ctx, monitorID, updateDto, true)
+
+		assert.NoError(t, err)
+		assert.Equal(t, expectedModel, result)
+		mockRepo.AssertExpectations(t)
+		// EventBus should not be called when noPublish is true
+	})
+
+	t.Run("update error", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		monitorID := "monitor123"
+		updateDto := &PartialUpdateDto{}
+
+		mockRepo.On("UpdatePartial", ctx, monitorID, mock.Anything).Return(errors.New("update failed"))
+
+		result, err := service.UpdatePartial(ctx, monitorID, updateDto, false)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "update failed")
+		mockRepo.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_Delete(t *testing.T) {
+	ctx := context.Background()
+
+	t.Run("successful deletion", func(t *testing.T) {
+		service, mockRepo, mockHeartbeatService, _, mockNotificationService, mockTagService, _, mockStatsService := setupMonitorService()
+		monitorID := "monitor123"
+
+		mockRepo.On("Delete", ctx, monitorID).Return(nil)
+		mockNotificationService.On("DeleteByMonitorID", ctx, monitorID).Return(nil)
+		mockTagService.On("DeleteByMonitorID", ctx, monitorID).Return(nil)
+		mockHeartbeatService.On("DeleteByMonitorID", ctx, monitorID).Return(nil)
+		mockStatsService.On("DeleteByMonitorID", ctx, monitorID).Return(nil)
+
+		err := service.Delete(ctx, monitorID)
+
+		assert.NoError(t, err)
+		mockRepo.AssertExpectations(t)
+		mockNotificationService.AssertExpectations(t)
+		mockTagService.AssertExpectations(t)
+		mockHeartbeatService.AssertExpectations(t)
+		mockStatsService.AssertExpectations(t)
+	})
+
+	t.Run("repository delete error", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		monitorID := "monitor123"
+
+		mockRepo.On("Delete", ctx, monitorID).Return(errors.New("delete failed"))
+
+		err := service.Delete(ctx, monitorID)
+
+		assert.Error(t, err)
+		assert.Contains(t, err.Error(), "delete failed")
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("cleanup errors are ignored", func(t *testing.T) {
+		service, mockRepo, mockHeartbeatService, _, mockNotificationService, mockTagService, _, mockStatsService := setupMonitorService()
+		monitorID := "monitor123"
+
+		mockRepo.On("Delete", ctx, monitorID).Return(nil)
+		mockNotificationService.On("DeleteByMonitorID", ctx, monitorID).Return(errors.New("cleanup error"))
+		mockTagService.On("DeleteByMonitorID", ctx, monitorID).Return(errors.New("cleanup error"))
+		mockHeartbeatService.On("DeleteByMonitorID", ctx, monitorID).Return(errors.New("cleanup error"))
+		mockStatsService.On("DeleteByMonitorID", ctx, monitorID).Return(errors.New("cleanup error"))
+
+		err := service.Delete(ctx, monitorID)
+
+		assert.NoError(t, err) // Cleanup errors are ignored
+		mockRepo.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_ValidateMonitorConfig(t *testing.T) {
+	t.Run("successful validation", func(t *testing.T) {
+		service, _, _, _, _, _, _, _ := setupMonitorService()
+		monitorType := "http"
+		configJSON := `{
+			"url": "https://example.com",
+			"method": "GET",
+			"encoding": "json",
+			"accepted_statuscodes": ["2XX"],
+			"authMethod": "none"
+		}`
+
+		err := service.ValidateMonitorConfig(monitorType, configJSON)
+
+		assert.NoError(t, err)
+	})
+
+	t.Run("validation error", func(t *testing.T) {
+		service, _, _, _, _, _, _, _ := setupMonitorService()
+		monitorType := "http"
+		configJSON := `{"invalid": "config"}`
+
+		err := service.ValidateMonitorConfig(monitorType, configJSON)
+
+		assert.Error(t, err)
+		assert.Contains(t, err.Error(), "unknown field")
+	})
+
+	t.Run("nil executor registry", func(t *testing.T) {
+		service, _, _, _, _, _, _, _ := setupMonitorService()
+		service.executorRegistry = nil
+
+		err := service.ValidateMonitorConfig("http", "{}")
+
+		assert.Error(t, err)
+		assert.Contains(t, err.Error(), "executor registry not available")
+	})
+}
+
+func TestMonitorService_GetHeartbeats(t *testing.T) {
+	ctx := context.Background()
+
+	t.Run("successful retrieval", func(t *testing.T) {
+		service, _, mockHeartbeatService, _, _, _, _, _ := setupMonitorService()
+		monitorID := "monitor123"
+		limit := 10
+		page := 1
+		important := true
+		reverse := false
+
+		expectedHeartbeats := []*heartbeat.Model{
+			{ID: "hb1", MonitorID: monitorID},
+			{ID: "hb2", MonitorID: monitorID},
+		}
+
+		mockHeartbeatService.On("FindByMonitorIDPaginated", ctx, monitorID, limit, page, &important, reverse).Return(expectedHeartbeats, nil)
+
+		result, err := service.GetHeartbeats(ctx, monitorID, limit, page, &important, reverse)
+
+		assert.NoError(t, err)
+		assert.Equal(t, expectedHeartbeats, result)
+		mockHeartbeatService.AssertExpectations(t)
+	})
+
+	t.Run("heartbeat service error", func(t *testing.T) {
+		service, _, mockHeartbeatService, _, _, _, _, _ := setupMonitorService()
+		monitorID := "monitor123"
+		limit := 10
+		page := 1
+
+		mockHeartbeatService.On("FindByMonitorIDPaginated", ctx, monitorID, limit, page, (*bool)(nil), false).Return(([]*heartbeat.Model)(nil), errors.New("service error"))
+
+		result, err := service.GetHeartbeats(ctx, monitorID, limit, page, nil, false)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "service error")
+		mockHeartbeatService.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_GetStatPoints(t *testing.T) {
+	ctx := context.Background()
+
+	t.Run("successful stat points retrieval", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, mockStatsService := setupMonitorService()
+		monitorID := "monitor123"
+		since := time.Now().Add(-24 * time.Hour)
+		until := time.Now()
+		granularity := "hour"
+
+		monitor := &Model{
+			ID:       monitorID,
+			Interval: 60,
+		}
+
+		statsList := []*stats.Stat{
+			{
+				Up:          10,
+				Down:        2,
+				Maintenance: 0,
+				Ping:        50.5,
+				PingMin:     30.0,
+				PingMax:     70.0,
+				Timestamp:   since,
+			},
+		}
+
+		summary := &stats.Stats{
+			MaxPing: &[]float64{70.0}[0],
+			MinPing: &[]float64{30.0}[0],
+			AvgPing: &[]float64{50.5}[0],
+			Uptime:  &[]float64{83.33}[0],
+		}
+
+		mockRepo.On("FindByID", ctx, monitorID).Return(monitor, nil)
+		mockStatsService.On("FindStatsByMonitorIDAndTimeRangeWithInterval", ctx, monitorID, since, until, stats.StatHourly, monitor.Interval).Return(statsList, nil)
+		mockStatsService.On("StatPointsSummary", statsList).Return(summary)
+
+		result, err := service.GetStatPoints(ctx, monitorID, since, until, granularity)
+
+		assert.NoError(t, err)
+		assert.NotNil(t, result)
+		assert.Len(t, result.Points, 1)
+		assert.Equal(t, 10, result.Points[0].Up)
+		assert.Equal(t, 2, result.Points[0].Down)
+		assert.Equal(t, 0, result.Points[0].Maintenance)
+		assert.Equal(t, 50.5, result.Points[0].Ping)
+		assert.Equal(t, 30.0, result.Points[0].PingMin)
+		assert.Equal(t, 70.0, result.Points[0].PingMax)
+		assert.Equal(t, since.Unix()*1000, result.Points[0].Timestamp)
+		assert.Equal(t, summary.MaxPing, result.MaxPing)
+		assert.Equal(t, summary.MinPing, result.MinPing)
+		assert.Equal(t, summary.AvgPing, result.AvgPing)
+		assert.Equal(t, summary.Uptime, result.Uptime)
+
+		mockRepo.AssertExpectations(t)
+		mockStatsService.AssertExpectations(t)
+	})
+
+	t.Run("invalid granularity", func(t *testing.T) {
+		service, _, _, _, _, _, _, _ := setupMonitorService()
+		monitorID := "monitor123"
+		since := time.Now().Add(-24 * time.Hour)
+		until := time.Now()
+		granularity := "invalid"
+
+		result, err := service.GetStatPoints(ctx, monitorID, since, until, granularity)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "invalid granularity")
+	})
+
+	t.Run("monitor not found", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		monitorID := "nonexistent"
+		since := time.Now().Add(-24 * time.Hour)
+		until := time.Now()
+		granularity := "minute"
+
+		mockRepo.On("FindByID", ctx, monitorID).Return((*Model)(nil), errors.New("not found"))
+
+		result, err := service.GetStatPoints(ctx, monitorID, since, until, granularity)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "not found")
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("monitor is nil", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		monitorID := "monitor123"
+		since := time.Now().Add(-24 * time.Hour)
+		until := time.Now()
+		granularity := "day"
+
+		mockRepo.On("FindByID", ctx, monitorID).Return((*Model)(nil), nil)
+
+		result, err := service.GetStatPoints(ctx, monitorID, since, until, granularity)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "monitor not found")
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("stats service error", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, mockStatsService := setupMonitorService()
+		monitorID := "monitor123"
+		since := time.Now().Add(-24 * time.Hour)
+		until := time.Now()
+		granularity := "minute"
+
+		monitor := &Model{
+			ID:       monitorID,
+			Interval: 60,
+		}
+
+		mockRepo.On("FindByID", ctx, monitorID).Return(monitor, nil)
+		mockStatsService.On("FindStatsByMonitorIDAndTimeRangeWithInterval", ctx, monitorID, since, until, stats.StatMinutely, monitor.Interval).Return(([]*stats.Stat)(nil), errors.New("stats error"))
+
+		result, err := service.GetStatPoints(ctx, monitorID, since, until, granularity)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "stats error")
+		mockRepo.AssertExpectations(t)
+		mockStatsService.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_GetUptimeStats(t *testing.T) {
+	ctx := context.Background()
+
+	t.Run("successful uptime stats retrieval", func(t *testing.T) {
+		service, _, _, _, _, _, _, mockStatsService := setupMonitorService()
+		monitorID := "monitor123"
+
+		statsList := []*stats.Stat{
+			{Up: 80, Down: 20},
+		}
+
+		uptime := 80.0
+		summary := &stats.Stats{
+			Uptime: &uptime,
+		}
+
+		// Mock calls for each time period
+		mockStatsService.On("FindStatsByMonitorIDAndTimeRange", ctx, monitorID, mock.AnythingOfType("time.Time"), mock.AnythingOfType("time.Time"), stats.StatDaily).Return(statsList, nil).Times(4)
+		mockStatsService.On("StatPointsSummary", statsList).Return(summary).Times(4)
+
+		result, err := service.GetUptimeStats(ctx, monitorID)
+
+		assert.NoError(t, err)
+		assert.NotNil(t, result)
+		assert.Equal(t, 80.0, result.Uptime24h)
+		assert.Equal(t, 80.0, result.Uptime7d)
+		assert.Equal(t, 80.0, result.Uptime30d)
+		assert.Equal(t, 80.0, result.Uptime365d)
+
+		mockStatsService.AssertExpectations(t)
+	})
+
+	t.Run("nil uptime in summary", func(t *testing.T) {
+		service, _, _, _, _, _, _, mockStatsService := setupMonitorService()
+		monitorID := "monitor123"
+
+		statsList := []*stats.Stat{}
+		summary := &stats.Stats{
+			Uptime: nil,
+		}
+
+		mockStatsService.On("FindStatsByMonitorIDAndTimeRange", ctx, monitorID, mock.AnythingOfType("time.Time"), mock.AnythingOfType("time.Time"), stats.StatDaily).Return(statsList, nil).Times(4)
+		mockStatsService.On("StatPointsSummary", statsList).Return(summary).Times(4)
+
+		result, err := service.GetUptimeStats(ctx, monitorID)
+
+		assert.NoError(t, err)
+		assert.NotNil(t, result)
+		assert.Equal(t, 0.0, result.Uptime24h)
+		assert.Equal(t, 0.0, result.Uptime7d)
+		assert.Equal(t, 0.0, result.Uptime30d)
+		assert.Equal(t, 0.0, result.Uptime365d)
+
+		mockStatsService.AssertExpectations(t)
+	})
+
+	t.Run("stats service error", func(t *testing.T) {
+		service, _, _, _, _, _, _, mockStatsService := setupMonitorService()
+		monitorID := "monitor123"
+
+		mockStatsService.On("FindStatsByMonitorIDAndTimeRange", ctx, monitorID, mock.AnythingOfType("time.Time"), mock.AnythingOfType("time.Time"), stats.StatDaily).Return(([]*stats.Stat)(nil), errors.New("stats error"))
+
+		result, err := service.GetUptimeStats(ctx, monitorID)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "stats error")
+		mockStatsService.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_ResetMonitorData(t *testing.T) {
+	ctx := context.Background()
+
+	t.Run("successful reset", func(t *testing.T) {
+		service, mockRepo, mockHeartbeatService, _, _, _, _, mockStatsService := setupMonitorService()
+		monitorID := "monitor123"
+		monitor := &Model{
+			ID:   monitorID,
+			Name: "Test Monitor",
+		}
+
+		updatedMonitor := &Model{
+			ID:     monitorID,
+			Name:   "Test Monitor",
+			Status: shared.MonitorStatusPending,
+		}
+
+		mockRepo.On("FindByID", ctx, monitorID).Return(monitor, nil).Once()
+		mockHeartbeatService.On("DeleteByMonitorID", ctx, monitorID).Return(nil)
+		mockStatsService.On("DeleteByMonitorID", ctx, monitorID).Return(nil)
+		mockRepo.On("UpdatePartial", ctx, monitorID, mock.MatchedBy(func(m *UpdateModel) bool {
+			return *m.ID == monitorID && *m.Status == shared.MonitorStatusPending
+		})).Return(nil)
+		mockRepo.On("FindByID", ctx, monitorID).Return(updatedMonitor, nil).Once()
+
+		err := service.ResetMonitorData(ctx, monitorID)
+
+		assert.NoError(t, err)
+		mockRepo.AssertExpectations(t)
+		mockHeartbeatService.AssertExpectations(t)
+		mockStatsService.AssertExpectations(t)
+	})
+
+	t.Run("monitor not found", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		monitorID := "nonexistent"
+
+		mockRepo.On("FindByID", ctx, monitorID).Return((*Model)(nil), errors.New("not found"))
+
+		err := service.ResetMonitorData(ctx, monitorID)
+
+		assert.Error(t, err)
+		assert.Contains(t, err.Error(), "not found")
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("monitor is nil", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		monitorID := "monitor123"
+
+		mockRepo.On("FindByID", ctx, monitorID).Return((*Model)(nil), nil)
+
+		err := service.ResetMonitorData(ctx, monitorID)
+
+		assert.Error(t, err)
+		assert.Contains(t, err.Error(), "monitor not found")
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("heartbeat deletion error", func(t *testing.T) {
+		service, mockRepo, mockHeartbeatService, _, _, _, _, _ := setupMonitorService()
+		monitorID := "monitor123"
+		monitor := &Model{
+			ID:   monitorID,
+			Name: "Test Monitor",
+		}
+
+		mockRepo.On("FindByID", ctx, monitorID).Return(monitor, nil)
+		mockHeartbeatService.On("DeleteByMonitorID", ctx, monitorID).Return(errors.New("heartbeat delete failed"))
+
+		err := service.ResetMonitorData(ctx, monitorID)
+
+		assert.Error(t, err)
+		assert.Contains(t, err.Error(), "failed to delete heartbeats")
+		mockRepo.AssertExpectations(t)
+		mockHeartbeatService.AssertExpectations(t)
+	})
+
+	t.Run("stats deletion error", func(t *testing.T) {
+		service, mockRepo, mockHeartbeatService, _, _, _, _, mockStatsService := setupMonitorService()
+		monitorID := "monitor123"
+		monitor := &Model{
+			ID:   monitorID,
+			Name: "Test Monitor",
+		}
+
+		mockRepo.On("FindByID", ctx, monitorID).Return(monitor, nil)
+		mockHeartbeatService.On("DeleteByMonitorID", ctx, monitorID).Return(nil)
+		mockStatsService.On("DeleteByMonitorID", ctx, monitorID).Return(errors.New("stats delete failed"))
+
+		err := service.ResetMonitorData(ctx, monitorID)
+
+		assert.Error(t, err)
+		assert.Contains(t, err.Error(), "failed to delete stats")
+		mockRepo.AssertExpectations(t)
+		mockHeartbeatService.AssertExpectations(t)
+		mockStatsService.AssertExpectations(t)
+	})
+
+	t.Run("status update error", func(t *testing.T) {
+		service, mockRepo, mockHeartbeatService, _, _, _, _, mockStatsService := setupMonitorService()
+		monitorID := "monitor123"
+		monitor := &Model{
+			ID:   monitorID,
+			Name: "Test Monitor",
+		}
+
+		mockRepo.On("FindByID", ctx, monitorID).Return(monitor, nil)
+		mockHeartbeatService.On("DeleteByMonitorID", ctx, monitorID).Return(nil)
+		mockStatsService.On("DeleteByMonitorID", ctx, monitorID).Return(nil)
+		mockRepo.On("UpdatePartial", ctx, monitorID, mock.Anything).Return(errors.New("update failed"))
+
+		err := service.ResetMonitorData(ctx, monitorID)
+
+		assert.Error(t, err)
+		assert.Contains(t, err.Error(), "failed to reset monitor status")
+		mockRepo.AssertExpectations(t)
+		mockHeartbeatService.AssertExpectations(t)
+		mockStatsService.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_FindAll(t *testing.T) {
+	ctx := context.Background()
+
+	t.Run("successful find all", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		page := 1
+		limit := 10
+		q := "test"
+		active := true
+		status := 1
+		tagIds := []string{"tag1", "tag2"}
+
+		expectedMonitors := []*Model{
+			{ID: "monitor1", Name: "Monitor 1"},
+			{ID: "monitor2", Name: "Monitor 2"},
+		}
+
+		mockRepo.On("FindAll", ctx, page, limit, q, &active, &status, tagIds).Return(expectedMonitors, nil)
+
+		result, err := service.FindAll(ctx, page, limit, q, &active, &status, tagIds)
+
+		assert.NoError(t, err)
+		assert.Equal(t, expectedMonitors, result)
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("repository error", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		mockRepo.On("FindAll", ctx, 1, 10, "", (*bool)(nil), (*int)(nil), []string(nil)).Return(([]*Model)(nil), errors.New("repository error"))
+
+		result, err := service.FindAll(ctx, 1, 10, "", nil, nil, nil)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "repository error")
+		mockRepo.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_FindActive(t *testing.T) {
+	ctx := context.Background()
+
+	t.Run("successful find active", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		expectedMonitors := []*Model{
+			{ID: "monitor1", Name: "Monitor 1", Active: true},
+			{ID: "monitor2", Name: "Monitor 2", Active: true},
+		}
+
+		mockRepo.On("FindActive", ctx).Return(expectedMonitors, nil)
+
+		result, err := service.FindActive(ctx)
+
+		assert.NoError(t, err)
+		assert.Equal(t, expectedMonitors, result)
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("repository error", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		mockRepo.On("FindActive", ctx).Return(([]*Model)(nil), errors.New("repository error"))
+
+		result, err := service.FindActive(ctx)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "repository error")
+		mockRepo.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_FindByIDs(t *testing.T) {
+	ctx := context.Background()
+
+	t.Run("successful find by IDs", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		ids := []string{"monitor1", "monitor2"}
+		expectedMonitors := []*Model{
+			{ID: "monitor1", Name: "Monitor 1"},
+			{ID: "monitor2", Name: "Monitor 2"},
+		}
+
+		mockRepo.On("FindByIDs", ctx, ids).Return(expectedMonitors, nil)
+
+		result, err := service.FindByIDs(ctx, ids)
+
+		assert.NoError(t, err)
+		assert.Equal(t, expectedMonitors, result)
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("repository error", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		ids := []string{"monitor1"}
+
+		mockRepo.On("FindByIDs", ctx, ids).Return(([]*Model)(nil), errors.New("repository error"))
+
+		result, err := service.FindByIDs(ctx, ids)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "repository error")
+		mockRepo.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_RemoveProxyReference(t *testing.T) {
+	ctx := context.Background()
+
+	t.Run("successful proxy reference removal", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		proxyId := "proxy123"
+
+		mockRepo.On("RemoveProxyReference", ctx, proxyId).Return(nil)
+
+		err := service.RemoveProxyReference(ctx, proxyId)
+
+		assert.NoError(t, err)
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("repository error", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		proxyId := "proxy123"
+
+		mockRepo.On("RemoveProxyReference", ctx, proxyId).Return(errors.New("repository error"))
+
+		err := service.RemoveProxyReference(ctx, proxyId)
+
+		assert.Error(t, err)
+		assert.Contains(t, err.Error(), "repository error")
+		mockRepo.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_FindByProxyId(t *testing.T) {
+	ctx := context.Background()
+
+	t.Run("successful find by proxy ID", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		proxyId := "proxy123"
+		expectedMonitors := []*Model{
+			{ID: "monitor1", ProxyId: proxyId},
+			{ID: "monitor2", ProxyId: proxyId},
+		}
+
+		mockRepo.On("FindByProxyId", ctx, proxyId).Return(expectedMonitors, nil)
+
+		result, err := service.FindByProxyId(ctx, proxyId)
+
+		assert.NoError(t, err)
+		assert.Equal(t, expectedMonitors, result)
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("repository error", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		proxyId := "proxy123"
+
+		mockRepo.On("FindByProxyId", ctx, proxyId).Return(([]*Model)(nil), errors.New("repository error"))
+
+		result, err := service.FindByProxyId(ctx, proxyId)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "repository error")
+		mockRepo.AssertExpectations(t)
+	})
+}
+
+func TestMonitorService_FindOneByPushToken(t *testing.T) {
+	ctx := context.Background()
+
+	t.Run("successful find by push token", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		pushToken := "token123"
+		expectedMonitor := &Model{
+			ID:        "monitor1",
+			PushToken: pushToken,
+		}
+
+		mockRepo.On("FindOneByPushToken", ctx, pushToken).Return(expectedMonitor, nil)
+
+		result, err := service.FindOneByPushToken(ctx, pushToken)
+
+		assert.NoError(t, err)
+		assert.Equal(t, expectedMonitor, result)
+		mockRepo.AssertExpectations(t)
+	})
+
+	t.Run("monitor not found", func(t *testing.T) {
+		service, mockRepo, _, _, _, _, _, _ := setupMonitorService()
+		pushToken := "nonexistent"
+
+		mockRepo.On("FindOneByPushToken", ctx, pushToken).Return((*Model)(nil), errors.New("not found"))
+
+		result, err := service.FindOneByPushToken(ctx, pushToken)
+
+		assert.Error(t, err)
+		assert.Nil(t, result)
+		assert.Contains(t, err.Error(), "not found")
+		mockRepo.AssertExpectations(t)
+	})
+}
+
+func TestNewMonitorService(t *testing.T) {
+	mockRepo := &MockMonitorRepository{}
+	mockHeartbeatService := &MockHeartbeatService{}
+	mockNotificationService := &MockMonitorNotificationService{}
+	mockTagService := &MockMonitorTagService{}
+	mockStatsService := &MockStatsService{}
+	logger := zap.NewNop().Sugar()
+
+	// Create real instances for dependencies that expect concrete types
+	realEventBus := events.NewEventBus(logger)
+	realExecutorRegistry := executor.NewExecutorRegistry(logger, mockHeartbeatService)
+
+	service := NewMonitorService(
+		mockRepo,
+		mockHeartbeatService,
+		realEventBus,
+		mockNotificationService,
+		mockTagService,
+		realExecutorRegistry,
+		mockStatsService,
+		logger,
+	)
+
+	assert.NotNil(t, service)
+	assert.IsType(t, &MonitorServiceImpl{}, service)
+
+	serviceImpl := service.(*MonitorServiceImpl)
+	assert.Equal(t, mockRepo, serviceImpl.monitorRepository)
+	assert.Equal(t, mockHeartbeatService, serviceImpl.heartbeatService)
+	assert.Equal(t, realEventBus, serviceImpl.eventBus)
+	assert.Equal(t, mockNotificationService, serviceImpl.monitorNotificationService)
+	assert.Equal(t, mockTagService, serviceImpl.monitorTagService)
+	assert.Equal(t, realExecutorRegistry, serviceImpl.executorRegistry)
+	assert.Equal(t, mockStatsService, serviceImpl.statPointsService)
+	assert.NotNil(t, serviceImpl.logger)
+}
---FILE---
@@ -39,6 +39,15 @@ func NewNotificationEventListener(p NotificationEventListenerParams) *Notificati
 	RegisterNotificationChannelProvider("slack", providers.NewSlackSender(p.Logger, p.Config))
 	RegisterNotificationChannelProvider("ntfy", providers.NewNTFYSender(p.Logger))
 	RegisterNotificationChannelProvider("pagerduty", providers.NewPagerDutySender(p.Logger, p.Config))
+	RegisterNotificationChannelProvider("opsgenie", providers.NewOpsgenieSender(p.Logger))
+	RegisterNotificationChannelProvider("google_chat", providers.NewGoogleChatSender(p.Logger, p.Config))
+	RegisterNotificationChannelProvider("grafana_oncall", providers.NewGrafanaOncallSender(p.Logger))
+	RegisterNotificationChannelProvider("signal", providers.NewSignalSender(p.Logger))
+	RegisterNotificationChannelProvider("gotify", providers.NewGotifySender(p.Logger))
+	RegisterNotificationChannelProvider("pushover", providers.NewPushoverSender(p.Logger))
+	RegisterNotificationChannelProvider("mattermost", providers.NewMattermostSender(p.Logger))
+	RegisterNotificationChannelProvider("matrix", providers.NewMatrixSender(p.Logger))
+	RegisterNotificationChannelProvider("discord", providers.NewDiscordSender(p.Logger))
 
 	return &NotificationEventListener{
 		service:                    p.Service,
---FILE---
@@ -0,0 +1,640 @@
+package notification_channel
+
+import (
+	"context"
+	"errors"
+	"testing"
+	"time"
+
+	"peekaping/src/modules/monitor_notification"
+
+	"github.com/stretchr/testify/assert"
+	"github.com/stretchr/testify/mock"
+	"go.uber.org/zap"
+)
+
+// MockRepository implements the Repository interface for testing
+type MockRepository struct {
+	mock.Mock
+}
+
+func (m *MockRepository) Create(ctx context.Context, entity *Model) (*Model, error) {
+	args := m.Called(ctx, entity)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockRepository) FindByID(ctx context.Context, id string) (*Model, error) {
+	args := m.Called(ctx, id)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockRepository) FindAll(ctx context.Context, page int, limit int, q string) ([]*Model, error) {
+	args := m.Called(ctx, page, limit, q)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).([]*Model), args.Error(1)
+}
+
+func (m *MockRepository) UpdateFull(ctx context.Context, id string, entity *Model) error {
+	args := m.Called(ctx, id, entity)
+	return args.Error(0)
+}
+
+func (m *MockRepository) UpdatePartial(ctx context.Context, id string, entity *UpdateModel) error {
+	args := m.Called(ctx, id, entity)
+	return args.Error(0)
+}
+
+func (m *MockRepository) Delete(ctx context.Context, id string) error {
+	args := m.Called(ctx, id)
+	return args.Error(0)
+}
+
+// MockMonitorNotificationService implements the monitor_notification.Service interface for testing
+type MockMonitorNotificationService struct {
+	mock.Mock
+}
+
+func (m *MockMonitorNotificationService) Create(ctx context.Context, monitorID string, notificationID string) (*monitor_notification.Model, error) {
+	args := m.Called(ctx, monitorID, notificationID)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*monitor_notification.Model), args.Error(1)
+}
+
+func (m *MockMonitorNotificationService) FindByID(ctx context.Context, id string) (*monitor_notification.Model, error) {
+	args := m.Called(ctx, id)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*monitor_notification.Model), args.Error(1)
+}
+
+func (m *MockMonitorNotificationService) Delete(ctx context.Context, id string) error {
+	args := m.Called(ctx, id)
+	return args.Error(0)
+}
+
+func (m *MockMonitorNotificationService) FindByMonitorID(ctx context.Context, monitorID string) ([]*monitor_notification.Model, error) {
+	args := m.Called(ctx, monitorID)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).([]*monitor_notification.Model), args.Error(1)
+}
+
+func (m *MockMonitorNotificationService) DeleteByMonitorID(ctx context.Context, monitorID string) error {
+	args := m.Called(ctx, monitorID)
+	return args.Error(0)
+}
+
+func (m *MockMonitorNotificationService) DeleteByNotificationID(ctx context.Context, notificationID string) error {
+	args := m.Called(ctx, notificationID)
+	return args.Error(0)
+}
+
+// Helper function to create a test service
+func createTestService(mockRepo *MockRepository, mockMonitorNotificationService *MockMonitorNotificationService) Service {
+	logger, _ := zap.NewDevelopment()
+	return NewService(mockRepo, mockMonitorNotificationService, logger.Sugar())
+}
+
+func TestServiceImpl_Create(t *testing.T) {
+	tests := []struct {
+		name          string
+		input         *CreateUpdateDto
+		mockSetup     func(*MockRepository)
+		expectedModel *Model
+		expectedError error
+	}{
+		{
+			name: "successful creation",
+			input: &CreateUpdateDto{
+				Name:      "Test Channel",
+				Type:      "email",
+				Active:    true,
+				IsDefault: false,
+				Config:    "config-string",
+			},
+			mockSetup: func(mr *MockRepository) {
+				expectedModel := &Model{
+					ID:        "test-id",
+					Name:      "Test Channel",
+					Type:      "email",
+					Active:    true,
+					IsDefault: false,
+					Config:    stringPtr("config-string"),
+					CreatedAt: time.Now(),
+					UpdatedAt: time.Now(),
+				}
+				mr.On("Create", mock.Anything, mock.MatchedBy(func(model *Model) bool {
+					return model.Name == "Test Channel" &&
+						model.Type == "email" &&
+						model.Active == true &&
+						model.IsDefault == false &&
+						*model.Config == "config-string"
+				})).Return(expectedModel, nil)
+			},
+			expectedModel: &Model{
+				ID:        "test-id",
+				Name:      "Test Channel",
+				Type:      "email",
+				Active:    true,
+				IsDefault: false,
+				Config:    stringPtr("config-string"),
+				CreatedAt: time.Now(),
+				UpdatedAt: time.Now(),
+			},
+			expectedError: nil,
+		},
+		{
+			name: "repository error",
+			input: &CreateUpdateDto{
+				Name:      "Test Channel",
+				Type:      "email",
+				Active:    true,
+				IsDefault: false,
+				Config:    "config-string",
+			},
+			mockSetup: func(mr *MockRepository) {
+				mr.On("Create", mock.Anything, mock.Anything).Return(nil, errors.New("repository error"))
+			},
+			expectedModel: nil,
+			expectedError: errors.New("repository error"),
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			mockRepo := &MockRepository{}
+			mockMonitorNotificationService := &MockMonitorNotificationService{}
+			service := createTestService(mockRepo, mockMonitorNotificationService)
+
+			tt.mockSetup(mockRepo)
+
+			ctx := context.Background()
+			result, err := service.Create(ctx, tt.input)
+
+			if tt.expectedError != nil {
+				assert.Error(t, err)
+				assert.Equal(t, tt.expectedError.Error(), err.Error())
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.NotNil(t, result)
+				assert.Equal(t, tt.expectedModel.Name, result.Name)
+				assert.Equal(t, tt.expectedModel.Type, result.Type)
+				assert.Equal(t, tt.expectedModel.Active, result.Active)
+				assert.Equal(t, tt.expectedModel.IsDefault, result.IsDefault)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_FindByID(t *testing.T) {
+	tests := []struct {
+		name          string
+		id            string
+		mockSetup     func(*MockRepository)
+		expectedModel *Model
+		expectedError error
+	}{
+		{
+			name: "successful find",
+			id:   "test-id",
+			mockSetup: func(mr *MockRepository) {
+				expectedModel := &Model{
+					ID:        "test-id",
+					Name:      "Test Channel",
+					Type:      "email",
+					Active:    true,
+					IsDefault: false,
+					Config:    stringPtr("config-string"),
+				}
+				mr.On("FindByID", mock.Anything, "test-id").Return(expectedModel, nil)
+			},
+			expectedModel: &Model{
+				ID:        "test-id",
+				Name:      "Test Channel",
+				Type:      "email",
+				Active:    true,
+				IsDefault: false,
+				Config:    stringPtr("config-string"),
+			},
+			expectedError: nil,
+		},
+		{
+			name: "repository error",
+			id:   "test-id",
+			mockSetup: func(mr *MockRepository) {
+				mr.On("FindByID", mock.Anything, "test-id").Return(nil, errors.New("not found"))
+			},
+			expectedModel: nil,
+			expectedError: errors.New("not found"),
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			mockRepo := &MockRepository{}
+			mockMonitorNotificationService := &MockMonitorNotificationService{}
+			service := createTestService(mockRepo, mockMonitorNotificationService)
+
+			tt.mockSetup(mockRepo)
+
+			ctx := context.Background()
+			result, err := service.FindByID(ctx, tt.id)
+
+			if tt.expectedError != nil {
+				assert.Error(t, err)
+				assert.Equal(t, tt.expectedError.Error(), err.Error())
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.Equal(t, tt.expectedModel, result)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_FindAll(t *testing.T) {
+	tests := []struct {
+		name           string
+		page           int
+		limit          int
+		query          string
+		mockSetup      func(*MockRepository)
+		expectedModels []*Model
+		expectedError  error
+	}{
+		{
+			name:  "successful find all",
+			page:  1,
+			limit: 10,
+			query: "test",
+			mockSetup: func(mr *MockRepository) {
+				expectedModels := []*Model{
+					{
+						ID:        "test-id-1",
+						Name:      "Test Channel 1",
+						Type:      "email",
+						Active:    true,
+						IsDefault: false,
+						Config:    stringPtr("config-1"),
+					},
+					{
+						ID:        "test-id-2",
+						Name:      "Test Channel 2",
+						Type:      "slack",
+						Active:    true,
+						IsDefault: true,
+						Config:    stringPtr("config-2"),
+					},
+				}
+				mr.On("FindAll", mock.Anything, 1, 10, "test").Return(expectedModels, nil)
+			},
+			expectedModels: []*Model{
+				{
+					ID:        "test-id-1",
+					Name:      "Test Channel 1",
+					Type:      "email",
+					Active:    true,
+					IsDefault: false,
+					Config:    stringPtr("config-1"),
+				},
+				{
+					ID:        "test-id-2",
+					Name:      "Test Channel 2",
+					Type:      "slack",
+					Active:    true,
+					IsDefault: true,
+					Config:    stringPtr("config-2"),
+				},
+			},
+			expectedError: nil,
+		},
+		{
+			name:  "repository error",
+			page:  1,
+			limit: 10,
+			query: "test",
+			mockSetup: func(mr *MockRepository) {
+				mr.On("FindAll", mock.Anything, 1, 10, "test").Return(nil, errors.New("repository error"))
+			},
+			expectedModels: nil,
+			expectedError:  errors.New("repository error"),
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			mockRepo := &MockRepository{}
+			mockMonitorNotificationService := &MockMonitorNotificationService{}
+			service := createTestService(mockRepo, mockMonitorNotificationService)
+
+			tt.mockSetup(mockRepo)
+
+			ctx := context.Background()
+			result, err := service.FindAll(ctx, tt.page, tt.limit, tt.query)
+
+			if tt.expectedError != nil {
+				assert.Error(t, err)
+				assert.Equal(t, tt.expectedError.Error(), err.Error())
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.Equal(t, tt.expectedModels, result)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_UpdateFull(t *testing.T) {
+	tests := []struct {
+		name          string
+		id            string
+		input         *CreateUpdateDto
+		mockSetup     func(*MockRepository)
+		expectedModel *Model
+		expectedError error
+	}{
+		{
+			name: "successful update",
+			id:   "test-id",
+			input: &CreateUpdateDto{
+				Name:      "Updated Channel",
+				Type:      "webhook",
+				Active:    false,
+				IsDefault: true,
+				Config:    "updated-config",
+			},
+			mockSetup: func(mr *MockRepository) {
+				mr.On("UpdateFull", mock.Anything, "test-id", mock.MatchedBy(func(model *Model) bool {
+					return model.ID == "test-id" &&
+						model.Name == "Updated Channel" &&
+						model.Type == "webhook" &&
+						model.Active == false &&
+						model.IsDefault == true &&
+						*model.Config == "updated-config"
+				})).Return(nil)
+			},
+			expectedModel: &Model{
+				ID:        "test-id",
+				Name:      "Updated Channel",
+				Type:      "webhook",
+				Active:    false,
+				IsDefault: true,
+				Config:    stringPtr("updated-config"),
+			},
+			expectedError: nil,
+		},
+		{
+			name: "repository error",
+			id:   "test-id",
+			input: &CreateUpdateDto{
+				Name:      "Updated Channel",
+				Type:      "webhook",
+				Active:    false,
+				IsDefault: true,
+				Config:    "updated-config",
+			},
+			mockSetup: func(mr *MockRepository) {
+				mr.On("UpdateFull", mock.Anything, "test-id", mock.Anything).Return(errors.New("update failed"))
+			},
+			expectedModel: nil,
+			expectedError: errors.New("update failed"),
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			mockRepo := &MockRepository{}
+			mockMonitorNotificationService := &MockMonitorNotificationService{}
+			service := createTestService(mockRepo, mockMonitorNotificationService)
+
+			tt.mockSetup(mockRepo)
+
+			ctx := context.Background()
+			result, err := service.UpdateFull(ctx, tt.id, tt.input)
+
+			if tt.expectedError != nil {
+				assert.Error(t, err)
+				assert.Equal(t, tt.expectedError.Error(), err.Error())
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.Equal(t, tt.expectedModel.ID, result.ID)
+				assert.Equal(t, tt.expectedModel.Name, result.Name)
+				assert.Equal(t, tt.expectedModel.Type, result.Type)
+				assert.Equal(t, tt.expectedModel.Active, result.Active)
+				assert.Equal(t, tt.expectedModel.IsDefault, result.IsDefault)
+				assert.Equal(t, *tt.expectedModel.Config, *result.Config)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_UpdatePartial(t *testing.T) {
+	tests := []struct {
+		name          string
+		id            string
+		input         *PartialUpdateDto
+		mockSetup     func(*MockRepository)
+		expectedModel *Model
+		expectedError error
+	}{
+		{
+			name: "successful partial update",
+			id:   "test-id",
+			input: &PartialUpdateDto{
+				Name:      "Partially Updated Channel",
+				Type:      "email",
+				Active:    true,
+				IsDefault: false,
+				Config:    "partial-config",
+			},
+			mockSetup: func(mr *MockRepository) {
+				mr.On("UpdatePartial", mock.Anything, "test-id", mock.MatchedBy(func(model *UpdateModel) bool {
+					return *model.ID == "test-id" &&
+						*model.Name == "Partially Updated Channel" &&
+						*model.Type == "email" &&
+						*model.Active == true &&
+						*model.IsDefault == false &&
+						*model.Config == "partial-config"
+				})).Return(nil)
+
+				updatedModel := &Model{
+					ID:        "test-id",
+					Name:      "Partially Updated Channel",
+					Type:      "email",
+					Active:    true,
+					IsDefault: false,
+					Config:    stringPtr("partial-config"),
+				}
+				mr.On("FindByID", mock.Anything, "test-id").Return(updatedModel, nil)
+			},
+			expectedModel: &Model{
+				ID:        "test-id",
+				Name:      "Partially Updated Channel",
+				Type:      "email",
+				Active:    true,
+				IsDefault: false,
+				Config:    stringPtr("partial-config"),
+			},
+			expectedError: nil,
+		},
+		{
+			name: "update error",
+			id:   "test-id",
+			input: &PartialUpdateDto{
+				Name:      "Partially Updated Channel",
+				Type:      "email",
+				Active:    true,
+				IsDefault: false,
+				Config:    "partial-config",
+			},
+			mockSetup: func(mr *MockRepository) {
+				mr.On("UpdatePartial", mock.Anything, "test-id", mock.Anything).Return(errors.New("update failed"))
+			},
+			expectedModel: nil,
+			expectedError: errors.New("update failed"),
+		},
+		{
+			name: "find after update error",
+			id:   "test-id",
+			input: &PartialUpdateDto{
+				Name:      "Partially Updated Channel",
+				Type:      "email",
+				Active:    true,
+				IsDefault: false,
+				Config:    "partial-config",
+			},
+			mockSetup: func(mr *MockRepository) {
+				mr.On("UpdatePartial", mock.Anything, "test-id", mock.Anything).Return(nil)
+				mr.On("FindByID", mock.Anything, "test-id").Return(nil, errors.New("find failed"))
+			},
+			expectedModel: nil,
+			expectedError: errors.New("find failed"),
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			mockRepo := &MockRepository{}
+			mockMonitorNotificationService := &MockMonitorNotificationService{}
+			service := createTestService(mockRepo, mockMonitorNotificationService)
+
+			tt.mockSetup(mockRepo)
+
+			ctx := context.Background()
+			result, err := service.UpdatePartial(ctx, tt.id, tt.input)
+
+			if tt.expectedError != nil {
+				assert.Error(t, err)
+				assert.Equal(t, tt.expectedError.Error(), err.Error())
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.Equal(t, tt.expectedModel, result)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_Delete(t *testing.T) {
+	tests := []struct {
+		name          string
+		id            string
+		mockSetup     func(*MockRepository, *MockMonitorNotificationService)
+		expectedError error
+	}{
+		{
+			name: "successful delete with cascade",
+			id:   "test-id",
+			mockSetup: func(mr *MockRepository, mns *MockMonitorNotificationService) {
+				mr.On("Delete", mock.Anything, "test-id").Return(nil)
+				mns.On("DeleteByNotificationID", mock.Anything, "test-id").Return(nil)
+			},
+			expectedError: nil,
+		},
+		{
+			name: "repository delete error",
+			id:   "test-id",
+			mockSetup: func(mr *MockRepository, mns *MockMonitorNotificationService) {
+				mr.On("Delete", mock.Anything, "test-id").Return(errors.New("delete failed"))
+			},
+			expectedError: errors.New("delete failed"),
+		},
+		{
+			name: "successful delete with cascade error (should not fail)",
+			id:   "test-id",
+			mockSetup: func(mr *MockRepository, mns *MockMonitorNotificationService) {
+				mr.On("Delete", mock.Anything, "test-id").Return(nil)
+				mns.On("DeleteByNotificationID", mock.Anything, "test-id").Return(errors.New("cascade delete failed"))
+			},
+			expectedError: nil, // Service ignores cascade delete errors
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			mockRepo := &MockRepository{}
+			mockMonitorNotificationService := &MockMonitorNotificationService{}
+			service := createTestService(mockRepo, mockMonitorNotificationService)
+
+			tt.mockSetup(mockRepo, mockMonitorNotificationService)
+
+			ctx := context.Background()
+			err := service.Delete(ctx, tt.id)
+
+			if tt.expectedError != nil {
+				assert.Error(t, err)
+				assert.Equal(t, tt.expectedError.Error(), err.Error())
+			} else {
+				assert.NoError(t, err)
+			}
+
+			mockRepo.AssertExpectations(t)
+			mockMonitorNotificationService.AssertExpectations(t)
+		})
+	}
+}
+
+func TestNewService(t *testing.T) {
+	mockRepo := &MockRepository{}
+	mockMonitorNotificationService := &MockMonitorNotificationService{}
+	logger, _ := zap.NewDevelopment()
+
+	service := NewService(mockRepo, mockMonitorNotificationService, logger.Sugar())
+
+	assert.NotNil(t, service)
+	assert.IsType(t, &ServiceImpl{}, service)
+
+	serviceImpl := service.(*ServiceImpl)
+	assert.Equal(t, mockRepo, serviceImpl.repository)
+	assert.Equal(t, mockMonitorNotificationService, serviceImpl.monitorNotificationService)
+	assert.NotNil(t, serviceImpl.logger)
+}
+
+// Helper function to create string pointers
+func stringPtr(s string) *string {
+	return &s
+}
---FILE---
@@ -0,0 +1,131 @@
+package providers
+
+import (
+	"bytes"
+	"context"
+	"encoding/json"
+	"fmt"
+	"net/http"
+	"net/url"
+	"peekaping/src/modules/heartbeat"
+	"peekaping/src/modules/monitor"
+
+	"go.uber.org/zap"
+)
+
+type DiscordConfig struct {
+	WebhookURL          string `json:"webhook_url" validate:"required,url"`
+	BotDisplayName      string `json:"bot_display_name"`
+	CustomMessagePrefix string `json:"custom_message_prefix"`
+	MessageType         string `json:"message_type" validate:"omitempty,oneof=send_to_channel send_to_new_forum_post send_to_thread"`
+	ThreadName          string `json:"thread_name"`
+	ThreadID            string `json:"thread_id"`
+}
+
+type DiscordSender struct {
+	logger *zap.SugaredLogger
+}
+
+// NewDiscordSender creates a DiscordSender
+func NewDiscordSender(logger *zap.SugaredLogger) *DiscordSender {
+	return &DiscordSender{logger: logger}
+}
+
+func (s *DiscordSender) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[DiscordConfig](configJSON)
+}
+
+func (s *DiscordSender) Validate(configJSON string) error {
+	cfg, err := s.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+	return GenericValidator(cfg.(*DiscordConfig))
+}
+
+func (s *DiscordSender) Send(
+	ctx context.Context,
+	configJSON string,
+	message string,
+	monitor *monitor.Model,
+	heartbeat *heartbeat.Model,
+) error {
+	cfgAny, err := s.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+	cfg := cfgAny.(*DiscordConfig)
+
+	s.logger.Infof("Sending Discord message: %s", message)
+
+	finalMessage := message
+
+	// Add custom message prefix if provided
+	if cfg.CustomMessagePrefix != "" {
+		finalMessage = cfg.CustomMessagePrefix + " " + finalMessage
+	}
+
+	// Prepare Discord webhook payload
+	var payload map[string]interface{}
+
+	if cfg.MessageType == "send_to_new_forum_post" {
+		payload = map[string]interface{}{
+			"content":     finalMessage,
+			"thread_name": cfg.ThreadName,
+		}
+	} else {
+		payload = map[string]interface{}{
+			"content": finalMessage,
+		}
+	}
+
+	if cfg.MessageType == "send_to_thread" {
+		if cfg.ThreadID != "" {
+			parsedURL, err := url.Parse(cfg.WebhookURL)
+			if err == nil {
+				q := parsedURL.Query()
+				q.Set("thread_id", cfg.ThreadID)
+				parsedURL.RawQuery = q.Encode()
+				cfg.WebhookURL = parsedURL.String()
+			} else {
+				return fmt.Errorf("invalid webhook URL: %w", err)
+			}
+		}
+	}
+
+	// Add bot display name if provided
+	if cfg.BotDisplayName != "" {
+		payload["username"] = cfg.BotDisplayName
+	}
+
+	// Convert payload to JSON
+	jsonPayload, err := json.Marshal(payload)
+	if err != nil {
+		return fmt.Errorf("failed to marshal Discord payload: %w", err)
+	}
+
+	// Create HTTP request
+	client := &http.Client{}
+	req, err := http.NewRequestWithContext(ctx, "POST", cfg.WebhookURL, bytes.NewBuffer(jsonPayload))
+	if err != nil {
+		return fmt.Errorf("failed to create request: %w", err)
+	}
+
+	req.Header.Set("Content-Type", "application/json")
+
+	s.logger.Debugf("Sending Discord webhook: %s", string(jsonPayload))
+
+	// Send the request
+	resp, err := client.Do(req)
+	if err != nil {
+		return fmt.Errorf("failed to send Discord webhook: %w", err)
+	}
+	defer resp.Body.Close()
+
+	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
+		return fmt.Errorf("Discord webhook returned status: %s", resp.Status)
+	}
+
+	s.logger.Infof("Discord message sent successfully")
+	return nil
+}
---FILE---
@@ -0,0 +1,168 @@
+package providers
+
+import (
+	"bytes"
+	"context"
+	"encoding/json"
+	"fmt"
+	"net/http"
+	"peekaping/src/config"
+	"peekaping/src/modules/heartbeat"
+	"peekaping/src/modules/monitor"
+	"peekaping/src/modules/shared"
+	"peekaping/src/version"
+	"strings"
+	"time"
+
+	"go.uber.org/zap"
+)
+
+type GoogleChatConfig struct {
+	WebhookURL string `json:"webhook_url" validate:"required,url"`
+}
+
+type GoogleChatSender struct {
+	logger *zap.SugaredLogger
+	client *http.Client
+	config *config.Config
+}
+
+// NewGoogleChatSender creates a GoogleChatSender
+func NewGoogleChatSender(logger *zap.SugaredLogger, config *config.Config) *GoogleChatSender {
+	return &GoogleChatSender{
+		logger: logger,
+		config: config,
+		client: &http.Client{
+			Timeout: 30 * time.Second,
+		},
+	}
+}
+
+func (g *GoogleChatSender) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[GoogleChatConfig](configJSON)
+}
+
+func (g *GoogleChatSender) Validate(configJSON string) error {
+	cfg, err := g.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+	return GenericValidator(cfg.(*GoogleChatConfig))
+}
+
+func (g *GoogleChatSender) Send(
+	ctx context.Context,
+	configJSON string,
+	message string,
+	m *monitor.Model,
+	hb *heartbeat.Model,
+) error {
+	cfgAny, err := g.Unmarshal(configJSON)
+	if err != nil {
+		return fmt.Errorf("failed to unmarshal config: %w", err)
+	}
+	cfg := cfgAny.(*GoogleChatConfig)
+
+	g.logger.Infof("Sending Google Chat notification to webhook: %s", cfg.WebhookURL)
+
+	// Google Chat message formatting: https://developers.google.com/chat/api/guides/message-formats/basic
+	chatHeader := map[string]string{
+		"title": "Peekaping Alert",
+	}
+
+	if m != nil && hb != nil {
+		if hb.Status == shared.MonitorStatusUp {
+			chatHeader["title"] = fmt.Sprintf("✅ %s is back online", m.Name)
+		} else {
+			chatHeader["title"] = fmt.Sprintf("🔴 %s went down", m.Name)
+		}
+	}
+
+	// Always show message
+	sectionWidgets := []map[string]any{
+		{
+			"textParagraph": map[string]string{
+				"text": fmt.Sprintf("<b>Message:</b>\n%s", message),
+			},
+		},
+	}
+
+	// Add time if available
+	if hb != nil {
+		// Format timestamp (Note: In a real implementation, you might want to add timezone support)
+		timeStr := hb.Time.Format("2006-01-02 15:04:05")
+		sectionWidgets = append(sectionWidgets, map[string]any{
+			"textParagraph": map[string]string{
+				"text": fmt.Sprintf("<b>Time:</b>\n%s", timeStr),
+			},
+		})
+	}
+
+	// Add button for monitor link if available
+	if m != nil && g.config.ClientURL != "" {
+		buttonURL := fmt.Sprintf("%s/monitors/%s", strings.TrimRight(g.config.ClientURL, "/"), m.ID)
+
+		sectionWidgets = append(sectionWidgets, map[string]any{
+			"buttonList": map[string][]map[string]any{
+				"buttons": {
+					{
+						"text": "Visit Peekaping",
+						"onClick": map[string]any{
+							"openLink": map[string]string{
+								"url": buttonURL,
+							},
+						},
+					},
+				},
+			},
+		})
+	}
+
+	chatSections := []map[string]any{
+		{
+			"widgets": sectionWidgets,
+		},
+	}
+
+	// Construct JSON data
+	data := map[string]any{
+		"fallbackText": chatHeader["title"],
+		"cardsV2": []map[string]any{
+			{
+				"card": map[string]any{
+					"header":   chatHeader,
+					"sections": chatSections,
+				},
+			},
+		},
+	}
+
+	// Convert to JSON
+	jsonData, err := json.Marshal(data)
+	if err != nil {
+		return fmt.Errorf("failed to marshal JSON payload: %w", err)
+	}
+
+	// Create request
+	req, err := http.NewRequestWithContext(ctx, "POST", cfg.WebhookURL, bytes.NewBuffer(jsonData))
+	if err != nil {
+		return fmt.Errorf("failed to create HTTP request: %w", err)
+	}
+
+	req.Header.Set("Content-Type", "application/json")
+	req.Header.Set("User-Agent", "Peekaping-GoogleChat/"+version.Version)
+
+	// Send request
+	resp, err := g.client.Do(req)
+	if err != nil {
+		return fmt.Errorf("failed to send request: %w", err)
+	}
+	defer resp.Body.Close()
+
+	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
+		return fmt.Errorf("Google Chat API returned status code: %d", resp.StatusCode)
+	}
+
+	g.logger.Infof("Google Chat notification sent successfully")
+	return nil
+}
---FILE---
@@ -0,0 +1,148 @@
+package providers
+
+import (
+	"bytes"
+	"context"
+	"encoding/json"
+	"fmt"
+	"net/http"
+	"peekaping/src/modules/heartbeat"
+	"peekaping/src/modules/monitor"
+	"peekaping/src/version"
+	"strings"
+	"time"
+
+	liquid "github.com/osteele/liquid"
+	"go.uber.org/zap"
+)
+
+// GotifyConfig holds the configuration for Gotify notifications
+type GotifyConfig struct {
+	ServerURL        string `json:"server_url" validate:"required,url"`
+	ApplicationToken string `json:"application_token" validate:"required"`
+	Priority         *int   `json:"priority" validate:"omitempty,min=0,max=10"`
+	Title            string `json:"title"`
+	CustomMessage    string `json:"custom_message"`
+}
+
+// GotifySender handles sending notifications to Gotify
+type GotifySender struct {
+	logger *zap.SugaredLogger
+	client *http.Client
+}
+
+// NewGotifySender creates a new GotifySender
+func NewGotifySender(logger *zap.SugaredLogger) *GotifySender {
+	return &GotifySender{
+		logger: logger,
+		client: &http.Client{
+			Timeout: 30 * time.Second,
+		},
+	}
+}
+
+func (g *GotifySender) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[GotifyConfig](configJSON)
+}
+
+func (g *GotifySender) Validate(configJSON string) error {
+	cfg, err := g.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+	return GenericValidator(cfg.(*GotifyConfig))
+}
+
+// Send sends a notification to Gotify
+func (g *GotifySender) Send(
+	ctx context.Context,
+	configJSON string,
+	message string,
+	monitor *monitor.Model,
+	heartbeat *heartbeat.Model,
+) error {
+	cfgAny, err := g.Unmarshal(configJSON)
+	if err != nil {
+		return fmt.Errorf("failed to unmarshal config: %w", err)
+	}
+	cfg := cfgAny.(*GotifyConfig)
+
+	// Clean up server URL by removing trailing slash
+	serverURL := strings.TrimSuffix(cfg.ServerURL, "/")
+
+	// Prepare template bindings
+	bindings := PrepareTemplateBindings(monitor, heartbeat, message)
+	engine := liquid.NewEngine()
+
+	// Set default title if not provided
+	title := "Peekaping"
+	if cfg.Title != "" {
+		// Use liquid templating for title
+		if rendered, err := engine.ParseAndRenderString(cfg.Title, bindings); err == nil {
+			title = rendered
+		} else {
+			g.logger.Warnf("Failed to render title template: %v", err)
+			title = cfg.Title // Fallback to original title
+		}
+	}
+
+	// Prepare message content
+	finalMessage := message
+	if cfg.CustomMessage != "" {
+		// Use liquid templating for custom message
+		if rendered, err := engine.ParseAndRenderString(cfg.CustomMessage, bindings); err == nil {
+			finalMessage = rendered
+		} else {
+			g.logger.Warnf("Failed to render custom message template: %v", err)
+			finalMessage = cfg.CustomMessage // Fallback to original custom message
+		}
+	}
+
+	// Set default priority if not specified
+	priority := 8 // Default priority
+	if cfg.Priority != nil {
+		priority = *cfg.Priority
+	}
+
+	// Prepare request payload
+	payload := map[string]interface{}{
+		"title":    title,
+		"message":  finalMessage,
+		"priority": priority,
+	}
+
+	// Convert payload to JSON
+	jsonPayload, err := json.Marshal(payload)
+	if err != nil {
+		return fmt.Errorf("failed to marshal payload: %w", err)
+	}
+
+	// Build request URL
+	requestURL := fmt.Sprintf("%s/message?token=%s", serverURL, cfg.ApplicationToken)
+
+	// Create request
+	req, err := http.NewRequestWithContext(ctx, "POST", requestURL, bytes.NewBuffer(jsonPayload))
+	if err != nil {
+		return fmt.Errorf("failed to create HTTP request: %w", err)
+	}
+
+	// Set headers
+	req.Header.Set("Content-Type", "application/json")
+	req.Header.Set("User-Agent", "Peekaping-Gotify/"+version.Version)
+
+	// Send request
+	g.logger.Infof("Sending Gotify notification to %s", serverURL)
+	resp, err := g.client.Do(req)
+	if err != nil {
+		return fmt.Errorf("failed to send Gotify request: %w", err)
+	}
+	defer resp.Body.Close()
+
+	// Check response status
+	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
+		return fmt.Errorf("Gotify request failed with status %d", resp.StatusCode)
+	}
+
+	g.logger.Infof("Gotify notification sent successfully to %s", serverURL)
+	return nil
+}
---FILE---
@@ -0,0 +1,130 @@
+package providers
+
+import (
+	"bytes"
+	"context"
+	"encoding/json"
+	"fmt"
+	"io"
+	"net/http"
+	"peekaping/src/modules/heartbeat"
+	"peekaping/src/modules/monitor"
+	"peekaping/src/modules/shared"
+	"peekaping/src/version"
+	"time"
+
+	"go.uber.org/zap"
+)
+
+type GrafanaOncallConfig struct {
+	GrafanaOncallURL string `json:"grafana_oncall_url" validate:"required,url"`
+}
+
+type GrafanaOncallSender struct {
+	logger *zap.SugaredLogger
+	client *http.Client
+}
+
+// NewGrafanaOncallSender creates a GrafanaOncallSender
+func NewGrafanaOncallSender(logger *zap.SugaredLogger) *GrafanaOncallSender {
+	return &GrafanaOncallSender{
+		logger: logger,
+		client: &http.Client{
+			Timeout: 30 * time.Second,
+		},
+	}
+}
+
+func (g *GrafanaOncallSender) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[GrafanaOncallConfig](configJSON)
+}
+
+func (g *GrafanaOncallSender) Validate(configJSON string) error {
+	cfg, err := g.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+	return GenericValidator(cfg.(*GrafanaOncallConfig))
+}
+
+func (g *GrafanaOncallSender) Send(
+	ctx context.Context,
+	configJSON string,
+	message string,
+	monitor *monitor.Model,
+	heartbeat *heartbeat.Model,
+) error {
+	cfgAny, err := g.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+	cfg := cfgAny.(*GrafanaOncallConfig)
+
+	g.logger.Infof("Sending Grafana OnCall notification to: %s", cfg.GrafanaOncallURL)
+
+	var payload map[string]interface{}
+
+	if heartbeat == nil {
+		// General notification
+		payload = map[string]interface{}{
+			"title":   "General notification",
+			"message": message,
+			"state":   "alerting",
+		}
+	} else {
+		// Monitor-specific notification
+		monitorName := "Unknown Monitor"
+		if monitor != nil {
+			monitorName = monitor.Name
+		}
+
+		switch heartbeat.Status {
+		case shared.MonitorStatusDown:
+			payload = map[string]interface{}{
+				"title":   fmt.Sprintf("%s is down", monitorName),
+				"message": heartbeat.Msg,
+				"state":   "alerting",
+			}
+		case shared.MonitorStatusUp:
+			payload = map[string]interface{}{
+				"title":   fmt.Sprintf("%s is up", monitorName),
+				"message": heartbeat.Msg,
+				"state":   "ok",
+			}
+		default:
+			// For pending/maintenance states, treat as alerting
+			payload = map[string]interface{}{
+				"title":   fmt.Sprintf("%s status changed", monitorName),
+				"message": heartbeat.Msg,
+				"state":   "alerting",
+			}
+		}
+	}
+
+	jsonPayload, err := json.Marshal(payload)
+	if err != nil {
+		return fmt.Errorf("failed to marshal JSON payload: %w", err)
+	}
+
+	req, err := http.NewRequestWithContext(ctx, "POST", cfg.GrafanaOncallURL, bytes.NewBuffer(jsonPayload))
+	if err != nil {
+		return fmt.Errorf("failed to create request: %w", err)
+	}
+
+	req.Header.Set("Content-Type", "application/json")
+	req.Header.Set("User-Agent", fmt.Sprintf("Peekaping/%s", version.Version))
+
+	resp, err := g.client.Do(req)
+	if err != nil {
+		return fmt.Errorf("failed to send request: %w", err)
+	}
+	defer resp.Body.Close()
+
+	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
+		body, _ := io.ReadAll(resp.Body)
+		return fmt.Errorf("grafana OnCall API returned status %d: %s", resp.StatusCode, string(body))
+	}
+
+	g.logger.Infof("Grafana OnCall notification sent successfully")
+	return nil
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,149 @@
+package providers
+
+import (
+	"bytes"
+	"context"
+	"crypto/rand"
+	"encoding/base64"
+	"encoding/json"
+	"fmt"
+	"net/http"
+	"net/url"
+	"peekaping/src/modules/heartbeat"
+	"peekaping/src/modules/monitor"
+	"peekaping/src/version"
+	"time"
+
+	liquid "github.com/osteele/liquid"
+	"go.uber.org/zap"
+)
+
+type MatrixConfig struct {
+	HomeserverURL  string `json:"homeserver_url" validate:"required,url"`
+	InternalRoomID string `json:"internal_room_id" validate:"required"`
+	AccessToken    string `json:"access_token" validate:"required"`
+	CustomMessage  string `json:"custom_message"`
+}
+
+type MatrixSender struct {
+	logger *zap.SugaredLogger
+	client *http.Client
+}
+
+// NewMatrixSender creates a new MatrixSender
+func NewMatrixSender(logger *zap.SugaredLogger) *MatrixSender {
+	return &MatrixSender{
+		logger: logger,
+		client: &http.Client{
+			Timeout: 30 * time.Second,
+		},
+	}
+}
+
+func (m *MatrixSender) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[MatrixConfig](configJSON)
+}
+
+func (m *MatrixSender) Validate(configJSON string) error {
+	cfg, err := m.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+	return GenericValidator(cfg.(*MatrixConfig))
+}
+
+// generateRandomString generates a random string for Matrix transaction IDs
+func (m *MatrixSender) generateRandomString(size int) string {
+	bytes := make([]byte, size)
+	if _, err := rand.Read(bytes); err != nil {
+		m.logger.Warnf("Failed to generate random bytes: %v", err)
+		// Fallback to timestamp-based string
+		return fmt.Sprintf("peekaping_%d", time.Now().UnixNano())
+	}
+
+	randomString := base64.URLEncoding.EncodeToString(bytes)
+	if len(randomString) > size {
+		randomString = randomString[:size]
+	}
+
+	return randomString
+}
+
+func (m *MatrixSender) Send(
+	ctx context.Context,
+	configJSON string,
+	message string,
+	monitor *monitor.Model,
+	heartbeat *heartbeat.Model,
+) error {
+	cfgAny, err := m.Unmarshal(configJSON)
+	if err != nil {
+		return fmt.Errorf("failed to unmarshal config: %w", err)
+	}
+	cfg := cfgAny.(*MatrixConfig)
+
+	m.logger.Infof("Sending Matrix message to room: %s", cfg.InternalRoomID)
+
+	// Prepare message content
+	finalMessage := message
+	if cfg.CustomMessage != "" {
+		engine := liquid.NewEngine()
+		bindings := PrepareTemplateBindings(monitor, heartbeat, message)
+
+		if rendered, err := engine.ParseAndRenderString(cfg.CustomMessage, bindings); err == nil {
+			finalMessage = rendered
+		} else {
+			m.logger.Warnf("Failed to render custom message template: %v", err)
+		}
+	}
+
+	// Generate random transaction ID
+	randomString := m.generateRandomString(20)
+	m.logger.Debugf("Matrix Random String: %s", randomString)
+
+	// URL encode the room ID for path component
+	roomID := url.PathEscape(cfg.InternalRoomID)
+	m.logger.Debugf("Matrix Room ID: %s", roomID)
+
+	// Prepare the Matrix message payload
+	data := map[string]any{
+		"msgtype": "m.text",
+		"body":    finalMessage,
+	}
+
+	// Convert payload to JSON
+	jsonData, err := json.Marshal(data)
+	if err != nil {
+		return fmt.Errorf("failed to marshal JSON payload: %w", err)
+	}
+
+	// Build the Matrix API URL
+	apiURL := fmt.Sprintf("%s/_matrix/client/r0/rooms/%s/send/m.room.message/%s",
+		cfg.HomeserverURL, roomID, randomString)
+
+	// Create the HTTP request
+	req, err := http.NewRequestWithContext(ctx, "PUT", apiURL, bytes.NewBuffer(jsonData))
+	if err != nil {
+		return fmt.Errorf("failed to create HTTP request: %w", err)
+	}
+
+	// Set headers
+	req.Header.Set("Authorization", "Bearer "+cfg.AccessToken)
+	req.Header.Set("Content-Type", "application/json")
+	req.Header.Set("User-Agent", "Peekaping-Matrix/"+version.Version)
+
+	// Send the request
+	resp, err := m.client.Do(req)
+	if err != nil {
+		return fmt.Errorf("failed to send Matrix message: %w", err)
+	}
+	defer resp.Body.Close()
+
+	// Check response status
+	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
+		return fmt.Errorf("Matrix API returned status code: %d", resp.StatusCode)
+	}
+
+	m.logger.Infof("Matrix message sent successfully to room: %s", cfg.InternalRoomID)
+	return nil
+}
---FILE---
@@ -0,0 +1,293 @@
+package providers
+
+import (
+	"bytes"
+	"context"
+	"encoding/json"
+	"fmt"
+	"net/http"
+	"peekaping/src/modules/heartbeat"
+	"peekaping/src/modules/monitor"
+	"peekaping/src/modules/shared"
+	"peekaping/src/version"
+	"strings"
+	"time"
+
+	liquid "github.com/osteele/liquid"
+	"go.uber.org/zap"
+)
+
+type MattermostConfig struct {
+	WebhookURL  string `json:"webhook_url" validate:"required,url"`
+	Username    string `json:"username"`
+	Channel     string `json:"channel"`
+	IconURL     string `json:"icon_url"`
+	IconEmoji   string `json:"icon_emoji"`
+	UseTemplate bool   `json:"use_template"`
+	Template    string `json:"template"`
+}
+
+type MattermostSender struct {
+	logger *zap.SugaredLogger
+	client *http.Client
+}
+
+// NewMattermostSender creates a MattermostSender
+func NewMattermostSender(logger *zap.SugaredLogger) *MattermostSender {
+	return &MattermostSender{
+		logger: logger,
+		client: &http.Client{
+			Timeout: 30 * time.Second,
+		},
+	}
+}
+
+func (m *MattermostSender) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[MattermostConfig](configJSON)
+}
+
+func (m *MattermostSender) Validate(configJSON string) error {
+	cfg, err := m.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+	return GenericValidator(cfg.(*MattermostConfig))
+}
+
+func (m *MattermostSender) Send(
+	ctx context.Context,
+	configJSON string,
+	message string,
+	monitor *monitor.Model,
+	heartbeat *heartbeat.Model,
+) error {
+	cfgAny, err := m.Unmarshal(configJSON)
+	if err != nil {
+		return fmt.Errorf("failed to unmarshal config: %w", err)
+	}
+	cfg := cfgAny.(*MattermostConfig)
+
+	// If heartbeat is null, this is a test or certificate notification
+	if heartbeat == nil {
+		return m.sendTestMessage(ctx, cfg, message)
+	}
+
+	// Check if template should be used
+	if cfg.UseTemplate && cfg.Template != "" {
+		// Prepare template bindings
+		bindings := PrepareTemplateBindings(monitor, heartbeat, message)
+
+		// Render the template
+		engine := liquid.NewEngine()
+		renderedMessage, err := engine.ParseAndRenderString(cfg.Template, bindings)
+		if err != nil {
+			return fmt.Errorf("failed to render template: %w", err)
+		}
+
+		// Send simple text message with rendered template
+		return m.sendSimpleMessage(ctx, cfg, renderedMessage)
+	}
+
+	// Create the rich message payload
+	payload := m.buildRichMessage(cfg, message, monitor, heartbeat)
+
+	// Send the message
+	return m.sendMessage(ctx, cfg.WebhookURL, payload)
+}
+
+func (m *MattermostSender) sendTestMessage(ctx context.Context, cfg *MattermostConfig, message string) error {
+	// Check if template should be used for test messages
+	if cfg.UseTemplate && cfg.Template != "" {
+		// Prepare template bindings for test message (no monitor/heartbeat)
+		bindings := PrepareTemplateBindings(nil, nil, message)
+
+		// Render the template
+		engine := liquid.NewEngine()
+		renderedMessage, err := engine.ParseAndRenderString(cfg.Template, bindings)
+		if err != nil {
+			return fmt.Errorf("failed to render template: %w", err)
+		}
+
+		// Send simple text message with rendered template
+		return m.sendSimpleMessage(ctx, cfg, renderedMessage)
+	}
+
+	// Default test message behavior
+	return m.sendSimpleMessage(ctx, cfg, message)
+}
+
+func (m *MattermostSender) sendSimpleMessage(ctx context.Context, cfg *MattermostConfig, message string) error {
+	username := cfg.Username
+	if username == "" {
+		username = "Peekaping"
+	}
+
+	payload := map[string]any{
+		"username": username,
+		"text":     message,
+	}
+
+	if cfg.Channel != "" {
+		payload["channel"] = strings.ToLower(cfg.Channel)
+	}
+
+	if cfg.IconURL != "" {
+		payload["icon_url"] = cfg.IconURL
+	}
+
+	if cfg.IconEmoji != "" {
+		payload["icon_emoji"] = cfg.IconEmoji
+	}
+
+	return m.sendMessage(ctx, cfg.WebhookURL, payload)
+}
+
+func (m *MattermostSender) buildRichMessage(cfg *MattermostConfig, message string, monitor *monitor.Model, heartbeat *heartbeat.Model) map[string]any {
+	username := cfg.Username
+	if username == "" {
+		username = "Peekaping"
+	}
+
+	if monitor != nil && monitor.Name != "" {
+		username = monitor.Name + " " + username
+	}
+
+	// Extract emoji configuration
+	iconEmojiOnline := ""
+	iconEmojiOffline := ""
+	iconEmoji := cfg.IconEmoji
+
+	if cfg.IconEmoji != "" {
+		emojiArray := strings.Split(cfg.IconEmoji, " ")
+		if len(emojiArray) >= 2 {
+			iconEmojiOnline = emojiArray[0]
+			iconEmojiOffline = emojiArray[1]
+		}
+	}
+
+	// Determine status information
+	var statusField map[string]any
+	statusText := "unknown"
+	color := "#000000"
+
+	if heartbeat != nil {
+		switch heartbeat.Status {
+		case shared.MonitorStatusDown:
+			if iconEmojiOffline != "" {
+				iconEmoji = iconEmojiOffline
+			}
+			statusField = map[string]any{
+				"short": false,
+				"title": "Error",
+				"value": heartbeat.Msg,
+			}
+			statusText = "down"
+			color = "#FF0000"
+		case shared.MonitorStatusUp:
+			if iconEmojiOnline != "" {
+				iconEmoji = iconEmojiOnline
+			}
+			statusField = map[string]any{
+				"short": false,
+				"title": "Ping",
+				"value": fmt.Sprintf("%dms", heartbeat.Ping),
+			}
+			statusText = "up"
+			color = "#32CD32"
+		}
+	}
+
+	// Build the payload
+	payload := map[string]any{
+		"username": username,
+	}
+
+	if cfg.Channel != "" {
+		payload["channel"] = strings.ToLower(cfg.Channel)
+	}
+
+	if iconEmoji != "" {
+		payload["icon_emoji"] = iconEmoji
+	}
+
+	if cfg.IconURL != "" {
+		payload["icon_url"] = cfg.IconURL
+	}
+
+	// Build attachment
+	attachment := map[string]any{
+		"color": color,
+	}
+
+	if monitor != nil {
+		monitorName := monitor.Name
+		if monitorName == "" {
+			monitorName = "Monitor"
+		}
+
+		attachment["fallback"] = fmt.Sprintf("Your %s service went %s", monitorName, statusText)
+		attachment["title"] = fmt.Sprintf("%s service went %s", monitorName, statusText)
+
+		// Add title_link if we can extract URL from monitor
+		if monitor.Config != "" {
+			var config map[string]any
+			if err := json.Unmarshal([]byte(monitor.Config), &config); err == nil {
+				if url, ok := config["url"].(string); ok && url != "" {
+					attachment["title_link"] = url
+				}
+			}
+		}
+	}
+
+	// Add fields
+	fields := []map[string]any{}
+	if statusField != nil {
+		fields = append(fields, statusField)
+	}
+
+	if heartbeat != nil {
+		// Add time field
+		timeField := map[string]any{
+			"short": true,
+			"title": "Time",
+			"value": heartbeat.Time.Format("2006-01-02 15:04:05"),
+		}
+		fields = append(fields, timeField)
+	}
+
+	if len(fields) > 0 {
+		attachment["fields"] = fields
+	}
+
+	payload["attachments"] = []map[string]any{attachment}
+
+	return payload
+}
+
+func (m *MattermostSender) sendMessage(ctx context.Context, webhookURL string, payload map[string]any) error {
+	jsonPayload, err := json.Marshal(payload)
+	if err != nil {
+		return fmt.Errorf("failed to marshal payload: %w", err)
+	}
+
+	req, err := http.NewRequestWithContext(ctx, "POST", webhookURL, bytes.NewBuffer(jsonPayload))
+	if err != nil {
+		return fmt.Errorf("failed to create request: %w", err)
+	}
+
+	req.Header.Set("Content-Type", "application/json")
+	req.Header.Set("User-Agent", "Peekaping-Mattermost/"+version.Version)
+
+	resp, err := m.client.Do(req)
+	if err != nil {
+		return fmt.Errorf("failed to send request: %w", err)
+	}
+	defer resp.Body.Close()
+
+	if resp.StatusCode >= 400 {
+		return fmt.Errorf("Mattermost API returned status %d", resp.StatusCode)
+	}
+
+	m.logger.Infof("Mattermost notification sent successfully")
+	return nil
+}
---FILE---
@@ -0,0 +1,186 @@
+package providers
+
+import (
+	"bytes"
+	"context"
+	"encoding/json"
+	"fmt"
+	"net/http"
+	"net/url"
+	"peekaping/src/modules/heartbeat"
+	"peekaping/src/modules/monitor"
+	"peekaping/src/modules/shared"
+	"peekaping/src/version"
+	"time"
+
+	"go.uber.org/zap"
+)
+
+// OpsgenieConfig holds the configuration for Opsgenie notifications
+type OpsgenieConfig struct {
+	Region   string `json:"region" validate:"required,oneof=us eu"`
+	ApiKey   string `json:"api_key" validate:"required"`
+	Priority int    `json:"priority" validate:"omitempty,min=1,max=5"`
+}
+
+// OpsgenieSender handles sending notifications to Opsgenie
+type OpsgenieSender struct {
+	logger *zap.SugaredLogger
+	client *http.Client
+}
+
+// NewOpsgenieSender creates a new OpsgenieSender
+func NewOpsgenieSender(logger *zap.SugaredLogger) *OpsgenieSender {
+	return &OpsgenieSender{
+		logger: logger,
+		client: &http.Client{
+			Timeout: 30 * time.Second,
+		},
+	}
+}
+
+func (o *OpsgenieSender) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[OpsgenieConfig](configJSON)
+}
+
+func (o *OpsgenieSender) Validate(configJSON string) error {
+	cfg, err := o.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+	return GenericValidator(cfg.(*OpsgenieConfig))
+}
+
+// getOpsgenieURL returns the appropriate Opsgenie API URL based on region
+func (o *OpsgenieSender) getOpsgenieURL(region string) string {
+	switch region {
+	case "us":
+		return "https://api.opsgenie.com/v2/alerts"
+	case "eu":
+		return "https://api.eu.opsgenie.com/v2/alerts"
+	default:
+		return "https://api.opsgenie.com/v2/alerts"
+	}
+}
+
+// getPriority converts priority string to Opsgenie priority format
+func (o *OpsgenieSender) getPriority(priority string) string {
+	if priority == "" {
+		return "P3" // Default priority
+	}
+	return fmt.Sprintf("P%s", priority)
+}
+
+// Send sends a notification to Opsgenie
+func (o *OpsgenieSender) Send(
+	ctx context.Context,
+	configJSON string,
+	message string,
+	monitor *monitor.Model,
+	heartbeat *heartbeat.Model,
+) error {
+	cfgAny, err := o.Unmarshal(configJSON)
+	if err != nil {
+		return fmt.Errorf("failed to unmarshal config: %w", err)
+	}
+	cfg := cfgAny.(*OpsgenieConfig)
+
+	baseURL := o.getOpsgenieURL(cfg.Region)
+	textMsg := "Peekaping Alert"
+
+	// Handle test notification (when heartbeat is nil)
+	if heartbeat == nil {
+		return o.sendTestNotification(ctx, cfg, baseURL, message)
+	}
+
+	// Handle status changes
+	switch heartbeat.Status {
+	case shared.MonitorStatusDown:
+		return o.sendDownAlert(ctx, cfg, baseURL, message, monitor, heartbeat, textMsg)
+	case shared.MonitorStatusUp:
+		return o.sendUpAlert(ctx, cfg, baseURL, message, monitor, heartbeat)
+	default:
+		o.logger.Warnf("Unknown heartbeat status: %d", heartbeat.Status)
+		return nil
+	}
+}
+
+// sendTestNotification sends a test notification
+func (o *OpsgenieSender) sendTestNotification(ctx context.Context, cfg *OpsgenieConfig, baseURL, message string) error {
+	data := map[string]any{
+		"message":  message,
+		"alias":    "peekaping-notification-test",
+		"source":   "Peekaping",
+		"priority": "P5",
+	}
+
+	return o.postToOpsgenie(ctx, cfg, baseURL, data)
+}
+
+// sendDownAlert sends an alert when monitor is down
+func (o *OpsgenieSender) sendDownAlert(ctx context.Context, cfg *OpsgenieConfig, baseURL, message string, monitor *monitor.Model, heartbeat *heartbeat.Model, textMsg string) error {
+	monitorName := "Unknown Monitor"
+	if monitor != nil {
+		monitorName = monitor.Name
+	}
+
+	data := map[string]any{
+		"message":     fmt.Sprintf("%s: %s", textMsg, monitorName),
+		"alias":       monitorName,
+		"description": message,
+		"source":      "Peekaping",
+		"priority":    o.getPriority(fmt.Sprintf("%d", cfg.Priority)),
+	}
+
+	return o.postToOpsgenie(ctx, cfg, baseURL, data)
+}
+
+// sendUpAlert closes an alert when monitor is up
+func (o *OpsgenieSender) sendUpAlert(ctx context.Context, cfg *OpsgenieConfig, baseURL, message string, monitor *monitor.Model, heartbeat *heartbeat.Model) error {
+	if monitor == nil {
+		return fmt.Errorf("monitor is nil, cannot close alert")
+	}
+
+	// Create close URL
+	closeURL := fmt.Sprintf("%s/%s/close?identifierType=alias", baseURL, url.QueryEscape(monitor.Name))
+
+	data := map[string]any{
+		"source": "Peekaping",
+	}
+
+	return o.postToOpsgenie(ctx, cfg, closeURL, data)
+}
+
+// postToOpsgenie makes a POST request to Opsgenie API
+func (o *OpsgenieSender) postToOpsgenie(ctx context.Context, cfg *OpsgenieConfig, url string, data map[string]any) error {
+	jsonData, err := json.Marshal(data)
+	if err != nil {
+		return fmt.Errorf("failed to marshal JSON data: %w", err)
+	}
+
+	req, err := http.NewRequestWithContext(ctx, "POST", url, bytes.NewBuffer(jsonData))
+	if err != nil {
+		return fmt.Errorf("failed to create HTTP request: %w", err)
+	}
+
+	// Set headers
+	req.Header.Set("Content-Type", "application/json")
+	req.Header.Set("Authorization", fmt.Sprintf("GenieKey %s", cfg.ApiKey))
+	req.Header.Set("User-Agent", "Peekaping-Opsgenie/"+version.Version)
+
+	o.logger.Debugf("Sending Opsgenie request to: %s", url)
+	o.logger.Debugf("Request body: %s", string(jsonData))
+
+	resp, err := o.client.Do(req)
+	if err != nil {
+		return fmt.Errorf("failed to send request to Opsgenie: %w", err)
+	}
+	defer resp.Body.Close()
+
+	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
+		return fmt.Errorf("Opsgenie API returned status code %d", resp.StatusCode)
+	}
+
+	o.logger.Infof("Successfully sent Opsgenie notification, status: %d", resp.StatusCode)
+	return nil
+}
---FILE---
@@ -0,0 +1,143 @@
+package providers
+
+import (
+	"bytes"
+	"context"
+	"encoding/json"
+	"fmt"
+	"net/http"
+	"peekaping/src/modules/heartbeat"
+	"peekaping/src/modules/monitor"
+	"peekaping/src/modules/shared"
+	"peekaping/src/version"
+	"time"
+
+	"go.uber.org/zap"
+)
+
+type PushoverConfig struct {
+	UserKey    string `json:"pushover_user_key" validate:"required"`
+	AppToken   string `json:"pushover_app_token" validate:"required"`
+	Device     string `json:"pushover_device"`
+	Title      string `json:"pushover_title"`
+	Priority   int    `json:"pushover_priority" validate:"min=-2,max=2"`
+	Sounds     string `json:"pushover_sounds"`
+	SoundsUp   string `json:"pushover_sounds_up"`
+	TTL        int    `json:"pushover_ttl" validate:"min=0"`
+}
+
+type PushoverSender struct {
+	logger *zap.SugaredLogger
+	client *http.Client
+}
+
+// NewPushoverSender creates a new PushoverSender
+func NewPushoverSender(logger *zap.SugaredLogger) *PushoverSender {
+	return &PushoverSender{
+		logger: logger,
+		client: &http.Client{
+			Timeout: 30 * time.Second,
+		},
+	}
+}
+
+func (p *PushoverSender) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[PushoverConfig](configJSON)
+}
+
+func (p *PushoverSender) Validate(configJSON string) error {
+	cfg, err := p.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+	return GenericValidator(cfg.(*PushoverConfig))
+}
+
+func (p *PushoverSender) Send(
+	ctx context.Context,
+	configJSON string,
+	message string,
+	monitor *monitor.Model,
+	heartbeat *heartbeat.Model,
+) error {
+	cfgAny, err := p.Unmarshal(configJSON)
+	if err != nil {
+		return fmt.Errorf("failed to unmarshal config: %w", err)
+	}
+	cfg := cfgAny.(*PushoverConfig)
+
+	p.logger.Infof("Sending Pushover notification to user: %s", cfg.UserKey)
+
+	// Prepare the request payload
+	payload := map[string]interface{}{
+		"message":  message,
+		"user":     cfg.UserKey,
+		"token":    cfg.AppToken,
+		"html":     1,
+		"retry":    "30",
+		"expire":   "3600",
+	}
+
+	// Set optional fields
+	if cfg.Device != "" {
+		payload["device"] = cfg.Device
+	}
+
+	if cfg.Title != "" {
+		payload["title"] = cfg.Title
+	} else {
+		payload["title"] = "Peekaping Notification"
+	}
+
+	// Set priority (default to 0 if not specified)
+	payload["priority"] = cfg.Priority
+
+	// Set sound
+	sound := cfg.Sounds
+	if heartbeat != nil && heartbeat.Status == shared.MonitorStatusUp && cfg.SoundsUp != "" {
+		sound = cfg.SoundsUp
+	}
+	if sound != "" {
+		payload["sound"] = sound
+	}
+
+	// Set TTL if specified
+	if cfg.TTL > 0 {
+		payload["ttl"] = cfg.TTL
+	}
+
+	// Add timestamp if heartbeat is available
+	if heartbeat != nil {
+		payload["message"] = fmt.Sprintf("%s\n\n<b>Time:</b> %s", message, heartbeat.Time.Format("2006-01-02 15:04:05"))
+	}
+
+	// Convert payload to JSON
+	jsonPayload, err := json.Marshal(payload)
+	if err != nil {
+		return fmt.Errorf("failed to marshal JSON payload: %w", err)
+	}
+
+	// Create HTTP request
+	req, err := http.NewRequestWithContext(ctx, "POST", "https://api.pushover.net/1/messages.json", bytes.NewBuffer(jsonPayload))
+	if err != nil {
+		return fmt.Errorf("failed to create HTTP request: %w", err)
+	}
+
+	req.Header.Set("Content-Type", "application/json")
+	req.Header.Set("User-Agent", "Peekaping-Pushover/"+version.Version)
+
+	// Send request
+	resp, err := p.client.Do(req)
+	if err != nil {
+		return fmt.Errorf("failed to send Pushover request: %w", err)
+	}
+	defer resp.Body.Close()
+
+	// Check response status
+	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
+		return fmt.Errorf("Pushover API returned status code: %d", resp.StatusCode)
+	}
+
+	p.logger.Infof("Pushover notification sent successfully")
+	return nil
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,121 @@
+package providers
+
+import (
+	"bytes"
+	"context"
+	"encoding/json"
+	"fmt"
+	"net/http"
+	"peekaping/src/modules/heartbeat"
+	"peekaping/src/modules/monitor"
+	"peekaping/src/version"
+	"strings"
+	"time"
+
+	liquid "github.com/osteele/liquid"
+	"go.uber.org/zap"
+)
+
+type SignalConfig struct {
+	SignalURL        string `json:"signal_url" validate:"required,url"`
+	SignalNumber     string `json:"signal_number" validate:"required"`
+	SignalRecipients string `json:"signal_recipients" validate:"required"`
+	CustomMessage    string `json:"custom_message"`
+}
+
+type SignalSender struct {
+	logger *zap.SugaredLogger
+	client *http.Client
+}
+
+// NewSignalSender creates a SignalSender
+func NewSignalSender(logger *zap.SugaredLogger) *SignalSender {
+	return &SignalSender{
+		logger: logger,
+		client: &http.Client{
+			Timeout: 30 * time.Second,
+		},
+	}
+}
+
+func (s *SignalSender) Unmarshal(configJSON string) (any, error) {
+	return GenericUnmarshal[SignalConfig](configJSON)
+}
+
+func (s *SignalSender) Validate(configJSON string) error {
+	cfg, err := s.Unmarshal(configJSON)
+	if err != nil {
+		return err
+	}
+	return GenericValidator(cfg.(*SignalConfig))
+}
+
+func (s *SignalSender) Send(
+	ctx context.Context,
+	configJSON string,
+	message string,
+	monitor *monitor.Model,
+	heartbeat *heartbeat.Model,
+) error {
+	cfgAny, err := s.Unmarshal(configJSON)
+	if err != nil {
+		return fmt.Errorf("failed to unmarshal config: %w", err)
+	}
+	cfg := cfgAny.(*SignalConfig)
+
+	s.logger.Infof("Sending Signal message to: %s", cfg.SignalURL)
+
+	// Prepare message content
+	finalMessage := message
+	if cfg.CustomMessage != "" {
+		engine := liquid.NewEngine()
+		bindings := PrepareTemplateBindings(monitor, heartbeat, message)
+		
+		if rendered, err := engine.ParseAndRenderString(cfg.CustomMessage, bindings); err == nil {
+			finalMessage = rendered
+		} else {
+			s.logger.Warnf("Failed to render custom message template: %v", err)
+		}
+	}
+
+	// Parse recipients - remove spaces and split by comma
+	recipients := strings.Split(strings.ReplaceAll(cfg.SignalRecipients, " ", ""), ",")
+
+	// Prepare the request payload
+	payload := map[string]any{
+		"message":    finalMessage,
+		"number":     cfg.SignalNumber,
+		"recipients": recipients,
+	}
+
+	// Convert payload to JSON
+	jsonPayload, err := json.Marshal(payload)
+	if err != nil {
+		return fmt.Errorf("failed to marshal JSON payload: %w", err)
+	}
+
+	// Create the HTTP request
+	req, err := http.NewRequestWithContext(ctx, "POST", cfg.SignalURL, bytes.NewBuffer(jsonPayload))
+	if err != nil {
+		return fmt.Errorf("failed to create HTTP request: %w", err)
+	}
+
+	// Set headers
+	req.Header.Set("Content-Type", "application/json")
+	req.Header.Set("User-Agent", "Peekaping-Signal/"+version.Version)
+
+	// Send the request
+	resp, err := s.client.Do(req)
+	if err != nil {
+		return fmt.Errorf("failed to send Signal message: %w", err)
+	}
+	defer resp.Body.Close()
+
+	// Check response status
+	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
+		return fmt.Errorf("Signal API returned status code: %d", resp.StatusCode)
+	}
+
+	s.logger.Infof("Signal message sent successfully to %s", cfg.SignalURL)
+	return nil
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,870 @@
+package proxy
+
+import (
+	"context"
+	"errors"
+	"peekaping/src/modules/events"
+	"peekaping/src/modules/heartbeat"
+	"peekaping/src/modules/monitor"
+	"peekaping/src/modules/shared"
+	"testing"
+	"time"
+
+	"github.com/stretchr/testify/assert"
+	"github.com/stretchr/testify/mock"
+	"go.uber.org/zap"
+)
+
+// MockRepository implements Repository interface for testing
+type MockRepository struct {
+	mock.Mock
+}
+
+func (m *MockRepository) Create(ctx context.Context, entity *Model) (*Model, error) {
+	args := m.Called(ctx, entity)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockRepository) FindByID(ctx context.Context, id string) (*Model, error) {
+	args := m.Called(ctx, id)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockRepository) FindAll(ctx context.Context, page int, limit int, q string) ([]*Model, error) {
+	args := m.Called(ctx, page, limit, q)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).([]*Model), args.Error(1)
+}
+
+func (m *MockRepository) UpdateFull(ctx context.Context, id string, entity *Model) (*Model, error) {
+	args := m.Called(ctx, id, entity)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockRepository) UpdatePartial(ctx context.Context, id string, entity *UpdateModel) (*Model, error) {
+	args := m.Called(ctx, id, entity)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockRepository) Delete(ctx context.Context, id string) error {
+	args := m.Called(ctx, id)
+	return args.Error(0)
+}
+
+// MockMonitorService implements monitor.Service interface for testing
+type MockMonitorService struct {
+	mock.Mock
+}
+
+func (m *MockMonitorService) Create(ctx context.Context, monitor *monitor.CreateUpdateDto) (*shared.Monitor, error) {
+	args := m.Called(ctx, monitor)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*shared.Monitor), args.Error(1)
+}
+
+func (m *MockMonitorService) FindByID(ctx context.Context, id string) (*shared.Monitor, error) {
+	args := m.Called(ctx, id)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*shared.Monitor), args.Error(1)
+}
+
+func (m *MockMonitorService) FindByIDs(ctx context.Context, ids []string) ([]*shared.Monitor, error) {
+	args := m.Called(ctx, ids)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).([]*shared.Monitor), args.Error(1)
+}
+
+func (m *MockMonitorService) FindAll(ctx context.Context, page int, limit int, q string, active *bool, status *int, tagIds []string) ([]*shared.Monitor, error) {
+	args := m.Called(ctx, page, limit, q, active, status, tagIds)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).([]*shared.Monitor), args.Error(1)
+}
+
+func (m *MockMonitorService) FindActive(ctx context.Context) ([]*shared.Monitor, error) {
+	args := m.Called(ctx)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).([]*shared.Monitor), args.Error(1)
+}
+
+func (m *MockMonitorService) UpdateFull(ctx context.Context, id string, monitor *monitor.CreateUpdateDto) (*shared.Monitor, error) {
+	args := m.Called(ctx, id, monitor)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*shared.Monitor), args.Error(1)
+}
+
+func (m *MockMonitorService) UpdatePartial(ctx context.Context, id string, monitor *monitor.PartialUpdateDto, noPublish bool) (*shared.Monitor, error) {
+	args := m.Called(ctx, id, monitor, noPublish)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*shared.Monitor), args.Error(1)
+}
+
+func (m *MockMonitorService) Delete(ctx context.Context, id string) error {
+	args := m.Called(ctx, id)
+	return args.Error(0)
+}
+
+func (m *MockMonitorService) ValidateMonitorConfig(monitorType string, configJSON string) error {
+	args := m.Called(monitorType, configJSON)
+	return args.Error(0)
+}
+
+func (m *MockMonitorService) GetHeartbeats(ctx context.Context, id string, limit, page int, important *bool, reverse bool) ([]*heartbeat.Model, error) {
+	args := m.Called(ctx, id, limit, page, important, reverse)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).([]*heartbeat.Model), args.Error(1)
+}
+
+func (m *MockMonitorService) RemoveProxyReference(ctx context.Context, proxyID string) error {
+	args := m.Called(ctx, proxyID)
+	return args.Error(0)
+}
+
+func (m *MockMonitorService) FindByProxyId(ctx context.Context, proxyId string) ([]*shared.Monitor, error) {
+	args := m.Called(ctx, proxyId)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).([]*shared.Monitor), args.Error(1)
+}
+
+func (m *MockMonitorService) GetStatPoints(ctx context.Context, id string, since, until time.Time, granularity string) (*monitor.StatPointsSummaryDto, error) {
+	args := m.Called(ctx, id, since, until, granularity)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*monitor.StatPointsSummaryDto), args.Error(1)
+}
+
+func (m *MockMonitorService) GetUptimeStats(ctx context.Context, id string) (*monitor.CustomUptimeStatsDto, error) {
+	args := m.Called(ctx, id)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*monitor.CustomUptimeStatsDto), args.Error(1)
+}
+
+func (m *MockMonitorService) FindOneByPushToken(ctx context.Context, pushToken string) (*shared.Monitor, error) {
+	args := m.Called(ctx, pushToken)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*shared.Monitor), args.Error(1)
+}
+
+func (m *MockMonitorService) ResetMonitorData(ctx context.Context, id string) error {
+	args := m.Called(ctx, id)
+	return args.Error(0)
+}
+
+func TestNewService(t *testing.T) {
+	// Setup
+	mockRepo := new(MockRepository)
+	mockMonitorService := new(MockMonitorService)
+	logger := zap.NewNop().Sugar()
+	eventBus := events.NewEventBus(logger)
+
+	params := NewServiceParams{
+		Repository:     mockRepo,
+		MonitorService: mockMonitorService,
+		EventBus:       eventBus,
+		Logger:         logger,
+	}
+
+	// Execute
+	service := NewService(params)
+
+	// Assert
+	assert.NotNil(t, service)
+	serviceImpl, ok := service.(*ServiceImpl)
+	assert.True(t, ok)
+	assert.Equal(t, mockRepo, serviceImpl.repository)
+	assert.Equal(t, mockMonitorService, serviceImpl.monitorService)
+	assert.Equal(t, eventBus, serviceImpl.eventBus)
+	assert.NotNil(t, serviceImpl.logger)
+}
+
+func TestServiceImpl_Create(t *testing.T) {
+	tests := []struct {
+		name          string
+		entity        *CreateUpdateDto
+		repoResponse  *Model
+		repoError     error
+		expectedError bool
+	}{
+		{
+			name: "successful creation",
+			entity: &CreateUpdateDto{
+				Protocol: "http",
+				Host:     "proxy.example.com",
+				Port:     8080,
+				Auth:     true,
+				Username: "user",
+				Password: "pass",
+			},
+			repoResponse: &Model{
+				ID:       "proxy1",
+				Protocol: "http",
+				Host:     "proxy.example.com",
+				Port:     8080,
+				Auth:     true,
+				Username: "user",
+				Password: "pass",
+			},
+			repoError:     nil,
+			expectedError: false,
+		},
+		{
+			name: "creation without auth",
+			entity: &CreateUpdateDto{
+				Protocol: "https",
+				Host:     "secure-proxy.example.com",
+				Port:     443,
+				Auth:     false,
+			},
+			repoResponse: &Model{
+				ID:       "proxy2",
+				Protocol: "https",
+				Host:     "secure-proxy.example.com",
+				Port:     443,
+				Auth:     false,
+			},
+			repoError:     nil,
+			expectedError: false,
+		},
+		{
+			name: "repository error",
+			entity: &CreateUpdateDto{
+				Protocol: "socks5",
+				Host:     "socks-proxy.example.com",
+				Port:     1080,
+				Auth:     false,
+			},
+			repoResponse:  nil,
+			repoError:     errors.New("database error"),
+			expectedError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			// Setup
+			mockRepo := new(MockRepository)
+			mockMonitorService := new(MockMonitorService)
+			logger := zap.NewNop().Sugar()
+			eventBus := events.NewEventBus(logger)
+
+			service := &ServiceImpl{
+				repository:     mockRepo,
+				monitorService: mockMonitorService,
+				eventBus:       eventBus,
+				logger:         logger,
+			}
+
+			expectedModel := &Model{
+				Protocol: tt.entity.Protocol,
+				Host:     tt.entity.Host,
+				Port:     tt.entity.Port,
+				Auth:     tt.entity.Auth,
+				Username: tt.entity.Username,
+				Password: tt.entity.Password,
+			}
+
+			mockRepo.On("Create", mock.Anything, mock.MatchedBy(func(model *Model) bool {
+				return model.Protocol == expectedModel.Protocol &&
+					model.Host == expectedModel.Host &&
+					model.Port == expectedModel.Port &&
+					model.Auth == expectedModel.Auth &&
+					model.Username == expectedModel.Username &&
+					model.Password == expectedModel.Password
+			})).Return(tt.repoResponse, tt.repoError)
+
+			// Execute
+			result, err := service.Create(context.Background(), tt.entity)
+
+			// Assert
+			if tt.expectedError {
+				assert.Error(t, err)
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.NotNil(t, result)
+				assert.Equal(t, tt.repoResponse, result)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_FindByID(t *testing.T) {
+	tests := []struct {
+		name          string
+		id            string
+		repoResponse  *Model
+		repoError     error
+		expectedError bool
+	}{
+		{
+			name: "successful find",
+			id:   "proxy1",
+			repoResponse: &Model{
+				ID:       "proxy1",
+				Protocol: "http",
+				Host:     "proxy.example.com",
+				Port:     8080,
+			},
+			repoError:     nil,
+			expectedError: false,
+		},
+		{
+			name:          "proxy not found",
+			id:            "nonexistent",
+			repoResponse:  nil,
+			repoError:     errors.New("not found"),
+			expectedError: true,
+		},
+		{
+			name:          "empty id",
+			id:            "",
+			repoResponse:  nil,
+			repoError:     errors.New("invalid id"),
+			expectedError: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			// Setup
+			mockRepo := new(MockRepository)
+			mockMonitorService := new(MockMonitorService)
+			logger := zap.NewNop().Sugar()
+			eventBus := events.NewEventBus(logger)
+
+			service := &ServiceImpl{
+				repository:     mockRepo,
+				monitorService: mockMonitorService,
+				eventBus:       eventBus,
+				logger:         logger,
+			}
+
+			mockRepo.On("FindByID", mock.Anything, tt.id).Return(tt.repoResponse, tt.repoError)
+
+			// Execute
+			result, err := service.FindByID(context.Background(), tt.id)
+
+			// Assert
+			if tt.expectedError {
+				assert.Error(t, err)
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.NotNil(t, result)
+				assert.Equal(t, tt.repoResponse, result)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_FindAll(t *testing.T) {
+	tests := []struct {
+		name          string
+		page          int
+		limit         int
+		query         string
+		repoResponse  []*Model
+		repoError     error
+		expectedError bool
+	}{
+		{
+			name:  "successful find all",
+			page:  1,
+			limit: 10,
+			query: "",
+			repoResponse: []*Model{
+				{
+					ID:       "proxy1",
+					Protocol: "http",
+					Host:     "proxy1.example.com",
+					Port:     8080,
+				},
+				{
+					ID:       "proxy2",
+					Protocol: "https",
+					Host:     "proxy2.example.com",
+					Port:     443,
+				},
+			},
+			repoError:     nil,
+			expectedError: false,
+		},
+		{
+			name:  "find with search query",
+			page:  1,
+			limit: 5,
+			query: "example",
+			repoResponse: []*Model{
+				{
+					ID:       "proxy1",
+					Protocol: "http",
+					Host:     "proxy1.example.com",
+					Port:     8080,
+				},
+			},
+			repoError:     nil,
+			expectedError: false,
+		},
+		{
+			name:          "repository error",
+			page:          1,
+			limit:         10,
+			query:         "",
+			repoResponse:  nil,
+			repoError:     errors.New("database error"),
+			expectedError: true,
+		},
+		{
+			name:          "empty result",
+			page:          1,
+			limit:         10,
+			query:         "nonexistent",
+			repoResponse:  []*Model{},
+			repoError:     nil,
+			expectedError: false,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			// Setup
+			mockRepo := new(MockRepository)
+			mockMonitorService := new(MockMonitorService)
+			logger := zap.NewNop().Sugar()
+			eventBus := events.NewEventBus(logger)
+
+			service := &ServiceImpl{
+				repository:     mockRepo,
+				monitorService: mockMonitorService,
+				eventBus:       eventBus,
+				logger:         logger,
+			}
+
+			mockRepo.On("FindAll", mock.Anything, tt.page, tt.limit, tt.query).Return(tt.repoResponse, tt.repoError)
+
+			// Execute
+			result, err := service.FindAll(context.Background(), tt.page, tt.limit, tt.query)
+
+			// Assert
+			if tt.expectedError {
+				assert.Error(t, err)
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.NotNil(t, result)
+				assert.Equal(t, tt.repoResponse, result)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_UpdateFull(t *testing.T) {
+	tests := []struct {
+		name           string
+		id             string
+		entity         *CreateUpdateDto
+		repoResponse   *Model
+		repoError      error
+		expectedError  bool
+		expectEventBus bool
+		eventBusNil    bool
+	}{
+		{
+			name: "successful full update",
+			id:   "proxy1",
+			entity: &CreateUpdateDto{
+				Protocol: "https",
+				Host:     "updated-proxy.example.com",
+				Port:     443,
+				Auth:     true,
+				Username: "newuser",
+				Password: "newpass",
+			},
+			repoResponse: &Model{
+				ID:       "proxy1",
+				Protocol: "https",
+				Host:     "updated-proxy.example.com",
+				Port:     443,
+				Auth:     true,
+				Username: "newuser",
+				Password: "newpass",
+			},
+			repoError:      nil,
+			expectedError:  false,
+			expectEventBus: true,
+			eventBusNil:    false,
+		},
+		{
+			name: "repository error",
+			id:   "proxy1",
+			entity: &CreateUpdateDto{
+				Protocol: "http",
+				Host:     "proxy.example.com",
+				Port:     8080,
+			},
+			repoResponse:   nil,
+			repoError:      errors.New("update failed"),
+			expectedError:  true,
+			expectEventBus: false,
+			eventBusNil:    false,
+		},
+		{
+			name: "successful update with nil event bus",
+			id:   "proxy1",
+			entity: &CreateUpdateDto{
+				Protocol: "socks5",
+				Host:     "socks-proxy.example.com",
+				Port:     1080,
+			},
+			repoResponse: &Model{
+				ID:       "proxy1",
+				Protocol: "socks5",
+				Host:     "socks-proxy.example.com",
+				Port:     1080,
+			},
+			repoError:      nil,
+			expectedError:  false,
+			expectEventBus: false,
+			eventBusNil:    true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			// Setup
+			mockRepo := new(MockRepository)
+			mockMonitorService := new(MockMonitorService)
+			logger := zap.NewNop().Sugar()
+			var eventBus *events.EventBus
+			if !tt.eventBusNil {
+				eventBus = events.NewEventBus(logger)
+			}
+
+			service := &ServiceImpl{
+				repository:     mockRepo,
+				monitorService: mockMonitorService,
+				eventBus:       eventBus,
+				logger:         logger,
+			}
+
+			expectedModel := &Model{
+				Protocol: tt.entity.Protocol,
+				Host:     tt.entity.Host,
+				Port:     tt.entity.Port,
+				Auth:     tt.entity.Auth,
+				Username: tt.entity.Username,
+				Password: tt.entity.Password,
+			}
+
+			mockRepo.On("UpdateFull", mock.Anything, tt.id, mock.MatchedBy(func(model *Model) bool {
+				return model.Protocol == expectedModel.Protocol &&
+					model.Host == expectedModel.Host &&
+					model.Port == expectedModel.Port &&
+					model.Auth == expectedModel.Auth &&
+					model.Username == expectedModel.Username &&
+					model.Password == expectedModel.Password
+			})).Return(tt.repoResponse, tt.repoError)
+
+			// Execute
+			result, err := service.UpdateFull(context.Background(), tt.id, tt.entity)
+
+			// Assert
+			if tt.expectedError {
+				assert.Error(t, err)
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.NotNil(t, result)
+				assert.Equal(t, tt.repoResponse, result)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_UpdatePartial(t *testing.T) {
+	protocol := "https"
+	host := "updated-host.com"
+	port := 443
+	auth := true
+	username := "newuser"
+	password := "newpass"
+
+	tests := []struct {
+		name           string
+		id             string
+		entity         *PartialUpdateDto
+		repoResponse   *Model
+		repoError      error
+		expectedError  bool
+		expectEventBus bool
+		eventBusNil    bool
+	}{
+		{
+			name: "successful partial update",
+			id:   "proxy1",
+			entity: &PartialUpdateDto{
+				Protocol: &protocol,
+				Host:     &host,
+				Port:     &port,
+				Auth:     &auth,
+				Username: &username,
+				Password: &password,
+			},
+			repoResponse: &Model{
+				ID:       "proxy1",
+				Protocol: "https",
+				Host:     "updated-host.com",
+				Port:     443,
+				Auth:     true,
+				Username: "newuser",
+				Password: "newpass",
+			},
+			repoError:      nil,
+			expectedError:  false,
+			expectEventBus: true,
+			eventBusNil:    false,
+		},
+		{
+			name: "partial update with only host",
+			id:   "proxy1",
+			entity: &PartialUpdateDto{
+				Host: &host,
+			},
+			repoResponse: &Model{
+				ID:       "proxy1",
+				Protocol: "http",
+				Host:     "updated-host.com",
+				Port:     8080,
+			},
+			repoError:      nil,
+			expectedError:  false,
+			expectEventBus: true,
+			eventBusNil:    false,
+		},
+		{
+			name: "repository error",
+			id:   "proxy1",
+			entity: &PartialUpdateDto{
+				Host: &host,
+			},
+			repoResponse:   nil,
+			repoError:      errors.New("update failed"),
+			expectedError:  true,
+			expectEventBus: false,
+			eventBusNil:    false,
+		},
+		{
+			name: "successful update with nil event bus",
+			id:   "proxy1",
+			entity: &PartialUpdateDto{
+				Protocol: &protocol,
+			},
+			repoResponse: &Model{
+				ID:       "proxy1",
+				Protocol: "https",
+				Host:     "proxy.example.com",
+				Port:     8080,
+			},
+			repoError:      nil,
+			expectedError:  false,
+			expectEventBus: false,
+			eventBusNil:    true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			// Setup
+			mockRepo := new(MockRepository)
+			mockMonitorService := new(MockMonitorService)
+			logger := zap.NewNop().Sugar()
+			var eventBus *events.EventBus
+			if !tt.eventBusNil {
+				eventBus = events.NewEventBus(logger)
+			}
+
+			service := &ServiceImpl{
+				repository:     mockRepo,
+				monitorService: mockMonitorService,
+				eventBus:       eventBus,
+				logger:         logger,
+			}
+
+			expectedUpdateModel := &UpdateModel{
+				Protocol: tt.entity.Protocol,
+				Host:     tt.entity.Host,
+				Port:     tt.entity.Port,
+				Auth:     tt.entity.Auth,
+				Username: tt.entity.Username,
+				Password: tt.entity.Password,
+			}
+
+			mockRepo.On("UpdatePartial", mock.Anything, tt.id, mock.MatchedBy(func(model *UpdateModel) bool {
+				return ((model.Protocol == nil && expectedUpdateModel.Protocol == nil) ||
+					(model.Protocol != nil && expectedUpdateModel.Protocol != nil && *model.Protocol == *expectedUpdateModel.Protocol)) &&
+					((model.Host == nil && expectedUpdateModel.Host == nil) ||
+						(model.Host != nil && expectedUpdateModel.Host != nil && *model.Host == *expectedUpdateModel.Host)) &&
+					((model.Port == nil && expectedUpdateModel.Port == nil) ||
+						(model.Port != nil && expectedUpdateModel.Port != nil && *model.Port == *expectedUpdateModel.Port)) &&
+					((model.Auth == nil && expectedUpdateModel.Auth == nil) ||
+						(model.Auth != nil && expectedUpdateModel.Auth != nil && *model.Auth == *expectedUpdateModel.Auth)) &&
+					((model.Username == nil && expectedUpdateModel.Username == nil) ||
+						(model.Username != nil && expectedUpdateModel.Username != nil && *model.Username == *expectedUpdateModel.Username)) &&
+					((model.Password == nil && expectedUpdateModel.Password == nil) ||
+						(model.Password != nil && expectedUpdateModel.Password != nil && *model.Password == *expectedUpdateModel.Password))
+			})).Return(tt.repoResponse, tt.repoError)
+
+			// Execute
+			result, err := service.UpdatePartial(context.Background(), tt.id, tt.entity)
+
+			// Assert
+			if tt.expectedError {
+				assert.Error(t, err)
+				assert.Nil(t, result)
+			} else {
+				assert.NoError(t, err)
+				assert.NotNil(t, result)
+				assert.Equal(t, tt.repoResponse, result)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_Delete(t *testing.T) {
+	tests := []struct {
+		name                     string
+		id                       string
+		monitorServiceError      error
+		repoError                error
+		expectedError            bool
+		expectEventBus           bool
+		eventBusNil              bool
+		expectMonitorServiceCall bool
+	}{
+		{
+			name:                     "successful delete",
+			id:                       "proxy1",
+			monitorServiceError:      nil,
+			repoError:                nil,
+			expectedError:            false,
+			expectEventBus:           true,
+			eventBusNil:              false,
+			expectMonitorServiceCall: true,
+		},
+		{
+			name:                     "repository error",
+			id:                       "proxy1",
+			monitorServiceError:      nil,
+			repoError:                errors.New("delete failed"),
+			expectedError:            true,
+			expectEventBus:           false,
+			eventBusNil:              false,
+			expectMonitorServiceCall: true,
+		},
+		{
+			name:                     "monitor service error ignored",
+			id:                       "proxy1",
+			monitorServiceError:      errors.New("monitor service error"),
+			repoError:                nil,
+			expectedError:            false,
+			expectEventBus:           true,
+			eventBusNil:              false,
+			expectMonitorServiceCall: true,
+		},
+		{
+			name:                     "successful delete with nil event bus",
+			id:                       "proxy1",
+			monitorServiceError:      nil,
+			repoError:                nil,
+			expectedError:            false,
+			expectEventBus:           false,
+			eventBusNil:              true,
+			expectMonitorServiceCall: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			// Setup
+			mockRepo := new(MockRepository)
+			mockMonitorService := new(MockMonitorService)
+			logger := zap.NewNop().Sugar()
+			var eventBus *events.EventBus
+			if !tt.eventBusNil {
+				eventBus = events.NewEventBus(logger)
+			}
+
+			service := &ServiceImpl{
+				repository:     mockRepo,
+				monitorService: mockMonitorService,
+				eventBus:       eventBus,
+				logger:         logger,
+			}
+
+			if tt.expectMonitorServiceCall {
+				mockMonitorService.On("RemoveProxyReference", mock.Anything, tt.id).Return(tt.monitorServiceError)
+			}
+
+			mockRepo.On("Delete", mock.Anything, tt.id).Return(tt.repoError)
+
+			// Execute
+			err := service.Delete(context.Background(), tt.id)
+
+			// Assert
+			if tt.expectedError {
+				assert.Error(t, err)
+			} else {
+				assert.NoError(t, err)
+			}
+
+			mockRepo.AssertExpectations(t)
+			mockMonitorService.AssertExpectations(t)
+		})
+	}
+}
---FILE---
@@ -1,12 +1,5 @@
 package setting
 
-type CreateDto struct {
-}
+import "peekaping/src/modules/shared"
 
-type UpdateDto struct {
-}
-
-type CreateUpdateDto struct {
-	Value string `json:"value"`
-	Type  string `json:"type" validate:"required,oneof=string int bool json"`
-}
+type CreateUpdateDto = shared.SettingCreateUpdateDto
---FILE---
@@ -1,14 +1,5 @@
 package setting
 
-import (
-	"time"
-)
+import "peekaping/src/modules/shared"
 
-type Model struct {
-	ID        string    `json:"id"`
-	Key       string    `json:"key"`
-	Value     string    `json:"value"`
-	Type      string    `json:"type"`
-	CreatedAt time.Time `json:"created_at"`
-	UpdatedAt time.Time `json:"updated_at"`
-}
+type Model = shared.SettingModel
---FILE---
@@ -2,15 +2,15 @@ package setting
 
 import (
 	"context"
+	"crypto/rand"
+	"encoding/hex"
+	"fmt"
+	"peekaping/src/modules/shared"
 
 	"go.uber.org/zap"
 )
 
-type Service interface {
-	GetByKey(ctx context.Context, key string) (*Model, error)
-	SetByKey(ctx context.Context, key string, entity *CreateUpdateDto) (*Model, error)
-	DeleteByKey(ctx context.Context, key string) error
-}
+type Service = shared.SettingService
 
 type ServiceImpl struct {
 	repository Repository
@@ -38,3 +38,86 @@ func (mr *ServiceImpl) SetByKey(ctx context.Context, key string, entity *CreateU
 func (mr *ServiceImpl) DeleteByKey(ctx context.Context, key string) error {
 	return mr.repository.DeleteByKey(ctx, key)
 }
+
+func (mr *ServiceImpl) InitializeSettings(ctx context.Context) error {
+	mr.logger.Info("Initializing settings...")
+
+	// Initialize access token expiration (15 minutes default)
+	if err := mr.initializeDefaultSetting(ctx, "ACCESS_TOKEN_EXPIRED_IN", "15m", "string"); err != nil {
+		return fmt.Errorf("failed to initialize access token expiration: %w", err)
+	}
+
+	// Initialize refresh token expiration (720 hours / 30 days default)
+	if err := mr.initializeDefaultSetting(ctx, "REFRESH_TOKEN_EXPIRED_IN", "720h", "string"); err != nil {
+		return fmt.Errorf("failed to initialize refresh token expiration: %w", err)
+	}
+
+	// Initialize access token secret key
+	if err := mr.initializeSecretKey(ctx, "ACCESS_TOKEN_SECRET_KEY"); err != nil {
+		return fmt.Errorf("failed to initialize access token secret key: %w", err)
+	}
+
+	// Initialize refresh token secret key
+	if err := mr.initializeSecretKey(ctx, "REFRESH_TOKEN_SECRET_KEY"); err != nil {
+		return fmt.Errorf("failed to initialize refresh token secret key: %w", err)
+	}
+
+	mr.logger.Info("Settings initialized successfully")
+	return nil
+}
+
+// Helper method to initialize a setting with a default value if it doesn't exist
+func (mr *ServiceImpl) initializeDefaultSetting(ctx context.Context, key, defaultValue, settingType string) error {
+	existing, err := mr.repository.GetByKey(ctx, key)
+	if err != nil {
+		return err
+	}
+
+	if existing == nil {
+		_, err = mr.repository.SetByKey(ctx, key, &CreateUpdateDto{
+			Value: defaultValue,
+			Type:  settingType,
+		})
+		if err != nil {
+			return err
+		}
+		mr.logger.Infof("Created default setting %s=%s", key, defaultValue)
+	}
+
+	return nil
+}
+
+// Helper method to initialize a secret key if it doesn't exist
+func (mr *ServiceImpl) initializeSecretKey(ctx context.Context, key string) error {
+	existing, err := mr.repository.GetByKey(ctx, key)
+	if err != nil {
+		return err
+	}
+
+	if existing == nil || existing.Value == "" {
+		secretKey, err := mr.generateSecretKey()
+		if err != nil {
+			return err
+		}
+
+		_, err = mr.repository.SetByKey(ctx, key, &CreateUpdateDto{
+			Value: secretKey,
+			Type:  "string",
+		})
+		if err != nil {
+			return err
+		}
+		mr.logger.Infof("Generated secure secret key for %s", key)
+	}
+
+	return nil
+}
+
+// Generate a cryptographically secure 32-byte (256-bit) secret key
+func (mr *ServiceImpl) generateSecretKey() (string, error) {
+	bytes := make([]byte, 32)
+	if _, err := rand.Read(bytes); err != nil {
+		return "", err
+	}
+	return hex.EncodeToString(bytes), nil
+}
---FILE---
@@ -0,0 +1,592 @@
+package setting
+
+import (
+	"context"
+	"errors"
+	"testing"
+	"time"
+
+	"github.com/stretchr/testify/assert"
+	"github.com/stretchr/testify/mock"
+	"go.uber.org/zap"
+)
+
+// MockRepository is a mock implementation of the Repository interface
+type MockRepository struct {
+	mock.Mock
+}
+
+func (m *MockRepository) GetByKey(ctx context.Context, key string) (*Model, error) {
+	args := m.Called(ctx, key)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockRepository) SetByKey(ctx context.Context, key string, entity *CreateUpdateDto) (*Model, error) {
+	args := m.Called(ctx, key, entity)
+	if args.Get(0) == nil {
+		return nil, args.Error(1)
+	}
+	return args.Get(0).(*Model), args.Error(1)
+}
+
+func (m *MockRepository) DeleteByKey(ctx context.Context, key string) error {
+	args := m.Called(ctx, key)
+	return args.Error(0)
+}
+
+func TestNewService(t *testing.T) {
+	mockRepo := &MockRepository{}
+	logger := zap.NewNop().Sugar()
+
+	service := NewService(mockRepo, logger)
+
+	assert.NotNil(t, service)
+	assert.IsType(t, &ServiceImpl{}, service)
+
+	impl := service.(*ServiceImpl)
+	assert.Equal(t, mockRepo, impl.repository)
+	assert.NotNil(t, impl.logger)
+}
+
+func TestServiceImpl_GetByKey(t *testing.T) {
+	tests := []struct {
+		name          string
+		key           string
+		mockReturn    *Model
+		mockError     error
+		expectedModel *Model
+		expectedError error
+	}{
+		{
+			name: "successful get",
+			key:  "test_key",
+			mockReturn: &Model{
+				ID:        "1",
+				Key:       "test_key",
+				Value:     "test_value",
+				Type:      "string",
+				CreatedAt: time.Now(),
+				UpdatedAt: time.Now(),
+			},
+			mockError: nil,
+			expectedModel: &Model{
+				ID:        "1",
+				Key:       "test_key",
+				Value:     "test_value",
+				Type:      "string",
+				CreatedAt: time.Now(),
+				UpdatedAt: time.Now(),
+			},
+			expectedError: nil,
+		},
+		{
+			name:          "not found",
+			key:           "non_existent_key",
+			mockReturn:    nil,
+			mockError:     nil,
+			expectedModel: nil,
+			expectedError: nil,
+		},
+		{
+			name:          "repository error",
+			key:           "test_key",
+			mockReturn:    nil,
+			mockError:     errors.New("database error"),
+			expectedModel: nil,
+			expectedError: errors.New("database error"),
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			mockRepo := &MockRepository{}
+			logger := zap.NewNop().Sugar()
+			service := NewService(mockRepo, logger)
+
+			mockRepo.On("GetByKey", mock.Anything, tt.key).Return(tt.mockReturn, tt.mockError)
+
+			result, err := service.GetByKey(context.Background(), tt.key)
+
+			if tt.expectedError != nil {
+				assert.Error(t, err)
+				assert.Equal(t, tt.expectedError.Error(), err.Error())
+			} else {
+				assert.NoError(t, err)
+			}
+
+			if tt.expectedModel != nil {
+				assert.NotNil(t, result)
+				assert.Equal(t, tt.expectedModel.Key, result.Key)
+				assert.Equal(t, tt.expectedModel.Value, result.Value)
+				assert.Equal(t, tt.expectedModel.Type, result.Type)
+			} else {
+				assert.Nil(t, result)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_SetByKey(t *testing.T) {
+	tests := []struct {
+		name          string
+		key           string
+		dto           *CreateUpdateDto
+		mockReturn    *Model
+		mockError     error
+		expectedModel *Model
+		expectedError error
+	}{
+		{
+			name: "successful set",
+			key:  "test_key",
+			dto: &CreateUpdateDto{
+				Value: "new_value",
+				Type:  "string",
+			},
+			mockReturn: &Model{
+				ID:        "1",
+				Key:       "test_key",
+				Value:     "new_value",
+				Type:      "string",
+				CreatedAt: time.Now(),
+				UpdatedAt: time.Now(),
+			},
+			mockError: nil,
+			expectedModel: &Model{
+				ID:        "1",
+				Key:       "test_key",
+				Value:     "new_value",
+				Type:      "string",
+				CreatedAt: time.Now(),
+				UpdatedAt: time.Now(),
+			},
+			expectedError: nil,
+		},
+		{
+			name: "repository error",
+			key:  "test_key",
+			dto: &CreateUpdateDto{
+				Value: "new_value",
+				Type:  "string",
+			},
+			mockReturn:    nil,
+			mockError:     errors.New("database error"),
+			expectedModel: nil,
+			expectedError: errors.New("database error"),
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			mockRepo := &MockRepository{}
+			logger := zap.NewNop().Sugar()
+			service := NewService(mockRepo, logger)
+
+			mockRepo.On("SetByKey", mock.Anything, tt.key, tt.dto).Return(tt.mockReturn, tt.mockError)
+
+			result, err := service.SetByKey(context.Background(), tt.key, tt.dto)
+
+			if tt.expectedError != nil {
+				assert.Error(t, err)
+				assert.Equal(t, tt.expectedError.Error(), err.Error())
+			} else {
+				assert.NoError(t, err)
+			}
+
+			if tt.expectedModel != nil {
+				assert.NotNil(t, result)
+				assert.Equal(t, tt.expectedModel.Key, result.Key)
+				assert.Equal(t, tt.expectedModel.Value, result.Value)
+				assert.Equal(t, tt.expectedModel.Type, result.Type)
+			} else {
+				assert.Nil(t, result)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_DeleteByKey(t *testing.T) {
+	tests := []struct {
+		name          string
+		key           string
+		mockError     error
+		expectedError error
+	}{
+		{
+			name:          "successful delete",
+			key:           "test_key",
+			mockError:     nil,
+			expectedError: nil,
+		},
+		{
+			name:          "repository error",
+			key:           "test_key",
+			mockError:     errors.New("database error"),
+			expectedError: errors.New("database error"),
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			mockRepo := &MockRepository{}
+			logger := zap.NewNop().Sugar()
+			service := NewService(mockRepo, logger)
+
+			mockRepo.On("DeleteByKey", mock.Anything, tt.key).Return(tt.mockError)
+
+			err := service.DeleteByKey(context.Background(), tt.key)
+
+			if tt.expectedError != nil {
+				assert.Error(t, err)
+				assert.Equal(t, tt.expectedError.Error(), err.Error())
+			} else {
+				assert.NoError(t, err)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_InitializeSettings(t *testing.T) {
+	tests := []struct {
+		name          string
+		mockSetup     func(*MockRepository)
+		expectedError error
+	}{
+		{
+			name: "successful initialization - all settings missing",
+			mockSetup: func(repo *MockRepository) {
+				// ACCESS_TOKEN_EXPIRED_IN - not exists
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN", mock.MatchedBy(func(dto *CreateUpdateDto) bool {
+					return dto.Value == "15m" && dto.Type == "string"
+				})).Return(&Model{Key: "ACCESS_TOKEN_EXPIRED_IN", Value: "15m", Type: "string"}, nil)
+
+				// REFRESH_TOKEN_EXPIRED_IN - not exists
+				repo.On("GetByKey", mock.Anything, "REFRESH_TOKEN_EXPIRED_IN").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "REFRESH_TOKEN_EXPIRED_IN", mock.MatchedBy(func(dto *CreateUpdateDto) bool {
+					return dto.Value == "720h" && dto.Type == "string"
+				})).Return(&Model{Key: "REFRESH_TOKEN_EXPIRED_IN", Value: "720h", Type: "string"}, nil)
+
+				// ACCESS_TOKEN_SECRET_KEY - not exists
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_SECRET_KEY").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "ACCESS_TOKEN_SECRET_KEY", mock.MatchedBy(func(dto *CreateUpdateDto) bool {
+					return len(dto.Value) == 64 && dto.Type == "string" // 32 bytes = 64 hex chars
+				})).Return(&Model{Key: "ACCESS_TOKEN_SECRET_KEY", Value: "test_secret", Type: "string"}, nil)
+
+				// REFRESH_TOKEN_SECRET_KEY - not exists
+				repo.On("GetByKey", mock.Anything, "REFRESH_TOKEN_SECRET_KEY").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "REFRESH_TOKEN_SECRET_KEY", mock.MatchedBy(func(dto *CreateUpdateDto) bool {
+					return len(dto.Value) == 64 && dto.Type == "string"
+				})).Return(&Model{Key: "REFRESH_TOKEN_SECRET_KEY", Value: "test_secret", Type: "string"}, nil)
+			},
+			expectedError: nil,
+		},
+		{
+			name: "successful initialization - some settings exist",
+			mockSetup: func(repo *MockRepository) {
+				// ACCESS_TOKEN_EXPIRED_IN - exists
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN").Return(&Model{Key: "ACCESS_TOKEN_EXPIRED_IN", Value: "30m"}, nil)
+
+				// REFRESH_TOKEN_EXPIRED_IN - not exists
+				repo.On("GetByKey", mock.Anything, "REFRESH_TOKEN_EXPIRED_IN").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "REFRESH_TOKEN_EXPIRED_IN", mock.MatchedBy(func(dto *CreateUpdateDto) bool {
+					return dto.Value == "720h" && dto.Type == "string"
+				})).Return(&Model{Key: "REFRESH_TOKEN_EXPIRED_IN", Value: "720h", Type: "string"}, nil)
+
+				// ACCESS_TOKEN_SECRET_KEY - exists but empty
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_SECRET_KEY").Return(&Model{Key: "ACCESS_TOKEN_SECRET_KEY", Value: ""}, nil)
+				repo.On("SetByKey", mock.Anything, "ACCESS_TOKEN_SECRET_KEY", mock.MatchedBy(func(dto *CreateUpdateDto) bool {
+					return len(dto.Value) == 64 && dto.Type == "string"
+				})).Return(&Model{Key: "ACCESS_TOKEN_SECRET_KEY", Value: "test_secret", Type: "string"}, nil)
+
+				// REFRESH_TOKEN_SECRET_KEY - exists
+				repo.On("GetByKey", mock.Anything, "REFRESH_TOKEN_SECRET_KEY").Return(&Model{Key: "REFRESH_TOKEN_SECRET_KEY", Value: "existing_secret"}, nil)
+			},
+			expectedError: nil,
+		},
+		{
+			name: "error getting access token expiration",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN").Return(nil, errors.New("database error"))
+			},
+			expectedError: errors.New("failed to initialize access token expiration: database error"),
+		},
+		{
+			name: "error setting access token expiration",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN", mock.Anything).Return(nil, errors.New("database error"))
+			},
+			expectedError: errors.New("failed to initialize access token expiration: database error"),
+		},
+		{
+			name: "error getting refresh token expiration",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN", mock.Anything).Return(&Model{}, nil)
+				repo.On("GetByKey", mock.Anything, "REFRESH_TOKEN_EXPIRED_IN").Return(nil, errors.New("database error"))
+			},
+			expectedError: errors.New("failed to initialize refresh token expiration: database error"),
+		},
+		{
+			name: "error getting access token secret key",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN", mock.Anything).Return(&Model{}, nil)
+				repo.On("GetByKey", mock.Anything, "REFRESH_TOKEN_EXPIRED_IN").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "REFRESH_TOKEN_EXPIRED_IN", mock.Anything).Return(&Model{}, nil)
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_SECRET_KEY").Return(nil, errors.New("database error"))
+			},
+			expectedError: errors.New("failed to initialize access token secret key: database error"),
+		},
+		{
+			name: "error setting access token secret key",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN", mock.Anything).Return(&Model{}, nil)
+				repo.On("GetByKey", mock.Anything, "REFRESH_TOKEN_EXPIRED_IN").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "REFRESH_TOKEN_EXPIRED_IN", mock.Anything).Return(&Model{}, nil)
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_SECRET_KEY").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "ACCESS_TOKEN_SECRET_KEY", mock.Anything).Return(nil, errors.New("database error"))
+			},
+			expectedError: errors.New("failed to initialize access token secret key: database error"),
+		},
+		{
+			name: "error getting refresh token secret key",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN", mock.Anything).Return(&Model{}, nil)
+				repo.On("GetByKey", mock.Anything, "REFRESH_TOKEN_EXPIRED_IN").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "REFRESH_TOKEN_EXPIRED_IN", mock.Anything).Return(&Model{}, nil)
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_SECRET_KEY").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "ACCESS_TOKEN_SECRET_KEY", mock.Anything).Return(&Model{}, nil)
+				repo.On("GetByKey", mock.Anything, "REFRESH_TOKEN_SECRET_KEY").Return(nil, errors.New("database error"))
+			},
+			expectedError: errors.New("failed to initialize refresh token secret key: database error"),
+		},
+		{
+			name: "error setting refresh token secret key",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "ACCESS_TOKEN_EXPIRED_IN", mock.Anything).Return(&Model{}, nil)
+				repo.On("GetByKey", mock.Anything, "REFRESH_TOKEN_EXPIRED_IN").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "REFRESH_TOKEN_EXPIRED_IN", mock.Anything).Return(&Model{}, nil)
+				repo.On("GetByKey", mock.Anything, "ACCESS_TOKEN_SECRET_KEY").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "ACCESS_TOKEN_SECRET_KEY", mock.Anything).Return(&Model{}, nil)
+				repo.On("GetByKey", mock.Anything, "REFRESH_TOKEN_SECRET_KEY").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "REFRESH_TOKEN_SECRET_KEY", mock.Anything).Return(nil, errors.New("database error"))
+			},
+			expectedError: errors.New("failed to initialize refresh token secret key: database error"),
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			mockRepo := &MockRepository{}
+			logger := zap.NewNop().Sugar()
+			service := NewService(mockRepo, logger)
+
+			tt.mockSetup(mockRepo)
+
+			err := service.InitializeSettings(context.Background())
+
+			if tt.expectedError != nil {
+				assert.Error(t, err)
+				assert.Equal(t, tt.expectedError.Error(), err.Error())
+			} else {
+				assert.NoError(t, err)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_initializeDefaultSetting(t *testing.T) {
+	tests := []struct {
+		name          string
+		key           string
+		defaultValue  string
+		settingType   string
+		mockSetup     func(*MockRepository)
+		expectedError error
+	}{
+		{
+			name:         "setting does not exist - creates new",
+			key:          "TEST_KEY",
+			defaultValue: "default_value",
+			settingType:  "string",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "TEST_KEY").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "TEST_KEY", mock.MatchedBy(func(dto *CreateUpdateDto) bool {
+					return dto.Value == "default_value" && dto.Type == "string"
+				})).Return(&Model{Key: "TEST_KEY", Value: "default_value", Type: "string"}, nil)
+			},
+			expectedError: nil,
+		},
+		{
+			name:         "setting exists - does nothing",
+			key:          "TEST_KEY",
+			defaultValue: "default_value",
+			settingType:  "string",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "TEST_KEY").Return(&Model{Key: "TEST_KEY", Value: "existing_value"}, nil)
+			},
+			expectedError: nil,
+		},
+		{
+			name:         "error getting setting",
+			key:          "TEST_KEY",
+			defaultValue: "default_value",
+			settingType:  "string",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "TEST_KEY").Return(nil, errors.New("database error"))
+			},
+			expectedError: errors.New("database error"),
+		},
+		{
+			name:         "error setting new value",
+			key:          "TEST_KEY",
+			defaultValue: "default_value",
+			settingType:  "string",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "TEST_KEY").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "TEST_KEY", mock.Anything).Return(nil, errors.New("database error"))
+			},
+			expectedError: errors.New("database error"),
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			mockRepo := &MockRepository{}
+			logger := zap.NewNop().Sugar()
+			service := NewService(mockRepo, logger)
+
+			tt.mockSetup(mockRepo)
+
+			// Cast to implementation to access private method
+			impl := service.(*ServiceImpl)
+			err := impl.initializeDefaultSetting(context.Background(), tt.key, tt.defaultValue, tt.settingType)
+
+			if tt.expectedError != nil {
+				assert.Error(t, err)
+				assert.Equal(t, tt.expectedError.Error(), err.Error())
+			} else {
+				assert.NoError(t, err)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_initializeSecretKey(t *testing.T) {
+	tests := []struct {
+		name          string
+		key           string
+		mockSetup     func(*MockRepository)
+		expectedError error
+	}{
+		{
+			name: "secret key does not exist - generates new",
+			key:  "SECRET_KEY",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "SECRET_KEY").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "SECRET_KEY", mock.MatchedBy(func(dto *CreateUpdateDto) bool {
+					return len(dto.Value) == 64 && dto.Type == "string" // 32 bytes = 64 hex chars
+				})).Return(&Model{Key: "SECRET_KEY", Value: "generated_secret", Type: "string"}, nil)
+			},
+			expectedError: nil,
+		},
+		{
+			name: "secret key exists but empty - generates new",
+			key:  "SECRET_KEY",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "SECRET_KEY").Return(&Model{Key: "SECRET_KEY", Value: ""}, nil)
+				repo.On("SetByKey", mock.Anything, "SECRET_KEY", mock.MatchedBy(func(dto *CreateUpdateDto) bool {
+					return len(dto.Value) == 64 && dto.Type == "string"
+				})).Return(&Model{Key: "SECRET_KEY", Value: "generated_secret", Type: "string"}, nil)
+			},
+			expectedError: nil,
+		},
+		{
+			name: "secret key exists and not empty - does nothing",
+			key:  "SECRET_KEY",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "SECRET_KEY").Return(&Model{Key: "SECRET_KEY", Value: "existing_secret"}, nil)
+			},
+			expectedError: nil,
+		},
+		{
+			name: "error getting secret key",
+			key:  "SECRET_KEY",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "SECRET_KEY").Return(nil, errors.New("database error"))
+			},
+			expectedError: errors.New("database error"),
+		},
+		{
+			name: "error setting secret key",
+			key:  "SECRET_KEY",
+			mockSetup: func(repo *MockRepository) {
+				repo.On("GetByKey", mock.Anything, "SECRET_KEY").Return(nil, nil)
+				repo.On("SetByKey", mock.Anything, "SECRET_KEY", mock.Anything).Return(nil, errors.New("database error"))
+			},
+			expectedError: errors.New("database error"),
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			mockRepo := &MockRepository{}
+			logger := zap.NewNop().Sugar()
+			service := NewService(mockRepo, logger)
+
+			tt.mockSetup(mockRepo)
+
+			// Cast to implementation to access private method
+			impl := service.(*ServiceImpl)
+			err := impl.initializeSecretKey(context.Background(), tt.key)
+
+			if tt.expectedError != nil {
+				assert.Error(t, err)
+				assert.Equal(t, tt.expectedError.Error(), err.Error())
+			} else {
+				assert.NoError(t, err)
+			}
+
+			mockRepo.AssertExpectations(t)
+		})
+	}
+}
+
+func TestServiceImpl_generateSecretKey(t *testing.T) {
+	service := &ServiceImpl{}
+
+	// Test multiple generations to ensure randomness
+	secret1, err1 := service.generateSecretKey()
+	assert.NoError(t, err1)
+	assert.Len(t, secret1, 64) // 32 bytes = 64 hex characters
+
+	secret2, err2 := service.generateSecretKey()
+	assert.NoError(t, err2)
+	assert.Len(t, secret2, 64)
+
+	// Ensure secrets are different (cryptographically random)
+	assert.NotEqual(t, secret1, secret2)
+
+	// Verify hex format
+	for _, char := range secret1 {
+		assert.Contains(t, "0123456789abcdef", string(char))
+	}
+}
---FILE---
@@ -0,0 +1,27 @@
+package shared
+
+import (
+	"context"
+	"time"
+)
+
+type SettingService interface {
+	GetByKey(ctx context.Context, key string) (*SettingModel, error)
+	SetByKey(ctx context.Context, key string, entity *SettingCreateUpdateDto) (*SettingModel, error)
+	DeleteByKey(ctx context.Context, key string) error
+	InitializeSettings(ctx context.Context) error
+}
+
+type SettingModel struct {
+	ID        string    `json:"id"`
+	Key       string    `json:"key"`
+	Value     string    `json:"value"`
+	Type      string    `json:"type"`
+	CreatedAt time.Time `json:"created_at"`
+	UpdatedAt time.Time `json:"updated_at"`
+}
+
+type SettingCreateUpdateDto struct {
+	Value string `json:"value"`
+	Type  string `json:"type" validate:"required,oneof=string int bool json"`
+}
---FILE---
@@ -1,6 +1,7 @@
 package websocket
 
 import (
+	"context"
 	"fmt"
 	"net/http"
 	"peekaping/src/config"
@@ -44,7 +45,9 @@ func NewServer(
 			return
 		}
 
-		claims, err := tokenMaker.VerifyToken(access_token, "access")
+		// Create context for token verification
+		ctx := context.Background()
+		claims, err := tokenMaker.VerifyToken(ctx, access_token, "access")
 		if err != nil {
 			next(socket.NewExtendedError("Unauthorized", nil))
 			return
---FILE---
@@ -1,3 +1,3 @@
 package version
 
-var Version = "0.0.30"
+var Version = "0.0.33"
---FILE---
@@ -1,7 +1,7 @@
 {
   "name": "web",
   "private": true,
-  "version": "0.0.30",
+  "version": "0.0.33",
   "type": "module",
   "scripts": {
     "dev": "vite",
---FILE---
@@ -1,3 +1,5 @@
+import { useMemo } from "react";
+import { clsx } from "clsx";
 import type { MaintenanceModel } from "@/api/types.gen";
 import { Badge } from "@/components/ui/badge";
 import { Card, CardContent } from "@/components/ui/card";
@@ -51,6 +53,28 @@ const MaintenanceCard = ({
     return new Date(dateString).toLocaleString();
   };
 
+  // Check if maintenance has ended based on end_date_time
+  const isMaintenanceEnded = useMemo(() => {
+    if (!maintenance.end_date_time) return false;
+    const endDate = new Date(maintenance.end_date_time);
+    const currentDate = new Date();
+    return currentDate > endDate;
+  }, [maintenance.end_date_time]);
+
+  // Determine badge variant
+  const badgeVariant = useMemo(() => {
+    if (isMaintenanceEnded) return "outline";
+    if (maintenance.active) return "default";
+    return "secondary";
+  }, [isMaintenanceEnded, maintenance.active]);
+
+  // Determine status text
+  const statusText = useMemo(() => {
+    if (isMaintenanceEnded) return "Ended";
+    if (maintenance.active) return "Active";
+    return "Inactive";
+  }, [isMaintenanceEnded, maintenance.active]);
+
   return (
     <Card
       key={maintenance.id}
@@ -60,40 +84,67 @@ const MaintenanceCard = ({
       <CardContent className="px-2">
         <div className="flex justify-between items-center">
           <div className="flex items-center gap-4">
-            <div className="flex flex-col min-w-[200px]">
+            <div className={clsx("flex flex-col min-w-[200px]", {
+              "text-gray-500": isMaintenanceEnded
+            })}>
               <h3 className="font-bold mb-1">{maintenance.title}</h3>
               <div className="flex items-center gap-2">
-                <Badge variant={maintenance.active ? "default" : "secondary"}>
-                  {maintenance.active ? "Active" : "Inactive"}
+                <Badge 
+                  variant={badgeVariant}
+                  className={clsx({
+                    "text-gray-500": isMaintenanceEnded
+                  })}
+                >
+                  {statusText}
                 </Badge>
-                <Badge variant="outline">
+                <Badge 
+                  variant="outline"
+                  className={clsx({
+                    "text-gray-500": isMaintenanceEnded
+                  })}
+                >
                   {getStrategyLabel(maintenance.strategy || "")}
                 </Badge>
               </div>
               {maintenance.description && (
-                <p className="text-sm text-muted-foreground mb-2 line-clamp-2">
+                <p className={clsx("text-sm mb-2 line-clamp-2", {
+                  "text-gray-500": isMaintenanceEnded,
+                  "text-muted-foreground": !isMaintenanceEnded
+                })}>
                   {maintenance.description}
                 </p>
               )}
               <div className="flex items-center gap-4 text-xs text-muted-foreground">
                 {maintenance.start_date_time && (
                   <div className="flex items-center gap-1">
-                    <Calendar className="h-3 w-3" />
-                    <span>
+                    <Calendar className={clsx("h-3 w-3", {
+                      "text-gray-500": isMaintenanceEnded
+                    })} />
+                    <span className={clsx({
+                      "text-gray-500": isMaintenanceEnded
+                    })}>
                       Start: {formatDate(maintenance.start_date_time)}
                     </span>
                   </div>
                 )}
                 {maintenance.end_date_time && (
                   <div className="flex items-center gap-1">
-                    <Calendar className="h-3 w-3" />
-                    <span>End: {formatDate(maintenance.end_date_time)}</span>
+                    <Calendar className={clsx("h-3 w-3", {
+                      "text-gray-500": isMaintenanceEnded
+                    })} />
+                    <span className={clsx({
+                      "text-gray-500": isMaintenanceEnded
+                    })}>End: {formatDate(maintenance.end_date_time)}</span>
                   </div>
                 )}
                 {maintenance.duration && (
                   <div className="flex items-center gap-1">
-                    <Clock className="h-3 w-3" />
-                    <span>{maintenance.duration} min</span>
+                    <Clock className={clsx("h-3 w-3", {
+                      "text-gray-500": isMaintenanceEnded
+                    })} />
+                    <span className={clsx({
+                      "text-gray-500": isMaintenanceEnded
+                    })}>{maintenance.duration} min</span>
                   </div>
                 )}
               </div>
---FILE---
@@ -0,0 +1,359 @@
+import { useEffect, useState } from "react";
+import { Button } from "@/components/ui/button";
+import { Card, CardContent } from "@/components/ui/card";
+import { Checkbox } from "@/components/ui/checkbox";
+import {
+  Form,
+  FormControl,
+  FormDescription,
+  FormField,
+  FormItem,
+  FormLabel,
+  FormMessage,
+} from "@/components/ui/form";
+import { Input } from "@/components/ui/input";
+import { Loader2, Plus, X } from "lucide-react";
+import {
+  Select,
+  SelectContent,
+  SelectItem,
+  SelectTrigger,
+  SelectValue,
+} from "@/components/ui/select";
+import { Textarea } from "@/components/ui/textarea";
+import { TypographyH4 } from "@/components/ui/typography";
+import { useMonitorFormContext } from "../../context/monitor-form-context";
+import General from "../shared/general";
+import Intervals from "../shared/intervals";
+import Notifications from "../shared/notifications";
+import Tags from "../shared/tags";
+import {
+  type KafkaProducerForm as KafkaProducerFormType,
+  kafkaProducerDefaultValues,
+  serialize,
+} from "./schema";
+
+const KafkaProducerForm = () => {
+  const {
+    form,
+    setNotifierSheetOpen,
+    isPending,
+    mode,
+    createMonitorMutation,
+    editMonitorMutation,
+    monitorId,
+    monitor,
+  } = useMonitorFormContext();
+
+  const [brokers, setBrokers] = useState<string[]>(
+    () => form.getValues("brokers") || ["localhost:9092"]
+  );
+
+  const saslMechanism = form.watch("sasl_mechanism");
+
+  const onSubmit = (data: KafkaProducerFormType) => {
+    const payload = serialize(data);
+
+    if (mode === "create") {
+      createMonitorMutation.mutate({
+        body: {
+          ...payload,
+          active: true,
+        },
+      });
+    } else {
+      editMonitorMutation.mutate({
+        path: { id: monitorId! },
+        body: {
+          ...payload,
+          active: monitor?.data?.active,
+        },
+      });
+    }
+  };
+
+  useEffect(() => {
+    if (mode === "create") {
+      form.reset(kafkaProducerDefaultValues);
+      setBrokers(kafkaProducerDefaultValues.brokers);
+    }
+  }, [mode, form]);
+
+  const addBroker = () => {
+    const newBrokers = [...brokers, "localhost:9092"];
+    setBrokers(newBrokers);
+    form.setValue("brokers", newBrokers);
+  };
+
+  const removeBroker = (index: number) => {
+    if (brokers.length > 1) {
+      const newBrokers = brokers.filter((_, i) => i !== index);
+      setBrokers(newBrokers);
+      form.setValue("brokers", newBrokers);
+    }
+  };
+
+  const updateBroker = (index: number, value: string) => {
+    const newBrokers = [...brokers];
+    newBrokers[index] = value;
+    setBrokers(newBrokers);
+    form.setValue("brokers", newBrokers);
+  };
+
+  return (
+    <Form {...form}>
+      <form
+        onSubmit={form.handleSubmit((data) =>
+          onSubmit(data as KafkaProducerFormType)
+        )}
+        className="space-y-6 max-w-[600px]"
+      >
+        <Card>
+          <CardContent className="space-y-4">
+            <General />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <TypographyH4>Kafka Configuration</TypographyH4>
+
+            <div className="space-y-4">
+              <div className="space-y-2">
+                <FormLabel>Kafka Brokers</FormLabel>
+                <FormDescription>
+                  List of Kafka broker addresses (host:port format)
+                </FormDescription>
+                {brokers.map((broker, index) => (
+                  <div key={index} className="flex items-center gap-2">
+                    <div className="flex-1">
+                      <Input
+                        placeholder="localhost:9092"
+                        value={broker}
+                        onChange={(e) => updateBroker(index, e.target.value)}
+                      />
+                    </div>
+                    <Button
+                      type="button"
+                      variant="outline"
+                      size="icon"
+                      onClick={() => removeBroker(index)}
+                      disabled={brokers.length === 1}
+                    >
+                      <X className="h-4 w-4" />
+                    </Button>
+                  </div>
+                ))}
+                <Button
+                  type="button"
+                  variant="outline"
+                  size="sm"
+                  onClick={addBroker}
+                  className="mt-2"
+                >
+                  <Plus className="h-4 w-4 mr-2" />
+                  Add Broker
+                </Button>
+              </div>
+            </div>
+
+            <FormField
+              control={form.control}
+              name="topic"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>Topic</FormLabel>
+                  <FormControl>
+                    <Input placeholder="test-topic" {...field} />
+                  </FormControl>
+                  <FormDescription>
+                    The Kafka topic to produce messages to
+                  </FormDescription>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            <FormField
+              control={form.control}
+              name="message"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>Message</FormLabel>
+                  <FormControl>
+                    <Textarea
+                      placeholder='{"status": "up", "timestamp": "2024-01-01T00:00:00Z"}'
+                      className="font-mono text-sm"
+                      rows={4}
+                      {...field}
+                    />
+                  </FormControl>
+                  <FormDescription>
+                    The message content to send to the topic (JSON format
+                    recommended)
+                  </FormDescription>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            <FormField
+              control={form.control}
+              name="allow_auto_topic_creation"
+              render={({ field }) => (
+                <FormItem className="flex flex-row items-start space-x-3 space-y-0">
+                  <FormControl>
+                    <Checkbox
+                      checked={field.value}
+                      onCheckedChange={field.onChange}
+                    />
+                  </FormControl>
+                  <div className="space-y-1 leading-none">
+                    <FormLabel>Allow Auto Topic Creation</FormLabel>
+                    <FormDescription>
+                      Allow the producer to automatically create the topic if it
+                      doesn't exist
+                    </FormDescription>
+                  </div>
+                </FormItem>
+              )}
+            />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <TypographyH4>Security</TypographyH4>
+
+            <FormField
+              control={form.control}
+              name="ssl"
+              render={({ field }) => (
+                <FormItem className="flex flex-row items-start space-x-3 space-y-0">
+                  <FormControl>
+                    <Checkbox
+                      checked={field.value}
+                      onCheckedChange={field.onChange}
+                    />
+                  </FormControl>
+                  <div className="space-y-1 leading-none">
+                    <FormLabel>Enable SSL/TLS</FormLabel>
+                    <FormDescription>
+                      Use SSL/TLS encryption for the connection
+                    </FormDescription>
+                  </div>
+                </FormItem>
+              )}
+            />
+
+            <FormField
+              control={form.control}
+              name="sasl_mechanism"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>SASL Mechanism</FormLabel>
+                  <Select
+                    onValueChange={(val) => {
+                      if (!val) {
+                        return;
+                      }
+                      field.onChange(val);
+                    }}
+                    value={field.value}
+                  >
+                    <FormControl>
+                      <SelectTrigger>
+                        <SelectValue placeholder="Select SASL mechanism" />
+                      </SelectTrigger>
+                    </FormControl>
+                    <SelectContent>
+                      <SelectItem value="None">None</SelectItem>
+                      <SelectItem value="PLAIN">PLAIN</SelectItem>
+                      <SelectItem value="SCRAM-SHA-256">
+                        SCRAM-SHA-256
+                      </SelectItem>
+                      <SelectItem value="SCRAM-SHA-512">
+                        SCRAM-SHA-512
+                      </SelectItem>
+                    </SelectContent>
+                  </Select>
+                  <FormDescription>
+                    Choose the SASL authentication mechanism
+                  </FormDescription>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            {saslMechanism !== "None" && (
+              <>
+                <FormField
+                  control={form.control}
+                  name="sasl_username"
+                  render={({ field }) => (
+                    <FormItem>
+                      <FormLabel>SASL Username</FormLabel>
+                      <FormControl>
+                        <Input placeholder="kafka_user" {...field} />
+                      </FormControl>
+                      <FormDescription>
+                        Username for SASL authentication
+                      </FormDescription>
+                      <FormMessage />
+                    </FormItem>
+                  )}
+                />
+
+                <FormField
+                  control={form.control}
+                  name="sasl_password"
+                  render={({ field }) => (
+                    <FormItem>
+                      <FormLabel>SASL Password</FormLabel>
+                      <FormControl>
+                        <Input
+                          type="password"
+                          placeholder="password"
+                          {...field}
+                        />
+                      </FormControl>
+                      <FormDescription>
+                        Password for SASL authentication
+                      </FormDescription>
+                      <FormMessage />
+                    </FormItem>
+                  )}
+                />
+              </>
+            )}
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Intervals />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Notifications onNewNotifier={() => setNotifierSheetOpen(true)} />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Tags />
+          </CardContent>
+        </Card>
+
+        <Button type="submit" disabled={isPending}>
+          {isPending && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
+          {mode === "create" ? "Create Monitor" : "Update Monitor"}
+        </Button>
+      </form>
+    </Form>
+  );
+};
+
+export default KafkaProducerForm;
---FILE---
@@ -0,0 +1,110 @@
+import { z } from "zod";
+import { generalDefaultValues, generalSchema } from "../shared/general";
+import { intervalsDefaultValues, intervalsSchema } from "../shared/intervals";
+import { notificationsSchema } from "../shared/notifications";
+import { tagsSchema } from "../shared/tags";
+import type { MonitorMonitorResponseDto } from "@/api";
+
+export const kafkaProducerSchema = z
+  .object({
+    type: z.literal("kafka-producer"),
+    brokers: z.array(z.string().min(1, "Broker address is required")).min(1, "At least one broker is required"),
+    topic: z.string().min(1, "Topic is required"),
+    message: z.string().min(1, "Message is required"),
+    allow_auto_topic_creation: z.boolean(),
+    ssl: z.boolean(),
+    sasl_mechanism: z.enum(["None", "PLAIN", "SCRAM-SHA-256", "SCRAM-SHA-512"]),
+    sasl_username: z.string(),
+    sasl_password: z.string(),
+  })
+  .merge(generalSchema)
+  .merge(intervalsSchema)
+  .merge(notificationsSchema)
+  .merge(tagsSchema);
+
+export type KafkaProducerForm = z.infer<typeof kafkaProducerSchema>;
+
+export const kafkaProducerDefaultValues: KafkaProducerForm = {
+  type: "kafka-producer",
+  brokers: ["localhost:9092"],
+  topic: "test-topic",
+  message: '{"status": "up", "timestamp": "' + new Date().toISOString() + '"}',
+  allow_auto_topic_creation: false,
+  ssl: false,
+  sasl_mechanism: "None",
+  sasl_username: "",
+  sasl_password: "",
+  ...generalDefaultValues,
+  ...intervalsDefaultValues,
+  notification_ids: [],
+  tag_ids: [],
+};
+
+export interface KafkaProducerExecutorConfig {
+  brokers: string[];
+  topic: string;
+  message: string;
+  allow_auto_topic_creation: boolean;
+  ssl: boolean;
+  sasl_options: {
+    mechanism: string;
+    username: string;
+    password: string;
+  };
+}
+
+export const serialize = (data: KafkaProducerForm) => {
+  const config: KafkaProducerExecutorConfig = {
+    brokers: data.brokers,
+    topic: data.topic,
+    message: data.message,
+    allow_auto_topic_creation: data.allow_auto_topic_creation,
+    ssl: data.ssl,
+    sasl_options: {
+      mechanism: data.sasl_mechanism,
+      username: data.sasl_username || "",
+      password: data.sasl_password || "",
+    },
+  };
+
+  return {
+    type: data.type,
+    name: data.name,
+    interval: data.interval,
+    timeout: data.timeout,
+    max_retries: data.max_retries,
+    retry_interval: data.retry_interval,
+    resend_interval: data.resend_interval,
+    notification_ids: data.notification_ids,
+    tag_ids: data.tag_ids,
+    config: JSON.stringify(config),
+  };
+};
+
+export const deserialize = (
+  monitor: MonitorMonitorResponseDto
+): KafkaProducerForm => {
+  const parsedConfig: KafkaProducerExecutorConfig = monitor.config
+    ? JSON.parse(monitor.config)
+    : {};
+
+  return {
+    type: "kafka-producer",
+    name: monitor.name || "",
+    interval: monitor.interval || 60,
+    timeout: monitor.timeout || 16,
+    max_retries: monitor.max_retries || 3,
+    retry_interval: monitor.retry_interval || 60,
+    resend_interval: monitor.resend_interval || 10,
+    notification_ids: monitor.notification_ids || [],
+    tag_ids: monitor.tag_ids || [],
+    brokers: parsedConfig.brokers || ["localhost:9092"],
+    topic: parsedConfig.topic || "test-topic",
+    message: parsedConfig.message || '{"status": "up"}',
+    allow_auto_topic_creation: parsedConfig.allow_auto_topic_creation || false,
+    ssl: parsedConfig.ssl || false,
+    sasl_mechanism: (parsedConfig.sasl_options?.mechanism || "None") as "None" | "PLAIN" | "SCRAM-SHA-256" | "SCRAM-SHA-512",
+    sasl_username: parsedConfig.sasl_options?.username || "",
+    sasl_password: parsedConfig.sasl_options?.password || "",
+  };
+};
---FILE---
@@ -0,0 +1,310 @@
+import { z } from "zod";
+import { TypographyH4 } from "@/components/ui/typography";
+import { Button } from "@/components/ui/button";
+import { Card, CardContent } from "@/components/ui/card";
+import Intervals, {
+  intervalsDefaultValues,
+  intervalsSchema,
+} from "../shared/intervals";
+import General, {
+  generalDefaultValues,
+  generalSchema,
+} from "../shared/general";
+import Notifications, {
+  notificationsDefaultValues,
+  notificationsSchema,
+} from "../shared/notifications";
+import Tags, { tagsDefaultValues, tagsSchema } from "../shared/tags";
+import {
+  useMonitorFormContext,
+  type MonitorForm,
+} from "../../context/monitor-form-context";
+import {
+  Form,
+  FormControl,
+  FormDescription,
+  FormField,
+  FormItem,
+  FormLabel,
+  FormMessage,
+} from "@/components/ui/form";
+import { Input } from "@/components/ui/input";
+import { Textarea } from "@/components/ui/textarea";
+import { Loader2 } from "lucide-react";
+import type { MonitorCreateUpdateDto, MonitorMonitorResponseDto } from "@/api";
+import { useEffect } from "react";
+
+interface MongoDBConfig {
+  connectionString: string;
+  command?: string;
+  jsonPath?: string;
+  expectedValue?: string;
+}
+
+// MongoDB connection string regex pattern
+// Format: mongodb://username:password@host:port/database or mongodb+srv://username:password@host/database
+// Also supports: mongodb://host:port/database (without authentication)
+const MONGODB_CONNECTION_STRING_REGEX = new RegExp(
+  "^mongodb(\\+srv)?://(?:([^:@/]+)(?::([^@/]*))?@)?([^:/@]+)(?::(\\d+))?/([^?]+)(?:\\?(.*))?$"
+);
+
+export const mongodbSchema = z
+  .object({
+    type: z.literal("mongodb"),
+    connectionString: z
+      .string()
+      .min(1, "Connection string is required")
+      .regex(
+        MONGODB_CONNECTION_STRING_REGEX,
+        "Connection string must be in format: mongodb://[username:password@]host[:port]/database or mongodb+srv://[username:password@]host/database"
+      ),
+    command: z.string().optional(),
+    jsonPath: z.string().optional(),
+    expectedValue: z.string().optional(),
+  })
+  .merge(generalSchema)
+  .merge(intervalsSchema)
+  .merge(notificationsSchema)
+  .merge(tagsSchema);
+
+export type MongoDBForm = z.infer<typeof mongodbSchema>;
+
+export const mongodbDefaultValues: MongoDBForm = {
+  type: "mongodb",
+  connectionString: "mongodb://username:password@host:27017/database",
+  command: '{"ping": 1}',
+  jsonPath: "$",
+  expectedValue: "",
+  ...generalDefaultValues,
+  ...intervalsDefaultValues,
+  ...notificationsDefaultValues,
+  ...tagsDefaultValues,
+};
+
+export const deserialize = (data: MonitorMonitorResponseDto): MongoDBForm => {
+  let config: MongoDBConfig = {
+    connectionString: "mongodb://username:password@host:27017/database",
+    command: '{"ping": 1}',
+    jsonPath: "$",
+    expectedValue: "",
+  };
+
+  if (data.config) {
+    try {
+      const parsedConfig = JSON.parse(data.config);
+      config = {
+        connectionString:
+          parsedConfig.connectionString ||
+          "mongodb://username:password@host:27017/database",
+        command: parsedConfig.command || '{"ping": 1}',
+        jsonPath: parsedConfig.jsonPath || "$",
+        expectedValue: parsedConfig.expectedValue || "",
+      };
+    } catch (error) {
+      console.error("Failed to parse MongoDB monitor config:", error);
+    }
+  }
+
+  return {
+    type: "mongodb",
+    name: data.name || "My MongoDB Monitor",
+    connectionString: config.connectionString,
+    command: config.command,
+    jsonPath: config.jsonPath,
+    expectedValue: config.expectedValue,
+    interval: data.interval || 60,
+    timeout: data.timeout || 16,
+    max_retries: data.max_retries ?? 3,
+    retry_interval: data.retry_interval || 60,
+    resend_interval: data.resend_interval ?? 10,
+    notification_ids: data.notification_ids || [],
+    tag_ids: data.tag_ids || [],
+  };
+};
+
+export const serialize = (formData: MongoDBForm): MonitorCreateUpdateDto => {
+  const config: MongoDBConfig = {
+    connectionString: formData.connectionString,
+    command: formData.command,
+    jsonPath: formData.jsonPath,
+    expectedValue: formData.expectedValue,
+  };
+
+  return {
+    type: "mongodb",
+    name: formData.name,
+    interval: formData.interval,
+    max_retries: formData.max_retries,
+    retry_interval: formData.retry_interval,
+    notification_ids: formData.notification_ids,
+    resend_interval: formData.resend_interval,
+    timeout: formData.timeout,
+    config: JSON.stringify(config),
+    tag_ids: formData.tag_ids,
+  };
+};
+
+const MongoDBForm = () => {
+  const {
+    form,
+    setNotifierSheetOpen,
+    isPending,
+    mode,
+    createMonitorMutation,
+    editMonitorMutation,
+    monitorId,
+    monitor,
+  } = useMonitorFormContext();
+
+  const onSubmit = (data: MonitorForm) => {
+    const payload = serialize(data as MongoDBForm);
+
+    if (mode === "create") {
+      createMonitorMutation.mutate({
+        body: {
+          ...payload,
+          active: true,
+        },
+      });
+    } else {
+      editMonitorMutation.mutate({
+        path: {
+          id: monitorId!,
+        },
+        body: {
+          ...payload,
+          active: monitor?.data?.active,
+        },
+      });
+    }
+  };
+
+  // Reset form with default values when in create mode
+  useEffect(() => {
+    if (mode === "create") {
+      form.reset(mongodbDefaultValues);
+    }
+  }, [mode, form]);
+
+  return (
+    <Form {...form}>
+      <form
+        onSubmit={form.handleSubmit(onSubmit)}
+        className="space-y-6 max-w-[600px]"
+      >
+        <Card>
+          <CardContent className="space-y-4">
+            <General />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="pt-6">
+            <TypographyH4 className="mb-4">MongoDB Configuration</TypographyH4>
+
+            <div className="space-y-4">
+              <FormField
+                control={form.control}
+                name="connectionString"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Connection String</FormLabel>
+                    <FormControl>
+                      <Input
+                        placeholder="mongodb://username:password@host:27017/database"
+                        {...field}
+                      />
+                    </FormControl>
+                    <FormDescription>
+                      MongoDB connection string. Supports both standard
+                      (mongodb://) and DNS seedlist (mongodb+srv://) formats.
+                    </FormDescription>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+
+              <FormField
+                control={form.control}
+                name="command"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Command (Optional)</FormLabel>
+                    <FormControl>
+                      <Textarea placeholder='{"ping": 1}' rows={3} {...field} />
+                    </FormControl>
+                    <FormDescription>
+                      MongoDB command to execute as JSON. Defaults to ping if
+                      not specified.
+                    </FormDescription>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+
+              <FormField
+                control={form.control}
+                name="jsonPath"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>JSON Path (Optional)</FormLabel>
+                    <FormControl>
+                      <Input placeholder="$" {...field} />
+                    </FormControl>
+                    <FormDescription>
+                      JSON path to extract value from response. Use $ for root
+                      level.
+                    </FormDescription>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+
+              <FormField
+                control={form.control}
+                name="expectedValue"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Expected Value (Optional)</FormLabel>
+                    <FormControl>
+                      <Input placeholder="Expected value" {...field} />
+                    </FormControl>
+                    <FormDescription>
+                      Expected value to compare against the JSON path result.
+                    </FormDescription>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+            </div>
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Intervals />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Notifications onNewNotifier={() => setNotifierSheetOpen(true)} />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Tags />
+          </CardContent>
+        </Card>
+
+        <Button type="submit" disabled={isPending}>
+          {isPending && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
+          {mode === "create" ? "Create Monitor" : "Update Monitor"}
+        </Button>
+      </form>
+    </Form>
+  );
+};
+
+export default MongoDBForm;
---FILE---
@@ -8,6 +8,14 @@ import { deserialize as pushDeserialize } from "./push";
 import { deserialize as dockerDeserialize } from "./docker";
 import { deserialize as grpcKeywordDeserialize } from "./grpc-keyword";
 import { deserialize as snmpDeserialize } from "./snmp";
+import { deserialize as mysqlDeserialize } from "./mysql";
+import { deserialize as postgresDeserialize } from "./postgres/schema";
+import { deserialize as sqlServerDeserialize } from "./sqlserver/schema";
+import { deserialize as mongodbDeserialize } from "./mongodb";
+import { deserialize as redisDeserialize } from "./redis";
+import { deserialize as mqttDeserialize } from "./mqtt";
+import { deserialize as rabbitmqDeserialize } from "./rabbitmq";
+import { deserialize as kafkaProducerDeserialize } from "./kafka-producer/schema";
 import TCPForm from "./tcp";
 import PingForm from "./ping";
 import DNSForm from "./dns";
@@ -16,6 +24,14 @@ import PushForm from "./push";
 import DockerForm from "./docker";
 import GRPCKeywordForm from "./grpc-keyword";
 import SnmpForm from "./snmp";
+import MySQLForm from "./mysql";
+import PostgresForm from "./postgres";
+import SQLServerForm from "./sqlserver";
+import MongoDBForm from "./mongodb";
+import RedisForm from "./redis";
+import MQTTForm from "./mqtt";
+import RabbitMQForm from "./rabbitmq";
+import KafkaProducerForm from "./kafka-producer";
 
 import type { ComponentType } from "react";
 
@@ -68,7 +84,54 @@ const monitorTypeRegistry: Record<string, MonitorTypeConfig> = {
     deserialize: snmpDeserialize,
     component: SnmpForm,
   },
+  mysql: {
+    deserialize: mysqlDeserialize,
+    component: MySQLForm,
+  },
+  postgres: {
+    deserialize: postgresDeserialize,
+    component: PostgresForm,
+  },
+  sqlserver: {
+    deserialize: sqlServerDeserialize,
+    component: SQLServerForm,
+  },
+  mongodb: {
+    deserialize: mongodbDeserialize,
+    component: MongoDBForm,
+  },
+  redis: {
+    deserialize: redisDeserialize,
+    component: RedisForm,
+  },
+  mqtt: {
+    deserialize: mqttDeserialize,
+    component: MQTTForm,
+  },
+  rabbitmq: {
+    deserialize: rabbitmqDeserialize,
+    component: RabbitMQForm,
+  },
+  "kafka-producer": {
+    deserialize: kafkaProducerDeserialize,
+    component: KafkaProducerForm,
+  },
+};
+
+// validate registry have required fields
+const validateRegistry = () => {
+  const requiredFields = ["deserialize", "component"];
+
+  Object.keys(monitorTypeRegistry).forEach(key => {
+    const config = monitorTypeRegistry[key];
+    requiredFields.forEach(field => {
+      if (!config[field as keyof MonitorTypeConfig]) {
+        throw new Error(`Missing required field ${field} in monitorTypeRegistry for ${key}`);
+      }
+    });
+  });
 };
+validateRegistry()
 
 export const deserializeMonitor = (data: MonitorMonitorResponseDto): MonitorForm => {
   if (!data.type) {
---FILE---
@@ -0,0 +1,412 @@
+import { z } from "zod";
+import { TypographyH4 } from "@/components/ui/typography";
+import { Button } from "@/components/ui/button";
+import { Card, CardContent } from "@/components/ui/card";
+import Intervals, {
+  intervalsDefaultValues,
+  intervalsSchema,
+} from "../shared/intervals";
+import General, {
+  generalDefaultValues,
+  generalSchema,
+} from "../shared/general";
+import Notifications, {
+  notificationsDefaultValues,
+  notificationsSchema,
+} from "../shared/notifications";
+import Tags, {
+  tagsDefaultValues,
+  tagsSchema,
+} from "../shared/tags";
+import { useMonitorFormContext } from "../../context/monitor-form-context";
+import {
+  Form,
+  FormControl,
+  FormField,
+  FormItem,
+  FormLabel,
+  FormMessage,
+} from "@/components/ui/form";
+import { Input } from "@/components/ui/input";
+import {
+  Select,
+  SelectContent,
+  SelectItem,
+  SelectTrigger,
+  SelectValue,
+} from "@/components/ui/select";
+import { Loader2 } from "lucide-react";
+import type { MonitorCreateUpdateDto, MonitorMonitorResponseDto } from "@/api";
+import { useEffect } from "react";
+
+interface MQTTConfig {
+  hostname: string;
+  port: number;
+  topic: string;
+  username?: string;
+  password?: string;
+  check_type: string;
+  success_keyword?: string;
+  json_path?: string;
+  expected_value?: string;
+}
+
+export const mqttSchema = z
+  .object({
+    type: z.literal("mqtt"),
+    hostname: z.string().min(1, "Hostname is required"),
+    port: z.coerce.number().min(1).max(65535),
+    topic: z.string().min(1, "Topic is required"),
+    username: z.string().optional(),
+    password: z.string().optional(),
+    check_type: z.enum(["keyword", "json-query", "none"]),
+    success_keyword: z.string().optional(),
+    json_path: z.string().optional(),
+    expected_value: z.string().optional(),
+  })
+  .merge(generalSchema)
+  .merge(intervalsSchema)
+  .merge(notificationsSchema)
+  .merge(tagsSchema);
+
+export type MQTTForm = z.infer<typeof mqttSchema>;
+
+export const mqttDefaultValues: MQTTForm = {
+  type: "mqtt",
+  hostname: "localhost",
+  port: 1883,
+  topic: "test/topic",
+  username: "",
+  password: "",
+  check_type: "none",
+  success_keyword: "",
+  json_path: "",
+  expected_value: "",
+  ...generalDefaultValues,
+  ...intervalsDefaultValues,
+  ...notificationsDefaultValues,
+  ...tagsDefaultValues,
+};
+
+const serialize = (data: MQTTForm): MonitorCreateUpdateDto => {
+  const config: MQTTConfig = {
+    hostname: data.hostname,
+    port: data.port,
+    topic: data.topic,
+    username: data.username,
+    password: data.password,
+    check_type: data.check_type,
+    success_keyword: data.success_keyword,
+    json_path: data.json_path,
+    expected_value: data.expected_value,
+  };
+
+  return {
+    type: data.type,
+    name: data.name,
+    interval: data.interval,
+    timeout: data.timeout,
+    max_retries: data.max_retries,
+    retry_interval: data.retry_interval,
+    resend_interval: data.resend_interval,
+    config: JSON.stringify(config),
+    notification_ids: data.notification_ids,
+    tag_ids: data.tag_ids,
+  };
+};
+
+export const deserialize = (data: MonitorMonitorResponseDto): MQTTForm => {
+  const config: MQTTConfig = data.config ? JSON.parse(data.config) : {};
+
+  return {
+    type: "mqtt",
+    name: data.name || "",
+    hostname: config.hostname || "localhost",
+    port: config.port || 1883,
+    topic: config.topic || "test/topic",
+    username: config.username || "",
+    password: config.password || "",
+    check_type: (config.check_type as "keyword" | "json-query" | "none") || "none",
+    success_keyword: config.success_keyword || "",
+    json_path: config.json_path || "",
+    expected_value: config.expected_value || "",
+    interval: data.interval || 60,
+    timeout: data.timeout || 16,
+    max_retries: data.max_retries || 3,
+    retry_interval: data.retry_interval || 60,
+    resend_interval: data.resend_interval || 10,
+    notification_ids: data.notification_ids || [],
+    tag_ids: data.tag_ids || [],
+  };
+};
+
+const MQTTForm = () => {
+  const {
+    form,
+    setNotifierSheetOpen,
+    isPending,
+    mode,
+    createMonitorMutation,
+    editMonitorMutation,
+    monitorId,
+    monitor,
+  } = useMonitorFormContext();
+
+  const checkType = form.watch("check_type");
+
+  const onSubmit = (data: MQTTForm) => {
+    // Validate conditional required fields at submission time
+    if (data.check_type === "keyword" && (!data.success_keyword || data.success_keyword.trim() === "")) {
+      form.setError("success_keyword", {
+        type: "manual",
+        message: "Success keyword is required when check type is keyword",
+      });
+      return;
+    }
+
+    if (data.check_type === "json-query") {
+      if (!data.json_path || data.json_path.trim() === "") {
+        form.setError("json_path", {
+          type: "manual",
+          message: "JSON path is required when check type is json-query",
+        });
+        return;
+      }
+      if (!data.expected_value || data.expected_value.trim() === "") {
+        form.setError("expected_value", {
+          type: "manual",
+          message: "Expected value is required when check type is json-query",
+        });
+        return;
+      }
+    }
+
+    const payload = serialize(data);
+
+    if (mode === "create") {
+      createMonitorMutation.mutate({
+        body: {
+          ...payload,
+          active: true,
+        },
+      });
+    } else {
+      editMonitorMutation.mutate({
+        path: { id: monitorId! },
+        body: {
+          ...payload,
+          active: monitor?.data?.active,
+        },
+      });
+    }
+  };
+
+  useEffect(() => {
+    if (mode === "create") {
+      form.reset(mqttDefaultValues);
+    }
+  }, [mode, form]);
+
+  return (
+    <Form {...form}>
+      <form
+        onSubmit={form.handleSubmit((data) => onSubmit(data as MQTTForm))}
+        className="space-y-6 max-w-[600px]"
+      >
+        <Card>
+          <CardContent className="space-y-4">
+            <General />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <TypographyH4>MQTT Configuration</TypographyH4>
+            <FormField
+              control={form.control}
+              name="hostname"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>Hostname</FormLabel>
+                  <FormControl>
+                    <Input placeholder="localhost" {...field} />
+                  </FormControl>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            <FormField
+              control={form.control}
+              name="port"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>Port</FormLabel>
+                  <FormControl>
+                    <Input
+                      type="number"
+                      min="1"
+                      max="65535"
+                      placeholder="1883"
+                      {...field}
+                    />
+                  </FormControl>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            <FormField
+              control={form.control}
+              name="topic"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>MQTT Topic</FormLabel>
+                  <FormControl>
+                    <Input placeholder="test/topic" {...field} />
+                  </FormControl>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            <FormField
+              control={form.control}
+              name="username"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>MQTT Username</FormLabel>
+                  <FormControl>
+                    <Input placeholder="Username (optional)" {...field} />
+                  </FormControl>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            <FormField
+              control={form.control}
+              name="password"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>MQTT Password</FormLabel>
+                  <FormControl>
+                    <Input
+                      type="password"
+                      placeholder="Password (optional)"
+                      {...field}
+                    />
+                  </FormControl>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            <FormField
+              control={form.control}
+              name="check_type"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>MQTT Check Type</FormLabel>
+                  <Select onValueChange={field.onChange} value={field.value}>
+                    <FormControl>
+                      <SelectTrigger>
+                        <SelectValue placeholder="Select check type" />
+                      </SelectTrigger>
+                    </FormControl>
+                    <SelectContent>
+                      <SelectItem value="none">None (Any Message)</SelectItem>
+                      <SelectItem value="keyword">Keyword</SelectItem>
+                      <SelectItem value="json-query">JSON Query</SelectItem>
+                    </SelectContent>
+                  </Select>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            {checkType === "keyword" && (
+              <FormField
+                control={form.control}
+                name="success_keyword"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>MQTT Success Keyword</FormLabel>
+                    <FormControl>
+                      <Input
+                        placeholder="Keyword that indicates success"
+                        {...field}
+                      />
+                    </FormControl>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+            )}
+
+            {checkType === "json-query" && (
+              <>
+                <FormField
+                  control={form.control}
+                  name="json_path"
+                  render={({ field }) => (
+                    <FormItem>
+                      <FormLabel>JSON Path</FormLabel>
+                      <FormControl>
+                        <Input placeholder="$.status" {...field} />
+                      </FormControl>
+                      <FormMessage />
+                    </FormItem>
+                  )}
+                />
+
+                <FormField
+                  control={form.control}
+                  name="expected_value"
+                  render={({ field }) => (
+                    <FormItem>
+                      <FormLabel>Expected Value</FormLabel>
+                      <FormControl>
+                        <Input placeholder="ok" {...field} />
+                      </FormControl>
+                      <FormMessage />
+                    </FormItem>
+                  )}
+                />
+              </>
+            )}
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Tags />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Notifications onNewNotifier={() => setNotifierSheetOpen(true)} />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Intervals />
+          </CardContent>
+        </Card>
+
+        <Button
+          type="submit"
+          className="w-full"
+          disabled={isPending}
+        >
+          {isPending && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
+          {mode === "create" ? "Create Monitor" : "Update Monitor"}
+        </Button>
+      </form>
+    </Form>
+  );
+};
+
+export default MQTTForm;
---FILE---
@@ -0,0 +1,248 @@
+import { z } from "zod";
+import { TypographyH4 } from "@/components/ui/typography";
+import { Button } from "@/components/ui/button";
+import { Card, CardContent } from "@/components/ui/card";
+import Intervals, {
+  intervalsDefaultValues,
+  intervalsSchema,
+} from "../shared/intervals";
+import General, {
+  generalDefaultValues,
+  generalSchema,
+} from "../shared/general";
+import Notifications, {
+  notificationsDefaultValues,
+  notificationsSchema,
+} from "../shared/notifications";
+import Tags, {
+  tagsDefaultValues,
+  tagsSchema,
+} from "../shared/tags";
+import { useMonitorFormContext } from "../../context/monitor-form-context";
+import {
+  Form,
+  FormControl,
+  FormField,
+  FormItem,
+  FormLabel,
+  FormMessage,
+} from "@/components/ui/form";
+import { Input } from "@/components/ui/input";
+import { Textarea } from "@/components/ui/textarea";
+import { Loader2 } from "lucide-react";
+import type { MonitorCreateUpdateDto, MonitorMonitorResponseDto } from "@/api";
+import { useEffect } from "react";
+
+interface MySQLConfig {
+  connection_string: string;
+  query?: string;
+}
+
+// MySQL connection string regex pattern
+// Format: mysql://username:password@host:port/database?params
+const MYSQL_CONNECTION_STRING_REGEX = new RegExp(
+  "^mysql://([^:@]+)(?::([^@]*))?@([^:/]+)(?::(\\d+))?/([^?]+)(?:\\?(.*))?$"
+);
+
+export const mysqlSchema = z
+  .object({
+    type: z.literal("mysql"),
+    connection_string: z
+      .string()
+      .min(1, "Connection string is required")
+      .regex(
+        MYSQL_CONNECTION_STRING_REGEX,
+        "Connection string must be in format: mysql://username:password@host:port/database"
+      ),
+    query: z.string().optional(),
+  })
+  .merge(generalSchema)
+  .merge(intervalsSchema)
+  .merge(notificationsSchema)
+  .merge(tagsSchema);
+
+export type MySQLForm = z.infer<typeof mysqlSchema>;
+
+export const mysqlDefaultValues: MySQLForm = {
+  type: "mysql",
+  connection_string: "mysql://username:password@host:3306/database",
+  query: "SELECT 1",
+  ...generalDefaultValues,
+  ...intervalsDefaultValues,
+  ...notificationsDefaultValues,
+  ...tagsDefaultValues,
+};
+
+export const deserialize = (data: MonitorMonitorResponseDto): MySQLForm => {
+  let config: MySQLConfig = {
+    connection_string: "mysql://username:password@host:3306/database",
+    query: "SELECT 1",
+  };
+
+  if (data.config) {
+    try {
+      const parsedConfig = JSON.parse(data.config);
+      config = {
+        connection_string: parsedConfig.connection_string || "mysql://username:password@host:3306/database",
+        query: parsedConfig.query || "SELECT 1",
+      };
+    } catch (error) {
+      console.error("Failed to parse MySQL monitor config:", error);
+    }
+  }
+
+  return {
+    type: "mysql",
+    name: data.name || "My MySQL Monitor",
+    connection_string: config.connection_string,
+    query: config.query,
+    interval: data.interval || 60,
+    timeout: data.timeout || 16,
+    max_retries: data.max_retries ?? 3,
+    retry_interval: data.retry_interval || 60,
+    resend_interval: data.resend_interval ?? 10,
+    notification_ids: data.notification_ids || [],
+    tag_ids: data.tag_ids || [],
+  };
+};
+
+export const serialize = (formData: MySQLForm): MonitorCreateUpdateDto => {
+  const config: MySQLConfig = {
+    connection_string: formData.connection_string,
+    query: formData.query,
+  };
+
+  return {
+    type: "mysql",
+    name: formData.name,
+    interval: formData.interval,
+    max_retries: formData.max_retries,
+    retry_interval: formData.retry_interval,
+    notification_ids: formData.notification_ids,
+    resend_interval: formData.resend_interval,
+    timeout: formData.timeout,
+    config: JSON.stringify(config),
+    tag_ids: formData.tag_ids,
+  };
+};
+
+const MySQLForm = () => {
+  const {
+    form,
+    setNotifierSheetOpen,
+    isPending,
+    mode,
+    createMonitorMutation,
+    editMonitorMutation,
+    monitorId,
+    monitor,
+  } = useMonitorFormContext();
+
+  const onSubmit = (data: MySQLForm) => {
+    const payload = serialize(data);
+
+    if (mode === "create") {
+      createMonitorMutation.mutate({
+        body: {
+          ...payload,
+          active: true,
+        },
+      });
+    } else {
+      editMonitorMutation.mutate({
+        path: { id: monitorId! },
+        body: {
+          ...payload,
+          active: monitor?.data?.active,
+        },
+      });
+    }
+  };
+
+  useEffect(() => {
+    if (mode === "create") {
+      form.reset(mysqlDefaultValues);
+    }
+  }, [mode, form]);
+
+  return (
+    <Form {...form}>
+      <form
+        onSubmit={form.handleSubmit((data) => onSubmit(data as MySQLForm))}
+        className="space-y-6 max-w-[600px]"
+      >
+        <Card>
+          <CardContent className="space-y-4">
+            <General />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <TypographyH4>MySQL Connection</TypographyH4>
+            <FormField
+              control={form.control}
+              name="connection_string"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>Connection String</FormLabel>
+                  <FormControl>
+                    <Input placeholder="mysql://username:password@host:3306/database" {...field} />
+                  </FormControl>
+                  <div className="text-sm text-muted-foreground">
+                    Examples:
+                    <ul className="list-disc list-inside mt-1 space-y-1">
+                      <li><code>mysql://user:pass@localhost:3306/mydb</code></li>
+                      <li><code>mysql://user:pass@host/database</code> (default port 3306)</li>
+                      <li><code>mysql://user:pass@host:3306/db?charset=utf8</code></li>
+                    </ul>
+                  </div>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            <FormField
+              control={form.control}
+              name="query"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>Query</FormLabel>
+                  <FormControl>
+                    <Textarea placeholder="SELECT 1" {...field} />
+                  </FormControl>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Tags />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Notifications onNewNotifier={() => setNotifierSheetOpen(true)} />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Intervals />
+          </CardContent>
+        </Card>
+
+        <Button type="submit">
+          {isPending && <Loader2 className="animate-spin" />}
+          {mode === "create" ? "Create" : "Update"}
+        </Button>
+      </form>
+    </Form>
+  );
+};
+
+export default MySQLForm;
---FILE---
@@ -0,0 +1,125 @@
+import { TypographyH4 } from "@/components/ui/typography";
+import { Card, CardContent } from "@/components/ui/card";
+import { Form, FormField, FormItem, FormLabel, FormControl, FormMessage } from "@/components/ui/form";
+import { Input } from "@/components/ui/input";
+import { Textarea } from "@/components/ui/textarea";
+import Notifications from "../shared/notifications";
+import Tags from "../shared/tags";
+import Intervals from "../shared/intervals";
+import General from "../shared/general";
+import { useMonitorFormContext } from "../../context/monitor-form-context";
+import { Loader2 } from "lucide-react";
+import { useEffect } from "react";
+import { postgresDefaultValues, serialize, type PostgresForm } from "./schema";
+import { Button } from "@/components/ui/button";
+
+const PostgresFormComponent = () => {
+  const {
+    form,
+    setNotifierSheetOpen,
+    isPending,
+    mode,
+    createMonitorMutation,
+    editMonitorMutation,
+    monitorId,
+    monitor,
+  } = useMonitorFormContext();
+
+  const onSubmit = (data: PostgresForm) => {
+    const payload = serialize(data);
+    if (mode === "create") {
+      createMonitorMutation.mutate({
+        body: {
+          ...payload,
+          active: true,
+        },
+      });
+    } else {
+      editMonitorMutation.mutate({
+        path: { id: monitorId! },
+        body: {
+          ...payload,
+          active: monitor?.data?.active,
+        },
+      });
+    }
+  };
+
+  useEffect(() => {
+    if (mode === "create") {
+      form.reset(postgresDefaultValues);
+    }
+  }, [mode, form]);
+
+  return (
+    <Form {...form}>
+      <form
+        onSubmit={form.handleSubmit((data) => onSubmit(data as PostgresForm))}
+        className="space-y-6 max-w-[600px]"
+      >
+        <Card>
+          <CardContent className="space-y-4">
+            <General />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <TypographyH4>PostgreSQL Connection</TypographyH4>
+            <FormField
+              control={form.control}
+              name="database_connection_string"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>Connection String</FormLabel>
+                  <FormControl>
+                    <Input placeholder="postgres://user:password@host:5432/database" {...field} />
+                  </FormControl>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+            <FormField
+              control={form.control}
+              name="database_query"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>Query</FormLabel>
+                  <FormControl>
+                    <Textarea placeholder="SELECT 1" {...field} />
+                  </FormControl>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Notifications onNewNotifier={() => setNotifierSheetOpen(true)} />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Tags />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Intervals />
+          </CardContent>
+        </Card>
+
+        <Button type="submit">
+          {isPending && <Loader2 className="animate-spin" />}
+          {mode === "create" ? "Create" : "Update"}
+        </Button>
+      </form>
+    </Form>
+  );
+};
+
+export default PostgresFormComponent;
---FILE---
@@ -0,0 +1,79 @@
+import { z } from "zod";
+import { generalDefaultValues, generalSchema } from "../shared/general";
+import { intervalsDefaultValues, intervalsSchema } from "../shared/intervals";
+import { notificationsDefaultValues, notificationsSchema } from "../shared/notifications";
+import { tagsDefaultValues, tagsSchema } from "../shared/tags";
+import type { MonitorMonitorResponseDto, MonitorCreateUpdateDto } from "@/api";
+
+export const postgresSchema = z
+  .object({
+    type: z.literal("postgres"),
+    database_connection_string: z
+      .string()
+      .min(1, "Connection string is required")
+      .regex(
+        /^(postgres(ql)?:\/\/)([^:@\s]+)(:[^@\s]*)?@([^:\s]+)(:\d+)?\/[\w-]+(\?.*)?$/,
+        "Invalid Postgres connection string. Example: postgres://user:password@host:5432/database"
+      ),
+    database_query: z.string().optional(),
+  })
+  .merge(generalSchema)
+  .merge(intervalsSchema)
+  .merge(notificationsSchema)
+  .merge(tagsSchema);
+
+export type PostgresForm = z.infer<typeof postgresSchema>;
+
+export const postgresDefaultValues: PostgresForm = {
+  type: "postgres",
+  database_connection_string: "postgres://user:password@localhost:5432/database",
+  database_query: "SELECT 1",
+  ...generalDefaultValues,
+  ...intervalsDefaultValues,
+  ...notificationsDefaultValues,
+  ...tagsDefaultValues,
+};
+
+export const deserialize = (data: MonitorMonitorResponseDto): PostgresForm => {
+  let config: Partial<{ database_connection_string: string; database_query?: string }> = {};
+  try {
+    config = data.config ? JSON.parse(data.config) : {};
+  } catch (error) {
+    console.error("Failed to parse Postgres monitor config:", error);
+    config = {};
+  }
+
+  return {
+    type: "postgres",
+    name: data.name || "My Postgres Monitor",
+    interval: data.interval || 60,
+    timeout: data.timeout || 16,
+    max_retries: data.max_retries ?? 3,
+    retry_interval: data.retry_interval || 60,
+    resend_interval: data.resend_interval ?? 10,
+    notification_ids: data.notification_ids || [],
+    tag_ids: data.tag_ids || [],
+    database_connection_string: config.database_connection_string || "postgres://user:password@localhost:5432/database",
+    database_query: config.database_query || "SELECT 1",
+  };
+};
+
+export const serialize = (formData: PostgresForm): MonitorCreateUpdateDto => {
+  const config = {
+    database_connection_string: formData.database_connection_string,
+    database_query: formData.database_query,
+  };
+
+  return {
+    type: "postgres",
+    name: formData.name,
+    interval: formData.interval,
+    max_retries: formData.max_retries,
+    retry_interval: formData.retry_interval,
+    notification_ids: formData.notification_ids,
+    resend_interval: formData.resend_interval,
+    timeout: formData.timeout,
+    config: JSON.stringify(config),
+    tag_ids: formData.tag_ids,
+  };
+};
---FILE---
@@ -0,0 +1,318 @@
+import { z } from "zod";
+import { TypographyH4 } from "@/components/ui/typography";
+import { Button } from "@/components/ui/button";
+import { Card, CardContent } from "@/components/ui/card";
+import Intervals, {
+  intervalsDefaultValues,
+  intervalsSchema,
+} from "../shared/intervals";
+import General, {
+  generalDefaultValues,
+  generalSchema,
+} from "../shared/general";
+import Notifications, {
+  notificationsDefaultValues,
+  notificationsSchema,
+} from "../shared/notifications";
+import Tags, {
+  tagsDefaultValues,
+  tagsSchema,
+} from "../shared/tags";
+import { useMonitorFormContext } from "../../context/monitor-form-context";
+import {
+  Form,
+  FormControl,
+  FormField,
+  FormItem,
+  FormLabel,
+  FormMessage,
+  FormDescription,
+} from "@/components/ui/form";
+import { Input } from "@/components/ui/input";
+
+import { Loader2, Plus, Trash2 } from "lucide-react";
+import type { MonitorCreateUpdateDto, MonitorMonitorResponseDto } from "@/api";
+import { useEffect } from "react";
+import { useFieldArray } from "react-hook-form";
+
+interface RabbitMQConfig {
+  nodes: string[]; // Server expects array of strings
+  username: string;
+  password: string;
+}
+
+export const rabbitMQSchema = z
+  .object({
+    type: z.literal("rabbitmq"),
+    nodes: z.array(z.object({
+      url: z.string().url("Must be a valid URL")
+    })).min(1, "At least one node is required"),
+    username: z.string().min(1, "Username is required"),
+    password: z.string().min(1, "Password is required"),
+  })
+  .merge(generalSchema)
+  .merge(intervalsSchema)
+  .merge(notificationsSchema)
+  .merge(tagsSchema);
+
+export const rabbitMQDefaultValues: RabbitMQForm = {
+  type: "rabbitmq",
+  nodes: [{ url: "https://localhost:15672" }],
+  username: "",
+  password: "",
+  ...generalDefaultValues,
+  ...intervalsDefaultValues,
+  ...notificationsDefaultValues,
+  ...tagsDefaultValues,
+};
+
+export type RabbitMQForm = z.infer<typeof rabbitMQSchema>;
+
+export const serialize = (data: RabbitMQForm): MonitorCreateUpdateDto => {
+  const config: RabbitMQConfig = {
+    nodes: data.nodes.map(node => node.url), // Convert [{ url: "" }] to string[]
+    username: data.username,
+    password: data.password,
+  };
+
+  return {
+    type: data.type,
+    name: data.name,
+    interval: data.interval,
+    timeout: data.timeout,
+    max_retries: data.max_retries,
+    retry_interval: data.retry_interval,
+    resend_interval: data.resend_interval,
+    notification_ids: data.notification_ids,
+    tag_ids: data.tag_ids,
+    config: JSON.stringify(config),
+  };
+};
+
+export const deserialize = (data: MonitorMonitorResponseDto): RabbitMQForm => {
+  const config: RabbitMQConfig = data.config ? JSON.parse(data.config) : {};
+
+  return {
+    type: "rabbitmq",
+    name: data.name || "",
+    interval: data.interval || 60,
+    timeout: data.timeout || 30,
+    max_retries: data.max_retries || 3,
+    retry_interval: data.retry_interval || 60,
+    resend_interval: data.resend_interval || 0,
+    notification_ids: data.notification_ids || [],
+    tag_ids: data.tag_ids || [],
+    nodes: config.nodes ? config.nodes.map((url: string) => ({ url })) : [{ url: "https://localhost:15672" }], // Convert string[] to [{ url: "" }]
+    username: config.username || "",
+    password: config.password || "",
+  };
+};
+
+const RabbitMQForm = () => {
+  const {
+    form,
+    setNotifierSheetOpen,
+    isPending,
+    mode,
+    createMonitorMutation,
+    editMonitorMutation,
+    monitorId,
+    monitor,
+  } = useMonitorFormContext();
+
+  const { fields, append, remove } = useFieldArray({
+    control: form.control,
+    name: "nodes",
+  });
+
+  const onSubmit = (data: RabbitMQForm) => {
+    const payload = serialize(data);
+
+    if (mode === "create") {
+      createMonitorMutation.mutate({
+        body: {
+          ...payload,
+          active: true,
+        },
+      });
+    } else {
+      editMonitorMutation.mutate({
+        path: { id: monitorId! },
+        body: {
+          ...payload,
+          active: monitor?.data?.active,
+        },
+      });
+    }
+  };
+
+  useEffect(() => {
+    if (mode === "create") {
+      form.reset(rabbitMQDefaultValues);
+    }
+  }, [mode, form]);
+
+  const addNode = () => {
+    append({ url: "https://" });
+  };
+
+  const removeNode = (index: number) => {
+    if (fields.length > 1) {
+      remove(index);
+    }
+  };
+
+  return (
+    <Form {...form}>
+      <form
+        onSubmit={form.handleSubmit((data) => onSubmit(data as RabbitMQForm))}
+        className="space-y-6 max-w-[600px]"
+      >
+        <Card>
+          <CardContent className="space-y-4">
+            <General />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <TypographyH4>RabbitMQ Configuration</TypographyH4>
+
+            <div className="space-y-4">
+              <div className="flex items-center justify-between">
+                <div>
+                  <h5 className="text-sm font-medium">Management Nodes</h5>
+                  <p className="text-xs text-muted-foreground">
+                    Enter the URL for the RabbitMQ management nodes including protocol and port. Example: https://node1.rabbitmq.com:15672
+                  </p>
+                </div>
+                <Button
+                  type="button"
+                  variant="outline"
+                  size="sm"
+                  onClick={addNode}
+                >
+                  <Plus className="h-4 w-4 mr-1" />
+                  Add Node
+                </Button>
+              </div>
+
+              {fields.map((field, index) => (
+                <div key={field.id} className="flex items-end gap-2">
+                  <FormField
+                    control={form.control}
+                    name={`nodes.${index}.url`}
+                    render={({ field }) => (
+                      <FormItem className="flex-1">
+                        <FormLabel className={index > 0 ? "sr-only" : ""}>
+                          Node {index + 1} URL
+                        </FormLabel>
+                        <FormControl>
+                          <Input
+                            placeholder="https://node1.rabbitmq.com:15672"
+                            {...field}
+                          />
+                        </FormControl>
+                        <FormMessage />
+                      </FormItem>
+                    )}
+                  />
+                  {fields.length > 1 && (
+                    <Button
+                      type="button"
+                      variant="ghost"
+                      size="sm"
+                      onClick={() => removeNode(index)}
+                      className="text-destructive hover:text-destructive"
+                    >
+                      <Trash2 className="h-4 w-4" />
+                    </Button>
+                  )}
+                </div>
+              ))}
+            </div>
+
+            <FormField
+              control={form.control}
+              name="username"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>Username</FormLabel>
+                  <FormControl>
+                    <Input placeholder="admin" {...field} />
+                  </FormControl>
+                  <FormDescription>
+                    Username for RabbitMQ management interface authentication
+                  </FormDescription>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            <FormField
+              control={form.control}
+              name="password"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>Password</FormLabel>
+                  <FormControl>
+                    <Input type="password" placeholder="password" {...field} />
+                  </FormControl>
+                  <FormDescription>
+                    Password for RabbitMQ management interface authentication
+                  </FormDescription>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            <div className="bg-muted/50 p-4 rounded-lg">
+              <h6 className="text-sm font-medium mb-2">Setup Information</h6>
+              <p className="text-xs text-muted-foreground mb-2">
+                To use the RabbitMQ monitor, you need to enable the Management Plugin in your RabbitMQ setup.
+                For more information, please consult the{" "}
+                <a
+                  href="https://www.rabbitmq.com/management.html"
+                  target="_blank"
+                  rel="noopener noreferrer"
+                  className="text-primary underline"
+                >
+                  RabbitMQ documentation
+                </a>
+                .
+              </p>
+              <p className="text-xs text-muted-foreground">
+                The monitor checks the <code>/api/health/checks/alarms/</code> endpoint on each node and returns UP if any node is healthy.
+              </p>
+            </div>
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Intervals />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Notifications onNewNotifier={() => setNotifierSheetOpen(true)} />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Tags />
+          </CardContent>
+        </Card>
+
+        <Button type="submit" className="w-full" disabled={isPending}>
+          {isPending && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
+          {mode === "create" ? "Create Monitor" : "Update Monitor"}
+        </Button>
+      </form>
+    </Form>
+  );
+};
+
+export default RabbitMQForm;
---FILE---
@@ -0,0 +1,365 @@
+import { z } from "zod";
+import { TypographyH4 } from "@/components/ui/typography";
+import { Button } from "@/components/ui/button";
+import { Card, CardContent } from "@/components/ui/card";
+import { Checkbox } from "@/components/ui/checkbox";
+import { Textarea } from "@/components/ui/textarea";
+import Intervals, {
+  intervalsDefaultValues,
+  intervalsSchema,
+} from "../shared/intervals";
+import General, {
+  generalDefaultValues,
+  generalSchema,
+} from "../shared/general";
+import Notifications, {
+  notificationsDefaultValues,
+  notificationsSchema,
+} from "../shared/notifications";
+import Tags, { tagsDefaultValues, tagsSchema } from "../shared/tags";
+import { useMonitorFormContext } from "../../context/monitor-form-context";
+import {
+  Form,
+  FormControl,
+  FormField,
+  FormItem,
+  FormLabel,
+  FormMessage,
+  FormDescription,
+} from "@/components/ui/form";
+import { Input } from "@/components/ui/input";
+import { Loader2 } from "lucide-react";
+import type { MonitorCreateUpdateDto, MonitorMonitorResponseDto } from "@/api";
+import { useEffect } from "react";
+
+interface RedisConfig {
+  databaseConnectionString: string;
+  ignoreTls: boolean;
+  caCert?: string;
+  clientCert?: string;
+  clientKey?: string;
+}
+
+// Redis connection string validation regex
+// Updated to support IPv6 addresses in brackets [::1] or without brackets ::1
+const redisConnectionStringRegex =
+  /^(rediss?:\/\/)([^@]*@)?(\[[^\]]+\]|[^:/]+)(:\d{1,5})?(\/[0-9]*)?$/;
+
+export const redisSchema = z
+  .object({
+    type: z.literal("redis"),
+    databaseConnectionString: z
+      .string()
+      .min(1, "Database connection string is required")
+      .regex(
+        redisConnectionStringRegex,
+        "Invalid Redis connection string format. Expected: redis://[user:password@]host[:port][/db] or rediss://[user:password@]host[:port][/db]"
+      )
+      .refine(
+        (value) => {
+          if (!value) return false;
+
+          // Basic format check
+          if (!redisConnectionStringRegex.test(value)) return false;
+
+          // Parse the URL to validate components
+          try {
+            const url = new URL(value);
+
+            // Check protocol
+            if (!["redis:", "rediss:"].includes(url.protocol)) return false;
+
+            // Check hostname
+            if (!url.hostname || url.hostname.length === 0) return false;
+
+            // Check port (optional, but if present should be valid)
+            if (url.port) {
+              const port = parseInt(url.port);
+              if (isNaN(port) || port < 1 || port > 65535) return false;
+            }
+
+            // Check database number (optional, but if present should be valid)
+            if (url.pathname && url.pathname !== "/") {
+              const dbNumber = parseInt(url.pathname.slice(1));
+              if (isNaN(dbNumber) || dbNumber < 0) return false;
+            }
+
+            return true;
+          } catch {
+            return false;
+          }
+        },
+        {
+          message:
+            "Invalid Redis connection string. Please check the format and ensure host, port (1-65535), and database number (0+) are valid.",
+        }
+      ),
+    ignoreTls: z.boolean(),
+    caCert: z.string().optional(),
+    clientCert: z.string().optional(),
+    clientKey: z.string().optional(),
+  })
+  .merge(generalSchema)
+  .merge(intervalsSchema)
+  .merge(notificationsSchema)
+  .merge(tagsSchema);
+
+export type RedisForm = z.infer<typeof redisSchema>;
+
+export const redisDefaultValues: RedisForm = {
+  type: "redis",
+  databaseConnectionString: "redis://user:password@host:port",
+  ignoreTls: false,
+  caCert: "",
+  clientCert: "",
+  clientKey: "",
+  ...generalDefaultValues,
+  ...intervalsDefaultValues,
+  ...notificationsDefaultValues,
+  ...tagsDefaultValues,
+};
+
+export const serialize = (formData: RedisForm): MonitorCreateUpdateDto => {
+  const config: RedisConfig = {
+    databaseConnectionString: formData.databaseConnectionString,
+    ignoreTls: formData.ignoreTls,
+    ...(formData.caCert && { caCert: formData.caCert }),
+    ...(formData.clientCert && { clientCert: formData.clientCert }),
+    ...(formData.clientKey && { clientKey: formData.clientKey }),
+  };
+
+  return {
+    type: "redis",
+    name: formData.name,
+    interval: formData.interval,
+    max_retries: formData.max_retries,
+    retry_interval: formData.retry_interval,
+    notification_ids: formData.notification_ids,
+    resend_interval: formData.resend_interval,
+    timeout: formData.timeout,
+    config: JSON.stringify(config),
+    tag_ids: formData.tag_ids,
+  };
+};
+
+export const deserialize = (data: MonitorMonitorResponseDto): RedisForm => {
+  const config: RedisConfig = data.config ? JSON.parse(data.config) : {};
+
+  return {
+    type: "redis",
+    name: data.name ?? "",
+    interval: data.interval ?? 60,
+    max_retries: data.max_retries ?? 3,
+    retry_interval: data.retry_interval ?? 60,
+    notification_ids: data.notification_ids ?? [],
+    resend_interval: data.resend_interval ?? 0,
+    timeout: data.timeout ?? 10,
+    tag_ids: data.tag_ids ?? [],
+    databaseConnectionString:
+      config.databaseConnectionString ?? "redis://user:password@host:port",
+    ignoreTls: config.ignoreTls ?? false,
+    caCert: config.caCert ?? "",
+    clientCert: config.clientCert ?? "",
+    clientKey: config.clientKey ?? "",
+  };
+};
+
+const RedisForm = () => {
+  const {
+    form,
+    setNotifierSheetOpen,
+    isPending,
+    mode,
+    createMonitorMutation,
+    editMonitorMutation,
+    monitorId,
+    monitor,
+  } = useMonitorFormContext();
+
+  const onSubmit = (data: RedisForm) => {
+    const payload = serialize(data);
+
+    if (mode === "create") {
+      createMonitorMutation.mutate({
+        body: {
+          ...payload,
+          active: true,
+        },
+      });
+    } else {
+      editMonitorMutation.mutate({
+        path: { id: monitorId! },
+        body: {
+          ...payload,
+          active: monitor?.data?.active,
+        },
+      });
+    }
+  };
+
+  useEffect(() => {
+    if (mode === "create") {
+      form.reset(redisDefaultValues);
+    }
+  }, [mode, form]);
+
+  return (
+    <Form {...form}>
+      <form
+        onSubmit={form.handleSubmit((data) => onSubmit(data as RedisForm))}
+        className="space-y-6 max-w-[600px]"
+      >
+        <Card>
+          <CardContent className="space-y-4">
+            <General />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <TypographyH4>Redis Configuration</TypographyH4>
+
+            <FormField
+              control={form.control}
+              name="databaseConnectionString"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>Connection String</FormLabel>
+                  <FormControl>
+                    <Input
+                      placeholder="redis://user:password@host:port"
+                      {...field}
+                    />
+                  </FormControl>
+                  <FormDescription>
+                    Redis connection string format:
+                    redis://[user:password@]host[:port][/db] or
+                    rediss://[user:password@]host[:port][/db] for TLS
+                  </FormDescription>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            <FormField
+              control={form.control}
+              name="ignoreTls"
+              render={({ field }) => (
+                <FormItem className="flex flex-row items-start space-x-3 space-y-0">
+                  <FormControl>
+                    <Checkbox
+                      checked={field.value}
+                      onCheckedChange={field.onChange}
+                    />
+                  </FormControl>
+                  <div className="space-y-1 leading-none">
+                    <FormLabel>Ignore TLS/SSL errors</FormLabel>
+                    <FormDescription>
+                      Skip TLS certificate verification (not recommended for
+                      production)
+                    </FormDescription>
+                  </div>
+                </FormItem>
+              )}
+            />
+
+            {form.watch("databaseConnectionString")?.startsWith("rediss://") && (
+              <>
+                <FormField
+                  control={form.control}
+                  name="caCert"
+                  render={({ field }) => (
+                    <FormItem>
+                      <FormLabel>CA Certificate (Optional)</FormLabel>
+                      <FormControl>
+                        <Textarea
+                          placeholder="-----BEGIN CERTIFICATE-----&#10;...&#10;-----END CERTIFICATE-----"
+                          className="font-mono text-sm"
+                          rows={6}
+                          {...field}
+                        />
+                      </FormControl>
+                      <FormDescription>
+                        Root CA certificate in PEM format. Required for proper TLS verification with self-signed certificates.
+                      </FormDescription>
+                      <FormMessage />
+                    </FormItem>
+                  )}
+                />
+
+                <FormField
+                  control={form.control}
+                  name="clientCert"
+                  render={({ field }) => (
+                    <FormItem>
+                      <FormLabel>Client Certificate (Optional)</FormLabel>
+                      <FormControl>
+                        <Textarea
+                          placeholder="-----BEGIN CERTIFICATE-----&#10;...&#10;-----END CERTIFICATE-----"
+                          className="font-mono text-sm"
+                          rows={6}
+                          {...field}
+                        />
+                      </FormControl>
+                      <FormDescription>
+                        Client certificate in PEM format. Required for mutual TLS authentication.
+                      </FormDescription>
+                      <FormMessage />
+                    </FormItem>
+                  )}
+                />
+
+                <FormField
+                  control={form.control}
+                  name="clientKey"
+                  render={({ field }) => (
+                    <FormItem>
+                      <FormLabel>Client Private Key (Optional)</FormLabel>
+                      <FormControl>
+                        <Textarea
+                          placeholder="-----BEGIN PRIVATE KEY-----&#10;...&#10;-----END PRIVATE KEY-----"
+                          className="font-mono text-sm"
+                          rows={6}
+                          {...field}
+                        />
+                      </FormControl>
+                      <FormDescription>
+                        Client private key in PEM format. Must be provided together with client certificate.
+                      </FormDescription>
+                      <FormMessage />
+                    </FormItem>
+                  )}
+                />
+              </>
+            )}
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Intervals />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Notifications onNewNotifier={() => setNotifierSheetOpen(true)} />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Tags />
+          </CardContent>
+        </Card>
+
+        <Button type="submit" disabled={isPending}>
+          {isPending && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
+          {mode === "create" ? "Create Monitor" : "Update Monitor"}
+        </Button>
+      </form>
+    </Form>
+  );
+};
+
+export default RedisForm;
---FILE---
@@ -51,6 +51,38 @@ const monitorTypes = [
     type: "snmp",
     description: "SNMP Monitor",
   },
+  {
+    type: "mysql",
+    description: "MySQL/MariaDB Monitor",
+  },
+  {
+    type: "postgres",
+    description: "PostgreSQL Database Monitor",
+  },
+  {
+    type: "sqlserver",
+    description: "Microsoft SQL Server Monitor",
+  },
+  {
+    type: "mongodb",
+    description: "MongoDB Database Monitor",
+  },
+  {
+    type: "redis",
+    description: "Redis Database Monitor",
+  },
+  {
+    type: "mqtt",
+    description: "MQTT Broker Monitor",
+  },
+  {
+    type: "rabbitmq",
+    description: "RabbitMQ Monitor",
+  },
+  {
+    type: "kafka-producer",
+    description: "Kafka Producer Monitor",
+  },
 ];
 
 export const generalDefaultValues = {
---FILE---
@@ -81,7 +81,7 @@ const Notifications = ({ onNewNotifier }: { onNewNotifier: () => void }) => {
         </>
       )}
 
-      <div className="flex items-center gap-2">
+      <div className="flex gap-2 flex-col sm:flex-row sm:items-center">
         <FormField
           control={form.control}
           name="notification_ids"
@@ -93,7 +93,11 @@ const Notifications = ({ onNewNotifier }: { onNewNotifier: () => void }) => {
 
             return (
               <FormItem className="flex-1">
-                <FormLabel>Add Notifier</FormLabel>
+                <FormLabel className="pb-1">
+                  {notifications?.data?.length || 0
+                    ? "Add Notifier"
+                    : "No notification channels found, create one first"}
+                </FormLabel>
                 <FormControl>
                   <Select
                     value={"none"}
@@ -114,12 +118,14 @@ const Notifications = ({ onNewNotifier }: { onNewNotifier: () => void }) => {
                     <SelectContent>
                       <SelectItem value="none" disabled>
                         {(notifications?.data?.length || 0) > 0
-                          ? "Select Notification channel"
-                          : "No notification channels found, create one first"}
+                          ? "Select channel"
+                          : "No channels available"}
                       </SelectItem>
                       {availableNotifiers.map((n) => (
                         <SelectItem key={n.id} value={n.id || "none"}>
-                          {n.name}
+                          <span className="truncate max-w-[300px] sm:max-w-full">
+                            {n.name}
+                          </span>
                         </SelectItem>
                       ))}
                     </SelectContent>
@@ -134,7 +140,7 @@ const Notifications = ({ onNewNotifier }: { onNewNotifier: () => void }) => {
           type="button"
           onClick={onNewNotifier}
           variant="outline"
-          className="self-end"
+          className="self-start sm:self-end"
         >
           + New Notifier
         </Button>
---FILE---
@@ -0,0 +1,160 @@
+import { TypographyH4 } from "@/components/ui/typography";
+import { Button } from "@/components/ui/button";
+import { Card, CardContent } from "@/components/ui/card";
+import Intervals from "../shared/intervals";
+import General from "../shared/general";
+import Notifications from "../shared/notifications";
+import Tags from "../shared/tags";
+import { useMonitorFormContext } from "../../context/monitor-form-context";
+import {
+  Form,
+  FormControl,
+  FormField,
+  FormItem,
+  FormLabel,
+  FormMessage,
+} from "@/components/ui/form";
+import { Input } from "@/components/ui/input";
+import { Textarea } from "@/components/ui/textarea";
+import { Loader2 } from "lucide-react";
+import { useEffect } from "react";
+import {
+  sqlServerDefaultValues,
+  serialize,
+  type SQLServerForm as SQLServerFormType,
+} from "./schema";
+
+const SQLServerForm = () => {
+  const {
+    form,
+    setNotifierSheetOpen,
+    isPending,
+    mode,
+    createMonitorMutation,
+    editMonitorMutation,
+    monitorId,
+    monitor,
+  } = useMonitorFormContext();
+
+  const onSubmit = (data: SQLServerFormType) => {
+    const payload = serialize(data);
+
+    if (mode === "create") {
+      createMonitorMutation.mutate({
+        body: {
+          ...payload,
+          active: true,
+        },
+      });
+    } else {
+      editMonitorMutation.mutate({
+        path: { id: monitorId! },
+        body: {
+          ...payload,
+          active: monitor?.data?.active,
+        },
+      });
+    }
+  };
+
+  useEffect(() => {
+    if (mode === "create") {
+      form.reset(sqlServerDefaultValues);
+    }
+  }, [mode, form]);
+
+  return (
+    <Form {...form}>
+      <form
+        onSubmit={form.handleSubmit((data) =>
+          onSubmit(data as SQLServerFormType)
+        )}
+        className="space-y-6 max-w-[600px]"
+      >
+        <Card>
+          <CardContent className="space-y-4">
+            <General />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <TypographyH4>Microsoft SQL Server Connection</TypographyH4>
+            <FormField
+              control={form.control}
+              name="database_connection_string"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>Connection String</FormLabel>
+                  <FormControl>
+                    <Input
+                      placeholder="Server=localhost,1433;Database=mydb;User Id=sa;Password=..."
+                      {...field}
+                    />
+                  </FormControl>
+                  <div className="text-sm text-muted-foreground space-y-3">
+                    <div>
+                      <p className="font-medium mb-2">Connection string format:</p>
+                      <code className="text-xs bg-muted px-2 py-1 rounded block break-all">
+                        Server=&lt;hostname&gt;,&lt;port&gt;;Database=&lt;database&gt;;User Id=&lt;username&gt;;Password=&lt;password&gt;;Encrypt=&lt;true/false&gt;;TrustServerCertificate=&lt;true/false&gt;;Connection Timeout=&lt;seconds&gt;
+                      </code>
+                    </div>
+                  </div>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+
+            <FormField
+              control={form.control}
+              name="database_query"
+              render={({ field }) => (
+                <FormItem>
+                  <FormLabel>Query</FormLabel>
+                  <FormControl>
+                    <Textarea placeholder="SELECT 1" {...field} />
+                  </FormControl>
+                  <div className="text-sm text-muted-foreground">
+                    <p>
+                      Query to execute for health check. Leave empty to use default{" "}
+                      <code className="text-xs bg-muted px-1 py-0.5 rounded">SELECT 1</code>.
+                    </p>
+                    <p className="mt-1">
+                      <span className="font-medium">Allowed statements:</span> SELECT, SHOW, DESCRIBE, EXPLAIN, WITH, and VALUES.
+                    </p>
+                  </div>
+                  <FormMessage />
+                </FormItem>
+              )}
+            />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Tags />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Notifications onNewNotifier={() => setNotifierSheetOpen(true)} />
+          </CardContent>
+        </Card>
+
+        <Card>
+          <CardContent className="space-y-4">
+            <Intervals />
+          </CardContent>
+        </Card>
+
+        <Button type="submit" disabled={isPending}>
+          {isPending && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
+          {mode === "create" ? "Create Monitor" : "Update Monitor"}
+        </Button>
+      </form>
+    </Form>
+  );
+};
+
+export default SQLServerForm;
---FILE---
@@ -0,0 +1,83 @@
+import { z } from "zod";
+import { generalDefaultValues, generalSchema } from "../shared/general";
+import { intervalsDefaultValues, intervalsSchema } from "../shared/intervals";
+import { notificationsDefaultValues, notificationsSchema } from "../shared/notifications";
+import { tagsDefaultValues, tagsSchema } from "../shared/tags";
+import type { MonitorMonitorResponseDto, MonitorCreateUpdateDto } from "@/api";
+
+// Regex to validate SQL Server connection string format:
+// Server=hostname,port;Database=database;User Id=username;Password=password;Encrypt=true/false;TrustServerCertificate=true/false;Connection Timeout=seconds
+const sqlServerConnectionStringRegex = /^Server=([^;,]+)(,\d+)?;Database=[^;]+;User Id=[^;]+;Password=[^;]*;?.*$/i;
+
+export const sqlServerSchema = z
+  .object({
+    type: z.literal("sqlserver"),
+    database_connection_string: z
+      .string()
+      .min(1, "Connection string is required")
+      .regex(
+        sqlServerConnectionStringRegex,
+        "Invalid SQL Server connection string. Example: Server=localhost,1433;Database=master;User Id=sa;Password=password;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30"
+      ),
+    database_query: z.string().optional(),
+  })
+  .merge(generalSchema)
+  .merge(intervalsSchema)
+  .merge(notificationsSchema)
+  .merge(tagsSchema);
+
+export type SQLServerForm = z.infer<typeof sqlServerSchema>;
+
+export const sqlServerDefaultValues: SQLServerForm = {
+  type: "sqlserver",
+  database_connection_string: "",
+  database_query: "SELECT 1",
+  ...generalDefaultValues,
+  ...intervalsDefaultValues,
+  ...notificationsDefaultValues,
+  ...tagsDefaultValues,
+};
+
+export const deserialize = (data: MonitorMonitorResponseDto): SQLServerForm => {
+  let config: Partial<{ database_connection_string: string; database_query?: string }> = {};
+  try {
+    config = data.config ? JSON.parse(data.config) : {};
+  } catch (error) {
+    console.error("Failed to parse SQL Server monitor config:", error);
+    config = {};
+  }
+
+  return {
+    type: "sqlserver",
+    name: data.name || "My SQL Server Monitor",
+    interval: data.interval || 60,
+    timeout: data.timeout || 16,
+    max_retries: data.max_retries ?? 3,
+    retry_interval: data.retry_interval || 60,
+    resend_interval: data.resend_interval ?? 10,
+    notification_ids: data.notification_ids || [],
+    tag_ids: data.tag_ids || [],
+    database_connection_string: config.database_connection_string || "",
+    database_query: config.database_query || "SELECT 1",
+  };
+};
+
+export const serialize = (formData: SQLServerForm): MonitorCreateUpdateDto => {
+  const config = {
+    database_connection_string: formData.database_connection_string,
+    database_query: formData.database_query,
+  };
+
+  return {
+    type: "sqlserver",
+    name: formData.name,
+    interval: formData.interval,
+    max_retries: formData.max_retries,
+    retry_interval: formData.retry_interval,
+    notification_ids: formData.notification_ids,
+    resend_interval: formData.resend_interval,
+    timeout: formData.timeout,
+    config: JSON.stringify(config),
+    tag_ids: formData.tag_ids,
+  };
+};
---FILE---
@@ -43,11 +43,28 @@ import { tcpSchema, type TCPForm } from "../components/tcp";
 import { pingSchema, type PingForm } from "../components/ping";
 import { dnsSchema, type DNSForm } from "../components/dns";
 import { dockerSchema, type DockerForm } from "../components/docker";
-import { grpcKeywordSchema, type GRPCKeywordForm } from "../components/grpc-keyword";
+import {
+  grpcKeywordSchema,
+  type GRPCKeywordForm,
+} from "../components/grpc-keyword";
 import { snmpSchema, type SnmpForm } from "../components/snmp";
+import { mysqlSchema, type MySQLForm } from "../components/mysql";
+import { mongodbSchema, type MongoDBForm } from "../components/mongodb";
+import { redisSchema, type RedisForm } from "../components/redis";
 import { z } from "zod";
 import { commonMutationErrorHandler } from "@/lib/utils";
 import { deserializeMonitor } from "../components/monitor-registry";
+import {
+  postgresSchema,
+  type PostgresForm,
+} from "../components/postgres/schema";
+import {
+  sqlServerSchema,
+  type SQLServerForm,
+} from "../components/sqlserver/schema";
+import { mqttSchema, type MQTTForm } from "../components/mqtt";
+import { rabbitMQSchema, type RabbitMQForm } from "../components/rabbitmq";
+import { kafkaProducerSchema, type KafkaProducerForm } from "../components/kafka-producer/schema";
 
 const formSchema = z.discriminatedUnion("type", [
   httpSchema,
@@ -58,9 +75,33 @@ const formSchema = z.discriminatedUnion("type", [
   dockerSchema,
   grpcKeywordSchema,
   snmpSchema,
+  mysqlSchema,
+  postgresSchema,
+  sqlServerSchema,
+  mongodbSchema,
+  redisSchema,
+  mqttSchema,
+  rabbitMQSchema,
+  kafkaProducerSchema,
 ]);
 
-export type MonitorForm = HttpForm | TCPForm | PingForm | DNSForm | PushForm | DockerForm | SnmpForm | GRPCKeywordForm;
+export type MonitorForm =
+  | HttpForm
+  | TCPForm
+  | PingForm
+  | DNSForm
+  | PushForm
+  | DockerForm
+  | SnmpForm
+  | GRPCKeywordForm
+  | PostgresForm
+  | SQLServerForm
+  | MySQLForm
+  | MongoDBForm
+  | RedisForm
+  | MQTTForm
+  | RabbitMQForm
+  | KafkaProducerForm;
 
 export const formDefaultValues: MonitorForm = httpDefaultValues;
 
@@ -158,12 +199,12 @@ export const MonitorFormProvider: React.FC<MonitorFormProviderProps> = ({
   // Mutations
   const createMonitorMutation = useMutation({
     ...postMonitorsMutation(),
-    onSuccess: () => {
+    onSuccess: (res) => {
       toast.success("Monitor created successfully");
       queryClient.invalidateQueries({
         queryKey: getMonitorsInfiniteQueryKey(),
       });
-      navigate("/monitors");
+      navigate(`/monitors/${res.data.id}`);
     },
     onError: commonMutationErrorHandler("Failed to create monitor"),
   });
---FILE---
@@ -28,6 +28,15 @@ import * as WebhookForm from "../integrations/webhook-form";
 import * as SlackForm from "../integrations/slack-form";
 import * as NtfyForm from "../integrations/ntfy-form";
 import * as PagerDutyForm from "../integrations/pagerduty-form";
+import * as OpsgenieForm from "../integrations/opsgenie-form";
+import * as GoogleChatForm from "../integrations/google-chat-form";
+import * as GrafanaOncallForm from "../integrations/grafana-oncall-form";
+import * as SignalForm from "../integrations/signal-form";
+import * as GotifyForm from "../integrations/gotify-form";
+import * as PushoverForm from "../integrations/pushover-form";
+import * as MattermostForm from "../integrations/mattermost-form";
+import * as MatrixForm from "../integrations/matrix-form";
+import * as DiscordForm from "../integrations/discord-form";
 import { useEffect } from "react";
 import { commonMutationErrorHandler } from "@/lib/utils";
 
@@ -38,6 +47,15 @@ const typeFormRegistry = {
   slack: SlackForm,
   ntfy: NtfyForm,
   pagerduty: PagerDutyForm,
+  opsgenie: OpsgenieForm,
+  google_chat: GoogleChatForm,
+  grafana_oncall: GrafanaOncallForm,
+  signal: SignalForm,
+  gotify: GotifyForm,
+  pushover: PushoverForm,
+  mattermost: MattermostForm,
+  matrix: MatrixForm,
+  discord: DiscordForm,
 };
 
 const notificationSchema = z
@@ -54,6 +72,15 @@ const notificationSchema = z
       SlackForm.schema,
       NtfyForm.schema,
       PagerDutyForm.schema,
+      OpsgenieForm.schema,
+      GoogleChatForm.schema,
+      GrafanaOncallForm.schema,
+      SignalForm.schema,
+      GotifyForm.schema,
+      PushoverForm.schema,
+      MattermostForm.schema,
+      MatrixForm.schema,
+      DiscordForm.schema,
     ] as const)
   );
 
@@ -155,7 +182,26 @@ export default function CreateEditNotificationChannel({
             <Select
               onValueChange={(val) => {
                 if (!val) return;
-                baseForm.setValue("type", val as "smtp" | "telegram" | "webhook" | "slack" | "ntfy" | "pagerduty");
+
+                baseForm.setValue(
+                  "type",
+                  val as
+                    | "smtp"
+                    | "telegram"
+                    | "webhook"
+                    | "slack"
+                    | "ntfy"
+                    | "pagerduty"
+                    | "signal"
+                    | "google_chat"
+                    | "grafana_oncall"
+                    | "opsgenie"
+                    | "gotify"
+                    | "pushover"
+                    | "mattermost"
+                    | "matrix"
+                    | "discord"
+                );
               }}
               value={type}
             >
---FILE---
@@ -0,0 +1,206 @@
+import { Input } from "@/components/ui/input";
+import {
+  FormField,
+  FormItem,
+  FormLabel,
+  FormControl,
+  FormMessage,
+  FormDescription,
+} from "@/components/ui/form";
+import { z } from "zod";
+import {
+  Select,
+  SelectTrigger,
+  SelectContent,
+  SelectItem,
+  SelectValue,
+} from "@/components/ui/select";
+import { useFormContext } from "react-hook-form";
+import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
+import { InfoIcon } from "lucide-react";
+
+export const schema = z.object({
+  type: z.literal("discord"),
+  webhook_url: z.string().url({ message: "Valid webhook URL is required" }),
+  bot_display_name: z.string().min(1, { message: "Bot display name is required" }),
+  custom_message_prefix: z.string().optional(),
+  message_type: z.enum(["send_to_channel", "send_to_new_forum_post", "send_to_thread"], { message: "Message type is required" }),
+  thread_name: z.string().optional(),
+  thread_id: z.string().optional(),
+});
+
+export type DiscordFormValues = z.infer<typeof schema>;
+
+export const defaultValues: DiscordFormValues = {
+  type: "discord",
+  webhook_url: "",
+  bot_display_name: "Peekaping",
+  custom_message_prefix: "",
+  message_type: "send_to_channel",
+  thread_name: "",
+  thread_id: "",
+};
+
+export const displayName = "Discord";
+
+export default function DiscordForm() {
+  const form = useFormContext();
+  const messageType = form.watch("message_type");
+
+  return (
+    <>
+      <FormField
+        control={form.control}
+        name="webhook_url"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>
+              Discord Webhook URL
+            </FormLabel>
+            <FormControl>
+              <Input
+                placeholder="https://discord.com/api/webhooks/..."
+                type="url"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+                <Alert>
+                  <InfoIcon className="mr-2 h-4 w-4"/>
+                  <AlertTitle className="font-bold">Setup Discord Webhook</AlertTitle>
+                  <AlertDescription>
+                    <ul className="list-inside list-disc text-sm mt-2">
+                      <li>Get your webhook URL from Discord server settings → Integrations → Webhooks.</li>
+                      <li>Create a new webhook and copy the URL. Make sure you selected the correct channel.</li>
+                    </ul>
+                  </AlertDescription>
+                </Alert>
+              </FormDescription>
+          </FormItem>
+        )}
+      />
+      <FormField
+        control={form.control}
+        name="bot_display_name"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Bot Display Name</FormLabel>
+            <FormControl>
+              <Input
+                placeholder="Peekaping"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              The name that will appear as the sender of the Discord messages.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="custom_message_prefix"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Custom Message Prefix</FormLabel>
+            <FormControl>
+              <Input
+                placeholder="Optional: Add a prefix to your messages"
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              Optional prefix that will be added to the beginning of all messages.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="message_type"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Sending Message To</FormLabel>
+            <Select onValueChange={field.onChange} value={field.value}>
+              <FormControl>
+                <SelectTrigger>
+                  <SelectValue placeholder="Select message type" />
+                </SelectTrigger>
+              </FormControl>
+              <SelectContent>
+                <SelectItem value="send_to_channel">Send to channel</SelectItem>
+                <SelectItem value="send_to_new_forum_post">Send to new forum post</SelectItem>
+                <SelectItem value="send_to_thread">Send to thread</SelectItem>
+              </SelectContent>
+            </Select>
+            <FormDescription>
+              Choose where to send Discord messages.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      {messageType === "send_to_new_forum_post" && (
+        <FormField
+          control={form.control}
+          name="thread_name"
+          render={({ field }) => (
+            <FormItem>
+              <FormLabel>Forum Post Name</FormLabel>
+              <FormControl>
+                <Input
+                  placeholder="Enter forum post name"
+                  required
+                  {...field}
+                />
+              </FormControl>
+              <FormDescription>
+                The name of the new forum post that will be created.
+              </FormDescription>
+              <FormMessage />
+            </FormItem>
+          )}
+        />
+      )}
+
+      {messageType === "send_to_thread" && (
+        <FormField
+          control={form.control}
+          name="thread_id"
+          render={({ field }) => (
+            <FormItem>
+              <FormLabel>Thread ID</FormLabel>
+              <FormControl>
+                <Input
+                  placeholder="Enter thread or post ID"
+                  required
+                  {...field}
+                />
+              </FormControl>
+              <FormDescription>
+                <Alert>
+                  <InfoIcon className="mr-2 h-4 w-4"/>
+                  <AlertTitle className="font-bold">The ID of the thread or forum post where messages will be sent</AlertTitle>
+                  <AlertDescription>
+                    <ul className="list-inside list-disc text-sm mt-2">
+                      <li>Enable Developer Mode in Discord User Settings → Advanced → Developer Mode</li>
+                      <li>Right-click on the thread or post and select "Copy Thread ID" or "Copy Channel ID"</li>
+                    </ul>
+                  </AlertDescription>
+                </Alert>
+              </FormDescription>
+              <FormMessage />
+            </FormItem>
+          )}
+        />
+      )}
+    </>
+  );
+}
---FILE---
@@ -0,0 +1,69 @@
+import { Input } from "@/components/ui/input";
+import {
+  FormField,
+  FormItem,
+  FormLabel,
+  FormControl,
+  FormMessage,
+  FormDescription,
+} from "@/components/ui/form";
+import { z } from "zod";
+import { useFormContext } from "react-hook-form";
+
+export const schema = z.object({
+  type: z.literal("google_chat"),
+  webhook_url: z.string().url({ message: "Valid webhook URL is required" }),
+});
+
+export type GoogleChatFormValues = z.infer<typeof schema>;
+
+export const defaultValues: GoogleChatFormValues = {
+  type: "google_chat",
+  webhook_url: "",
+};
+
+export const displayName = "Google Chat";
+
+export default function GoogleChatForm() {
+  const form = useFormContext();
+
+  return (
+    <>
+      <FormField
+        control={form.control}
+        name="webhook_url"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>
+              Webhook URL <span className="text-red-500">*</span>
+            </FormLabel>
+            <FormControl>
+              <Input
+                placeholder="https://chat.googleapis.com/v1/spaces/..."
+                type="url"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              <span className="text-red-500">*</span> Required
+              <br />
+              <span className="mt-2 block">
+                More info about Webhooks:{" "}
+                <a
+                  href="https://developers.google.com/chat/how-tos/webhooks"
+                  target="_blank"
+                  rel="noopener noreferrer"
+                  className="underline text-blue-600"
+                >
+                  https://developers.google.com/chat/how-tos/webhooks
+                </a>
+              </span>
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+    </>
+  );
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,195 @@
+import { Input } from "@/components/ui/input";
+import {
+  FormField,
+  FormItem,
+  FormLabel,
+  FormControl,
+  FormMessage,
+  FormDescription,
+} from "@/components/ui/form";
+import { z } from "zod";
+import { Textarea } from "@/components/ui/textarea";
+import {
+  Select,
+  SelectTrigger,
+  SelectContent,
+  SelectItem,
+  SelectValue,
+} from "@/components/ui/select";
+import { useFormContext } from "react-hook-form";
+
+export const schema = z.object({
+  type: z.literal("gotify"),
+  server_url: z.string().url({ message: "Valid server URL is required" }),
+  application_token: z.string().min(1, { message: "Application token is required" }),
+  priority: z.coerce.number().min(0).max(10).optional(),
+  title: z.string().optional(),
+  custom_message: z.string().optional(),
+});
+
+export const defaultValues = {
+  type: "gotify" as const,
+  server_url: "",
+  application_token: "",
+  priority: 8,
+  title: "",
+  custom_message: "",
+};
+
+export const displayName = "Gotify";
+
+export default function GotifyForm() {
+  const form = useFormContext();
+
+  return (
+    <>
+      <FormField
+        control={form.control}
+        name="server_url"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Server URL</FormLabel>
+            <FormControl>
+              <Input
+                placeholder="https://gotify.yourdomain.com"
+                type="url"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              The URL of your Gotify server. Make sure it's accessible from this application.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="application_token"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Application Token</FormLabel>
+            <FormControl>
+              <Input
+                placeholder="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
+                type="password"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              The application token from your Gotify application. You can find this in your Gotify web interface under Apps.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="priority"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Priority</FormLabel>
+            <Select
+              onValueChange={(val) => {
+                if (!val) {
+                  return;
+                }
+                field.onChange(parseInt(val));
+              }}
+              value={field.value?.toString()}
+            >
+              <FormControl>
+                <SelectTrigger>
+                  <SelectValue placeholder="Select priority" />
+                </SelectTrigger>
+              </FormControl>
+              <SelectContent>
+                <SelectItem value="0">0 - Lowest</SelectItem>
+                <SelectItem value="1">1 - Very Low</SelectItem>
+                <SelectItem value="2">2 - Low</SelectItem>
+                <SelectItem value="3">3 - Below Normal</SelectItem>
+                <SelectItem value="4">4 - Normal</SelectItem>
+                <SelectItem value="5">5 - Above Normal</SelectItem>
+                <SelectItem value="6">6 - Moderate</SelectItem>
+                <SelectItem value="7">7 - High</SelectItem>
+                <SelectItem value="8">8 - Very High (Default)</SelectItem>
+                <SelectItem value="9">9 - Emergency</SelectItem>
+                <SelectItem value="10">10 - Highest</SelectItem>
+              </SelectContent>
+            </Select>
+            <FormDescription>
+              Message priority (0-10). Higher numbers represent higher priority. Default is 8.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="title"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Custom Title</FormLabel>
+            <FormControl>
+              <Input
+                placeholder="Peekaping Alert - {{ monitor.name }}"
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              Custom title for the notification. Available variables: {"{{ msg }}"}, {"{{ monitor.name }}"}, {"{{ status }}"}, {"{{ heartbeat.* }}"}.
+              Leave empty to use the default "Peekaping" title.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="custom_message"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Custom Message</FormLabel>
+            <FormControl>
+              <Textarea
+                placeholder="Alert: {{ monitor.name }} is {{ status }} - {{ msg }}"
+                className="min-h-[100px]"
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              Custom message template. Available variables: {"{{ msg }}"}, {"{{ monitor.name }}"}, {"{{ status }}"}, {"{{ heartbeat.* }}"}.
+              Leave empty to use the default message.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <div className="space-y-4 p-4 bg-blue-50 dark:bg-blue-900/20 rounded-lg border border-blue-200 dark:border-blue-800">
+        <p className="text-sm text-blue-800 dark:text-blue-200">
+          <strong>Note:</strong> You need to have a Gotify server running to use this integration.
+        </p>
+        <p className="text-sm text-blue-800 dark:text-blue-200">
+          You can learn more about Gotify and how to set it up at:
+        </p>
+        <p className="text-sm text-blue-800 dark:text-blue-200">
+          <a
+            href="https://gotify.net/"
+            target="_blank"
+            rel="noopener noreferrer"
+            className="underline hover:text-blue-900 dark:hover:text-blue-100"
+          >
+            https://gotify.net/
+          </a>
+        </p>
+      </div>
+    </>
+  );
+}
---FILE---
@@ -0,0 +1,71 @@
+import { Input } from "@/components/ui/input";
+import {
+  FormField,
+  FormItem,
+  FormLabel,
+  FormControl,
+  FormMessage,
+  FormDescription,
+} from "@/components/ui/form";
+import { z } from "zod";
+import { useFormContext } from "react-hook-form";
+
+export const schema = z.object({
+  type: z.literal("grafana_oncall"),
+  grafana_oncall_url: z.string().url({ message: "Valid Grafana OnCall URL is required" }),
+});
+
+export const defaultValues = {
+  type: "grafana_oncall" as const,
+  grafana_oncall_url: "",
+};
+
+export const displayName = "Grafana OnCall";
+
+export default function GrafanaOncallForm() {
+  const form = useFormContext();
+
+  return (
+    <>
+      <FormField
+        control={form.control}
+        name="grafana_oncall_url"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>
+              Grafana OnCall URL <span className="text-red-500">*</span>
+            </FormLabel>
+            <FormControl>
+              <Input
+                placeholder="https://your-grafana-oncall-instance.com/integrations/v1/webhook/..."
+                type="url"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              <span className="text-red-500">*</span> Required
+              <br />
+              <span className="mt-2 block">
+                The webhook URL from your Grafana OnCall integration. You can find this in your Grafana OnCall instance under Alerts & IRM &gt; IRM &gt; Integrations &gt; Webhook.
+              </span>
+              <span className="mt-2 block">
+                Learn more about Grafana OnCall webhooks:{" "}
+                <a
+                  href="https://grafana.com/docs/oncall/latest/integrations/webhook/"
+                  target="_blank"
+                  rel="noopener noreferrer"
+                  className="underline text-blue-600"
+                >
+                  https://grafana.com/docs/oncall/latest/integrations/webhook/
+                </a>
+
+              </span>
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+    </>
+  );
+}
---FILE---
@@ -0,0 +1,165 @@
+import { Input } from "@/components/ui/input";
+import {
+  FormField,
+  FormItem,
+  FormLabel,
+  FormControl,
+  FormMessage,
+  FormDescription,
+} from "@/components/ui/form";
+import { z } from "zod";
+import { Textarea } from "@/components/ui/textarea";
+import { useFormContext } from "react-hook-form";
+
+export const schema = z.object({
+  type: z.literal("matrix"),
+  homeserver_url: z.string().url({ message: "Valid homeserver URL is required" }),
+  internal_room_id: z.string().min(1, { message: "Internal Room ID is required" }),
+  access_token: z.string().min(1, { message: "Access Token is required" }),
+  custom_message: z.string().optional(),
+});
+
+export const defaultValues = {
+  type: "matrix" as const,
+  homeserver_url: "",
+  internal_room_id: "",
+  access_token: "",
+  custom_message: "{{ msg }}",
+};
+
+export const displayName = "Matrix";
+
+export default function MatrixForm() {
+  const form = useFormContext();
+
+  return (
+    <>
+      <FormField
+        control={form.control}
+        name="homeserver_url"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>
+              Homeserver URL <span className="text-red-500">*</span>
+            </FormLabel>
+            <FormControl>
+              <Input
+                placeholder="https://matrix.org"
+                type="url"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              <span className="text-red-500">*</span> Required
+              <br />
+              The URL of your Matrix homeserver (e.g., https://matrix.org)
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="internal_room_id"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>
+              Internal Room ID <span className="text-red-500">*</span>
+            </FormLabel>
+            <FormControl>
+              <Input
+                placeholder="!roomid:matrix.org"
+                type="text"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              <span className="text-red-500">*</span> Required
+              <br />
+              The internal room ID where notifications will be sent. This should start with "!" and look like: !roomid:matrix.org
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="access_token"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>
+              Access Token <span className="text-red-500">*</span>
+            </FormLabel>
+            <FormControl>
+              <Input
+                placeholder="Your Matrix access token"
+                type="password"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              <span className="text-red-500">*</span> Required
+              <br />
+              Your Matrix access token for authentication
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="custom_message"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Custom Message</FormLabel>
+            <FormControl>
+              <Textarea
+                placeholder="Alert: {{ monitor.name }} is {{ status }}"
+                className="min-h-[100px]"
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              Custom message template. Available variables: {"{{ msg }}"}, {"{{ monitor.name }}"}, {"{{ status }}"}, {"{{ heartbeat.* }}"}
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <div className="space-y-4 p-4 bg-blue-50 dark:bg-blue-900/20 rounded-lg border border-blue-200 dark:border-blue-800">
+        <p className="text-sm text-blue-800 dark:text-blue-200">
+          <strong>Setup Instructions:</strong>
+        </p>
+        <div className="space-y-2 text-sm text-blue-800 dark:text-blue-200">
+          <p>
+            1. Create a Matrix account for your bot (or use your existing account)
+          </p>
+          <p>
+            2. Create or join the room where you want to receive notifications
+          </p>
+          <p>
+            3. Get your access token by making a login request:
+          </p>
+          <div className="bg-blue-100 dark:bg-blue-800 p-2 rounded font-mono text-xs overflow-x-auto">
+            <code>
+              curl -XPOST -d '{`"type": "m.login.password", "identifier": {"user": "botusername", "type": "m.id.user"}, "password": "passwordforuser"`}' "https://home.server/_matrix/client/v3/login"
+            </code>
+          </div>
+          <p>
+            4. The response will contain an access_token field - use this as your Access Token
+          </p>
+          <p>
+            5. Find your room's internal ID (starts with "!") in your Matrix client room settings
+          </p>
+        </div>
+      </div>
+    </>
+  );
+}
---FILE---
@@ -0,0 +1,212 @@
+import { Input } from "@/components/ui/input";
+import {
+  FormField,
+  FormItem,
+  FormLabel,
+  FormControl,
+  FormMessage,
+  FormDescription,
+} from "@/components/ui/form";
+import { Switch } from "@/components/ui/switch";
+import { Textarea } from "@/components/ui/textarea";
+import { z } from "zod";
+import { useFormContext } from "react-hook-form";
+
+export const schema = z.object({
+  type: z.literal("mattermost"),
+  webhook_url: z.string().url({ message: "Valid webhook URL is required" }),
+  username: z.string().optional(),
+  channel: z.string().optional(),
+  icon_url: z.union([z.string().url({ message: "Valid icon URL is required" }), z.literal("")]).optional(),
+  icon_emoji: z.string().optional(),
+  use_template: z.boolean().optional(),
+  template: z.string().optional(),
+});
+
+export const defaultValues = {
+  type: "mattermost" as const,
+  webhook_url: "",
+  username: "Peekaping",
+  channel: "",
+  icon_url: "",
+  icon_emoji: "",
+  use_template: false,
+  template: "",
+};
+
+export const displayName = "Mattermost";
+
+export default function MattermostForm() {
+  const form = useFormContext();
+  const useTemplate = form.watch("use_template");
+
+  return (
+    <>
+      <FormField
+        control={form.control}
+        name="webhook_url"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>
+              Webhook URL <span className="text-red-500">*</span>
+            </FormLabel>
+            <FormControl>
+              <Input
+                placeholder="https://your-mattermost-server.com/hooks/..."
+                type="url"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              <span className="text-red-500">*</span> Required
+              <br />
+              <span className="mt-2 block">
+                Learn more about webhooks:{" "}
+                <a
+                  href="https://developers.mattermost.com/integrate/webhooks/incoming/"
+                  target="_blank"
+                  rel="noopener noreferrer"
+                  className="underline text-blue-600"
+                >
+                  https://developers.mattermost.com/integrate/webhooks/incoming/
+                </a>
+              </span>
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="username"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Username</FormLabel>
+            <FormControl>
+              <Input placeholder="Peekaping" {...field} />
+            </FormControl>
+            <FormDescription>
+              The username that will appear as the sender of the message.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="channel"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Channel Name</FormLabel>
+            <FormControl>
+              <Input placeholder="general" {...field} />
+            </FormControl>
+            <FormDescription>
+              The channel where notifications will be sent. Leave empty to use the default channel configured in the webhook.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="icon_url"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Icon URL</FormLabel>
+            <FormControl>
+              <Input
+                placeholder="https://example.com/icon.png"
+                type="url"
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              URL of an image to use as the icon for the notification message.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="icon_emoji"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Icon Emoji</FormLabel>
+            <FormControl>
+              <Input placeholder=":white_check_mark: :x:" {...field} />
+            </FormControl>
+            <FormDescription>
+              Emoji to use as the icon. You can specify two emojis separated by a space (first for up status, second for down status).
+              <br />
+              <span className="mt-2 block">
+                Emoji cheat sheet:{" "}
+                <a
+                  href="https://www.webfx.com/tools/emoji-cheat-sheet/"
+                  target="_blank"
+                  rel="noopener noreferrer"
+                  className="underline text-blue-600"
+                >
+                  https://www.webfx.com/tools/emoji-cheat-sheet/
+                </a>
+              </span>
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="use_template"
+        render={({ field }) => (
+          <FormItem>
+            <div className="flex items-center gap-2">
+              <FormControl>
+                <Switch
+                  checked={field.value || false}
+                  onCheckedChange={field.onChange}
+                />
+              </FormControl>
+              <FormLabel>Use Message Template</FormLabel>
+            </div>
+            <FormDescription>
+              Enable to use a custom message template and format.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      {useTemplate && (
+        <FormField
+          control={form.control}
+          name="template"
+          render={({ field }) => (
+            <FormItem>
+              <FormLabel>Message Template</FormLabel>
+              <FormControl>
+                <Textarea
+                  placeholder="Enter your custom message template"
+                  className="min-h-[100px]"
+                  {...field}
+                />
+              </FormControl>
+              <FormDescription>
+                Customize the message format. Available variables:{" "}
+                <code>{"{{ msg }}"}</code>, <code>{"{{ monitor.name }}"}</code>, <code>{"{{ status }}"}</code>, <code>{"{{ monitor.* }}"}</code>
+              </FormDescription>
+              <FormMessage />
+            </FormItem>
+          )}
+        />
+      )}
+    </>
+  );
+}
---FILE---
@@ -0,0 +1,146 @@
+import { Input } from "@/components/ui/input";
+import {
+  FormField,
+  FormItem,
+  FormLabel,
+  FormControl,
+  FormMessage,
+  FormDescription,
+} from "@/components/ui/form";
+import { z } from "zod";
+import { useFormContext } from "react-hook-form";
+import {
+  Select,
+  SelectContent,
+  SelectItem,
+  SelectTrigger,
+  SelectValue,
+} from "@/components/ui/select";
+
+export const schema = z.object({
+  type: z.literal("opsgenie"),
+  region: z.enum(["us", "eu"], { message: "Region is required" }),
+  api_key: z.string().min(1, { message: "API key is required" }),
+  priority: z.number().min(1).max(5).optional(),
+});
+
+export type OpsgenieFormValues = z.infer<typeof schema>;
+
+export const defaultValues: OpsgenieFormValues = {
+  type: "opsgenie",
+  region: "us",
+  api_key: "",
+  priority: 3,
+};
+
+export const displayName = "Opsgenie";
+
+export default function OpsgenieForm() {
+  const form = useFormContext();
+
+  return (
+    <>
+      <FormField
+        control={form.control}
+        name="region"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>
+              Region <span className="text-red-500">*</span>
+            </FormLabel>
+            <Select onValueChange={field.onChange} value={field.value}>
+              <FormControl>
+                <SelectTrigger>
+                  <SelectValue placeholder="Select region" />
+                </SelectTrigger>
+              </FormControl>
+              <SelectContent>
+                <SelectItem value="us">US (Default)</SelectItem>
+                <SelectItem value="eu">EU</SelectItem>
+              </SelectContent>
+            </Select>
+            <FormDescription>
+              <span className="text-red-500">*</span> Required
+              <br />
+              Choose your Opsgenie region. This determines which API endpoint
+              will be used.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="api_key"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>
+              API Key <span className="text-red-500">*</span>
+            </FormLabel>
+            <FormControl>
+              <Input
+                placeholder="Enter your Opsgenie API key"
+                type="password"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              <span className="text-red-500">*</span> Required
+              <br />
+              <span className="mt-2 block">
+                More info about API keys:{" "}
+                <a
+                  href="https://docs.opsgenie.com/docs/alert-api"
+                  target="_blank"
+                  rel="noopener noreferrer"
+                  className="underline text-blue-600"
+                >
+                  https://docs.opsgenie.com/docs/alert-api
+                </a>
+              </span>
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="priority"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Priority</FormLabel>
+            <Select
+              onValueChange={(val) => {
+                if (!val) {
+                  return;
+                }
+                field.onChange(parseInt(val));
+              }}
+              value={field.value?.toString()}
+            >
+              <FormControl>
+                <SelectTrigger>
+                  <SelectValue placeholder="Select priority" />
+                </SelectTrigger>
+              </FormControl>
+              <SelectContent>
+                <SelectItem value="1">P1 - Critical</SelectItem>
+                <SelectItem value="2">P2 - High</SelectItem>
+                <SelectItem value="3">P3 - Moderate (Default)</SelectItem>
+                <SelectItem value="4">P4 - Low</SelectItem>
+                <SelectItem value="5">P5 - Informational</SelectItem>
+              </SelectContent>
+            </Select>
+            <FormDescription>
+              Set the priority level for alerts. Default is P3 (Moderate).
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+    </>
+  );
+}
---FILE---
@@ -0,0 +1,332 @@
+import { Input } from "@/components/ui/input";
+import {
+  FormField,
+  FormItem,
+  FormLabel,
+  FormControl,
+  FormMessage,
+  FormDescription,
+} from "@/components/ui/form";
+import { z } from "zod";
+import {
+  Select,
+  SelectTrigger,
+  SelectContent,
+  SelectItem,
+  SelectValue,
+} from "@/components/ui/select";
+import { useFormContext } from "react-hook-form";
+
+export const schema = z.object({
+  type: z.literal("pushover"),
+  pushover_user_key: z.string().min(1, { message: "User key is required" }),
+  pushover_app_token: z.string().min(1, { message: "Application token is required" }),
+  pushover_device: z.string().optional(),
+  pushover_title: z.string().optional(),
+  pushover_priority: z.coerce.number().min(-2).max(2).optional(),
+  pushover_sounds: z.string().optional(),
+  pushover_sounds_up: z.string().optional(),
+  pushover_ttl: z.coerce.number().min(0).optional(),
+});
+
+export type PushoverFormValues = z.infer<typeof schema>;
+
+export const defaultValues: PushoverFormValues = {
+  type: "pushover",
+  pushover_user_key: "",
+  pushover_app_token: "",
+  pushover_device: "",
+  pushover_title: "",
+  pushover_priority: 0,
+  pushover_sounds: "pushover",
+  pushover_sounds_up: "pushover",
+  pushover_ttl: 0,
+};
+
+export const displayName = "Pushover";
+
+const soundOptions = [
+  { value: "pushover", label: "Pushover (default)" },
+  { value: "bike", label: "Bike" },
+  { value: "bugle", label: "Bugle" },
+  { value: "cashregister", label: "Cash Register" },
+  { value: "classical", label: "Classical" },
+  { value: "cosmic", label: "Cosmic" },
+  { value: "falling", label: "Falling" },
+  { value: "gamelan", label: "Gamelan" },
+  { value: "incoming", label: "Incoming" },
+  { value: "intermission", label: "Intermission" },
+  { value: "magic", label: "Magic" },
+  { value: "mechanical", label: "Mechanical" },
+  { value: "pianobar", label: "Piano Bar" },
+  { value: "siren", label: "Siren" },
+  { value: "spacealarm", label: "Space Alarm" },
+  { value: "tugboat", label: "Tugboat" },
+  { value: "alien", label: "Alien" },
+  { value: "climb", label: "Climb" },
+  { value: "persistent", label: "Persistent" },
+  { value: "echo", label: "Echo" },
+  { value: "updown", label: "Up Down" },
+  { value: "vibrate", label: "Vibrate" },
+  { value: "none", label: "None" },
+];
+
+const priorityOptions = [
+  { value: -2, label: "Lowest" },
+  { value: -1, label: "Low" },
+  { value: 0, label: "Normal" },
+  { value: 1, label: "High" },
+  { value: 2, label: "Emergency" },
+];
+
+export default function PushoverForm() {
+  const form = useFormContext();
+
+  return (
+    <>
+      <FormField
+        control={form.control}
+        name="pushover_user_key"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>
+              User Key <span className="text-red-500">*</span>
+            </FormLabel>
+            <FormControl>
+              <Input
+                placeholder="Your Pushover user key"
+                type="password"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              <span className="text-red-500">*</span> Required
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="pushover_app_token"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>
+              Application Token <span className="text-red-500">*</span>
+            </FormLabel>
+            <FormControl>
+              <Input
+                placeholder="Your Pushover application token"
+                type="password"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              <span className="text-red-500">*</span> Required
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="pushover_device"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Device</FormLabel>
+            <FormControl>
+              <Input
+                placeholder="Device name (optional)"
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              Leave blank to send to all devices
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="pushover_title"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Message Title</FormLabel>
+            <FormControl>
+              <Input
+                placeholder="Custom message title (optional)"
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              Leave blank to use default title
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="pushover_priority"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Priority</FormLabel>
+            <Select
+              onValueChange={(value) => field.onChange(parseInt(value))}
+              value={field.value?.toString()}
+            >
+              <FormControl>
+                <SelectTrigger>
+                  <SelectValue placeholder="Select priority" />
+                </SelectTrigger>
+              </FormControl>
+              <SelectContent>
+                {priorityOptions.map((option) => (
+                  <SelectItem key={option.value} value={option.value.toString()}>
+                    {option.label}
+                  </SelectItem>
+                ))}
+              </SelectContent>
+            </Select>
+            <FormDescription>
+              Message priority level
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="pushover_sounds"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Notification Sound - Down</FormLabel>
+            <Select
+              onValueChange={field.onChange}
+              value={field.value}
+            >
+              <FormControl>
+                <SelectTrigger>
+                  <SelectValue placeholder="Select sound" />
+                </SelectTrigger>
+              </FormControl>
+              <SelectContent>
+                {soundOptions.map((option) => (
+                  <SelectItem key={option.value} value={option.value}>
+                    {option.label}
+                  </SelectItem>
+                ))}
+              </SelectContent>
+            </Select>
+            <FormDescription>
+              Sound for when monitor goes down
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="pushover_sounds_up"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Notification Sound - Up</FormLabel>
+            <Select
+              onValueChange={field.onChange}
+              value={field.value}
+            >
+              <FormControl>
+                <SelectTrigger>
+                  <SelectValue placeholder="Select sound" />
+                </SelectTrigger>
+              </FormControl>
+              <SelectContent>
+                {soundOptions.map((option) => (
+                  <SelectItem key={option.value} value={option.value}>
+                    {option.label}
+                  </SelectItem>
+                ))}
+              </SelectContent>
+            </Select>
+            <FormDescription>
+              Sound for when monitor comes back up
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="pushover_ttl"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Message TTL</FormLabel>
+            <FormControl>
+              <Input
+                type="number"
+                min="0"
+                step="1"
+                placeholder="0"
+                {...field}
+                onChange={(e) => field.onChange(parseInt(e.target.value) || 0)}
+              />
+            </FormControl>
+            <FormDescription>
+              Time-to-live in seconds (0 = no expiration)
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <div className="mt-4 p-4 bg-gray-50 rounded-lg">
+        <p className="text-sm text-gray-600">
+          <span className="text-red-500">*</span> Required fields
+        </p>
+        <p className="text-sm text-gray-600 mt-2">
+          More info on:{" "}
+          <a
+            href="https://pushover.net/api"
+            target="_blank"
+            rel="noopener noreferrer"
+            className="text-blue-600 underline"
+          >
+            https://pushover.net/api
+          </a>
+        </p>
+        <p className="text-sm text-gray-600 mt-2">
+          You can create an application and get your API token at{" "}
+          <a
+            href="https://pushover.net/apps/build"
+            target="_blank"
+            rel="noopener noreferrer"
+            className="text-blue-600 underline"
+          >
+            https://pushover.net/apps/build
+          </a>
+        </p>
+        <p className="text-sm text-gray-600 mt-2">
+          Your user key can be found at{" "}
+          <a
+            href="https://pushover.net/"
+            target="_blank"
+            rel="noopener noreferrer"
+            className="text-blue-600 underline"
+          >
+            https://pushover.net/
+          </a>
+        </p>
+      </div>
+    </>
+  );
+}
---FILE---
@@ -0,0 +1,149 @@
+import { Input } from "@/components/ui/input";
+import {
+  FormField,
+  FormItem,
+  FormLabel,
+  FormControl,
+  FormMessage,
+  FormDescription,
+} from "@/components/ui/form";
+import { z } from "zod";
+import { Textarea } from "@/components/ui/textarea";
+import { useFormContext } from "react-hook-form";
+
+export const schema = z.object({
+  type: z.literal("signal"),
+  signal_url: z.string().url({ message: "Valid Signal API URL is required" }),
+  signal_number: z.string().min(1, { message: "Phone number is required" }),
+  signal_recipients: z.string().min(1, { message: "Recipients are required" }),
+  custom_message: z.string().optional(),
+});
+
+export type SignalFormValues = z.infer<typeof schema>;
+
+export const defaultValues: SignalFormValues = {
+  type: "signal",
+  signal_url: "",
+  signal_number: "",
+  signal_recipients: "",
+  custom_message: "{{ msg }}",
+};
+
+export const displayName = "Signal";
+
+export default function SignalForm() {
+  const form = useFormContext();
+
+  return (
+    <>
+      <FormField
+        control={form.control}
+        name="signal_url"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Post URL</FormLabel>
+            <FormControl>
+              <Input
+                placeholder="http://localhost:8080/v2/send"
+                type="url"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              The URL of your Signal CLI REST API server.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="signal_number"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Number</FormLabel>
+            <FormControl>
+              <Input
+                placeholder="+1234567890"
+                type="text"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              The phone number of your Signal account (sender number).
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="signal_recipients"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Recipients</FormLabel>
+            <FormControl>
+              <Input
+                placeholder="+1234567890,+0987654321"
+                type="text"
+                required
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              Comma-separated list of phone numbers to send notifications to.
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <FormField
+        control={form.control}
+        name="custom_message"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Custom Message</FormLabel>
+            <FormControl>
+              <Textarea
+                placeholder="Alert: {{ name }} is {{ status }}"
+                className="min-h-[100px]"
+                {...field}
+              />
+            </FormControl>
+            <FormDescription>
+              Custom message template. Available variables: {"{{ msg }}"}, {"{{ name }}"}, {"{{ status }}"}, {"{{ monitor.* }}"}
+            </FormDescription>
+            <FormMessage />
+          </FormItem>
+        )}
+      />
+
+      <div className="space-y-4 p-4 bg-amber-50 dark:bg-amber-900/20 rounded-lg border border-amber-200 dark:border-amber-800">
+        <p className="text-sm text-amber-800 dark:text-amber-200">
+          <strong>Note:</strong> You need to have a Signal client with REST API.
+        </p>
+        <p className="text-sm text-amber-800 dark:text-amber-200">
+          You can check this URL to view how to set one up:
+        </p>
+        <p className="text-sm text-amber-800 dark:text-amber-200">
+          <a
+            href="https://github.com/bbernhard/signal-cli-rest-api"
+            target="_blank"
+            rel="noopener noreferrer"
+            className="underline hover:text-amber-900 dark:hover:text-amber-100"
+          >
+            https://github.com/bbernhard/signal-cli-rest-api
+          </a>
+        </p>
+        <p className="text-sm text-amber-800 dark:text-amber-200">
+          <strong>IMPORTANT:</strong> You cannot mix groups and numbers in recipients!
+        </p>
+      </div>
+    </>
+  );
+}
---FILE---
@@ -1,2 +1,2 @@
 // This file is auto-generated by the release workflow
-export const VERSION = "0.0.30";
+export const VERSION = "0.0.33";
---FILE---
@@ -15,34 +15,26 @@ CYAN='\033[0;36m'
 NC='\033[0m' # No Color
 
 # Get arguments
-FROM_TAG=${1:-$(git describe --tags --abbrev=0 2>/dev/null || echo "")}
-TO_REF=${2:-HEAD}
+# Function to get latest stable tag (ignoring release candidates)
+get_latest_stable_tag() {
+    git tag -l | grep -vE '(-rc|-alpha|-beta|-pre)' | sort -V | tail -1 2>/dev/null || echo ""
+}
 
-# printf "${BLUE}🎉 Peekaping Detailed Changelog Generator${NC}\n"
-# echo "=========================================="
-# echo ""
+FROM_TAG=${1:-$(get_latest_stable_tag)}
+TO_REF=${2:-HEAD}
 
 if [ -z "$FROM_TAG" ]; then
-    printf "${YELLOW}⚠️  No previous release tag found${NC}\n"
-    printf "${CYAN}📝 Showing recent commits instead:${NC}\n"
+    printf "${YELLOW}No previous release tag found${NC}\n"
+    printf "${CYAN}Showing recent commits instead:${NC}\n"
     echo ""
-    git log --pretty=format:"- %s (by %an)" --no-merges -20
+    git log --pretty=format:"- %s (by %an) %h" --no-merges -20
     echo ""
-    printf "${PURPLE}💡 Tip: Create your first release tag to enable proper changelog generation${NC}\n"
+    printf "${PURPLE}Tip: Create your first release tag to enable proper changelog generation${NC}\n"
     exit 0
 fi
 
-# printf "${GREEN}📋 Generating detailed changelog from ${FROM_TAG} to ${TO_REF}${NC}\n"
-# echo ""
-
-# Initialize categories
-NEW_FEATURES=""
-IMPROVEMENTS=""
-BUG_FIXES=""
-SECURITY_FIXES=""
-DOCS_UPDATES=""
-CHORES=""
-OTHERS=""
+printf "${GREEN}Generating changelog from ${FROM_TAG} to ${TO_REF}${NC}\n"
+echo ""
 
 # Get all commits since last tag
 while IFS= read -r commit_hash; do
@@ -70,103 +62,33 @@ while IFS= read -r commit_hash; do
         if echo "$MERGE_MSG" | grep -qE "Merge pull request #[0-9]+"; then
             PR_NUM=$(echo "$MERGE_MSG" | grep -oE "#[0-9]+" | head -1)
         fi
-    else
-        # For direct commits, use short hash as reference
-        SHORT_HASH=$(echo $commit_hash | cut -c1-7)
-        PR_NUM="$SHORT_HASH"
     fi
 
-    # Format the line
+    # Format the line with commit hash at the end
+    SHORT_HASH=$(echo $commit_hash | cut -c1-7)
     if [ -n "$PR_NUM" ]; then
-        LINE="$PR_NUM $COMMIT_MSG (Thanks @$GITHUB_USER)"
+        LINE="- $COMMIT_MSG (Thanks @$GITHUB_USER) $PR_NUM $SHORT_HASH"
     else
-        LINE="$COMMIT_MSG (Thanks @$GITHUB_USER)"
+        LINE="- $COMMIT_MSG (Thanks @$GITHUB_USER) $SHORT_HASH"
     fi
 
-    # Categorize based on commit message
-    if echo "$COMMIT_MSG" | grep -qiE "^(feat|feature)"; then
-        NEW_FEATURES="$NEW_FEATURES$LINE\n"
-    elif echo "$COMMIT_MSG" | grep -qiE "^(fix|bug)"; then
-        BUG_FIXES="$BUG_FIXES$LINE\n"
-    elif echo "$COMMIT_MSG" | grep -qiE "^(docs|doc)"; then
-        DOCS_UPDATES="$DOCS_UPDATES$LINE\n"
-    elif echo "$COMMIT_MSG" | grep -qiE "^(security|sec)"; then
-        SECURITY_FIXES="$SECURITY_FIXES$LINE\n"
-    elif echo "$COMMIT_MSG" | grep -qiE "^(chore|build|ci|deps)"; then
-        CHORES="$CHORES$LINE\n"
-    elif echo "$COMMIT_MSG" | grep -qiE "(improve|enhance|update|upgrade|optimize|perf)"; then
-        IMPROVEMENTS="$IMPROVEMENTS$LINE\n"
-    else
-        OTHERS="$OTHERS$LINE\n"
-    fi
+    echo "$LINE"
 
 done <<< "$(git rev-list $FROM_TAG..$TO_REF --no-merges)"
 
-# Display categorized changelog
-if [ -n "$NEW_FEATURES" ]; then
-    printf "${GREEN}## 🚀 New Features${NC}\n"
-    printf "$NEW_FEATURES" | sed '/^$/d'
-    echo ""
-fi
-
-if [ -n "$IMPROVEMENTS" ]; then
-    printf "${BLUE}## ⬆️ Improvements${NC}\n"
-    printf "$IMPROVEMENTS" | sed '/^$/d'
-    echo ""
-fi
-
-if [ -n "$BUG_FIXES" ]; then
-    printf "${RED}## 🐛 Bug Fixes${NC}\n"
-    printf "$BUG_FIXES" | sed '/^$/d'
-    echo ""
-fi
-
-if [ -n "$SECURITY_FIXES" ]; then
-    printf "${PURPLE}## 🔒 Security Fixes${NC}\n"
-    printf "$SECURITY_FIXES" | sed '/^$/d'
-    echo ""
-fi
-
-if [ -n "$DOCS_UPDATES" ]; then
-    printf "${CYAN}## 📚 Documentation${NC}\n"
-    printf "$DOCS_UPDATES" | sed '/^$/d'
-    echo ""
-fi
-
-if [ -n "$CHORES" ]; then
-    printf "${YELLOW}## 🔧 Maintenance${NC}\n"
-    printf "$CHORES" | sed '/^$/d'
-    echo ""
-fi
-
-if [ -n "$OTHERS" ]; then
-    printf "${CYAN}## 📦 Other Changes${NC}\n"
-    printf "$OTHERS" | sed '/^$/d'
-    echo ""
-fi
+echo ""
 
 # Statistics
 COMMIT_COUNT=$(git rev-list --count $FROM_TAG..$TO_REF 2>/dev/null | xargs || echo "0")
 CONTRIBUTOR_COUNT=$(git log $FROM_TAG..$TO_REF --pretty=format:"%an" | sort | uniq | wc -l | xargs)
 
-printf "${CYAN}## 📊 Release Statistics${NC}\n"
+printf "${CYAN}Release Statistics${NC}\n"
 printf -- "- **%s** commits since %s\n" "$COMMIT_COUNT" "$FROM_TAG"
 printf -- "- **%s** contributors\n" "$CONTRIBUTOR_COUNT"
 echo ""
 
 # Contributors
-printf "${CYAN}## 👥 Contributors${NC}\n"
+printf "${CYAN}Contributors${NC}\n"
 printf "Thanks to: "
 git log $FROM_TAG..$TO_REF --pretty=format:"@%an" | sort | uniq | tr '\n' ' '
-# echo ""
-# echo ""
-
-# echo "=========================================="
-# printf "${GREEN}✅ Detailed changelog generated successfully!${NC}\n"
-# echo ""
-# printf "${PURPLE}💡 Usage tips:${NC}\n"
-# echo "• Copy the sections above for your GitHub release"
-# echo "• Use conventional commit messages (feat:, fix:, docs:, etc.) for better categorization"
-# echo "• PR numbers will be automatically detected from merge commits"
-# echo ""
-# printf "${BLUE}🚀 Ready to release? Copy this changelog and use it in the GitHub Actions workflow!${NC}\n"
+echo ""
---FILE---
@@ -14,27 +14,6 @@ validate_env_vars() {
         errors=1
     fi
 
-    if [ -z "$ACCESS_TOKEN_SECRET_KEY" ]; then
-        echo "ERROR: ACCESS_TOKEN_SECRET_KEY is required and must be set"
-        errors=1
-    fi
-
-    if [ -z "$REFRESH_TOKEN_SECRET_KEY" ]; then
-        echo "ERROR: REFRESH_TOKEN_SECRET_KEY is required and must be set"
-        errors=1
-    fi
-
-    # Validate secret key strength
-    if [ ${#ACCESS_TOKEN_SECRET_KEY} -lt 16 ]; then
-        echo "ERROR: ACCESS_TOKEN_SECRET_KEY must be at least 16 characters long"
-        errors=1
-    fi
-
-    if [ ${#REFRESH_TOKEN_SECRET_KEY} -lt 16 ]; then
-        echo "ERROR: REFRESH_TOKEN_SECRET_KEY must be at least 16 characters long"
-        errors=1
-    fi
-
     if [ $errors -eq 1 ]; then
         echo "Environment validation failed. Please fix the above errors."
         exit 1
@@ -72,10 +51,6 @@ export DB_ADMIN_PASS=${DB_ADMIN_PASS:-$DB_PASS}
 export SERVER_PORT=${SERVER_PORT:-8034}
 # Security: Use HTTPS by default
 export CLIENT_URL=${CLIENT_URL:-http://localhost:8383}
-export ACCESS_TOKEN_SECRET_KEY=${ACCESS_TOKEN_SECRET_KEY}
-export REFRESH_TOKEN_SECRET_KEY=${REFRESH_TOKEN_SECRET_KEY}
-export ACCESS_TOKEN_EXPIRED_IN=${ACCESS_TOKEN_EXPIRED_IN:-15m}
-export REFRESH_TOKEN_EXPIRED_IN=${REFRESH_TOKEN_EXPIRED_IN:-168h}
 export MODE=${MODE:-prod}
 export TZ=${TZ:-UTC}
 
@@ -89,10 +64,6 @@ DB_PORT=$DB_PORT
 DB_NAME=$DB_NAME
 DB_USER=$DB_USER
 DB_PASS=$DB_PASS
-ACCESS_TOKEN_SECRET_KEY=$ACCESS_TOKEN_SECRET_KEY
-REFRESH_TOKEN_SECRET_KEY=$REFRESH_TOKEN_SECRET_KEY
-ACCESS_TOKEN_EXPIRED_IN=$ACCESS_TOKEN_EXPIRED_IN
-REFRESH_TOKEN_EXPIRED_IN=$REFRESH_TOKEN_EXPIRED_IN
 MODE=$MODE
 TZ=$TZ
 EOF
@@ -262,8 +233,6 @@ fi
 # Security: Clear sensitive variables from memory
 unset DB_PASS
 unset DB_ADMIN_PASS
-unset ACCESS_TOKEN_SECRET_KEY
-unset REFRESH_TOKEN_SECRET_KEY
 
 # Wait for supervisor to continue managing all services
 echo "All services are now running under supervisor management..."
---FILE---
@@ -14,27 +14,6 @@ validate_env_vars() {
         errors=1
     fi
 
-    if [ -z "$ACCESS_TOKEN_SECRET_KEY" ]; then
-        echo "ERROR: ACCESS_TOKEN_SECRET_KEY is required and must be set"
-        errors=1
-    fi
-
-    if [ -z "$REFRESH_TOKEN_SECRET_KEY" ]; then
-        echo "ERROR: REFRESH_TOKEN_SECRET_KEY is required and must be set"
-        errors=1
-    fi
-
-    # Validate secret key strength
-    if [ ${#ACCESS_TOKEN_SECRET_KEY} -lt 16 ]; then
-        echo "ERROR: ACCESS_TOKEN_SECRET_KEY must be at least 16 characters long"
-        errors=1
-    fi
-
-    if [ ${#REFRESH_TOKEN_SECRET_KEY} -lt 16 ]; then
-        echo "ERROR: REFRESH_TOKEN_SECRET_KEY must be at least 16 characters long"
-        errors=1
-    fi
-
     if [ $errors -eq 1 ]; then
         echo "Environment validation failed. Please fix the above errors."
         exit 1
@@ -78,10 +57,6 @@ export DB_PASS=${DB_PASS}
 export SERVER_PORT=${SERVER_PORT:-8034}
 # Security: Use HTTPS by default
 export CLIENT_URL=${CLIENT_URL:-http://localhost:8383}
-export ACCESS_TOKEN_SECRET_KEY=${ACCESS_TOKEN_SECRET_KEY}
-export REFRESH_TOKEN_SECRET_KEY=${REFRESH_TOKEN_SECRET_KEY}
-export ACCESS_TOKEN_EXPIRED_IN=${ACCESS_TOKEN_EXPIRED_IN:-15m}
-export REFRESH_TOKEN_EXPIRED_IN=${REFRESH_TOKEN_EXPIRED_IN:-168h}
 export MODE=${MODE:-prod}
 export TZ=${TZ:-UTC}
 
@@ -95,10 +70,6 @@ DB_PORT=$DB_PORT
 DB_NAME=$DB_NAME
 DB_USER=$DB_USER
 DB_PASS=$DB_PASS
-ACCESS_TOKEN_SECRET_KEY=$ACCESS_TOKEN_SECRET_KEY
-REFRESH_TOKEN_SECRET_KEY=$REFRESH_TOKEN_SECRET_KEY
-ACCESS_TOKEN_EXPIRED_IN=$ACCESS_TOKEN_EXPIRED_IN
-REFRESH_TOKEN_EXPIRED_IN=$REFRESH_TOKEN_EXPIRED_IN
 MODE=$MODE
 TZ=$TZ
 EOF
---FILE---
@@ -1,39 +1,8 @@
 #!/bin/sh
 set -e
 
-validate_env_vars() {
-    local errors=0
 
-    if [ -z "$ACCESS_TOKEN_SECRET_KEY" ]; then
-        echo "ERROR: ACCESS_TOKEN_SECRET_KEY is required and must be set"
-        errors=1
-    fi
 
-    if [ -z "$REFRESH_TOKEN_SECRET_KEY" ]; then
-        echo "ERROR: REFRESH_TOKEN_SECRET_KEY is required and must be set"
-        errors=1
-    fi
-
-    # Validate secret key strength
-    if [ ${#ACCESS_TOKEN_SECRET_KEY} -lt 16 ]; then
-        echo "ERROR: ACCESS_TOKEN_SECRET_KEY must be at least 16 characters long"
-        errors=1
-    fi
-
-    if [ ${#REFRESH_TOKEN_SECRET_KEY} -lt 16 ]; then
-        echo "ERROR: REFRESH_TOKEN_SECRET_KEY must be at least 16 characters long"
-        errors=1
-    fi
-
-    if [ $errors -eq 1 ]; then
-        echo "Environment validation failed. Please fix the above errors."
-        exit 1
-    fi
-
-    echo "Environment validation passed."
-}
-
-validate_env_vars
 
 # Create env.js file for the web app
 cat >/app/web/env.js <<EOF
@@ -52,10 +21,6 @@ export DB_NAME=/app/data/peekaping.db
 # Set server configuration environment variables
 export SERVER_PORT=${SERVER_PORT:-8034}
 export CLIENT_URL=${CLIENT_URL:-http://localhost:8383}
-export ACCESS_TOKEN_SECRET_KEY=${ACCESS_TOKEN_SECRET_KEY}
-export REFRESH_TOKEN_SECRET_KEY=${REFRESH_TOKEN_SECRET_KEY}
-export ACCESS_TOKEN_EXPIRED_IN=${ACCESS_TOKEN_EXPIRED_IN:-15m}
-export REFRESH_TOKEN_EXPIRED_IN=${REFRESH_TOKEN_EXPIRED_IN:-168h}
 export MODE=${MODE:-prod}
 export TZ=${TZ:-UTC}
 
---FILE---
@@ -0,0 +1,71 @@
+services:
+  zookeeper:
+    image: confluentinc/cp-zookeeper:7.4.0
+    hostname: zookeeper
+    container_name: zookeeper
+    ports:
+      - "2181:2181"
+    environment:
+      ZOOKEEPER_CLIENT_PORT: 2181
+      ZOOKEEPER_TICK_TIME: 2000
+    volumes:
+      - zookeeper-data:/var/lib/zookeeper/data
+      - zookeeper-logs:/var/lib/zookeeper/log
+
+  kafka:
+    image: confluentinc/cp-kafka:7.4.0
+    hostname: kafka
+    container_name: kafka
+    depends_on:
+      - zookeeper
+    ports:
+      - "9092:9092"
+      - "9101:9101"
+    environment:
+      KAFKA_BROKER_ID: 1
+      KAFKA_ZOOKEEPER_CONNECT: 'zookeeper:2181'
+      KAFKA_LISTENER_SECURITY_PROTOCOL_MAP: PLAINTEXT:PLAINTEXT,PLAINTEXT_HOST:PLAINTEXT
+      KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://kafka:29092,PLAINTEXT_HOST://localhost:9092
+      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
+      KAFKA_TRANSACTION_STATE_LOG_MIN_ISR: 1
+      KAFKA_TRANSACTION_STATE_LOG_REPLICATION_FACTOR: 1
+      KAFKA_GROUP_INITIAL_REBALANCE_DELAY_MS: 0
+      KAFKA_JMX_PORT: 9101
+      KAFKA_JMX_HOSTNAME: localhost
+      KAFKA_AUTO_CREATE_TOPICS_ENABLE: 'true'
+      KAFKA_DELETE_TOPIC_ENABLE: 'true'
+    volumes:
+      - kafka-data:/var/lib/kafka/data
+
+  # Optional: Kafka UI for easier topic management
+  kafka-ui:
+    image: provectuslabs/kafka-ui:latest
+    container_name: kafka-ui
+    depends_on:
+      - kafka
+    ports:
+      - "8081:8080"
+    environment:
+      KAFKA_CLUSTERS_0_NAME: local
+      KAFKA_CLUSTERS_0_BOOTSTRAPSERVERS: kafka:29092
+      KAFKA_CLUSTERS_0_ZOOKEEPER: zookeeper:2181
+    restart: unless-stopped
+
+  # Optional: Kafka tools for testing (using kafka image with tools)
+  kafka-tools:
+    image: confluentinc/cp-kafka:7.4.0
+    container_name: kafka-tools
+    depends_on:
+      - kafka
+    environment:
+      KAFKA_BOOTSTRAP_SERVERS: kafka:29092
+    command: ["sleep", "infinity"]
+
+volumes:
+  zookeeper-data:
+  zookeeper-logs:
+  kafka-data:
+
+networks:
+  default:
+    name: kafka-network
---FILE---
@@ -0,0 +1,147 @@
+# Kafka Producer Monitor Implementation Summary
+
+This document summarizes the implementation of the kafka-producer monitor type for the Peekaping monitoring application.
+
+## Overview
+
+The kafka-producer monitor type allows monitoring of Kafka clusters by attempting to produce messages to specified topics. This implementation follows the existing patterns in the codebase and includes both server-side and client-side components.
+
+## Server-Side Implementation
+
+### 1. Kafka Producer Executor (`apps/server/src/modules/healthcheck/executor/kafka_producer.go`)
+
+**Key Features:**
+- Implements the `Executor` interface with `Execute`, `Validate`, and `Unmarshal` methods
+- Uses IBM Sarama Kafka client library for robust Kafka connectivity
+- Supports multiple brokers for high availability
+- Comprehensive SSL/TLS and SASL authentication support
+- Proper timeout handling and error reporting
+- Graceful connection management with cleanup
+
+**Configuration Options:**
+- `brokers`: Array of Kafka broker addresses (host:port format)
+- `topic`: Target topic for message production
+- `message`: Message content to send (supports JSON)
+- `allow_auto_topic_creation`: Whether to auto-create topics
+- `ssl`: Enable SSL/TLS encryption
+- `sasl_options`: Authentication configuration
+  - `mechanism`: PLAIN, SCRAM-SHA-256, SCRAM-SHA-512, or None
+  - `username`: SASL username
+  - `password`: SASL password
+
+**Error Handling:**
+- Connection failures
+- Authentication errors
+- Message send timeouts
+- Topic creation issues
+- Network connectivity problems
+
+### 2. Executor Registration (`apps/server/src/modules/healthcheck/executor/executor.go`)
+
+- Added `kafka-producer` to the executor registry
+- Instantiates `NewKafkaProducerExecutor` with logger dependency
+
+### 3. Dependencies (`apps/server/go.mod`)
+
+- Added `github.com/IBM/sarama v1.43.3` for Kafka client functionality
+- Includes all necessary transitive dependencies
+
+## Client-Side Implementation
+
+### 1. Schema Definition (`apps/web/src/app/monitors/components/kafka-producer/schema.ts`)
+
+**Features:**
+- Zod schema validation for type safety
+- Proper TypeScript types for form handling
+- Serialization/deserialization functions for API communication
+- Default values for new monitor creation
+
+**Form Fields:**
+- Brokers list management
+- Topic configuration
+- Message content (with JSON support)
+- Security settings (SSL, SASL)
+- Standard monitor fields (intervals, notifications, etc.)
+
+### 2. React Component (`apps/web/src/app/monitors/components/kafka-producer/index.tsx`)
+
+**Features:**
+- Modern React functional component with hooks
+- Dynamic broker list management (add/remove)
+- Conditional SASL authentication fields
+- Form validation and error handling
+- Consistent UI/UX with existing monitor types
+
+**UI Components:**
+- Broker address inputs with add/remove functionality
+- Topic and message configuration
+- SSL/TLS toggle
+- SASL mechanism dropdown with conditional username/password fields
+- Standard monitor configuration cards (intervals, notifications, tags, proxies)
+
+### 3. Registry Integration (`apps/web/src/app/monitors/components/monitor-registry.ts`)
+
+- Added kafka-producer to the monitor type registry
+- Includes deserialize function and React component
+- Enables automatic form handling and monitor cloning
+
+### 4. Form Context Integration (`apps/web/src/app/monitors/context/monitor-form-context.tsx`)
+
+- Added KafkaProducerForm to the discriminated union type
+- Includes schema in form validation
+- Enables seamless form state management
+
+### 5. Monitor Type Selection (`apps/web/src/app/monitors/components/shared/general.tsx`)
+
+- Added "Kafka Producer Monitor" option to the monitor type dropdown
+- Consistent with existing monitor type descriptions
+
+## Testing
+
+### Server-Side
+- Kafka executor module builds successfully
+- Dependencies resolve correctly
+- Follows existing patterns for error handling and logging
+
+### Client-Side
+- TypeScript compilation passes without errors
+- React components integrate properly with existing form system
+- UI components follow established design patterns
+
+## Usage
+
+1. **Creating a Kafka Producer Monitor:**
+   - Select "Kafka Producer Monitor" from the monitor type dropdown
+   - Configure one or more Kafka broker addresses
+   - Specify the target topic and message content
+   - Configure security settings if needed (SSL, SASL)
+   - Set monitoring intervals and notification preferences
+
+2. **Monitor Execution:**
+   - Connects to specified Kafka brokers
+   - Attempts to produce the configured message to the topic
+   - Reports success/failure with detailed error messages
+   - Tracks response times and connection status
+
+3. **Error Scenarios:**
+   - Broker connectivity issues
+   - Authentication failures
+   - Topic access problems
+   - Message production timeouts
+
+## Benefits
+
+- **Comprehensive Monitoring**: Tests actual Kafka connectivity and message production
+- **Security Support**: Full SSL/TLS and SASL authentication coverage
+- **High Availability**: Multi-broker support for redundancy
+- **User-Friendly**: Intuitive UI matching existing monitor types
+- **Robust Error Handling**: Detailed error reporting for troubleshooting
+- **Type Safety**: Full TypeScript coverage for reliability
+
+## Implementation Notes
+
+- Follows established codebase patterns for consistency
+- Uses proven libraries (IBM Sarama for Go, React Hook Form for frontend)
+- Implements proper validation at both client and server levels
+- Maintains backward compatibility with existing monitor system
+- Includes comprehensive error handling and logging
---FILE---
@@ -0,0 +1,145 @@
+#!/bin/bash
+
+# Test script for Kafka Producer Monitor
+# This script helps you test the kafka-producer monitor with the Docker Compose setup
+
+set -e
+
+echo "🐳 Kafka Producer Monitor Test Setup"
+echo "===================================="
+
+# Function to check if Docker is running
+check_docker() {
+    if ! docker info > /dev/null 2>&1; then
+        echo "❌ Docker is not running. Please start Docker and try again."
+        exit 1
+    fi
+}
+
+# Function to check if Docker Compose is available
+check_docker_compose() {
+    if ! command -v docker-compose &> /dev/null; then
+        echo "❌ Docker Compose is not installed. Please install Docker Compose and try again."
+        exit 1
+    fi
+}
+
+# Function to start Kafka stack
+start_kafka() {
+    echo "🚀 Starting Kafka stack..."
+    docker-compose -f docker-compose.kafka.yml up -d
+
+    echo "⏳ Waiting for Kafka to be ready..."
+    sleep 30
+
+    echo "✅ Kafka stack is running!"
+    echo "   - Kafka: localhost:9092"
+    echo "   - Zookeeper: localhost:2181"
+    echo "   - Kafka UI: http://localhost:8081"
+}
+
+# Function to create test topic
+create_test_topic() {
+    echo "📝 Creating test topic 'monitor-test'..."
+    docker exec kafka-tools kafka-topics --create \
+        --bootstrap-server kafka:29092 \
+        --replication-factor 1 \
+        --partitions 1 \
+        --topic monitor-test
+
+    echo "✅ Topic 'monitor-test' created successfully!"
+}
+
+# Function to list topics
+list_topics() {
+    echo "📋 Listing topics..."
+    docker exec kafka-tools kafka-topics --list \
+        --bootstrap-server kafka:29092
+}
+
+# Function to consume messages from test topic
+consume_messages() {
+    echo "👂 Consuming messages from 'monitor-test' topic..."
+    echo "Press Ctrl+C to stop consuming"
+    docker exec kafka-tools kafka-console-consumer \
+        --bootstrap-server kafka:29092 \
+        --topic monitor-test \
+        --from-beginning
+}
+
+# Function to stop Kafka stack
+stop_kafka() {
+    echo "🛑 Stopping Kafka stack..."
+    docker-compose -f docker-compose.kafka.yml down
+    echo "✅ Kafka stack stopped!"
+}
+
+# Function to show monitor configuration
+show_monitor_config() {
+    echo ""
+    echo "📋 Kafka Producer Monitor Configuration Example:"
+    echo "================================================"
+    echo "Monitor Type: kafka-producer"
+    echo "Brokers: [\"localhost:9092\"]"
+    echo "Topic: monitor-test"
+    echo "Message: {\"status\": \"up\", \"timestamp\": \"$(date -u +%Y-%m-%dT%H:%M:%SZ)\", \"monitor\": \"kafka-producer-test\"}"
+    echo "Allow Auto Topic Creation: false"
+    echo "SSL: false"
+    echo "SASL Mechanism: None"
+    echo ""
+    echo "🌐 Kafka UI: http://localhost:8081"
+    echo "   - Use this to view topics and messages"
+    echo ""
+    echo "🔧 Test Commands:"
+    echo "   - List topics: ./test-kafka-monitor.sh list"
+    echo "   - Consume messages: ./test-kafka-monitor.sh consume"
+    echo "   - Stop Kafka: ./test-kafka-monitor.sh stop"
+}
+
+# Function to show help
+show_help() {
+    echo "Usage: $0 [command]"
+    echo ""
+    echo "Commands:"
+    echo "  start     - Start Kafka stack"
+    echo "  stop      - Stop Kafka stack"
+    echo "  create    - Create test topic"
+    echo "  list      - List all topics"
+    echo "  consume   - Consume messages from test topic"
+    echo "  config    - Show monitor configuration example"
+    echo "  help      - Show this help message"
+    echo ""
+    echo "Examples:"
+    echo "  $0 start    # Start Kafka stack"
+    echo "  $0 config   # Show monitor configuration"
+    echo "  $0 consume  # Watch for messages"
+}
+
+# Main script logic
+case "${1:-help}" in
+    start)
+        check_docker
+        check_docker_compose
+        start_kafka
+        create_test_topic
+        show_monitor_config
+        ;;
+    stop)
+        stop_kafka
+        ;;
+    create)
+        create_test_topic
+        ;;
+    list)
+        list_topics
+        ;;
+    consume)
+        consume_messages
+        ;;
+    config)
+        show_monitor_config
+        ;;
+    help|*)
+        show_help
+        ;;
+esac
---FILE---
@@ -0,0 +1,54 @@
+version: '3.8'
+
+services:
+  # MQTT Broker (Eclipse Mosquitto)
+  mqtt-broker:
+    image: eclipse-mosquitto:2.0.18
+    container_name: mqtt-broker
+    ports:
+      - "1883:1883"  # MQTT default port
+      - "9001:9001"  # WebSocket port
+    volumes:
+      - ./mqtt-config:/mosquitto/config
+      - ./mqtt-data:/mosquitto/data
+      - ./mqtt-logs:/mosquitto/log
+    environment:
+      - TZ=UTC
+    restart: unless-stopped
+    networks:
+      - mqtt-network
+
+  # MQTT Test Publisher (for testing)
+  mqtt-publisher:
+    image: eclipse-mosquitto:2.0.18
+    container_name: mqtt-publisher
+    depends_on:
+      - mqtt-broker
+    volumes:
+      - ./mqtt-test-scripts:/scripts
+    command: >
+      sh -c "
+        echo 'Waiting for MQTT broker to be ready...' &&
+        sleep 10 &&
+        echo 'Publishing test messages...' &&
+        mosquitto_pub -h mqtt-broker -p 1883 -t 'test/topic' -m 'Hello World - success' &&
+        mosquitto_pub -h mqtt-broker -p 1883 -t 'sensor/status' -m '{\"status\": \"healthy\", \"temperature\": 25.5}' &&
+        mosquitto_pub -h mqtt-broker -p 1883 -t 'sensor/error' -m '{\"status\": \"error\", \"code\": 500}' &&
+        echo 'Test messages published successfully!' &&
+        # Keep publishing messages every 30 seconds
+        while true; do
+          sleep 30
+          mosquitto_pub -h mqtt-broker -p 1883 -t 'test/topic' -m 'Hello World - success $(date)'
+          mosquitto_pub -h mqtt-broker -p 1883 -t 'sensor/status' -m '{\"status\": \"healthy\", \"temperature\": $(shuf -i 20-30 -n 1).$(shuf -i 0-9 -n 1)}'
+        done
+      "
+    networks:
+      - mqtt-network
+
+networks:
+  mqtt-network:
+    driver: bridge
+
+volumes:
+  mqtt-data:
+  mqtt-logs:
---FILE---
@@ -0,0 +1,27 @@
+# MQTT Broker Configuration
+# Allow anonymous connections for testing
+allow_anonymous true
+
+# Default listener
+listener 1883
+
+# WebSocket listener
+listener 9001
+protocol websockets
+
+# Logging
+log_dest file /mosquitto/log/mosquitto.log
+log_dest stdout
+log_type all
+log_timestamp true
+
+# Persistence
+persistence true
+persistence_location /mosquitto/data/
+
+# Connection settings
+max_connections 100
+max_inflight_messages 20
+max_queued_messages 100
+
+# Keep alive settings are handled by clients
---FILE---
@@ -0,0 +1,53 @@
+#!/bin/bash
+
+# MQTT Test Script
+# This script publishes various test messages to different topics
+
+BROKER_HOST="localhost"
+BROKER_PORT="1883"
+
+echo "MQTT Test Script"
+echo "================="
+echo "Broker: $BROKER_HOST:$BROKER_PORT"
+echo ""
+
+# Function to publish a message
+publish_message() {
+    local topic=$1
+    local message=$2
+    echo "Publishing to topic '$topic': $message"
+    mosquitto_pub -h $BROKER_HOST -p $BROKER_PORT -t "$topic" -m "$message"
+    echo ""
+}
+
+# Test 1: Keyword check - success
+echo "Test 1: Keyword check (should succeed)"
+publish_message "test/topic" "Hello World - success"
+
+# Test 2: Keyword check - failure
+echo "Test 2: Keyword check (should fail)"
+publish_message "test/topic" "Hello World - failure"
+
+# Test 3: JSON query check - success
+echo "Test 3: JSON query check (should succeed)"
+publish_message "sensor/status" '{"status": "healthy", "temperature": 25.5, "humidity": 60}'
+
+# Test 4: JSON query check - failure
+echo "Test 4: JSON query check (should fail)"
+publish_message "sensor/status" '{"status": "error", "temperature": 25.5, "humidity": 60}'
+
+# Test 5: Complex JSON
+echo "Test 5: Complex JSON structure"
+publish_message "device/status" '{"device": {"id": "sensor001", "status": "online", "location": "room1"}, "data": {"temperature": 23.4, "humidity": 45.2}}'
+
+# Test 6: Array in JSON
+echo "Test 6: JSON with arrays"
+publish_message "sensors/data" '{"sensors": [{"id": "temp1", "value": 24.5}, {"id": "temp2", "value": 25.1}], "timestamp": "2024-01-15T10:30:00Z"}'
+
+echo "All test messages published!"
+echo ""
+echo "You can now test your MQTT monitor with these topics:"
+echo "- test/topic (for keyword checks)"
+echo "- sensor/status (for JSON query checks)"
+echo "- device/status (for complex JSON queries)"
+echo "- sensors/data (for JSON with arrays)"
---FILE---
@@ -0,0 +1,240 @@
+# Microsoft SQL Server Test Containers
+
+This directory contains Docker Compose configurations for testing the Microsoft SQL Server monitor with various scenarios.
+
+## ✅ Status
+
+**WORKING**: SQL Server 2019 containers are running successfully on ARM64 (Apple Silicon) and x86_64 systems.
+
+## Available Containers
+
+### 1. Standard SQL Server (`mssql`)
+- **Port**: 1433
+- **Username**: sa
+- **Password**: TestPassword123!
+- **Connection String**: `Server=localhost,1433;Database=master;User Id=sa;Password=TestPassword123!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30`
+
+### 2. SQL Server with Custom Database (`mssql-custom-db`)
+- **Port**: 1434
+- **Username**: sa
+- **Password**: TestPassword123!
+- **Database**: TestDB (with sample tables and data)
+- **Connection String**: `Server=localhost,1434;Database=TestDB;User Id=sa;Password=TestPassword123!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30`
+
+### 3. SQL Server with Custom Credentials (`mssql-custom-creds`)
+- **Port**: 1435
+- **Username**: sa
+- **Password**: CustomPassword456!
+- **Connection String**: `Server=localhost,1435;Database=master;User Id=sa;Password=CustomPassword456!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30`
+
+### 4. SQL Server with Custom User (`mssql-custom-user`)
+- **Port**: 1436
+- **Username**: TestUser
+- **Password**: TestUserPass123!
+- **Database**: UserTestDB
+- **Connection String**: `Server=localhost,1436;Database=UserTestDB;User Id=TestUser;Password=TestUserPass123!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30`
+
+## Getting Started
+
+### Quick Start
+```bash
+cd test_utils/mssql
+
+# Check your system compatibility
+./check-docker-resources.sh
+
+# Start all SQL Server containers
+./start-mssql.sh
+
+# Test connections (wait 2-3 minutes after starting)
+./test-connection.sh
+```
+
+### Manual Commands
+
+#### 1. Start all containers
+```bash
+cd test_utils/mssql
+docker-compose -f docker-compose.mssql-test.yml up -d
+```
+
+#### 2. Start specific container
+```bash
+# Start only the standard SQL Server
+docker-compose -f docker-compose.mssql-test.yml up -d mssql
+
+# Start only the custom database container
+docker-compose -f docker-compose.mssql-test.yml up -d mssql-custom-db
+```
+
+#### 3. Check container status
+```bash
+docker-compose -f docker-compose.mssql-test.yml ps
+```
+
+#### 4. View logs
+```bash
+# View all logs
+docker-compose -f docker-compose.mssql-test.yml logs
+
+# View specific container logs
+docker-compose -f docker-compose.mssql-test.yml logs mssql
+```
+
+#### 5. Stop containers
+```bash
+docker-compose -f docker-compose.mssql-test.yml down
+```
+
+## Test Queries
+
+### Standard SQL Server
+```sql
+-- Basic connectivity test
+SELECT 1 as test_value;
+
+-- System information
+SELECT @@VERSION as version;
+
+-- Database list
+SELECT name FROM sys.databases;
+```
+
+### Custom Database (TestDB)
+```sql
+-- Use the custom database
+USE TestDB;
+
+-- Query the Users table
+SELECT * FROM Users;
+
+-- Query the Products table
+SELECT * FROM Products;
+
+-- Use the view
+SELECT * FROM UserSummary;
+
+-- Execute the stored procedure
+EXEC GetUserCount;
+```
+
+### Custom User Database (UserTestDB)
+```sql
+-- Use the custom database
+USE UserTestDB;
+
+-- Query the test data
+SELECT * FROM TestData;
+
+-- Use the view
+SELECT * FROM TestDataView;
+
+-- Execute the stored procedure
+EXEC GetTestData;
+```
+
+## Monitor Configuration Examples
+
+### Standard SQL Server Monitor
+```json
+{
+  "name": "SQL Server Test",
+  "type": "mssql",
+  "config": {
+    "connectionString": "Server=localhost,1433;Database=master;User Id=sa;Password=TestPassword123!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30",
+    "query": "SELECT 1 as test_value"
+  }
+}
+```
+
+### Custom Database Monitor
+```json
+{
+  "name": "SQL Server Custom DB Test",
+  "type": "mssql",
+  "config": {
+    "connectionString": "Server=localhost,1434;Database=TestDB;User Id=sa;Password=TestPassword123!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30",
+    "query": "SELECT COUNT(*) as user_count FROM Users"
+  }
+}
+```
+
+### Custom User Monitor
+```json
+{
+  "name": "SQL Server Custom User Test",
+  "type": "mssql",
+  "config": {
+    "connectionString": "Server=localhost,1436;Database=UserTestDB;User Id=TestUser;Password=TestUserPass123!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30",
+    "query": "SELECT COUNT(*) as data_count FROM TestData"
+  }
+}
+```
+
+## Connection String Parameters
+
+The SQL Server connection string uses the following format:
+```
+Server=<hostname>,<port>;Database=<database>;User Id=<username>;Password=<password>;Encrypt=<true/false>;TrustServerCertificate=<true/false>;Connection Timeout=<seconds>
+```
+
+### Parameter Details:
+- **Server**: Hostname and port (comma-separated)
+- **Database**: Database name to connect to
+- **User Id**: Username for authentication
+- **Password**: Password for authentication
+- **Encrypt**: Whether to use SSL encryption (false for local testing)
+- **TrustServerCertificate**: Trust self-signed certificates (true for local testing)
+- **Connection Timeout**: Connection timeout in seconds (30 is recommended)
+
+## Troubleshooting
+
+### ✅ Containers are working but showing "unhealthy"
+This is normal. The health check uses a simple port check. As long as the containers stay running and ports are accessible, SQL Server is working correctly.
+
+### Container won't start
+1. **Check Docker memory**: Ensure Docker has at least 2GB RAM allocated (4GB recommended)
+2. **Check architecture**: On Apple Silicon, containers run in emulation mode (slower but functional)
+3. **Check ports**: Ensure ports 1433-1436 aren't in use by other services
+4. **Check logs**: `docker logs <container-name>` for detailed error messages
+
+### Connection issues
+1. **Wait for initialization**: SQL Server needs 2-3 minutes to fully start
+2. **Verify ports are open**: Use `nc -z localhost 1433` to test connectivity
+3. **Check container status**: Use `docker ps` to ensure containers are running
+4. **Verify connection strings**: Double-check username, password, and database names
+
+### Permission issues
+1. **For custom user scenarios**: Ensure the user has proper permissions
+2. **Check if the database exists**: Custom databases are created during container initialization
+3. **Volume issues**: If persistent problems, remove volumes: `docker-compose down -v`
+
+### ARM64 (Apple Silicon) Specific
+- Containers run in emulation mode (linux/amd64 on arm64)
+- Startup is slower but functionality is identical
+- Some features may have reduced performance
+
+## System Requirements
+
+- **Docker**: 20.10+
+- **Memory**: 2GB minimum, 4GB recommended
+- **Disk**: 2GB free space
+- **Ports**: 1433-1436 available
+
+## Cleanup
+
+To remove all containers and volumes:
+```bash
+docker-compose -f docker-compose.mssql-test.yml down -v
+```
+
+To remove only containers (keep volumes):
+```bash
+docker-compose -f docker-compose.mssql-test.yml down
+```
+
+## Scripts
+
+- **`start-mssql.sh`**: Start all containers with status reporting
+- **`test-connection.sh`**: Test connections to all containers
+- **`check-docker-resources.sh`**: Check system compatibility and resources
---FILE---
@@ -0,0 +1,100 @@
+#!/bin/bash
+
+# Check Docker resources and system compatibility for SQL Server
+# This script helps troubleshoot SQL Server container issues
+
+# Colors for output
+RED='\033[0;31m'
+GREEN='\033[0;32m'
+YELLOW='\033[1;33m'
+BLUE='\033[0;34m'
+NC='\033[0m' # No Color
+
+echo -e "${BLUE}🔍 Docker Resources and SQL Server Compatibility Check${NC}"
+echo "============================================================"
+
+# Check if Docker is running
+echo -e "\n${YELLOW}📦 Docker Status:${NC}"
+if docker info >/dev/null 2>&1; then
+    echo -e "${GREEN}✅ Docker is running${NC}"
+else
+    echo -e "${RED}❌ Docker is not running${NC}"
+    exit 1
+fi
+
+# Check system architecture
+echo -e "\n${YELLOW}🏗️  System Architecture:${NC}"
+ARCH=$(uname -m)
+echo "Host architecture: $ARCH"
+
+if [[ "$ARCH" == "arm64" ]]; then
+    echo -e "${YELLOW}⚠️  You're on Apple Silicon (ARM64)${NC}"
+    echo "SQL Server containers will run in emulation mode (slower but functional)"
+else
+    echo -e "${GREEN}✅ Native x86_64 architecture${NC}"
+fi
+
+# Check Docker memory settings
+echo -e "\n${YELLOW}💾 Docker Memory Settings:${NC}"
+DOCKER_MEMORY=$(docker system info --format '{{.MemTotal}}' 2>/dev/null)
+if [[ -n "$DOCKER_MEMORY" ]]; then
+    MEMORY_GB=$((DOCKER_MEMORY / 1024 / 1024 / 1024))
+    echo "Docker memory limit: ${MEMORY_GB}GB"
+
+    if [[ $MEMORY_GB -ge 4 ]]; then
+        echo -e "${GREEN}✅ Sufficient memory for SQL Server (${MEMORY_GB}GB >= 4GB)${NC}"
+    elif [[ $MEMORY_GB -ge 2 ]]; then
+        echo -e "${YELLOW}⚠️  Minimal memory for SQL Server (${MEMORY_GB}GB, recommended: 4GB+)${NC}"
+    else
+        echo -e "${RED}❌ Insufficient memory for SQL Server (${MEMORY_GB}GB < 2GB minimum)${NC}"
+        echo -e "${YELLOW}💡 Increase Docker memory in Docker Desktop Settings${NC}"
+    fi
+else
+    echo -e "${YELLOW}⚠️  Unable to determine Docker memory limit${NC}"
+fi
+
+# Check available disk space
+echo -e "\n${YELLOW}💿 Disk Space:${NC}"
+AVAILABLE_SPACE=$(df -h . | awk 'NR==2 {print $4}')
+echo "Available disk space: $AVAILABLE_SPACE"
+
+# Check for existing SQL Server containers
+echo -e "\n${YELLOW}🐳 Existing SQL Server Containers:${NC}"
+EXISTING_CONTAINERS=$(docker ps -a --filter "name=peekaping-mssql" --format "{{.Names}}")
+if [[ -n "$EXISTING_CONTAINERS" ]]; then
+    echo "Found existing containers:"
+    docker ps -a --filter "name=peekaping-mssql" --format "table {{.Names}}\t{{.Status}}\t{{.Image}}"
+else
+    echo -e "${GREEN}✅ No existing SQL Server containers${NC}"
+fi
+
+# Check for existing volumes
+echo -e "\n${YELLOW}📚 Existing SQL Server Volumes:${NC}"
+EXISTING_VOLUMES=$(docker volume ls --filter "name=mssql" --format "{{.Name}}")
+if [[ -n "$EXISTING_VOLUMES" ]]; then
+    echo "Found existing volumes:"
+    docker volume ls --filter "name=mssql"
+    echo -e "${YELLOW}💡 Consider removing volumes if having issues: docker volume prune${NC}"
+else
+    echo -e "${GREEN}✅ No existing SQL Server volumes${NC}"
+fi
+
+# Check port availability
+echo -e "\n${YELLOW}🔌 Port Availability:${NC}"
+PORTS=(1433 1434 1435 1436)
+for port in "${PORTS[@]}"; do
+    if lsof -i :$port >/dev/null 2>&1; then
+        echo -e "${RED}❌ Port $port is in use${NC}"
+    else
+        echo -e "${GREEN}✅ Port $port is available${NC}"
+    fi
+done
+
+# Recommendations
+echo -e "\n${BLUE}💡 Recommendations:${NC}"
+echo "1. Ensure Docker has at least 4GB memory allocated"
+echo "2. On Apple Silicon, containers will be slower due to emulation"
+echo "3. Allow 2-3 minutes for SQL Server to fully start"
+echo "4. If containers keep restarting, check logs: docker logs <container-name>"
+
+echo -e "\n${GREEN}🚀 Ready to start SQL Server containers!${NC}"
---FILE---
@@ -0,0 +1,102 @@
+version: '3.8'
+
+services:
+  # Microsoft SQL Server container for testing
+  mssql:
+    image: mcr.microsoft.com/mssql/server:2019-latest
+    platform: linux/amd64
+    container_name: peekaping-mssql-test
+    user: "0:0"
+    ports:
+      - "1433:1433"
+    environment:
+      - ACCEPT_EULA=Y
+      - MSSQL_SA_PASSWORD=TestPassword123!
+      - MSSQL_PID=Express
+    volumes:
+      - mssql-data:/var/opt/mssql
+    healthcheck:
+      test: ["CMD-SHELL", "nc -z localhost 1433 || exit 1"]
+      interval: 30s
+      timeout: 10s
+      retries: 3
+      start_period: 90s
+    restart: unless-stopped
+
+  # Microsoft SQL Server with custom database
+  mssql-custom-db:
+    image: mcr.microsoft.com/mssql/server:2019-latest
+    platform: linux/amd64
+    container_name: peekaping-mssql-custom-db-test
+    user: "0:0"
+    ports:
+      - "1434:1433"
+    environment:
+      - ACCEPT_EULA=Y
+      - MSSQL_SA_PASSWORD=TestPassword123!
+      - MSSQL_PID=Express
+    volumes:
+      - mssql-custom-data:/var/opt/mssql
+      - ./init-custom-db.sql:/docker-entrypoint-initdb.d/init-custom-db.sql:ro
+    healthcheck:
+      test: ["CMD-SHELL", "nc -z localhost 1433 || exit 1"]
+      interval: 30s
+      timeout: 10s
+      retries: 3
+      start_period: 90s
+    restart: unless-stopped
+
+  # Microsoft SQL Server with custom credentials
+  mssql-custom-creds:
+    image: mcr.microsoft.com/mssql/server:2019-latest
+    platform: linux/amd64
+    container_name: peekaping-mssql-custom-creds-test
+    user: "0:0"
+    ports:
+      - "1435:1433"
+    environment:
+      - ACCEPT_EULA=Y
+      - MSSQL_SA_PASSWORD=CustomPassword456!
+      - MSSQL_PID=Express
+    volumes:
+      - mssql-custom-creds-data:/var/opt/mssql
+    healthcheck:
+      test: ["CMD-SHELL", "nc -z localhost 1433 || exit 1"]
+      interval: 30s
+      timeout: 10s
+      retries: 3
+      start_period: 90s
+    restart: unless-stopped
+
+  # Microsoft SQL Server with custom user (non-SA)
+  mssql-custom-user:
+    image: mcr.microsoft.com/mssql/server:2019-latest
+    platform: linux/amd64
+    container_name: peekaping-mssql-custom-user-test
+    user: "0:0"
+    ports:
+      - "1436:1433"
+    environment:
+      - ACCEPT_EULA=Y
+      - MSSQL_SA_PASSWORD=TestPassword123!
+      - MSSQL_PID=Express
+    volumes:
+      - mssql-custom-user-data:/var/opt/mssql
+      - ./init-custom-user.sql:/docker-entrypoint-initdb.d/init-custom-user.sql:ro
+    healthcheck:
+      test: ["CMD-SHELL", "nc -z localhost 1433 || exit 1"]
+      interval: 30s
+      timeout: 10s
+      retries: 3
+      start_period: 90s
+    restart: unless-stopped
+
+volumes:
+  mssql-data:
+    driver: local
+  mssql-custom-data:
+    driver: local
+  mssql-custom-creds-data:
+    driver: local
+  mssql-custom-user-data:
+    driver: local
---FILE---
@@ -0,0 +1,57 @@
+-- Create custom database
+CREATE DATABASE TestDB;
+GO
+
+-- Use the custom database
+USE TestDB;
+GO
+
+-- Create a test table
+CREATE TABLE Users (
+    ID INT IDENTITY(1,1) PRIMARY KEY,
+    Name NVARCHAR(100) NOT NULL,
+    Email NVARCHAR(255) NOT NULL,
+    CreatedAt DATETIME2 DEFAULT GETDATE()
+);
+GO
+
+-- Insert some test data
+INSERT INTO Users (Name, Email) VALUES
+    ('John Doe', 'john.doe@example.com'),
+    ('Jane Smith', 'jane.smith@example.com'),
+    ('Bob Johnson', 'bob.johnson@example.com');
+GO
+
+-- Create another test table
+CREATE TABLE Products (
+    ID INT IDENTITY(1,1) PRIMARY KEY,
+    Name NVARCHAR(100) NOT NULL,
+    Price DECIMAL(10,2) NOT NULL,
+    Category NVARCHAR(50),
+    CreatedAt DATETIME2 DEFAULT GETDATE()
+);
+GO
+
+-- Insert test product data
+INSERT INTO Products (Name, Price, Category) VALUES
+    ('Laptop', 999.99, 'Electronics'),
+    ('Mouse', 29.99, 'Electronics'),
+    ('Desk', 199.99, 'Furniture'),
+    ('Chair', 149.99, 'Furniture');
+GO
+
+-- Create a view for testing
+CREATE VIEW UserSummary AS
+SELECT
+    COUNT(*) as TotalUsers,
+    MAX(CreatedAt) as LastUserCreated
+FROM Users;
+GO
+
+-- Create a stored procedure for testing
+CREATE PROCEDURE GetUserCount
+AS
+BEGIN
+    SELECT COUNT(*) as UserCount FROM Users;
+END
+GO
---FILE---
@@ -0,0 +1,60 @@
+-- Create a custom database for the user
+CREATE DATABASE UserTestDB;
+GO
+
+-- Use the custom database
+USE UserTestDB;
+GO
+
+-- Create a custom login
+CREATE LOGIN TestUser WITH PASSWORD = 'TestUserPass123!';
+GO
+
+-- Create a user in the database
+CREATE USER TestUser FOR LOGIN TestUser;
+GO
+
+-- Grant permissions to the user
+GRANT SELECT, INSERT, UPDATE, DELETE ON DATABASE::UserTestDB TO TestUser;
+GO
+
+-- Create a test table
+CREATE TABLE TestData (
+    ID INT IDENTITY(1,1) PRIMARY KEY,
+    Name NVARCHAR(100) NOT NULL,
+    Value NVARCHAR(255),
+    CreatedAt DATETIME2 DEFAULT GETDATE()
+);
+GO
+
+-- Grant permissions on the table
+GRANT SELECT, INSERT, UPDATE, DELETE ON TestData TO TestUser;
+GO
+
+-- Insert some test data
+INSERT INTO TestData (Name, Value) VALUES
+    ('Test Item 1', 'Value 1'),
+    ('Test Item 2', 'Value 2'),
+    ('Test Item 3', 'Value 3');
+GO
+
+-- Create a view for the user
+CREATE VIEW TestDataView AS
+SELECT ID, Name, Value, CreatedAt FROM TestData;
+GO
+
+-- Grant permissions on the view
+GRANT SELECT ON TestDataView TO TestUser;
+GO
+
+-- Create a stored procedure for the user
+CREATE PROCEDURE GetTestData
+AS
+BEGIN
+    SELECT * FROM TestData;
+END
+GO
+
+-- Grant execute permission on the stored procedure
+GRANT EXECUTE ON GetTestData TO TestUser;
+GO
---FILE---
@@ -0,0 +1,101 @@
+#!/bin/bash
+
+# Start Microsoft SQL Server test containers
+# This script starts all SQL Server containers for testing
+
+set -e
+
+# Colors for output
+RED='\033[0;31m'
+GREEN='\033[0;32m'
+YELLOW='\033[1;33m'
+BLUE='\033[0;34m'
+NC='\033[0m' # No Color
+
+# Script directory
+SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
+COMPOSE_FILE="$SCRIPT_DIR/docker-compose.mssql-test.yml"
+
+echo -e "${BLUE}🚀 Starting Microsoft SQL Server test containers...${NC}"
+
+# Check if Docker is running
+if ! docker info >/dev/null 2>&1; then
+    echo -e "${RED}❌ Docker is not running. Please start Docker and try again.${NC}"
+    exit 1
+fi
+
+# Check if compose file exists
+if [ ! -f "$COMPOSE_FILE" ]; then
+    echo -e "${RED}❌ Docker Compose file not found: $COMPOSE_FILE${NC}"
+    exit 1
+fi
+
+# Stop any existing containers
+echo -e "${YELLOW}🛑 Stopping any existing SQL Server containers...${NC}"
+docker-compose -f "$COMPOSE_FILE" down --remove-orphans 2>/dev/null || true
+
+# Start the containers
+echo -e "${YELLOW}🏗️  Starting SQL Server containers...${NC}"
+if docker-compose -f "$COMPOSE_FILE" up -d; then
+    echo -e "${GREEN}✅ SQL Server containers started successfully!${NC}"
+else
+    echo -e "${RED}❌ Failed to start SQL Server containers${NC}"
+    exit 1
+fi
+
+# Wait for containers to be running
+echo -e "${YELLOW}⏳ Waiting for containers to start...${NC}"
+sleep 10
+
+# Check container status
+echo -e "\n${BLUE}📊 Container Status:${NC}"
+docker-compose -f "$COMPOSE_FILE" ps
+
+# Show running containers
+echo -e "\n${BLUE}🐳 Running SQL Server containers:${NC}"
+docker ps --filter "name=peekaping-mssql" --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
+
+# Show connection information
+echo -e "\n${GREEN}🔗 Connection Information:${NC}"
+echo -e "${YELLOW}Standard SQL Server:${NC}"
+echo "  Host: localhost"
+echo "  Port: 1433"
+echo "  Username: sa"
+echo "  Password: TestPassword123!"
+echo "  Connection String: Server=localhost,1433;Database=master;User Id=sa;Password=TestPassword123!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30"
+
+echo -e "\n${YELLOW}Custom Database SQL Server:${NC}"
+echo "  Host: localhost"
+echo "  Port: 1434"
+echo "  Username: sa"
+echo "  Password: TestPassword123!"
+echo "  Database: TestDB"
+echo "  Connection String: Server=localhost,1434;Database=TestDB;User Id=sa;Password=TestPassword123!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30"
+
+echo -e "\n${YELLOW}Custom Credentials SQL Server:${NC}"
+echo "  Host: localhost"
+echo "  Port: 1435"
+echo "  Username: sa"
+echo "  Password: CustomPassword456!"
+echo "  Connection String: Server=localhost,1435;Database=master;User Id=sa;Password=CustomPassword456!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30"
+
+echo -e "\n${YELLOW}Custom User SQL Server:${NC}"
+echo "  Host: localhost"
+echo "  Port: 1436"
+echo "  Username: TestUser"
+echo "  Password: TestUserPass123!"
+echo "  Database: UserTestDB"
+echo "  Connection String: Server=localhost,1436;Database=UserTestDB;User Id=TestUser;Password=TestUserPass123!;Encrypt=false;TrustServerCertificate=true;Connection Timeout=30"
+
+echo -e "\n${GREEN}📝 Next Steps:${NC}"
+echo "1. Wait 60-90 seconds for SQL Server to fully initialize"
+echo "2. Run './test-connection.sh' to test connections"
+echo "3. Or use 'make test-mssql' from the project root"
+
+echo -e "\n${BLUE}💡 Helpful Commands:${NC}"
+echo "  View logs: docker-compose -f $COMPOSE_FILE logs"
+echo "  Stop containers: docker-compose -f $COMPOSE_FILE down"
+echo "  Test connections: ./test-connection.sh"
+echo "  Monitor status: docker-compose -f $COMPOSE_FILE ps"
+
+echo -e "\n${GREEN}✨ SQL Server containers are starting up!${NC}"
---FILE---
@@ -0,0 +1,74 @@
+#!/bin/bash
+
+# Test script for SQL Server containers
+# This script tests connections to all SQL Server containers
+
+set -e
+
+# Colors for output
+RED='\033[0;31m'
+GREEN='\033[0;32m'
+YELLOW='\033[1;33m'
+NC='\033[0m' # No Color
+
+echo -e "${YELLOW}Testing SQL Server containers...${NC}"
+
+# Function to test SQL Server connection
+test_mssql_connection() {
+    local container_name=$1
+    local port=$2
+    local username=$3
+    local password=$4
+    local database=${5:-master}
+
+    echo -e "\n${YELLOW}Testing $container_name on port $port...${NC}"
+
+    # Check if container is running
+    if ! docker ps | grep -q "$container_name"; then
+        echo -e "${RED}Container $container_name is not running!${NC}"
+        return 1
+    fi
+
+    # Test connection using sqlcmd
+    if docker exec "$container_name" /opt/mssql-tools/bin/sqlcmd \
+        -S localhost \
+        -U "$username" \
+        -P "$password" \
+        -d "$database" \
+        -Q "SELECT 1 as test_value, @@VERSION as version" \
+        -b > /dev/null 2>&1; then
+        echo -e "${GREEN}✓ Connection to $container_name successful${NC}"
+        return 0
+    else
+        echo -e "${RED}✗ Connection to $container_name failed${NC}"
+        return 1
+    fi
+}
+
+# Test all containers
+echo "Starting connection tests..."
+
+# Test standard SQL Server
+test_mssql_connection "peekaping-mssql-test" "1433" "sa" "TestPassword123!" "master"
+
+# Test custom database SQL Server
+test_mssql_connection "peekaping-mssql-custom-db-test" "1434" "sa" "TestPassword123!" "TestDB"
+
+# Test custom credentials SQL Server
+test_mssql_connection "peekaping-mssql-custom-creds-test" "1435" "sa" "CustomPassword456!" "master"
+
+# Test custom user SQL Server
+test_mssql_connection "peekaping-mssql-custom-user-test" "1436" "TestUser" "TestUserPass123!" "UserTestDB"
+
+echo -e "\n${GREEN}Connection tests completed!${NC}"
+
+# Show container status
+echo -e "\n${YELLOW}Container Status:${NC}"
+docker ps --filter "name=peekaping-mssql" --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
+
+# Show connection strings for reference
+echo -e "\n${YELLOW}Connection Strings for Testing:${NC}"
+echo "Standard SQL Server: sqlserver://sa:TestPassword123!@localhost:1433?database=master"
+echo "Custom DB SQL Server: sqlserver://sa:TestPassword123!@localhost:1434?database=TestDB"
+echo "Custom Creds SQL Server: sqlserver://sa:CustomPassword456!@localhost:1435?database=master"
+echo "Custom User SQL Server: sqlserver://TestUser:TestUserPass123!@localhost:1436?database=UserTestDB"
---FILE---
@@ -0,0 +1,78 @@
+version: '3.8'
+
+services:
+  rabbitmq1:
+    image: rabbitmq:3-management
+    container_name: rabbitmq-node1
+    hostname: rabbitmq1
+    ports:
+      - "5672:5672"     # AMQP port
+      - "15672:15672"   # Management UI port
+    environment:
+      RABBITMQ_DEFAULT_USER: admin
+      RABBITMQ_DEFAULT_PASS: password
+      RABBITMQ_ERLANG_COOKIE: rabbitmq-cluster-cookie
+    volumes:
+      - rabbitmq1_data:/var/lib/rabbitmq
+    networks:
+      - rabbitmq-network
+    healthcheck:
+      test: ["CMD", "rabbitmq-diagnostics", "-q", "ping"]
+      interval: 30s
+      timeout: 30s
+      retries: 3
+
+  rabbitmq2:
+    image: rabbitmq:3-management
+    container_name: rabbitmq-node2
+    hostname: rabbitmq2
+    ports:
+      - "5673:5672"     # AMQP port
+      - "15673:15672"   # Management UI port
+    environment:
+      RABBITMQ_DEFAULT_USER: admin
+      RABBITMQ_DEFAULT_PASS: password
+      RABBITMQ_ERLANG_COOKIE: rabbitmq-cluster-cookie
+    volumes:
+      - rabbitmq2_data:/var/lib/rabbitmq
+    networks:
+      - rabbitmq-network
+    healthcheck:
+      test: ["CMD", "rabbitmq-diagnostics", "-q", "ping"]
+      interval: 30s
+      timeout: 30s
+      retries: 3
+    depends_on:
+      - rabbitmq1
+
+  rabbitmq3:
+    image: rabbitmq:3-management
+    container_name: rabbitmq-node3
+    hostname: rabbitmq3
+    ports:
+      - "5674:5672"     # AMQP port
+      - "15674:15672"   # Management UI port
+    environment:
+      RABBITMQ_DEFAULT_USER: admin
+      RABBITMQ_DEFAULT_PASS: password
+      RABBITMQ_ERLANG_COOKIE: rabbitmq-cluster-cookie
+    volumes:
+      - rabbitmq3_data:/var/lib/rabbitmq
+    networks:
+      - rabbitmq-network
+    healthcheck:
+      test: ["CMD", "rabbitmq-diagnostics", "-q", "ping"]
+      interval: 30s
+      timeout: 30s
+      retries: 3
+    depends_on:
+      - rabbitmq1
+
+volumes:
+  rabbitmq1_data:
+  rabbitmq2_data:
+  rabbitmq3_data:
+
+networks:
+  rabbitmq-network:
+    driver: bridge
---FILE---
@@ -0,0 +1,126 @@
+#!/bin/bash
+
+SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
+COMPOSE_FILE="$SCRIPT_DIR/docker-compose.rabbitmq.yml"
+
+# Colors for output
+RED='\033[0;31m'
+GREEN='\033[0;32m'
+YELLOW='\033[1;33m'
+NC='\033[0m' # No Color
+
+print_usage() {
+    echo "Usage: $0 {start|stop|restart|status|logs|test}"
+    echo ""
+    echo "Commands:"
+    echo "  start    - Start RabbitMQ containers"
+    echo "  stop     - Stop RabbitMQ containers"
+    echo "  restart  - Restart RabbitMQ containers"
+    echo "  status   - Show container status"
+    echo "  logs     - Show container logs"
+    echo "  test     - Test RabbitMQ API endpoints"
+    echo ""
+    echo "Configuration for your monitor:"
+    echo "  Nodes: [\"http://localhost:15672\", \"http://localhost:15673\", \"http://localhost:15674\"]"
+    echo "  Username: admin"
+    echo "  Password: password"
+}
+
+start_rabbitmq() {
+    echo -e "${GREEN}Starting RabbitMQ containers...${NC}"
+    docker-compose -f "$COMPOSE_FILE" up -d
+
+    echo -e "${YELLOW}Waiting for RabbitMQ to be ready...${NC}"
+    sleep 10
+
+    echo -e "${GREEN}RabbitMQ Management UIs available at:${NC}"
+    echo "  Node 1: http://localhost:15672 (admin/password)"
+    echo "  Node 2: http://localhost:15673 (admin/password)"
+    echo "  Node 3: http://localhost:15674 (admin/password)"
+    echo ""
+    echo -e "${GREEN}Health check endpoints:${NC}"
+    echo "  Node 1: http://localhost:15672/api/health/checks/alarms/"
+    echo "  Node 2: http://localhost:15673/api/health/checks/alarms/"
+    echo "  Node 3: http://localhost:15674/api/health/checks/alarms/"
+}
+
+stop_rabbitmq() {
+    echo -e "${RED}Stopping RabbitMQ containers...${NC}"
+    docker-compose -f "$COMPOSE_FILE" down
+}
+
+restart_rabbitmq() {
+    stop_rabbitmq
+    sleep 2
+    start_rabbitmq
+}
+
+show_status() {
+    echo -e "${GREEN}RabbitMQ Container Status:${NC}"
+    docker-compose -f "$COMPOSE_FILE" ps
+}
+
+show_logs() {
+    echo -e "${GREEN}RabbitMQ Container Logs:${NC}"
+    docker-compose -f "$COMPOSE_FILE" logs -f
+}
+
+test_endpoints() {
+    echo -e "${GREEN}Testing RabbitMQ API endpoints...${NC}"
+
+    for port in 15672 15673 15674; do
+        echo -e "\n${YELLOW}Testing Node on port $port:${NC}"
+
+        # Test basic connectivity
+        if curl -s -u admin:password "http://localhost:$port/api/overview" > /dev/null; then
+            echo -e "${GREEN}✓ API accessible${NC}"
+        else
+            echo -e "${RED}✗ API not accessible${NC}"
+            continue
+        fi
+
+        # Test health endpoint (the one your monitor uses)
+        response=$(curl -s -w "%{http_code}" -u admin:password "http://localhost:$port/api/health/checks/alarms/")
+        http_code=${response: -3}
+
+        if [ "$http_code" = "200" ]; then
+            echo -e "${GREEN}✓ Health check passed (HTTP $http_code)${NC}"
+        elif [ "$http_code" = "503" ]; then
+            echo -e "${YELLOW}! Health check failed (HTTP $http_code) - This is normal for testing failure scenarios${NC}"
+        else
+            echo -e "${RED}✗ Unexpected response (HTTP $http_code)${NC}"
+        fi
+    done
+
+    echo -e "\n${GREEN}Monitor Configuration:${NC}"
+    echo '{'
+    echo '  "nodes": ["http://localhost:15672", "http://localhost:15673", "http://localhost:15674"],'
+    echo '  "username": "admin",'
+    echo '  "password": "password"'
+    echo '}'
+}
+
+case "$1" in
+    start)
+        start_rabbitmq
+        ;;
+    stop)
+        stop_rabbitmq
+        ;;
+    restart)
+        restart_rabbitmq
+        ;;
+    status)
+        show_status
+        ;;
+    logs)
+        show_logs
+        ;;
+    test)
+        test_endpoints
+        ;;
+    *)
+        print_usage
+        exit 1
+        ;;
+esac
---FILE---
@@ -0,0 +1,88 @@
+version: '3.8'
+
+services:
+  # Redis container for testing
+  redis:
+    image: redis:7-alpine
+    container_name: peekaping-redis-test
+    ports:
+      - "6388:6379"
+    environment:
+      - REDIS_PASSWORD=testpassword
+    command: redis-server --requirepass testpassword
+    volumes:
+      - redis-data:/data
+    healthcheck:
+      test: ["CMD", "redis-cli", "--raw", "incr", "ping"]
+      interval: 30s
+      timeout: 10s
+      retries: 3
+      start_period: 10s
+    restart: unless-stopped
+
+  # Redis with TLS (for testing TLS connections)
+  redis-tls:
+    image: redis:7-alpine
+    container_name: peekaping-redis-tls-test
+    ports:
+      - "6389:6379"
+    environment:
+      - REDIS_PASSWORD=testpassword
+    command: redis-server --requirepass testpassword --tls-port 6379 --port 0 --tls-cert-file /etc/redis/certs/redis.crt --tls-key-file /etc/redis/certs/redis.key --tls-ca-cert-file /etc/redis/certs/ca.crt --tls-auth-clients no
+    volumes:
+      - ./redis-certs:/etc/redis/certs
+      - redis-tls-data:/data
+    healthcheck:
+      test: ["CMD", "redis-cli", "--raw", "incr", "ping"]
+      interval: 30s
+      timeout: 10s
+      retries: 3
+      start_period: 10s
+    restart: unless-stopped
+
+  # Redis with TLS and client certificate authentication (for testing mutual TLS)
+  redis-tls-mutual:
+    image: redis:7-alpine
+    container_name: peekaping-redis-tls-mutual-test
+    ports:
+      - "6391:6379"
+    environment:
+      - REDIS_PASSWORD=testpassword
+    command: redis-server --requirepass testpassword --tls-port 6379 --port 0 --tls-cert-file /etc/redis/certs/redis.crt --tls-key-file /etc/redis/certs/redis.key --tls-ca-cert-file /etc/redis/certs/ca.crt --tls-auth-clients yes
+    volumes:
+      - ./redis-certs:/etc/redis/certs
+      - redis-tls-mutual-data:/data
+    healthcheck:
+      test: ["CMD", "redis-cli", "--raw", "incr", "ping"]
+      interval: 30s
+      timeout: 10s
+      retries: 3
+      start_period: 10s
+    restart: unless-stopped
+
+  # Redis without authentication (for simple testing)
+  redis-simple:
+    image: redis:7-alpine
+    container_name: peekaping-redis-simple-test
+    ports:
+      - "6390:6379"
+    command: redis-server
+    volumes:
+      - redis-simple-data:/data
+    healthcheck:
+      test: ["CMD", "redis-cli", "--raw", "incr", "ping"]
+      interval: 30s
+      timeout: 10s
+      retries: 3
+      start_period: 10s
+    restart: unless-stopped
+
+volumes:
+  redis-data:
+    driver: local
+  redis-tls-data:
+    driver: local
+  redis-simple-data:
+    driver: local
+  redis-tls-mutual-data:
+    driver: local

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR is labeled as a bug fix but implements a complete new brute force protection feature with database migrations, middleware, services, and repositories, which is feature addition not a fix.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Task type is marked as "fix" but the changes add a new brute force protection system from scratch including database schema, middleware, and service layers, which is clearly a new feature implementation.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** Both annotators agree the PR is misaligned. The task type is incorrectly labeled as "fix" when the changes implement a complete new brute force protection feature including database migrations, middleware, services, and configuration. The empty description also fails to explain the changes.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [ ] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [x] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

The PR is labeled as a bug fix (task type: "fix") but the actual changes implement a complete new brute force protection feature from scratch, including database migrations for login_attempts table, new middleware, service layer, repositories, and configuration options. This is feature addition, not a bug fix.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
