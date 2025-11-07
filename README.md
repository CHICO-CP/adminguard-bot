# 🛡️ AdminGuard - Advanced User Management Bot

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![Telegram](https://img.shields.io/badge/telegram-bot%20API-blue)
![MongoDB](https://img.shields.io/badge/mongodb-database-green)
![License](https://img.shields.io/badge/license-MIT-green)
![Version](https://img.shields.io/badge/version-2.0.0-purple)

**Professional subscription management system for Telegram** - Advanced user access control with automated expiration and real-time monitoring.

## 🌟 Overview

AdminGuard is a sophisticated Telegram bot designed for managing user subscriptions and access control. It provides enterprise-grade user management with automated expiration, real-time monitoring, and comprehensive administration tools - all through an intuitive Telegram interface.

## ✨ Features

### 👥 User Management
- **Flexible Subscription Plans** - 7 days, 15 days, 30 days, and 1 month
- **Dual User Types** - Support for both private users and groups
- **Automated Expiration** - Background cleanup of expired subscriptions
- **Bulk Operations** - Efficient management of multiple users

### 🔧 Administration
- **Web-based Configuration** - Easy setup through Telegram
- **Real-time Statistics** - Comprehensive system analytics
- **Automated Cleanup** - Hourly expiration checks
- **Access Control** - Admin-only command protection

### 🛡️ Security
- **MongoDB Integration** - Secure data storage
- **Input Validation** - Protection against invalid data
- **Error Handling** - Robust exception management
- **Audit Logging** - Complete operation tracking

### 📊 Analytics
- **User Statistics** - Active/expired user counts
- **Type Distribution** - Private vs group user analytics
- **System Health** - Database and connection monitoring
- **Real-time Reports** - Instant status updates

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- MongoDB database
- Telegram Bot Token from [@BotFather](https://t.me/BotFather)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/CHICO-CP/adminguard-bot.git
cd adminguard-bot
```

1. Create virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows
```

1. Install dependencies

```bash
pip install -r requirements.txt
```

requirements.txt:

```
pyTelegramBotAPI==4.15.2
pymongo==4.5.0
requests==2.31.0
colorama==0.4.6
```

1. Create configuration file

```json
{
    "bot_token": "YOUR_BOT_TOKEN_HERE",
    "admin_id": 0,
    "mongo_uri": "YOUR_MONGODB_URI_HERE"
}
```

1. Run the bot

```bash
python adminguard_bot.py
```

1. Complete setup via Telegram
   · Start your bot
   
   · Use /setup MONGODB_URI ADMIN_USER_ID
   
   · Follow the interactive configuration

📋 Usage

Getting Started

1. Search for your bot on Telegram
2. Send /start to initialize the system
3. Use /setup to configure database and admin rights
4. Begin managing users with the commands below

### Available Commands

#### ⚙️ Setup & Configuration
| Command | Description | Example |
|---------|-------------|---------|
| `/start` | Initialize bot and show welcome message | `/start` |
| `/setup` | Configure database connection and admin rights | `/setup mongodb_uri 123456789` |

#### 👥 User Management
| Command | Description | Example |
|---------|-------------|---------|
| `/add` | Add new user subscription | `/add` → Follow prompts |
| `/remove` | Remove user access | `/remove` → Follow prompts |
| `/list` | List all registered users | `/list` |
| `/stats` | Show system statistics | `/stats` |

#### 🛠️ Maintenance
| Command | Description | Example |
|---------|-------------|---------|
| `/cleanup` | Manually remove expired users | `/cleanup` |

### User Subscription Examples

| Action | Command Format | Example |
|--------|---------------|---------|
| Add private user | `/add USER_ID private DURATION` | `/add 123456789 private 30d` |
| Add group | `/add GROUP_ID group DURATION` | `/add -100123456789 group 1m` |
| Remove user | `/remove USER_ID` | `/remove 123456789` |
| Check status | `/list` | `/list` |

### Subscription Durations

| Duration | Days | Description |
|----------|------|-------------|
| `7d` | 7 days | 1 week access |
| `15d` | 15 days | 2 weeks access |
| `30d` | 30 days | 1 month access |
| `1m` | 30 days | 1 month access |

### User Types

| Type | Description | Example ID Format |
|------|-------------|-------------------|
| `private` | Individual user | `123456789` |
| `group` | Telegram group | `-100123456789` |

### System Status Indicators

| Icon | Status | Description |
|------|--------|-------------|
| 🟢 | Active | Subscription is valid |
| 🔴 | Expired | Subscription has ended |
| ⚠️ | Warning | Action required |
| ✅ | Success | Operation completed |
| ❌ | Error | Operation failed |

### Database Schema

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `user_id` | Integer | Telegram user/group ID | `123456789` |
| `user_type` | String | "private" or "group" | `"private"` |
| `subscription_date` | Date | When subscription started | `2025-01-15 10:30:00` |
| `expiration_date` | Date | When subscription expires | `2025-02-14 10:30:00` |
| `added_by` | Integer | Admin who added user | `5325631223` |
| `added_date` | Date | When record was created | `2025-01-15 10:30:00` |

### Error Codes

| Code | Description | Solution |
|------|-------------|----------|
| `ERR_DB_CONNECTION` | Database connection failed | Check MongoDB URI |
| `ERR_INVALID_USER_ID` | Invalid user ID format | Use numeric Telegram ID |
| `ERR_USER_EXISTS` | User already registered | Use `/list` to check |
| `ERR_UNAUTHORIZED` | User not admin | Verify admin ID in config |
| `ERR_EXPIRED_SUBSCRIPTION` | Subscription expired | Renew with `/add` |

### Performance Metrics

| Metric | Target | Description |
|--------|--------|-------------|
| User Capacity | 10,000+ users | Maximum users supported |
| Response Time | < 2 seconds | Command execution time |
| Cleanup Interval | 1 hour | Expired user removal frequency |
| Uptime | 99.9% | System reliability |
| Data Retention | 30 days | Audit log duration |

# 🛠️ Maintenance

Command Description Example

/cleanup Manual expired user cleanup /cleanup

User Subscription Examples

Add a private user for 30 days:

```
/add 123456789 private 30d
```

Add a group for 1 month:

```
/add -100123456789 group 1m
```

Remove a user:

```
/remove 123456789
```

# 🗄️ Database Schema

Users Collection

```javascript
{
  "user_id": 123456789,           // Telegram user/group ID
  "user_type": "private",         // "private" or "group"
  "subscription_date": ISODate(), // When subscription started
  "expiration_date": ISODate(),   // When subscription expires
  "added_by": 5325631223,         // Admin who added the user
  "added_date": ISODate()         // When record was created
}
```

# 🔧 Technical Details

Architecture

```mermaid
graph TB
    A[Telegram User] --> B[AdminGuard Bot]
    B --> C[Command Handler]
    C --> D[User Management]
    C --> E[Database Operations]
    D --> F[Add/Remove Users]
    E --> G[MongoDB]
    H[Background Thread] --> I[Cleanup Service]
    I --> G
```

Key Components

· Configuration Manager - Handles bot settings and credentials

· User Manager - Manages subscription operations

· Database Handler - MongoDB connection and operations

· Background Cleanup - Automated expiration handling

· Statistics Engine - Real-time analytics and reporting

Security Features

· Input sanitization and validation

· Admin-only command access

· Secure MongoDB connections

· Error boundary protection

· Rate limiting considerations

# 📊 Sample Outputs

User List

```
📋 Registered Users

🟢 👤 ID: 123456789
   • Type: private
   • Subscribed: 2025-01-15
   • Expires: 2025-02-14
   • Status: Active

🔴 👥 ID: -100123456789
   • Type: group
   • Subscribed: 2025-01-01
   • Expires: 2025-01-31
   • Status: Expired
```

# System Statistics

```
📊 System Statistics

• Total Users: 15
• Active Users: 12
• Expired Users: 3
• Private Users: 10
• Group Users: 5

• Database: admin_bot_database
• Collection: users
• Last Update: 2025-01-15 14:30
```

# 🔄 Background Services

Automated Cleanup

· Runs every hour in background

· Removes expired users automatically

· Logs cleanup operations

· Maintains database performance

Health Monitoring

· Continuous connection monitoring

· Automatic reconnection on failure

· Performance metrics collection

· Error tracking and reporting

# 🐛 Troubleshooting

Common Issues

Bot not starting:

· Verify bot token in configuration

· Check MongoDB connection string

· Ensure Python version compatibility

Database connection errors:

· Verify MongoDB URI format

· Check network connectivity

· Confirm database permissions

User management issues:

· Validate user ID formats

· Check subscription date logic

· Verify admin permissions

Performance Tips

· Use dedicated MongoDB instance

· Monitor database indexes

· Regular backup procedures

· Network optimization

# 🤝 Contributing

We welcome contributions from developers! Here's how you can help:

Reporting Issues

1. Use GitHub Issues with detailed descriptions
2. Include error messages and environment details
3. Provide steps to reproduce problems

Feature Requests

1. Open an issue with "Feature Request" label
2. Describe use case and benefits
3. Suggest implementation approach

Development Setup

```bash
git clone https://github.com/CHICO-CP/adminguard-bot.git
cd adminguard-bot
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

# 📈 Future Roadmap

Planned Features

· Web Dashboard - Graphical administration interface

· Advanced Analytics - Usage patterns and trends

· Bulk Operations - CSV import/export functionality

· API Endpoints - RESTful API for integration

· Multi-language - Internationalization support

Integration Plans

· Payment Gateway - Stripe/PayPal integration

· Notification System - Email/SMS alerts

· Advanced Reporting - Custom report generation

· Plugin System - Extensible functionality

# 👨‍💻 Developer

**Ghost Developer**

· GitHub: [@CHICO-CP](https://github.com/CHICO-CP)

· Telegram profile: [@Gh0stDeveloper](t.me/Gh0stDeveloper)

· Telegram Channel: [Ghost Developer](t.me/GhostDev)

# 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

🙏 Acknowledgments

· Telegram for their robust Bot API

· MongoDB for scalable database solutions

· Python community for excellent libraries

· Contributors and testers for valuable feedback

# 📞 Support

Documentation

· Full Command Reference

· Database Setup Guide

· Troubleshooting Guide

Community

· [Telegram Group](https://t.me/CodeBreakersHub)

Professional Support

For enterprise features or custom implementations, contact the developer directly.

---

<div align="center">

⭐ If this project helped you, please give it a star on GitHub!

"Efficient user management is the foundation of successful digital services."

</div>
