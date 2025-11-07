#!/usr/bin/env python3
"""
🤖 AdminGuard - Advanced User Management Bot
Professional subscription management system with MongoDB
Developer: Ghost Developer (@CHICO-CP)
Telegram: @Gh0stDeveloper
"""

import telebot
from datetime import datetime, timedelta
from pymongo import MongoClient
import time
import re
import requests
import signal
import sys
import json
import os
from threading import Thread
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

class AdminGuardBot:
    def __init__(self):
        self.config_file = "bot_config.json"
        self.load_config()
        self.bot = telebot.TeleBot(self.config['bot_token'])
        self.setup_mongodb()
        self.setup_handlers()
        
    def load_config(self):
        """Load or create configuration"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                self.config = json.load(f)
            print(f"{Fore.GREEN}✅ Configuration loaded{Style.RESET_ALL}")
        else:
            self.config = {
                'bot_token': 'YOUR_BOT_TOKEN_HERE',
                'admin_id': 0,
                'mongo_uri': 'YOUR_MONGODB_URI_HERE'
            }
            self.save_config()
            print(f"{Fore.YELLOW}⚠️ Please configure bot_config.json{Style.RESET_ALL}")
            sys.exit(1)
    
    def save_config(self):
        """Save configuration to file"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=4)
    
    def setup_mongodb(self):
        """Setup MongoDB connection"""
        try:
            self.client = MongoClient(
                self.config['mongo_uri'],
                serverSelectionTimeoutMS=5000
            )
            self.db = self.client["admin_bot_database"]
            self.users_collection = self.db["users"]
            self.settings_collection = self.db["settings"]
            
            # Create indexes for better performance
            self.users_collection.create_index("user_id", unique=True)
            self.users_collection.create_index("expiration_date")
            
            print(f"{Fore.GREEN}✅ MongoDB connection established{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}❌ MongoDB connection error: {e}{Style.RESET_ALL}")
            sys.exit(1)
    
    def setup_handlers(self):
        """Setup bot message handlers"""
        
        @self.bot.message_handler(commands=['start'])
        def start(message):
            self.handle_start(message)
        
        @self.bot.message_handler(commands=['setup'])
        def setup(message):
            self.handle_setup(message)
        
        @self.bot.message_handler(commands=['add'])
        def add_user(message):
            self.handle_add_user(message)
        
        @self.bot.message_handler(commands=['remove'])
        def remove_user(message):
            self.handle_remove_user(message)
        
        @self.bot.message_handler(commands=['list'])
        def list_users(message):
            self.handle_list_users(message)
        
        @self.bot.message_handler(commands=['stats'])
        def stats(message):
            self.handle_stats(message)
        
        @self.bot.message_handler(commands=['cleanup'])
        def cleanup(message):
            self.handle_cleanup(message)
    
    def is_admin(self, user_id):
        """Check if user is admin"""
        return user_id == self.config['admin_id']
    
    def handle_start(self, message):
        """Handle /start command"""
        if not self.is_admin(message.chat.id):
            self.bot.reply_to(message, "⛔ Unauthorized access.")
            return
        
        user_info = (
            f"👤 *User Details:*\n"
            f"• Name: {message.from_user.first_name}\n"
            f"• ID: `{message.from_user.id}`\n"
            f"• Username: @{message.from_user.username if message.from_user.username else 'N/A'}\n\n"
        )
        
        welcome_text = f"""
🛡️ *AdminGuard - User Management System*

{user_info}
*Available Commands:*

⚙️ *Setup*
/setup - Configure bot settings

👥 *User Management*
/add - Add new user subscription
/remove - Remove user access
/list - List all users
/stats - System statistics

🛠️ *Maintenance*
/cleanup - Remove expired users

📊 *Quick Stats*
• Total Users: {self.users_collection.count_documents({})}
• Active Users: {self.users_collection.count_documents({"expiration_date": {"$gt": datetime.now()}})}
• Expired Users: {self.users_collection.count_documents({"expiration_date": {"$lt": datetime.now()}})}

*Developer:* Ghost Developer (@CHICO-CP)
*Support:* @Gh0stDeveloper
"""
        self.bot.reply_to(message, welcome_text, parse_mode="Markdown")
    
    def handle_setup(self, message):
        """Handle initial setup"""
        if not self.is_admin(message.chat.id):
            self.bot.reply_to(message, "⛔ Unauthorized access.")
            return
        
        self.bot.reply_to(message, 
            "🔧 *Bot Setup*\n\n"
            "Please provide the following information in this format:\n"
            "`MONGODB_URI ADMIN_USER_ID`\n\n"
            "*Example:*\n"
            "`mongodb://user:pass@host:port/database 123456789`",
            parse_mode="Markdown")
        
        self.bot.register_next_step_handler(message, self.process_setup)
    
    def process_setup(self, message):
        """Process setup information"""
        try:
            parts = message.text.split()
            if len(parts) != 2:
                self.bot.reply_to(message, "❌ Invalid format. Use: MONGODB_URI ADMIN_USER_ID")
                return
            
            mongo_uri = parts[0]
            admin_id = int(parts[1])
            
            # Test MongoDB connection
            test_client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
            test_client.admin.command('ping')
            
            # Update configuration
            self.config.update({
                'mongo_uri': mongo_uri,
                'admin_id': admin_id
            })
            self.save_config()
            
            # Reinitialize MongoDB connection
            self.setup_mongodb()
            
            self.bot.reply_to(message, 
                "✅ *Setup Completed Successfully!*\n\n"
                f"• MongoDB: Connected\n"
                f"• Admin ID: `{admin_id}`\n"
                f"• Bot Token: Configured\n\n"
                "You can now use /add to manage users.",
                parse_mode="Markdown")
                
        except Exception as e:
            self.bot.reply_to(message, f"❌ Setup failed: {str(e)}")
    
    def handle_add_user(self, message):
        """Handle user addition"""
        if not self.is_admin(message.chat.id):
            self.bot.reply_to(message, "⛔ Unauthorized access.")
            return
        
        self.bot.reply_to(message,
            "👥 *Add New User*\n\n"
            "Please provide user details in this format:\n"
            "`USER_ID USER_TYPE DURATION`\n\n"
            "*Parameters:*\n"
            "• USER_ID: Telegram user/group ID\n"
            "• USER_TYPE: `private` or `group`\n"
            "• DURATION: `7d`, `15d`, `30d`, or `1m`\n\n"
            "*Example:*\n"
            "`123456789 private 30d`",
            parse_mode="Markdown")
        
        self.bot.register_next_step_handler(message, self.process_add_user)
    
    def process_add_user(self, message):
        """Process user addition"""
        try:
            args = message.text.split()
            if len(args) != 3:
                self.bot.reply_to(message, "❌ Invalid format. Use: USER_ID USER_TYPE DURATION")
                return
            
            user_id = int(args[0])
            user_type = args[1].lower()
            duration = args[2].lower()
            
            if user_type not in ['private', 'group']:
                self.bot.reply_to(message, "❌ User type must be 'private' or 'group'")
                return
            
            # Calculate expiration date
            subscription_date = datetime.now()
            if duration.endswith('d'):
                days = int(duration[:-1])
                expiration_date = subscription_date + timedelta(days=days)
            elif duration.endswith('m'):
                months = int(duration[:-1])
                expiration_date = subscription_date + timedelta(days=30 * months)
            else:
                self.bot.reply_to(message, "❌ Invalid duration. Use: 7d, 15d, 30d, or 1m")
                return
            
            # Check if user already exists
            existing_user = self.users_collection.find_one({"user_id": user_id})
            if existing_user:
                self.bot.reply_to(message, f"⚠️ User `{user_id}` already exists. Updating subscription.")
            
            # Insert or update user
            user_data = {
                "user_id": user_id,
                "user_type": user_type,
                "subscription_date": subscription_date,
                "expiration_date": expiration_date,
                "added_by": message.from_user.id,
                "added_date": subscription_date
            }
            
            self.users_collection.update_one(
                {"user_id": user_id},
                {"$set": user_data},
                upsert=True
            )
            
            response = (
                f"✅ *User Added Successfully*\n\n"
                f"• User ID: `{user_id}`\n"
                f"• Type: `{user_type}`\n"
                f"• Subscription: `{subscription_date.strftime('%Y-%m-%d %H:%M')}`\n"
                f"• Expiration: `{expiration_date.strftime('%Y-%m-%d %H:%M')}`\n"
                f"• Duration: `{duration}`\n"
                f"• Added by: `{message.from_user.id}`"
            )
            
            self.bot.reply_to(message, response, parse_mode="Markdown")
            
        except Exception as e:
            self.bot.reply_to(message, f"❌ Error adding user: {str(e)}")
    
    def handle_remove_user(self, message):
        """Handle user removal"""
        if not self.is_admin(message.chat.id):
            self.bot.reply_to(message, "⛔ Unauthorized access.")
            return
        
        self.bot.reply_to(message,
            "🗑️ *Remove User*\n\n"
            "Please provide the USER_ID to remove:\n"
            "`USER_ID`\n\n"
            "*Example:*\n"
            "`123456789`",
            parse_mode="Markdown")
        
        self.bot.register_next_step_handler(message, self.process_remove_user)
    
    def process_remove_user(self, message):
        """Process user removal"""
        try:
            user_id = int(message.text.strip())
            
            result = self.users_collection.delete_one({"user_id": user_id})
            
            if result.deleted_count > 0:
                self.bot.reply_to(message, f"✅ User `{user_id}` removed successfully.", parse_mode="Markdown")
            else:
                self.bot.reply_to(message, f"⚠️ User `{user_id}` not found.", parse_mode="Markdown")
                
        except Exception as e:
            self.bot.reply_to(message, f"❌ Error removing user: {str(e)}")
    
    def handle_list_users(self, message):
        """Handle users listing"""
        if not self.is_admin(message.chat.id):
            self.bot.reply_to(message, "⛔ Unauthorized access.")
            return
        
        try:
            users = list(self.users_collection.find().sort("subscription_date", -1))
            
            if not users:
                self.bot.reply_to(message, "📭 No users found in database.")
                return
            
            response = "📋 *Registered Users*\n\n"
            
            for user in users:
                status = "🟢" if user['expiration_date'] > datetime.now() else "🔴"
                user_type_emoji = "👤" if user['user_type'] == 'private' else "👥"
                
                response += (
                    f"{status} {user_type_emoji} *ID:* `{user['user_id']}`\n"
                    f"   • Type: `{user['user_type']}`\n"
                    f"   • Subscribed: `{user['subscription_date'].strftime('%Y-%m-%d')}`\n"
                    f"   • Expires: `{user['expiration_date'].strftime('%Y-%m-%d')}`\n"
                    f"   • Status: `{'Active' if user['expiration_date'] > datetime.now() else 'Expired'}`\n\n"
                )
            
            # Split long messages
            if len(response) > 4000:
                parts = [response[i:i+4000] for i in range(0, len(response), 4000)]
                for part in parts:
                    self.bot.reply_to(message, part, parse_mode="Markdown")
                    time.sleep(0.5)
            else:
                self.bot.reply_to(message, response, parse_mode="Markdown")
                
        except Exception as e:
            self.bot.reply_to(message, f"❌ Error listing users: {str(e)}")
    
    def handle_stats(self, message):
        """Handle system statistics"""
        if not self.is_admin(message.chat.id):
            self.bot.reply_to(message, "⛔ Unauthorized access.")
            return
        
        try:
            total_users = self.users_collection.count_documents({})
            active_users = self.users_collection.count_documents({"expiration_date": {"$gt": datetime.now()}})
            expired_users = self.users_collection.count_documents({"expiration_date": {"$lt": datetime.now()}})
            
            # Get user type distribution
            private_users = self.users_collection.count_documents({"user_type": "private"})
            group_users = self.users_collection.count_documents({"user_type": "group"})
            
            stats_text = (
                "📊 *System Statistics*\n\n"
                f"• Total Users: `{total_users}`\n"
                f"• Active Users: `{active_users}`\n"
                f"• Expired Users: `{expired_users}`\n"
                f"• Private Users: `{private_users}`\n"
                f"• Group Users: `{group_users}`\n\n"
                f"• Database: `{self.db.name}`\n"
                f"• Collection: `{self.users_collection.name}`\n"
                f"• Last Update: `{datetime.now().strftime('%Y-%m-%d %H:%M')}`"
            )
            
            self.bot.reply_to(message, stats_text, parse_mode="Markdown")
            
        except Exception as e:
            self.bot.reply_to(message, f"❌ Error getting statistics: {str(e)}")
    
    def handle_cleanup(self, message):
        """Handle expired users cleanup"""
        if not self.is_admin(message.chat.id):
            self.bot.reply_to(message, "⛔ Unauthorized access.")
            return
        
        try:
            result = self.users_collection.delete_many({"expiration_date": {"$lt": datetime.now()}})
            
            self.bot.reply_to(message, 
                f"🧹 *Cleanup Completed*\n\n"
                f"• Removed users: `{result.deleted_count}`\n"
                f"• Remaining users: `{self.users_collection.count_documents({})}`",
                parse_mode="Markdown")
                
        except Exception as e:
            self.bot.reply_to(message, f"❌ Cleanup error: {str(e)}")
    
    def start_background_cleanup(self):
        """Start background cleanup thread"""
        def cleanup_worker():
            while True:
                try:
                    expired_count = self.users_collection.count_documents({
                        "expiration_date": {"$lt": datetime.now()}
                    })
                    
                    if expired_count > 0:
                        print(f"{Fore.YELLOW}🔄 Cleaning up {expired_count} expired users...{Style.RESET_ALL}")
                        self.users_collection.delete_many({
                            "expiration_date": {"$lt": datetime.now()}
                        })
                        print(f"{Fore.GREEN}✅ Cleanup completed{Style.RESET_ALL}")
                    
                    time.sleep(3600)  # Check every hour
                    
                except Exception as e:
                    print(f"{Fore.RED}❌ Background cleanup error: {e}{Style.RESET_ALL}")
                    time.sleep(300)  # Wait 5 minutes on error
        
        cleanup_thread = Thread(target=cleanup_worker, daemon=True)
        cleanup_thread.start()
        print(f"{Fore.GREEN}✅ Background cleanup started{Style.RESET_ALL}")
    
    def run(self):
        """Start the bot"""
        print(f"{Fore.CYAN}🚀 Starting AdminGuard Bot...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}✅ Bot initialized{Style.RESET_ALL}")
        print(f"{Fore.BLUE}📊 Database: {self.db.name}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}👤 Admin ID: {self.config['admin_id']}{Style.RESET_ALL}")
        
        self.start_background_cleanup()
        
        # Bot polling with error handling
        MAX_RETRIES = 5
        retry_count = 0
        
        while retry_count < MAX_RETRIES:
            try:
                print(f"{Fore.GREEN}🤖 Bot is now running...{Style.RESET_ALL}")
                self.bot.polling(non_stop=True, interval=0, timeout=20)
                
            except Exception as e:
                retry_count += 1
                print(f"{Fore.RED}❌ Bot error (attempt {retry_count}/{MAX_RETRIES}): {e}{Style.RESET_ALL}")
                
                if retry_count >= MAX_RETRIES:
                    print(f"{Fore.RED}🚨 Maximum retries reached. Shutting down.{Style.RESET_ALL}")
                    break
                
                time.sleep(10)  

def signal_handler(sig, frame):
    print(f"\n{Fore.YELLOW}🛑 Bot stopped by user{Style.RESET_ALL}")
    sys.exit(0)

if __name__ == "__main__":
    signal.signal(signal.SIGINT, signal_handler)
    
    try:
        bot = AdminGuardBot()
        bot.run()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}👋 Goodbye!{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}💥 Fatal error: {e}{Style.RESET_ALL}")