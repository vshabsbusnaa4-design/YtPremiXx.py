"""
User Keyboards for YouTube Premium Referral Bot
Premium Telegram emojis for enhanced UI
"""

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from bot.config import config

class UserKeyboards:
    """User-facing keyboards with premium emojis"""
    
    @staticmethod
    def main_menu():
        """Main menu keyboard"""
        builder = InlineKeyboardBuilder()
        
        builder.row(
            InlineKeyboardButton(
                text="🏠 ʜᴏᴍᴇ",
                callback_data="menu_home"
            )
        )
        builder.row(
            InlineKeyboardButton(
                text="👥 ɪɴᴠɪᴛᴇ ꜰʀɪᴇɴᴅs",
                callback_data="menu_invite"
            ),
            InlineKeyboardButton(
                text="🎁 ᴄʟᴀɪᴍ ʀᴇᴡᴀʀᴅ",
                callback_data="menu_claim"
            )
        )
        builder.row(
            InlineKeyboardButton(
                text="📦 ᴍʏ ᴏʀᴅᴇʀs",
                callback_data="menu_orders"
            ),
            InlineKeyboardButton(
                text="📊 ᴍʏ sᴛᴀᴛs",
                callback_data="menu_stats"
            )
        )
        builder.row(
            InlineKeyboardButton(
                text="ℹ️ ʜᴏᴡ ɪᴛ ᴡᴏʀᴋs",
                callback_data="menu_how_to"
            ),
            InlineKeyboardButton(
                text="📞 sᴜᴘᴘᴏʀᴛ",
                callback_data="menu_support"
            )
        )
        
        return builder.as_markup()
    
    @staticmethod
    def check_membership():
        """Check membership button"""
        builder = InlineKeyboardBuilder()
        builder.row(
            InlineKeyboardButton(
                text="✅ ᴄʜᴇᴄᴋ ᴀɢᴀɪɴ",
                callback_data="check_membership"
            )
        )
        return builder.as_markup()
    
    @staticmethod
    def force_join_channels():
        """Force join channels keyboard"""
        builder = InlineKeyboardBuilder()
        
        builder.row(
            InlineKeyboardButton(
                text="📢 Jᴏɪɴ Cʜᴀɴɴᴇʟ 𝟷",
                url=f"https://t.me/{config.FORCE_JOIN_CHANNEL_1.replace('@', '')}"
            )
        )
        builder.row(
            InlineKeyboardButton(
                text="📢 Jᴏɪɴ Cʜᴀɴɴᴇʟ 𝟸",
                url=f"https://t.me/{config.FORCE_JOIN_CHANNEL_2.replace('@', '')}"
            )
        )
        builder.row(
            InlineKeyboardButton(
                text="✅ ɪ'ᴠᴇ ᴊᴏɪɴᴇᴅ • ᴄʜᴇᴄᴋ ɴᴏᴡ",
                callback_data="check_membership"
            )
        )
        
        return builder.as_markup()
    
    @staticmethod
    def invite_friends(referral_link: str, referral_count: int):
        """Invite friends keyboard"""
        builder = InlineKeyboardBuilder()
        
        builder.row(
            InlineKeyboardButton(
                text="✨ sʜᴀʀᴇ ʀᴇꜰᴇʀʀᴀʟ ʟɪɴᴋ",
                url=f"https://t.me/share/url?url={referral_link}"
            )
        )
        builder.row(
            InlineKeyboardButton(
                text="📋 ᴄᴏᴘʏ ʟɪɴᴋ",
                callback_data=f"copy_link_{referral_link}"
            )
        )
        builder.row(
            InlineKeyboardButton(
                text="↩️ ʙᴀᴄᴋ ᴛᴏ ᴍᴇɴᴜ",
                callback_data="back_to_menu"
            )
        )
        
        return builder.as_markup()
    
    @staticmethod
    def my_orders(orders: list):
        """My orders keyboard"""
        builder = InlineKeyboardBuilder()
        
        if not orders:
            builder.row(
                InlineKeyboardButton(
                    text="📭 ɴᴏ ᴏʀᴅᴇʀs ʏᴇᴛ",
                    callback_data="no_action"
                )
            )
        else:
            for order in orders[:5]:  # Show last 5 orders
                status_emoji = {
                    'pending': '🟡',
                    'approved': '✅',
                    'rejected': '❌'
                }.get(order['status'], '⚪')
                
                builder.row(
                    InlineKeyboardButton(
                        text=f"{status_emoji} ᴏʀᴅᴇʀ #{order['id']} • {order['status'].title()}",
                        callback_data=f"order_detail_{order['id']}"
                    )
                )
        
        builder.row(
            InlineKeyboardButton(
                text="↩️ ʙᴀᴄᴋ ᴛᴏ ᴍᴇɴᴜ",
                callback_data="back_to_menu"
            )
        )
        
        return builder.as_markup()
    
    @staticmethod
    def claim_reward(is_eligible: bool):
        """Claim reward keyboard"""
        builder = InlineKeyboardBuilder()
        
        if is_eligible:
            builder.row(
                InlineKeyboardButton(
                    text="🎁 ᴄʟᴀɪᴍ ʀᴇᴡᴀʀᴅ",
                    callback_data="claim_reward"
                )
            )
        else:
            builder.row(
                InlineKeyboardButton(
                    text="❌ ɴᴏᴛ ᴇʟɪɢɪʙʟᴇ • ɴᴇᴇᴅ ᴍᴏʀᴇ ʀᴇғᴇʀʀᴀʟs",
                    callback_data="no_action"
                )
            )
        
        builder.row(
            InlineKeyboardButton(
                text="↩️ ʙᴀᴄᴋ ᴛᴏ ᴍᴇɴᴜ",
                callback_data="back_to_menu"
            )
        )
        
        return builder.as_markup()
    
    @staticmethod
    def back_to_menu():
        """Back to menu button"""
        builder = InlineKeyboardBuilder()
        builder.row(
            InlineKeyboardButton(
                text="↩️ ʙᴀᴄᴋ ᴛᴏ ᴍᴇɴᴜ",
                callback_data="back_to_menu"
            )
        )
        return builder.as_markup()
    
    @staticmethod
    def support():
        """Support keyboard - Direct DM to @soldfunds"""
        builder = InlineKeyboardBuilder()
        builder.row(
            InlineKeyboardButton(
                text="💬 ᴅᴍ sᴜᴘᴘᴏʀᴛ",
                url=f"https://t.me/{config.SUPPORT_USERNAME}"
            )
        )
        builder.row(
            InlineKeyboardButton(
                text="↩️ ʙᴀᴄᴋ ᴛᴏ ᴍᴇɴᴜ",
                callback_data="back_to_menu"
            )
        )
        return builder.as_markup()
    
    @staticmethod
    def share_referral():
        """Share referral inline buttons"""
        builder = InlineKeyboardBuilder()
        builder.row(
            InlineKeyboardButton(
                text="📱 sʜᴀʀᴇ ᴛᴏ ᴛᴇʟᴇɢʀᴀᴍ",
                switch_inline_query=""
            )
        )
        return builder.as_markup()