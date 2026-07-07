"""
Notification Service for YouTube Premium Referral Bot
All notifications go to PAYOUT CHANNEL with premium emojis
"""

from aiogram import Bot
from aiogram.types import InlineKeyboardMarkup
from bot.config import config
from bot.database.crud import UserCRUD, OrderCRUD
from bot.keyboards.admin_keyboards import AdminKeyboards
from datetime import datetime

class NotificationService:
    """Service for sending notifications with premium emojis"""
    
    @staticmethod
    async def notify_new_order(bot: Bot, user_id: int, order_id: int, gmail: str):
        """Send new order notification to PAYOUT CHANNEL"""
        try:
            user = await UserCRUD.get_user(user_id)
            
            message = (
                "━━━━━━━━━━━━━━━━━━\n\n"
                "🆕 <b>ɴᴇᴡ ʏᴏᴜᴛᴜʙᴇ ᴘʀᴇᴍɪᴜᴍ ᴏʀᴅᴇʀ</b>\n\n"
                f"👤 <b>ᴜsᴇʀ:</b> @{user.get('username', 'N/A')}\n"
                f"🆔 <b>ᴜsᴇʀ ɪᴅ:</b> <code>{user_id}</code>\n"
                f"📧 <b>ɢᴍᴀɪʟ:</b> {gmail}\n"
                f"👥 <b>ʀᴇꜰᴇʀʀᴀʟs:</b> {user.get('referral_count', 0)}/5\n"
                f"📊 <b>sᴛᴀᴛᴜs:</b> 🟡 ᴘᴇɴᴅɪɴɢ\n"
                f"📅 <b>ᴅᴀᴛᴇ:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                "━━━━━━━━━━━━━━━━━━"
            )
            
            # Send to payout channel with approve/reject buttons
            await bot.send_message(
                config.PAYOUT_CHANNEL_ID,
                message,
                reply_markup=AdminKeyboards.approve_reject_order(order_id),
                parse_mode="HTML"
            )
            
            # Also send to admin DM
            await bot.send_message(
                config.ADMIN_ID,
                message,
                reply_markup=AdminKeyboards.approve_reject_order(order_id),
                parse_mode="HTML"
            )
            
        except Exception as e:
            print(f"Error sending order notification: {e}")
    
    @staticmethod
    async def notify_user_approved(bot: Bot, user_id: int, order_id: int, invite_link: str):
        """Notify user about approved order"""
        try:
            message = (
                "🎉 <b>ᴄᴏɴɢʀᴀᴛᴜʟᴀᴛɪᴏɴs!</b>\n\n"
                "ʏᴏᴜʀ ʏᴏᴜᴛᴜʙᴇ ᴘʀᴇᴍɪᴜᴍ ʜᴀs ʙᴇᴇɴ <b>ᴀᴘᴘʀᴏᴠᴇᴅ!</b> ✅\n\n"
                "🔗 <b>ʜᴇʀᴇ ɪs ʏᴏᴜʀ ꜰᴀᴍɪʟʏ ɪɴᴠɪᴛᴇ ʟɪɴᴋ:</b>\n\n"
                f"<code>{invite_link}</code>\n\n"
                "🎬 <b>ᴇɴᴊᴏʏ ʏᴏᴜʀ ᴘʀᴇᴍɪᴜᴍ!</b> 🚀\n\n"
                "💡 <b>ᴛɪᴘ:</b> sᴀᴠᴇ ᴛʜɪs ʟɪɴᴋ ꜰᴏʀ ꜰᴜᴛᴜʀᴇ ᴜsᴇ!"
            )
            
            await bot.send_message(user_id, message, parse_mode="HTML")
            
        except Exception as e:
            print(f"Error sending approval notification: {e}")
    
    @staticmethod
    async def notify_user_rejected(bot: Bot, user_id: int, order_id: int, reason: str):
        """Notify user about rejected order"""
        try:
            message = (
                "❌ <b>ʏᴏᴜʀ ʀᴇϙᴜᴇsᴛ ʜᴀs ʙᴇᴇɴ ʀᴇᴊᴇᴄᴛᴇᴅ</b>\n\n"
                f"📝 <b>ʀᴇᴀsᴏɴ:</b> {reason}\n\n"
                "ʏᴏᴜ ᴄᴀɴ ᴛʀʏ ᴀɢᴀɪɴ ᴡɪᴛʜ:\n"
                "• ᴄᴏʀʀᴇᴄᴛ ɢᴍᴀɪʟ ᴀᴅᴅʀᴇss\n"
                "• ᴠᴀʟɪᴅ ɪɴꜰᴏʀᴍᴀᴛɪᴏɴ\n\n"
                "💬 ɴᴇᴇᴅ ʜᴇʟᴘ? ᴅᴍ @soldfunds"
            )
            
            await bot.send_message(user_id, message, parse_mode="HTML")
            
        except Exception as e:
            print(f"Error sending rejection notification: {e}")
    
    @staticmethod
    async def post_payout_receipt(bot: Bot, user_id: int, order_id: int, admin_id: int):
        """Post payout receipt to PAYOUT CHANNEL"""
        try:
            user = await UserCRUD.get_user(user_id)
            order = await OrderCRUD.get_order(order_id)
            
            receipt = (
                "━━━━━━━━━━━━━━━━━━\n\n"
                "✅ <b>ᴘᴀʏᴏᴜᴛ ᴄᴏᴍᴘʟᴇᴛᴇᴅ</b>\n\n"
                f"👤 <b>ᴜsᴇʀ:</b> @{user.get('username', 'N/A')}\n"
                f"🆔 <b>ᴜsᴇʀ ɪᴅ:</b> <code>{user_id}</code>\n"
                f"📧 <b>ɢᴍᴀɪʟ:</b> {order.get('gmail')}\n"
                f"🎁 <b>ʀᴇᴡᴀʀᴅ:</b> 1 Month YouTube Premium\n"
                f"👨‍💼 <b>ᴀᴘᴘʀᴏᴠᴇᴅ ʙʏ:</b> Admin\n"
                f"📅 <b>ᴅᴀᴛᴇ:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                "━━━━━━━━━━━━━━━━━━"
            )
            
            await bot.send_message(config.PAYOUT_CHANNEL_ID, receipt, parse_mode="HTML")
            
        except Exception as e:
            print(f"Error posting receipt: {e}")
    
    @staticmethod
    async def post_rejection_receipt(bot: Bot, user_id: int, order_id: int, reason: str, admin_id: int):
        """Post rejection receipt to PAYOUT CHANNEL"""
        try:
            user = await UserCRUD.get_user(user_id)
            order = await OrderCRUD.get_order(order_id)
            
            receipt = (
                "━━━━━━━━━━━━━━━━━━\n\n"
                "❌ <b>ᴏʀᴅᴇʀ ʀᴇᴊᴇᴄᴛᴇᴅ</b>\n\n"
                f"👤 <b>ᴜsᴇʀ:</b> @{user.get('username', 'N/A')}\n"
                f"🆔 <b>ᴜsᴇʀ ɪᴅ:</b> <code>{user_id}</code>\n"
                f"📧 <b>ɢᴍᴀɪʟ:</b> {order.get('gmail')}\n"
                f"📝 <b>ʀᴇᴀsᴏɴ:</b> {reason}\n"
                f"👨‍💼 <b>ʀᴇᴊᴇᴄᴛᴇᴅ ʙʏ:</b> Admin\n"
                f"📅 <b>ᴅᴀᴛᴇ:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                "━━━━━━━━━━━━━━━━━━"
            )
            
            await bot.send_message(config.PAYOUT_CHANNEL_ID, receipt, parse_mode="HTML")
            
        except Exception as e:
            print(f"Error posting rejection receipt: {e}")