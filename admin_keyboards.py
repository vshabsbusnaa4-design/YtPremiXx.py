"""
Admin Keyboards for YouTube Premium Referral Bot
Premium emojis for admin panel
"""

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from bot.config import config

class AdminKeyboards:
    """Admin-facing keyboards with premium emojis"""
    
    @staticmethod
    def admin_panel():
        """Main admin panel keyboard"""
        builder = InlineKeyboardBuilder()
        
        builder.row(
            InlineKeyboardButton(
                text="📊 ᴅᴀsʜʙᴏᴀʀᴅ",
                callback_data="admin_dashboard"
            )
        )
        
        builder.row(
            InlineKeyboardButton(
                text="👥 ᴛᴏᴛᴀʟ ᴜsᴇʀs",
                callback_data="admin_total_users"
            ),
            InlineKeyboardButton(
                text="📈 ʀᴇғᴇʀʀᴀʟs",
                callback_data="admin_referrals"
            )
        )
        
        builder.row(
            InlineKeyboardButton(
                text="🎁 ᴘᴇɴᴅɪɴɢ ᴏʀᴅᴇʀs",
                callback_data="admin_pending_orders"
            ),
            InlineKeyboardButton(
                text="✅ ᴀᴘᴘʀᴏᴠᴇᴅ ᴏʀᴅᴇʀs",
                callback_data="admin_approved_orders"
            )
        )
        builder.row(
            InlineKeyboardButton(
                text="❌ ʀᴇᴊᴇᴄᴛᴇᴅ ᴏʀᴅᴇʀs",
                callback_data="admin_rejected_orders"
            )
        )
        
        builder.row(
            InlineKeyboardButton(
                text="📢 ʙʀᴏᴀᴅᴄᴀsᴛ ᴍᴇssᴀɢᴇ",
                callback_data="admin_broadcast"
            ),
            InlineKeyboardButton(
                text="🔍 sᴇᴀʀᴄʜ ᴜsᴇʀ",
                callback_data="admin_search"
            )
        )
        
        builder.row(
            InlineKeyboardButton(
                text="💎 ᴄʀᴇᴅɪᴛ ʀᴇғᴇʀʀᴀʟs",
                callback_data="admin_credit"
            ),
            InlineKeyboardButton(
                text="🔻 ᴅᴇᴅᴜᴄᴛ ʀᴇғᴇʀʀᴀʟs",
                callback_data="admin_deduct"
            )
        )
        
        builder.row(
            InlineKeyboardButton(
                text="👤 ᴠɪᴇᴡ ᴜsᴇʀ",
                callback_data="admin_view_user"
            ),
            InlineKeyboardButton(
                text="🔨 ʙᴀɴ/ᴜɴʙᴀɴ ᴜsᴇʀ",
                callback_data="admin_ban_unban"
            )
        )
        
        builder.row(
            InlineKeyboardButton(
                text="💾 ᴇxᴘᴏʀᴛ ᴅᴀᴛᴀʙᴀsᴇ",
                callback_data="admin_export"
            ),
            InlineKeyboardButton(
                text="🗄 ʙᴀᴄᴋᴜᴘ ᴅᴀᴛᴀʙᴀsᴇ",
                callback_data="admin_backup"
            )
        )
        builder.row(
            InlineKeyboardButton(
                text="⚙️ sᴇᴛᴛɪɴɢs",
                callback_data="admin_settings"
            )
        )
        
        return builder.as_markup()
    
    @staticmethod
    def approve_reject_order(order_id: int):
        """Approve/Reject order keyboard"""
        builder = InlineKeyboardBuilder()
        
        builder.row(
            InlineKeyboardButton(
                text="✅ ᴀᴘᴘʀᴏᴠᴇ ᴏʀᴅᴇʀ",
                callback_data=f"approve_order_{order_id}"
            ),
            InlineKeyboardButton(
                text="❌ ʀᴇᴊᴇᴄᴛ ᴏʀᴅᴇʀ",
                callback_data=f"reject_order_{order_id}"
            )
        )
        
        return builder.as_markup()
    
    @staticmethod
    def back_to_admin():
        """Back to admin panel button"""
        builder = InlineKeyboardBuilder()
        builder.row(
            InlineKeyboardButton(
                text="↩️ ʙᴀᴄᴋ ᴛᴏ ᴀᴅᴍɪɴ ᴘᴀɴᴇʟ",
                callback_data="back_to_admin"
            )
        )
        return builder.as_markup()
    
    @staticmethod
    def broadcast_confirmation():
        """Broadcast confirmation keyboard"""
        builder = InlineKeyboardBuilder()
        
        builder.row(
            InlineKeyboardButton(
                text="✅ sᴇɴᴅ ʙʀᴏᴀᴅᴄᴀsᴛ",
                callback_data="confirm_broadcast"
            )
        )
        builder.row(
            InlineKeyboardButton(
                text="❌ ᴄᴀɴᴄᴇʟ ʙʀᴏᴀᴅᴄᴀsᴛ",
                callback_data="cancel_broadcast"
            )
        )
        
        return builder.as_markup()