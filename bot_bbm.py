import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("BOT_TOKEN")

# Data BBM
bbm_data = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Halo! Kirim data BBM dengan format:\nBBM <nopol> <rupiah> <kilometer>")

async def handle_bbm(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        _, nopol, rupiah, km = update.message.text.split()
        rupiah = int(rupiah)
        km = int(km)

        if nopol not in bbm_data:
            bbm_data[nopol] = {"total_rupiah": 0, "riwayat": []}

        bbm_data[nopol]["total_rupiah"] += rupiah
        bbm_data[nopol]["riwayat"].append((rupiah, km))

        await update.message.reply_text(
            f"✅ Data BBM dicatat!\nMobil: {nopol}\nIsi: Rp{rupiah:,}\nKm: {km}\nTotal: Rp{bbm_data[nopol]['total_rupiah']:,}"
        )
    except:
        await update.message.reply_text("Format salah. Gunakan: BBM <nopol> <rupiah> <kilometer>")

async def rekap(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not bbm_data:
        await update.message.reply_text("Belum ada data BBM.")
        return

    teks = "📊 Rekap Pengisian BBM:\n"
    for nopol, data in bbm_data.items():
        teks += f"\n🚗 {nopol}: Rp{data['total_rupiah']:,}"
    await update.message.reply_text(teks)

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("rekap", rekap))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_bbm))

    print("✅ Bot berjalan...")
    app.run_polling()

if __name__ == "__main__":
    main()
