"""
User Handlers for YouTube Premium Referral Bot
Enhanced with premium Telegram emojis
"""

from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.utils.deep_linking import decode_payload
import asyncio

from bot.config import config
from bot.database.crud import UserCRUD, ReferralCRUD, OrderCRUD
from bot.keyboards.user_keyboards import UserKeyboards
from bot.services.referral_service import ReferralService
from bot.services.order_service import OrderService
from bot.services.notification_service import NotificationService
from bot.utils.helpers import Helpers
from bot.states.form_states import UserStates
from bot.middlewares.rate_limit import RateLimitMiddleware

router = Router()
router.message.middleware(RateLimitMiddleware())
router.callback_query.middleware(RateLimitMiddleware())

@router.message(CommandStart())
async def cmd_start(message: Message, bot: Bot):
    """Handle /start command with premium emojis"""
    user_id = message.from_user.id
    username = message.from_user.username
    first_name = message.from_user.first_name
    last_name = message.from_user.last_name
    
    # Extract referral code if present
    referrer_id = None
    if message.text and len(message.text.split()) > 1:
        try:
            referrer_id = int(message.text.split()[1])
        except ValueError:
            pass
    
    # Create or get user
    is_new = await UserCRUD.create_user(
        user_id=user_id,
        username=username,
        first_name=first_name,
        last_name=last_name,
        referred_by=referrer_id
    )
    
    if is_new and referrer_id and referrer_id != user_id:
        result = await ReferralService.process_referral(referrer_id, user_id)
        if "✅" in result:
            await bot.send_message(
                referrer_id,
                "🎉 <b>ɴᴇᴡ ʀᴇꜰᴇʀʀᴀʟ ᴀᴅᴅᴇᴅ!</b>\n\n"
                "ꜱᴏᴍᴇᴏɴᴇ ᴊᴜsᴛ ᴊᴏɪɴᴇᴅ ᴜsɪɴɢ ʏᴏᴜʀ ʀᴇꜰᴇʀʀᴀʟ ʟɪɴᴋ! 🚀\n\n"
                "ᴄʜᴇᴄᴋ ʏᴏᴜʀ sᴛᴀᴛs: /start",
                parse_mode="HTML"
            )
    
    welcome_text = (
        "✨ <b>ᴡᴇʟᴄᴏᴍᴇ ᴛᴏ ʏᴏᴜᴛᴜʙᴇ ᴘʀᴇᴍɪᴜᴍ ʀᴇꜰᴇʀʀᴀʟ ʙᴏᴛ!</b> ✨\n\n"
        "🎁 <b>ᴇᴀʀɴ 𝟷 ᴍᴏɴᴛʜ ʏᴏᴜᴛᴜʙᴇ ᴘʀᴇᴍɪᴜᴍ</b>\n"
        "ʙʏ ʀᴇꜰᴇʀʀɪɴɢ ʏᴏᴜʀ ꜰʀɪᴇɴᴅs!\n\n"
        "📋 <b>ʜᴏᴡ ɪᴛ ᴡᴏʀᴋs:</b>\n\n"
        "1️⃣ ᴊᴏɪɴ ᴏᴜʀ ʀᴇϙᴜɪʀᴇᴅ ᴄʜᴀɴɴᴇʟs\n"
        "2️⃣ ɢᴇᴛ ʏᴏᴜʀ ᴜɴɪϙᴜᴇ ʀᴇꜰᴇʀʀᴀʟ ʟɪɴᴋ\n"
        f"3️⃣ ɪɴᴠɪᴛᴇ <b>{config.REQUIRED_REFERRALS} ꜰʀɪᴇɴᴅs</b> ᴛᴏ ᴊᴏɪɴ\n"
        "4️⃣ ᴄʟᴀɪᴍ ʏᴏᴜʀ ᴘʀᴇᴍɪᴜᴍ ʀᴇᴡᴀʀᴅ! 🚀\n\n"
        "👇 <b>ᴜsᴇ ᴛʜᴇ ᴍᴇɴᴜ ʙᴇʟᴏᴡ ᴛᴏ ɢᴇᴛ sᴛᴀʀᴛᴇᴅ!</b>"
    )
    
    await message.answer(
        welcome_text,
        reply_markup=UserKeyboards.main_menu(),
        parse_mode="HTML"
    )

@router.callback_query(F.data == "menu_home")
async def menu_home(callback: CallbackQuery):
    """Home menu"""
    await callback.message.edit_text(
        "🏠 <b>ʜᴏᴍᴇ</b>\n\n"
        "ᴡᴇʟᴄᴏᴍᴇ ʙᴀᴄᴋ! ᴄʜᴏᴏsᴇ ᴀɴ ᴏᴘᴛɪᴏɴ ʙᴇʟᴏᴡ:",
        reply_markup=UserKeyboards.main_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "check_membership")
async def check_membership(callback: CallbackQuery, bot: Bot):
    """Check if user joined required channels"""
    try:
        member1 = await bot.get_chat_member(config.CHANNEL_1_ID, callback.from_user.id)
        member2 = await bot.get_chat_member(config.CHANNEL_2_ID, callback.from_user.id)
        
        is_member1 = member1.status in ['member', 'administrator', 'creator']
        is_member2 = member2.status in ['member', 'administrator', 'creator']
        
        if is_member1 and is_member2:
            await callback.message.edit_text(
                "✅ <b>ᴍᴇᴍʙᴇʀsʜɪᴘ ᴠᴇʀɪꜰɪᴇᴅ!</b>\n\n"
                "🎉 ʏᴏᴜ ᴄᴀɴ ɴᴏᴡ ᴜsᴇ ᴀʟʟ ꜰᴇᴀᴛᴜʀᴇs!\n\n"
                "👇 ᴄʜᴏᴏsᴇ ᴀɴ ᴏᴘᴛɪᴏɴ:",
                reply_markup=UserKeyboards.main_menu(),
                parse_mode="HTML"
            )
        else:
            channels_needed = []
            if not is_member1:
                channels_needed.append(config.FORCE_JOIN_CHANNEL_1)
            if not is_member2:
                channels_needed.append(config.FORCE_JOIN_CHANNEL_2)
            
            await callback.message.edit_text(
                "⚠️ <b>ᴍᴇᴍʙᴇʀsʜɪᴘ ʀᴇϙᴜɪʀᴇᴅ!</b>\n\n"
                "ʏᴏᴜ ᴍᴜsᴛ ᴊᴏɪɴ ʙᴏᴛʜ ᴄʜᴀɴɴᴇʟs ᴛᴏ ᴜsᴇ ᴛʜɪs ʙᴏᴛ:\n\n"
                f"📢 {config.FORCE_JOIN_CHANNEL_1}\n"
                f"📢 {config.FORCE_JOIN_CHANNEL_2}\n\n"
                "ᴀꜰᴛᴇʀ ᴊᴏɪɴɪɴɢ, ᴄʟɪᴄᴋ 'ᴄʜᴇᴄᴋ ᴀɢᴀɪɴ'",
                reply_markup=UserKeyboards.force_join_channels(),
                parse_mode="HTML"
            )
    except Exception as e:
        await callback.answer("❌ ᴇʀʀᴏʀ ᴄʜᴇᴄᴋɪɴɢ ᴍᴇᴍʙᴇʀsʜɪᴘ", show_alert=True)
    
    await callback.answer()

@router.callback_query(F.data == "menu_invite")
async def menu_invite(callback: CallbackQuery, bot: Bot):
    """Invite friends menu"""
    user_id = callback.from_user.id
    bot_username = await Helpers.get_bot_username(bot)
    referral_link = Helpers.generate_referral_link(bot_username, user_id)
    
    progress = await ReferralService.get_referral_progress(user_id)
    
    invite_text = (
        "👥 <b>ɪɴᴠɪᴛᴇ ꜰʀɪᴇɴᴅs</b>\n\n"
        f"🔗 <b>ʏᴏᴜʀ ʀᴇꜰᴇʀʀᴀʟ ʟɪɴᴋ:</b>\n"
        f"<code>{referral_link}</code>\n\n"
        f"📊 <b>ʏᴏᴜʀ ᴘʀᴏɢʀᴇss:</b>\n"
        f"{progress['progress_bar']}\n\n"
        f"🎯 <b>{progress['remaining']} ᴍᴏʀᴇ ʀᴇꜰᴇʀʀᴀʟs ɴᴇᴇᴅᴇᴅ</b>\n\n"
        "💡 <b>ᴛɪᴘ:</b> sʜᴀʀᴇ ʏᴏᴜʀ ʟɪɴᴋ ᴡɪᴛʜ ꜰʀɪᴇɴᴅs!"
    )
    
    await callback.message.edit_text(
        invite_text,
        reply_markup=UserKeyboards.invite_friends(referral_link, progress['current']),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "menu_claim")
async def menu_claim(callback: CallbackQuery):
    """Claim reward menu"""
    user_id = callback.from_user.id
    progress = await ReferralService.get_referral_progress(user_id)
    
    if progress['current'] >= config.REQUIRED_REFERRALS:
        claim_text = (
            "🎁 <b>ᴄʟᴀɪᴍ ʏᴏᴜʀ ʀᴇᴡᴀʀᴅ</b>\n\n"
            "🎉 <b>ᴄᴏɴɢʀᴀᴛᴜʟᴀᴛɪᴏɴs!</b>\n"
            "ʏᴏᴜ'ᴠᴇ ᴇᴀʀɴᴇᴅ <b>1 ᴍᴏɴᴛʜ ʏᴏᴜᴛᴜʙᴇ ᴘʀᴇᴍɪᴜᴍ!</b>\n\n"
            "ᴄʟɪᴄᴋ ᴛʜᴇ ʙᴜᴛᴛᴏɴ ʙᴇʟᴏᴡ ᴛᴏ ᴄʟᴀɪᴍ:"
        )
    else:
        claim_text = (
            "🎁 <b>ᴄʟᴀɪᴍ ʀᴇᴡᴀʀᴅ</b>\n\n"
            f"❌ ʏᴏᴜ ɴᴇᴇᴅ <b>{config.REQUIRED_REFERRALS} ʀᴇꜰᴇʀʀᴀʟs</b> ᴛᴏ ᴄʟᴀɪᴍ\n"
            f"📊 ᴄᴜʀʀᴇɴᴛ: <b>{progress['current']}/{config.REQUIRED_REFERRALS}</b>\n\n"
            f"{progress['progress_bar']}\n\n"
            "💪 ᴋᴇᴇᴘ ɪɴᴠɪᴛɪɴɢ ꜰʀɪᴇɴᴅs!"
        )
    
    await callback.message.edit_text(
        claim_text,
        reply_markup=UserKeyboards.claim_reward(progress['current'] >= config.REQUIRED_REFERRALS),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "claim_reward")
async def claim_reward(callback: CallbackQuery, state: FSMContext):
    """Start claim reward process"""
    user_id = callback.from_user.id
    progress = await ReferralService.get_referral_progress(user_id)
    
    if progress['current'] < config.REQUIRED_REFERRALS:
        await callback.answer("❌ ʏᴏᴜ ᴅᴏɴ'ᴛ ʜᴀᴠᴇ ᴇɴᴏᴜɢʜ ʀᴇꜰᴇʀʀᴀʟs!", show_alert=True)
        return
    
    await state.set_state(UserStates.waiting_for_gmail)
    
    await callback.message.edit_text(
        "📧 <b>sᴜʙᴍɪᴛ ʏᴏᴜʀ ɢᴍᴀɪʟ</b>\n\n"
        "ᴘʟᴇᴀsᴇ sᴇɴᴅ ʏᴏᴜʀ <b>ɢᴍᴀɪʟ ᴀᴅᴅʀᴇss</b>\n"
        "ᴛᴏ ʀᴇᴄᴇɪᴠᴇ ʏᴏᴜʀ ʏᴏᴜᴛᴜʙᴇ ᴘʀᴇᴍɪᴜᴍ:\n\n"
        "📌 <b>ᴇxᴀᴍᴘʟᴇ:</b> yourname@gmail.com\n\n"
        "⚠️ <b>ᴏɴʟʏ @gmail.com ᴀᴅᴅʀᴇssᴇs ᴀᴄᴄᴇᴘᴛᴇᴅ!</b>",
        reply_markup=UserKeyboards.back_to_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@router.message(UserStates.waiting_for_gmail)
async def process_gmail(message: Message, state: FSMContext, bot: Bot):
    """Process Gmail submission"""
    gmail = message.text.strip()
    
    if not OrderService.validate_gmail(gmail):
        await message.answer(
            "❌ <b>ɪɴᴠᴀʟɪᴅ ɢᴍᴀɪʟ!</b>\n\n"
            "ᴘʟᴇᴀsᴇ sᴇɴᴅ ᴀ ᴠᴀʟɪᴅ <b>@gmail.com</b> ᴀᴅᴅʀᴇss\n"
            "ᴇxᴀᴍᴘʟᴇ: yourname@gmail.com",
            parse_mode="HTML"
        )
        return
    
    user_id = message.from_user.id
    
    # Create order
    success, msg, order_id = await OrderService.create_order(user_id, gmail)
    
    if success:
        await message.answer(
            "✅ <b>ᴏʀᴅᴇʀ sᴜʙᴍɪᴛᴛᴇᴅ sᴜᴄᴄᴇssꜰᴜʟʟʏ!</b>\n\n"
            f"📦 <b>ᴏʀᴅᴇʀ ɪᴅ:</b> #{order_id}\n"
            f"📧 <b>ɢᴍᴀɪʟ:</b> {gmail}\n"
            f"📊 <b>sᴛᴀᴛᴜs:</b> 🟡 ᴘᴇɴᴅɪɴɢ\n\n"
            "⏳ ᴡᴀɪᴛ ꜰᴏʀ ᴀᴅᴍɪɴ ᴀᴘᴘʀᴏᴠᴀʟ\n"
            "ʏᴏᴜ'ʟʟ ʀᴇᴄᴇɪᴠᴇ ʏᴏᴜʀ ɪɴᴠɪᴛᴇ ʟɪɴᴋ sᴏᴏɴ! 🚀\n\n"
            "ᴄʜᴇᴄᴋ sᴛᴀᴛᴜs ɪɴ: 📦 ᴍʏ ᴏʀᴅᴇʀs",
            reply_markup=UserKeyboards.back_to_menu(),
            parse_mode="HTML"
        )
        
        # Send notification to payout channel
        await NotificationService.notify_new_order(bot, user_id, order_id, gmail)
    else:
        await message.answer(
            f"❌ {msg}",
            reply_markup=UserKeyboards.back_to_menu(),
            parse_mode="HTML"
        )
    
    await state.clear()

@router.callback_query(F.data == "menu_orders")
async def menu_orders(callback: CallbackQuery):
    """My orders menu"""
    user_id = callback.from_user.id
    orders = await OrderCRUD.get_user_orders(user_id)
    
    if not orders:
        orders_text = (
            "📦 <b>ᴍʏ ᴏʀᴅᴇʀs</b>\n\n"
            "📭 ʏᴏᴜ ʜᴀᴠᴇ ɴᴏ ᴏʀᴅᴇʀs ʏᴇᴛ!\n\n"
            "🎁 ᴄᴏᴍᴘʟᴇᴛᴇ 5 ʀᴇꜰᴇʀʀᴀʟs ᴛᴏ ᴄʟᴀɪᴍ ʏᴏᴜʀ ʀᴇᴡᴀʀᴅ!"
        )
    else:
        orders_text = "📦 <b>ᴍʏ ᴏʀᴅᴇʀs</b>\n\n"
        for order in orders[:5]:
            status_emoji = {
                'pending': '🟡',
                'approved': '✅',
                'rejected': '❌'
            }.get(order['status'], '⚪')
            
            orders_text += (
                f"{status_emoji} <b>ᴏʀᴅᴇʀ #{order['id']}</b>\n"
                f"📧 {order['gmail']}\n"
                f"📅 {order['created_at'][:10]}\n"
                f"📊 {order['status'].title()}\n"
            )
            
            if order['status'] == 'approved' and order.get('invite_link'):
                orders_text += f"🔗 <code>{order['invite_link']}</code>\n"
            elif order['status'] == 'rejected' and order.get('rejection_reason'):
                orders_text += f"📝 {order['rejection_reason']}\n"
            
            orders_text += "\n"
    
    await callback.message.edit_text(
        orders_text,
        reply_markup=UserKeyboards.back_to_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "menu_stats")
async def menu_stats(callback: CallbackQuery):
    """My stats menu"""
    user_id = callback.from_user.id
    user = await UserCRUD.get_user(user_id)
    progress = await ReferralService.get_referral_progress(user_id)
    orders = await OrderCRUD.get_user_orders(user_id)
    
    stats_text = (
        "📊 <b>ᴍʏ sᴛᴀᴛs</b>\n\n"
        f"👤 <b>ᴜsᴇʀɴᴀᴍᴇ:</b> @{user.get('username', 'N/A')}\n"
        f"🆔 <b>ᴜsᴇʀ ɪᴅ:</b> <code>{user_id}</code>\n\n"
        "📈 <b>ʀᴇꜰᴇʀʀᴀʟ ᴘʀᴏɢʀᴇss:</b>\n"
        f"{progress['progress_bar']}\n\n"
        f"🎁 <b>ʀᴇᴡᴀʀᴅs ᴇᴀʀɴᴇᴅ:</b> {len([o for o in orders if o['status'] == 'approved'])}\n"
        f"📦 <b>ᴛᴏᴛᴀʟ ᴏʀᴅᴇʀs:</b> {len(orders)}\n"
        f"📅 <b>ᴊᴏɪɴᴇᴅ:</b> {user.get('join_date', 'N/A')[:10] if user.get('join_date') else 'N/A'}"
    )
    
    await callback.message.edit_text(
        stats_text,
        reply_markup=UserKeyboards.back_to_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "menu_how_to")
async def menu_how_to(callback: CallbackQuery):
    """How it works menu"""
    how_to_text = (
        "ℹ️ <b>ʜᴏᴡ ɪᴛ ᴡᴏʀᴋs</b>\n\n"
        "🎯 <b>ɢᴇᴛ ʏᴏᴜᴛᴜʙᴇ ᴘʀᴇᴍɪᴜᴍ ɪɴ 4 ᴇᴀsʏ sᴛᴇᴘs:</b>\n\n"
        "1️⃣ <b>ᴊᴏɪɴ ᴄʜᴀɴɴᴇʟs</b>\n"
        f"• {config.FORCE_JOIN_CHANNEL_1}\n"
        f"• {config.FORCE_JOIN_CHANNEL_2}\n\n"
        "2️⃣ <b>ɢᴇᴛ ʀᴇꜰᴇʀʀᴀʟ ʟɪɴᴋ</b>\n"
        "• ᴄʟɪᴄᴋ ᴏɴ 'ɪɴᴠɪᴛᴇ ꜰʀɪᴇɴᴅs'\n"
        "• ᴄᴏᴘʏ ʏᴏᴜʀ ᴜɴɪϙᴜᴇ ʟɪɴᴋ\n\n"
        f"3️⃣ <b>ɪɴᴠɪᴛᴇ {config.REQUIRED_REFERRALS} ꜰʀɪᴇɴᴅs</b>\n"
        "• sʜᴀʀᴇ ʏᴏᴜʀ ʀᴇꜰᴇʀʀᴀʟ ʟɪɴᴋ\n"
        "• ᴇᴀᴄʜ ꜰʀɪᴇɴᴅ ᴍᴜsᴛ ᴊᴏɪɴ ʙᴏᴛʜ ᴄʜᴀɴɴᴇʟs\n\n"
        "4️⃣ <b>ᴄʟᴀɪᴍ ʀᴇᴡᴀʀᴅ</b>\n"
        "• sᴜʙᴍɪᴛ ʏᴏᴜʀ ɢᴍᴀɪʟ\n"
        "• ɢᴇᴛ ʏᴏᴜᴛᴜʙᴇ ᴘʀᴇᴍɪᴜᴍ ɪɴᴠɪᴛᴇ ʟɪɴᴋ!\n\n"
        "⚠️ <b>ʀᴜʟᴇs:</b>\n"
        "• ɴᴏ ꜰᴀᴋᴇ ᴀᴄᴄᴏᴜɴᴛs\n"
        "• ɴᴏ sᴇʟꜰ-ʀᴇꜰᴇʀʀᴀʟs\n"
        "• ᴀʟʟ ꜰʀɪᴇɴᴅs ᴍᴜsᴛ ᴊᴏɪɴ ᴄʜᴀɴɴᴇʟs"
    )
    
    await callback.message.edit_text(
        how_to_text,
        reply_markup=UserKeyboards.back_to_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "menu_support")
async def menu_support(callback: CallbackQuery):
    """Support menu - Direct DM to @soldfunds"""
    support_text = (
        "📞 <b>sᴜᴘᴘᴏʀᴛ</b>\n\n"
        "💬 <b>ɴᴇᴇᴅ ʜᴇʟᴘ?</b>\n\n"
        "ғᴏʀ ᴀɴʏ ϙᴜᴇʀɪᴇs ᴏʀ ɪssᴜᴇs:\n"
        "ᴅɪʀᴇᴄᴛ ᴍᴇssᴀɢᴇ ᴏᴜʀ sᴜᴘᴘᴏʀᴛ:\n\n"
        "👤 <b>@soldfunds</b>\n\n"
        "ᴄʟɪᴄᴋ ᴛʜᴇ ʙᴜᴛᴛᴏɴ ʙᴇʟᴏᴡ 👇"
    )
    
    await callback.message.edit_text(
        support_text,
        reply_markup=UserKeyboards.support(),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "back_to_menu")
async def back_to_menu(callback: CallbackQuery):
    """Back to main menu"""
    await callback.message.edit_text(
        "🏠 <b>ᴍᴀɪɴ ᴍᴇɴᴜ</b>\n\n"
        "sᴇʟᴇᴄᴛ ᴀɴ ᴏᴘᴛɪᴏɴ:",
        reply_markup=UserKeyboards.main_menu(),
        parse_mode="HTML"
    )
    await callback.answer()