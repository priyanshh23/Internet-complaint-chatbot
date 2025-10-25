from extra import internet_speed_bot

bot = internet_speed_bot()

data = bot.get_internet_speed()
bot.tweet_at_provider(data)
# bot.tweet_at_provider()
