def format_date(date):
    return date.strftime('%b %d, %Y %I:%M %p')

def format_money(amount):
    return f'₱{amount:,.2f}'