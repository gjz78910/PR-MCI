# PR Annotation: 3152032948

## 📊 PR Metadata

- **PR ID:** 3152032948
- **PR Number:** #136
- **Agent:** OpenAI Codex
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/devaslanphp/project-management/pull/136

## 📈 Code Change Statistics

- **Files Changed:** 99
  - Source files: 91
  - Test files: 0
  - Doc files: 0
  - Config files: 8
- **Lines:** +4539 / -1596 (total churn: 6135)
- **File types:** .php:91|.json:2|.sql:2|.lock:2|.example:1

---

## 📝 PR Title

```
Codex/remover tabela project users e ajustar permissões de roles
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

.env.example|app/Providers/AppServiceProvider.php|composer.json|composer.lock|config/app.php|config/mail.php|docker-compose.yml|package-lock.json|yarn.lock|app/Models/Seed.php|database/migrations/2022_09_01_130031_create_seeds_table.php|database/seeders/DatabaseSeeder.php|app/Filament/Resources/TicketResource.php|app/Filament/Resources/TicketResource/Pages/ViewTicket.php|app/Filament/Resources/TimesheetResource.php|app/Http/Livewire/RoadMap/IssueForm.php|app/Models/Ticket.php|app/Models/TicketHour.php|database/migrations/2025_06_14_102022_update_tickets_fields.php|database/migrations/2025_06_15_090720_update_value_to_ticket_hours_fields.php|app/Filament/Resources/ProjectResource.php|app/Filament/Pages/Dashboard.php|app/Filament/Widgets/Timesheet/ActivitiesReport.php|app/Filament/Widgets/Timesheet/MonthlyReport.php|app/Filament/Widgets/Timesheet/WeeklyReport.php|app/Filament/Widgets/LatestNotes.php|app/Models/TicketNote.php|app/Models/User.php|app/Notifications/TicketNoted.php|database/migrations/2025_06_15_094115_create_ticket_notes_table.php|resources/views/filament/resources/tickets/view.blade.php|database/seeders/ActivitySeeder.php|database/seeders/DefaultUserSeeder.php|database/seeders/PermissionsSeeder.php|database/seeders/ProjectStatusSeeder.php|database/seeders/TicketPrioritySeeder.php|database/seeders/TicketStatusSeeder.php|database/seeders/TicketTypeSeeder.php|app/Filament/Resources/ClientResource.php|app/Filament/Resources/ClientResource/Pages/CreateClient.php|app/Filament/Resources/ClientResource/Pages/EditClient.php|app/Filament/Resources/ClientResource/Pages/ListClients.php|app/Filament/Resources/ClientResource/Pages/ViewClient.php|app/Filament/Resources/TicketResource/Pages/CreateTicket.php|app/Filament/Resources/TicketResource/RelationManagers/CommentsRelationManager.php|app/Filament/Resources/TicketResource/RelationManagers/TicketNotesRelationManager.php|app/Filament/Resources/UserResource.php|app/Models/Client.php|app/Models/Project.php|app/Models/TicketComment.php|app/Models/UserClient.php|app/Policies/TicketPolicy.php|config/system.php|database/migrations/2025_06_15_213355_create_clients_table.php|database/migrations/2025_06_15_214908_create_user_clients_table.php|database/migrations/2025_06_15_222547_add_clients_to_projects.php|database/migrations/2025_06_16_001722_add_clients_to_tickets.php|database/seeders/ClientSeeder.php|database/seeders/ProjectSeeder.php|database/seeders/SprintSeeder.php|database/seeders/TicketSeeder.php|app/Filament/Resources/SprintResource.php|app/Filament/Resources/SprintResource/Pages/CreateSprint.php|app/Filament/Resources/SprintResource/Pages/EditSprint.php|app/Filament/Resources/SprintResource/Pages/ListSprints.php|app/Filament/Resources/SprintResource/Pages/ViewSprint.php|app/Filament/Widgets/ActiveSprints.php|app/Models/Sprint.php|app/Policies/SprintPolicy.php|database/migrations/2025_06_16_100000_update_sprints_fields.php|app/Filament/Resources/ProjectResource/RelationManagers/SprintsRelationManager.php|app/Filament/Pages/Board.php|app/Filament/Pages/Kanban.php|app/Filament/Pages/RoadMap.php|app/Filament/Pages/Scrum.php|app/Filament/Resources/ProjectResource/Pages/ListProjects.php|app/Filament/Resources/TicketResource/Pages/ListTickets.php|app/Filament/Widgets/LatestActivities.php|app/Filament/Widgets/LatestComments.php|app/Filament/Widgets/LatestProjects.php|app/Filament/Widgets/LatestTickets.php|app/Helpers/KanbanScrumHelper.php|app/Http/Controllers/RoadMap/DataController.php|app/Jobs/ImportJiraTicketsJob.php|app/Models/ProjectUser.php|app/Policies/ProjectPolicy.php|database/default_data.sql|database/migrations/2025_07_29_000000_add_developer_to_tickets.php|database/migrations/2025_07_29_000001_drop_project_users_table.php|database/schema.sql|app/Filament/Resources/ProjectResource/RelationManagers/UsersRelationManager.php|app/Filament/Pages/SprintBoard.php|app/Filament/Pages/TimesheetExport.php|resources/views/filament/pages/kanban.blade.php|resources/views/partials/kanban/record.blade.php|app/Filament/Resources/UserResource/Pages/CreateUser.php|app/Filament/Resources/UserResource/Pages/EditUser.php|app/Notifications/TicketCreated.php|app/Notifications/TicketStatusUpdated.php

---

## 🔧 Code Patches (Full Diffs)

@@ -37,6 +37,8 @@ MAIL_PASSWORD=
 MAIL_ENCRYPTION=tls
 MAIL_FROM_ADDRESS="noreply@helper.app"
 MAIL_FROM_NAME="${APP_NAME}"
+MAIL_OVERRIDE_TO="test@test.com"
+MAIL_OVERRIDE_NAME="Test ${APP_NAME}"
 
 AWS_ACCESS_KEY_ID=
 AWS_SECRET_ACCESS_KEY=
---FILE---
@@ -10,6 +10,7 @@
 use Illuminate\Support\Facades\URL;
 use Illuminate\Support\HtmlString;
 use Illuminate\Support\ServiceProvider;
+use Illuminate\Support\Facades\Mail;
 
 class AppServiceProvider extends ServiceProvider
 {
@@ -70,9 +71,17 @@ public function boot()
         ]);
 
         // Force HTTPS over HTTP
-        if (env('APP_FORCE_HTTPS') ?? false) {
+        if (config('app.force_https') ?? false) {
             URL::forceScheme('https');
         }
+
+        // Redirect all emails to a specific address in non-production environments.
+        if (config('app.env') !== 'production') {
+            Mail::alwaysTo([
+                env('MAIL_OVERRIDE_TO'),
+                env('MAIL_OVERRIDE_NAME', 'Testing'),
+            ]);
+        }
     }
 
     private function configureApp(): void
---FILE---
@@ -7,6 +7,8 @@
     "require": {
         "php": "^8.0.2",
         "ext-iconv": "*",
+        "aws/aws-sdk-php": "^3.263",
+        "aws/aws-sdk-php-laravel": "^3.8",
         "devaslanphp/filament-avatar": "^1.0",
         "doctrine/dbal": "^3.5",
         "dutchcodingcompany/filament-socialite": "^0.2.2",
@@ -32,7 +34,7 @@
         "fakerphp/faker": "^1.9.1",
         "kkomelin/laravel-translatable-string-exporter": "^1.17",
         "laravel/pint": "^1.0",
-        "laravel/sail": "^1.0.1",
+        "laravel/sail": "^1.27",
         "mockery/mockery": "^1.4.4",
         "nunomaduro/collision": "^6.1",
         "phpunit/phpunit": "^9.5.10",
---FILE---
@@ -4,7 +4,7 @@
         "Read more about it at https://getcomposer.org/doc/01-basic-usage.md#installing-dependencies",
         "This file is @generated automatically"
     ],
-    "content-hash": "20230161ca53de174c58f91a9fecc906",
+    "content-hash": "914f3c20196dea18148da9fd780085f5",
     "packages": [
         {
             "name": "akaunting/laravel-money",
@@ -74,6 +74,232 @@
             },
             "time": "2022-07-27T08:16:36+00:00"
         },
+        {
+            "name": "aws/aws-crt-php",
+            "version": "v1.2.7",
+            "source": {
+                "type": "git",
+                "url": "https://github.com/awslabs/aws-crt-php.git",
+                "reference": "d71d9906c7bb63a28295447ba12e74723bd3730e"
+            },
+            "dist": {
+                "type": "zip",
+                "url": "https://api.github.com/repos/awslabs/aws-crt-php/zipball/d71d9906c7bb63a28295447ba12e74723bd3730e",
+                "reference": "d71d9906c7bb63a28295447ba12e74723bd3730e",
+                "shasum": ""
+            },
+            "require": {
+                "php": ">=5.5"
+            },
+            "require-dev": {
+                "phpunit/phpunit": "^4.8.35||^5.6.3||^9.5",
+                "yoast/phpunit-polyfills": "^1.0"
+            },
+            "suggest": {
+                "ext-awscrt": "Make sure you install awscrt native extension to use any of the functionality."
+            },
+            "type": "library",
+            "autoload": {
+                "classmap": [
+                    "src/"
+                ]
+            },
+            "notification-url": "https://packagist.org/downloads/",
+            "license": [
+                "Apache-2.0"
+            ],
+            "authors": [
+                {
+                    "name": "AWS SDK Common Runtime Team",
+                    "email": "aws-sdk-common-runtime@amazon.com"
+                }
+            ],
+            "description": "AWS Common Runtime for PHP",
+            "homepage": "https://github.com/awslabs/aws-crt-php",
+            "keywords": [
+                "amazon",
+                "aws",
+                "crt",
+                "sdk"
+            ],
+            "support": {
+                "issues": "https://github.com/awslabs/aws-crt-php/issues",
+                "source": "https://github.com/awslabs/aws-crt-php/tree/v1.2.7"
+            },
+            "time": "2024-10-18T22:15:13+00:00"
+        },
+        {
+            "name": "aws/aws-sdk-php",
+            "version": "3.263.13",
+            "source": {
+                "type": "git",
+                "url": "https://github.com/aws/aws-sdk-php.git",
+                "reference": "939120791996563677afe75a97ff18f514b7418f"
+            },
+            "dist": {
+                "type": "zip",
+                "url": "https://api.github.com/repos/aws/aws-sdk-php/zipball/939120791996563677afe75a97ff18f514b7418f",
+                "reference": "939120791996563677afe75a97ff18f514b7418f",
+                "shasum": ""
+            },
+            "require": {
+                "aws/aws-crt-php": "^1.0.4",
+                "ext-json": "*",
+                "ext-pcre": "*",
+                "ext-simplexml": "*",
+                "guzzlehttp/guzzle": "^6.5.8 || ^7.4.5",
+                "guzzlehttp/promises": "^1.4.0",
+                "guzzlehttp/psr7": "^1.8.5 || ^2.3",
+                "mtdowling/jmespath.php": "^2.6",
+                "php": ">=5.5"
+            },
+            "require-dev": {
+                "andrewsville/php-token-reflection": "^1.4",
+                "aws/aws-php-sns-message-validator": "~1.0",
+                "behat/behat": "~3.0",
+                "composer/composer": "^1.10.22",
+                "dms/phpunit-arraysubset-asserts": "^0.4.0",
+                "doctrine/cache": "~1.4",
+                "ext-dom": "*",
+                "ext-openssl": "*",
+                "ext-pcntl": "*",
+                "ext-sockets": "*",
+                "nette/neon": "^2.3",
+                "paragonie/random_compat": ">= 2",
+                "phpunit/phpunit": "^4.8.35 || ^5.6.3 || ^9.5",
+                "psr/cache": "^1.0",
+                "psr/http-message": "<1.1",
+                "psr/simple-cache": "^1.0",
+                "sebastian/comparator": "^1.2.3 || ^4.0",
+                "yoast/phpunit-polyfills": "^1.0"
+            },
+            "suggest": {
+                "aws/aws-php-sns-message-validator": "To validate incoming SNS notifications",
+                "doctrine/cache": "To use the DoctrineCacheAdapter",
+                "ext-curl": "To send requests using cURL",
+                "ext-openssl": "Allows working with CloudFront private distributions and verifying received SNS messages",
+                "ext-sockets": "To use client-side monitoring"
+            },
+            "type": "library",
+            "extra": {
+                "branch-alias": {
+                    "dev-master": "3.0-dev"
+                }
+            },
+            "autoload": {
+                "files": [
+                    "src/functions.php"
+                ],
+                "psr-4": {
+                    "Aws\\": "src/"
+                }
+            },
+            "notification-url": "https://packagist.org/downloads/",
+            "license": [
+                "Apache-2.0"
+            ],
+            "authors": [
+                {
+                    "name": "Amazon Web Services",
+                    "homepage": "http://aws.amazon.com"
+                }
+            ],
+            "description": "AWS SDK for PHP - Use Amazon Web Services in your PHP project",
+            "homepage": "http://aws.amazon.com/sdkforphp",
+            "keywords": [
+                "amazon",
+                "aws",
+                "cloud",
+                "dynamodb",
+                "ec2",
+                "glacier",
+                "s3",
+                "sdk"
+            ],
+            "support": {
+                "forum": "https://forums.aws.amazon.com/forum.jspa?forumID=80",
+                "issues": "https://github.com/aws/aws-sdk-php/issues",
+                "source": "https://github.com/aws/aws-sdk-php/tree/3.263.13"
+            },
+            "time": "2023-04-19T18:23:42+00:00"
+        },
+        {
+            "name": "aws/aws-sdk-php-laravel",
+            "version": "3.8.1",
+            "source": {
+                "type": "git",
+                "url": "https://github.com/aws/aws-sdk-php-laravel.git",
+                "reference": "fdecc2c8c15b3bf3843401b257229c7f883d6bab"
+            },
+            "dist": {
+                "type": "zip",
+                "url": "https://api.github.com/repos/aws/aws-sdk-php-laravel/zipball/fdecc2c8c15b3bf3843401b257229c7f883d6bab",
+                "reference": "fdecc2c8c15b3bf3843401b257229c7f883d6bab",
+                "shasum": ""
+            },
+            "require": {
+                "aws/aws-sdk-php": "~3.0",
+                "illuminate/support": "^5.1 || ^6.0 || ^7.0 || ^8.0 || ^9.0 || ^10.0",
+                "php": ">=5.5.9"
+            },
+            "require-dev": {
+                "phpunit/phpunit": "^4.0 || ^5.0 || ^9.0",
+                "vlucas/phpdotenv": "^1.0 || ^2.0 || ^3.0 || ^4.0 || ^5.0",
+                "yoast/phpunit-polyfills": "^1.0"
+            },
+            "suggest": {
+                "laravel/framework": "To test the Laravel bindings",
+                "laravel/lumen-framework": "To test the Lumen bindings"
+            },
+            "type": "library",
+            "extra": {
+                "laravel": {
+                    "aliases": {
+                        "AWS": "Aws\\Laravel\\AwsFacade"
+                    },
+                    "providers": [
+                        "Aws\\Laravel\\AwsServiceProvider"
+                    ]
+                }
+            },
+            "autoload": {
+                "psr-4": {
+                    "Aws\\Laravel\\": "src/"
+                }
+            },
+            "notification-url": "https://packagist.org/downloads/",
+            "license": [
+                "Apache-2.0"
+            ],
+            "authors": [
+                {
+                    "name": "Amazon Web Services",
+                    "homepage": "http://aws.amazon.com"
+                }
+            ],
+            "description": "A simple Laravel 5/6/7/8/9 service provider for including the AWS SDK for PHP.",
+            "homepage": "http://aws.amazon.com/sdkforphp2",
+            "keywords": [
+                "amazon",
+                "aws",
+                "dynamodb",
+                "ec2",
+                "laravel",
+                "laravel 10",
+                "laravel 5",
+                "laravel 6",
+                "laravel 7",
+                "laravel 8",
+                "laravel 9",
+                "s3",
+                "sdk"
+            ],
+            "support": {
+                "issues": "https://github.com/aws/aws-sdk-php-laravel/issues",
+                "source": "https://github.com/aws/aws-sdk-php-laravel/tree/3.8.1"
+            },
+            "time": "2023-03-24T20:26:35+00:00"
+        },
         {
             "name": "bacon/bacon-qr-code",
             "version": "2.0.8",
@@ -4014,6 +4240,72 @@
             ],
             "time": "2022-07-24T11:55:47+00:00"
         },
+        {
+            "name": "mtdowling/jmespath.php",
+            "version": "2.8.0",
+            "source": {
+                "type": "git",
+                "url": "https://github.com/jmespath/jmespath.php.git",
+                "reference": "a2a865e05d5f420b50cc2f85bb78d565db12a6bc"
+            },
+            "dist": {
+                "type": "zip",
+                "url": "https://api.github.com/repos/jmespath/jmespath.php/zipball/a2a865e05d5f420b50cc2f85bb78d565db12a6bc",
+                "reference": "a2a865e05d5f420b50cc2f85bb78d565db12a6bc",
+                "shasum": ""
+            },
+            "require": {
+                "php": "^7.2.5 || ^8.0",
+                "symfony/polyfill-mbstring": "^1.17"
+            },
+            "require-dev": {
+                "composer/xdebug-handler": "^3.0.3",
+                "phpunit/phpunit": "^8.5.33"
+            },
+            "bin": [
+                "bin/jp.php"
+            ],
+            "type": "library",
+            "extra": {
+                "branch-alias": {
+                    "dev-master": "2.8-dev"
+                }
+            },
+            "autoload": {
+                "files": [
+                    "src/JmesPath.php"
+                ],
+                "psr-4": {
+                    "JmesPath\\": "src/"
+                }
+            },
+            "notification-url": "https://packagist.org/downloads/",
+            "license": [
+                "MIT"
+            ],
+            "authors": [
+                {
+                    "name": "Graham Campbell",
+                    "email": "hello@gjcampbell.co.uk",
+                    "homepage": "https://github.com/GrahamCampbell"
+                },
+                {
+                    "name": "Michael Dowling",
+                    "email": "mtdowling@gmail.com",
+                    "homepage": "https://github.com/mtdowling"
+                }
+            ],
+            "description": "Declaratively specify how to extract elements from a JSON document",
+            "keywords": [
+                "json",
+                "jsonpath"
+            ],
+            "support": {
+                "issues": "https://github.com/jmespath/jmespath.php/issues",
+                "source": "https://github.com/jmespath/jmespath.php/tree/2.8.0"
+            },
+            "time": "2024-09-04T18:46:31+00:00"
+        },
         {
             "name": "myclabs/php-enum",
             "version": "1.8.4",
@@ -9633,36 +9925,41 @@
         },
         {
             "name": "laravel/sail",
-            "version": "v1.16.6",
+            "version": "v1.27.2",
             "source": {
                 "type": "git",
                 "url": "https://github.com/laravel/sail.git",
-                "reference": "2e8be54590bde421eb04e461a1421302a5b22cca"
+                "reference": "2276a8d9d6cfdcaad98bf67a34331d100149d5b6"
             },
             "dist": {
                 "type": "zip",
-                "url": "https://api.github.com/repos/laravel/sail/zipball/2e8be54590bde421eb04e461a1421302a5b22cca",
-                "reference": "2e8be54590bde421eb04e461a1421302a5b22cca",
+                "url": "https://api.github.com/repos/laravel/sail/zipball/2276a8d9d6cfdcaad98bf67a34331d100149d5b6",
+                "reference": "2276a8d9d6cfdcaad98bf67a34331d100149d5b6",
                 "shasum": ""
             },
             "require": {
-                "illuminate/console": "^8.0|^9.0",
-                "illuminate/contracts": "^8.0|^9.0",
-                "illuminate/support": "^8.0|^9.0",
-                "php": "^7.3|^8.0"
+                "illuminate/console": "^9.0|^10.0|^11.0",
+                "illuminate/contracts": "^9.0|^10.0|^11.0",
+                "illuminate/support": "^9.0|^10.0|^11.0",
+                "php": "^8.0",
+                "symfony/yaml": "^6.0|^7.0"
+            },
+            "require-dev": {
+                "orchestra/testbench": "^7.0|^8.0|^9.0",
+                "phpstan/phpstan": "^1.10"
             },
             "bin": [
                 "bin/sail"
             ],
             "type": "library",
             "extra": {
-                "branch-alias": {
-                    "dev-master": "1.x-dev"
-                },
                 "laravel": {
                     "providers": [
                         "Laravel\\Sail\\SailServiceProvider"
                     ]
+                },
+                "branch-alias": {
+                    "dev-master": "1.x-dev"
                 }
             },
             "autoload": {
@@ -9689,7 +9986,7 @@
                 "issues": "https://github.com/laravel/sail/issues",
                 "source": "https://github.com/laravel/sail"
             },
-            "time": "2022-12-19T15:41:32+00:00"
+            "time": "2024-01-21T17:13:42+00:00"
         },
         {
             "name": "mockery/mockery",
@@ -11701,6 +11998,78 @@
             ],
             "time": "2022-12-26T15:13:03+00:00"
         },
+        {
+            "name": "symfony/yaml",
+            "version": "v6.4.21",
+            "source": {
+                "type": "git",
+                "url": "https://github.com/symfony/yaml.git",
+                "reference": "f01987f45676778b474468aa266fe2eda1f2bc7e"
+            },
+            "dist": {
+                "type": "zip",
+                "url": "https://api.github.com/repos/symfony/yaml/zipball/f01987f45676778b474468aa266fe2eda1f2bc7e",
+                "reference": "f01987f45676778b474468aa266fe2eda1f2bc7e",
+                "shasum": ""
+            },
+            "require": {
+                "php": ">=8.1",
+                "symfony/deprecation-contracts": "^2.5|^3",
+                "symfony/polyfill-ctype": "^1.8"
+            },
+            "conflict": {
+                "symfony/console": "<5.4"
+            },
+            "require-dev": {
+                "symfony/console": "^5.4|^6.0|^7.0"
+            },
+            "bin": [
+                "Resources/bin/yaml-lint"
+            ],
+            "type": "library",
+            "autoload": {
+                "psr-4": {
+                    "Symfony\\Component\\Yaml\\": ""
+                },
+                "exclude-from-classmap": [
+                    "/Tests/"
+                ]
+            },
+            "notification-url": "https://packagist.org/downloads/",
+            "license": [
+                "MIT"
+            ],
+            "authors": [
+                {
+                    "name": "Fabien Potencier",
+                    "email": "fabien@symfony.com"
+                },
+                {
+                    "name": "Symfony Community",
+                    "homepage": "https://symfony.com/contributors"
+                }
+            ],
+            "description": "Loads and dumps YAML files",
+            "homepage": "https://symfony.com",
+            "support": {
+                "source": "https://github.com/symfony/yaml/tree/v6.4.21"
+            },
+            "funding": [
+                {
+                    "url": "https://symfony.com/sponsor",
+                    "type": "custom"
+                },
+                {
+                    "url": "https://github.com/fabpot",
+                    "type": "github"
+                },
+                {
+                    "url": "https://tidelift.com/funding/github/packagist/symfony/symfony",
+                    "type": "tidelift"
+                }
+            ],
+            "time": "2025-04-04T09:48:44+00:00"
+        },
         {
             "name": "theseer/tokenizer",
             "version": "1.2.1",
@@ -11762,5 +12131,5 @@
         "ext-iconv": "*"
     },
     "platform-dev": [],
-    "plugin-api-version": "2.1.0"
+    "plugin-api-version": "2.3.0"
 }
---FILE---
@@ -68,6 +68,8 @@
 
     'asset_url' => env('ASSET_URL'),
 
+    'force_https' => env('APP_FORCE_HTTPS', false),
+
     /*
     |--------------------------------------------------------------------------
     | Application Timezone
---FILE---
@@ -47,6 +47,9 @@
 
         'ses' => [
             'transport' => 'ses',
+            'key' => env('SES_KEY'),
+            'secret' => env('SES_SECRET'),
+            'region' => env('AWS_SES_REGION', 'us-east-1'),
         ],
 
         'mailgun' => [
---FILE---
@@ -1,47 +1,63 @@
-version: "3.3"
-
-volumes:
-  mysql_data:
-
+# For more information: https://laravel.com/docs/sail
 services:
-  sqldb:
-    image: mysql:5.7
-    container_name: helper-mysql
-    volumes:
-      - mysql_data:/var/lib/mysql
-    environment:
-      - MYSQL_DATABASE=helper
-      - MYSQL_USER=helper
-      - MYSQL_PASSWORD=helper
-      - MYSQL_ROOT_PASSWORD=helper
-    command: --default-storage-engine innodb
-    restart: unless-stopped
-    healthcheck:
-      test: mysqladmin -p$$MYSQL_ROOT_PASSWORD ping -h localhost
-      interval: 20s
-      start_period: 10s
-      timeout: 10s
-      retries: 3
-  helper:
-    image: eloufirhatim/helper:latest
-    container_name: helper-server
-    environment:
-      - DB_CONNECTION=mysql
-      - DB_HOST=sqldb
-      - DB_PORT=3306
-      - DB_DATABASE=helper
-      - DB_USERNAME=helper
-      - DB_PASSWORD=helper
-      - MAIL_MAILER=smtp
-      - MAIL_HOST=smtp.mailtrap.io
-      - MAIL_PORT=2525
-      - MAIL_USERNAME=your_username
-      - MAIL_PASSWORD=your_password
-      - MAIL_ENCRYPTION=tls
-    depends_on:
-      - sqldb
-    restart: "no"
-    ports:
-      - 8000:8000
-    volumes:
-      - /etc/localtime:/etc/localtime
+    laravel.test:
+        build:
+            context: ./vendor/laravel/sail/runtimes/8.3
+            dockerfile: Dockerfile
+            args:
+                WWWGROUP: '${WWWGROUP}'
+        image: sail-8.2/app
+        extra_hosts:
+            - 'host.docker.internal:host-gateway'
+        ports:
+            - '${APP_PORT:-80}:80'
+            - '${VITE_PORT:-5173}:${VITE_PORT:-5173}'
+        environment:
+            WWWUSER: '${WWWUSER}'
+            LARAVEL_SAIL: 1
+            XDEBUG_MODE: '${SAIL_XDEBUG_MODE:-off}'
+            XDEBUG_CONFIG: '${SAIL_XDEBUG_CONFIG:-client_host=host.docker.internal}'
+        volumes:
+            - '.:/var/www/html'
+        networks:
+            - sail
+        depends_on:
+            - mysql
+    mysql:
+        image: 'mysql/mysql-server:8.0'
+        ports:
+            - '${FORWARD_DB_PORT:-3306}:3306'
+        environment:
+            MYSQL_ROOT_PASSWORD: '${DB_PASSWORD}'
+            MYSQL_ROOT_HOST: "%"
+            MYSQL_DATABASE: '${DB_DATABASE}'
+            MYSQL_USER: '${DB_USERNAME}'
+            MYSQL_PASSWORD: '${DB_PASSWORD}'
+            MYSQL_ALLOW_EMPTY_PASSWORD: 1
+        volumes:
+            - 'sail-mysql:/var/lib/mysql'
+            - './vendor/laravel/sail/database/mysql/create-testing-database.sh:/docker-entrypoint-initdb.d/10-create-testing-database.sh'
+        networks:
+            - sail
+        healthcheck:
+            test: ["CMD", "mysqladmin", "ping", "-p${DB_PASSWORD}"]
+            retries: 3
+            timeout: 5s
+    phpmyadmin:
+        image: 'phpmyadmin:latest'
+        ports:
+          - '${PHPMYADMIN_PORT:-8080}:80'
+        environment:
+          MYSQL_ROOT_PASSWORD: '${DB_PASSWORD}'
+        links:
+          - "mysql:db"
+        depends_on:
+          - mysql
+        networks:
+          - sail
+networks:
+    sail:
+        driver: bridge
+volumes:
+    sail-mysql:
+        driver: local
---FILE---
@@ -1,5 +1,5 @@
 {
-    "name": "project-management",
+    "name": "helper",
     "lockfileVersion": 2,
     "requires": true,
     "packages": {
---FILE---
@@ -2,53 +2,43 @@
 # yarn lockfile v1
 
 
-"@esbuild/android-arm@0.15.18":
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/@esbuild/android-arm/-/android-arm-0.15.18.tgz#266d40b8fdcf87962df8af05b76219bc786b4f80"
-  integrity sha512-5GT+kcs2WVGjVs7+boataCkO5Fg0y4kCjzkB5bAip7H4jfnOS3dA6KPiww9W1OEKTKeAcUVhdZGvgI65OXmUnw==
-
-"@esbuild/linux-loong64@0.15.18":
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/@esbuild/linux-loong64/-/linux-loong64-0.15.18.tgz#128b76ecb9be48b60cf5cfc1c63a4f00691a3239"
-  integrity sha512-L4jVKS82XVhw2nvzLg/19ClLWg0y27ulRwuP7lcyL6AbUWB5aPglXY3M21mauDQMDfRLs8cQmeT03r/+X3cZYQ==
-
 "@nodelib/fs.scandir@2.1.5":
   version "2.1.5"
-  resolved "https://registry.yarnpkg.com/@nodelib/fs.scandir/-/fs.scandir-2.1.5.tgz#7619c2eb21b25483f6d167548b4cfd5a7488c3d5"
+  resolved "https://registry.npmjs.org/@nodelib/fs.scandir/-/fs.scandir-2.1.5.tgz"
   integrity sha512-vq24Bq3ym5HEQm2NKCr3yXDwjc7vTsEThRDnkp2DK9p1uqLR+DHurm/NOTo0KG7HYHU7eppKZj3MyqYuMBf62g==
   dependencies:
     "@nodelib/fs.stat" "2.0.5"
     run-parallel "^1.1.9"
 
-"@nodelib/fs.stat@2.0.5", "@nodelib/fs.stat@^2.0.2":
+"@nodelib/fs.stat@^2.0.2", "@nodelib/fs.stat@2.0.5":
   version "2.0.5"
-  resolved "https://registry.yarnpkg.com/@nodelib/fs.stat/-/fs.stat-2.0.5.tgz#5bd262af94e9d25bd1e71b05deed44876a222e8b"
+  resolved "https://registry.npmjs.org/@nodelib/fs.stat/-/fs.stat-2.0.5.tgz"
   integrity sha512-RkhPPp2zrqDAQA/2jNhnztcPAlv64XdhIp7a7454A5ovI7Bukxgt7MX7udwAu3zg1DcpPU0rz3VV1SeaqvY4+A==
 
 "@nodelib/fs.walk@^1.2.3":
   version "1.2.8"
-  resolved "https://registry.yarnpkg.com/@nodelib/fs.walk/-/fs.walk-1.2.8.tgz#e95737e8bb6746ddedf69c556953494f196fe69a"
+  resolved "https://registry.npmjs.org/@nodelib/fs.walk/-/fs.walk-1.2.8.tgz"
   integrity sha512-oGB+UxlgWcgQkgwo8GcEGwemoTFt3FIO9ababBmaGwXIoBKZ+GTy0pP185beGg7Llih/NSHSV2XAs1lnznocSg==
   dependencies:
     "@nodelib/fs.scandir" "2.1.5"
     fastq "^1.6.0"
 
 "@popperjs/core@^2.9.0", "@popperjs/core@^2.9.3":
   version "2.11.6"
-  resolved "https://registry.yarnpkg.com/@popperjs/core/-/core-2.11.6.tgz#cee20bd55e68a1720bdab363ecf0c821ded4cd45"
+  resolved "https://registry.npmjs.org/@popperjs/core/-/core-2.11.6.tgz"
   integrity sha512-50/17A98tWUfQ176raKiOGXuYpLyyVMkxxG6oylzL3BPOlA6ADGdK7EYunSa4I064xerltq9TGXs8HmOk5E+vw==
 
 "@tailwindcss/forms@^0.5.3":
   version "0.5.3"
-  resolved "https://registry.yarnpkg.com/@tailwindcss/forms/-/forms-0.5.3.tgz#e4d7989686cbcaf416c53f1523df5225332a86e7"
+  resolved "https://registry.npmjs.org/@tailwindcss/forms/-/forms-0.5.3.tgz"
   integrity sha512-y5mb86JUoiUgBjY/o6FJSFZSEttfb3Q5gllE4xoKjAAD+vBrnIhE4dViwUuow3va8mpH4s9jyUbUbrRGoRdc2Q==
   dependencies:
     mini-svg-data-uri "^1.2.3"
 
 "@tailwindcss/typography@^0.5.7":
-  version "0.5.8"
-  resolved "https://registry.yarnpkg.com/@tailwindcss/typography/-/typography-0.5.8.tgz#8fb31db5ab0590be6dfa062b1535ac86ad9d12bf"
-  integrity sha512-xGQEp8KXN8Sd8m6R4xYmwxghmswrd0cPnNI2Lc6fmrC3OojysTBJJGSIVwPV56q4t6THFUK3HJ0EaWwpglSxWw==
+  version "0.5.7"
+  resolved "https://registry.npmjs.org/@tailwindcss/typography/-/typography-0.5.7.tgz"
+  integrity sha512-JTTSTrgZfp6Ki4svhPA4mkd9nmQ/j9EfE7SbHJ1cLtthKkpW2OxsFXzSmxbhYbEkfNIyAyhle5p4SYyKRbz/jg==
   dependencies:
     lodash.castarray "^4.4.0"
     lodash.isplainobject "^4.0.6"
@@ -57,7 +47,7 @@
 
 acorn-node@^1.8.2:
   version "1.8.2"
-  resolved "https://registry.yarnpkg.com/acorn-node/-/acorn-node-1.8.2.tgz#114c95d64539e53dede23de8b9d96df7c7ae2af8"
+  resolved "https://registry.npmjs.org/acorn-node/-/acorn-node-1.8.2.tgz"
   integrity sha512-8mt+fslDufLYntIoPAaIMUe/lrbrehIiwmR3t2k9LljIzoigEPF27eLk2hy8zSGzmR/ogr7zbRKINMo1u0yh5A==
   dependencies:
     acorn "^7.0.0"
@@ -66,35 +56,35 @@ acorn-node@^1.8.2:
 
 acorn-walk@^7.0.0:
   version "7.2.0"
-  resolved "https://registry.yarnpkg.com/acorn-walk/-/acorn-walk-7.2.0.tgz#0de889a601203909b0fbe07b8938dc21d2e967bc"
+  resolved "https://registry.npmjs.org/acorn-walk/-/acorn-walk-7.2.0.tgz"
   integrity sha512-OPdCF6GsMIP+Az+aWfAAOEt2/+iVDKE7oy6lJ098aoe59oAmK76qV6Gw60SbZ8jHuG2wH058GF4pLFbYamYrVA==
 
 acorn@^7.0.0:
   version "7.4.1"
-  resolved "https://registry.yarnpkg.com/acorn/-/acorn-7.4.1.tgz#feaed255973d2e77555b83dbc08851a6c63520fa"
+  resolved "https://registry.npmjs.org/acorn/-/acorn-7.4.1.tgz"
   integrity sha512-nQyp0o1/mNdbTO1PO6kHkwSrmgZ0MT/jCCpNiwbUjGoRN4dlBhqJtoQuCnEOKzgTVwg0ZWiCoQy6SxMebQVh8A==
 
 anymatch@~3.1.2:
-  version "3.1.3"
-  resolved "https://registry.yarnpkg.com/anymatch/-/anymatch-3.1.3.tgz#790c58b19ba1720a84205b57c618d5ad8524973e"
-  integrity sha512-KMReFUr0B4t+D+OBkjR3KYqvocp2XaSzO55UcB6mgQMd3KbcE+mWTyvVV7D/zsdEbNnV6acZUutkiHQXvTr1Rw==
+  version "3.1.2"
+  resolved "https://registry.npmjs.org/anymatch/-/anymatch-3.1.2.tgz"
+  integrity sha512-P43ePfOAIupkguHUycrc4qJ9kz8ZiuOUijaETwX7THt0Y/GNK7v0aa8rY816xWjZ7rJdA5XdMcpVFTKMq+RvWg==
   dependencies:
     normalize-path "^3.0.0"
     picomatch "^2.0.4"
 
 arg@^5.0.2:
   version "5.0.2"
-  resolved "https://registry.yarnpkg.com/arg/-/arg-5.0.2.tgz#c81433cc427c92c4dcf4865142dbca6f15acd59c"
+  resolved "https://registry.npmjs.org/arg/-/arg-5.0.2.tgz"
   integrity sha512-PYjyFOLKQ9y57JvQ6QLo8dAgNqswh8M1RMJYdQduT6xbWSgK36P/Z/v+p888pM69jMMfS8Xd8F6I1kQ/I9HUGg==
 
 asynckit@^0.4.0:
   version "0.4.0"
-  resolved "https://registry.yarnpkg.com/asynckit/-/asynckit-0.4.0.tgz#c79ed97f7f34cb8f2ba1bc9790bcc366474b4b79"
+  resolved "https://registry.npmjs.org/asynckit/-/asynckit-0.4.0.tgz"
   integrity sha512-Oei9OH4tRh0YqU3GxhX79dM/mwVgvbZJaSNaRk+bshkj0S5cfHcgYakreBjrHwatXKbz+IoIdYLxrKim2MjW0Q==
 
 autoprefixer@^10.4.13:
   version "10.4.13"
-  resolved "https://registry.yarnpkg.com/autoprefixer/-/autoprefixer-10.4.13.tgz#b5136b59930209a321e9fa3dca2e7c4d223e83a8"
+  resolved "https://registry.npmjs.org/autoprefixer/-/autoprefixer-10.4.13.tgz"
   integrity sha512-49vKpMqcZYsJjwotvt4+h/BCjJVnhGwcLpDt5xkcaOG3eLrG/HUYLagrihYsQ+qrIBgIzX1Rw7a6L8I/ZA1Atg==
   dependencies:
     browserslist "^4.21.4"
@@ -105,29 +95,29 @@ autoprefixer@^10.4.13:
     postcss-value-parser "^4.2.0"
 
 axios@^1.1.2:
-  version "1.2.1"
-  resolved "https://registry.yarnpkg.com/axios/-/axios-1.2.1.tgz#44cf04a3c9f0c2252ebd85975361c026cb9f864a"
-  integrity sha512-I88cFiGu9ryt/tfVEi4kX2SITsvDddTajXTOFmt2uK1ZVA8LytjtdeyefdQWEf5PU8w+4SSJDoYnggflB5tW4A==
+  version "1.1.3"
+  resolved "https://registry.npmjs.org/axios/-/axios-1.1.3.tgz"
+  integrity sha512-00tXVRwKx/FZr/IDVFt4C+f9FYairX517WoGCL6dpOntqLkZofjhu43F/Xl44UOpqa+9sLFDrG/XAnFsUYgkDA==
   dependencies:
     follow-redirects "^1.15.0"
     form-data "^4.0.0"
     proxy-from-env "^1.1.0"
 
 binary-extensions@^2.0.0:
   version "2.2.0"
-  resolved "https://registry.yarnpkg.com/binary-extensions/-/binary-extensions-2.2.0.tgz#75f502eeaf9ffde42fc98829645be4ea76bd9e2d"
+  resolved "https://registry.npmjs.org/binary-extensions/-/binary-extensions-2.2.0.tgz"
   integrity sha512-jDctJ/IVQbZoJykoeHbhXpOlNBqGNcwXJKJog42E5HDPUwQTSdjCHdihjj0DlnheQ7blbT6dHOafNAiS8ooQKA==
 
 braces@^3.0.2, braces@~3.0.2:
   version "3.0.2"
-  resolved "https://registry.yarnpkg.com/braces/-/braces-3.0.2.tgz#3454e1a462ee8d599e236df336cd9ea4f8afe107"
+  resolved "https://registry.npmjs.org/braces/-/braces-3.0.2.tgz"
   integrity sha512-b8um+L1RzM3WDSzvhm6gIz1yfTbBt6YTlcEKAvsmqCZZFw46z626lVj9j1yEPW33H5H+lBQpZMP1k8l+78Ha0A==
   dependencies:
     fill-range "^7.0.1"
 
-browserslist@^4.21.4:
+browserslist@^4.21.4, "browserslist@>= 4.21.0":
   version "4.21.4"
-  resolved "https://registry.yarnpkg.com/browserslist/-/browserslist-4.21.4.tgz#e7496bbc67b9e39dd0f98565feccdcb0d4ff6987"
+  resolved "https://registry.npmjs.org/browserslist/-/browserslist-4.21.4.tgz"
   integrity sha512-CBHJJdDmgjl3daYjN5Cp5kbTf1mUhZoS+beLklHIvkOWscs83YAhLlF3Wsh/lciQYAcbBJgTOD44VtG31ZM4Hw==
   dependencies:
     caniuse-lite "^1.0.30001400"
@@ -137,17 +127,17 @@ browserslist@^4.21.4:
 
 camelcase-css@^2.0.1:
   version "2.0.1"
-  resolved "https://registry.yarnpkg.com/camelcase-css/-/camelcase-css-2.0.1.tgz#ee978f6947914cc30c6b44741b6ed1df7f043fd5"
+  resolved "https://registry.npmjs.org/camelcase-css/-/camelcase-css-2.0.1.tgz"
   integrity sha512-QOSvevhslijgYwRx6Rv7zKdMF8lbRmx+uQGx2+vDc+KI/eBnsy9kit5aj23AgGu3pa4t9AgwbnXWqS+iOY+2aA==
 
 caniuse-lite@^1.0.30001400, caniuse-lite@^1.0.30001426:
-  version "1.0.30001441"
-  resolved "https://registry.yarnpkg.com/caniuse-lite/-/caniuse-lite-1.0.30001441.tgz#987437b266260b640a23cd18fbddb509d7f69f3e"
-  integrity sha512-OyxRR4Vof59I3yGWXws6i908EtGbMzVUi3ganaZQHmydk1iwDhRnvaPG2WaR0KcqrDFKrxVZHULT396LEPhXfg==
+  version "1.0.30001429"
+  resolved "https://registry.npmjs.org/caniuse-lite/-/caniuse-lite-1.0.30001429.tgz"
+  integrity sha512-511ThLu1hF+5RRRt0zYCf2U2yRr9GPF6m5y90SBCWsvSoYoW7yAGlv/elyPaNfvGCkp6kj/KFZWU0BMA69Prsg==
 
-"chokidar@>=3.0.0 <4.0.0", chokidar@^3.5.3:
+chokidar@^3.5.3, "chokidar@>=3.0.0 <4.0.0":
   version "3.5.3"
-  resolved "https://registry.yarnpkg.com/chokidar/-/chokidar-3.5.3.tgz#1cf37c8707b932bd1af1ae22c0432e2acd1903bd"
+  resolved "https://registry.npmjs.org/chokidar/-/chokidar-3.5.3.tgz"
   integrity sha512-Dr3sfKRP6oTcjf2JmUmFJfeVMvXBdegxB0iVQ5eb2V10uFJUCAS8OByZdVAyVb8xXNz3GjjTgj9kLWsZTqE6kw==
   dependencies:
     anymatch "~3.1.2"
@@ -162,34 +152,34 @@ caniuse-lite@^1.0.30001400, caniuse-lite@^1.0.30001426:
 
 color-name@^1.1.4:
   version "1.1.4"
-  resolved "https://registry.yarnpkg.com/color-name/-/color-name-1.1.4.tgz#c2a09a87acbde69543de6f63fa3995c826c536a2"
+  resolved "https://registry.npmjs.org/color-name/-/color-name-1.1.4.tgz"
   integrity sha512-dOy+3AuW3a2wNbZHIuMZpTcgjGuLU/uBL/ubcZF9OXbDo8ff4O8yVp5Bf0efS8uEoYo5q4Fx7dY9OgQGXgAsQA==
 
 combined-stream@^1.0.8:
   version "1.0.8"
-  resolved "https://registry.yarnpkg.com/combined-stream/-/combined-stream-1.0.8.tgz#c3d45a8b34fd730631a110a8a2520682b31d5a7f"
+  resolved "https://registry.npmjs.org/combined-stream/-/combined-stream-1.0.8.tgz"
   integrity sha512-FQN4MRfuJeHf7cBbBMJFXhKSDq+2kAArBlmRBvcvFE5BB1HZKXtSFASDhdlz9zOYwxh8lDdnvmMOe/+5cdoEdg==
   dependencies:
     delayed-stream "~1.0.0"
 
 cssesc@^3.0.0:
   version "3.0.0"
-  resolved "https://registry.yarnpkg.com/cssesc/-/cssesc-3.0.0.tgz#37741919903b868565e1c09ea747445cd18983ee"
+  resolved "https://registry.npmjs.org/cssesc/-/cssesc-3.0.0.tgz"
   integrity sha512-/Tb/JcjK111nNScGob5MNtsntNM1aCNUDipB/TkwZFhyDrrE47SOx/18wF2bbjgc3ZzCSKW1T5nt5EbFoAz/Vg==
 
 defined@^1.0.0:
   version "1.0.1"
-  resolved "https://registry.yarnpkg.com/defined/-/defined-1.0.1.tgz#c0b9db27bfaffd95d6f61399419b893df0f91ebf"
+  resolved "https://registry.npmjs.org/defined/-/defined-1.0.1.tgz"
   integrity sha512-hsBd2qSVCRE+5PmNdHt1uzyrFu5d3RwmFDKzyNZMFq/EwDNJF7Ee5+D5oEKF0hU6LhtoUF1macFvOe4AskQC1Q==
 
 delayed-stream@~1.0.0:
   version "1.0.0"
-  resolved "https://registry.yarnpkg.com/delayed-stream/-/delayed-stream-1.0.0.tgz#df3ae199acadfb7d440aaae0b29e2272b24ec619"
+  resolved "https://registry.npmjs.org/delayed-stream/-/delayed-stream-1.0.0.tgz"
   integrity sha512-ZySD7Nf91aLB0RxL4KGrKHBXl7Eds1DAmEdcoVawXnLD7SDhpNgtuII2aAkg7a7QS41jxPSZ17p4VdGnMHk3MQ==
 
 detective@^5.2.1:
   version "5.2.1"
-  resolved "https://registry.yarnpkg.com/detective/-/detective-5.2.1.tgz#6af01eeda11015acb0e73f933242b70f24f91034"
+  resolved "https://registry.npmjs.org/detective/-/detective-5.2.1.tgz"
   integrity sha512-v9XE1zRnz1wRtgurGu0Bs8uHKFSTdteYZNbIPFVhUZ39L/S79ppMpdmVOZAnoz1jfEFodc48n6MX483Xo3t1yw==
   dependencies:
     acorn-node "^1.8.2"
@@ -198,155 +188,60 @@ detective@^5.2.1:
 
 didyoumean@^1.2.2:
   version "1.2.2"
-  resolved "https://registry.yarnpkg.com/didyoumean/-/didyoumean-1.2.2.tgz#989346ffe9e839b4555ecf5666edea0d3e8ad037"
+  resolved "https://registry.npmjs.org/didyoumean/-/didyoumean-1.2.2.tgz"
   integrity sha512-gxtyfqMg7GKyhQmb056K7M3xszy/myH8w+B4RT+QXBQsvAOdc3XymqDDPHx1BgPgsdAA5SIifona89YtRATDzw==
 
 dlv@^1.1.3:
   version "1.1.3"
-  resolved "https://registry.yarnpkg.com/dlv/-/dlv-1.1.3.tgz#5c198a8a11453596e751494d49874bc7732f2e79"
+  resolved "https://registry.npmjs.org/dlv/-/dlv-1.1.3.tgz"
   integrity sha512-+HlytyjlPKnIG8XuRG8WvmBP8xs8P71y+SKKS6ZXWoEgLuePxtDoUEiH7WkdePWrQ5JBpE6aoVqfZfJUQkjXwA==
 
 electron-to-chromium@^1.4.251:
   version "1.4.284"
-  resolved "https://registry.yarnpkg.com/electron-to-chromium/-/electron-to-chromium-1.4.284.tgz#61046d1e4cab3a25238f6bf7413795270f125592"
+  resolved "https://registry.npmjs.org/electron-to-chromium/-/electron-to-chromium-1.4.284.tgz"
   integrity sha512-M8WEXFuKXMYMVr45fo8mq0wUrrJHheiKZf6BArTKk9ZBYCKJEOU5H8cdWgDT+qCVZf7Na4lVUaZsA+h6uA9+PA==
 
-esbuild-android-64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-android-64/-/esbuild-android-64-0.15.18.tgz#20a7ae1416c8eaade917fb2453c1259302c637a5"
-  integrity sha512-wnpt3OXRhcjfIDSZu9bnzT4/TNTDsOUvip0foZOUBG7QbSt//w3QV4FInVJxNhKc/ErhUxc5z4QjHtMi7/TbgA==
-
-esbuild-android-arm64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-android-arm64/-/esbuild-android-arm64-0.15.18.tgz#9cc0ec60581d6ad267568f29cf4895ffdd9f2f04"
-  integrity sha512-G4xu89B8FCzav9XU8EjsXacCKSG2FT7wW9J6hOc18soEHJdtWu03L3TQDGf0geNxfLTtxENKBzMSq9LlbjS8OQ==
-
-esbuild-darwin-64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-darwin-64/-/esbuild-darwin-64-0.15.18.tgz#428e1730ea819d500808f220fbc5207aea6d4410"
-  integrity sha512-2WAvs95uPnVJPuYKP0Eqx+Dl/jaYseZEUUT1sjg97TJa4oBtbAKnPnl3b5M9l51/nbx7+QAEtuummJZW0sBEmg==
-
-esbuild-darwin-arm64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-darwin-arm64/-/esbuild-darwin-arm64-0.15.18.tgz#b6dfc7799115a2917f35970bfbc93ae50256b337"
-  integrity sha512-tKPSxcTJ5OmNb1btVikATJ8NftlyNlc8BVNtyT/UAr62JFOhwHlnoPrhYWz09akBLHI9nElFVfWSTSRsrZiDUA==
-
-esbuild-freebsd-64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-freebsd-64/-/esbuild-freebsd-64-0.15.18.tgz#4e190d9c2d1e67164619ae30a438be87d5eedaf2"
-  integrity sha512-TT3uBUxkteAjR1QbsmvSsjpKjOX6UkCstr8nMr+q7zi3NuZ1oIpa8U41Y8I8dJH2fJgdC3Dj3CXO5biLQpfdZA==
-
-esbuild-freebsd-arm64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-freebsd-arm64/-/esbuild-freebsd-arm64-0.15.18.tgz#18a4c0344ee23bd5a6d06d18c76e2fd6d3f91635"
-  integrity sha512-R/oVr+X3Tkh+S0+tL41wRMbdWtpWB8hEAMsOXDumSSa6qJR89U0S/PpLXrGF7Wk/JykfpWNokERUpCeHDl47wA==
-
-esbuild-linux-32@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-linux-32/-/esbuild-linux-32-0.15.18.tgz#9a329731ee079b12262b793fb84eea762e82e0ce"
-  integrity sha512-lphF3HiCSYtaa9p1DtXndiQEeQDKPl9eN/XNoBf2amEghugNuqXNZA/ZovthNE2aa4EN43WroO0B85xVSjYkbg==
-
-esbuild-linux-64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-linux-64/-/esbuild-linux-64-0.15.18.tgz#532738075397b994467b514e524aeb520c191b6c"
-  integrity sha512-hNSeP97IviD7oxLKFuii5sDPJ+QHeiFTFLoLm7NZQligur8poNOWGIgpQ7Qf8Balb69hptMZzyOBIPtY09GZYw==
-
-esbuild-linux-arm64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-linux-arm64/-/esbuild-linux-arm64-0.15.18.tgz#5372e7993ac2da8f06b2ba313710d722b7a86e5d"
-  integrity sha512-54qr8kg/6ilcxd+0V3h9rjT4qmjc0CccMVWrjOEM/pEcUzt8X62HfBSeZfT2ECpM7104mk4yfQXkosY8Quptug==
-
-esbuild-linux-arm@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-linux-arm/-/esbuild-linux-arm-0.15.18.tgz#e734aaf259a2e3d109d4886c9e81ec0f2fd9a9cc"
-  integrity sha512-UH779gstRblS4aoS2qpMl3wjg7U0j+ygu3GjIeTonCcN79ZvpPee12Qun3vcdxX+37O5LFxz39XeW2I9bybMVA==
-
-esbuild-linux-mips64le@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-linux-mips64le/-/esbuild-linux-mips64le-0.15.18.tgz#c0487c14a9371a84eb08fab0e1d7b045a77105eb"
-  integrity sha512-Mk6Ppwzzz3YbMl/ZZL2P0q1tnYqh/trYZ1VfNP47C31yT0K8t9s7Z077QrDA/guU60tGNp2GOwCQnp+DYv7bxQ==
-
-esbuild-linux-ppc64le@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-linux-ppc64le/-/esbuild-linux-ppc64le-0.15.18.tgz#af048ad94eed0ce32f6d5a873f7abe9115012507"
-  integrity sha512-b0XkN4pL9WUulPTa/VKHx2wLCgvIAbgwABGnKMY19WhKZPT+8BxhZdqz6EgkqCLld7X5qiCY2F/bfpUUlnFZ9w==
-
-esbuild-linux-riscv64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-linux-riscv64/-/esbuild-linux-riscv64-0.15.18.tgz#423ed4e5927bd77f842bd566972178f424d455e6"
-  integrity sha512-ba2COaoF5wL6VLZWn04k+ACZjZ6NYniMSQStodFKH/Pu6RxzQqzsmjR1t9QC89VYJxBeyVPTaHuBMCejl3O/xg==
-
-esbuild-linux-s390x@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-linux-s390x/-/esbuild-linux-s390x-0.15.18.tgz#21d21eaa962a183bfb76312e5a01cc5ae48ce8eb"
-  integrity sha512-VbpGuXEl5FCs1wDVp93O8UIzl3ZrglgnSQ+Hu79g7hZu6te6/YHgVJxCM2SqfIila0J3k0csfnf8VD2W7u2kzQ==
-
-esbuild-netbsd-64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-netbsd-64/-/esbuild-netbsd-64-0.15.18.tgz#ae75682f60d08560b1fe9482bfe0173e5110b998"
-  integrity sha512-98ukeCdvdX7wr1vUYQzKo4kQ0N2p27H7I11maINv73fVEXt2kyh4K4m9f35U1K43Xc2QGXlzAw0K9yoU7JUjOg==
-
-esbuild-openbsd-64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-openbsd-64/-/esbuild-openbsd-64-0.15.18.tgz#79591a90aa3b03e4863f93beec0d2bab2853d0a8"
-  integrity sha512-yK5NCcH31Uae076AyQAXeJzt/vxIo9+omZRKj1pauhk3ITuADzuOx5N2fdHrAKPxN+zH3w96uFKlY7yIn490xQ==
-
-esbuild-sunos-64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-sunos-64/-/esbuild-sunos-64-0.15.18.tgz#fd528aa5da5374b7e1e93d36ef9b07c3dfed2971"
-  integrity sha512-On22LLFlBeLNj/YF3FT+cXcyKPEI263nflYlAhz5crxtp3yRG1Ugfr7ITyxmCmjm4vbN/dGrb/B7w7U8yJR9yw==
-
-esbuild-windows-32@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-windows-32/-/esbuild-windows-32-0.15.18.tgz#0e92b66ecdf5435a76813c4bc5ccda0696f4efc3"
-  integrity sha512-o+eyLu2MjVny/nt+E0uPnBxYuJHBvho8vWsC2lV61A7wwTWC3jkN2w36jtA+yv1UgYkHRihPuQsL23hsCYGcOQ==
-
-esbuild-windows-64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-windows-64/-/esbuild-windows-64-0.15.18.tgz#0fc761d785414284fc408e7914226d33f82420d0"
-  integrity sha512-qinug1iTTaIIrCorAUjR0fcBk24fjzEedFYhhispP8Oc7SFvs+XeW3YpAKiKp8dRpizl4YYAhxMjlftAMJiaUw==
-
-esbuild-windows-arm64@0.15.18:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild-windows-arm64/-/esbuild-windows-arm64-0.15.18.tgz#5b5bdc56d341d0922ee94965c89ee120a6a86eb7"
-  integrity sha512-q9bsYzegpZcLziq0zgUi5KqGVtfhjxGbnksaBFYmWLxeV/S1fK4OLdq2DFYnXcLMjlZw2L0jLsk1eGoB522WXQ==
+esbuild-linux-64@0.15.12:
+  version "0.15.12"
+  resolved "https://registry.npmjs.org/esbuild-linux-64/-/esbuild-linux-64-0.15.12.tgz"
+  integrity sha512-QcgCKb7zfJxqT9o5z9ZUeGH1k8N6iX1Y7VNsEi5F9+HzN1OIx7ESxtQXDN9jbeUSPiRH1n9cw6gFT3H4qbdvcA==
 
 esbuild@^0.15.9:
-  version "0.15.18"
-  resolved "https://registry.yarnpkg.com/esbuild/-/esbuild-0.15.18.tgz#ea894adaf3fbc036d32320a00d4d6e4978a2f36d"
-  integrity sha512-x/R72SmW3sSFRm5zrrIjAhCeQSAWoni3CmHEqfQrZIQTM3lVCdehdwuIqaOtfC2slvpdlLa62GYoN8SxT23m6Q==
+  version "0.15.12"
+  resolved "https://registry.npmjs.org/esbuild/-/esbuild-0.15.12.tgz"
+  integrity sha512-PcT+/wyDqJQsRVhaE9uX/Oq4XLrFh0ce/bs2TJh4CSaw9xuvI+xFrH2nAYOADbhQjUgAhNWC5LKoUsakm4dxng==
   optionalDependencies:
-    "@esbuild/android-arm" "0.15.18"
-    "@esbuild/linux-loong64" "0.15.18"
-    esbuild-android-64 "0.15.18"
-    esbuild-android-arm64 "0.15.18"
-    esbuild-darwin-64 "0.15.18"
-    esbuild-darwin-arm64 "0.15.18"
-    esbuild-freebsd-64 "0.15.18"
-    esbuild-freebsd-arm64 "0.15.18"
-    esbuild-linux-32 "0.15.18"
-    esbuild-linux-64 "0.15.18"
-    esbuild-linux-arm "0.15.18"
-    esbuild-linux-arm64 "0.15.18"
-    esbuild-linux-mips64le "0.15.18"
-    esbuild-linux-ppc64le "0.15.18"
-    esbuild-linux-riscv64 "0.15.18"
-    esbuild-linux-s390x "0.15.18"
-    esbuild-netbsd-64 "0.15.18"
-    esbuild-openbsd-64 "0.15.18"
-    esbuild-sunos-64 "0.15.18"
-    esbuild-windows-32 "0.15.18"
-    esbuild-windows-64 "0.15.18"
-    esbuild-windows-arm64 "0.15.18"
+    "@esbuild/android-arm" "0.15.12"
+    "@esbuild/linux-loong64" "0.15.12"
+    esbuild-android-64 "0.15.12"
+    esbuild-android-arm64 "0.15.12"
+    esbuild-darwin-64 "0.15.12"
+    esbuild-darwin-arm64 "0.15.12"
+    esbuild-freebsd-64 "0.15.12"
+    esbuild-freebsd-arm64 "0.15.12"
+    esbuild-linux-32 "0.15.12"
+    esbuild-linux-64 "0.15.12"
+    esbuild-linux-arm "0.15.12"
+    esbuild-linux-arm64 "0.15.12"
+    esbuild-linux-mips64le "0.15.12"
+    esbuild-linux-ppc64le "0.15.12"
+    esbuild-linux-riscv64 "0.15.12"
+    esbuild-linux-s390x "0.15.12"
+    esbuild-netbsd-64 "0.15.12"
+    esbuild-openbsd-64 "0.15.12"
+    esbuild-sunos-64 "0.15.12"
+    esbuild-windows-32 "0.15.12"
+    esbuild-windows-64 "0.15.12"
+    esbuild-windows-arm64 "0.15.12"
 
 escalade@^3.1.1:
   version "3.1.1"
-  resolved "https://registry.yarnpkg.com/escalade/-/escalade-3.1.1.tgz#d8cfdc7000965c5a0174b4a82eaa5c0552742e40"
+  resolved "https://registry.npmjs.org/escalade/-/escalade-3.1.1.tgz"
   integrity sha512-k0er2gUkLf8O0zKJiAhmkTnJlTvINGv7ygDNPbeIsX/TJjGJZHuh9B2UxbsaEkmlEo9MfhrSzmhIlhRlI2GXnw==
 
 fast-glob@^3.2.12:
   version "3.2.12"
-  resolved "https://registry.yarnpkg.com/fast-glob/-/fast-glob-3.2.12.tgz#7f39ec99c2e6ab030337142da9e0c18f37afae80"
+  resolved "https://registry.npmjs.org/fast-glob/-/fast-glob-3.2.12.tgz"
   integrity sha512-DVj4CQIYYow0BlaelwK1pHl5n5cRSJfM60UA0zK891sVInoPri2Ekj7+e1CT3/3qxXenpI+nBBmQAcJPJgaj4w==
   dependencies:
     "@nodelib/fs.stat" "^2.0.2"
@@ -356,35 +251,35 @@ fast-glob@^3.2.12:
     micromatch "^4.0.4"
 
 fastq@^1.6.0:
-  version "1.14.0"
-  resolved "https://registry.yarnpkg.com/fastq/-/fastq-1.14.0.tgz#107f69d7295b11e0fccc264e1fc6389f623731ce"
-  integrity sha512-eR2D+V9/ExcbF9ls441yIuN6TI2ED1Y2ZcA5BmMtJsOkWOFRJQ0Jt0g1UwqXJJVAb+V+umH5Dfr8oh4EVP7VVg==
+  version "1.13.0"
+  resolved "https://registry.npmjs.org/fastq/-/fastq-1.13.0.tgz"
+  integrity sha512-YpkpUnK8od0o1hmeSc7UUs/eB/vIPWJYjKck2QKIzAf71Vm1AAQ3EbuZB3g2JIy+pg+ERD0vqI79KyZiB2e2Nw==
   dependencies:
     reusify "^1.0.4"
 
 fill-range@^7.0.1:
   version "7.0.1"
-  resolved "https://registry.yarnpkg.com/fill-range/-/fill-range-7.0.1.tgz#1919a6a7c75fe38b2c7c77e5198535da9acdda40"
+  resolved "https://registry.npmjs.org/fill-range/-/fill-range-7.0.1.tgz"
   integrity sha512-qOo9F+dMUmC2Lcb4BbVvnKJxTPjCm+RRpe4gDuGrzkL7mEVl/djYSu2OdQ2Pa302N4oqkSg9ir6jaLWJ2USVpQ==
   dependencies:
     to-regex-range "^5.0.1"
 
 flowbite@^1.5.3:
-  version "1.5.5"
-  resolved "https://registry.yarnpkg.com/flowbite/-/flowbite-1.5.5.tgz#0adb062e1c5b31dfd1e71bd1acfcda6cbc69e728"
-  integrity sha512-LWJteH6zO+6BrnerH6GEU9OFpjWmkCWi9BD3XnJdBOVevNnt7u8gW+S+4keqD5OGpHu+QU860pLzNKeNlhlf6g==
+  version "1.5.3"
+  resolved "https://registry.npmjs.org/flowbite/-/flowbite-1.5.3.tgz"
+  integrity sha512-e2OHfndxTHtGMqcPqvqwg3gGLg57hmIDVgE/BazMDccgirQ0JEtirKnbZZ4WSOIEhNDgO9pJZuyC8rRlcMm6pQ==
   dependencies:
     "@popperjs/core" "^2.9.3"
     mini-svg-data-uri "^1.4.3"
 
 follow-redirects@^1.15.0:
   version "1.15.2"
-  resolved "https://registry.yarnpkg.com/follow-redirects/-/follow-redirects-1.15.2.tgz#b460864144ba63f2681096f274c4e57026da2c13"
+  resolved "https://registry.npmjs.org/follow-redirects/-/follow-redirects-1.15.2.tgz"
   integrity sha512-VQLG33o04KaQ8uYi2tVNbdrWp1QWxNNea+nmIB4EVM28v0hmP17z7aG1+wAkNzVq4KeXTq3221ye5qTJP91JwA==
 
 form-data@^4.0.0:
   version "4.0.0"
-  resolved "https://registry.yarnpkg.com/form-data/-/form-data-4.0.0.tgz#93919daeaf361ee529584b9b31664dc12c9fa452"
+  resolved "https://registry.npmjs.org/form-data/-/form-data-4.0.0.tgz"
   integrity sha512-ETEklSGi5t0QMZuiXoA/Q6vcnxcLQP5vdugSpuAyi6SVGi2clPPp+xgEhuMaHC+zGgn31Kd235W35f7Hykkaww==
   dependencies:
     asynckit "^0.4.0"
@@ -393,191 +288,193 @@ form-data@^4.0.0:
 
 fraction.js@^4.2.0:
   version "4.2.0"
-  resolved "https://registry.yarnpkg.com/fraction.js/-/fraction.js-4.2.0.tgz#448e5109a313a3527f5a3ab2119ec4cf0e0e2950"
+  resolved "https://registry.npmjs.org/fraction.js/-/fraction.js-4.2.0.tgz"
   integrity sha512-MhLuK+2gUcnZe8ZHlaaINnQLl0xRIGRfcGk2yl8xoQAfHrSsL3rYu6FCmBdkdbhc9EPlwyGHewaRsvwRMJtAlA==
 
-fsevents@~2.3.2:
-  version "2.3.2"
-  resolved "https://registry.yarnpkg.com/fsevents/-/fsevents-2.3.2.tgz#8a526f78b8fdf4623b709e0b975c52c24c02fd1a"
-  integrity sha512-xiqMQR4xAeHTuB9uWm+fFRcIOgKBMiOBP+eXiyT7jsgVCq1bkVygt00oASowB7EdtpOHaaPgKt812P9ab+DDKA==
-
 function-bind@^1.1.1:
   version "1.1.1"
-  resolved "https://registry.yarnpkg.com/function-bind/-/function-bind-1.1.1.tgz#a56899d3ea3c9bab874bb9773b7c5ede92f4895d"
+  resolved "https://registry.npmjs.org/function-bind/-/function-bind-1.1.1.tgz"
   integrity sha512-yIovAzMX49sF8Yl58fSCWJ5svSLuaibPxXQJFLmBObTuCr0Mf1KiPopGM9NiFjiYBCbfaa2Fh6breQ6ANVTI0A==
 
-glob-parent@^5.1.2, glob-parent@~5.1.2:
+glob-parent@^5.1.2:
   version "5.1.2"
-  resolved "https://registry.yarnpkg.com/glob-parent/-/glob-parent-5.1.2.tgz#869832c58034fe68a4093c17dc15e8340d8401c4"
+  resolved "https://registry.npmjs.org/glob-parent/-/glob-parent-5.1.2.tgz"
   integrity sha512-AOIgSQCepiJYwP3ARnGx+5VnTu2HBYdzbGP45eLw1vr3zB3vZLeyed1sC9hnbcOc9/SrMyM5RPQrkGz4aS9Zow==
   dependencies:
     is-glob "^4.0.1"
 
 glob-parent@^6.0.2:
   version "6.0.2"
-  resolved "https://registry.yarnpkg.com/glob-parent/-/glob-parent-6.0.2.tgz#6d237d99083950c79290f24c7642a3de9a28f9e3"
+  resolved "https://registry.npmjs.org/glob-parent/-/glob-parent-6.0.2.tgz"
   integrity sha512-XxwI8EOhVQgWp6iDL+3b0r86f4d6AX6zSU55HfB4ydCEuXLXc5FcYeOu+nnGftS4TEju/11rt4KJPTMgbfmv4A==
   dependencies:
     is-glob "^4.0.3"
 
+glob-parent@~5.1.2:
+  version "5.1.2"
+  resolved "https://registry.npmjs.org/glob-parent/-/glob-parent-5.1.2.tgz"
+  integrity sha512-AOIgSQCepiJYwP3ARnGx+5VnTu2HBYdzbGP45eLw1vr3zB3vZLeyed1sC9hnbcOc9/SrMyM5RPQrkGz4aS9Zow==
+  dependencies:
+    is-glob "^4.0.1"
+
 has@^1.0.3:
   version "1.0.3"
-  resolved "https://registry.yarnpkg.com/has/-/has-1.0.3.tgz#722d7cbfc1f6aa8241f16dd814e011e1f41e8796"
+  resolved "https://registry.npmjs.org/has/-/has-1.0.3.tgz"
   integrity sha512-f2dvO0VU6Oej7RkWJGrehjbzMAjFp5/VKPp5tTpWIV4JHHZK1/BxbFRtf/siA2SWTe09caDmVtYYzWEIbBS4zw==
   dependencies:
     function-bind "^1.1.1"
 
 immutable@^4.0.0:
-  version "4.2.1"
-  resolved "https://registry.yarnpkg.com/immutable/-/immutable-4.2.1.tgz#8a4025691018c560a40c67e43d698f816edc44d4"
-  integrity sha512-7WYV7Q5BTs0nlQm7tl92rDYYoyELLKHoDMBKhrxEoiV4mrfVdRz8hzPiYOzH7yWjzoVEamxRuAqhxL2PLRwZYQ==
+  version "4.1.0"
+  resolved "https://registry.npmjs.org/immutable/-/immutable-4.1.0.tgz"
+  integrity sha512-oNkuqVTA8jqG1Q6c+UglTOD1xhC1BtjKI7XkCXRkZHrN5m18/XsnUp8Q89GkQO/z+0WjonSvl0FLhDYftp46nQ==
 
 is-binary-path@~2.1.0:
   version "2.1.0"
-  resolved "https://registry.yarnpkg.com/is-binary-path/-/is-binary-path-2.1.0.tgz#ea1f7f3b80f064236e83470f86c09c254fb45b09"
+  resolved "https://registry.npmjs.org/is-binary-path/-/is-binary-path-2.1.0.tgz"
   integrity sha512-ZMERYes6pDydyuGidse7OsHxtbI7WVeUEozgR/g7rd0xUimYNlvZRE/K2MgZTjWy725IfelLeVcEM97mmtRGXw==
   dependencies:
     binary-extensions "^2.0.0"
 
 is-core-module@^2.9.0:
   version "2.11.0"
-  resolved "https://registry.yarnpkg.com/is-core-module/-/is-core-module-2.11.0.tgz#ad4cb3e3863e814523c96f3f58d26cc570ff0144"
+  resolved "https://registry.npmjs.org/is-core-module/-/is-core-module-2.11.0.tgz"
   integrity sha512-RRjxlvLDkD1YJwDbroBHMb+cukurkDWNyHx7D3oNB5x9rb5ogcksMC5wHCadcXoo67gVr/+3GFySh3134zi6rw==
   dependencies:
     has "^1.0.3"
 
 is-extglob@^2.1.1:
   version "2.1.1"
-  resolved "https://registry.yarnpkg.com/is-extglob/-/is-extglob-2.1.1.tgz#a88c02535791f02ed37c76a1b9ea9773c833f8c2"
+  resolved "https://registry.npmjs.org/is-extglob/-/is-extglob-2.1.1.tgz"
   integrity sha512-SbKbANkN603Vi4jEZv49LeVJMn4yGwsbzZworEoyEiutsN3nJYdbO36zfhGJ6QEDpOZIFkDtnq5JRxmvl3jsoQ==
 
 is-glob@^4.0.1, is-glob@^4.0.3, is-glob@~4.0.1:
   version "4.0.3"
-  resolved "https://registry.yarnpkg.com/is-glob/-/is-glob-4.0.3.tgz#64f61e42cbbb2eec2071a9dac0b28ba1e65d5084"
+  resolved "https://registry.npmjs.org/is-glob/-/is-glob-4.0.3.tgz"
   integrity sha512-xelSayHH36ZgE7ZWhli7pW34hNbNl8Ojv5KVmkJD4hBdD3th8Tfk9vYasLM+mXWOZhFkgZfxhLSnrwRr4elSSg==
   dependencies:
     is-extglob "^2.1.1"
 
 is-number@^7.0.0:
   version "7.0.0"
-  resolved "https://registry.yarnpkg.com/is-number/-/is-number-7.0.0.tgz#7535345b896734d5f80c4d06c50955527a14f12b"
+  resolved "https://registry.npmjs.org/is-number/-/is-number-7.0.0.tgz"
   integrity sha512-41Cifkg6e8TylSpdtTpeLVMqvSBEVzTttHvERD741+pnZ8ANv0004MRL43QKPDlK9cGvNp6NZWZUBlbGXYxxng==
 
 laravel-vite-plugin@^0.6.0:
   version "0.6.1"
-  resolved "https://registry.yarnpkg.com/laravel-vite-plugin/-/laravel-vite-plugin-0.6.1.tgz#d60b31584871a7206feebcf1dd6ab67ea494a670"
+  resolved "https://registry.npmjs.org/laravel-vite-plugin/-/laravel-vite-plugin-0.6.1.tgz"
   integrity sha512-L8zt+bttm6+C0mo3an5J8wRW03SsjbTEouGb3bH2jj/XclFVAX/xEUkG9efhdRHjbEH5RY6cmdJ7bmf7zqjwIQ==
   dependencies:
     vite-plugin-full-reload "^1.0.1"
 
 lilconfig@^2.0.5, lilconfig@^2.0.6:
   version "2.0.6"
-  resolved "https://registry.yarnpkg.com/lilconfig/-/lilconfig-2.0.6.tgz#32a384558bd58af3d4c6e077dd1ad1d397bc69d4"
+  resolved "https://registry.npmjs.org/lilconfig/-/lilconfig-2.0.6.tgz"
   integrity sha512-9JROoBW7pobfsx+Sq2JsASvCo6Pfo6WWoUW79HuB1BCoBXD4PLWJPqDF6fNj67pqBYTbAHkE57M1kS/+L1neOg==
 
 lodash.castarray@^4.4.0:
   version "4.4.0"
-  resolved "https://registry.yarnpkg.com/lodash.castarray/-/lodash.castarray-4.4.0.tgz#c02513515e309daddd4c24c60cfddcf5976d9115"
+  resolved "https://registry.npmjs.org/lodash.castarray/-/lodash.castarray-4.4.0.tgz"
   integrity sha512-aVx8ztPv7/2ULbArGJ2Y42bG1mEQ5mGjpdvrbJcJFU3TbYybe+QlLS4pst9zV52ymy2in1KpFPiZnAOATxD4+Q==
 
 lodash.isplainobject@^4.0.6:
   version "4.0.6"
-  resolved "https://registry.yarnpkg.com/lodash.isplainobject/-/lodash.isplainobject-4.0.6.tgz#7c526a52d89b45c45cc690b88163be0497f550cb"
+  resolved "https://registry.npmjs.org/lodash.isplainobject/-/lodash.isplainobject-4.0.6.tgz"
   integrity sha512-oSXzaWypCMHkPC3NvBEaPHf0KsA5mvPrOPgQWDsbg8n7orZ290M0BmC/jgRZ4vcJ6DTAhjrsSYgdsW/F+MFOBA==
 
 lodash.merge@^4.6.2:
   version "4.6.2"
-  resolved "https://registry.yarnpkg.com/lodash.merge/-/lodash.merge-4.6.2.tgz#558aa53b43b661e1925a0afdfa36a9a1085fe57a"
+  resolved "https://registry.npmjs.org/lodash.merge/-/lodash.merge-4.6.2.tgz"
   integrity sha512-0KpjqXRVvrYyCsX1swR/XTK0va6VQkQM6MNo7PqW77ByjAhoARA8EfrP1N4+KlKj8YS0ZUCtRT/YUuhyYDujIQ==
 
 lodash@^4.17.19:
   version "4.17.21"
-  resolved "https://registry.yarnpkg.com/lodash/-/lodash-4.17.21.tgz#679591c564c3bffaae8454cf0b3df370c3d6911c"
+  resolved "https://registry.npmjs.org/lodash/-/lodash-4.17.21.tgz"
   integrity sha512-v2kDEe57lecTulaDIuNTPy3Ry4gLGJ6Z1O3vE1krgXZNrsQ+LFTGHVxVjcXPs17LhbZVGedAJv8XZ1tvj5FvSg==
 
 merge2@^1.3.0:
   version "1.4.1"
-  resolved "https://registry.yarnpkg.com/merge2/-/merge2-1.4.1.tgz#4368892f885e907455a6fd7dc55c0c9d404990ae"
+  resolved "https://registry.npmjs.org/merge2/-/merge2-1.4.1.tgz"
   integrity sha512-8q7VEgMJW4J8tcfVPy8g09NcQwZdbwFEqhe/WZkoIzjn/3TGDwtOCYtXGxA3O8tPzpczCCDgv+P2P5y00ZJOOg==
 
 micromatch@^4.0.4, micromatch@^4.0.5:
   version "4.0.5"
-  resolved "https://registry.yarnpkg.com/micromatch/-/micromatch-4.0.5.tgz#bc8999a7cbbf77cdc89f132f6e467051b49090c6"
+  resolved "https://registry.npmjs.org/micromatch/-/micromatch-4.0.5.tgz"
   integrity sha512-DMy+ERcEW2q8Z2Po+WNXuw3c5YaUSFjAO5GsJqfEl7UjvtIuFKO6ZrKvcItdy98dwFI2N1tg3zNIdKaQT+aNdA==
   dependencies:
     braces "^3.0.2"
     picomatch "^2.3.1"
 
 mime-db@1.52.0:
   version "1.52.0"
-  resolved "https://registry.yarnpkg.com/mime-db/-/mime-db-1.52.0.tgz#bbabcdc02859f4987301c856e3387ce5ec43bf70"
+  resolved "https://registry.npmjs.org/mime-db/-/mime-db-1.52.0.tgz"
   integrity sha512-sPU4uV7dYlvtWJxwwxHD0PuihVNiE7TyAbQ5SWxDCB9mUYvOgroQOwYQQOKPJ8CIbE+1ETVlOoK1UC2nU3gYvg==
 
 mime-types@^2.1.12:
   version "2.1.35"
-  resolved "https://registry.yarnpkg.com/mime-types/-/mime-types-2.1.35.tgz#381a871b62a734450660ae3deee44813f70d959a"
+  resolved "https://registry.npmjs.org/mime-types/-/mime-types-2.1.35.tgz"
   integrity sha512-ZDY+bPm5zTTF+YpCrAU9nK0UgICYPT0QtT1NZWFv4s++TNkcgVaT0g6+4R2uI4MjQjzysHB1zxuWL50hzaeXiw==
   dependencies:
     mime-db "1.52.0"
 
 mini-svg-data-uri@^1.2.3, mini-svg-data-uri@^1.4.3:
   version "1.4.4"
-  resolved "https://registry.yarnpkg.com/mini-svg-data-uri/-/mini-svg-data-uri-1.4.4.tgz#8ab0aabcdf8c29ad5693ca595af19dd2ead09939"
+  resolved "https://registry.npmjs.org/mini-svg-data-uri/-/mini-svg-data-uri-1.4.4.tgz"
   integrity sha512-r9deDe9p5FJUPZAk3A59wGH7Ii9YrjjWw0jmw/liSbHl2CHiyXj6FcDXDu2K3TjVAXqiJdaw3xxwlZZr9E6nHg==
 
 minimist@^1.2.6:
   version "1.2.7"
-  resolved "https://registry.yarnpkg.com/minimist/-/minimist-1.2.7.tgz#daa1c4d91f507390437c6a8bc01078e7000c4d18"
+  resolved "https://registry.npmjs.org/minimist/-/minimist-1.2.7.tgz"
   integrity sha512-bzfL1YUZsP41gmu/qjrEk0Q6i2ix/cVeAhbCbqH9u3zYutS1cLg00qhrD0M2MVdCcx4Sc0UpP2eBWo9rotpq6g==
 
 nanoid@^3.3.4:
   version "3.3.4"
-  resolved "https://registry.yarnpkg.com/nanoid/-/nanoid-3.3.4.tgz#730b67e3cd09e2deacf03c027c81c9d9dbc5e8ab"
+  resolved "https://registry.npmjs.org/nanoid/-/nanoid-3.3.4.tgz"
   integrity sha512-MqBkQh/OHTS2egovRtLk45wEyNXwF+cokD+1YPf9u5VfJiRdAiRwB2froX5Co9Rh20xs4siNPm8naNotSD6RBw==
 
 node-releases@^2.0.6:
-  version "2.0.8"
-  resolved "https://registry.yarnpkg.com/node-releases/-/node-releases-2.0.8.tgz#0f349cdc8fcfa39a92ac0be9bc48b7706292b9ae"
-  integrity sha512-dFSmB8fFHEH/s81Xi+Y/15DQY6VHW81nXRj86EMSL3lmuTmK1e+aT4wrFCkTbm+gSwkw4KpX+rT/pMM2c1mF+A==
+  version "2.0.6"
+  resolved "https://registry.npmjs.org/node-releases/-/node-releases-2.0.6.tgz"
+  integrity sha512-PiVXnNuFm5+iYkLBNeq5211hvO38y63T0i2KKh2KnUs3RpzJ+JtODFjkD8yjLwnDkTYF1eKXheUwdssR+NRZdg==
 
 normalize-path@^3.0.0, normalize-path@~3.0.0:
   version "3.0.0"
-  resolved "https://registry.yarnpkg.com/normalize-path/-/normalize-path-3.0.0.tgz#0dcd69ff23a1c9b11fd0978316644a0388216a65"
+  resolved "https://registry.npmjs.org/normalize-path/-/normalize-path-3.0.0.tgz"
   integrity sha512-6eZs5Ls3WtCisHWp9S2GUy8dqkpGi4BVSz3GaqiE6ezub0512ESztXUwUB6C6IKbQkY2Pnb/mD4WYojCRwcwLA==
 
 normalize-range@^0.1.2:
   version "0.1.2"
-  resolved "https://registry.yarnpkg.com/normalize-range/-/normalize-range-0.1.2.tgz#2d10c06bdfd312ea9777695a4d28439456b75942"
+  resolved "https://registry.npmjs.org/normalize-range/-/normalize-range-0.1.2.tgz"
   integrity sha512-bdok/XvKII3nUpklnV6P2hxtMNrCboOjAcyBuQnWEhO665FwrSNRxU+AqpsyvO6LgGYPspN+lu5CLtw4jPRKNA==
 
 object-hash@^3.0.0:
   version "3.0.0"
-  resolved "https://registry.yarnpkg.com/object-hash/-/object-hash-3.0.0.tgz#73f97f753e7baffc0e2cc9d6e079079744ac82e9"
+  resolved "https://registry.npmjs.org/object-hash/-/object-hash-3.0.0.tgz"
   integrity sha512-RSn9F68PjH9HqtltsSnqYC1XXoWe9Bju5+213R98cNGttag9q9yAOTzdbsqvIa7aNm5WffBZFpWYr2aWrklWAw==
 
 path-parse@^1.0.7:
   version "1.0.7"
-  resolved "https://registry.yarnpkg.com/path-parse/-/path-parse-1.0.7.tgz#fbc114b60ca42b30d9daf5858e4bd68bbedb6735"
+  resolved "https://registry.npmjs.org/path-parse/-/path-parse-1.0.7.tgz"
   integrity sha512-LDJzPVEEEPR+y48z93A0Ed0yXb8pAByGWo/k5YYdYgpY2/2EsOsksJrq7lOHxryrVOn1ejG6oAp8ahvOIQD8sw==
 
 picocolors@^1.0.0:
   version "1.0.0"
-  resolved "https://registry.yarnpkg.com/picocolors/-/picocolors-1.0.0.tgz#cb5bdc74ff3f51892236eaf79d68bc44564ab81c"
+  resolved "https://registry.npmjs.org/picocolors/-/picocolors-1.0.0.tgz"
   integrity sha512-1fygroTLlHu66zi26VoTDv8yRgm0Fccecssto+MhsZ0D/DGW2sm8E8AjW7NU5VVTRt5GxbeZ5qBuJr+HyLYkjQ==
 
 picomatch@^2.0.4, picomatch@^2.2.1, picomatch@^2.3.1:
   version "2.3.1"
-  resolved "https://registry.yarnpkg.com/picomatch/-/picomatch-2.3.1.tgz#3ba3833733646d9d3e4995946c1365a67fb07a42"
+  resolved "https://registry.npmjs.org/picomatch/-/picomatch-2.3.1.tgz"
   integrity sha512-JU3teHTNjmE2VCGFzuY8EXzCDVwEqB2a8fsIvwaStHhAWJEeVd1o1QD80CU6+ZdEXXSLbSsuLwJjkCBWqRQUVA==
 
 pify@^2.3.0:
   version "2.3.0"
-  resolved "https://registry.yarnpkg.com/pify/-/pify-2.3.0.tgz#ed141a6ac043a849ea588498e7dca8b15330e90c"
+  resolved "https://registry.npmjs.org/pify/-/pify-2.3.0.tgz"
   integrity sha512-udgsAY+fTnvv7kI7aaxbqwWNb0AHiB0qBO89PZKPkoTmGOgdbrHDKD+0B2X4uTfJ/FT1R09r9gTsjUjNJotuog==
 
 postcss-import@^14.1.0:
   version "14.1.0"
-  resolved "https://registry.yarnpkg.com/postcss-import/-/postcss-import-14.1.0.tgz#a7333ffe32f0b8795303ee9e40215dac922781f0"
+  resolved "https://registry.npmjs.org/postcss-import/-/postcss-import-14.1.0.tgz"
   integrity sha512-flwI+Vgm4SElObFVPpTIT7SU7R3qk2L7PyduMcokiaVKuWv9d/U+Gm/QAd8NDLuykTWTkcrjOeD2Pp1rMeBTGw==
   dependencies:
     postcss-value-parser "^4.0.0"
@@ -586,88 +483,80 @@ postcss-import@^14.1.0:
 
 postcss-js@^4.0.0:
   version "4.0.0"
-  resolved "https://registry.yarnpkg.com/postcss-js/-/postcss-js-4.0.0.tgz#31db79889531b80dc7bc9b0ad283e418dce0ac00"
+  resolved "https://registry.npmjs.org/postcss-js/-/postcss-js-4.0.0.tgz"
   integrity sha512-77QESFBwgX4irogGVPgQ5s07vLvFqWr228qZY+w6lW599cRlK/HmnlivnnVUxkjHnCu4J16PDMHcH+e+2HbvTQ==
   dependencies:
     camelcase-css "^2.0.1"
 
 postcss-load-config@^3.1.4:
   version "3.1.4"
-  resolved "https://registry.yarnpkg.com/postcss-load-config/-/postcss-load-config-3.1.4.tgz#1ab2571faf84bb078877e1d07905eabe9ebda855"
+  resolved "https://registry.npmjs.org/postcss-load-config/-/postcss-load-config-3.1.4.tgz"
   integrity sha512-6DiM4E7v4coTE4uzA8U//WhtPwyhiim3eyjEMFCnUpzbrkK9wJHgKDT2mR+HbtSrd/NubVaYTOpSpjUl8NQeRg==
   dependencies:
     lilconfig "^2.0.5"
     yaml "^1.10.2"
 
 postcss-nested@6.0.0:
   version "6.0.0"
-  resolved "https://registry.yarnpkg.com/postcss-nested/-/postcss-nested-6.0.0.tgz#1572f1984736578f360cffc7eb7dca69e30d1735"
+  resolved "https://registry.npmjs.org/postcss-nested/-/postcss-nested-6.0.0.tgz"
   integrity sha512-0DkamqrPcmkBDsLn+vQDIrtkSbNkv5AD/M322ySo9kqFkCIYklym2xEmWkwo+Y3/qZo34tzEPNUw4y7yMCdv5w==
   dependencies:
     postcss-selector-parser "^6.0.10"
 
-postcss-selector-parser@6.0.10:
+postcss-selector-parser@^6.0.10, postcss-selector-parser@6.0.10:
   version "6.0.10"
-  resolved "https://registry.yarnpkg.com/postcss-selector-parser/-/postcss-selector-parser-6.0.10.tgz#79b61e2c0d1bfc2602d549e11d0876256f8df88d"
+  resolved "https://registry.npmjs.org/postcss-selector-parser/-/postcss-selector-parser-6.0.10.tgz"
   integrity sha512-IQ7TZdoaqbT+LCpShg46jnZVlhWD2w6iQYAcYXfHARZ7X1t/UGhhceQDs5X0cGqKvYlHNOuv7Oa1xmb0oQuA3w==
   dependencies:
     cssesc "^3.0.0"
     util-deprecate "^1.0.2"
 
-postcss-selector-parser@^6.0.10:
-  version "6.0.11"
-  resolved "https://registry.yarnpkg.com/postcss-selector-parser/-/postcss-selector-parser-6.0.11.tgz#2e41dc39b7ad74046e1615185185cd0b17d0c8dc"
-  integrity sha512-zbARubNdogI9j7WY4nQJBiNqQf3sLS3wCP4WfOidu+p28LofJqDH1tcXypGrcmMHhDk2t9wGhCsYe/+szLTy1g==
-  dependencies:
-    cssesc "^3.0.0"
-    util-deprecate "^1.0.2"
-
 postcss-value-parser@^4.0.0, postcss-value-parser@^4.2.0:
   version "4.2.0"
-  resolved "https://registry.yarnpkg.com/postcss-value-parser/-/postcss-value-parser-4.2.0.tgz#723c09920836ba6d3e5af019f92bc0971c02e514"
+  resolved "https://registry.npmjs.org/postcss-value-parser/-/postcss-value-parser-4.2.0.tgz"
   integrity sha512-1NNCs6uurfkVbeXG4S8JFT9t19m45ICnif8zWLd5oPSZ50QnwMfK+H3jv408d4jw/7Bttv5axS5IiHoLaVNHeQ==
 
-postcss@^8.1.14, postcss@^8.4.18:
-  version "8.4.20"
-  resolved "https://registry.yarnpkg.com/postcss/-/postcss-8.4.20.tgz#64c52f509644cecad8567e949f4081d98349dc56"
-  integrity sha512-6Q04AXR1212bXr5fh03u8aAwbLxAQNGQ/Q1LNa0VfOI06ZAlhPHtQvE4OIdpj4kLThXilalPnmDSOD65DcHt+g==
+postcss@^8.0.0, postcss@^8.1.0, postcss@^8.1.14, postcss@^8.2.14, postcss@^8.3.3, postcss@^8.4.17, postcss@^8.4.18, postcss@>=8.0.9:
+  version "8.4.18"
+  resolved "https://registry.npmjs.org/postcss/-/postcss-8.4.18.tgz"
+  integrity sha512-Wi8mWhncLJm11GATDaQKobXSNEYGUHeQLiQqDFG1qQ5UTDPTEvKw0Xt5NsTpktGTwLps3ByrWsBrG0rB8YQ9oA==
   dependencies:
     nanoid "^3.3.4"
     picocolors "^1.0.0"
     source-map-js "^1.0.2"
 
 proxy-from-env@^1.1.0:
   version "1.1.0"
-  resolved "https://registry.yarnpkg.com/proxy-from-env/-/proxy-from-env-1.1.0.tgz#e102f16ca355424865755d2c9e8ea4f24d58c3e2"
+  resolved "https://registry.npmjs.org/proxy-from-env/-/proxy-from-env-1.1.0.tgz"
   integrity sha512-D+zkORCbA9f1tdWRK0RaCR3GPv50cMxcrz4X8k5LTSUD1Dkw47mKJEZQNunItRTkWwgtaUSo1RVFRIG9ZXiFYg==
 
 queue-microtask@^1.2.2:
   version "1.2.3"
-  resolved "https://registry.yarnpkg.com/queue-microtask/-/queue-microtask-1.2.3.tgz#4929228bbc724dfac43e0efb058caf7b6cfb6243"
+  resolved "https://registry.npmjs.org/queue-microtask/-/queue-microtask-1.2.3.tgz"
   integrity sha512-NuaNSa6flKT5JaSYQzJok04JzTL1CA6aGhv5rfLW3PgqA+M2ChpZQnAC8h8i4ZFkBS8X5RqkDBHA7r4hej3K9A==
 
 quick-lru@^5.1.1:
   version "5.1.1"
-  resolved "https://registry.yarnpkg.com/quick-lru/-/quick-lru-5.1.1.tgz#366493e6b3e42a3a6885e2e99d18f80fb7a8c932"
+  resolved "https://registry.npmjs.org/quick-lru/-/quick-lru-5.1.1.tgz"
   integrity sha512-WuyALRjWPDGtt/wzJiadO5AXY+8hZ80hVpe6MyivgraREW751X3SbhRvG3eLKOYN+8VEvqLcf3wdnt44Z4S4SA==
 
 read-cache@^1.0.0:
   version "1.0.0"
-  resolved "https://registry.yarnpkg.com/read-cache/-/read-cache-1.0.0.tgz#e664ef31161166c9751cdbe8dbcf86b5fb58f774"
+  resolved "https://registry.npmjs.org/read-cache/-/read-cache-1.0.0.tgz"
   integrity sha512-Owdv/Ft7IjOgm/i0xvNDZ1LrRANRfew4b2prF3OWMQLxLfu3bS8FVhCsrSCMK4lR56Y9ya+AThoTpDCTxCmpRA==
   dependencies:
     pify "^2.3.0"
 
 readdirp@~3.6.0:
   version "3.6.0"
-  resolved "https://registry.yarnpkg.com/readdirp/-/readdirp-3.6.0.tgz#74a370bd857116e245b29cc97340cd431a02a6c7"
+  resolved "https://registry.npmjs.org/readdirp/-/readdirp-3.6.0.tgz"
   integrity sha512-hOS089on8RduqdbhvQ5Z37A0ESjsqz6qnRcffsMU3495FuTdqSm+7bhJ29JvIOsBDEEnan5DPu9t3To9VRlMzA==
   dependencies:
     picomatch "^2.2.1"
 
 resolve@^1.1.7, resolve@^1.22.1:
   version "1.22.1"
-  resolved "https://registry.yarnpkg.com/resolve/-/resolve-1.22.1.tgz#27cb2ebb53f91abb49470a928bba7558066ac177"
+  resolved "https://registry.npmjs.org/resolve/-/resolve-1.22.1.tgz"
   integrity sha512-nBpuuYuY5jFsli/JIs1oldw6fOQCBioohqWZg/2hiaOybXOft4lonv85uDOKXdf8rhyK159cxU5cDcK/NKk8zw==
   dependencies:
     is-core-module "^2.9.0"
@@ -676,46 +565,46 @@ resolve@^1.1.7, resolve@^1.22.1:
 
 reusify@^1.0.4:
   version "1.0.4"
-  resolved "https://registry.yarnpkg.com/reusify/-/reusify-1.0.4.tgz#90da382b1e126efc02146e90845a88db12925d76"
+  resolved "https://registry.npmjs.org/reusify/-/reusify-1.0.4.tgz"
   integrity sha512-U9nH88a3fc/ekCF1l0/UP1IosiuIjyTh7hBvXVMHYgVcfGvt897Xguj2UOLDeI5BG2m7/uwyaLVT6fbtCwTyzw==
 
 rollup@^2.79.1:
   version "2.79.1"
-  resolved "https://registry.yarnpkg.com/rollup/-/rollup-2.79.1.tgz#bedee8faef7c9f93a2647ac0108748f497f081c7"
+  resolved "https://registry.npmjs.org/rollup/-/rollup-2.79.1.tgz"
   integrity sha512-uKxbd0IhMZOhjAiD5oAFp7BqvkA4Dv47qpOCtaNvng4HBwdbWtdOh8f5nZNuk2rp51PMGk3bzfWu5oayNEuYnw==
   optionalDependencies:
     fsevents "~2.3.2"
 
 run-parallel@^1.1.9:
   version "1.2.0"
-  resolved "https://registry.yarnpkg.com/run-parallel/-/run-parallel-1.2.0.tgz#66d1368da7bdf921eb9d95bd1a9229e7f21a43ee"
+  resolved "https://registry.npmjs.org/run-parallel/-/run-parallel-1.2.0.tgz"
   integrity sha512-5l4VyZR86LZ/lDxZTR6jqL8AFE2S0IFLMP26AbjsLVADxHdhB/c0GUsH+y39UfCi3dzz8OlQuPmnaJOMoDHQBA==
   dependencies:
     queue-microtask "^1.2.2"
 
-sass@^1.55.0:
-  version "1.57.1"
-  resolved "https://registry.yarnpkg.com/sass/-/sass-1.57.1.tgz#dfafd46eb3ab94817145e8825208ecf7281119b5"
-  integrity sha512-O2+LwLS79op7GI0xZ8fqzF7X2m/m8WFfI02dHOdsK5R2ECeS5F62zrwg/relM1rjSLy7Vd/DiMNIvPrQGsA0jw==
+sass@*, sass@^1.55.0:
+  version "1.55.0"
+  resolved "https://registry.npmjs.org/sass/-/sass-1.55.0.tgz"
+  integrity sha512-Pk+PMy7OGLs9WaxZGJMn7S96dvlyVBwwtToX895WmCpAOr5YiJYEUJfiJidMuKb613z2xNWcXCHEuOvjZbqC6A==
   dependencies:
     chokidar ">=3.0.0 <4.0.0"
     immutable "^4.0.0"
     source-map-js ">=0.6.2 <2.0.0"
 
-"source-map-js@>=0.6.2 <2.0.0", source-map-js@^1.0.2:
+source-map-js@^1.0.2, "source-map-js@>=0.6.2 <2.0.0":
   version "1.0.2"
-  resolved "https://registry.yarnpkg.com/source-map-js/-/source-map-js-1.0.2.tgz#adbc361d9c62df380125e7f161f71c826f1e490c"
+  resolved "https://registry.npmjs.org/source-map-js/-/source-map-js-1.0.2.tgz"
   integrity sha512-R0XvVJ9WusLiqTCEiGCmICCMplcCkIwwR11mOSD9CR5u+IXYdiseeEuXCVAjS54zqwkLcPNnmU4OeJ6tUrWhDw==
 
 supports-preserve-symlinks-flag@^1.0.0:
   version "1.0.0"
-  resolved "https://registry.yarnpkg.com/supports-preserve-symlinks-flag/-/supports-preserve-symlinks-flag-1.0.0.tgz#6eda4bd344a3c94aea376d4cc31bc77311039e09"
+  resolved "https://registry.npmjs.org/supports-preserve-symlinks-flag/-/supports-preserve-symlinks-flag-1.0.0.tgz"
   integrity sha512-ot0WnXS9fgdkgIcePe6RHNk1WA8+muPa6cSjeR3V8K27q9BB1rTE3R1p7Hv0z1ZyAc8s6Vvv8DIyWf681MAt0w==
 
-tailwindcss@^3.2.1:
-  version "3.2.4"
-  resolved "https://registry.yarnpkg.com/tailwindcss/-/tailwindcss-3.2.4.tgz#afe3477e7a19f3ceafb48e4b083e292ce0dc0250"
-  integrity sha512-AhwtHCKMtR71JgeYDaswmZXhPcW9iuI9Sp2LvZPo9upDZ7231ZJ7eA9RaURbhpXGVlrjX4cFNlB4ieTetEb7hQ==
+tailwindcss@^3.2.1, "tailwindcss@>=3.0.0 || >= 3.0.0-alpha.1", "tailwindcss@>=3.0.0 || insiders":
+  version "3.2.1"
+  resolved "https://registry.npmjs.org/tailwindcss/-/tailwindcss-3.2.1.tgz"
+  integrity sha512-Uw+GVSxp5CM48krnjHObqoOwlCt5Qo6nw1jlCRwfGy68dSYb/LwS9ZFidYGRiM+w6rMawkZiu1mEMAsHYAfoLg==
   dependencies:
     arg "^5.0.2"
     chokidar "^3.5.3"
@@ -731,7 +620,7 @@ tailwindcss@^3.2.1:
     normalize-path "^3.0.0"
     object-hash "^3.0.0"
     picocolors "^1.0.0"
-    postcss "^8.4.18"
+    postcss "^8.4.17"
     postcss-import "^14.1.0"
     postcss-js "^4.0.0"
     postcss-load-config "^3.1.4"
@@ -743,43 +632,43 @@ tailwindcss@^3.2.1:
 
 tippy.js@^6.3.7:
   version "6.3.7"
-  resolved "https://registry.yarnpkg.com/tippy.js/-/tippy.js-6.3.7.tgz#8ccfb651d642010ed9a32ff29b0e9e19c5b8c61c"
+  resolved "https://registry.npmjs.org/tippy.js/-/tippy.js-6.3.7.tgz"
   integrity sha512-E1d3oP2emgJ9dRQZdf3Kkn0qJgI6ZLpyS5z6ZkY1DF3kaQaBsGZsndEpHwx+eC+tYM41HaSNvNtLx8tU57FzTQ==
   dependencies:
     "@popperjs/core" "^2.9.0"
 
 to-regex-range@^5.0.1:
   version "5.0.1"
-  resolved "https://registry.yarnpkg.com/to-regex-range/-/to-regex-range-5.0.1.tgz#1648c44aae7c8d988a326018ed72f5b4dd0392e4"
+  resolved "https://registry.npmjs.org/to-regex-range/-/to-regex-range-5.0.1.tgz"
   integrity sha512-65P7iz6X5yEr1cwcgvQxbbIw7Uk3gOy5dIdtZ4rDveLqhrdJP+Li/Hx6tyK0NEb+2GCyneCMJiGqrADCSNk8sQ==
   dependencies:
     is-number "^7.0.0"
 
 update-browserslist-db@^1.0.9:
   version "1.0.10"
-  resolved "https://registry.yarnpkg.com/update-browserslist-db/-/update-browserslist-db-1.0.10.tgz#0f54b876545726f17d00cd9a2561e6dade943ff3"
+  resolved "https://registry.npmjs.org/update-browserslist-db/-/update-browserslist-db-1.0.10.tgz"
   integrity sha512-OztqDenkfFkbSG+tRxBeAnCVPckDBcvibKd35yDONx6OU8N7sqgwc7rCbkJ/WcYtVRZ4ba68d6byhC21GFh7sQ==
   dependencies:
     escalade "^3.1.1"
     picocolors "^1.0.0"
 
 util-deprecate@^1.0.2:
   version "1.0.2"
-  resolved "https://registry.yarnpkg.com/util-deprecate/-/util-deprecate-1.0.2.tgz#450d4dc9fa70de732762fbd2d4a28981419a0ccf"
+  resolved "https://registry.npmjs.org/util-deprecate/-/util-deprecate-1.0.2.tgz"
   integrity sha512-EPD5q1uXyFxJpCrLnCc1nHnq3gOa6DZBocAIiI2TaSCA7VCJ1UJDMagCzIkXNsUYfD1daK//LTEQ8xiIbrHtcw==
 
 vite-plugin-full-reload@^1.0.1:
-  version "1.0.5"
-  resolved "https://registry.yarnpkg.com/vite-plugin-full-reload/-/vite-plugin-full-reload-1.0.5.tgz#6cddfa94e51909843bc7156ab728dbac972b8560"
-  integrity sha512-kVZFDFWr0DxiHn6MuDVTQf7gnWIdETGlZh0hvTiMXzRN80vgF4PKbONSq8U1d0WtHsKaFODTQgJeakLacoPZEQ==
+  version "1.0.4"
+  resolved "https://registry.npmjs.org/vite-plugin-full-reload/-/vite-plugin-full-reload-1.0.4.tgz"
+  integrity sha512-9WejQII6zJ++m/YE173Zvl2jq4cqa404KNrVT+JDzDnqaGRq5UvOvA48fnsSWPIMXFV7S0dq5+sZqcSB+tKBgA==
   dependencies:
     picocolors "^1.0.0"
     picomatch "^2.3.1"
 
-vite@^3.0.0:
-  version "3.2.5"
-  resolved "https://registry.yarnpkg.com/vite/-/vite-3.2.5.tgz#dee5678172a8a0ab3e547ad4148c3d547f90e86a"
-  integrity sha512-4mVEpXpSOgrssFZAOmGIr85wPHKvaDAcXqxVxVRZhljkJOMZi1ibLibzjLHzJvcok8BMguLc7g1W6W/GqZbLdQ==
+"vite@^2 || ^3", vite@^3.0.0:
+  version "3.2.2"
+  resolved "https://registry.npmjs.org/vite/-/vite-3.2.2.tgz"
+  integrity sha512-pLrhatFFOWO9kS19bQ658CnRYzv0WLbsPih6R+iFeEEhDOuYgYCX2rztUViMz/uy/V8cLCJvLFeiOK7RJEzHcw==
   dependencies:
     esbuild "^0.15.9"
     postcss "^8.4.18"
@@ -790,10 +679,10 @@ vite@^3.0.0:
 
 xtend@^4.0.2:
   version "4.0.2"
-  resolved "https://registry.yarnpkg.com/xtend/-/xtend-4.0.2.tgz#bb72779f5fa465186b1f438f674fa347fdb5db54"
+  resolved "https://registry.npmjs.org/xtend/-/xtend-4.0.2.tgz"
   integrity sha512-LKYU1iAXJXUgAXn9URjiu+MWhyUXHsvfp7mcuYm9dSUKK0/CjtrUwFAxD82/mCWbtLsGjFIad0wIsod4zrTAEQ==
 
 yaml@^1.10.2:
   version "1.10.2"
-  resolved "https://registry.yarnpkg.com/yaml/-/yaml-1.10.2.tgz#2301c5ffbf12b467de8da2333a459e29e7920e4b"
+  resolved "https://registry.npmjs.org/yaml/-/yaml-1.10.2.tgz"
   integrity sha512-r3vXyErRCYJ7wg28yvBY5VSoAF8ZvlcW9/BwUzEtUsjvX/DKs24dIkuwjtuprwJJHsbyUbLApepYTR1BN4uHrg==
---FILE---
@@ -0,0 +1,19 @@
+<?php
+
+namespace App\Models;
+
+use Illuminate\Database\Eloquent\Factories\HasFactory;
+use Illuminate\Database\Eloquent\Model;
+use Illuminate\Database\Eloquent\SoftDeletes;
+
+class Seed extends Model
+{
+    use HasFactory, SoftDeletes;
+
+    protected $fillable = [
+        'seed',
+        'order',
+        'run',
+        'batch'
+    ];
+}
---FILE---
@@ -0,0 +1,36 @@
+<?php
+
+use Illuminate\Database\Migrations\Migration;
+use Illuminate\Database\Schema\Blueprint;
+use Illuminate\Support\Facades\Schema;
+
+class CreateSeedsTable extends Migration
+{
+    /**
+     * Run the migrations.
+     *
+     * @return void
+     */
+    public function up()
+    {
+        Schema::create('seeds', function (Blueprint $table) {
+            $table->increments('id');
+            $table->string('seed')->nullable();
+            $table->integer('order')->nullable();
+            $table->boolean('run')->nullable();
+            $table->integer('batch')->nullable();
+            $table->timestamps();
+            $table->softDeletes();
+        });
+    }
+
+    /**
+     * Reverse the migrations.
+     *
+     * @return void
+     */
+    public function down()
+    {
+        Schema::dropIfExists('seeds');
+    }
+}
---FILE---
@@ -1,8 +1,10 @@
 <?php
 
 namespace Database\Seeders;
-
+use Illuminate\Support\Facades\File;
+use Illuminate\Support\Facades\DB;
 use Illuminate\Database\Seeder;
+use App\Models\Seed;
 
 class DatabaseSeeder extends Seeder
 {
@@ -13,11 +15,66 @@ class DatabaseSeeder extends Seeder
      */
     public function run()
     {
-        $this->call(DefaultUserSeeder::class);
-        $this->call(PermissionsSeeder::class);
-        $this->call(TicketTypeSeeder::class);
-        $this->call(TicketPrioritySeeder::class);
-        $this->call(TicketStatusSeeder::class);
-        $this->call(ActivitySeeder::class);
+        // Verifica e cadastra os arquivos Seeders
+        $path = base_path('database/seeders');
+        $files = File::AllFiles($path);
+        foreach ($files as $file) {
+            $file_name = str_replace('.php', '', $file->getFilename());
+            if ($file_name === 'DatabaseSeeder') {
+                continue;
+            }
+            $seeds = Seed::all()->pluck('seed')->toArray();
+            if (in_array($file_name, $seeds)) {
+                continue;
+            }
+            $class = "Database\\Seeders\\" . $file_name;
+            $seeder = new $class;
+            $order = $seeder->executionOrder();
+
+            $seed = new Seed;
+            $seed->seed = $file_name;
+            $seed->order = $order;
+            $seed->run = 0;
+            $seed->save();
+        }
+
+        // Pesquisa os seeds não executados
+        $seeds = Seed::where('run', 0)->get();
+        
+        // Inicia o registro de transações no banco de dados
+        DB::beginTransaction();
+
+        try {
+
+            if (count($seeds) > 0) {
+                // Ordena os seeds
+                $seeds = $seeds->sortBy('order');
+    
+                // Determino qual será o número do batch
+                $batch = Seed::max('batch');
+                $batch++;
+    
+                // Executa os seeds
+                foreach ($seeds as $seed) {
+                    $name = "Database\\Seeders\\" . $seed->seed;
+                    $this->call($name);
+                    $seed->run = 1;
+                    $seed->batch = $batch;
+                    $seed->save();
+                }
+            }
+
+            // Se não houver erros, confirma as alterações no banco de dados
+            DB::commit();
+
+        } catch (\Throwable $e) {
+
+            //Se houver erro, reverte as alterações no banco de dados
+            DB::rollBack();
+
+            //Retorna o erro
+            throw $e;
+        }
+        
     }
 }
---FILE---
@@ -183,8 +183,13 @@ public static function form(Form $form): Form
                             ->columnSpan(2)
                             ->columns(12)
                             ->schema([
-                                Forms\Components\TextInput::make('estimation')
+                                Forms\Components\TimePicker::make('estimation')
                                     ->label(__('Estimation time'))
+                                    ->withoutSeconds()
+                                    ->minutesStep(10)
+                                    ->columnSpan(2),
+                                Forms\Components\TextInput::make('credits')
+                                    ->label(__('Credits'))
                                     ->numeric()
                                     ->columnSpan(2),
                             ]),
---FILE---
@@ -97,9 +97,10 @@ protected function getActions(): array
                     [$this->record->owner_id, $this->record->responsible_id]
                 ))
                 ->form([
-                    TextInput::make('time')
+                    TimePicker::make('time')
                         ->label(__('Time to log'))
-                        ->numeric()
+                        ->withoutSeconds()
+                        ->minutesStep(10)
                         ->required(),
                     Select::make('activity_id')
                         ->label(__('Activity'))
---FILE---
@@ -56,9 +56,10 @@ public static function form(Form $form): Form
                             ->options(function ($get, $set) {
                                 return Activity::all()->pluck('name', 'id')->toArray();
                             }),
-                        TextInput::make('value')
+                        TimePicker::make('value')
                             ->label(__('Time to log'))
-                            ->numeric()
+                            ->withoutSeconds()
+                            ->minutesStep(10)
                             ->required(),
 
                         Textarea::make('comment')
---FILE---
@@ -163,10 +163,15 @@ protected function getFormSchema(): array
                 ->columnSpan(2)
                 ->columns(12)
                 ->schema([
-                    Forms\Components\TextInput::make('estimation')
+                    Forms\Components\TimePicker::make('estimation')
                         ->label(__('Estimation time'))
+                        ->withoutSeconds()
+                        ->minutesStep(10)
+                        ->columnSpan(2),
+                    Forms\Components\TextInput::make('credits')
+                        ->label(__('Credits'))
                         ->numeric()
-                        ->columnSpan(4),
+                        ->columnSpan(2),
                 ]),
         ];
     }
---FILE---
@@ -4,6 +4,7 @@
 
 use App\Notifications\TicketCreated;
 use App\Notifications\TicketStatusUpdated;
+use Carbon\Carbon;
 use Carbon\CarbonInterval;
 use Illuminate\Database\Eloquent\Casts\Attribute;
 use Illuminate\Database\Eloquent\Factories\HasFactory;
@@ -161,7 +162,8 @@ public function totalLoggedHours(): Attribute
     {
         return new Attribute(
             get: function () {
-                $seconds = $this->hours->sum('value') * 3600;
+                $seconds = $this->totalLoggedSeconds ?? 0;
+
                 return CarbonInterval::seconds($seconds)->cascade()->forHumans();
             }
         );
@@ -171,7 +173,9 @@ public function totalLoggedSeconds(): Attribute
     {
         return new Attribute(
             get: function () {
-                return $this->hours->sum('value') * 3600;
+                return $this->hours()
+                    ->selectRaw('COALESCE(SUM(TIME_TO_SEC(value)), 0) as total')
+                    ->value('total');
             }
         );
     }
@@ -180,7 +184,9 @@ public function totalLoggedInHours(): Attribute
     {
         return new Attribute(
             get: function () {
-                return $this->hours->sum('value');
+                $seconds = $this->totalLoggedSeconds ?? 0;
+
+                return $seconds / 3600;
             }
         );
     }
@@ -201,7 +207,13 @@ public function estimationInSeconds(): Attribute
                 if (!$this->estimation) {
                     return null;
                 }
-                return $this->estimation * 3600;
+
+                // TIME (HH:MM:SS)
+                if (preg_match('/^\d{1,2}:\d{2}(:\d{2})?$/', $this->estimation)) {
+                    return Carbon::createFromFormat('H:i:s', $this->estimation)->secondsSinceMidnight();
+                }
+
+                return null; // Format unexpected
             }
         );
     }
---FILE---
@@ -35,8 +35,17 @@ public function forHumans(): Attribute
     {
         return new Attribute(
             get: function () {
-                $seconds = $this->value * 3600;
-                return CarbonInterval::seconds($seconds)->cascade()->forHumans();
+                if (!$this->value) {
+                    return null;
+                }
+
+                // TIME (HH:MM:SS)
+                if (preg_match('/^\d{1,2}:\d{2}(:\d{2})?$/', $this->value)) {
+                    $seconds = Carbon::createFromFormat('H:i:s', $this->value)->secondsSinceMidnight();
+                    return CarbonInterval::seconds($seconds)->cascade()->forHumans();
+                }
+
+                return null; // Format unexpected
             }
         );
     }
---FILE---
@@ -0,0 +1,33 @@
+<?php
+
+use Illuminate\Database\Migrations\Migration;
+use Illuminate\Database\Schema\Blueprint;
+use Illuminate\Support\Facades\Schema;
+
+return new class extends Migration {
+    /**
+     * Run the migrations.
+     *
+     * @return void
+     */
+    public function up()
+    {
+        Schema::table('tickets', function (Blueprint $table) {
+            $table->time('estimation')->nullable()->change();
+            $table->integer('credits')->nullable()->after('estimation');
+        });
+    }
+
+    /**
+     * Reverse the migrations.
+     *
+     * @return void
+     */
+    public function down()
+    {
+        Schema::table('tickets', function (Blueprint $table) {
+            $table->float('estimation')->nullable()->change();
+            $table->dropColumn('credits');
+        });
+    }
+};
---FILE---
@@ -0,0 +1,31 @@
+<?php
+
+use Illuminate\Database\Migrations\Migration;
+use Illuminate\Database\Schema\Blueprint;
+use Illuminate\Support\Facades\Schema;
+
+return new class extends Migration {
+    /**
+     * Run the migrations.
+     *
+     * @return void
+     */
+    public function up()
+    {
+        Schema::table('ticket_hours', function (Blueprint $table) {
+            $table->time('value')->nullable()->change();
+        });
+    }
+
+    /**
+     * Reverse the migrations.
+     *
+     * @return void
+     */
+    public function down()
+    {
+        Schema::table('ticket_hours', function (Blueprint $table) {
+            $table->float('value')->nullable()->change();
+        });
+    }
+};
---FILE---
@@ -75,7 +75,7 @@ public static function form(Form $form): Form
 
                                                 Forms\Components\TextInput::make('ticket_prefix')
                                                     ->label(__('Ticket prefix'))
-                                                    ->maxLength(3)
+                                                    ->maxLength(10)
                                                     ->columnSpan(2)
                                                     ->unique(Project::class, column: 'ticket_prefix', ignoreRecord: true)
                                                     ->disabled(
@@ -107,11 +107,11 @@ public static function form(Form $form): Form
                                     ->label(__('Project type'))
                                     ->searchable()
                                     ->options([
-                                        'kanban' => __('Kanban'),
-                                        'scrum' => __('Scrum')
+                                        'scrum' => __('Scrum'),
+                                        'kanban' => __('Kanban')
                                     ])
                                     ->reactive()
-                                    ->default(fn() => 'kanban')
+                                    ->default(fn() => 'scrum')
                                     ->helperText(function ($state) {
                                         if ($state === 'kanban') {
                                             return __('Display and move your project forward with issues on a powerful board.');
---FILE---
@@ -77,10 +77,10 @@ public function boot()
 
         // Redirect all emails to a specific address in non-production environments.
         if (config('app.env') !== 'production') {
-            Mail::alwaysTo([
+            Mail::alwaysTo(
                 env('MAIL_OVERRIDE_TO'),
-                env('MAIL_OVERRIDE_NAME', 'Testing'),
-            ]);
+                env('MAIL_OVERRIDE_NAME', 'Test Helper')
+            );
         }
     }
 
---FILE---
@@ -5,6 +5,7 @@
 use App\Filament\Widgets\FavoriteProjects;
 use App\Filament\Widgets\LatestActivities;
 use App\Filament\Widgets\LatestComments;
+use App\Filament\Widgets\LatestNotes;
 use App\Filament\Widgets\LatestProjects;
 use App\Filament\Widgets\LatestTickets;
 use App\Filament\Widgets\TicketsByPriority;
@@ -28,6 +29,7 @@ protected function getWidgets(): array
             FavoriteProjects::class,
             LatestActivities::class,
             LatestComments::class,
+            LatestNotes::class,
             LatestProjects::class,
             LatestTickets::class,
             TicketsByPriority::class,
---FILE---
@@ -19,7 +19,11 @@ class ActivitiesReport extends BarChartWidget
         'lg' => 3
     ];
 
-    public ?string $filter = '2023';
+    public ?string $filter;
+
+    protected $listeners = ['yearUpdated' => 'onYearUpdated'];
+
+    private ?string $currentYear = null;
 
     protected function getHeading(): string
     {
@@ -28,10 +32,50 @@ protected function getHeading(): string
 
     protected function getFilters(): ?array
     {
-        return [
-            2022 => 2022,
-            2023 => 2023
-        ];
+        $year = $this->currentYear ?? Carbon::now()->year;
+
+        $dates = TicketHour::selectRaw('MONTH(created_at) as m')
+            ->whereYear('created_at', $year)
+            ->distinct()
+            ->orderBy('m')
+            ->get()
+            ->mapWithKeys(function ($row) use ($year) {
+                $carbon = Carbon::create($year, $row->m);
+                $value  = $carbon->format('Y-m');
+                $label  = $carbon->translatedFormat('F/Y');
+                return [$value => $label];
+            })
+            ->toArray();
+
+        if ($dates === []) {
+            $carbon = Carbon::create($year, 1);
+            $dates  = [$carbon->format('Y-m') => $carbon->translatedFormat('F/Y')];
+        }
+
+        return $dates;
+    }
+
+    protected static ?array $options = [
+        'plugins' => [
+            'legend' => [
+                'display' => true,
+            ],
+        ],
+        'scales' => [
+            'y' => [
+                'beginAtZero' => true,
+                'title' => [
+                    'display' => true,
+                    'text' => 'Minutes',
+                ],
+            ],
+        ],
+    ];
+
+    public function updatedFilter(): void
+    {
+        parent::updatedFilter();
+        $this->emit('monthUpdated', $this->filter);
     }
 
     protected function getData(): array
@@ -74,18 +118,36 @@ protected function getDatasets(Collection $collection): array
         return $datasets;
     }
 
+    public function mount(): void
+    {
+        $this->filter = Carbon::now()->format('Y-m');
+
+        parent::mount();
+    }
+
     protected function filter(User $user, array $params): Collection
     {
+        [$year, $month] = explode('-', $this->filter);
+
         return TicketHour::with('activity')
             ->select([
                 'activity_id',
-                DB::raw('SUM(value) as value'),
+                DB::raw('ROUND(SUM(TIME_TO_SEC(value)) / 60) as value'),
             ])
-            ->whereRaw(
-                DB::raw("YEAR(created_at)=" . (is_null($params['year']) ? Carbon::now()->format('Y') : $params['year']))
-            )
+            ->whereYear('created_at', $year)
+            ->whereMonth('created_at', $month)
             ->where('user_id', $user->id)
             ->groupBy('activity_id')
             ->get();
     }
+
+    public function onYearUpdated(string $year): void
+    {
+        $this->currentYear = $year;
+
+        $months = $this->getFilters();
+        $this->filter = array_key_first($months);
+
+        $this->emit('monthUpdated', $this->filter);
+    }
 }
---FILE---
@@ -18,7 +18,9 @@ protected function getHeading(): string
         return __('Logged time monthly');
     }
 
-    public ?string $filter = '2023';
+    public ?string $filter;
+
+    protected $listeners = [];
 
     protected function getData(): array
     {
@@ -45,12 +47,26 @@ protected function getData(): array
         ];
     }
 
+    public function mount(): void
+    {
+        $this->filter = (string) Carbon::now()->year;
+
+        parent::mount();
+    }
+
     protected function getFilters(): ?array
     {
-        return [
-            2022 => 2022,
-            2023 => 2023
-        ];
+        $years = TicketHour::selectRaw('YEAR(created_at) as year')
+            ->distinct()
+            ->pluck('year')
+            ->sortDesc()
+            ->toArray();
+
+        if (! in_array(Carbon::now()->year, $years, true)) {
+            array_unshift($years, Carbon::now()->year);
+        }
+
+        return array_combine($years, $years);
     }
 
     protected static ?array $options = [
@@ -59,6 +75,15 @@ protected function getFilters(): ?array
                 'display' => true,
             ],
         ],
+        'scales' => [
+            'y' => [
+                'beginAtZero' => true,
+                'title' => [
+                    'display' => true,
+                    'text' => 'Minutes',
+                ],
+            ],
+        ],
     ];
 
     protected int|string|array $columnSpan = [
@@ -71,7 +96,7 @@ protected function filter(User $user, array $params)
     {
         return TicketHour::select([
             DB::raw("DATE_FORMAT(created_at,'%m') as month"),
-            DB::raw('SUM(value) as value'),
+            DB::raw('ROUND(SUM(TIME_TO_SEC(value)) / 60) as value'),
         ])
             ->whereRaw(
                 DB::raw("YEAR(created_at)=" . (is_null($params['year']) ? Carbon::now()->format('Y') : $params['year']))
@@ -81,6 +106,12 @@ protected function filter(User $user, array $params)
             ->get();
     }
 
+    public function updatedFilter(): void
+    {
+        parent::updatedFilter();
+        $this->emit('yearUpdated', $this->filter);
+    }
+
     protected function getDatasets(array $rapportData): array
     {
         $datasets = [
---FILE---
@@ -20,14 +20,11 @@ class WeeklyReport extends BarChartWidget
         'lg' => 3
     ];
 
-    public function __construct($id = null)
-    {
-        $weekDaysData = $this->getWeekStartAndFinishDays();
+    public ?string $filter;
 
-        $this->filter = $weekDaysData['weekStartDate'] . ' - ' . $weekDaysData['weekEndDate'];
+    protected $listeners = ['monthUpdated' => 'onMonthUpdated'];
 
-        parent::__construct($id);
-    }
+    public array $weeksList = [];
 
     protected function getHeading(): string
     {
@@ -36,15 +33,14 @@ protected function getHeading(): string
 
     protected function getData(): array
     {
-        $weekDaysData = explode(' - ', $this->filter);
+        [$weekStart, $weekEnd] = explode('|', $this->filter);
 
         $collection = $this->filter(auth()->user(), [
-            'year' => null,
-            'weekStartDate' => $weekDaysData[0],
-            'weekEndDate' => $weekDaysData[1]
+            'weekStartDate' => $weekStart,
+            'weekEndDate'   => $weekEnd,
         ]);
 
-        $dates = $this->buildDatesRange($weekDaysData[0], $weekDaysData[1]);
+        $dates = $this->buildDatesRange($weekStart, $weekEnd);
 
         $datasets = $this->buildRapport($collection, $dates);
 
@@ -67,7 +63,67 @@ protected function getData(): array
 
     protected function getFilters(): ?array
     {
-        return $this->yearWeeks();
+        return $this->weeksList;
+    }
+
+    protected static ?array $options = [
+        'plugins' => [
+            'legend' => [
+                'display' => true,
+            ],
+        ],
+        'scales' => [
+            'y' => [
+                'beginAtZero' => true,
+                'title' => [
+                    'display' => true,
+                    'text' => 'Minutes',
+                ],
+            ],
+        ],
+    ];
+
+    public function mount(): void
+    {
+        $month = Carbon::now();
+        $this->weeksList = $this->weeksOfMonth($month);
+
+        $today = Carbon::today()->toDateString();
+        $this->filter = collect($this->weeksList)->keys()->first(function ($range) use ($today) {
+            [$from, $to] = explode('|', $range);
+            return $today >= $from && $today <= $to;
+        }) ?? array_key_first($this->weeksList);
+
+        parent::mount();
+    }
+
+    protected function weeksOfMonth(Carbon $month): array
+    {
+        $weeks  = [];
+        $cursor = $month->copy()->startOfMonth()->startOfWeek(Carbon::MONDAY);
+
+        while ($cursor->lessThanOrEqualTo($month->copy()->endOfMonth())) {
+            $weekStart = $cursor->copy();
+            $weekEnd   = $cursor->copy()->endOfWeek();
+
+            if ($weekStart->month !== $month->month && $weekEnd->month !== $month->month) {
+                $cursor->addWeek();
+                continue;
+            }
+
+            $value = $weekStart->toDateString() . '|' . $weekEnd->toDateString();
+            $label = sprintf(
+                '#%02d – %s – %s',
+                $weekStart->isoWeek(),
+                $weekStart->format("d/m"),
+                $weekEnd->format("d/m")
+            );
+
+            $weeks[$value] = $label;
+            $cursor->addWeek();
+        }
+
+        return $weeks;
     }
 
     protected function buildRapport(Collection $collection, array $dates): array
@@ -81,16 +137,16 @@ protected function buildRapport(Collection $collection, array $dates): array
 
     protected function filter(User $user, array $params)
     {
+        $start = Carbon::parse($params['weekStartDate'])->startOfDay();
+        $end = Carbon::parse($params['weekEndDate'])->endOfDay();
+
         return TicketHour::select([
-            DB::raw("DATE_FORMAT(created_at,'%Y-%m-%d') as day"),
-            DB::raw('SUM(value) as value'),
-        ])
-            ->whereBetween('created_at', [$params['weekStartDate'], $params['weekEndDate']])
-            ->whereRaw(
-                DB::raw("YEAR(created_at)=" . (is_null($params['year']) ? Carbon::now()->format('Y') : $params['year']))
-            )
+                DB::raw('DATE(created_at) as day'),
+                DB::raw('ROUND(SUM(TIME_TO_SEC(value)) / 60) as value'),
+            ])
+            ->whereBetween('created_at', [$start, $end])
             ->where('user_id', $user->id)
-            ->groupBy(DB::raw("DATE_FORMAT(created_at,'%Y-%m-%d')"))
+            ->groupBy(DB::raw('DATE(created_at)'))
             ->get();
     }
 
@@ -140,4 +196,11 @@ protected function getWeekStartAndFinishDays(): array
             'weekEndDate' => $now->endOfWeek()->format('Y-m-d')
         ];
     }
+
+    public function onMonthUpdated(string $ym): void
+    {
+        $month = Carbon::createFromFormat('Y-m', $ym);
+        $this->weeksList = $this->weeksOfMonth($month);
+        $this->filter    = array_key_first($this->weeksList);
+    }
 }
---FILE---
@@ -6,6 +6,7 @@
 use App\Filament\Resources\TicketResource;
 use App\Models\Activity;
 use App\Models\TicketComment;
+use App\Models\TicketNote;
 use App\Models\TicketHour;
 use App\Models\TicketSubscriber;
 use Filament\Forms\Components\RichEditor;
@@ -32,10 +33,15 @@ class ViewTicket extends ViewRecord implements HasForms
 
     public string $tab = 'comments';
 
-    protected $listeners = ['doDeleteComment'];
+    protected $listeners = [
+        'doDeleteComment',
+        'doDeleteNote',
+    ];
 
     public $selectedCommentId;
 
+    public $selectedNoteId; 
+
     public function mount($record): void
     {
         parent::mount($record);
@@ -156,14 +162,24 @@ protected function getActions(): array
     public function selectTab(string $tab): void
     {
         $this->tab = $tab;
+
+        // Reset the form state when switching tabs
+        $this->form->fill();
+
+        // Clear on-going editing states
+        $this->selectedCommentId = null;
+        $this->selectedNoteId    = null;
     }
 
     protected function getFormSchema(): array
     {
+        $fieldName   = $this->tab === 'notes' ? 'note' : 'comment';
+        $placeholder = $this->tab === 'notes' ? __('Type a new note') : __('Type a new comment');
+
         return [
-            RichEditor::make('comment')
+            RichEditor::make($fieldName)
                 ->disableLabel()
-                ->placeholder(__('Type a new comment'))
+                ->placeholder($placeholder)
                 ->required()
         ];
     }
@@ -188,6 +204,27 @@ public function submitComment(): void
         $this->notify('success', __('Comment saved'));
     }
 
+    public function submitNote(): void
+    {
+        $data = $this->form->getState();
+        if ($this->selectedNoteId) {
+            TicketNote::where('id', $this->selectedNoteId)
+                ->update([
+                    'content' => $data['note']
+                ]);
+        } else {
+            TicketNote::create([
+                'user_id'   => auth()->user()->id,
+                'ticket_id' => $this->record->id,
+                'content'   => $data['note'],
+            ]);
+        }
+
+        $this->record->refresh();
+        $this->cancelEditNote();
+        $this->notify('success', __('Note saved'));
+    }
+
     public function isAdministrator(): bool
     {
         return $this->record
@@ -206,6 +243,14 @@ public function editComment(int $commentId): void
         $this->selectedCommentId = $commentId;
     }
 
+    public function editNote(int $noteId): void
+    {
+        $this->form->fill([
+            'note' => $this->record->notes->where('id', $noteId)->first()?->content
+        ]);
+        $this->selectedNoteId = $noteId;
+    }
+
     public function deleteComment(int $commentId): void
     {
         Notification::make()
@@ -227,16 +272,50 @@ public function deleteComment(int $commentId): void
             ->send();
     }
 
+    public function deleteNote(int $noteId): void
+    {
+        Notification::make()
+            ->warning()
+            ->title(__('Delete confirmation'))
+            ->body(__('Are you sure you want to delete this note?'))
+            ->actions([
+                Action::make('confirm')
+                    ->label(__('Confirm'))
+                    ->color('danger')
+                    ->button()
+                    ->close()
+                    ->emit('doDeleteNote', compact('noteId')),
+                Action::make('cancel')
+                    ->label(__('Cancel'))
+                    ->close()
+            ])
+            ->persistent()
+            ->send();
+    }
+
     public function doDeleteComment(int $commentId): void
     {
         TicketComment::where('id', $commentId)->delete();
         $this->record->refresh();
         $this->notify('success', __('Comment deleted'));
     }
 
+    public function doDeleteNote(int $noteId): void
+    {
+        TicketNote::where('id', $noteId)->delete();
+        $this->record->refresh();
+        $this->notify('success', __('Note deleted'));
+    }
+
     public function cancelEditComment(): void
     {
-        $this->form->fill();
         $this->selectedCommentId = null;
+        $this->form->fill();
+    }
+
+    public function cancelEditNote(): void
+    {
+        $this->selectedNoteId = null;
+        $this->form->fill();
     }
 }
---FILE---
@@ -0,0 +1,111 @@
+<?php
+
+namespace App\Filament\Widgets;
+
+use App\Models\Project;
+use App\Models\Ticket;
+use App\Models\TicketNote;
+use Closure;
+use Filament\Forms\Components\RichEditor;
+use Filament\Tables;
+use Filament\Widgets\TableWidget as BaseWidget;
+use Illuminate\Database\Eloquent\Builder;
+use Illuminate\Support\HtmlString;
+use Illuminate\Support\Str;
+
+class LatestNotes extends BaseWidget
+{
+    protected static ?int $sort = 8;
+    protected int|string|array $columnSpan = [
+        'sm' => 1,
+        'md' => 6,
+        'lg' => 3
+    ];
+
+    public function mount(): void
+    {
+        self::$heading = __('Latest tickets notes');
+    }
+
+    public static function canView(): bool
+    {
+        return auth()->user()->can('List tickets');
+    }
+
+    protected function isTablePaginationEnabled(): bool
+    {
+        return false;
+    }
+
+    protected function getTableQuery(): Builder
+    {
+        return TicketNote::query()
+            ->limit(5)
+            ->whereHas('ticket', function ($query) {
+                return $query->where('owner_id', auth()->user()->id)
+                    ->orWhere('responsible_id', auth()->user()->id)
+                    ->orWhereHas('project', function ($query) {
+                        return $query->where('owner_id', auth()->user()->id)
+                            ->orWhereHas('users', function ($query) {
+                                return $query->where('users.id', auth()->user()->id);
+                            });
+                    });
+            })
+            ->latest();
+    }
+
+    protected function getTableColumns(): array
+    {
+        return [
+            Tables\Columns\TextColumn::make('ticket')
+                ->label(__('Ticket'))
+                ->formatStateUsing(function ($state) {
+                    return new HtmlString('
+                    <div class="flex flex-col gap-1">
+                        <span class="text-gray-400 font-medium text-xs">
+                            ' . $state->project->name . '
+                        </span>
+                        <span>
+                            <a href="' . route('filament.resources.tickets.share', $state->code)
+                        . '" target="_blank" class="text-primary-500 text-sm hover:underline">'
+                        . $state->code
+                        . '</a>
+                            <span class="text-sm text-gray-400">|</span> '
+                        . $state->name . '
+                        </span>
+                    </div>
+                ');
+                }),
+
+            Tables\Columns\TextColumn::make('user.name')
+                ->label(__('Owner'))
+                ->formatStateUsing(fn($record) => view('components.user-avatar', ['user' => $record->user])),
+
+            Tables\Columns\TextColumn::make('created_at')
+                ->label(__('Noted at'))
+                ->dateTime()
+        ];
+    }
+
+    protected function getTableActions(): array
+    {
+        return [
+            Tables\Actions\Action::make('view')
+                ->label(__('View'))
+                ->icon('heroicon-s-eye')
+                ->color('secondary')
+                ->modalHeading(__('Note details'))
+                ->modalButton(__('View ticket'))
+                ->form([
+                    RichEditor::make('content')
+                        ->label(__('Content'))
+                        ->default(fn($record) => $record->content)
+                        ->disabled()
+                ])
+                ->action(
+                    fn($record) =>
+                        redirect()->to(route('filament.resources.tickets.share', $record->ticket->code))
+                )
+        ];
+    }
+}
---FILE---
@@ -114,6 +114,11 @@ public function comments(): HasMany
         return $this->hasMany(TicketComment::class, 'ticket_id', 'id');
     }
 
+    public function notes(): HasMany
+    {
+        return $this->hasMany(TicketNote::class, 'ticket_id', 'id');
+    }
+
     public function subscribers(): BelongsToMany
     {
         return $this->belongsToMany(User::class, 'ticket_subscribers', 'ticket_id', 'user_id');
---FILE---
@@ -0,0 +1,42 @@
+<?php
+
+namespace App\Models;
+
+use App\Notifications\TicketNoted;
+use App\Notifications\TicketCreated;
+use App\Notifications\TicketStatusUpdated;
+use Illuminate\Database\Eloquent\Factories\HasFactory;
+use Illuminate\Database\Eloquent\Model;
+use Illuminate\Database\Eloquent\Relations\BelongsTo;
+use Illuminate\Database\Eloquent\SoftDeletes;
+
+class TicketNote extends Model
+{
+    use HasFactory, SoftDeletes;
+
+    protected $fillable = [
+        'user_id', 'ticket_id', 'content'
+    ];
+
+
+    public static function boot()
+    {
+        parent::boot();
+
+        static::created(function (TicketNote $item) {
+            foreach ($item->ticket->watchers as $user) {
+                $user->notify(new TicketNoted($item));
+            }
+        });
+    }
+
+    public function user(): BelongsTo
+    {
+        return $this->belongsTo(User::class, 'user_id', 'id');
+    }
+
+    public function ticket(): BelongsTo
+    {
+        return $this->belongsTo(Ticket::class, 'ticket_id', 'id');
+    }
+}
---FILE---
@@ -116,7 +116,9 @@ public function totalLoggedInHours(): Attribute
     {
         return new Attribute(
             get: function () {
-                return $this->hours->sum('value');
+                return $this->hours()
+                    ->selectRaw('COALESCE(SUM(TIME_TO_SEC(value)), 0) as total')
+                    ->value('total');
             }
         );
     }
---FILE---
@@ -0,0 +1,88 @@
+<?php
+
+namespace App\Notifications;
+
+use App\Models\TicketNote;
+use App\Models\User;
+use Filament\Notifications\Actions\Action;
+use Filament\Notifications\Notification as FilamentNotification;
+use Illuminate\Bus\Queueable;
+use Illuminate\Contracts\Queue\ShouldQueue;
+use Illuminate\Notifications\Messages\MailMessage;
+use Illuminate\Notifications\Notification;
+
+class TicketNoted extends Notification implements ShouldQueue
+{
+    use Queueable;
+
+    private TicketNote $ticketNote;
+
+    /**
+     * Create a new notification instance.
+     *
+     * @param TicketNote $ticket
+     * @return void
+     */
+    public function __construct(TicketNote $ticketNote)
+    {
+        $this->ticketNote = $ticketNote;
+    }
+
+    /**
+     * Get the notification's delivery channels.
+     *
+     * @param mixed $notifiable
+     * @return array
+     */
+    public function via($notifiable)
+    {
+        return ['mail', 'database'];
+    }
+
+    /**
+     * Get the mail representation of the notification.
+     *
+     * @param mixed $notifiable
+     * @return \Illuminate\Notifications\Messages\MailMessage
+     */
+    public function toMail($notifiable)
+    {
+        return (new MailMessage)
+            ->line(
+                __(
+                    'A new note has been added to the ticket :ticket by :name.',
+                    [
+                        'ticket' => $this->ticketNote->ticket->name,
+                        'name' => $this->ticketNote->user->name
+                    ]
+                )
+            )
+            ->line(__('See more details of this ticket by clicking on the button below:'))
+            ->action(
+                __('View details'),
+                route('filament.resources.tickets.share', $this->ticketNote->ticket->code)
+            );
+    }
+
+    public function toDatabase(User $notifiable): array
+    {
+        return FilamentNotification::make()
+            ->title(
+                __(
+                    'Ticket :ticket noted',
+                    [
+                        'ticket' => $this->ticketNote->ticket->name
+                    ]
+                )
+            )
+            ->icon('heroicon-o-ticket')
+            ->body(fn() => __('by :name', ['name' => $this->ticketNote->user->name]))
+            ->actions([
+                Action::make('view')
+                    ->link()
+                    ->icon('heroicon-s-eye')
+                    ->url(fn() => route('filament.resources.tickets.share', $this->ticketNote->ticket->code)),
+            ])
+            ->getDatabaseMessage();
+    }
+}
---FILE---
@@ -0,0 +1,34 @@
+<?php
+
+use Illuminate\Database\Migrations\Migration;
+use Illuminate\Database\Schema\Blueprint;
+use Illuminate\Support\Facades\Schema;
+
+return new class extends Migration {
+    /**
+     * Run the migrations.
+     *
+     * @return void
+     */
+    public function up()
+    {
+        Schema::create('ticket_notes', function (Blueprint $table) {
+            $table->id();
+            $table->foreignId('ticket_id')->constrained('tickets');
+            $table->foreignId('user_id')->constrained('users');
+            $table->longText('content');
+            $table->softDeletes();
+            $table->timestamps();
+        });
+    }
+
+    /**
+     * Reverse the migrations.
+     *
+     * @return void
+     */
+    public function down()
+    {
+        Schema::dropIfExists('ticket_notes');
+    }
+};
---FILE---
@@ -228,6 +228,11 @@ class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary
                         gap-1 @if($tab === 'comments') border-primary-500 text-primary-500 @else text-gray-700 @endif">
                     {{ __('Comments') }}
                 </button>
+                <button wire:click="selectTab('notes')"
+                        class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary-500 flex items-center
+                        gap-1 @if($tab === 'notes') border-primary-500 text-primary-500 @else text-gray-700 @endif">
+                    {{ __('Notes') }}
+                </button>
                 <button wire:click="selectTab('activities')"
                         class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary-500
                         @if($tab === 'activities') border-primary-500 text-primary-500 @else text-gray-700 @endif">
@@ -291,6 +296,53 @@ class="text-danger-500 text-xs hover:text-danger-600 hover:underline">
                     </div>
                 @endforeach
             @endif
+            @if($tab === 'notes')
+                <form wire:submit.prevent="submitNote" class="pb-5">
+                    {{ $this->form }}
+                    <button type="submit"
+                            class="px-3 py-2 bg-primary-500 hover:bg-primary-600 text-white rounded mt-3">
+                        {{ __($selectedNoteId ? 'Edit note' : 'Add note') }}
+                    </button>
+                    @if($selectedNoteId)
+                        <button type="button" wire:click="cancelEditNote"
+                                class="px-3 py-2 bg-warning-500 hover:bg-warning-600 text-white rounded mt-3">
+                            {{ __('Cancel') }}
+                        </button>
+                    @endif
+                </form>
+                @foreach($record->notes->sortByDesc('created_at') as $note)
+                    <div
+                        class="w-full flex flex-col gap-2 @if(!$loop->last) pb-5 mb-5 border-b border-gray-200 @endif ticket-note">
+                        <div class="w-full flex justify-between">
+                            <span class="flex items-center gap-1 text-gray-500 text-sm">
+                                <span class="font-medium flex items-center gap-1">
+                                    <x-user-avatar :user="$note->user"/>
+                                    {{ $note->user->name }}
+                                </span>
+                                <span class="text-gray-400 px-2">|</span>
+                                {{ $note->created_at->format('Y-m-d g:i A') }}
+                                ({{ $note->created_at->diffForHumans() }})
+                            </span>
+                            @if($this->isAdministrator() || $note->user_id === auth()->user()->id)
+                                <div class="actions flex items-center gap-2">
+                                    <button type="button" wire:click="editNote({{ $note->id }})"
+                                            class="text-primary-500 text-xs hover:text-primary-600 hover:underline">
+                                        {{ __('Edit') }}
+                                    </button>
+                                    <span class="text-gray-300">|</span>
+                                    <button type="button" wire:click="deleteNote({{ $note->id }})"
+                                            class="text-danger-500 text-xs hover:text-danger-600 hover:underline">
+                                        {{ __('Delete') }}
+                                    </button>
+                                </div>
+                            @endif
+                        </div>
+                        <div class="w-full prose">
+                            {!! $note->content !!}
+                        </div>
+                    </div>
+                @endforeach
+            @endif
             @if($tab === 'activities')
                 <div class="w-full flex flex-col pt-5">
                     @if($record->activities->count())
---FILE---
@@ -7,6 +7,14 @@
 
 class ActivitySeeder extends Seeder
 {
+    /**
+     * Set the execution order for this seeder.
+     */
+    public function executionOrder()
+    {
+        return 60;
+    }
+
     private array $data = [
         [
             'name' => 'Programming',
@@ -16,6 +24,14 @@ class ActivitySeeder extends Seeder
             'name' => 'Testing',
             'description' => 'Testing related activities'
         ],
+        [
+            'name' => 'Scoping',
+            'description' => 'Activities related to scoping and planning'
+        ],
+        [
+            'name' => 'Meeting',
+            'description' => 'Activities related to meetings'
+        ],
         [
             'name' => 'Learning',
             'description' => 'Activities related to learning and training'
---FILE---
@@ -8,17 +8,25 @@
 
 class DefaultUserSeeder extends Seeder
 {
+    /**
+     * Set the execution order for this seeder.
+     */
+    public function executionOrder()
+    {
+        return 10;
+    }
+
     /**
      * Run the database seeds.
      *
      * @return void
      */
     public function run()
     {
-        if (User::where('email', 'john.doe@helper.app')->count() == 0) {
+        if (User::where('email', 'suporte@motionsi.com.br')->count() == 0) {
             $user = User::create([
-                'name' => 'John DOE',
-                'email' => 'john.doe@helper.app',
+                'name' => 'Suporte Motion SI',
+                'email' => 'suporte@motionsi.com.br',
                 'password' => bcrypt('Passw@rd'),
                 'email_verified_at' => now()
             ]);
---FILE---
@@ -12,6 +12,14 @@
 
 class PermissionsSeeder extends Seeder
 {
+    /**
+     * Set the execution order for this seeder.
+     */
+    public function executionOrder()
+    {
+        return 20;
+    }
+
     private array $modules = [
         'permission', 'project', 'project status', 'role', 'ticket',
         'ticket priority', 'ticket status', 'ticket type', 'user',
---FILE---
@@ -0,0 +1,52 @@
+<?php
+
+namespace Database\Seeders;
+
+use App\Models\ProjectStatus;
+use Illuminate\Database\Seeder;
+
+class ProjectStatusSeeder extends Seeder
+{
+    /**
+     * Set the execution order for this seeder.
+     */
+    public function executionOrder()
+    {
+        return 70;
+    }
+
+    private array $data = [
+        [
+            'name' => 'Backlog',
+            'color' => '#cecece',
+            'is_default' => false
+        ],
+        [
+            'name' => 'Development',
+            'color' => '#000aff',
+            'is_default' => false
+        ],
+        [
+            'name' => 'Active',
+            'color' => '#008000',
+            'is_default' => true
+        ],
+        [
+            'name' => 'Deprecated',
+            'color' => '#ff0000',
+            'is_default' => false
+        ],
+    ];
+
+    /**
+     * Run the database seeds.
+     *
+     * @return void
+     */
+    public function run()
+    {
+        foreach ($this->data as $item) {
+            ProjectStatus::firstOrCreate($item);
+        }
+    }
+}
---FILE---
@@ -7,6 +7,14 @@
 
 class TicketPrioritySeeder extends Seeder
 {
+    /**
+     * Set the execution order for this seeder.
+     */
+    public function executionOrder()
+    {
+        return 40;
+    }
+
     private array $data = [
         [
             'name' => 'Low',
@@ -15,11 +23,16 @@ class TicketPrioritySeeder extends Seeder
         ],
         [
             'name' => 'Normal',
-            'color' => '#CECECE',
+            'color' => '#000aff',
             'is_default' => true
         ],
         [
             'name' => 'High',
+            'color' => '#faff00',
+            'is_default' => false
+        ],
+        [
+            'name' => 'Critical',
             'color' => '#ff0000',
             'is_default' => false
         ],
---FILE---
@@ -8,31 +8,45 @@
 
 class TicketStatusSeeder extends Seeder
 {
+    /**
+     * Set the execution order for this seeder.
+     */
+    public function executionOrder()
+    {
+        return 50;
+    }
+
     private array $data = [
         [
-            'name' => 'Todo',
+            'name' => 'Backlog',
             'color' => '#cecece',
             'is_default' => true,
             'order' => 1
         ],
         [
-            'name' => 'In progress',
+            'name' => 'Sprint',
             'color' => '#ff7f00',
             'is_default' => false,
             'order' => 2
         ],
         [
-            'name' => 'Done',
-            'color' => '#008000',
+            'name' => 'Test',
+            'color' => '#faff00',
             'is_default' => false,
             'order' => 3
         ],
         [
-            'name' => 'Archived',
-            'color' => '#ff0000',
+            'name' => 'Approved',
+            'color' => '#000aff',
             'is_default' => false,
             'order' => 4
         ],
+        [
+            'name' => 'Released',
+            'color' => '#008000',
+            'is_default' => false,
+            'order' => 5
+        ],
     ];
 
     /**
---FILE---
@@ -7,18 +7,26 @@
 
 class TicketTypeSeeder extends Seeder
 {
+    /**
+     * Set the execution order for this seeder.
+     */
+    public function executionOrder()
+    {
+        return 30;
+    }
+
     private array $data = [
         [
-            'name' => 'Task',
+            'name' => 'Support',
             'icon' => 'heroicon-o-check-circle',
             'color' => '#00FFFF',
-            'is_default' => true
+            'is_default' => false
         ],
         [
             'name' => 'Evolution',
             'icon' => 'heroicon-o-clipboard-list',
             'color' => '#008000',
-            'is_default' => false
+            'is_default' => true
         ],
         [
             'name' => 'Bug',
---FILE---
@@ -0,0 +1,116 @@
+<?php
+
+namespace App\Filament\Resources;
+
+use App\Filament\Resources\ClientResource\Pages;
+use App\Models\Client;
+use Filament\Forms;
+use Filament\Resources\Form;
+use Filament\Forms\Components\FileUpload;
+use Filament\Resources\Pages\CreateRecord;
+use Filament\Resources\Resource;
+use Filament\Resources\Table;
+use Filament\Tables;
+use Illuminate\Support\HtmlString;
+
+class ClientResource extends Resource
+{
+    protected static ?string $model = Client::class;
+
+    protected static ?string $navigationIcon = 'heroicon-o-office-building';
+
+    protected static ?int $navigationSort = 1;
+
+    protected static function getNavigationLabel(): string
+    {
+        return __('Clients');
+    }
+
+    public static function getPluralLabel(): ?string
+    {
+        return static::getNavigationLabel();
+    }
+
+    protected static function getNavigationGroup(): ?string
+    {
+        return __('Management');
+    }
+
+    public static function form(Form $form): Form
+    {
+        return $form
+            ->schema([
+
+                Forms\Components\Card::make()
+                    ->schema([
+                        Forms\Components\Grid::make()
+                            ->schema([
+                                Forms\Components\TextInput::make('name')
+                                    ->label(__('Full name'))
+                                    ->required()
+                                    ->maxLength(255),
+
+                                Forms\Components\TextInput::make('abbreviation')
+                                    ->label(__('Abbreviation'))
+                                    ->required()
+                                    ->maxLength(10),
+
+                                FileUpload::make('logo')
+                                    ->label(__('Client logo'))
+                                    ->image()
+                                    ->columnSpan(1)
+                                    ->maxSize(config('system.max_file_size')),
+                            ]),
+                    ])
+            ]);
+    }
+
+    public static function table(Table $table): Table
+    {
+        return $table
+            ->columns([
+                Tables\Columns\TextColumn::make('name')
+                    ->label(__('Full name'))
+                    ->sortable()
+                    ->searchable(),
+
+                Tables\Columns\TextColumn::make('abbreviation')
+                    ->label(__('Abbreviation'))
+                    ->sortable()
+                    ->searchable(),
+
+                Tables\Columns\TextColumn::make('created_at')
+                    ->label(__('Created at'))
+                    ->dateTime()
+                    ->sortable()
+                    ->searchable(),
+            ])
+            ->filters([
+                //
+            ])
+            ->actions([
+                Tables\Actions\ViewAction::make(),
+                Tables\Actions\EditAction::make(),
+            ])
+            ->bulkActions([
+                Tables\Actions\DeleteBulkAction::make(),
+            ]);
+    }
+
+    public static function getRelations(): array
+    {
+        return [
+            //
+        ];
+    }
+
+    public static function getPages(): array
+    {
+        return [
+            'index' => Pages\ListClients::route('/'),
+            'create' => Pages\CreateClient::route('/create'),
+            'view' => Pages\ViewClient::route('/{record}'),
+            'edit' => Pages\EditClient::route('/{record}/edit'),
+        ];
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+<?php
+
+namespace App\Filament\Resources\ClientResource\Pages;
+
+use App\Filament\Resources\ClientResource;
+use Filament\Pages\Actions;
+use Filament\Resources\Pages\CreateRecord;
+
+class CreateClient extends CreateRecord
+{
+    protected static string $resource = ClientResource::class;
+}
---FILE---
@@ -0,0 +1,20 @@
+<?php
+
+namespace App\Filament\Resources\ClientResource\Pages;
+
+use App\Filament\Resources\ClientResource;
+use Filament\Pages\Actions;
+use Filament\Resources\Pages\EditRecord;
+
+class EditClient extends EditRecord
+{
+    protected static string $resource = ClientResource::class;
+
+    protected function getActions(): array
+    {
+        return [
+            Actions\ViewAction::make(),
+            Actions\DeleteAction::make(),
+        ];
+    }
+}
---FILE---
@@ -0,0 +1,19 @@
+<?php
+
+namespace App\Filament\Resources\ClientResource\Pages;
+
+use App\Filament\Resources\ClientResource;
+use Filament\Pages\Actions;
+use Filament\Resources\Pages\ListRecords;
+
+class ListClients extends ListRecords
+{
+    protected static string $resource = ClientResource::class;
+
+    protected function getActions(): array
+    {
+        return [
+            Actions\CreateAction::make(),
+        ];
+    }
+}
---FILE---
@@ -0,0 +1,19 @@
+<?php
+
+namespace App\Filament\Resources\ClientResource\Pages;
+
+use App\Filament\Resources\ClientResource;
+use Filament\Pages\Actions;
+use Filament\Resources\Pages\ViewRecord;
+
+class ViewClient extends ViewRecord
+{
+    protected static string $resource = ClientResource::class;
+
+    protected function getActions(): array
+    {
+        return [
+            Actions\EditAction::make(),
+        ];
+    }
+}
---FILE---
@@ -10,6 +10,7 @@
 use App\Models\ProjectStatus;
 use App\Models\Ticket;
 use App\Models\User;
+use App\Models\Client;
 use Filament\Facades\Filament;
 use Filament\Forms;
 use Filament\Resources\Form;
@@ -103,6 +104,13 @@ public static function form(Form $form): Form
                                     ->label(__('Project description'))
                                     ->columnSpan(3),
 
+                                Forms\Components\Select::make('client_id')
+                                    ->label(__('Client'))
+                                    ->searchable()
+                                    ->options(fn() => Client::all()->pluck('name', 'id')->toArray())
+                                    ->default(fn() => Client::first()?->id)
+                                    ->required(),
+
                                 Forms\Components\Select::make('type')
                                     ->label(__('Project type'))
                                     ->searchable()
---FILE---
@@ -12,6 +12,7 @@
 use App\Models\TicketStatus;
 use App\Models\TicketType;
 use App\Models\User;
+use App\Models\Client;
 use Filament\Forms;
 use Filament\Resources\Form;
 use Filament\Resources\Pages\CreateRecord;
@@ -109,17 +110,29 @@ public static function form(Form $form): Form
                                             ->maxLength(255),
                                     ]),
 
-                                Forms\Components\Select::make('owner_id')
-                                    ->label(__('Ticket owner'))
-                                    ->searchable()
-                                    ->options(fn() => User::all()->pluck('name', 'id')->toArray())
-                                    ->default(fn() => auth()->user()->id)
-                                    ->required(),
+                                Forms\Components\Grid::make()
+                                    ->columns(3)
+                                    ->columnSpan(2)
+                                    ->schema([
+                                        Forms\Components\Select::make('client_id')
+                                            ->label(__('Client'))
+                                            ->searchable()
+                                            ->options(fn () => Client::all()->pluck('name', 'id')->toArray())
+                                            ->visible(fn () => !auth()->user()->hasRole('Customer'))
+                                            ->required(fn () => !auth()->user()->hasRole('Customer')),
 
-                                Forms\Components\Select::make('responsible_id')
-                                    ->label(__('Ticket responsible'))
-                                    ->searchable()
-                                    ->options(fn() => User::all()->pluck('name', 'id')->toArray()),
+                                        Forms\Components\Select::make('owner_id')
+                                            ->label(__('Ticket owner'))
+                                            ->searchable()
+                                            ->options(fn() => User::all()->pluck('name', 'id')->toArray())
+                                            ->default(fn() => auth()->user()->id)
+                                            ->required(),
+
+                                        Forms\Components\Select::make('responsible_id')
+                                            ->label(__('Ticket responsible'))
+                                            ->searchable()
+                                            ->options(fn() => User::all()->pluck('name', 'id')->toArray()),
+                                    ]),
 
                                 Forms\Components\Grid::make()
                                     ->columns(3)
@@ -254,6 +267,12 @@ public static function tableColumns(bool $withProject = true): array
                 ->sortable()
                 ->searchable(),
 
+            Tables\Columns\TextColumn::make('client.abbreviation')
+                ->label(__('Client'))
+                ->sortable()
+                ->visible(fn () => !auth()->user()->hasRole('Customer'))
+                ->searchable(),
+
             Tables\Columns\TextColumn::make('owner.name')
                 ->label(__('Owner'))
                 ->sortable()
@@ -357,7 +376,8 @@ public static function table(Table $table): Table
     public static function getRelations(): array
     {
         return [
-            //
+            RelationManagers\CommentsRelationManager::class,
+            RelationManagers\TicketNotesRelationManager::class,
         ];
     }
 
---FILE---
@@ -5,8 +5,19 @@
 use App\Filament\Resources\TicketResource;
 use Filament\Pages\Actions;
 use Filament\Resources\Pages\CreateRecord;
+use Illuminate\Support\Facades\Auth;
 
 class CreateTicket extends CreateRecord
 {
     protected static string $resource = TicketResource::class;
+
+    protected function mutateFormDataBeforeCreate(array $data): array
+    {
+        $user = Auth::user();
+        if ($user->hasRole('Customer') && $user->client_id) {
+            $data['client_id'] = $user->client_id;
+        }
+
+        return $data;
+    }
 }
---FILE---
@@ -0,0 +1,88 @@
+<?php
+
+namespace App\Filament\Resources\TicketResource\RelationManagers;
+
+use Filament\Forms;
+use Filament\Resources\Form;
+use Filament\Resources\RelationManagers\RelationManager;
+use Filament\Resources\Table;
+use Filament\Tables;
+use Illuminate\Database\Eloquent\Model;
+use Illuminate\Support\Facades\Auth;
+
+class CommentsRelationManager extends RelationManager
+{
+    protected static string $relationship = 'comments';
+
+    protected static ?string $recordTitleAttribute = 'content';
+
+    public static function form(Form $form): Form
+    {
+        return $form
+            ->schema([
+                Forms\Components\RichEditor::make('content')
+                    ->label(__('Comment'))
+                    ->required()
+                    ->maxLength(65535)
+                    ->columnSpanFull(),
+            ]);
+    }
+
+    public static function table(Table $table): Table
+    {
+        return $table
+            ->columns([
+                Tables\Columns\TextColumn::make('user.name')
+                    ->label(__('User'))
+                    ->searchable()
+                    ->sortable(),
+                Tables\Columns\TextColumn::make('content')
+                    ->label(__('Comment'))
+                    ->limit(100)
+                    ->html(),
+                Tables\Columns\TextColumn::make('created_at')
+                    ->label(__('Created At'))
+                    ->dateTime()
+                    ->sortable(),
+            ])
+            ->filters([
+                //
+            ])
+            ->headerActions([
+                Tables\Actions\CreateAction::make()
+                    ->visible(fn () => !Auth::user()->hasRole('Developer') && Auth::user()->can('Create ticket comment')),
+            ])
+            ->actions([
+                //
+            ])
+            ->bulkActions([
+                //
+            ]);
+    }
+
+    protected function canCreate(): bool
+    {
+        $user = Auth::user();
+        return !$user->hasRole('Developer') && $user->can('Create ticket comment');
+    }
+
+    protected function canEdit(Model $record): bool
+    {
+        return false; // Is not allowed to edit comments
+    }
+
+    protected function canDelete(Model $record): bool
+    {
+        return false; // Is not allowed to delete comments
+    }
+
+    protected function canDeleteAny(): bool
+    {
+        return false; // Is not allowed to delete any comments
+    }
+
+    public static function canViewForRecord(Model $ownerRecord): bool
+    {
+        return auth()->user()?->can('View ticket comment') ?? false;
+    }
+}
---FILE---
@@ -0,0 +1,95 @@
+<?php
+
+namespace App\Filament\Resources\TicketResource\RelationManagers;
+
+use Filament\Forms;
+use Filament\Resources\Form;
+use Filament\Resources\RelationManagers\RelationManager;
+use Filament\Resources\Table;
+use Filament\Tables;
+use Illuminate\Database\Eloquent\Model;
+use Illuminate\Support\Facades\Auth;
+
+class TicketNotesRelationManager extends RelationManager
+{
+    protected static string $relationship = 'notes';
+
+    protected static ?string $recordTitleAttribute = 'content';
+
+    public static function form(Form $form): Form
+    {
+        return $form
+            ->schema([
+                Forms\Components\RichEditor::make('content')
+                    ->label(__('Note'))
+                    ->required()
+                    ->maxLength(65535)
+                    ->columnSpanFull(),
+            ]);
+    }
+
+    public static function table(Table $table): Table
+    {
+        return $table
+            ->columns([
+                Tables\Columns\TextColumn::make('user.name')
+                    ->label(__('User'))
+                    ->searchable()
+                    ->sortable(),
+                Tables\Columns\TextColumn::make('content')
+                    ->label(__('Note'))
+                    ->limit(100)
+                    ->html(),
+                Tables\Columns\TextColumn::make('created_at')
+                    ->label(__('Created At'))
+                    ->dateTime()
+                    ->sortable(),
+            ])
+            ->filters([
+                //
+            ])
+            ->headerActions([
+                Tables\Actions\CreateAction::make()
+                    ->visible(fn () => Auth::user()->can('Create ticket note')),
+            ])
+            ->actions([
+                Tables\Actions\EditAction::make()
+                    ->visible(fn (Model $record) => Auth::user()->can('Update ticket note', $record) && $record->user_id === Auth::id()),
+                Tables\Actions\DeleteAction::make()
+                    ->visible(fn (Model $record) => Auth::user()->can('Delete ticket note', $record) && $record->user_id === Auth::id()),
+            ])
+            ->bulkActions([
+                Tables\Actions\DeleteBulkAction::make()
+                    ->visible(fn () => Auth::user()->can('Delete ticket note')),
+            ]);
+    }
+
+    protected function canCreate(): bool
+    {
+        return Auth::user()->can('Create ticket note');
+    }
+
+    protected function canEdit(Model $record): bool
+    {
+        return Auth::user()->can('Update ticket note', $record) && $record->user_id === Auth::id();
+    }
+
+    protected function canDelete(Model $record): bool
+    {
+        return Auth::user()->can('Delete ticket note', $record) && $record->user_id === Auth::id();
+    }
+
+    protected function canDeleteAny(): bool
+    {
+        return Auth::user()->can('Delete ticket note');
+    }
+
+    public static function canViewForRecord(Model $ownerRecord): bool
+    {
+        $user = auth()->user();
+
+        return $user
+            && !$user->hasRole('Customer')
+            && $user->can('View ticket note');
+    }
+}
---FILE---
@@ -61,6 +61,12 @@ public static function form(Form $form): Form
                                     )
                                     ->maxLength(255),
 
+                                Forms\Components\CheckboxList::make('clients')
+                                    ->label(__('Clients'))
+                                    ->required()
+                                    ->columns(3)
+                                    ->relationship('clients', 'name'),
+
                                 Forms\Components\CheckboxList::make('roles')
                                     ->label(__('Permission roles'))
                                     ->required()
@@ -85,6 +91,10 @@ public static function table(Table $table): Table
                     ->sortable()
                     ->searchable(),
 
+                Tables\Columns\TagsColumn::make('clients.abbreviation')
+                    ->label(__('Clients'))
+                    ->limit(5),
+
                 Tables\Columns\TagsColumn::make('roles.name')
                     ->label(__('Roles'))
                     ->limit(2),
---FILE---
@@ -0,0 +1,34 @@
+<?php
+
+namespace App\Models;
+
+use Illuminate\Database\Eloquent\Factories\HasFactory;
+use Illuminate\Database\Eloquent\Model;
+use Illuminate\Database\Eloquent\Relations\HasMany;
+use Illuminate\Database\Eloquent\SoftDeletes;
+
+class Client extends Model
+{
+    use HasFactory, SoftDeletes;
+
+    protected $fillable = [
+        'name',
+        'abbreviation',
+        'logo'
+    ];
+
+    public function users(): HasMany
+    {
+        return $this->hasMany(UserClient::class, 'user_id', 'id');
+    }
+
+    public function projects(): HasMany
+    {
+        return $this->hasMany(Project::class, 'user_id', 'id');
+    }
+
+    public function tickets(): HasMany
+    {
+        return $this->hasMany(Ticket::class, 'user_id', 'id');
+    }
+}
---FILE---
@@ -30,6 +30,11 @@ public function owner(): BelongsTo
         return $this->belongsTo(User::class, 'owner_id', 'id');
     }
 
+    public function client(): BelongsTo
+    {
+        return $this->belongsTo(Client::class, 'client_id', 'id');
+    }
+
     public function status(): BelongsTo
     {
         return $this->belongsTo(ProjectStatus::class, 'status_id', 'id')->withTrashed();
---FILE---
@@ -149,6 +149,11 @@ public function sprints(): BelongsTo
         return $this->belongsTo(Sprint::class, 'sprint_id', 'id');
     }
 
+    public function client(): BelongsTo
+    {
+        return $this->belongsTo(Client::class, 'client_id', 'id');
+    }
+
     public function watchers(): Attribute
     {
         return new Attribute(
---FILE---
@@ -23,6 +23,10 @@ public static function boot()
     {
         parent::boot();
 
+        static::creating(function (TicketComment $item) {
+            $item->user_id = $item->user_id ?? auth()->id();
+        });
+
         static::created(function (TicketComment $item) {
             foreach ($item->ticket->watchers as $user) {
                 $user->notify(new TicketCommented($item));
---FILE---
@@ -23,6 +23,10 @@ public static function boot()
     {
         parent::boot();
 
+        static::creating(function (TicketNote $item) {
+            $item->user_id = $item->user_id ?? auth()->id();
+        });
+
         static::created(function (TicketNote $item) {
             foreach ($item->ticket->watchers as $user) {
                 $user->notify(new TicketNoted($item));
---FILE---
@@ -112,6 +112,11 @@ public function hours(): HasMany
         return $this->hasMany(TicketHour::class, 'user_id', 'id');
     }
 
+    public function clients(): BelongsToMany
+    {
+        return $this->belongsToMany(Client::class, 'user_clients', 'user_id', 'client_id');
+    }
+
     public function totalLoggedInHours(): Attribute
     {
         return new Attribute(
---FILE---
@@ -0,0 +1,27 @@
+<?php
+
+namespace App\Models;
+
+use Illuminate\Database\Eloquent\Factories\HasFactory;
+use Illuminate\Database\Eloquent\Model;
+use Illuminate\Database\Eloquent\Relations\BelongsTo;
+use Illuminate\Database\Eloquent\SoftDeletes;
+
+class UserClient extends Model
+{
+    use HasFactory, SoftDeletes;
+
+    protected $fillable = [
+        'user_id', 'client_id'
+    ];
+
+    public function user(): BelongsTo
+    {
+        return $this->belongsTo(User::class, 'user_id', 'id');
+    }
+
+    public function client(): BelongsTo
+    {
+        return $this->belongsTo(Client::class, 'client_id', 'id');
+    }
+}
---FILE---
@@ -30,15 +30,22 @@ public function viewAny(User $user)
      */
     public function view(User $user, Ticket $ticket)
     {
+        if ($user->hasRole('Customer')) {
+            return $user->can('View ticket') && $ticket->owner_id === $user->id;
+        }
+
+        // Project Owners can view all tickets in their project
+        if ($ticket->project && $ticket->project->owner_id === $user->id) {
+            return $user->can('View ticket');
+        }
+
         return $user->can('View ticket')
             && (
                 $ticket->owner_id === $user->id
                 ||
                 $ticket->responsible_id === $user->id
                 ||
-                $ticket->project->users()->where('users.id', auth()->user()->id)->count()
-                ||
-                $ticket->project->owner_id === $user->id
+                $ticket->project->users()->where('users.id', $user->id)->count()
             );
     }
 
@@ -50,6 +57,7 @@ public function view(User $user, Ticket $ticket)
      */
     public function create(User $user)
     {
+        // Client association will be handled in the Resource/Controller layer
         return $user->can('Create ticket');
     }
 
@@ -62,15 +70,19 @@ public function create(User $user)
      */
     public function update(User $user, Ticket $ticket)
     {
+        if ($user->hasRole('Customer')) {
+            return $user->can('Update ticket') && $ticket->owner_id === $user->id;
+        }
+
         return $user->can('Update ticket')
             && (
                 $ticket->owner_id === $user->id
                 ||
                 $ticket->responsible_id === $user->id
                 ||
-                $ticket->project->users()->where('users.id', auth()->user()->id)->count()
+                $ticket->project->users()->where('users.id', $user->id)->count()
                 ||
-                $ticket->project->owner_id === $user->id
+                ($ticket->project && $ticket->project->owner_id === $user->id) // Project owner can update
             );
     }
 
@@ -85,4 +97,61 @@ public function delete(User $user, Ticket $ticket)
     {
         return $user->can('Delete ticket');
     }
+
+    // TicketNote Policies
+    public function viewTicketNote(User $user, Ticket $ticket)
+    {
+        if ($user->hasRole('Customer')) {
+            return false; // Customers cannot view ticket notes
+        }
+        return $user->can('View ticket note');
+    }
+
+    public function createTicketNote(User $user, Ticket $ticket)
+    {
+        if ($user->hasRole('Customer')) {
+            return false; // Customers cannot create ticket notes
+        }
+        return $user->can('Create ticket note');
+    }
+
+    public function updateTicketNote(User $user, Ticket $ticket, $ticketNote)
+    {
+        if ($user->hasRole('Customer')) {
+            return false;
+        }
+        return $user->can('Update ticket note') && $ticketNote->user_id === $user->id;
+    }
+
+    public function deleteTicketNote(User $user, Ticket $ticket, $ticketNote)
+    {
+        if ($user->hasRole('Customer')) {
+            return false;
+        }
+        return $user->can('Delete ticket note') && $ticketNote->user_id === $user->id;
+    }
+
+    // TicketComment Policies
+    public function viewTicketComment(User $user, Ticket $ticket)
+    {
+        return $user->can('View ticket comment');
+    }
+
+    public function createTicketComment(User $user, Ticket $ticket)
+    {
+        if ($user->hasRole('Developer')) {
+            return false; // Developers cannot create comments
+        }
+        return $user->can('Create ticket comment');
+    }
+
+    public function updateTicketComment(User $user, Ticket $ticket, $ticketComment)
+    {
+        return false; // No one can update comments
+    }
+
+    public function deleteTicketComment(User $user, Ticket $ticket, $ticketComment)
+    {
+        return false; // No one can delete comments
+    }
 }
---FILE---
@@ -93,21 +93,21 @@
             'roles' => [
 
                 // Default role
-                'default' => 'employee',
+                'default' => 'customer',
 
                 // Role that can manage
                 'can_manage' => 'administrator',
 
                 // Roles list
                 'list' => [
-                    'employee' => 'Employee',
+                    'project_manager' => 'Project Manager',
+                    'developer' => 'Developer',
                     'customer' => 'Customer',
-                    'administrator' => 'Administrator'
                 ],
 
                 // Roles colors
                 'colors' => [
-                    'primary' => 'employee',
+                    'primary' => 'developer',
                     'warning' => 'customer',
                     'danger' => 'administrator'
                 ],
---FILE---
@@ -0,0 +1,34 @@
+<?php
+
+use Illuminate\Database\Migrations\Migration;
+use Illuminate\Database\Schema\Blueprint;
+use Illuminate\Support\Facades\Schema;
+
+return new class extends Migration {
+    /**
+     * Run the migrations.
+     *
+     * @return void
+     */
+    public function up()
+    {
+        Schema::create('clients', function (Blueprint $table) {
+            $table->id();
+            $table->string('name');
+            $table->string('abbreviation')->nullable();
+            $table->string('logo')->nullable();
+            $table->softDeletes();
+            $table->timestamps();
+        });
+    }
+
+    /**
+     * Reverse the migrations.
+     *
+     * @return void
+     */
+    public function down()
+    {
+        Schema::dropIfExists('clients');
+    }
+};
---FILE---
@@ -0,0 +1,33 @@
+<?php
+
+use Illuminate\Database\Migrations\Migration;
+use Illuminate\Database\Schema\Blueprint;
+use Illuminate\Support\Facades\Schema;
+
+return new class extends Migration {
+    /**
+     * Run the migrations.
+     *
+     * @return void
+     */
+    public function up()
+    {
+        Schema::create('user_clients', function (Blueprint $table) {
+            $table->id();
+            $table->foreignId('client_id')->constrained('clients');
+            $table->foreignId('user_id')->constrained('users');
+            $table->softDeletes();
+            $table->timestamps();
+        });
+    }
+
+    /**
+     * Reverse the migrations.
+     *
+     * @return void
+     */
+    public function down()
+    {
+        Schema::dropIfExists('user_clients');
+    }
+};
---FILE---
@@ -0,0 +1,33 @@
+<?php
+
+use Illuminate\Database\Migrations\Migration;
+use Illuminate\Database\Schema\Blueprint;
+use Illuminate\Support\Facades\Schema;
+
+return new class extends Migration
+{
+    /**
+     * Run the migrations.
+     *
+     * @return void
+     */
+    public function up()
+    {
+        Schema::table('projects', function (Blueprint $table) {
+            $table->foreignId('client_id')->nullable()->constrained('clients');
+        });
+    }
+
+    /**
+     * Reverse the migrations.
+     *
+     * @return void
+     */
+    public function down()
+    {
+        Schema::table('projects', function (Blueprint $table) {
+            $table->dropForeign(['client_id']);
+            $table->dropColumn('client_id');
+        });
+    }
+};
---FILE---
@@ -0,0 +1,33 @@
+<?php
+
+use Illuminate\Database\Migrations\Migration;
+use Illuminate\Database\Schema\Blueprint;
+use Illuminate\Support\Facades\Schema;
+
+return new class extends Migration
+{
+    /**
+     * Run the migrations.
+     *
+     * @return void
+     */
+    public function up()
+    {
+        Schema::table('tickets', function (Blueprint $table) {
+            $table->foreignId('client_id')->nullable()->constrained('clients');
+        });
+    }
+
+    /**
+     * Reverse the migrations.
+     *
+     * @return void
+     */
+    public function down()
+    {
+        Schema::table('tickets', function (Blueprint $table) {
+            $table->dropForeign(['client_id']);
+            $table->dropColumn('client_id');
+        });
+    }
+};
---FILE---
@@ -0,0 +1,44 @@
+<?php
+
+namespace Database\Seeders;
+
+use App\Models\Client;
+use Illuminate\Database\Seeder;
+
+class ClientSeeder extends Seeder
+{
+    /**
+     * Set the execution order for this seeder.
+     */
+    public function executionOrder()
+    {
+        return 01;
+    }
+
+    private array $data = [
+        [
+            'name' => 'Internal Company',
+            'abbreviation' => 'INT'
+        ],
+        [
+            'name' => 'Client Example #1',
+            'abbreviation' => 'C#1'
+        ],
+        [
+            'name' => 'Client Example #2',
+            'abbreviation' => 'C#2'
+        ],
+    ];
+
+    /**
+     * Run the database seeds.
+     *
+     * @return void
+     */
+    public function run()
+    {
+        foreach ($this->data as $item) {
+            Client::firstOrCreate($item);
+        }
+    }
+}
---FILE---
@@ -3,6 +3,7 @@
 namespace Database\Seeders;
 
 use App\Models\User;
+use App\Models\UserClient;
 use Illuminate\Database\Console\Seeds\WithoutModelEvents;
 use Illuminate\Database\Seeder;
 
@@ -23,15 +24,51 @@ public function executionOrder()
      */
     public function run()
     {
-        if (User::where('email', 'suporte@motionsi.com.br')->count() == 0) {
+        if (User::where('email', 'test_project_manager@test.com')->count() == 0) {
             $user = User::create([
-                'name' => 'Suporte Motion SI',
-                'email' => 'suporte@motionsi.com.br',
+                'name' => 'Test Project Manager',
+                'email' => 'test_project_manager@test.com',
                 'password' => bcrypt('Passw@rd'),
                 'email_verified_at' => now()
             ]);
             $user->creation_token = null;
             $user->save();
+
+            // Assign to the internal company client
+            UserClient::create([
+                'user_id' => $user->id,
+                'client_id' => 1, // Internal Company Client ID
+            ]);
+
+            $user = User::create([
+                'name' => 'Test Developer',
+                'email' => 'test_developer@test.com',
+                'password' => bcrypt('Passw@rd'),
+                'email_verified_at' => now()
+            ]);
+            $user->creation_token = null;
+            $user->save();
+
+            // Assign to the internal company client
+            UserClient::create([
+                'user_id' => $user->id,
+                'client_id' => 1, // Internal Company Client ID
+            ]);
+
+            $user = User::create([
+                'name' => 'Test Customer',
+                'email' => 'test_customer@test.com',
+                'password' => bcrypt('Passw@rd'),
+                'email_verified_at' => now()
+            ]);
+            $user->creation_token = null;
+            $user->save();
+
+            // Assign to the external company client
+            UserClient::create([
+                'user_id' => $user->id,
+                'client_id' => 2, // External Company Client ID
+            ]);
         }
     }
 }
---FILE---
@@ -21,9 +21,10 @@ public function executionOrder()
     }
 
     private array $modules = [
-        'permission', 'project', 'project status', 'role', 'ticket',
-        'ticket priority', 'ticket status', 'ticket type', 'user',
-        'activity', 'sprint'
+        'permission', 'project', 'project status', 'role',
+        'ticket', 'ticket comment', 'ticket note', 'ticket priority',
+        'ticket status', 'ticket type', 'user', 'activity',
+        'sprint'
     ];
 
     private array $pluralActions = [
@@ -39,7 +40,9 @@ public function executionOrder()
         'List timesheet data', 'View timesheet dashboard'
     ];
 
-    private string $defaultRole = 'Default role';
+    private string $projectManagerRole = 'Project Manager';
+    private string $developerRole = 'Developer';
+    private string $customerRole = 'Customer';
 
     /**
      * Run the database seeds.
@@ -70,20 +73,69 @@ public function run()
             ]);
         }
 
-        // Create default role
-        $role = Role::firstOrCreate([
-            'name' => $this->defaultRole
+        // Create projectManager role
+        $projectManagerRole = Role::firstOrCreate([
+            'name' => $this->projectManagerRole
         ]);
-        $settings = app(GeneralSettings::class);
-        $settings->default_role = $role->id;
-        $settings->save();
 
-        // Add all permissions to default role
-        $role->syncPermissions(Permission::all()->pluck('name')->toArray());
+        // Create developer role
+        $developerRole = Role::firstOrCreate([
+            'name' => $this->developerRole
+        ]);
+
+        // Create customer role
+        $customerRole = Role::firstOrCreate([
+            'name' => $this->customerRole
+        ]);
+
+        // Assign permissions to roles
+        // Project Manager: All permissions
+        $projectManagerRole->syncPermissions(Permission::all()->pluck('name')->toArray());
+
+        // Developer Role Permissions
+        $developerPermissions = [
+            'List projects', 'View project',
+            'List tickets', 'View ticket', 'Create ticket', 'Update ticket',
+            'List ticket notes', 'View ticket note', 'Create ticket note', 'Update ticket note', 'Delete ticket note', // Notes: Full access for now, policy will restrict edit/delete to own
+            'List ticket comments', 'View ticket comment', // Comments: View only
+            'List ticket priorities', 'View ticket priority',
+            'List ticket statuses', 'View ticket status',
+            'List ticket types', 'View ticket type',
+            'List sprints', 'View sprint', 'Create sprint', 'Update sprint', 'Delete sprint',
+            'List activities', 'View activity',
+            'List timesheet data', 'View timesheet dashboard'
+            // Cannot manage users, roles, permissions, project statuses, general settings, import from Jira
+        ];
+        $developerRole->syncPermissions($developerPermissions);
+
+        // Customer Role Permissions
+        $customerPermissions = [
+            'List projects', 'View project', // Customers can see projects they are part of
+            'List tickets', 'View ticket', 'Create ticket', 'Update ticket', // Policy will restrict to their own tickets
+            'List ticket comments', 'View ticket comment', 'Create ticket comment', // Comments: Create and View
+            // Cannot see notes, priorities, statuses, types, sprints, activities, timesheet, users, roles, etc.
+        ];
+        $customerRole->syncPermissions($customerPermissions);
 
-        // Assign default role to first database user
-        if ($user = User::first()) {
-            $user->syncRoles([$this->defaultRole]);
+
+        // Assign projectManager role to test database user
+        if ($user = User::where('email', 'test_project_manager@test.com')->first()) {
+            $user->syncRoles([$this->projectManagerRole]);
+        }
+
+        // Assign developer role to test database user
+        if ($user = User::where('email', 'test_developer@test.com')->first()) {
+            $user->syncRoles([$this->developerRole]);
+        }
+
+        // Assign customer role to test database user
+        if ($user = User::where('email', 'test_customer@test.com')->first()) {
+            $user->syncRoles([$this->customerRole]);
         }
+
+        // Set customer as default role
+        $settings = app(GeneralSettings::class);
+        $settings->default_role = $customerRole->id;
+        $settings->save();
     }
 }
---FILE---
@@ -0,0 +1,62 @@
+<?php
+
+namespace Database\Seeders;
+
+use App\Models\Project;
+use Illuminate\Database\Seeder;
+
+class ProjectSeeder extends Seeder
+{
+    /**
+     * Set the execution order for this seeder.
+     */
+    public function executionOrder()
+    {
+        return 75;
+    }
+
+    private array $data = [
+        [
+            'name' => 'Example #1',
+            'description' => '<p>Test example #1</p>',
+            'owner_id' => 3,
+            'status_id' => 3,
+            'ticket_prefix' => '001',
+            'status_type' => 'default',
+            'type' => 'scrum',
+            'client_id' => 2,
+        ],
+        [
+            'name' => 'Example #2',
+            'description' => '<p>Test example #2</p>',
+            'owner_id' => 3,
+            'status_id' => 3,
+            'ticket_prefix' => '002',
+            'status_type' => 'default',
+            'type' => 'scrum',
+            'client_id' => 2,
+        ],
+        [
+            'name' => 'Example #3',
+            'description' => '<p>Test example #3</p>',
+            'owner_id' => 1,
+            'status_id' => 3,
+            'ticket_prefix' => '003',
+            'status_type' => 'default',
+            'type' => 'scrum',
+            'client_id' => 1,
+        ],
+    ];
+
+    /**
+     * Run the database seeds.
+     *
+     * @return void
+     */
+    public function run()
+    {
+        foreach ($this->data as $item) {
+            Project::firstOrCreate($item);
+        }
+    }
+}
---FILE---
@@ -0,0 +1,39 @@
+<?php
+
+namespace Database\Seeders;
+
+use App\Models\Sprint;
+use Illuminate\Database\Seeder;
+
+class SprintSeeder extends Seeder
+{
+    /**
+     * Set the execution order for this seeder.
+     */
+    public function executionOrder()
+    {
+        return 80;
+    }
+
+    private array $data = [
+        [
+            'name' => 'Sprint Example #1',
+            'starts_at' => '2025-06-01',
+            'ends_at' => '2025-06-30',
+            'description' => '<p>Test example #1</p>',
+            'project_id' => 1,
+        ],
+    ];
+
+    /**
+     * Run the database seeds.
+     *
+     * @return void
+     */
+    public function run()
+    {
+        foreach ($this->data as $item) {
+            Sprint::firstOrCreate($item);
+        }
+    }
+}
---FILE---
@@ -0,0 +1,75 @@
+<?php
+
+namespace Database\Seeders;
+
+use App\Models\Ticket;
+use Illuminate\Database\Seeder;
+
+class TicketSeeder extends Seeder
+{
+    /**
+     * Set the execution order for this seeder.
+     */
+    public function executionOrder()
+    {
+        return 85;
+    }
+
+    private array $data = [
+        [
+            'name' => 'Ticket Example #1',
+            'content' => '<p>Test example #1</p>',
+            'owner_id' => 3,
+            'responsible_id' => 1,
+            'status_id' => 1,
+            'project_id' => 1,
+            'code' => '001-1',
+            'type_id' => 2,
+            'order' => 1,
+            'priority_id' => 2,
+            'estimation' => '04:30:00',
+            'credits' => 1,
+        ],
+        [
+            'name' => 'Ticket Example #2',
+            'content' => '<p>Test example #2</p>',
+            'owner_id' => 3,
+            'responsible_id' => 1,
+            'status_id' => 1,
+            'project_id' => 1,
+            'code' => '002-1',
+            'type_id' => 2,
+            'order' => 1,
+            'priority_id' => 2,
+            'estimation' => '04:30:00',
+            'credits' => 1,
+            'sprint_id' => 1,
+        ],
+        [
+            'name' => 'Ticket Example #3',
+            'content' => '<p>Test example #3</p>',
+            'owner_id' => 1,
+            'responsible_id' => 1,
+            'status_id' => 1,
+            'project_id' => 1,
+            'code' => '003-1',
+            'type_id' => 2,
+            'order' => 1,
+            'priority_id' => 2,
+            'estimation' => '04:30:00',
+            'credits' => 1,
+        ],
+    ];
+
+    /**
+     * Run the database seeds.
+     *
+     * @return void
+     */
+    public function run()
+    {
+        foreach ($this->data as $item) {
+            Ticket::firstOrCreate($item);
+        }
+    }
+}
---FILE---
@@ -228,11 +228,13 @@ class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary
                         gap-1 @if($tab === 'comments') border-primary-500 text-primary-500 @else text-gray-700 @endif">
                     {{ __('Comments') }}
                 </button>
-                <button wire:click="selectTab('notes')"
-                        class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary-500 flex items-center
-                        gap-1 @if($tab === 'notes') border-primary-500 text-primary-500 @else text-gray-700 @endif">
-                    {{ __('Notes') }}
-                </button>
+                @if(auth()->user()->can('View ticket note') && !auth()->user()->hasRole('Customer'))
+                    <button wire:click="selectTab('notes')"
+                            class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary-500 flex items-center
+                            gap-1 @if($tab === 'notes') border-primary-500 text-primary-500 @else text-gray-700 @endif">
+                        {{ __('Notes') }}
+                    </button>
+                @endif
                 <button wire:click="selectTab('activities')"
                         class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary-500
                         @if($tab === 'activities') border-primary-500 text-primary-500 @else text-gray-700 @endif">
@@ -296,7 +298,7 @@ class="text-danger-500 text-xs hover:text-danger-600 hover:underline">
                     </div>
                 @endforeach
             @endif
-            @if($tab === 'notes')
+            @if(auth()->user()->can('View ticket note') && !auth()->user()->hasRole('Customer') && $tab === 'notes')
                 <form wire:submit.prevent="submitNote" class="pb-5">
                     {{ $this->form }}
                     <button type="submit"
---FILE---
@@ -228,11 +228,13 @@ class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary
                         gap-1 @if($tab === 'comments') border-primary-500 text-primary-500 @else text-gray-700 @endif">
                     {{ __('Comments') }}
                 </button>
-                <button wire:click="selectTab('notes')"
-                        class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary-500 flex items-center
-                        gap-1 @if($tab === 'notes') border-primary-500 text-primary-500 @else text-gray-700 @endif">
-                    {{ __('Notes') }}
-                </button>
+                @if(auth()->user()->can('View ticket note') && !auth()->user()->hasRole('Customer'))
+                    <button wire:click="selectTab('notes')"
+                            class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary-500 flex items-center
+                            gap-1 @if($tab === 'notes') border-primary-500 text-primary-500 @else text-gray-700 @endif">
+                        {{ __('Notes') }}
+                    </button>
+                @endif
                 <button wire:click="selectTab('activities')"
                         class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary-500
                         @if($tab === 'activities') border-primary-500 text-primary-500 @else text-gray-700 @endif">
@@ -296,7 +298,7 @@ class="text-danger-500 text-xs hover:text-danger-600 hover:underline">
                     </div>
                 @endforeach
             @endif
-            @if($tab === 'notes')
+            @if(auth()->user()->can('View ticket note') && !auth()->user()->hasRole('Customer') && $tab === 'notes')
                 <form wire:submit.prevent="submitNote" class="pb-5">
                     {{ $this->form }}
                     <button type="submit"
---FILE---
@@ -29,7 +29,9 @@ public function mount(): void
 
     public static function canView(): bool
     {
-        return auth()->user()->can('List tickets');
+        return auth()->user()
+            && !auth()->user()->hasRole('Customer')
+            && auth()->user()->can('List ticket notes');
     }
 
     protected function isTablePaginationEnabled(): bool
---FILE---
@@ -29,7 +29,9 @@ public function mount(): void
 
     public static function canView(): bool
     {
-        return auth()->user()->can('List tickets');
+        return auth()->user()
+            && !auth()->user()->hasRole('Customer')
+            && auth()->user()->can('List ticket notes');
     }
 
     protected function isTablePaginationEnabled(): bool
---FILE---
@@ -206,6 +206,23 @@ public function submitComment(): void
 
     public function submitNote(): void
     {
+        $user = auth()->user();
+        if ($this->selectedNoteId) {
+            $note = TicketNote::find($this->selectedNoteId);
+            if (
+                !$user ||
+                $user->hasRole('Customer') ||
+                !$user->can('Update ticket note', $note) ||
+                $note?->user_id !== $user->id
+            ) {
+                abort(403);
+            }
+        } else {
+            if (!$user || $user->hasRole('Customer') || !$user->can('Create ticket note')) {
+                abort(403);
+            }
+        }
+
         $data = $this->form->getState();
         if ($this->selectedNoteId) {
             TicketNote::where('id', $this->selectedNoteId)
@@ -245,8 +262,20 @@ public function editComment(int $commentId): void
 
     public function editNote(int $noteId): void
     {
+        $user = auth()->user();
+        $note = $this->record->notes->where('id', $noteId)->first();
+
+        if (
+            !$user ||
+            $user->hasRole('Customer') ||
+            !$user->can('Update ticket note', $note) ||
+            $note?->user_id !== $user->id
+        ) {
+            abort(403);
+        }
+
         $this->form->fill([
-            'note' => $this->record->notes->where('id', $noteId)->first()?->content
+            'note' => $note?->content
         ]);
         $this->selectedNoteId = $noteId;
     }
@@ -274,6 +303,18 @@ public function deleteComment(int $commentId): void
 
     public function deleteNote(int $noteId): void
     {
+        $user = auth()->user();
+        $note = $this->record->notes->where('id', $noteId)->first();
+
+        if (
+            !$user ||
+            $user->hasRole('Customer') ||
+            !$user->can('Delete ticket note', $note) ||
+            $note?->user_id !== $user->id
+        ) {
+            abort(403);
+        }
+
         Notification::make()
             ->warning()
             ->title(__('Delete confirmation'))
---FILE---
@@ -206,6 +206,23 @@ public function submitComment(): void
 
     public function submitNote(): void
     {
+        $user = auth()->user();
+        if ($this->selectedNoteId) {
+            $note = TicketNote::find($this->selectedNoteId);
+            if (
+                !$user ||
+                $user->hasRole('Customer') ||
+                !$user->can('Update ticket note', $note) ||
+                $note?->user_id !== $user->id
+            ) {
+                abort(403);
+            }
+        } else {
+            if (!$user || $user->hasRole('Customer') || !$user->can('Create ticket note')) {
+                abort(403);
+            }
+        }
+
         $data = $this->form->getState();
         if ($this->selectedNoteId) {
             TicketNote::where('id', $this->selectedNoteId)
@@ -245,8 +262,20 @@ public function editComment(int $commentId): void
 
     public function editNote(int $noteId): void
     {
+        $user = auth()->user();
+        $note = $this->record->notes->where('id', $noteId)->first();
+
+        if (
+            !$user ||
+            $user->hasRole('Customer') ||
+            !$user->can('Update ticket note', $note) ||
+            $note?->user_id !== $user->id
+        ) {
+            abort(403);
+        }
+
         $this->form->fill([
-            'note' => $this->record->notes->where('id', $noteId)->first()?->content
+            'note' => $note?->content
         ]);
         $this->selectedNoteId = $noteId;
     }
@@ -274,6 +303,18 @@ public function deleteComment(int $commentId): void
 
     public function deleteNote(int $noteId): void
     {
+        $user = auth()->user();
+        $note = $this->record->notes->where('id', $noteId)->first();
+
+        if (
+            !$user ||
+            $user->hasRole('Customer') ||
+            !$user->can('Delete ticket note', $note) ||
+            $note?->user_id !== $user->id
+        ) {
+            abort(403);
+        }
+
         Notification::make()
             ->warning()
             ->title(__('Delete confirmation'))
---FILE---
@@ -2,6 +2,7 @@
 
 namespace App\Filament\Pages;
 
+use App\Filament\Widgets\ActiveSprints;
 use App\Filament\Widgets\FavoriteProjects;
 use App\Filament\Widgets\LatestActivities;
 use App\Filament\Widgets\LatestComments;
@@ -26,6 +27,7 @@ protected function getColumns(): int | array
     protected function getWidgets(): array
     {
         return [
+            ActiveSprints::class,
             FavoriteProjects::class,
             LatestActivities::class,
             LatestComments::class,
---FILE---
@@ -27,7 +27,7 @@ class ProjectResource extends Resource
 
     protected static ?string $navigationIcon = 'heroicon-o-archive';
 
-    protected static ?int $navigationSort = 1;
+    protected static ?int $navigationSort = 3;
 
     protected static function getNavigationLabel(): string
     {
---FILE---
@@ -0,0 +1,217 @@
+<?php
+
+namespace App\Filament\Resources;
+
+use App\Filament\Resources\SprintResource\Pages;
+use App\Models\Client;
+use App\Models\Sprint;
+use App\Models\Ticket;
+use App\Models\TicketStatus;
+use Filament\Facades\Filament;
+use Filament\Forms;
+use Filament\Resources\Form;
+use Filament\Resources\Resource;
+use Filament\Resources\Table;
+use Filament\Tables;
+use Illuminate\Support\HtmlString;
+
+class SprintResource extends Resource
+{
+    protected static ?string $model = Sprint::class;
+
+    protected static ?string $navigationIcon = 'heroicon-o-fast-forward';
+
+    protected static ?int $navigationSort = 2;
+
+    protected static function getNavigationLabel(): string
+    {
+        return __('Sprints');
+    }
+
+    public static function getPluralLabel(): ?string
+    {
+        return static::getNavigationLabel();
+    }
+
+    protected static function getNavigationGroup(): ?string
+    {
+        return __('Management');
+    }
+
+    public static function form(Form $form): Form
+    {
+        return $form
+            ->schema([
+                Forms\Components\Card::make()
+                    ->schema([
+                        Forms\Components\Grid::make()
+                            ->schema([
+                                Forms\Components\TextInput::make('name')
+                                    ->label(__('Sprint name'))
+                                    ->required()
+                                    ->maxLength(255),
+                                Forms\Components\Select::make('client_id')
+                                    ->label(__('Client'))
+                                    ->searchable()
+                                    ->options(fn() => Client::all()->pluck('name','id')->toArray())
+                                    ->required(),
+                                Forms\Components\DatePicker::make('starts_at')
+                                    ->label(__('Sprint start date'))
+                                    ->reactive()
+                                    ->afterStateUpdated(fn($state, $set) => $set('ends_at', \Carbon\Carbon::parse($state)->addWeek()->subDay()))
+                                    ->required(),
+                                Forms\Components\DatePicker::make('ends_at')
+                                    ->label(__('Sprint end date'))
+                                    ->required(),
+                                Forms\Components\RichEditor::make('description')
+                                    ->label(__('Sprint description'))
+                                    ->columnSpanFull(),
+                                Forms\Components\TextInput::make('tickets_credits')
+                                    ->label(__('Tickets Credits'))
+                                    ->numeric()
+                                    ->disabled()
+                                    ->dehydrate(false),
+                                Forms\Components\TextInput::make('extra_credits')
+                                    ->label(__('Extra Credits'))
+                                    ->numeric()
+                                    ->default(0),
+                                Forms\Components\TextInput::make('total_credits')
+                                    ->label(__('Total Credits'))
+                                    ->numeric()
+                                    ->disabled()
+                                    ->dehydrate(false),
+                                Forms\Components\Toggle::make('billed')
+                                    ->label(__('Billed')),
+                            ])->columns(2)
+                    ])
+            ]);
+    }
+
+    public static function table(Table $table): Table
+    {
+        return $table
+            ->columns([
+                Tables\Columns\TextColumn::make('name')
+                    ->label(__('Sprint name'))
+                    ->sortable()
+                    ->searchable(),
+                Tables\Columns\TextColumn::make('client.name')
+                    ->label(__('Client')),
+                Tables\Columns\TextColumn::make('starts_at')
+                    ->label(__('Sprint start date'))
+                    ->date()
+                    ->sortable(),
+                Tables\Columns\TextColumn::make('ends_at')
+                    ->label(__('Sprint end date'))
+                    ->date()
+                    ->sortable(),
+                Tables\Columns\TextColumn::make('tickets_credits')
+                    ->label(__('Tickets Credits')),
+                Tables\Columns\TextColumn::make('extra_credits')
+                    ->label(__('Extra Credits')),
+                Tables\Columns\TextColumn::make('total_credits')
+                    ->label(__('Total Credits')),
+                Tables\Columns\IconColumn::make('billed')
+                    ->label(__('Billed'))
+                    ->boolean(),
+                Tables\Columns\TextColumn::make('started_at')
+                    ->label(__('Sprint started at'))
+                    ->dateTime(),
+                Tables\Columns\TextColumn::make('ended_at')
+                    ->label(__('Sprint ended at'))
+                    ->dateTime(),
+                Tables\Columns\TextColumn::make('remaining')
+                    ->label(__('Remaining'))
+                    ->suffix(fn($record) => $record->remaining ? ' '. __('days') : ''),
+            ])
+            ->actions([
+                Tables\Actions\Action::make('start')
+                    ->label(__('Start sprint'))
+                    ->visible(fn($record) => !$record->started_at && !$record->ended_at)
+                    ->requiresConfirmation()
+                    ->color('success')
+                    ->button()
+                    ->icon('heroicon-o-play')
+                    ->action(function (Sprint $record) {
+                        $now = now();
+                        Sprint::whereNotNull('started_at')
+                            ->whereNull('ended_at')
+                            ->update(['ended_at' => $now]);
+                        $record->started_at = $now;
+                        $record->save();
+                        Filament::notify('success', __('Sprint started at').' '.$now);
+                    }),
+                Tables\Actions\Action::make('stop')
+                    ->label(__('Stop sprint'))
+                    ->visible(fn($record) => $record->started_at && !$record->ended_at)
+                    ->requiresConfirmation()
+                    ->color('danger')
+                    ->button()
+                    ->icon('heroicon-o-pause')
+                    ->action(function (Sprint $record) {
+                        $now = now();
+                        $record->ended_at = $now;
+                        $record->save();
+                        Filament::notify('success', __('Sprint ended at').' '.$now);
+                    }),
+                Tables\Actions\Action::make('tickets')
+                    ->label(__('Tickets'))
+                    ->color('secondary')
+                    ->icon('heroicon-o-ticket')
+                    ->mountUsing(fn(Forms\ComponentContainer $form, Sprint $record) => $form->fill([
+                        'tickets' => $record->tickets->pluck('id')->toArray()
+                    ]))
+                    ->modalHeading(fn($record) => $record->name.' - '.__('Associated tickets'))
+                    ->form([
+                        Forms\Components\CheckboxList::make('tickets')
+                            ->label(__('Choose tickets to associate to this sprint'))
+                            ->required()
+                            ->options(function (Sprint $record) {
+                                $backlog = TicketStatus::where('name', 'Backlog')->first();
+                                $results = [];
+                                $tickets = Ticket::where('client_id', $record->client_id)
+                                    ->where(function ($query) use ($record, $backlog) {
+                                        $query->where('status_id', $backlog->id)
+                                            ->orWhere('sprint_id', $record->id);
+                                    })->get();
+                                foreach ($tickets as $ticket) {
+                                    $results[$ticket->id] = new HtmlString('<div class="w-full flex justify-between items-center">'
+                                        .'<span>'.$ticket->name.'</span>'
+                                        .($ticket->sprint ? '<span class="text-xs font-medium '.($ticket->sprint_id == $record->id ? 'bg-gray-100 text-gray-600' : 'bg-danger-500 text-white').' px-2 py-1 rounded">'.$ticket->sprint->name.'</span>' : '')
+                                        .'</div>');
+                                }
+                                return $results;
+                            })
+                    ])
+                    ->action(function (Sprint $record, array $data) {
+                        $tickets = $data['tickets'];
+                        Ticket::where('sprint_id', $record->id)->update(['sprint_id' => null]);
+                        $statusSprint = TicketStatus::where('name', 'Sprint')->first();
+                        Ticket::whereIn('id', $tickets)->update(['sprint_id' => $record->id, 'status_id' => $statusSprint->id]);
+                        $record->save();
+                        Filament::notify('success', __('Tickets associated with sprint'));
+                    }),
+                Tables\Actions\EditAction::make(),
+                Tables\Actions\DeleteAction::make(),
+            ])
+            ->bulkActions([
+                Tables\Actions\DeleteBulkAction::make(),
+            ])
+            ->defaultSort('id');
+    }
+
+    public static function getRelations(): array
+    {
+        return [];
+    }
+
+    public static function getPages(): array
+    {
+        return [
+            'index' => Pages\ListSprints::route('/'),
+            'create' => Pages\CreateSprint::route('/create'),
+            'view' => Pages\ViewSprint::route('/{record}'),
+            'edit' => Pages\EditSprint::route('/{record}/edit'),
+        ];
+    }
+}
---FILE---
@@ -0,0 +1,11 @@
+<?php
+
+namespace App\Filament\Resources\SprintResource\Pages;
+
+use App\Filament\Resources\SprintResource;
+use Filament\Resources\Pages\CreateRecord;
+
+class CreateSprint extends CreateRecord
+{
+    protected static string $resource = SprintResource::class;
+}
---FILE---
@@ -0,0 +1,11 @@
+<?php
+
+namespace App\Filament\Resources\SprintResource\Pages;
+
+use App\Filament\Resources\SprintResource;
+use Filament\Resources\Pages\EditRecord;
+
+class EditSprint extends EditRecord
+{
+    protected static string $resource = SprintResource::class;
+}
---FILE---
@@ -0,0 +1,19 @@
+<?php
+
+namespace App\Filament\Resources\SprintResource\Pages;
+
+use App\Filament\Resources\SprintResource;
+use Filament\Pages\Actions;
+use Filament\Resources\Pages\ListRecords;
+
+class ListSprints extends ListRecords
+{
+    protected static string $resource = SprintResource::class;
+
+    protected function getActions(): array
+    {
+        return [
+            Actions\CreateAction::make(),
+        ];
+    }
+}
---FILE---
@@ -0,0 +1,11 @@
+<?php
+
+namespace App\Filament\Resources\SprintResource\Pages;
+
+use App\Filament\Resources\SprintResource;
+use Filament\Resources\Pages\ViewRecord;
+
+class ViewSprint extends ViewRecord
+{
+    protected static string $resource = SprintResource::class;
+}
---FILE---
@@ -0,0 +1,49 @@
+<?php
+
+namespace App\Filament\Widgets;
+
+use App\Models\Sprint;
+use Filament\Tables;
+use Filament\Widgets\TableWidget as BaseWidget;
+use Illuminate\Database\Eloquent\Builder;
+
+class ActiveSprints extends BaseWidget
+{
+    protected static ?int $sort = 1;
+    protected int|string|array $columnSpan = [
+        'sm' => 1,
+        'md' => 6,
+        'lg' => 3,
+    ];
+
+    public function mount(): void
+    {
+        self::$heading = __('Active sprints');
+    }
+
+    public static function canView(): bool
+    {
+        return auth()->user()->can('List sprints');
+    }
+
+    protected function isTablePaginationEnabled(): bool
+    {
+        return false;
+    }
+
+    protected function getTableQuery(): Builder
+    {
+        return Sprint::query()
+            ->whereDate('starts_at', '<=', now())
+            ->whereDate('ends_at', '>=', now());
+    }
+
+    protected function getTableColumns(): array
+    {
+        return [
+            Tables\Columns\TextColumn::make('name')->label(__('Sprint name')),
+            Tables\Columns\TextColumn::make('client.name')->label(__('Client')),
+            Tables\Columns\TextColumn::make('ends_at')->label(__('Sprint end date'))->date(),
+        ];
+    }
+}
---FILE---
@@ -15,36 +15,38 @@ class Sprint extends Model
     use HasFactory, SoftDeletes;
 
     protected $fillable = [
-        'name', 'starts_at', 'ends_at', 'description',
-        'project_id', 'started_at', 'ended_at'
+        'name',
+        'starts_at',
+        'ends_at',
+        'description',
+        'client_id',
+        'tickets_credits',
+        'extra_credits',
+        'total_credits',
+        'billed',
+        'started_at',
+        'ended_at',
     ];
 
     protected $casts = [
         'starts_at' => 'date',
         'ends_at' => 'date',
         'started_at' => 'datetime',
         'ended_at' => 'datetime',
+        'billed' => 'boolean',
     ];
 
-    public static function boot()
+    protected static function booted()
     {
-        parent::boot();
-
-        static::created(function (Sprint $item) {
-            $epic = Epic::create([
-                'name' => $item->name,
-                'starts_at' => $item->starts_at,
-                'ends_at' => $item->ends_at,
-                'project_id' => $item->project_id
-            ]);
-            $item->epic_id = $epic->id;
-            $item->save();
+        static::saving(function (Sprint $item) {
+            $item->tickets_credits = $item->tickets()->sum('credits');
+            $item->total_credits = ($item->tickets_credits ?? 0) + ($item->extra_credits ?? 0);
         });
     }
 
-    public function project(): BelongsTo
+    public function client(): BelongsTo
     {
-        return $this->belongsTo(Project::class, 'project_id', 'id');
+        return $this->belongsTo(Client::class, 'client_id', 'id');
     }
 
     public function tickets(): HasMany
---FILE---
@@ -30,12 +30,7 @@ public function viewAny(User $user)
      */
     public function view(User $user, Sprint $sprint)
     {
-        return $user->can('View sprint')
-            && (
-                $sprint->project->owner_id === $user->id
-                ||
-                $sprint->project->users()->where('users.id', $user->id)->count()
-            );
+        return $user->can('View sprint');
     }
 
     /**
@@ -58,14 +53,7 @@ public function create(User $user)
      */
     public function update(User $user, Sprint $sprint)
     {
-        return $user->can('Update sprint')
-            && (
-                $sprint->project->owner_id === $user->id
-                ||
-                $sprint->project->users()->where('users.id', $user->id)
-                    ->where('role', config('system.projects.affectations.roles.can_manage'))
-                    ->count()
-            );
+        return $user->can('Update sprint');
     }
 
     /**
---FILE---
@@ -0,0 +1,30 @@
+<?php
+
+use Illuminate\Database\Migrations\Migration;
+use Illuminate\Database\Schema\Blueprint;
+use Illuminate\Support\Facades\Schema;
+
+return new class extends Migration {
+    public function up()
+    {
+        Schema::table('sprints', function (Blueprint $table) {
+            if (Schema::hasColumn('sprints', 'project_id')) {
+                $table->dropForeign(['project_id']);
+                $table->dropColumn('project_id');
+            }
+            $table->foreignId('client_id')->nullable()->constrained('clients');
+            $table->integer('tickets_credits')->nullable();
+            $table->integer('extra_credits')->default(0);
+            $table->integer('total_credits')->nullable();
+            $table->boolean('billed')->default(false);
+        });
+    }
+
+    public function down()
+    {
+        Schema::table('sprints', function (Blueprint $table) {
+            $table->dropColumn(['client_id','tickets_credits','extra_credits','total_credits','billed']);
+            $table->foreignId('project_id')->constrained('projects');
+        });
+    }
+};
---FILE---
@@ -70,7 +70,7 @@ public static function form(Form $form): Form
                                     ->label(__('Tickets Credits'))
                                     ->numeric()
                                     ->disabled()
-                                    ->dehydrate(false),
+                                    ->dehydrated(false),
                                 Forms\Components\TextInput::make('extra_credits')
                                     ->label(__('Extra Credits'))
                                     ->numeric()
@@ -79,7 +79,7 @@ public static function form(Form $form): Form
                                     ->label(__('Total Credits'))
                                     ->numeric()
                                     ->disabled()
-                                    ->dehydrate(false),
+                                    ->dehydrated(false),
                                 Forms\Components\Toggle::make('billed')
                                     ->label(__('Billed')),
                             ])->columns(2)
---FILE---
@@ -21,7 +21,7 @@ public function executionOrder()
             'starts_at' => '2025-06-01',
             'ends_at' => '2025-06-30',
             'description' => '<p>Test example #1</p>',
-            'project_id' => 1,
+            'client_id' => 2,
         ],
     ];
 
---FILE---
@@ -29,6 +29,7 @@ public function executionOrder()
             'priority_id' => 2,
             'estimation' => '04:30:00',
             'credits' => 1,
+            'client_id' => 2,
         ],
         [
             'name' => 'Ticket Example #2',
@@ -41,9 +42,9 @@ public function executionOrder()
             'type_id' => 2,
             'order' => 1,
             'priority_id' => 2,
-            'estimation' => '04:30:00',
-            'credits' => 1,
-            'sprint_id' => 1,
+            'estimation' => '08:00:00',
+            'credits' => 2,
+            'client_id' => 2,
         ],
         [
             'name' => 'Ticket Example #3',
@@ -58,6 +59,7 @@ public function executionOrder()
             'priority_id' => 2,
             'estimation' => '04:30:00',
             'credits' => 1,
+            'client_id' => 1,
         ],
     ];
 
---FILE---
@@ -2,6 +2,7 @@
 
 namespace App\Filament\Pages;
 
+use App\Filament\Widgets\ActiveSprints;
 use App\Filament\Widgets\FavoriteProjects;
 use App\Filament\Widgets\LatestActivities;
 use App\Filament\Widgets\LatestComments;
@@ -26,6 +27,7 @@ protected function getColumns(): int | array
     protected function getWidgets(): array
     {
         return [
+            ActiveSprints::class,
             FavoriteProjects::class,
             LatestActivities::class,
             LatestComments::class,
---FILE---
@@ -27,7 +27,7 @@ class ProjectResource extends Resource
 
     protected static ?string $navigationIcon = 'heroicon-o-archive';
 
-    protected static ?int $navigationSort = 1;
+    protected static ?int $navigationSort = 3;
 
     protected static function getNavigationLabel(): string
     {
---FILE---
@@ -0,0 +1,217 @@
+<?php
+
+namespace App\Filament\Resources;
+
+use App\Filament\Resources\SprintResource\Pages;
+use App\Models\Client;
+use App\Models\Sprint;
+use App\Models\Ticket;
+use App\Models\TicketStatus;
+use Filament\Facades\Filament;
+use Filament\Forms;
+use Filament\Resources\Form;
+use Filament\Resources\Resource;
+use Filament\Resources\Table;
+use Filament\Tables;
+use Illuminate\Support\HtmlString;
+
+class SprintResource extends Resource
+{
+    protected static ?string $model = Sprint::class;
+
+    protected static ?string $navigationIcon = 'heroicon-o-fast-forward';
+
+    protected static ?int $navigationSort = 2;
+
+    protected static function getNavigationLabel(): string
+    {
+        return __('Sprints');
+    }
+
+    public static function getPluralLabel(): ?string
+    {
+        return static::getNavigationLabel();
+    }
+
+    protected static function getNavigationGroup(): ?string
+    {
+        return __('Management');
+    }
+
+    public static function form(Form $form): Form
+    {
+        return $form
+            ->schema([
+                Forms\Components\Card::make()
+                    ->schema([
+                        Forms\Components\Grid::make()
+                            ->schema([
+                                Forms\Components\TextInput::make('name')
+                                    ->label(__('Sprint name'))
+                                    ->required()
+                                    ->maxLength(255),
+                                Forms\Components\Select::make('client_id')
+                                    ->label(__('Client'))
+                                    ->searchable()
+                                    ->options(fn() => Client::all()->pluck('name','id')->toArray())
+                                    ->required(),
+                                Forms\Components\DatePicker::make('starts_at')
+                                    ->label(__('Sprint start date'))
+                                    ->reactive()
+                                    ->afterStateUpdated(fn($state, $set) => $set('ends_at', \Carbon\Carbon::parse($state)->addWeek()->subDay()))
+                                    ->required(),
+                                Forms\Components\DatePicker::make('ends_at')
+                                    ->label(__('Sprint end date'))
+                                    ->required(),
+                                Forms\Components\RichEditor::make('description')
+                                    ->label(__('Sprint description'))
+                                    ->columnSpanFull(),
+                                Forms\Components\TextInput::make('tickets_credits')
+                                    ->label(__('Tickets Credits'))
+                                    ->numeric()
+                                    ->disabled()
+                                    ->dehydrated(false),
+                                Forms\Components\TextInput::make('extra_credits')
+                                    ->label(__('Extra Credits'))
+                                    ->numeric()
+                                    ->default(0),
+                                Forms\Components\TextInput::make('total_credits')
+                                    ->label(__('Total Credits'))
+                                    ->numeric()
+                                    ->disabled()
+                                    ->dehydrated(false),
+                                Forms\Components\Toggle::make('billed')
+                                    ->label(__('Billed')),
+                            ])->columns(2)
+                    ])
+            ]);
+    }
+
+    public static function table(Table $table): Table
+    {
+        return $table
+            ->columns([
+                Tables\Columns\TextColumn::make('name')
+                    ->label(__('Sprint name'))
+                    ->sortable()
+                    ->searchable(),
+                Tables\Columns\TextColumn::make('client.name')
+                    ->label(__('Client')),
+                Tables\Columns\TextColumn::make('starts_at')
+                    ->label(__('Sprint start date'))
+                    ->date()
+                    ->sortable(),
+                Tables\Columns\TextColumn::make('ends_at')
+                    ->label(__('Sprint end date'))
+                    ->date()
+                    ->sortable(),
+                Tables\Columns\TextColumn::make('tickets_credits')
+                    ->label(__('Tickets Credits')),
+                Tables\Columns\TextColumn::make('extra_credits')
+                    ->label(__('Extra Credits')),
+                Tables\Columns\TextColumn::make('total_credits')
+                    ->label(__('Total Credits')),
+                Tables\Columns\IconColumn::make('billed')
+                    ->label(__('Billed'))
+                    ->boolean(),
+                Tables\Columns\TextColumn::make('started_at')
+                    ->label(__('Sprint started at'))
+                    ->dateTime(),
+                Tables\Columns\TextColumn::make('ended_at')
+                    ->label(__('Sprint ended at'))
+                    ->dateTime(),
+                Tables\Columns\TextColumn::make('remaining')
+                    ->label(__('Remaining'))
+                    ->suffix(fn($record) => $record->remaining ? ' '. __('days') : ''),
+            ])
+            ->actions([
+                Tables\Actions\Action::make('start')
+                    ->label(__('Start sprint'))
+                    ->visible(fn($record) => !$record->started_at && !$record->ended_at)
+                    ->requiresConfirmation()
+                    ->color('success')
+                    ->button()
+                    ->icon('heroicon-o-play')
+                    ->action(function (Sprint $record) {
+                        $now = now();
+                        Sprint::whereNotNull('started_at')
+                            ->whereNull('ended_at')
+                            ->update(['ended_at' => $now]);
+                        $record->started_at = $now;
+                        $record->save();
+                        Filament::notify('success', __('Sprint started at').' '.$now);
+                    }),
+                Tables\Actions\Action::make('stop')
+                    ->label(__('Stop sprint'))
+                    ->visible(fn($record) => $record->started_at && !$record->ended_at)
+                    ->requiresConfirmation()
+                    ->color('danger')
+                    ->button()
+                    ->icon('heroicon-o-pause')
+                    ->action(function (Sprint $record) {
+                        $now = now();
+                        $record->ended_at = $now;
+                        $record->save();
+                        Filament::notify('success', __('Sprint ended at').' '.$now);
+                    }),
+                Tables\Actions\Action::make('tickets')
+                    ->label(__('Tickets'))
+                    ->color('secondary')
+                    ->icon('heroicon-o-ticket')
+                    ->mountUsing(fn(Forms\ComponentContainer $form, Sprint $record) => $form->fill([
+                        'tickets' => $record->tickets->pluck('id')->toArray()
+                    ]))
+                    ->modalHeading(fn($record) => $record->name.' - '.__('Associated tickets'))
+                    ->form([
+                        Forms\Components\CheckboxList::make('tickets')
+                            ->label(__('Choose tickets to associate to this sprint'))
+                            ->required()
+                            ->options(function (Sprint $record) {
+                                $backlog = TicketStatus::where('name', 'Backlog')->first();
+                                $results = [];
+                                $tickets = Ticket::where('client_id', $record->client_id)
+                                    ->where(function ($query) use ($record, $backlog) {
+                                        $query->where('status_id', $backlog->id)
+                                            ->orWhere('sprint_id', $record->id);
+                                    })->get();
+                                foreach ($tickets as $ticket) {
+                                    $results[$ticket->id] = new HtmlString('<div class="w-full flex justify-between items-center">'
+                                        .'<span>'.$ticket->name.'</span>'
+                                        .($ticket->sprint ? '<span class="text-xs font-medium '.($ticket->sprint_id == $record->id ? 'bg-gray-100 text-gray-600' : 'bg-danger-500 text-white').' px-2 py-1 rounded">'.$ticket->sprint->name.'</span>' : '')
+                                        .'</div>');
+                                }
+                                return $results;
+                            })
+                    ])
+                    ->action(function (Sprint $record, array $data) {
+                        $tickets = $data['tickets'];
+                        Ticket::where('sprint_id', $record->id)->update(['sprint_id' => null]);
+                        $statusSprint = TicketStatus::where('name', 'Sprint')->first();
+                        Ticket::whereIn('id', $tickets)->update(['sprint_id' => $record->id, 'status_id' => $statusSprint->id]);
+                        $record->save();
+                        Filament::notify('success', __('Tickets associated with sprint'));
+                    }),
+                Tables\Actions\EditAction::make(),
+                Tables\Actions\DeleteAction::make(),
+            ])
+            ->bulkActions([
+                Tables\Actions\DeleteBulkAction::make(),
+            ])
+            ->defaultSort('id');
+    }
+
+    public static function getRelations(): array
+    {
+        return [];
+    }
+
+    public static function getPages(): array
+    {
+        return [
+            'index' => Pages\ListSprints::route('/'),
+            'create' => Pages\CreateSprint::route('/create'),
+            'view' => Pages\ViewSprint::route('/{record}'),
+            'edit' => Pages\EditSprint::route('/{record}/edit'),
+        ];
+    }
+}
---FILE---
@@ -0,0 +1,11 @@
+<?php
+
+namespace App\Filament\Resources\SprintResource\Pages;
+
+use App\Filament\Resources\SprintResource;
+use Filament\Resources\Pages\CreateRecord;
+
+class CreateSprint extends CreateRecord
+{
+    protected static string $resource = SprintResource::class;
+}
---FILE---
@@ -0,0 +1,11 @@
+<?php
+
+namespace App\Filament\Resources\SprintResource\Pages;
+
+use App\Filament\Resources\SprintResource;
+use Filament\Resources\Pages\EditRecord;
+
+class EditSprint extends EditRecord
+{
+    protected static string $resource = SprintResource::class;
+}
---FILE---
@@ -0,0 +1,19 @@
+<?php
+
+namespace App\Filament\Resources\SprintResource\Pages;
+
+use App\Filament\Resources\SprintResource;
+use Filament\Pages\Actions;
+use Filament\Resources\Pages\ListRecords;
+
+class ListSprints extends ListRecords
+{
+    protected static string $resource = SprintResource::class;
+
+    protected function getActions(): array
+    {
+        return [
+            Actions\CreateAction::make(),
+        ];
+    }
+}
---FILE---
@@ -0,0 +1,11 @@
+<?php
+
+namespace App\Filament\Resources\SprintResource\Pages;
+
+use App\Filament\Resources\SprintResource;
+use Filament\Resources\Pages\ViewRecord;
+
+class ViewSprint extends ViewRecord
+{
+    protected static string $resource = SprintResource::class;
+}
---FILE---
@@ -0,0 +1,49 @@
+<?php
+
+namespace App\Filament\Widgets;
+
+use App\Models\Sprint;
+use Filament\Tables;
+use Filament\Widgets\TableWidget as BaseWidget;
+use Illuminate\Database\Eloquent\Builder;
+
+class ActiveSprints extends BaseWidget
+{
+    protected static ?int $sort = 1;
+    protected int|string|array $columnSpan = [
+        'sm' => 1,
+        'md' => 6,
+        'lg' => 3,
+    ];
+
+    public function mount(): void
+    {
+        self::$heading = __('Active sprints');
+    }
+
+    public static function canView(): bool
+    {
+        return auth()->user()->can('List sprints');
+    }
+
+    protected function isTablePaginationEnabled(): bool
+    {
+        return false;
+    }
+
+    protected function getTableQuery(): Builder
+    {
+        return Sprint::query()
+            ->whereDate('starts_at', '<=', now())
+            ->whereDate('ends_at', '>=', now());
+    }
+
+    protected function getTableColumns(): array
+    {
+        return [
+            Tables\Columns\TextColumn::make('name')->label(__('Sprint name')),
+            Tables\Columns\TextColumn::make('client.name')->label(__('Client')),
+            Tables\Columns\TextColumn::make('ends_at')->label(__('Sprint end date'))->date(),
+        ];
+    }
+}
---FILE---
@@ -15,36 +15,38 @@ class Sprint extends Model
     use HasFactory, SoftDeletes;
 
     protected $fillable = [
-        'name', 'starts_at', 'ends_at', 'description',
-        'project_id', 'started_at', 'ended_at'
+        'name',
+        'starts_at',
+        'ends_at',
+        'description',
+        'client_id',
+        'tickets_credits',
+        'extra_credits',
+        'total_credits',
+        'billed',
+        'started_at',
+        'ended_at',
     ];
 
     protected $casts = [
         'starts_at' => 'date',
         'ends_at' => 'date',
         'started_at' => 'datetime',
         'ended_at' => 'datetime',
+        'billed' => 'boolean',
     ];
 
-    public static function boot()
+    protected static function booted()
     {
-        parent::boot();
-
-        static::created(function (Sprint $item) {
-            $epic = Epic::create([
-                'name' => $item->name,
-                'starts_at' => $item->starts_at,
-                'ends_at' => $item->ends_at,
-                'project_id' => $item->project_id
-            ]);
-            $item->epic_id = $epic->id;
-            $item->save();
+        static::saving(function (Sprint $item) {
+            $item->tickets_credits = $item->tickets()->sum('credits');
+            $item->total_credits = ($item->tickets_credits ?? 0) + ($item->extra_credits ?? 0);
         });
     }
 
-    public function project(): BelongsTo
+    public function client(): BelongsTo
     {
-        return $this->belongsTo(Project::class, 'project_id', 'id');
+        return $this->belongsTo(Client::class, 'client_id', 'id');
     }
 
     public function tickets(): HasMany
---FILE---
@@ -30,12 +30,7 @@ public function viewAny(User $user)
      */
     public function view(User $user, Sprint $sprint)
     {
-        return $user->can('View sprint')
-            && (
-                $sprint->project->owner_id === $user->id
-                ||
-                $sprint->project->users()->where('users.id', $user->id)->count()
-            );
+        return $user->can('View sprint');
     }
 
     /**
@@ -58,14 +53,7 @@ public function create(User $user)
      */
     public function update(User $user, Sprint $sprint)
     {
-        return $user->can('Update sprint')
-            && (
-                $sprint->project->owner_id === $user->id
-                ||
-                $sprint->project->users()->where('users.id', $user->id)
-                    ->where('role', config('system.projects.affectations.roles.can_manage'))
-                    ->count()
-            );
+        return $user->can('Update sprint');
     }
 
     /**
---FILE---
@@ -0,0 +1,30 @@
+<?php
+
+use Illuminate\Database\Migrations\Migration;
+use Illuminate\Database\Schema\Blueprint;
+use Illuminate\Support\Facades\Schema;
+
+return new class extends Migration {
+    public function up()
+    {
+        Schema::table('sprints', function (Blueprint $table) {
+            if (Schema::hasColumn('sprints', 'project_id')) {
+                $table->dropForeign(['project_id']);
+                $table->dropColumn('project_id');
+            }
+            $table->foreignId('client_id')->nullable()->constrained('clients');
+            $table->integer('tickets_credits')->nullable();
+            $table->integer('extra_credits')->default(0);
+            $table->integer('total_credits')->nullable();
+            $table->boolean('billed')->default(false);
+        });
+    }
+
+    public function down()
+    {
+        Schema::table('sprints', function (Blueprint $table) {
+            $table->dropColumn(['client_id','tickets_credits','extra_credits','total_credits','billed']);
+            $table->foreignId('project_id')->constrained('projects');
+        });
+    }
+};
---FILE---
@@ -21,7 +21,7 @@ public function executionOrder()
             'starts_at' => '2025-06-01',
             'ends_at' => '2025-06-30',
             'description' => '<p>Test example #1</p>',
-            'project_id' => 1,
+            'client_id' => 2,
         ],
     ];
 
---FILE---
@@ -29,6 +29,7 @@ public function executionOrder()
             'priority_id' => 2,
             'estimation' => '04:30:00',
             'credits' => 1,
+            'client_id' => 2,
         ],
         [
             'name' => 'Ticket Example #2',
@@ -41,9 +42,9 @@ public function executionOrder()
             'type_id' => 2,
             'order' => 1,
             'priority_id' => 2,
-            'estimation' => '04:30:00',
-            'credits' => 1,
-            'sprint_id' => 1,
+            'estimation' => '08:00:00',
+            'credits' => 2,
+            'client_id' => 2,
         ],
         [
             'name' => 'Ticket Example #3',
@@ -58,6 +59,7 @@ public function executionOrder()
             'priority_id' => 2,
             'estimation' => '04:30:00',
             'credits' => 1,
+            'client_id' => 1,
         ],
     ];
 
---FILE---
@@ -2,6 +2,7 @@
 
 namespace App\Filament\Pages;
 
+use App\Filament\Widgets\ActiveSprints;
 use App\Filament\Widgets\FavoriteProjects;
 use App\Filament\Widgets\LatestActivities;
 use App\Filament\Widgets\LatestComments;
@@ -26,6 +27,7 @@ protected function getColumns(): int | array
     protected function getWidgets(): array
     {
         return [
+            ActiveSprints::class,
             FavoriteProjects::class,
             LatestActivities::class,
             LatestComments::class,
---FILE---
@@ -27,7 +27,7 @@ class ProjectResource extends Resource
 
     protected static ?string $navigationIcon = 'heroicon-o-archive';
 
-    protected static ?int $navigationSort = 1;
+    protected static ?int $navigationSort = 3;
 
     protected static function getNavigationLabel(): string
     {
@@ -274,7 +274,6 @@ class="w-8 h-8 bg-cover bg-center bg-no-repeat"></div>
     public static function getRelations(): array
     {
         return [
-            RelationManagers\SprintsRelationManager::class,
             RelationManagers\UsersRelationManager::class,
             RelationManagers\StatusesRelationManager::class,
         ];
---FILE---
@@ -1,247 +0,0 @@
-<?php
-
-namespace App\Filament\Resources\ProjectResource\RelationManagers;
-
-use App\Models\Sprint;
-use App\Models\Ticket;
-use Carbon\Carbon;
-use Closure;
-use Filament\Facades\Filament;
-use Filament\Forms;
-use Filament\Notifications\Actions\Action;
-use Filament\Notifications\Notification;
-use Filament\Resources\Form;
-use Filament\Resources\RelationManagers\RelationManager;
-use Filament\Resources\Table;
-use Filament\Tables;
-use Illuminate\Database\Eloquent\Model;
-use Illuminate\Support\HtmlString;
-
-class SprintsRelationManager extends RelationManager
-{
-    protected static string $relationship = 'sprints';
-
-    protected static ?string $recordTitleAttribute = 'name';
-
-    public static function canViewForRecord(Model $ownerRecord): bool
-    {
-        return $ownerRecord->type === 'scrum';
-    }
-
-    public static function form(Form $form): Form
-    {
-        return $form
-            ->schema([
-                Forms\Components\Grid::make()
-                    ->columns(1)
-                    ->visible(fn($record) => !$record)
-                    ->extraAttributes([
-                        'class' => 'text-danger-500 text-xs'
-                    ])
-                    ->schema([
-                        Forms\Components\Placeholder::make('information')
-                            ->disableLabel()
-                            ->content(new HtmlString(
-                                '<span class="font-medium">' . __('Important:') . '</span>' . ' ' .
-                                __('The creation of a new Sprint will create a linked Epic into to the Road Map')
-                            ))
-                    ]),
-
-                Forms\Components\Grid::make()
-                    ->schema([
-                        Forms\Components\TextInput::make('name')
-                            ->label(__('Sprint name'))
-                            ->maxLength(255)
-                            ->columnSpan(2)
-                            ->required(),
-
-                        Forms\Components\DatePicker::make('starts_at')
-                            ->label(__('Sprint start date'))
-                            ->reactive()
-                            ->afterStateUpdated(fn($state, Closure $set) => $set('ends_at', Carbon::parse($state)->addWeek()->subDay()))
-                            ->beforeOrEqual(fn(Closure $get) => $get('ends_at'))
-                            ->required(),
-
-                        Forms\Components\DatePicker::make('ends_at')
-                            ->label(__('Sprint end date'))
-                            ->reactive()
-                            ->afterOrEqual(fn(Closure $get) => $get('starts_at'))
-                            ->required(),
-
-                        Forms\Components\RichEditor::make('description')
-                            ->label(__('Sprint description'))
-                            ->columnSpan(2),
-                    ]),
-            ]);
-    }
-
-    public static function table(Table $table): Table
-    {
-        return $table
-            ->columns([
-                Tables\Columns\TextColumn::make('name')
-                    ->label(__('Sprint name'))
-                    ->sortable()
-                    ->searchable(),
-
-                Tables\Columns\TextColumn::make('starts_at')
-                    ->label(__('Sprint start date'))
-                    ->date()
-                    ->sortable()
-                    ->searchable(),
-
-                Tables\Columns\TextColumn::make('ends_at')
-                    ->label(__('Sprint end date'))
-                    ->date()
-                    ->sortable()
-                    ->searchable(),
-
-                Tables\Columns\TextColumn::make('started_at')
-                    ->label(__('Sprint started at'))
-                    ->dateTime()
-                    ->sortable()
-                    ->searchable(),
-
-                Tables\Columns\TextColumn::make('ended_at')
-                    ->label(__('Sprint ended at'))
-                    ->dateTime()
-                    ->sortable()
-                    ->searchable(),
-
-                Tables\Columns\TextColumn::make('remaining')
-                    ->label(__('Remaining'))
-                    ->suffix(fn($record) => $record->remaining ? (' ' . __('days')) : '')
-                    ->sortable()
-                    ->searchable(),
-
-                Tables\Columns\TagsColumn::make('tickets.name')
-                    ->label(__('Tickets'))
-                    ->searchable()
-                    ->sortable()
-                    ->limit()
-            ])
-            ->filters([
-                //
-            ])
-            ->headerActions([
-                Tables\Actions\CreateAction::make(),
-            ])
-            ->actions([
-                Tables\Actions\Action::make('start')
-                    ->label(__('Start sprint'))
-                    ->visible(fn($record) => !$record->started_at && !$record->ended_at)
-                    ->requiresConfirmation()
-                    ->color('success')
-                    ->button()
-                    ->icon('heroicon-o-play')
-                    ->action(function ($record) {
-                        $now = now();
-                        Sprint::where('project_id', $record->project_id)
-                            ->where('id', '<>', $record->id)
-                            ->whereNotNull('started_at')
-                            ->whereNull('ended_at')
-                            ->update(['ended_at' => $now]);
-                        $record->started_at = $now;
-                        $record->save();
-                        Notification::make('sprint_started')
-                            ->success()
-                            ->body(__('Sprint started at') . ' ' . $now)
-                            ->actions([
-                                Action::make('board')
-                                    ->color('secondary')
-                                    ->button()
-                                    ->label(
-                                        fn ()
-                                        => ($record->project->type === 'scrum' ? __('Scrum board') : __('Kanban board'))
-                                    )
-                                    ->url(function () use ($record) {
-                                        if ($record->project->type === 'scrum') {
-                                            return route('filament.pages.scrum/{project}', ['project' => $record->project->id]);
-                                        } else {
-                                            return route('filament.pages.kanban/{project}', ['project' => $record->project->id]);
-                                        }
-                                    }),
-                            ])
-                            ->send();
-                    }),
-
-                Tables\Actions\Action::make('stop')
-                    ->label(__('Stop sprint'))
-                    ->visible(fn($record) => $record->started_at && !$record->ended_at)
-                    ->requiresConfirmation()
-                    ->color('danger')
-                    ->button()
-                    ->icon('heroicon-o-pause')
-                    ->action(function ($record) {
-                        $now = now();
-                        $record->ended_at = $now;
-                        $record->save();
-
-                        Notification::make('sprint_started')
-                            ->success()
-                            ->body(__('Sprint ended at') . ' ' . $now)
-                            ->send();
-                    }),
-
-                Tables\Actions\Action::make('tickets')
-                    ->label(__('Tickets'))
-                    ->color('secondary')
-                    ->icon('heroicon-o-ticket')
-                    ->mountUsing(fn(Forms\ComponentContainer $form, Sprint $record) => $form->fill([
-                        'tickets' => $record->tickets->pluck('id')->toArray()
-                    ]))
-                    ->modalHeading(fn($record) => $record->name . ' - ' . __('Associated tickets'))
-                    ->form([
-                        Forms\Components\Placeholder::make('info')
-                            ->disableLabel()
-                            ->extraAttributes([
-                                'class' => 'text-danger-500 text-xs'
-                            ])
-                            ->content(
-                                __('If a ticket is already associated with an other sprint, it will be migrated to this sprint')
-                            ),
-
-                        Forms\Components\CheckboxList::make('tickets')
-                            ->label(__('Choose tickets to associate to this sprint'))
-                            ->required()
-                            ->extraAttributes([
-                                'class' => 'sprint-checkboxes'
-                            ])
-                            ->options(
-                                function ($record) {
-                                    $results = [];
-                                    foreach ($record->project->tickets as $ticket) {
-                                        $results[$ticket->id] = new HtmlString(
-                                            '<div class="w-full flex justify-between items-center">'
-                                            . '<span>' . $ticket->name . '</span>'
-                                            . ($ticket->sprint ? '<span class="text-xs font-medium '
-                                                . ($ticket->sprint_id == $record->id ? 'bg-gray-100 text-gray-600' : 'bg-danger-500 text-white')
-                                                . ' px-2 py-1 rounded">' . $ticket->sprint->name . '</span>' : '')
-                                            . '</div>'
-                                        );
-                                    }
-                                    return $results;
-                                }
-                            )
-                    ])
-                    ->action(function (Sprint $record, array $data): void {
-                        $tickets = $data['tickets'];
-                        Ticket::where('sprint_id', $record->id)->update(['sprint_id' => null]);
-                        Ticket::whereIn('id', $tickets)->update(['sprint_id' => $record->id]);
-                        Filament::notify('success', __('Tickets associated with sprint'));
-                    }),
-
-                Tables\Actions\EditAction::make(),
-                Tables\Actions\DeleteAction::make(),
-            ])
-            ->bulkActions([
-                Tables\Actions\DeleteBulkAction::make(),
-            ])
-            ->defaultSort('id');
-    }
-
-    protected function canAttach(): bool
-    {
-        return false;
-    }
-}
---FILE---
@@ -0,0 +1,217 @@
+<?php
+
+namespace App\Filament\Resources;
+
+use App\Filament\Resources\SprintResource\Pages;
+use App\Models\Client;
+use App\Models\Sprint;
+use App\Models\Ticket;
+use App\Models\TicketStatus;
+use Filament\Facades\Filament;
+use Filament\Forms;
+use Filament\Resources\Form;
+use Filament\Resources\Resource;
+use Filament\Resources\Table;
+use Filament\Tables;
+use Illuminate\Support\HtmlString;
+
+class SprintResource extends Resource
+{
+    protected static ?string $model = Sprint::class;
+
+    protected static ?string $navigationIcon = 'heroicon-o-fast-forward';
+
+    protected static ?int $navigationSort = 2;
+
+    protected static function getNavigationLabel(): string
+    {
+        return __('Sprints');
+    }
+
+    public static function getPluralLabel(): ?string
+    {
+        return static::getNavigationLabel();
+    }
+
+    protected static function getNavigationGroup(): ?string
+    {
+        return __('Management');
+    }
+
+    public static function form(Form $form): Form
+    {
+        return $form
+            ->schema([
+                Forms\Components\Card::make()
+                    ->schema([
+                        Forms\Components\Grid::make()
+                            ->schema([
+                                Forms\Components\TextInput::make('name')
+                                    ->label(__('Sprint name'))
+                                    ->required()
+                                    ->maxLength(255),
+                                Forms\Components\Select::make('client_id')
+                                    ->label(__('Client'))
+                                    ->searchable()
+                                    ->options(fn() => Client::all()->pluck('name','id')->toArray())
+                                    ->required(),
+                                Forms\Components\DatePicker::make('starts_at')
+                                    ->label(__('Sprint start date'))
+                                    ->reactive()
+                                    ->afterStateUpdated(fn($state, $set) => $set('ends_at', \Carbon\Carbon::parse($state)->addWeek()->subDay()))
+                                    ->required(),
+                                Forms\Components\DatePicker::make('ends_at')
+                                    ->label(__('Sprint end date'))
+                                    ->required(),
+                                Forms\Components\RichEditor::make('description')
+                                    ->label(__('Sprint description'))
+                                    ->columnSpanFull(),
+                                Forms\Components\TextInput::make('tickets_credits')
+                                    ->label(__('Tickets Credits'))
+                                    ->numeric()
+                                    ->disabled()
+                                    ->dehydrated(false),
+                                Forms\Components\TextInput::make('extra_credits')
+                                    ->label(__('Extra Credits'))
+                                    ->numeric()
+                                    ->default(0),
+                                Forms\Components\TextInput::make('total_credits')
+                                    ->label(__('Total Credits'))
+                                    ->numeric()
+                                    ->disabled()
+                                    ->dehydrated(false),
+                                Forms\Components\Toggle::make('billed')
+                                    ->label(__('Billed')),
+                            ])->columns(2)
+                    ])
+            ]);
+    }
+
+    public static function table(Table $table): Table
+    {
+        return $table
+            ->columns([
+                Tables\Columns\TextColumn::make('name')
+                    ->label(__('Sprint name'))
+                    ->sortable()
+                    ->searchable(),
+                Tables\Columns\TextColumn::make('client.name')
+                    ->label(__('Client')),
+                Tables\Columns\TextColumn::make('starts_at')
+                    ->label(__('Sprint start date'))
+                    ->date()
+                    ->sortable(),
+                Tables\Columns\TextColumn::make('ends_at')
+                    ->label(__('Sprint end date'))
+                    ->date()
+                    ->sortable(),
+                Tables\Columns\TextColumn::make('tickets_credits')
+                    ->label(__('Tickets Credits')),
+                Tables\Columns\TextColumn::make('extra_credits')
+                    ->label(__('Extra Credits')),
+                Tables\Columns\TextColumn::make('total_credits')
+                    ->label(__('Total Credits')),
+                Tables\Columns\IconColumn::make('billed')
+                    ->label(__('Billed'))
+                    ->boolean(),
+                Tables\Columns\TextColumn::make('started_at')
+                    ->label(__('Sprint started at'))
+                    ->dateTime(),
+                Tables\Columns\TextColumn::make('ended_at')
+                    ->label(__('Sprint ended at'))
+                    ->dateTime(),
+                Tables\Columns\TextColumn::make('remaining')
+                    ->label(__('Remaining'))
+                    ->suffix(fn($record) => $record->remaining ? ' '. __('days') : ''),
+            ])
+            ->actions([
+                Tables\Actions\Action::make('start')
+                    ->label(__('Start sprint'))
+                    ->visible(fn($record) => !$record->started_at && !$record->ended_at)
+                    ->requiresConfirmation()
+                    ->color('success')
+                    ->button()
+                    ->icon('heroicon-o-play')
+                    ->action(function (Sprint $record) {
+                        $now = now();
+                        Sprint::whereNotNull('started_at')
+                            ->whereNull('ended_at')
+                            ->update(['ended_at' => $now]);
+                        $record->started_at = $now;
+                        $record->save();
+                        Filament::notify('success', __('Sprint started at').' '.$now);
+                    }),
+                Tables\Actions\Action::make('stop')
+                    ->label(__('Stop sprint'))
+                    ->visible(fn($record) => $record->started_at && !$record->ended_at)
+                    ->requiresConfirmation()
+                    ->color('danger')
+                    ->button()
+                    ->icon('heroicon-o-pause')
+                    ->action(function (Sprint $record) {
+                        $now = now();
+                        $record->ended_at = $now;
+                        $record->save();
+                        Filament::notify('success', __('Sprint ended at').' '.$now);
+                    }),
+                Tables\Actions\Action::make('tickets')
+                    ->label(__('Tickets'))
+                    ->color('secondary')
+                    ->icon('heroicon-o-ticket')
+                    ->mountUsing(fn(Forms\ComponentContainer $form, Sprint $record) => $form->fill([
+                        'tickets' => $record->tickets->pluck('id')->toArray()
+                    ]))
+                    ->modalHeading(fn($record) => $record->name.' - '.__('Associated tickets'))
+                    ->form([
+                        Forms\Components\CheckboxList::make('tickets')
+                            ->label(__('Choose tickets to associate to this sprint'))
+                            ->required()
+                            ->options(function (Sprint $record) {
+                                $backlog = TicketStatus::where('name', 'Backlog')->first();
+                                $results = [];
+                                $tickets = Ticket::where('client_id', $record->client_id)
+                                    ->where(function ($query) use ($record, $backlog) {
+                                        $query->where('status_id', $backlog->id)
+                                            ->orWhere('sprint_id', $record->id);
+                                    })->get();
+                                foreach ($tickets as $ticket) {
+                                    $results[$ticket->id] = new HtmlString('<div class="w-full flex justify-between items-center">'
+                                        .'<span>'.$ticket->name.'</span>'
+                                        .($ticket->sprint ? '<span class="text-xs font-medium '.($ticket->sprint_id == $record->id ? 'bg-gray-100 text-gray-600' : 'bg-danger-500 text-white').' px-2 py-1 rounded">'.$ticket->sprint->name.'</span>' : '')
+                                        .'</div>');
+                                }
+                                return $results;
+                            })
+                    ])
+                    ->action(function (Sprint $record, array $data) {
+                        $tickets = $data['tickets'];
+                        Ticket::where('sprint_id', $record->id)->update(['sprint_id' => null]);
+                        $statusSprint = TicketStatus::where('name', 'Sprint')->first();
+                        Ticket::whereIn('id', $tickets)->update(['sprint_id' => $record->id, 'status_id' => $statusSprint->id]);
+                        $record->save();
+                        Filament::notify('success', __('Tickets associated with sprint'));
+                    }),
+                Tables\Actions\EditAction::make(),
+                Tables\Actions\DeleteAction::make(),
+            ])
+            ->bulkActions([
+                Tables\Actions\DeleteBulkAction::make(),
+            ])
+            ->defaultSort('id');
+    }
+
+    public static function getRelations(): array
+    {
+        return [];
+    }
+
+    public static function getPages(): array
+    {
+        return [
+            'index' => Pages\ListSprints::route('/'),
+            'create' => Pages\CreateSprint::route('/create'),
+            'view' => Pages\ViewSprint::route('/{record}'),
+            'edit' => Pages\EditSprint::route('/{record}/edit'),
+        ];
+    }
+}
---FILE---
@@ -0,0 +1,11 @@
+<?php
+
+namespace App\Filament\Resources\SprintResource\Pages;
+
+use App\Filament\Resources\SprintResource;
+use Filament\Resources\Pages\CreateRecord;
+
+class CreateSprint extends CreateRecord
+{
+    protected static string $resource = SprintResource::class;
+}
---FILE---
@@ -0,0 +1,11 @@
+<?php
+
+namespace App\Filament\Resources\SprintResource\Pages;
+
+use App\Filament\Resources\SprintResource;
+use Filament\Resources\Pages\EditRecord;
+
+class EditSprint extends EditRecord
+{
+    protected static string $resource = SprintResource::class;
+}
---FILE---
@@ -0,0 +1,19 @@
+<?php
+
+namespace App\Filament\Resources\SprintResource\Pages;
+
+use App\Filament\Resources\SprintResource;
+use Filament\Pages\Actions;
+use Filament\Resources\Pages\ListRecords;
+
+class ListSprints extends ListRecords
+{
+    protected static string $resource = SprintResource::class;
+
+    protected function getActions(): array
+    {
+        return [
+            Actions\CreateAction::make(),
+        ];
+    }
+}
---FILE---
@@ -0,0 +1,11 @@
+<?php
+
+namespace App\Filament\Resources\SprintResource\Pages;
+
+use App\Filament\Resources\SprintResource;
+use Filament\Resources\Pages\ViewRecord;
+
+class ViewSprint extends ViewRecord
+{
+    protected static string $resource = SprintResource::class;
+}
---FILE---
@@ -0,0 +1,49 @@
+<?php
+
+namespace App\Filament\Widgets;
+
+use App\Models\Sprint;
+use Filament\Tables;
+use Filament\Widgets\TableWidget as BaseWidget;
+use Illuminate\Database\Eloquent\Builder;
+
+class ActiveSprints extends BaseWidget
+{
+    protected static ?int $sort = 1;
+    protected int|string|array $columnSpan = [
+        'sm' => 1,
+        'md' => 6,
+        'lg' => 3,
+    ];
+
+    public function mount(): void
+    {
+        self::$heading = __('Active sprints');
+    }
+
+    public static function canView(): bool
+    {
+        return auth()->user()->can('List sprints');
+    }
+
+    protected function isTablePaginationEnabled(): bool
+    {
+        return false;
+    }
+
+    protected function getTableQuery(): Builder
+    {
+        return Sprint::query()
+            ->whereDate('starts_at', '<=', now())
+            ->whereDate('ends_at', '>=', now());
+    }
+
+    protected function getTableColumns(): array
+    {
+        return [
+            Tables\Columns\TextColumn::make('name')->label(__('Sprint name')),
+            Tables\Columns\TextColumn::make('client.name')->label(__('Client')),
+            Tables\Columns\TextColumn::make('ends_at')->label(__('Sprint end date'))->date(),
+        ];
+    }
+}
---FILE---
@@ -59,7 +59,11 @@ private function initProject($projectId): void
             $this->project = null;
         }
         $this->epics = $this->project ? $this->project->epics->pluck('name', 'id')->toArray() : [];
-        $this->sprints = $this->project ? $this->project->sprints->pluck('name', 'id')->toArray() : [];
+        $this->sprints = $this->project
+            ? \App\Models\Sprint::where('client_id', $this->project->client_id)
+                ->pluck('name', 'id')
+                ->toArray()
+            : [];
     }
 
     protected function getFormSchema(): array
---FILE---
@@ -8,6 +8,7 @@
 use Illuminate\Database\Eloquent\Relations\BelongsTo;
 use Illuminate\Database\Eloquent\Relations\BelongsToMany;
 use Illuminate\Database\Eloquent\Relations\HasMany;
+use App\Models\Sprint;
 use Illuminate\Database\Eloquent\SoftDeletes;
 use Spatie\MediaLibrary\HasMedia;
 use Spatie\MediaLibrary\InteractsWithMedia;
@@ -60,10 +61,6 @@ public function epics(): HasMany
         return $this->hasMany(Epic::class, 'project_id', 'id');
     }
 
-    public function sprints(): HasMany
-    {
-        return $this->hasMany(Sprint::class, 'project_id', 'id');
-    }
 
     public function epicsFirstDate(): Attribute
     {
@@ -114,26 +111,35 @@ public function cover(): Attribute
     public function currentSprint(): Attribute
     {
         return new Attribute(
-            get: fn() => $this->sprints()
-                ->whereNotNull('started_at')
-                ->whereNull('ended_at')
-                ->first()
+            get: function () {
+                return Sprint::whereHas('tickets', function ($query) {
+                        $query->where('project_id', $this->id);
+                    })
+                    ->whereNotNull('started_at')
+                    ->whereNull('ended_at')
+                    ->orderBy('starts_at')
+                    ->first();
+            }
         );
     }
 
     public function nextSprint(): Attribute
     {
         return new Attribute(
             get: function () {
-                if ($this->currentSprint) {
-                    return $this->sprints()
-                        ->whereNull('started_at')
-                        ->whereNull('ended_at')
-                        ->where('starts_at', '>=', $this->currentSprint->ends_at)
-                        ->orderBy('starts_at')
-                        ->first();
+                $current = $this->currentSprint;
+
+                $query = Sprint::whereHas('tickets', function ($query) {
+                        $query->where('project_id', $this->id);
+                    })
+                    ->whereNull('started_at')
+                    ->whereNull('ended_at');
+
+                if ($current) {
+                    $query->where('starts_at', '>=', $current->ends_at);
                 }
-                return null;
+
+                return $query->orderBy('starts_at')->first();
             }
         );
     }
---FILE---
@@ -15,36 +15,38 @@ class Sprint extends Model
     use HasFactory, SoftDeletes;
 
     protected $fillable = [
-        'name', 'starts_at', 'ends_at', 'description',
-        'project_id', 'started_at', 'ended_at'
+        'name',
+        'starts_at',
+        'ends_at',
+        'description',
+        'client_id',
+        'tickets_credits',
+        'extra_credits',
+        'total_credits',
+        'billed',
+        'started_at',
+        'ended_at',
     ];
 
     protected $casts = [
         'starts_at' => 'date',
         'ends_at' => 'date',
         'started_at' => 'datetime',
         'ended_at' => 'datetime',
+        'billed' => 'boolean',
     ];
 
-    public static function boot()
+    protected static function booted()
     {
-        parent::boot();
-
-        static::created(function (Sprint $item) {
-            $epic = Epic::create([
-                'name' => $item->name,
-                'starts_at' => $item->starts_at,
-                'ends_at' => $item->ends_at,
-                'project_id' => $item->project_id
-            ]);
-            $item->epic_id = $epic->id;
-            $item->save();
+        static::saving(function (Sprint $item) {
+            $item->tickets_credits = $item->tickets()->sum('credits');
+            $item->total_credits = ($item->tickets_credits ?? 0) + ($item->extra_credits ?? 0);
         });
     }
 
-    public function project(): BelongsTo
+    public function client(): BelongsTo
     {
-        return $this->belongsTo(Project::class, 'project_id', 'id');
+        return $this->belongsTo(Client::class, 'client_id', 'id');
     }
 
     public function tickets(): HasMany
---FILE---
@@ -30,12 +30,7 @@ public function viewAny(User $user)
      */
     public function view(User $user, Sprint $sprint)
     {
-        return $user->can('View sprint')
-            && (
-                $sprint->project->owner_id === $user->id
-                ||
-                $sprint->project->users()->where('users.id', $user->id)->count()
-            );
+        return $user->can('View sprint');
     }
 
     /**
@@ -58,14 +53,7 @@ public function create(User $user)
      */
     public function update(User $user, Sprint $sprint)
     {
-        return $user->can('Update sprint')
-            && (
-                $sprint->project->owner_id === $user->id
-                ||
-                $sprint->project->users()->where('users.id', $user->id)
-                    ->where('role', config('system.projects.affectations.roles.can_manage'))
-                    ->count()
-            );
+        return $user->can('Update sprint');
     }
 
     /**
---FILE---
@@ -0,0 +1,30 @@
+<?php
+
+use Illuminate\Database\Migrations\Migration;
+use Illuminate\Database\Schema\Blueprint;
+use Illuminate\Support\Facades\Schema;
+
+return new class extends Migration {
+    public function up()
+    {
+        Schema::table('sprints', function (Blueprint $table) {
+            if (Schema::hasColumn('sprints', 'project_id')) {
+                $table->dropForeign(['project_id']);
+                $table->dropColumn('project_id');
+            }
+            $table->foreignId('client_id')->nullable()->constrained('clients');
+            $table->integer('tickets_credits')->nullable();
+            $table->integer('extra_credits')->default(0);
+            $table->integer('total_credits')->nullable();
+            $table->boolean('billed')->default(false);
+        });
+    }
+
+    public function down()
+    {
+        Schema::table('sprints', function (Blueprint $table) {
+            $table->dropColumn(['client_id','tickets_credits','extra_credits','total_credits','billed']);
+            $table->foreignId('project_id')->constrained('projects');
+        });
+    }
+};
---FILE---
@@ -21,7 +21,7 @@ public function executionOrder()
             'starts_at' => '2025-06-01',
             'ends_at' => '2025-06-30',
             'description' => '<p>Test example #1</p>',
-            'project_id' => 1,
+            'client_id' => 2,
         ],
     ];
 
---FILE---
@@ -29,6 +29,7 @@ public function executionOrder()
             'priority_id' => 2,
             'estimation' => '04:30:00',
             'credits' => 1,
+            'client_id' => 2,
         ],
         [
             'name' => 'Ticket Example #2',
@@ -41,9 +42,9 @@ public function executionOrder()
             'type_id' => 2,
             'order' => 1,
             'priority_id' => 2,
-            'estimation' => '04:30:00',
-            'credits' => 1,
-            'sprint_id' => 1,
+            'estimation' => '08:00:00',
+            'credits' => 2,
+            'client_id' => 2,
         ],
         [
             'name' => 'Ticket Example #3',
@@ -58,6 +59,7 @@ public function executionOrder()
             'priority_id' => 2,
             'estimation' => '04:30:00',
             'credits' => 1,
+            'client_id' => 1,
         ],
     ];
 
---FILE---
@@ -274,7 +274,6 @@ class="w-8 h-8 bg-cover bg-center bg-no-repeat"></div>
     public static function getRelations(): array
     {
         return [
-            RelationManagers\SprintsRelationManager::class,
             RelationManagers\UsersRelationManager::class,
             RelationManagers\StatusesRelationManager::class,
         ];
---FILE---
@@ -1,247 +0,0 @@
-<?php
-
-namespace App\Filament\Resources\ProjectResource\RelationManagers;
-
-use App\Models\Sprint;
-use App\Models\Ticket;
-use Carbon\Carbon;
-use Closure;
-use Filament\Facades\Filament;
-use Filament\Forms;
-use Filament\Notifications\Actions\Action;
-use Filament\Notifications\Notification;
-use Filament\Resources\Form;
-use Filament\Resources\RelationManagers\RelationManager;
-use Filament\Resources\Table;
-use Filament\Tables;
-use Illuminate\Database\Eloquent\Model;
-use Illuminate\Support\HtmlString;
-
-class SprintsRelationManager extends RelationManager
-{
-    protected static string $relationship = 'sprints';
-
-    protected static ?string $recordTitleAttribute = 'name';
-
-    public static function canViewForRecord(Model $ownerRecord): bool
-    {
-        return $ownerRecord->type === 'scrum';
-    }
-
-    public static function form(Form $form): Form
-    {
-        return $form
-            ->schema([
-                Forms\Components\Grid::make()
-                    ->columns(1)
-                    ->visible(fn($record) => !$record)
-                    ->extraAttributes([
-                        'class' => 'text-danger-500 text-xs'
-                    ])
-                    ->schema([
-                        Forms\Components\Placeholder::make('information')
-                            ->disableLabel()
-                            ->content(new HtmlString(
-                                '<span class="font-medium">' . __('Important:') . '</span>' . ' ' .
-                                __('The creation of a new Sprint will create a linked Epic into to the Road Map')
-                            ))
-                    ]),
-
-                Forms\Components\Grid::make()
-                    ->schema([
-                        Forms\Components\TextInput::make('name')
-                            ->label(__('Sprint name'))
-                            ->maxLength(255)
-                            ->columnSpan(2)
-                            ->required(),
-
-                        Forms\Components\DatePicker::make('starts_at')
-                            ->label(__('Sprint start date'))
-                            ->reactive()
-                            ->afterStateUpdated(fn($state, Closure $set) => $set('ends_at', Carbon::parse($state)->addWeek()->subDay()))
-                            ->beforeOrEqual(fn(Closure $get) => $get('ends_at'))
-                            ->required(),
-
-                        Forms\Components\DatePicker::make('ends_at')
-                            ->label(__('Sprint end date'))
-                            ->reactive()
-                            ->afterOrEqual(fn(Closure $get) => $get('starts_at'))
-                            ->required(),
-
-                        Forms\Components\RichEditor::make('description')
-                            ->label(__('Sprint description'))
-                            ->columnSpan(2),
-                    ]),
-            ]);
-    }
-
-    public static function table(Table $table): Table
-    {
-        return $table
-            ->columns([
-                Tables\Columns\TextColumn::make('name')
-                    ->label(__('Sprint name'))
-                    ->sortable()
-                    ->searchable(),
-
-                Tables\Columns\TextColumn::make('starts_at')
-                    ->label(__('Sprint start date'))
-                    ->date()
-                    ->sortable()
-                    ->searchable(),
-
-                Tables\Columns\TextColumn::make('ends_at')
-                    ->label(__('Sprint end date'))
-                    ->date()
-                    ->sortable()
-                    ->searchable(),
-
-                Tables\Columns\TextColumn::make('started_at')
-                    ->label(__('Sprint started at'))
-                    ->dateTime()
-                    ->sortable()
-                    ->searchable(),
-
-                Tables\Columns\TextColumn::make('ended_at')
-                    ->label(__('Sprint ended at'))
-                    ->dateTime()
-                    ->sortable()
-                    ->searchable(),
-
-                Tables\Columns\TextColumn::make('remaining')
-                    ->label(__('Remaining'))
-                    ->suffix(fn($record) => $record->remaining ? (' ' . __('days')) : '')
-                    ->sortable()
-                    ->searchable(),
-
-                Tables\Columns\TagsColumn::make('tickets.name')
-                    ->label(__('Tickets'))
-                    ->searchable()
-                    ->sortable()
-                    ->limit()
-            ])
-            ->filters([
-                //
-            ])
-            ->headerActions([
-                Tables\Actions\CreateAction::make(),
-            ])
-            ->actions([
-                Tables\Actions\Action::make('start')
-                    ->label(__('Start sprint'))
-                    ->visible(fn($record) => !$record->started_at && !$record->ended_at)
-                    ->requiresConfirmation()
-                    ->color('success')
-                    ->button()
-                    ->icon('heroicon-o-play')
-                    ->action(function ($record) {
-                        $now = now();
-                        Sprint::where('project_id', $record->project_id)
-                            ->where('id', '<>', $record->id)
-                            ->whereNotNull('started_at')
-                            ->whereNull('ended_at')
-                            ->update(['ended_at' => $now]);
-                        $record->started_at = $now;
-                        $record->save();
-                        Notification::make('sprint_started')
-                            ->success()
-                            ->body(__('Sprint started at') . ' ' . $now)
-                            ->actions([
-                                Action::make('board')
-                                    ->color('secondary')
-                                    ->button()
-                                    ->label(
-                                        fn ()
-                                        => ($record->project->type === 'scrum' ? __('Scrum board') : __('Kanban board'))
-                                    )
-                                    ->url(function () use ($record) {
-                                        if ($record->project->type === 'scrum') {
-                                            return route('filament.pages.scrum/{project}', ['project' => $record->project->id]);
-                                        } else {
-                                            return route('filament.pages.kanban/{project}', ['project' => $record->project->id]);
-                                        }
-                                    }),
-                            ])
-                            ->send();
-                    }),
-
-                Tables\Actions\Action::make('stop')
-                    ->label(__('Stop sprint'))
-                    ->visible(fn($record) => $record->started_at && !$record->ended_at)
-                    ->requiresConfirmation()
-                    ->color('danger')
-                    ->button()
-                    ->icon('heroicon-o-pause')
-                    ->action(function ($record) {
-                        $now = now();
-                        $record->ended_at = $now;
-                        $record->save();
-
-                        Notification::make('sprint_started')
-                            ->success()
-                            ->body(__('Sprint ended at') . ' ' . $now)
-                            ->send();
-                    }),
-
-                Tables\Actions\Action::make('tickets')
-                    ->label(__('Tickets'))
-                    ->color('secondary')
-                    ->icon('heroicon-o-ticket')
-                    ->mountUsing(fn(Forms\ComponentContainer $form, Sprint $record) => $form->fill([
-                        'tickets' => $record->tickets->pluck('id')->toArray()
-                    ]))
-                    ->modalHeading(fn($record) => $record->name . ' - ' . __('Associated tickets'))
-                    ->form([
-                        Forms\Components\Placeholder::make('info')
-                            ->disableLabel()
-                            ->extraAttributes([
-                                'class' => 'text-danger-500 text-xs'
-                            ])
-                            ->content(
-                                __('If a ticket is already associated with an other sprint, it will be migrated to this sprint')
-                            ),
-
-                        Forms\Components\CheckboxList::make('tickets')
-                            ->label(__('Choose tickets to associate to this sprint'))
-                            ->required()
-                            ->extraAttributes([
-                                'class' => 'sprint-checkboxes'
-                            ])
-                            ->options(
-                                function ($record) {
-                                    $results = [];
-                                    foreach ($record->project->tickets as $ticket) {
-                                        $results[$ticket->id] = new HtmlString(
-                                            '<div class="w-full flex justify-between items-center">'
-                                            . '<span>' . $ticket->name . '</span>'
-                                            . ($ticket->sprint ? '<span class="text-xs font-medium '
-                                                . ($ticket->sprint_id == $record->id ? 'bg-gray-100 text-gray-600' : 'bg-danger-500 text-white')
-                                                . ' px-2 py-1 rounded">' . $ticket->sprint->name . '</span>' : '')
-                                            . '</div>'
-                                        );
-                                    }
-                                    return $results;
-                                }
-                            )
-                    ])
-                    ->action(function (Sprint $record, array $data): void {
-                        $tickets = $data['tickets'];
-                        Ticket::where('sprint_id', $record->id)->update(['sprint_id' => null]);
-                        Ticket::whereIn('id', $tickets)->update(['sprint_id' => $record->id]);
-                        Filament::notify('success', __('Tickets associated with sprint'));
-                    }),
-
-                Tables\Actions\EditAction::make(),
-                Tables\Actions\DeleteAction::make(),
-            ])
-            ->bulkActions([
-                Tables\Actions\DeleteBulkAction::make(),
-            ])
-            ->defaultSort('id');
-    }
-
-    protected function canAttach(): bool
-    {
-        return false;
-    }
-}
---FILE---
@@ -59,7 +59,11 @@ private function initProject($projectId): void
             $this->project = null;
         }
         $this->epics = $this->project ? $this->project->epics->pluck('name', 'id')->toArray() : [];
-        $this->sprints = $this->project ? $this->project->sprints->pluck('name', 'id')->toArray() : [];
+        $this->sprints = $this->project
+            ? \App\Models\Sprint::where('client_id', $this->project->client_id)
+                ->pluck('name', 'id')
+                ->toArray()
+            : [];
     }
 
     protected function getFormSchema(): array
---FILE---
@@ -8,6 +8,7 @@
 use Illuminate\Database\Eloquent\Relations\BelongsTo;
 use Illuminate\Database\Eloquent\Relations\BelongsToMany;
 use Illuminate\Database\Eloquent\Relations\HasMany;
+use App\Models\Sprint;
 use Illuminate\Database\Eloquent\SoftDeletes;
 use Spatie\MediaLibrary\HasMedia;
 use Spatie\MediaLibrary\InteractsWithMedia;
@@ -60,10 +61,6 @@ public function epics(): HasMany
         return $this->hasMany(Epic::class, 'project_id', 'id');
     }
 
-    public function sprints(): HasMany
-    {
-        return $this->hasMany(Sprint::class, 'project_id', 'id');
-    }
 
     public function epicsFirstDate(): Attribute
     {
@@ -114,26 +111,35 @@ public function cover(): Attribute
     public function currentSprint(): Attribute
     {
         return new Attribute(
-            get: fn() => $this->sprints()
-                ->whereNotNull('started_at')
-                ->whereNull('ended_at')
-                ->first()
+            get: function () {
+                return Sprint::whereHas('tickets', function ($query) {
+                        $query->where('project_id', $this->id);
+                    })
+                    ->whereNotNull('started_at')
+                    ->whereNull('ended_at')
+                    ->orderBy('starts_at')
+                    ->first();
+            }
         );
     }
 
     public function nextSprint(): Attribute
     {
         return new Attribute(
             get: function () {
-                if ($this->currentSprint) {
-                    return $this->sprints()
-                        ->whereNull('started_at')
-                        ->whereNull('ended_at')
-                        ->where('starts_at', '>=', $this->currentSprint->ends_at)
-                        ->orderBy('starts_at')
-                        ->first();
+                $current = $this->currentSprint;
+
+                $query = Sprint::whereHas('tickets', function ($query) {
+                        $query->where('project_id', $this->id);
+                    })
+                    ->whereNull('started_at')
+                    ->whereNull('ended_at');
+
+                if ($current) {
+                    $query->where('starts_at', '>=', $current->ends_at);
                 }
-                return null;
+
+                return $query->orderBy('starts_at')->first();
             }
         );
     }
---FILE---
@@ -28,12 +28,12 @@ protected function getWidgets(): array
     {
         return [
             ActiveSprints::class,
-            FavoriteProjects::class,
+            LatestTickets::class,
             LatestActivities::class,
             LatestComments::class,
             LatestNotes::class,
+            FavoriteProjects::class,
             LatestProjects::class,
-            LatestTickets::class,
             TicketsByPriority::class,
             TicketsByType::class,
             TicketTimeLogged::class,
---FILE---
@@ -164,6 +164,12 @@ class="w-8 h-8 bg-cover bg-center bg-no-repeat"></div>
                     ->sortable()
                     ->searchable(),
 
+                Tables\Columns\TextColumn::make('client.abbreviation')
+                    ->label(__('Client'))
+                    ->sortable()
+                    ->visible(fn () => !auth()->user()->hasRole('Customer'))
+                    ->searchable(),
+
                 Tables\Columns\TextColumn::make('owner.name')
                     ->label(__('Project owner'))
                     ->sortable()
@@ -180,28 +186,18 @@ class="w-8 h-8 bg-cover bg-center bg-no-repeat"></div>
                         '))
                     ->sortable()
                     ->searchable(),
-
-                Tables\Columns\TagsColumn::make('users.name')
-                    ->label(__('Affected users'))
-                    ->limit(2),
-
-                Tables\Columns\BadgeColumn::make('type')
-                    ->enum([
-                        'kanban' => __('Kanban'),
-                        'scrum' => __('Scrum')
-                    ])
-                    ->colors([
-                        'secondary' => 'kanban',
-                        'warning' => 'scrum',
-                    ]),
-
-                Tables\Columns\TextColumn::make('created_at')
-                    ->label(__('Created at'))
-                    ->dateTime()
-                    ->sortable()
-                    ->searchable(),
             ])
             ->filters([
+                Tables\Filters\SelectFilter::make('name')
+                    ->label(__('Project name'))
+                    ->multiple()
+                    ->options(fn() => Project::all()->pluck('name', 'id')->toArray()),
+
+                Tables\Filters\SelectFilter::make('client_id')
+                    ->label(__('Client'))
+                    ->multiple()
+                    ->options(fn() => Client::all()->pluck('name', 'id')->toArray()),
+
                 Tables\Filters\SelectFilter::make('owner_id')
                     ->label(__('Owner'))
                     ->multiple()
---FILE---
@@ -95,34 +95,64 @@ public static function table(Table $table): Table
                     ->label(__('Sprint name'))
                     ->sortable()
                     ->searchable(),
-                Tables\Columns\TextColumn::make('client.name')
-                    ->label(__('Client')),
+                Tables\Columns\TextColumn::make('client.abbreviation')
+                    ->label(__('Client'))
+                    ->sortable()
+                    ->visible(fn () => !auth()->user()->hasRole('Customer'))
+                    ->searchable(),
                 Tables\Columns\TextColumn::make('starts_at')
                     ->label(__('Sprint start date'))
                     ->date()
-                    ->sortable(),
+                    ->sortable()
+                    ->searchable(),
                 Tables\Columns\TextColumn::make('ends_at')
                     ->label(__('Sprint end date'))
                     ->date()
-                    ->sortable(),
+                    ->sortable()
+                    ->searchable(),
                 Tables\Columns\TextColumn::make('tickets_credits')
-                    ->label(__('Tickets Credits')),
+                    ->label(__('Tickets Credits'))
+                    ->sortable()
+                    ->searchable(),
                 Tables\Columns\TextColumn::make('extra_credits')
-                    ->label(__('Extra Credits')),
+                    ->label(__('Extra Credits'))
+                    ->sortable()
+                    ->searchable(),
                 Tables\Columns\TextColumn::make('total_credits')
-                    ->label(__('Total Credits')),
+                    ->label(__('Total Credits'))
+                    ->sortable()
+                    ->searchable(),
                 Tables\Columns\IconColumn::make('billed')
                     ->label(__('Billed'))
-                    ->boolean(),
+                    ->boolean()
+                    ->sortable()
+                    ->searchable(),
                 Tables\Columns\TextColumn::make('started_at')
                     ->label(__('Sprint started at'))
-                    ->dateTime(),
+                    ->dateTime()
+                    ->sortable()
+                    ->searchable(),
                 Tables\Columns\TextColumn::make('ended_at')
                     ->label(__('Sprint ended at'))
-                    ->dateTime(),
+                    ->dateTime()
+                    ->sortable()
+                    ->searchable(),
                 Tables\Columns\TextColumn::make('remaining')
                     ->label(__('Remaining'))
-                    ->suffix(fn($record) => $record->remaining ? ' '. __('days') : ''),
+                    ->suffix(fn($record) => $record->remaining ? ' '. __('days') : '')
+                    ->sortable()
+                    ->searchable(),
+            ])
+            ->filters([
+                Tables\Filters\SelectFilter::make('name')
+                    ->label(__('Sprint Name'))
+                    ->multiple()
+                    ->options(fn() => Sprint::all()->pluck('name', 'id')->toArray()),
+
+                Tables\Filters\SelectFilter::make('client_id')
+                    ->label(__('Client'))
+                    ->multiple()
+                    ->options(fn() => Client::all()->pluck('name', 'id')->toArray()),
             ])
             ->actions([
                 Tables\Actions\Action::make('start')
---FILE---
@@ -262,6 +262,11 @@ public static function tableColumns(bool $withProject = true): array
                 ->searchable();
         }
         $columns = array_merge($columns, [
+            Tables\Columns\TextColumn::make('code')
+                ->label(__('Ticket code'))
+                ->sortable()
+                ->searchable(),
+
             Tables\Columns\TextColumn::make('name')
                 ->label(__('Ticket name'))
                 ->sortable()
@@ -339,6 +344,21 @@ public static function table(Table $table): Table
                             return $query->where('users.id', auth()->user()->id);
                         })->pluck('name', 'id')->toArray()),
 
+                Tables\Filters\SelectFilter::make('code')
+                    ->label(__('Ticket code'))
+                    ->multiple()
+                    ->options(fn() => Ticket::all()->pluck('code', 'id')->toArray()),
+
+                Tables\Filters\SelectFilter::make('name')
+                    ->label(__('Ticket name'))
+                    ->multiple()
+                    ->options(fn() => Ticket::all()->pluck('name', 'id')->toArray()),
+
+                Tables\Filters\SelectFilter::make('client_id')
+                    ->label(__('Client'))
+                    ->multiple()
+                    ->options(fn() => Client::all()->pluck('name', 'id')->toArray()),
+
                 Tables\Filters\SelectFilter::make('owner_id')
                     ->label(__('Owner'))
                     ->multiple()
---FILE---
@@ -13,7 +13,7 @@ class ActiveSprints extends BaseWidget
     protected int|string|array $columnSpan = [
         'sm' => 1,
         'md' => 6,
-        'lg' => 3,
+        'lg' => 6,
     ];
 
     public function mount(): void
@@ -44,6 +44,7 @@ protected function getTableColumns(): array
             Tables\Columns\TextColumn::make('name')->label(__('Sprint name')),
             Tables\Columns\TextColumn::make('client.name')->label(__('Client')),
             Tables\Columns\TextColumn::make('ends_at')->label(__('Sprint end date'))->date(),
+            Tables\Columns\TextColumn::make('remaining')->label(__('Remaining'))->suffix(fn($record) => $record->remaining ? ' '. __('days') : ''),
         ];
     }
 }
---FILE---
@@ -59,9 +59,7 @@ protected function getFormSchema(): array
                                 ->afterStateUpdated(fn () => $this->search())
                                 ->helperText(__("Choose a project to show it's board"))
                                 ->options(fn() => Project::where('owner_id', auth()->user()->id)
-                                    ->orWhereHas('users', function ($query) {
-                                        return $query->where('users.id', auth()->user()->id);
-                                    })->pluck('name', 'id')->toArray()),
+                                    ->pluck('name', 'id')->toArray()),
                         ]),
                 ]),
         ];
---FILE---
@@ -33,11 +33,7 @@ public function mount(Project $project)
         $this->project = $project;
         if ($this->project->type === 'scrum') {
             $this->redirect(route('filament.pages.scrum/{project}', ['project' => $project]));
-        } elseif (
-            $this->project->owner_id != auth()->user()->id
-            &&
-            !$this->project->users->where('id', auth()->user()->id)->count()
-        ) {
+        } elseif ($this->project->owner_id != auth()->user()->id) {
             abort(403);
         }
         $this->form->fill();
---FILE---
@@ -123,11 +123,6 @@ public function closeDialog(bool $refresh): void
 
     private function projectQuery(): Builder
     {
-        return Project::where(function ($query) {
-            return $query->where('owner_id', auth()->user()->id)
-                ->orWhereHas('users', function ($query) {
-                    return $query->where('users.id', auth()->user()->id);
-                });
-        });
+        return Project::where('owner_id', auth()->user()->id);
     }
 }
---FILE---
@@ -33,11 +33,7 @@ public function mount(Project $project)
         $this->project = $project;
         if ($this->project->type !== 'scrum') {
             $this->redirect(route('filament.pages.kanban/{project}', ['project' => $project]));
-        } elseif (
-            $this->project->owner_id != auth()->user()->id
-            &&
-            !$this->project->users->where('id', auth()->user()->id)->count()
-        ) {
+        } elseif ($this->project->owner_id != auth()->user()->id) {
             abort(403);
         }
         $this->form->fill();
---FILE---
@@ -21,11 +21,6 @@ protected function getActions(): array
     protected function getTableQuery(): Builder
     {
         return parent::getTableQuery()
-            ->where(function ($query) {
-                return $query->where('owner_id', auth()->user()->id)
-                    ->orWhereHas('users', function ($query) {
-                        return $query->where('users.id', auth()->user()->id);
-                    });
-            });
+            ->where('owner_id', auth()->user()->id);
     }
 }
---FILE---
@@ -78,9 +78,7 @@ public static function form(Form $form): Form
                                         }
                                     })
                                     ->options(fn() => Project::where('owner_id', auth()->user()->id)
-                                        ->orWhereHas('users', function ($query) {
-                                            return $query->where('users.id', auth()->user()->id);
-                                        })->pluck('name', 'id')->toArray()
+                                        ->pluck('name', 'id')->toArray()
                                     )
                                     ->default(fn() => request()->get('project'))
                                     ->required(),
@@ -132,6 +130,11 @@ public static function form(Form $form): Form
                                             ->label(__('Ticket responsible'))
                                             ->searchable()
                                             ->options(fn() => User::all()->pluck('name', 'id')->toArray()),
+
+                                        Forms\Components\Select::make('developer_id')
+                                            ->label(__('Developer'))
+                                            ->searchable()
+                                            ->options(fn() => User::role(['Developer', 'Project Manager'])->pluck('name', 'id')->toArray()),
                                     ]),
 
                                 Forms\Components\Grid::make()
@@ -290,6 +293,12 @@ public static function tableColumns(bool $withProject = true): array
                 ->formatStateUsing(fn($record) => view('components.user-avatar', ['user' => $record->responsible]))
                 ->searchable(),
 
+            Tables\Columns\TextColumn::make('developer.name')
+                ->label(__('Developer'))
+                ->sortable()
+                ->formatStateUsing(fn($record) => view('components.user-avatar', ['user' => $record->developer]))
+                ->searchable(),
+
             Tables\Columns\TextColumn::make('status.name')
                 ->label(__('Status'))
                 ->formatStateUsing(fn($record) => new HtmlString('
@@ -340,9 +349,7 @@ public static function table(Table $table): Table
                     ->label(__('Project'))
                     ->multiple()
                     ->options(fn() => Project::where('owner_id', auth()->user()->id)
-                        ->orWhereHas('users', function ($query) {
-                            return $query->where('users.id', auth()->user()->id);
-                        })->pluck('name', 'id')->toArray()),
+                        ->pluck('name', 'id')->toArray()),
 
                 Tables\Filters\SelectFilter::make('code')
                     ->label(__('Ticket code'))
@@ -369,6 +376,11 @@ public static function table(Table $table): Table
                     ->multiple()
                     ->options(fn() => User::all()->pluck('name', 'id')->toArray()),
 
+                Tables\Filters\SelectFilter::make('developer_id')
+                    ->label(__('Developer'))
+                    ->multiple()
+                    ->options(fn() => User::role(['Developer', 'Project Manager'])->pluck('name', 'id')->toArray()),
+
                 Tables\Filters\SelectFilter::make('status_id')
                     ->label(__('Status'))
                     ->multiple()
---FILE---
@@ -29,11 +29,9 @@ protected function getTableQuery(): Builder
             ->where(function ($query) {
                 return $query->where('owner_id', auth()->user()->id)
                     ->orWhere('responsible_id', auth()->user()->id)
+                    ->orWhere('developer_id', auth()->user()->id)
                     ->orWhereHas('project', function ($query) {
-                        return $query->where('owner_id', auth()->user()->id)
-                            ->orWhereHas('users', function ($query) {
-                                return $query->where('users.id', auth()->user()->id);
-                            });
+                        return $query->where('owner_id', auth()->user()->id);
                     });
             });
     }
---FILE---
@@ -244,12 +244,7 @@ public function submitNote(): void
 
     public function isAdministrator(): bool
     {
-        return $this->record
-                ->project
-                ->users()
-                ->where('users.id', auth()->user()->id)
-                ->where('role', 'administrator')
-                ->count() != 0;
+        return $this->record->project->owner_id === auth()->id();
     }
 
     public function editComment(int $commentId): void
---FILE---
@@ -45,11 +45,9 @@ protected function getTableQuery(): Builder
             ->whereHas('ticket', function ($query) {
                 return $query->where('owner_id', auth()->user()->id)
                     ->orWhere('responsible_id', auth()->user()->id)
+                    ->orWhere('developer_id', auth()->user()->id)
                     ->orWhereHas('project', function ($query) {
-                        return $query->where('owner_id', auth()->user()->id)
-                            ->orWhereHas('users', function ($query) {
-                                return $query->where('users.id', auth()->user()->id);
-                            });
+                        return $query->where('owner_id', auth()->user()->id);
                     });
             })
             ->latest();
---FILE---
@@ -44,11 +44,9 @@ protected function getTableQuery(): Builder
             ->whereHas('ticket', function ($query) {
                 return $query->where('owner_id', auth()->user()->id)
                     ->orWhere('responsible_id', auth()->user()->id)
+                    ->orWhere('developer_id', auth()->user()->id)
                     ->orWhereHas('project', function ($query) {
-                        return $query->where('owner_id', auth()->user()->id)
-                            ->orWhereHas('users', function ($query) {
-                                return $query->where('users.id', auth()->user()->id);
-                            });
+                        return $query->where('owner_id', auth()->user()->id);
                     });
             })
             ->latest();
---FILE---
@@ -46,11 +46,9 @@ protected function getTableQuery(): Builder
             ->whereHas('ticket', function ($query) {
                 return $query->where('owner_id', auth()->user()->id)
                     ->orWhere('responsible_id', auth()->user()->id)
+                    ->orWhere('developer_id', auth()->user()->id)
                     ->orWhereHas('project', function ($query) {
-                        return $query->where('owner_id', auth()->user()->id)
-                            ->orWhereHas('users', function ($query) {
-                                return $query->where('users.id', auth()->user()->id);
-                            });
+                        return $query->where('owner_id', auth()->user()->id);
                     });
             })
             ->latest();
---FILE---
@@ -36,12 +36,7 @@ protected function getTableQuery(): Builder
     {
         return Project::query()
             ->limit(5)
-            ->where(function ($query) {
-                return $query->where('owner_id', auth()->user()->id)
-                    ->orWhereHas('users', function ($query) {
-                        return $query->where('users.id', auth()->user()->id);
-                    });
-            })
+            ->where('owner_id', auth()->user()->id)
             ->latest();
     }
 
---FILE---
@@ -34,11 +34,9 @@ protected function getTableQuery(): Builder
             ->where(function ($query) {
                 return $query->where('owner_id', auth()->user()->id)
                     ->orWhere('responsible_id', auth()->user()->id)
+                    ->orWhere('developer_id', auth()->user()->id)
                     ->orWhereHas('project', function ($query) {
-                        return $query->where('owner_id', auth()->user()->id)
-                            ->orWhereHas('users', function ($query) {
-                                return $query->where('users.id', auth()->user()->id);
-                            });
+                        return $query->where('owner_id', auth()->user()->id);
                     });
             })
             ->latest();
---FILE---
@@ -130,11 +130,9 @@ public function getRecords(): Collection
         $query->where(function ($query) {
             return $query->where('owner_id', auth()->user()->id)
                 ->orWhere('responsible_id', auth()->user()->id)
+                ->orWhere('developer_id', auth()->user()->id)
                 ->orWhereHas('project', function ($query) {
-                    return $query->where('owner_id', auth()->user()->id)
-                        ->orWhereHas('users', function ($query) {
-                            return $query->where('users.id', auth()->user()->id);
-                        });
+                    return $query->where('owner_id', auth()->user()->id);
                 });
         });
         return $query->get()
---FILE---
@@ -20,12 +20,9 @@ class DataController extends Controller
      */
     public function data(Project $project): JsonResponse
     {
-        $project = Project::where(function ($query) {
-            return $query->where('owner_id', auth()->user()->id)
-                ->orWhereHas('users', function ($query) {
-                    return $query->where('users.id', auth()->user()->id);
-                });
-        })->where('id', $project->id)->first();
+        $project = Project::where('owner_id', auth()->user()->id)
+            ->where('id', $project->id)
+            ->first();
         if (!$project) {
             return response()->json([]);
         }
---FILE---
@@ -80,9 +80,7 @@ protected function getFormSchema(): array
                                 ->disabled($this->project != null)
                                 ->columnSpan(2)
                                 ->options(fn() => Project::where('owner_id', auth()->user()->id)
-                                    ->orWhereHas('users', function ($query) {
-                                        return $query->where('users.id', auth()->user()->id);
-                                    })->pluck('name', 'id')->toArray()
+                                    ->pluck('name', 'id')->toArray()
                                 )
                                 ->afterStateUpdated(fn(Closure $get) => $this->initProject($get('project_id')))
                                 ->required(),
---FILE---
@@ -57,11 +57,6 @@ public function handle()
                         'ticket_prefix' => $projectDetails->key
                     ]);
 
-                    ProjectUser::create([
-                        'project_id' => $project->id,
-                        'user_id' => $this->user->id,
-                        'role' => config('system.projects.affectations.roles.can_manage')
-                    ]);
                 }
 
                 Ticket::create([
---FILE---
@@ -6,7 +6,6 @@
 use Illuminate\Database\Eloquent\Factories\HasFactory;
 use Illuminate\Database\Eloquent\Model;
 use Illuminate\Database\Eloquent\Relations\BelongsTo;
-use Illuminate\Database\Eloquent\Relations\BelongsToMany;
 use Illuminate\Database\Eloquent\Relations\HasMany;
 use App\Models\Sprint;
 use Illuminate\Database\Eloquent\SoftDeletes;
@@ -41,10 +40,6 @@ public function status(): BelongsTo
         return $this->belongsTo(ProjectStatus::class, 'status_id', 'id')->withTrashed();
     }
 
-    public function users(): BelongsToMany
-    {
-        return $this->belongsToMany(User::class, 'project_users', 'project_id', 'user_id')->withPivot(['role']);
-    }
 
     public function tickets(): HasMany
     {
@@ -92,9 +87,7 @@ public function contributors(): Attribute
     {
         return new Attribute(
             get: function () {
-                $users = $this->users;
-                $users->push($this->owner);
-                return $users->unique('id');
+                return collect([$this->owner]);
             }
         );
     }
---FILE---
@@ -1,26 +0,0 @@
-<?php
-
-namespace App\Models;
-
-use Illuminate\Database\Eloquent\Factories\HasFactory;
-use Illuminate\Database\Eloquent\Model;
-use Illuminate\Database\Eloquent\Relations\BelongsTo;
-
-class ProjectUser extends Model
-{
-    use HasFactory;
-
-    protected $fillable = [
-        'user_id', 'project_id', 'role'
-    ];
-
-    public function user(): BelongsTo
-    {
-        return $this->belongsTo(User::class, 'user_id', 'id');
-    }
-
-    public function project(): BelongsTo
-    {
-        return $this->belongsTo(Project::class, 'project_id', 'id')->withTrashed();
-    }
-}
---FILE---
@@ -21,7 +21,7 @@ class Ticket extends Model implements HasMedia
     use HasFactory, SoftDeletes, InteractsWithMedia;
 
     protected $fillable = [
-        'name', 'content', 'owner_id', 'responsible_id',
+        'name', 'content', 'owner_id', 'responsible_id', 'developer_id',
         'status_id', 'project_id', 'code', 'order', 'type_id',
         'priority_id', 'estimation', 'epic_id', 'sprint_id'
     ];
@@ -84,6 +84,11 @@ public function responsible(): BelongsTo
         return $this->belongsTo(User::class, 'responsible_id', 'id');
     }
 
+    public function developer(): BelongsTo
+    {
+        return $this->belongsTo(User::class, 'developer_id', 'id');
+    }
+
     public function status(): BelongsTo
     {
         return $this->belongsTo(TicketStatus::class, 'status_id', 'id')->withTrashed();
@@ -158,11 +163,14 @@ public function watchers(): Attribute
     {
         return new Attribute(
             get: function () {
-                $users = $this->project->users;
+                $users = collect();
                 $users->push($this->owner);
                 if ($this->responsible) {
                     $users->push($this->responsible);
                 }
+                if ($this->developer) {
+                    $users->push($this->developer);
+                }
                 return $users->unique('id');
             }
         );
---FILE---
@@ -82,10 +82,6 @@ public function projectsOwning(): HasMany
         return $this->hasMany(Project::class, 'owner_id', 'id');
     }
 
-    public function projectsAffected(): BelongsToMany
-    {
-        return $this->belongsToMany(Project::class, 'project_users', 'user_id', 'project_id')->withPivot(['role']);
-    }
 
     public function favoriteProjects(): BelongsToMany
     {
---FILE---
@@ -31,11 +31,7 @@ public function viewAny(User $user)
     public function view(User $user, Project $project)
     {
         return $user->can('View project')
-            && (
-                $project->owner_id === $user->id
-                ||
-                $project->users()->where('users.id', $user->id)->count()
-            );
+            && $project->owner_id === $user->id;
     }
 
     /**
@@ -59,13 +55,7 @@ public function create(User $user)
     public function update(User $user, Project $project)
     {
         return $user->can('Update project')
-            && (
-                $project->owner_id === $user->id
-                ||
-                $project->users()->where('users.id', $user->id)
-                    ->where('role', config('system.projects.affectations.roles.can_manage'))
-                    ->count()
-            );
+            && $project->owner_id === $user->id;
     }
 
     /**
---FILE---
@@ -42,10 +42,9 @@ public function view(User $user, Ticket $ticket)
         return $user->can('View ticket')
             && (
                 $ticket->owner_id === $user->id
-                ||
-                $ticket->responsible_id === $user->id
-                ||
-                $ticket->project->users()->where('users.id', $user->id)->count()
+                || $ticket->responsible_id === $user->id
+                || $ticket->developer_id === $user->id
+                || ($ticket->project && $ticket->project->owner_id === $user->id)
             );
     }
 
@@ -77,12 +76,9 @@ public function update(User $user, Ticket $ticket)
         return $user->can('Update ticket')
             && (
                 $ticket->owner_id === $user->id
-                ||
-                $ticket->responsible_id === $user->id
-                ||
-                $ticket->project->users()->where('users.id', $user->id)->count()
-                ||
-                ($ticket->project && $ticket->project->owner_id === $user->id) // Project owner can update
+                || $ticket->responsible_id === $user->id
+                || $ticket->developer_id === $user->id
+                || ($ticket->project && $ticket->project->owner_id === $user->id)
             );
     }
 
---FILE---
@@ -7,7 +7,6 @@ INSERT INTO `migrations` (`id`, `migration`, `batch`) VALUES
 (6, '2022_11_02_113007_create_permission_tables', 1),
 (7, '2022_11_02_124027_create_project_statuses_table', 1),
 (8, '2022_11_02_124028_create_projects_table', 1),
-(9, '2022_11_02_131753_create_project_users_table', 1),
 (10, '2022_11_02_134510_create_media_table', 1),
 (11, '2022_11_02_152359_create_project_favorites_table', 1),
 (12, '2022_11_02_193241_create_ticket_statuses_table', 1),
---FILE---
@@ -0,0 +1,22 @@
+<?php
+
+use Illuminate\Database\Migrations\Migration;
+use Illuminate\Database\Schema\Blueprint;
+use Illuminate\Support\Facades\Schema;
+
+return new class extends Migration {
+    public function up()
+    {
+        Schema::table('tickets', function (Blueprint $table) {
+            $table->foreignId('developer_id')->nullable()->after('responsible_id')->constrained('users');
+        });
+    }
+
+    public function down()
+    {
+        Schema::table('tickets', function (Blueprint $table) {
+            $table->dropForeign(['developer_id']);
+            $table->dropColumn('developer_id');
+        });
+    }
+};
---FILE---
@@ -4,14 +4,13 @@
 use Illuminate\Database\Schema\Blueprint;
 use Illuminate\Support\Facades\Schema;
 
-return new class extends Migration
-{
-    /**
-     * Run the migrations.
-     *
-     * @return void
-     */
+return new class extends Migration {
     public function up()
+    {
+        Schema::dropIfExists('project_users');
+    }
+
+    public function down()
     {
         Schema::create('project_users', function (Blueprint $table) {
             $table->id();
@@ -21,14 +20,4 @@ public function up()
             $table->timestamps();
         });
     }
-
-    /**
-     * Reverse the migrations.
-     *
-     * @return void
-     */
-    public function down()
-    {
-        Schema::dropIfExists('project_users');
-    }
 };
---FILE---
@@ -277,20 +277,6 @@ CREATE TABLE `project_statuses` (
 
 -- --------------------------------------------------------
 
---
--- Structure de la table `project_users`
---
-
-CREATE TABLE `project_users` (
-                                 `id` bigint(20) UNSIGNED NOT NULL,
-                                 `user_id` bigint(20) UNSIGNED NOT NULL,
-                                 `project_id` bigint(20) UNSIGNED NOT NULL,
-                                 `role` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
-                                 `created_at` timestamp NULL DEFAULT NULL,
-                                 `updated_at` timestamp NULL DEFAULT NULL
-) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
-
--- --------------------------------------------------------
 
 --
 -- Structure de la table `roles`
@@ -675,16 +661,6 @@ ALTER TABLE `project_favorites`
 ALTER TABLE `project_statuses`
     ADD PRIMARY KEY (`id`);
 
---
--- Index pour la table `project_users`
---
-ALTER TABLE `project_users`
-    ADD PRIMARY KEY (`id`),
-    ADD KEY `project_users_user_id_foreign` (`user_id`),
-    ADD KEY `project_users_project_id_foreign` (`project_id`);
-
---
--- Index pour la table `roles`
 --
 ALTER TABLE `roles`
     ADD PRIMARY KEY (`id`),
@@ -884,12 +860,6 @@ ALTER TABLE `project_favorites`
 ALTER TABLE `project_statuses`
     MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT;
 
---
--- AUTO_INCREMENT pour la table `project_users`
---
-ALTER TABLE `project_users`
-    MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT;
-
 --
 -- AUTO_INCREMENT pour la table `roles`
 --
@@ -1017,12 +987,6 @@ ALTER TABLE `project_favorites`
     ADD CONSTRAINT `project_favorites_project_id_foreign` FOREIGN KEY (`project_id`) REFERENCES `projects` (`id`),
     ADD CONSTRAINT `project_favorites_user_id_foreign` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`);
 
---
--- Contraintes pour la table `project_users`
---
-ALTER TABLE `project_users`
-    ADD CONSTRAINT `project_users_project_id_foreign` FOREIGN KEY (`project_id`) REFERENCES `projects` (`id`),
-    ADD CONSTRAINT `project_users_user_id_foreign` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`);
 
 --
 -- Contraintes pour la table `role_has_permissions`
---FILE---
@@ -270,7 +270,6 @@ class="w-8 h-8 bg-cover bg-center bg-no-repeat"></div>
     public static function getRelations(): array
     {
         return [
-            RelationManagers\UsersRelationManager::class,
             RelationManagers\StatusesRelationManager::class,
         ];
     }
---FILE---
@@ -1,92 +0,0 @@
-<?php
-
-namespace App\Filament\Resources\ProjectResource\RelationManagers;
-
-use Filament\Forms;
-use Filament\Resources\Form;
-use Filament\Resources\RelationManagers\RelationManager;
-use Filament\Resources\Table;
-use Filament\Tables;
-use Illuminate\Database\Eloquent\Model;
-
-class UsersRelationManager extends RelationManager
-{
-    protected static string $relationship = 'users';
-
-    protected static ?string $recordTitleAttribute = 'name';
-
-    protected static ?string $inverseRelationship = 'projectsAffected';
-
-    public static function attach(Form $form): Form
-    {
-        return $form
-            ->schema([]);
-    }
-
-    public static function table(Table $table): Table
-    {
-        return $table
-            ->columns([
-                Tables\Columns\TextColumn::make('name')
-                    ->label(__('User full name'))
-                    ->searchable()
-                    ->sortable(),
-
-                Tables\Columns\BadgeColumn::make('pivot.role')
-                    ->label(__('User role'))
-                    ->enum(config('system.projects.affectations.roles.list'))
-                    ->colors(config('system.projects.affectations.roles.colors'))
-                    ->searchable()
-                    ->sortable(),
-            ])
-            ->filters([
-                //
-            ])
-            ->headerActions([
-                Tables\Actions\CreateAction::make(),
-                Tables\Actions\AttachAction::make()
-                    ->preloadRecordSelect()
-                    ->form(fn (Tables\Actions\AttachAction $action): array => [
-                        $action->getRecordSelect(),
-                        Forms\Components\Select::make('role')
-                            ->label(__('User role'))
-                            ->searchable()
-                            ->default(fn () => config('system.projects.affectations.roles.default'))
-                            ->options(fn () => config('system.projects.affectations.roles.list'))
-                            ->required(),
-                    ]),
-            ])
-            ->actions([
-                Tables\Actions\EditAction::make()
-                    ->modalWidth('xl')
-                    ->form(fn (Tables\Actions\EditAction $action): array => [
-                        Forms\Components\Select::make('role')
-                            ->label(__('User role'))
-                            ->searchable()
-                            ->options(fn () => config('system.projects.affectations.roles.list'))
-                            ->required(),
-                    ]),
-                Tables\Actions\DeleteAction::make(),
-                Tables\Actions\DetachAction::make(),
-            ])
-            ->bulkActions([
-                Tables\Actions\DeleteBulkAction::make(),
-                Tables\Actions\DetachBulkAction::make(),
-            ]);
-    }
-
-    protected function canCreate(): bool
-    {
-        return false;
-    }
-
-    protected function canDelete(Model $record): bool
-    {
-        return false;
-    }
-
-    protected function canDeleteAny(): bool
-    {
-        return false;
-    }
-}
---FILE---
@@ -4,7 +4,6 @@
 
 use App\Models\Project;
 use App\Models\ProjectStatus;
-use App\Models\ProjectUser;
 use App\Models\Ticket;
 use App\Models\TicketPriority;
 use App\Models\TicketStatus;
---FILE---
@@ -58,7 +58,7 @@ protected function getFormSchema(): array
                                 ->reactive()
                                 ->afterStateUpdated(fn () => $this->search())
                                 ->helperText(__("Choose a project to show it's board"))
-                                ->options(fn() => Project::where('owner_id', auth()->user()->id)
+                                ->options(fn() => Project::accessibleBy(auth()->user())
                                     ->pluck('name', 'id')->toArray()),
                         ]),
                 ]),
---FILE---
@@ -33,7 +33,7 @@ public function mount(Project $project)
         $this->project = $project;
         if ($this->project->type === 'scrum') {
             $this->redirect(route('filament.pages.scrum/{project}', ['project' => $project]));
-        } elseif ($this->project->owner_id != auth()->user()->id) {
+        } elseif (!auth()->user()->can('view', $this->project)) {
             abort(403);
         }
         $this->form->fill();
---FILE---
@@ -123,6 +123,6 @@ public function closeDialog(bool $refresh): void
 
     private function projectQuery(): Builder
     {
-        return Project::where('owner_id', auth()->user()->id);
+        return Project::accessibleBy(auth()->user());
     }
 }
---FILE---
@@ -33,7 +33,7 @@ public function mount(Project $project)
         $this->project = $project;
         if ($this->project->type !== 'scrum') {
             $this->redirect(route('filament.pages.kanban/{project}', ['project' => $project]));
-        } elseif ($this->project->owner_id != auth()->user()->id) {
+        } elseif (!auth()->user()->can('view', $this->project)) {
             abort(403);
         }
         $this->form->fill();
---FILE---
@@ -21,6 +21,6 @@ protected function getActions(): array
     protected function getTableQuery(): Builder
     {
         return parent::getTableQuery()
-            ->where('owner_id', auth()->user()->id);
+            ->accessibleBy(auth()->user());
     }
 }
---FILE---
@@ -25,13 +25,15 @@ protected function getActions(): array
 
     protected function getTableQuery(): Builder
     {
+        $clientIds = auth()->user()->clients()->pluck('clients.id');
         return parent::getTableQuery()
-            ->where(function ($query) {
+            ->where(function ($query) use ($clientIds) {
                 return $query->where('owner_id', auth()->user()->id)
                     ->orWhere('responsible_id', auth()->user()->id)
                     ->orWhere('developer_id', auth()->user()->id)
-                    ->orWhereHas('project', function ($query) {
-                        return $query->where('owner_id', auth()->user()->id);
+                    ->orWhereHas('project', function ($query) use ($clientIds) {
+                        return $query->where('owner_id', auth()->user()->id)
+                            ->orWhereIn('client_id', $clientIds);
                     });
             });
     }
---FILE---
@@ -40,14 +40,16 @@ protected function isTablePaginationEnabled(): bool
 
     protected function getTableQuery(): Builder
     {
+        $clientIds = auth()->user()->clients()->pluck('clients.id');
         return TicketActivity::query()
             ->limit(5)
-            ->whereHas('ticket', function ($query) {
+            ->whereHas('ticket', function ($query) use ($clientIds) {
                 return $query->where('owner_id', auth()->user()->id)
                     ->orWhere('responsible_id', auth()->user()->id)
                     ->orWhere('developer_id', auth()->user()->id)
-                    ->orWhereHas('project', function ($query) {
-                        return $query->where('owner_id', auth()->user()->id);
+                    ->orWhereHas('project', function ($query) use ($clientIds) {
+                        return $query->where('owner_id', auth()->user()->id)
+                            ->orWhereIn('client_id', $clientIds);
                     });
             })
             ->latest();
---FILE---
@@ -39,14 +39,16 @@ protected function isTablePaginationEnabled(): bool
 
     protected function getTableQuery(): Builder
     {
+        $clientIds = auth()->user()->clients()->pluck('clients.id');
         return TicketComment::query()
             ->limit(5)
-            ->whereHas('ticket', function ($query) {
+            ->whereHas('ticket', function ($query) use ($clientIds) {
                 return $query->where('owner_id', auth()->user()->id)
                     ->orWhere('responsible_id', auth()->user()->id)
                     ->orWhere('developer_id', auth()->user()->id)
-                    ->orWhereHas('project', function ($query) {
-                        return $query->where('owner_id', auth()->user()->id);
+                    ->orWhereHas('project', function ($query) use ($clientIds) {
+                        return $query->where('owner_id', auth()->user()->id)
+                            ->orWhereIn('client_id', $clientIds);
                     });
             })
             ->latest();
---FILE---
@@ -41,14 +41,16 @@ protected function isTablePaginationEnabled(): bool
 
     protected function getTableQuery(): Builder
     {
+        $clientIds = auth()->user()->clients()->pluck('clients.id');
         return TicketNote::query()
             ->limit(5)
-            ->whereHas('ticket', function ($query) {
+            ->whereHas('ticket', function ($query) use ($clientIds) {
                 return $query->where('owner_id', auth()->user()->id)
                     ->orWhere('responsible_id', auth()->user()->id)
                     ->orWhere('developer_id', auth()->user()->id)
-                    ->orWhereHas('project', function ($query) {
-                        return $query->where('owner_id', auth()->user()->id);
+                    ->orWhereHas('project', function ($query) use ($clientIds) {
+                        return $query->where('owner_id', auth()->user()->id)
+                            ->orWhereIn('client_id', $clientIds);
                     });
             })
             ->latest();
---FILE---
@@ -34,9 +34,8 @@ protected function isTablePaginationEnabled(): bool
 
     protected function getTableQuery(): Builder
     {
-        return Project::query()
+        return Project::accessibleBy(auth()->user())
             ->limit(5)
-            ->where('owner_id', auth()->user()->id)
             ->latest();
     }
 
---FILE---
@@ -29,14 +29,16 @@ public static function canView(): bool
 
     protected function getTableQuery(): Builder
     {
+        $clientIds = auth()->user()->clients()->pluck('clients.id');
         return Ticket::query()
             ->limit(5)
-            ->where(function ($query) {
+            ->where(function ($query) use ($clientIds) {
                 return $query->where('owner_id', auth()->user()->id)
                     ->orWhere('responsible_id', auth()->user()->id)
                     ->orWhere('developer_id', auth()->user()->id)
-                    ->orWhereHas('project', function ($query) {
-                        return $query->where('owner_id', auth()->user()->id);
+                    ->orWhereHas('project', function ($query) use ($clientIds) {
+                        return $query->where('owner_id', auth()->user()->id)
+                            ->orWhereIn('client_id', $clientIds);
                     });
             })
             ->latest();
---FILE---
@@ -127,12 +127,14 @@ public function getRecords(): Collection
         if ($this->includeNotAffectedTickets) {
             $query->whereNull('responsible_id');
         }
-        $query->where(function ($query) {
+        $clientIds = auth()->user()->clients()->pluck('clients.id');
+        $query->where(function ($query) use ($clientIds) {
             return $query->where('owner_id', auth()->user()->id)
                 ->orWhere('responsible_id', auth()->user()->id)
                 ->orWhere('developer_id', auth()->user()->id)
-                ->orWhereHas('project', function ($query) {
-                    return $query->where('owner_id', auth()->user()->id);
+                ->orWhereHas('project', function ($query) use ($clientIds) {
+                    return $query->where('owner_id', auth()->user()->id)
+                        ->orWhereIn('client_id', $clientIds);
                 });
         });
         return $query->get()
---FILE---
@@ -20,7 +20,7 @@ class DataController extends Controller
      */
     public function data(Project $project): JsonResponse
     {
-        $project = Project::where('owner_id', auth()->user()->id)
+        $project = Project::accessibleBy(auth()->user())
             ->where('id', $project->id)
             ->first();
         if (!$project) {
---FILE---
@@ -79,7 +79,7 @@ protected function getFormSchema(): array
                                 ->reactive()
                                 ->disabled($this->project != null)
                                 ->columnSpan(2)
-                                ->options(fn() => Project::where('owner_id', auth()->user()->id)
+                                ->options(fn() => Project::accessibleBy(auth()->user())
                                     ->pluck('name', 'id')->toArray()
                                 )
                                 ->afterStateUpdated(fn(Closure $get) => $this->initProject($get('project_id')))
---FILE---
@@ -9,6 +9,7 @@
 use Illuminate\Database\Eloquent\Relations\HasMany;
 use App\Models\Sprint;
 use Illuminate\Database\Eloquent\SoftDeletes;
+use App\Models\User;
 use Spatie\MediaLibrary\HasMedia;
 use Spatie\MediaLibrary\InteractsWithMedia;
 
@@ -56,6 +57,13 @@ public function epics(): HasMany
         return $this->hasMany(Epic::class, 'project_id', 'id');
     }
 
+    public function scopeAccessibleBy($query, User $user)
+    {
+        $clientIds = $user->clients()->pluck('clients.id');
+        return $query->where('owner_id', $user->id)
+            ->orWhereIn('client_id', $clientIds);
+    }
+
 
     public function epicsFirstDate(): Attribute
     {
---FILE---
@@ -113,6 +113,11 @@ public function clients(): BelongsToMany
         return $this->belongsToMany(Client::class, 'user_clients', 'user_id', 'client_id');
     }
 
+    public function belongsToClient(int $clientId): bool
+    {
+        return $this->clients()->where('clients.id', $clientId)->exists();
+    }
+
     public function totalLoggedInHours(): Attribute
     {
         return new Attribute(
---FILE---
@@ -31,7 +31,10 @@ public function viewAny(User $user)
     public function view(User $user, Project $project)
     {
         return $user->can('View project')
-            && $project->owner_id === $user->id;
+            && (
+                $project->owner_id === $user->id
+                || $user->belongsToClient($project->client_id)
+            );
     }
 
     /**
@@ -42,7 +45,7 @@ public function view(User $user, Project $project)
      */
     public function create(User $user)
     {
-        return $user->can('Create project');
+        return $user->hasRole('Project Manager') && $user->can('Create project');
     }
 
     /**
@@ -54,8 +57,12 @@ public function create(User $user)
      */
     public function update(User $user, Project $project)
     {
-        return $user->can('Update project')
-            && $project->owner_id === $user->id;
+        return $user->hasRole('Project Manager')
+            && $user->can('Update project')
+            && (
+                $project->owner_id === $user->id
+                || $user->belongsToClient($project->client_id)
+            );
     }
 
     /**
@@ -67,6 +74,11 @@ public function update(User $user, Project $project)
      */
     public function delete(User $user, Project $project)
     {
-        return $user->can('Delete project');
+        return $user->hasRole('Project Manager')
+            && $user->can('Delete project')
+            && (
+                $project->owner_id === $user->id
+                || $user->belongsToClient($project->client_id)
+            );
     }
 }
---FILE---
@@ -31,11 +31,13 @@ public function viewAny(User $user)
     public function view(User $user, Ticket $ticket)
     {
         if ($user->hasRole('Customer')) {
-            return $user->can('View ticket') && $ticket->owner_id === $user->id;
+            return $user->can('View ticket') && (
+                $ticket->owner_id === $user->id
+                || $user->belongsToClient($ticket->client_id)
+            );
         }
 
-        // Project Owners can view all tickets in their project
-        if ($ticket->project && $ticket->project->owner_id === $user->id) {
+        if ($ticket->project && ($ticket->project->owner_id === $user->id || $user->belongsToClient($ticket->project->client_id))) {
             return $user->can('View ticket');
         }
 
@@ -44,7 +46,6 @@ public function view(User $user, Ticket $ticket)
                 $ticket->owner_id === $user->id
                 || $ticket->responsible_id === $user->id
                 || $ticket->developer_id === $user->id
-                || ($ticket->project && $ticket->project->owner_id === $user->id)
             );
     }
 
@@ -70,15 +71,18 @@ public function create(User $user)
     public function update(User $user, Ticket $ticket)
     {
         if ($user->hasRole('Customer')) {
-            return $user->can('Update ticket') && $ticket->owner_id === $user->id;
+            return false;
+        }
+
+        if ($ticket->project && ($ticket->project->owner_id === $user->id || $user->belongsToClient($ticket->project->client_id))) {
+            return $user->can('Update ticket');
         }
 
         return $user->can('Update ticket')
             && (
                 $ticket->owner_id === $user->id
                 || $ticket->responsible_id === $user->id
                 || $ticket->developer_id === $user->id
-                || ($ticket->project && $ticket->project->owner_id === $user->id)
             );
     }
 
---FILE---
@@ -2,7 +2,7 @@
 
 namespace App\Filament\Pages;
 
-use App\Models\Project;
+use App\Models\Sprint;
 use Filament\Forms\Components\Card;
 use Filament\Forms\Components\Grid;
 use Filament\Forms\Components\Select;
@@ -25,7 +25,7 @@ class Board extends Page implements HasForms
 
     protected function getSubheading(): string|Htmlable|null
     {
-        return __("In this section you can choose one of your projects to show it's Scrum or Kanban board");
+        return __("In this section you can choose one of your sprints to show its board");
     }
 
     public function mount(): void
@@ -51,14 +51,14 @@ protected function getFormSchema(): array
                     Grid::make()
                         ->columns(1)
                         ->schema([
-                            Select::make('project')
-                                ->label(__('Project'))
+                            Select::make('sprint')
+                                ->label(__('Sprint'))
                                 ->required()
                                 ->searchable()
                                 ->reactive()
                                 ->afterStateUpdated(fn () => $this->search())
-                                ->helperText(__("Choose a project to show it's board"))
-                                ->options(fn() => Project::accessibleBy(auth()->user())
+                                ->helperText(__("Choose a sprint to show its board"))
+                                ->options(fn() => Sprint::accessibleBy(auth()->user())
                                     ->pluck('name', 'id')->toArray()),
                         ]),
                 ]),
@@ -68,11 +68,7 @@ protected function getFormSchema(): array
     public function search(): void
     {
         $data = $this->form->getState();
-        $project = Project::find($data['project']);
-        if ($project->type === "scrum") {
-            $this->redirect(route('filament.pages.scrum/{project}', ['project' => $project]));
-        } else {
-            $this->redirect(route('filament.pages.kanban/{project}', ['project' => $project]));
-        }
+        $sprint = Sprint::find($data['sprint']);
+        $this->redirect(route('filament.pages.sprint-board/{sprint}', ['sprint' => $sprint]));
     }
 }
---FILE---
@@ -0,0 +1,61 @@
+<?php
+
+namespace App\Filament\Pages;
+
+use App\Helpers\KanbanScrumHelper;
+use App\Models\Sprint;
+use Filament\Facades\Filament;
+use Filament\Forms\Concerns\InteractsWithForms;
+use Filament\Forms\Contracts\HasForms;
+use Filament\Pages\Actions\Action;
+use Filament\Pages\Page;
+use Illuminate\Contracts\Support\Htmlable;
+
+class SprintBoard extends Page implements HasForms
+{
+    use InteractsWithForms, KanbanScrumHelper;
+
+    protected static ?string $slug = 'sprint-board/{sprint}';
+
+    protected static string $view = 'filament.pages.kanban';
+
+    protected static bool $shouldRegisterNavigation = false;
+
+    protected $listeners = [
+        'recordUpdated',
+        'closeTicketDialog',
+    ];
+
+    public function mount(Sprint $sprint): void
+    {
+        $this->sprint = $sprint;
+        if (!auth()->user()->can('view', $sprint)) {
+            abort(403);
+        }
+        $this->form->fill();
+    }
+
+    protected function getActions(): array
+    {
+        return [
+            Action::make('refresh')
+                ->button()
+                ->label(__('Refresh'))
+                ->color('secondary')
+                ->action(function () {
+                    $this->getRecords();
+                    Filament::notify('success', __('Kanban board updated'));
+                }),
+        ];
+    }
+
+    protected function getHeading(): string|Htmlable
+    {
+        return $this->kanbanHeading();
+    }
+
+    protected function getFormSchema(): array
+    {
+        return $this->formSchema();
+    }
+}
---FILE---
@@ -28,6 +28,11 @@ protected static function getNavigationGroup(): ?string
         return __('Timesheet');
     }
 
+    protected static function shouldRegisterNavigation(): bool
+    {
+        return !auth()->user()->hasRole('Customer');
+    }
+
     public function mount(): void
     {
         $this->form->fill();
---FILE---
@@ -36,6 +36,11 @@ protected static function getNavigationGroup(): ?string
         return __('Management');
     }
 
+    protected static function shouldRegisterNavigation(): bool
+    {
+        return !auth()->user()->hasRole('Customer');
+    }
+
     public static function form(Form $form): Form
     {
         return $form
---FILE---
@@ -16,4 +16,9 @@ protected function getActions(): array
             Actions\CreateAction::make(),
         ];
     }
+
+    protected function getTableQuery(): \Illuminate\Database\Eloquent\Builder
+    {
+        return parent::getTableQuery()->accessibleBy(auth()->user());
+    }
 }
---FILE---
@@ -77,9 +77,8 @@ public static function form(Form $form): Form
                                             );
                                         }
                                     })
-                                    ->options(fn() => Project::where('owner_id', auth()->user()->id)
-                                        ->pluck('name', 'id')->toArray()
-                                    )
+                                    ->options(fn() => Project::accessibleBy(auth()->user())
+                                        ->pluck('name', 'id')->toArray())
                                     ->default(fn() => request()->get('project'))
                                     ->required(),
                                 Forms\Components\Select::make('epic_id')
@@ -348,7 +347,7 @@ public static function table(Table $table): Table
                 Tables\Filters\SelectFilter::make('project_id')
                     ->label(__('Project'))
                     ->multiple()
-                    ->options(fn() => Project::where('owner_id', auth()->user()->id)
+                    ->options(fn() => Project::accessibleBy(auth()->user())
                         ->pluck('name', 'id')->toArray()),
 
                 Tables\Filters\SelectFilter::make('code')
---FILE---
@@ -98,9 +98,9 @@ protected function getActions(): array
                 ->modalHeading(__('Log worked time'))
                 ->modalSubheading(__('Use the following form to add your worked time in this ticket.'))
                 ->modalButton(__('Log'))
-                ->visible(fn() => in_array(
+                ->visible(fn() => !auth()->user()->hasRole('Customer') && in_array(
                     auth()->user()->id,
-                    [$this->record->owner_id, $this->record->responsible_id]
+                    [$this->record->owner_id, $this->record->responsible_id, $this->record->developer_id]
                 ))
                 ->form([
                     TimePicker::make('time')
---FILE---
@@ -7,6 +7,7 @@
 use App\Models\TicketPriority;
 use App\Models\TicketStatus;
 use App\Models\TicketType;
+use App\Models\Sprint;
 use App\Models\User;
 use Filament\Facades\Filament;
 use Filament\Forms\Components\Grid;
@@ -23,6 +24,7 @@ trait KanbanScrumHelper
     public bool $sortable = true;
 
     public Project|null $project = null;
+    public \App\Models\Sprint|null $sprint = null;
 
     public $users = [];
     public $types = [];
@@ -81,7 +83,14 @@ class="ml-2 bg-gray-800 px-3 py-2 text-white rounded hover:bg-gray-900
     public function getStatuses(): Collection
     {
         $query = TicketStatus::query();
-        if ($this->project && $this->project->status_type === 'custom') {
+        if ($this->sprint && $this->sprint->epic?->project) {
+            $project = $this->sprint->epic->project;
+            if ($project->status_type === 'custom') {
+                $query->where('project_id', $project->id);
+            } else {
+                $query->whereNull('project_id');
+            }
+        } elseif ($this->project && $this->project->status_type === 'custom') {
             $query->where('project_id', $this->project->id);
         } else {
             $query->whereNull('project_id');
@@ -93,6 +102,11 @@ public function getStatuses(): Collection
                 if ($this->project) {
                     $query->where('project_id', $this->project->id);
                 }
+                if ($this->sprint) {
+                    $query->where('sprint_id', $this->sprint->id);
+                } elseif ($this->project && $this->project->type === 'scrum') {
+                    $query->where('sprint_id', $this->project->currentSprint->id);
+                }
                 $query->where('status_id', $item->id);
                 return [
                     'id' => $item->id,
@@ -107,11 +121,15 @@ public function getStatuses(): Collection
     public function getRecords(): Collection
     {
         $query = Ticket::query();
-        if ($this->project->type === 'scrum') {
+        if ($this->sprint) {
+            $query->where('sprint_id', $this->sprint->id);
+        } elseif ($this->project && $this->project->type === 'scrum') {
             $query->where('sprint_id', $this->project->currentSprint->id);
         }
         $query->with(['project', 'owner', 'responsible', 'status', 'type', 'priority', 'epic']);
-        $query->where('project_id', $this->project->id);
+        if ($this->project) {
+            $query->where('project_id', $this->project->id);
+        }
         if (sizeof($this->users)) {
             $query->where(function ($query) {
                 return $query->whereIn('owner_id', $this->users)
@@ -156,6 +174,9 @@ public function getRecords(): Collection
 
     public function recordUpdated(int $record, int $newIndex, int $newStatus): void
     {
+        if (auth()->user()->hasRole('Customer')) {
+            return;
+        }
         $ticket = Ticket::find($record);
         if ($ticket) {
             $ticket->order = $newIndex;
@@ -203,7 +224,9 @@ class="text-primary-500 text-xs font-medium hover:underline">';
         $heading .= '</a>';
         $heading .= '<div class="flex flex-col gap-1">';
         $heading .= '<span>' . __('Kanban');
-        if ($this->project) {
+        if ($this->sprint) {
+            $heading .= ' - ' . $this->sprint->name . '</span>';
+        } elseif ($this->project) {
             $heading .= ' - ' . $this->project->name . '</span>';
         } else {
             $heading .= '</span><span class="text-xs text-gray-400">'
@@ -224,7 +247,9 @@ class="text-primary-500 text-xs font-medium hover:underline">';
         $heading .= '</a>';
         $heading .= '<div class="flex flex-col gap-1">';
         $heading .= '<span>' . __('Scrum');
-        if ($this->project) {
+        if ($this->sprint) {
+            $heading .= ' - ' . $this->sprint->name . '</span>';
+        } elseif ($this->project) {
             $heading .= ' - ' . $this->project->name . '</span>';
         } else {
             $heading .= '</span><span class="text-xs text-gray-400">'
@@ -238,7 +263,21 @@ class="text-primary-500 text-xs font-medium hover:underline">';
 
     protected function scrumSubHeading(): string|Htmlable|null
     {
-        if ($this->project?->currentSprint) {
+        if ($this->sprint) {
+            return new HtmlString(
+                '<div class="w-full flex flex-col gap-1">'
+                . '<div class="w-full flex items-center gap-2">'
+                . '<span class="bg-danger-500 px-2 py-1 rounded text-white text-sm">'
+                . $this->sprint->name
+                . '</span>'
+                . '<span class="text-xs text-gray-400">'
+                . __('Starts at:') . ' ' . $this->sprint->starts_at->format(__('Y-m-d')) . ' - '
+                . __('Ends at:') . ' ' . $this->sprint->ends_at->format(__('Y-m-d'))
+                . '</span>'
+                . '</div>'
+                . '</div>'
+            );
+        } elseif ($this->project?->currentSprint) {
             return new HtmlString(
                 '<div class="w-full flex flex-col gap-1">'
                 . '<div class="w-full flex items-center gap-2">'
---FILE---
@@ -19,7 +19,7 @@ class Project extends Model implements HasMedia
 
     protected $fillable = [
         'name', 'description', 'status_id', 'owner_id', 'ticket_prefix',
-        'status_type', 'type'
+        'status_type', 'type', 'client_id'
     ];
 
     protected $appends = [
---FILE---
@@ -8,6 +8,7 @@
 use Illuminate\Database\Eloquent\Model;
 use Illuminate\Database\Eloquent\Relations\BelongsTo;
 use Illuminate\Database\Eloquent\Relations\HasMany;
+use App\Models\User;
 use Illuminate\Database\Eloquent\SoftDeletes;
 
 class Sprint extends Model
@@ -49,6 +50,12 @@ public function client(): BelongsTo
         return $this->belongsTo(Client::class, 'client_id', 'id');
     }
 
+    public function scopeAccessibleBy($query, User $user)
+    {
+        $clientIds = $user->clients()->pluck('clients.id');
+        return $query->whereIn('client_id', $clientIds);
+    }
+
     public function tickets(): HasMany
     {
         return $this->hasMany(Ticket::class, 'sprint_id', 'id');
---FILE---
@@ -23,7 +23,7 @@ class Ticket extends Model implements HasMedia
     protected $fillable = [
         'name', 'content', 'owner_id', 'responsible_id', 'developer_id',
         'status_id', 'project_id', 'code', 'order', 'type_id',
-        'priority_id', 'estimation', 'epic_id', 'sprint_id'
+        'priority_id', 'estimation', 'epic_id', 'sprint_id', 'client_id'
     ];
 
     public static function boot()
---FILE---
@@ -23,33 +23,35 @@ class="relative w-full bg-inherit px-5 py-3 text-base cursor-pointer text-gray-5
     </div>
 
     @push('scripts')
-        <script src="{{ asset('js/Sortable.js') }}"></script>
-        <script>
-
-            (() => {
-                let record;
-                @foreach($this->getStatuses() as $status)
-                    record = document.querySelector('#status-records-{{ $status['id'] }}');
-
-                    Sortable.create(record, {
-                        group: {
-                            name: 'status-{{ $status['id'] }}',
-                            pull: true,
-                            put: true
-                        },
-                        handle: '.handle',
-                        animation: 100,
-                        onEnd: function (evt) {
-                            Livewire.emit('recordUpdated',
-                                +evt.clone.dataset.id, // id
-                                +evt.newIndex, // newIndex
-                                +evt.to.dataset.status, // newStatus
-                            );
-                        },
-                    })
-                @endforeach
-            })();
-        </script>
+        @unless(auth()->user()->hasRole('Customer'))
+            <script src="{{ asset('js/Sortable.js') }}"></script>
+            <script>
+
+                (() => {
+                    let record;
+                    @foreach($this->getStatuses() as $status)
+                        record = document.querySelector('#status-records-{{ $status['id'] }}');
+
+                        Sortable.create(record, {
+                            group: {
+                                name: 'status-{{ $status['id'] }}',
+                                pull: true,
+                                put: true
+                            },
+                            handle: '.handle',
+                            animation: 100,
+                            onEnd: function (evt) {
+                                Livewire.emit('recordUpdated',
+                                    +evt.clone.dataset.id,
+                                    +evt.newIndex,
+                                    +evt.to.dataset.status,
+                                );
+                            },
+                        })
+                    @endforeach
+                })();
+            </script>
+        @endunless
     @endpush
 
 </x-filament::page>
---FILE---
@@ -1,7 +1,9 @@
 <div class="kanban-record" data-id="{{ $record['id'] }}">
-    <button type="button" class="handle">
-        <x-heroicon-o-arrows-expand class="w-5 h-5" />
-    </button>
+    @unless(auth()->user()->hasRole('Customer'))
+        <button type="button" class="handle">
+            <x-heroicon-o-arrows-expand class="w-5 h-5" />
+        </button>
+    @endunless
     <div class="record-info">
         @if($this->isMultiProject())
             <span class="record-subtitle">
---FILE---
@@ -164,9 +164,6 @@ public static function table(Table $table): Table
                     ->icon('heroicon-o-play')
                     ->action(function (Sprint $record) {
                         $now = now();
-                        Sprint::whereNotNull('started_at')
-                            ->whereNull('ended_at')
-                            ->update(['ended_at' => $now]);
                         $record->started_at = $now;
                         $record->save();
                         Filament::notify('success', __('Sprint started at').' '.$now);
---FILE---
@@ -136,6 +136,12 @@ public static function form(Form $form): Form
                                             ->options(fn() => User::role(['Developer', 'Project Manager'])->pluck('name', 'id')->toArray()),
                                     ]),
 
+                                Forms\Components\Toggle::make('send_email')
+                                    ->label(__('Send email'))
+                                    ->default(true)
+                                    ->columnSpan(2)
+                                    ->visible(fn($livewire) => $livewire instanceof CreateRecord),
+
                                 Forms\Components\Grid::make()
                                     ->columns(3)
                                     ->columnSpan(2)
---FILE---
@@ -6,6 +6,8 @@
 use Filament\Pages\Actions;
 use Filament\Resources\Pages\CreateRecord;
 use Illuminate\Support\Facades\Auth;
+use Illuminate\Support\Arr;
+use App\Models\Ticket;
 
 class CreateTicket extends CreateRecord
 {
@@ -20,4 +22,14 @@ protected function mutateFormDataBeforeCreate(array $data): array
 
         return $data;
     }
+
+    protected function handleRecordCreation(array $data): \Illuminate\Database\Eloquent\Model
+    {
+        $sendEmail = Arr::pull($data, 'send_email', true);
+        $ticket = new Ticket($data);
+        $ticket->sendEmail = (bool) $sendEmail;
+        $ticket->save();
+
+        return $ticket;
+    }
 }
---FILE---
@@ -67,11 +67,12 @@ public static function form(Form $form): Form
                                     ->columns(3)
                                     ->relationship('clients', 'name'),
 
-                                Forms\Components\CheckboxList::make('roles')
-                                    ->label(__('Permission roles'))
+                                Forms\Components\Select::make('role_id')
+                                    ->label(__('Permission role'))
+                                    ->searchable()
                                     ->required()
-                                    ->columns(3)
-                                    ->relationship('roles', 'name'),
+                                    ->options(\App\Models\Role::all()->pluck('name', 'id')->toArray())
+                                    ->default(fn($record) => $record?->roles->first()?->id),
                             ]),
                     ])
             ]);
@@ -95,9 +96,8 @@ public static function table(Table $table): Table
                     ->label(__('Clients'))
                     ->limit(5),
 
-                Tables\Columns\TagsColumn::make('roles.name')
-                    ->label(__('Roles'))
-                    ->limit(2),
+                Tables\Columns\TextColumn::make('roles.first.name')
+                    ->label(__('Role')),
 
                 Tables\Columns\TextColumn::make('email_verified_at')
                     ->label(__('Email verified at'))
---FILE---
@@ -9,4 +9,9 @@
 class CreateUser extends CreateRecord
 {
     protected static string $resource = UserResource::class;
+
+    protected function afterCreate(): void
+    {
+        $this->record->syncRoles([$this->data['role_id']]);
+    }
 }
---FILE---
@@ -17,4 +17,11 @@ protected function getActions(): array
             Actions\DeleteAction::make(),
         ];
     }
+
+    protected function mutateFormDataBeforeSave(array $data): array
+    {
+        $this->record->syncRoles([$data['role_id']]);
+        unset($data['role_id']);
+        return $data;
+    }
 }
---FILE---
@@ -20,6 +20,8 @@ class Ticket extends Model implements HasMedia
 {
     use HasFactory, SoftDeletes, InteractsWithMedia;
 
+    public bool $sendEmail = true;
+
     protected $fillable = [
         'name', 'content', 'owner_id', 'responsible_id', 'developer_id',
         'status_id', 'project_id', 'code', 'order', 'type_id',
@@ -42,8 +44,9 @@ public static function boot()
             if ($item->sprint_id && $item->sprint->epic_id) {
                 Ticket::where('id', $item->id)->update(['epic_id' => $item->sprint->epic_id]);
             }
+            $sendEmail = $item->sendEmail ?? request()->boolean('data.send_email', true);
             foreach ($item->watchers as $user) {
-                $user->notify(new TicketCreated($item));
+                $user->notify(new TicketCreated($item, $sendEmail));
             }
         });
 
---FILE---
@@ -16,16 +16,18 @@ class TicketCreated extends Notification implements ShouldQueue
     use Queueable;
 
     private Ticket $ticket;
+    private bool $sendEmail;
 
     /**
      * Create a new notification instance.
      *
      * @param Ticket $ticket
      * @return void
      */
-    public function __construct(Ticket $ticket)
+    public function __construct(Ticket $ticket, bool $sendEmail = true)
     {
         $this->ticket = $ticket;
+        $this->sendEmail = $sendEmail;
     }
 
     /**
@@ -36,7 +38,7 @@ public function __construct(Ticket $ticket)
      */
     public function via($notifiable)
     {
-        return ['mail', 'database'];
+        return $this->sendEmail ? ['mail', 'database'] : ['database'];
     }
 
     /**
---FILE---
@@ -18,17 +18,19 @@ class TicketStatusUpdated extends Notification implements ShouldQueue
 
     private Ticket $ticket;
     private TicketActivity $activity;
+    private bool $sendEmail;
 
     /**
      * Create a new notification instance.
      *
      * @param Ticket $ticket
      * @return void
      */
-    public function __construct(Ticket $ticket)
+    public function __construct(Ticket $ticket, bool $sendEmail = true)
     {
         $this->ticket = $ticket;
         $this->activity = $this->ticket->activities->last();
+        $this->sendEmail = $sendEmail;
     }
 
     /**
@@ -39,7 +41,7 @@ public function __construct(Ticket $ticket)
      */
     public function via($notifiable)
     {
-        return ['mail', 'database'];
+        return $this->sendEmail ? ['mail', 'database'] : ['database'];
     }
 
     /**
---FILE---
@@ -98,10 +98,7 @@ protected function getActions(): array
                 ->modalHeading(__('Log worked time'))
                 ->modalSubheading(__('Use the following form to add your worked time in this ticket.'))
                 ->modalButton(__('Log'))
-                ->visible(fn() => !auth()->user()->hasRole('Customer') && in_array(
-                    auth()->user()->id,
-                    [$this->record->owner_id, $this->record->responsible_id, $this->record->developer_id]
-                ))
+                ->visible(fn() => !auth()->user()->hasRole('Customer'))
                 ->form([
                     TimePicker::make('time')
                         ->label(__('Time to log'))
---FILE---
@@ -113,7 +113,8 @@ public function run()
             'List projects', 'View project', // Customers can see projects they are part of
             'List tickets', 'View ticket', 'Create ticket', 'Update ticket', // Policy will restrict to their own tickets
             'List ticket comments', 'View ticket comment', 'Create ticket comment', // Comments: Create and View
-            // Cannot see notes, priorities, statuses, types, sprints, activities, timesheet, users, roles, etc.
+            'List sprints', 'View sprint',
+            // Cannot see notes, priorities, statuses, types, activities, timesheet, users, roles, etc.
         ];
         $customerRole->syncPermissions($customerPermissions);
 
---FILE---
@@ -106,6 +106,7 @@ class="flex items-center gap-1 text-gray-500 hover:text-gray-700 font-medium tex
                 </div>
             @endif
 
+            @unless(auth()->user()->hasRole('Customer'))
             <div class="w-full flex flex-col gap-1 pt-3">
                 <span class="text-gray-500 text-sm font-medium">
                     {{ __('Estimation') }}
@@ -154,6 +155,7 @@ class="flex items-center gap-1 text-gray-500 hover:text-gray-700 font-medium tex
                     -
                 @endif
             </div>
+            @endunless
 
             <div class="w-full flex flex-col gap-1 pt-3">
                 <span class="text-gray-500 text-sm font-medium">
@@ -240,11 +242,13 @@ class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary
                         @if($tab === 'activities') border-primary-500 text-primary-500 @else text-gray-700 @endif">
                     {{ __('Activities') }}
                 </button>
+                @unless(auth()->user()->hasRole('Customer'))
                 <button wire:click="selectTab('time')"
                         class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary-500
                         @if($tab === 'time') border-primary-500 text-primary-500 @else text-gray-700 @endif">
                     {{ __('Time logged') }}
                 </button>
+                @endunless
                 <button wire:click="selectTab('attachments')"
                         class="md:text-xl text-sm p-3 border-b-2 border-transparent hover:border-primary-500
                         @if($tab === 'attachments') border-primary-500 text-primary-500 @else text-gray-700 @endif">
@@ -376,7 +380,7 @@ class="text-danger-500 text-xs hover:text-danger-600 hover:underline">
                     @endif
                 </div>
             @endif
-            @if($tab === 'time')
+            @if(!auth()->user()->hasRole('Customer') && $tab === 'time')
                 <livewire:timesheet.time-logged :ticket="$record" />
             @endif
             @if($tab === 'attachments')
---FILE---
@@ -38,6 +38,11 @@ protected static function getNavigationGroup(): ?string
         return __('Management');
     }
 
+    protected static function shouldRegisterNavigation(): bool
+    {
+        return auth()->user()?->can('List sprints') ?? false;
+    }
+
     public static function form(Form $form): Form
     {
         return $form
---FILE---
@@ -96,8 +96,9 @@ public static function table(Table $table): Table
                     ->label(__('Clients'))
                     ->limit(5),
 
-                Tables\Columns\TextColumn::make('roles.first.name')
-                    ->label(__('Role')),
+                Tables\Columns\TextColumn::make('role')
+                    ->label(__('Role'))
+                    ->getStateUsing(fn($record) => $record->roles->first()->name ?? ''),
 
                 Tables\Columns\TextColumn::make('email_verified_at')
                     ->label(__('Email verified at'))
---FILE---
@@ -10,8 +10,18 @@ class CreateUser extends CreateRecord
 {
     protected static string $resource = UserResource::class;
 
+    protected function mutateFormDataBeforeCreate(array $data): array
+    {
+        $roleId = $data['role_id'];
+        unset($data['role_id']);
+        $this->roleId = $roleId;
+
+        return $data;
+    }
+
     protected function afterCreate(): void
     {
-        $this->record->syncRoles([$this->data['role_id']]);
+        $this->record->syncRoles([$this->roleId]);
+        $this->record->refresh();
     }
 }
---FILE---
@@ -20,8 +20,14 @@ protected function getActions(): array
 
     protected function mutateFormDataBeforeSave(array $data): array
     {
-        $this->record->syncRoles([$data['role_id']]);
+        $this->roleId = $data['role_id'];
         unset($data['role_id']);
         return $data;
     }
+
+    protected function afterSave(): void
+    {
+        $this->record->syncRoles([$this->roleId]);
+        $this->record->refresh();
+    }
 }
---FILE---
@@ -5,6 +5,7 @@
 use App\Filament\Resources\UserResource\Pages;
 use App\Filament\Resources\UserResource\RelationManagers;
 use App\Models\User;
+use App\Models\Role;
 use Filament\Forms;
 use Filament\Resources\Form;
 use Filament\Resources\Pages\CreateRecord;
@@ -71,8 +72,8 @@ public static function form(Form $form): Form
                                     ->label(__('Permission role'))
                                     ->searchable()
                                     ->required()
-                                    ->options(\App\Models\Role::all()->pluck('name', 'id')->toArray())
-                                    ->default(fn($record) => $record?->roles->first()?->id),
+                                    ->options(fn() => Role::all()->pluck('name', 'id')->toArray())
+                                    ->default(fn() => Role::where('name', 'Customer')->first()?->id),
                             ]),
                     ])
             ]);
---FILE---
@@ -17,15 +17,15 @@ public function executionOrder()
 
     private array $data = [
         [
-            'name' => 'Internal Company',
-            'abbreviation' => 'INT'
+            'name' => 'Client Internal #1',
+            'abbreviation' => 'I#1'
         ],
         [
-            'name' => 'Client Example #1',
+            'name' => 'Client External #1',
             'abbreviation' => 'C#1'
         ],
         [
-            'name' => 'Client Example #2',
+            'name' => 'Client External #2',
             'abbreviation' => 'C#2'
         ],
     ];
---FILE---
@@ -24,10 +24,10 @@ public function executionOrder()
      */
     public function run()
     {
-        if (User::where('email', 'test_project_manager@test.com')->count() == 0) {
+        if (User::where('email', 'project_manager@test.com')->count() == 0) {
             $user = User::create([
-                'name' => 'Test Project Manager',
-                'email' => 'test_project_manager@test.com',
+                'name' => 'Project Manager',
+                'email' => 'project_manager@test.com',
                 'password' => bcrypt('Passw@rd'),
                 'email_verified_at' => now()
             ]);
@@ -41,8 +41,8 @@ public function run()
             ]);
 
             $user = User::create([
-                'name' => 'Test Developer',
-                'email' => 'test_developer@test.com',
+                'name' => 'Developer',
+                'email' => 'developer@test.com',
                 'password' => bcrypt('Passw@rd'),
                 'email_verified_at' => now()
             ]);
@@ -56,8 +56,8 @@ public function run()
             ]);
 
             $user = User::create([
-                'name' => 'Test Customer',
-                'email' => 'test_customer@test.com',
+                'name' => 'Customer',
+                'email' => 'customer@test.com',
                 'password' => bcrypt('Passw@rd'),
                 'email_verified_at' => now()
             ]);
---FILE---
@@ -120,17 +120,17 @@ public function run()
 
 
         // Assign projectManager role to test database user
-        if ($user = User::where('email', 'test_project_manager@test.com')->first()) {
+        if ($user = User::where('email', 'project_manager@test.com')->first()) {
             $user->syncRoles([$this->projectManagerRole]);
         }
 
         // Assign developer role to test database user
-        if ($user = User::where('email', 'test_developer@test.com')->first()) {
+        if ($user = User::where('email', 'developer@test.com')->first()) {
             $user->syncRoles([$this->developerRole]);
         }
 
         // Assign customer role to test database user
-        if ($user = User::where('email', 'test_customer@test.com')->first()) {
+        if ($user = User::where('email', 'customer@test.com')->first()) {
             $user->syncRoles([$this->customerRole]);
         }
 
---FILE---
@@ -17,18 +17,18 @@ public function executionOrder()
 
     private array $data = [
         [
-            'name' => 'Example #1',
-            'description' => '<p>Test example #1</p>',
-            'owner_id' => 3,
+            'name' => 'Project Example #1 Client Internal #1',
+            'description' => '<p>Project Test example #1</p>',
+            'owner_id' => 1,
             'status_id' => 3,
             'ticket_prefix' => '001',
             'status_type' => 'default',
             'type' => 'scrum',
-            'client_id' => 2,
+            'client_id' => 1,
         ],
         [
-            'name' => 'Example #2',
-            'description' => '<p>Test example #2</p>',
+            'name' => 'Project Example #2 Client External #1',
+            'description' => '<p>Project Test example #2</p>',
             'owner_id' => 3,
             'status_id' => 3,
             'ticket_prefix' => '002',
@@ -37,14 +37,24 @@ public function executionOrder()
             'client_id' => 2,
         ],
         [
-            'name' => 'Example #3',
-            'description' => '<p>Test example #3</p>',
+            'name' => 'Project Example #3 Client External #1',
+            'description' => '<p>Project Test example #3</p>',
             'owner_id' => 1,
             'status_id' => 3,
             'ticket_prefix' => '003',
             'status_type' => 'default',
             'type' => 'scrum',
-            'client_id' => 1,
+            'client_id' => 2,
+        ],
+        [
+            'name' => 'Project Example #4 Client External #2',
+            'description' => '<p>Project Test example #4</p>',
+            'owner_id' => 1,
+            'status_id' => 3,
+            'ticket_prefix' => '004',
+            'status_type' => 'default',
+            'type' => 'scrum',
+            'client_id' => 3,
         ],
     ];
 
---FILE---
@@ -17,12 +17,26 @@ public function executionOrder()
 
     private array $data = [
         [
-            'name' => 'Sprint Example #1',
+            'name' => 'Sprint Example #1 Client Internal #1',
             'starts_at' => '2025-06-01',
             'ends_at' => '2025-06-30',
             'description' => '<p>Test example #1</p>',
+            'client_id' => 1,
+        ],
+        [
+            'name' => 'Sprint Example #2 Client External #1',
+            'starts_at' => '2025-06-01',
+            'ends_at' => '2025-06-30',
+            'description' => '<p>Test example #2</p>',
             'client_id' => 2,
         ],
+        [
+            'name' => 'Sprint Example #3 Client External #2',
+            'starts_at' => '2025-06-01',
+            'ends_at' => '2025-06-30',
+            'description' => '<p>Test example #3</p>',
+            'client_id' => 3,
+        ],
     ];
 
     /**
---FILE---
@@ -17,10 +17,9 @@ public function executionOrder()
 
     private array $data = [
         [
-            'name' => 'Ticket Example #1',
+            'name' => 'Ticket Example #1 Client Internal #1',
             'content' => '<p>Test example #1</p>',
-            'owner_id' => 3,
-            'responsible_id' => 1,
+            'owner_id' => 1,
             'status_id' => 1,
             'project_id' => 1,
             'code' => '001-1',
@@ -29,37 +28,49 @@ public function executionOrder()
             'priority_id' => 2,
             'estimation' => '04:30:00',
             'credits' => 1,
-            'client_id' => 2,
+            'client_id' => 1,
         ],
         [
-            'name' => 'Ticket Example #2',
+            'name' => 'Ticket Example #2 Client External #1',
             'content' => '<p>Test example #2</p>',
             'owner_id' => 3,
-            'responsible_id' => 1,
             'status_id' => 1,
             'project_id' => 1,
             'code' => '002-1',
             'type_id' => 2,
-            'order' => 1,
+            'order' => 2,
             'priority_id' => 2,
             'estimation' => '08:00:00',
             'credits' => 2,
             'client_id' => 2,
         ],
         [
-            'name' => 'Ticket Example #3',
+            'name' => 'Ticket Example #3 Client External #1',
             'content' => '<p>Test example #3</p>',
             'owner_id' => 1,
-            'responsible_id' => 1,
             'status_id' => 1,
-            'project_id' => 1,
+            'project_id' => 3,
             'code' => '003-1',
             'type_id' => 2,
-            'order' => 1,
+            'order' => 3,
             'priority_id' => 2,
             'estimation' => '04:30:00',
             'credits' => 1,
-            'client_id' => 1,
+            'client_id' => 2,
+        ],
+        [
+            'name' => 'Ticket Example #4 Client External #2',
+            'content' => '<p>Test example #4</p>',
+            'owner_id' => 1,
+            'status_id' => 1,
+            'project_id' => 3,
+            'code' => '004-1',
+            'type_id' => 2,
+            'order' => 3,
+            'priority_id' => 2,
+            'estimation' => '04:30:00',
+            'credits' => 1,
+            'client_id' => 3,
         ],
     ];
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title mentions removing project_users table which is accurate, but the empty description provides no information about the extensive refactoring including clients, sprints, tickets, and permission changes across 99 files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** While the title correctly identifies removing the project_users table, the description is empty and the title significantly understates the scope of changes which includes adding clients, sprints, tickets, and extensive permission adjustments.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The title accurately mentions removing project_users table, but the empty description omits all details, and the title understates the extensive scope of changes that includes adding clients, sprints, tickets, and permission system refactoring across 99 files.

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

The title only mentions removing project_users table and adjusting role permissions, but the code changes include extensive additions: clients system with migrations and seeders, sprints functionality, ticket notes, ticket comments, mail override configuration, AWS SDK integration, and permission system refactoring across 99 files with 4539 additions and 1596 deletions, significantly understating the scope.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
