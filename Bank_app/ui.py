import pygame


class InputBox:

    def __init__(self, x, y, w, h, placeholder=""):

        self.rect = pygame.Rect(x, y, w, h)

        self.text = ""

        self.placeholder = placeholder

        self.active = False

        self.font = pygame.font.SysFont("arial", 28)

    def handle_event(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN:

            self.active = self.rect.collidepoint(event.pos)

        if event.type == pygame.KEYDOWN and self.active:

            if event.key == pygame.K_BACKSPACE:

                self.text = self.text[:-1]

            else:

                self.text += event.unicode

    def draw(self, screen):

        border_color = (210, 210, 210)

        if self.active:
            border_color = (0, 120, 255)

        pygame.draw.rect(
            screen,
            (255, 255, 255),
            self.rect,
            border_radius=12
        )

        pygame.draw.rect(
            screen,
            border_color,
            self.rect,
            2,
            border_radius=12
        )

        if self.text == "":

            text_surface = self.font.render(
                self.placeholder,
                True,
                (150, 150, 150)
            )

        else:

            text_surface = self.font.render(
                self.text,
                True,
                (20, 20, 20)
            )

        screen.blit(
            text_surface,
            (self.rect.x + 15, self.rect.y + 12)
        )


class Button:

    def __init__(self, x, y, w, h, text):

        self.rect = pygame.Rect(x, y, w, h)

        self.text = text

        self.font = pygame.font.SysFont("arial", 28)

    def draw(self, screen):

        mouse_pos = pygame.mouse.get_pos()

        color = (0, 120, 255)

        if self.rect.collidepoint(mouse_pos):
            color = (20, 140, 255)

        pygame.draw.rect(
            screen,
            color,
            self.rect,
            border_radius=12
        )

        text_surface = self.font.render(
            self.text,
            True,
            (255, 255, 255)
        )

        text_rect = text_surface.get_rect(
            center=self.rect.center
        )

        screen.blit(text_surface, text_rect)

    def clicked(self, event):

        return (
            event.type == pygame.MOUSEBUTTONDOWN
            and
            self.rect.collidepoint(event.pos)
        )