import pygame

from db import cursor

from ui import InputBox, Button

from auth import register, login

from transactions import transfer_money



def refresh_user(username):

    cursor.execute(
        "SELECT username, password, balance FROM users WHERE username=%s",
        (username,)
    )

    user = cursor.fetchone()

    return {
        "username": user[0],
        "password": user[1],
        "balance": user[2]
    }

pygame.init()

WIDTH = 1000
HEIGHT = 650

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Modern Bank")

clock = pygame.time.Clock()

TITLE_FONT = pygame.font.SysFont("arial", 46, bold=True)

TEXT_FONT = pygame.font.SysFont("arial", 28)

SMALL_FONT = pygame.font.SysFont("arial", 22)

BACKGROUND = (245, 247, 250)

CARD = (255, 255, 255)

TEXT = (20, 20, 20)

GRAY = (120, 120, 120)

BLUE = (0, 120, 255)

GREEN = (0, 180, 90)

RED = (220, 70, 70)


LOGIN_SCREEN = 0

ACCOUNT_SCREEN = 1

current_screen = LOGIN_SCREEN


username_input = InputBox(
    350,
    220,
    300,
    55,
    "Username"
)

password_input = InputBox(
    350,
    300,
    300,
    55,
    "Password"
)

receiver_input = InputBox(
    350,
    280,
    300,
    55,
    "Receiver username"
)

amount_input = InputBox(
    350,
    360,
    300,
    55,
    "Amount"
)

login_button = Button(
    350,
    390,
    300,
    55,
    "Login"
)

register_button = Button(
    350,
    470,
    300,
    55,
    "Register"
)

send_button = Button(
    350,
    460,
    300,
    55,
    "Send Money"
)

current_user = None

message = ""

message_color = GREEN

running = True

while running:

    screen.fill(BACKGROUND)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        
        if current_screen == LOGIN_SCREEN:

            username_input.handle_event(event)

            password_input.handle_event(event)

            if login_button.clicked(event):

                user = login(
                    username_input.text,
                    password_input.text
                )

                if user:

                    current_user = user

                    current_screen = ACCOUNT_SCREEN

                    message = "Login successful"

                    message_color = GREEN

                else:

                    message = "Invalid username or password"

                    message_color = RED

            if register_button.clicked(event):

                success = register(
                    username_input.text,
                    password_input.text
                )

                if success:

                    message = "Account created"

                    message_color = GREEN

                else:

                    message = "Username already exists"

                    message_color = RED

        
        elif current_screen == ACCOUNT_SCREEN:

            receiver_input.handle_event(event)

            amount_input.handle_event(event)

            if send_button.clicked(event):

                try:

                    amount = int(amount_input.text)

                    success, msg = transfer_money(
                        current_user["username"],
                        receiver_input.text,
                        amount
                    )

                    current_user = refresh_user(current_user["username"])

                    message = msg

                    if success:
                        message_color = GREEN

                    else:
                        message_color = RED

                except:

                    message = "Invalid amount"

                    message_color = RED

    
    if current_screen == LOGIN_SCREEN:

        pygame.draw.rect(
            screen,
            CARD,
            (250, 100, 500, 470),
            border_radius=20
        )

        title = TITLE_FONT.render(
            "Modern Bank",
            True,
            TEXT
        )

        screen.blit(title, (335, 140))

        subtitle = SMALL_FONT.render(
            "Secure banking desktop app",
            True,
            GRAY
        )

        screen.blit(subtitle, (380, 190))

        username_input.draw(screen)

        password_input.draw(screen)

        login_button.draw(screen)

        register_button.draw(screen)

    
    elif current_screen == ACCOUNT_SCREEN:

        pygame.draw.rect(
            screen,
            CARD,
            (0, 0, WIDTH, 90)
        )

        top_title = TITLE_FONT.render(
            "Dashboard",
            True,
            TEXT
        )

        screen.blit(top_title, (40, 20))

        
        pygame.draw.rect(
            screen,
            BLUE,
            (250, 120, 500, 120),
            border_radius=20
        )

        balance_title = SMALL_FONT.render(
            "Current Balance",
            True,
            (255, 255, 255)
        )

        screen.blit(balance_title, (300, 150))

        balance_text = TITLE_FONT.render(
            f"${current_user['balance']}",
            True,
            (255, 255, 255)
        )

        screen.blit(balance_text, (300, 185))

        
        pygame.draw.rect(
            screen,
            CARD,
            (250, 260, 500, 320),
            border_radius=20
        )

        transfer_title = TEXT_FONT.render(
            "Send Money",
            True,
            TEXT
        )

        screen.blit(transfer_title, (420, 300))

        receiver_input.draw(screen)

        amount_input.draw(screen)

        send_button.draw(screen)

    
    if message != "":

        msg_text = SMALL_FONT.render(
            message,
            True,
            message_color
        )

        screen.blit(msg_text, (380, 600))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()