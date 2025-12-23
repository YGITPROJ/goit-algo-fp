#
#
#
import turtle

#
#
#


def draw_pythagoras_tree(t, branch_len, level):
    """
    Рекурсивна функція для малювання дерева.
    t - вказ
    branch_len - довжина
    level - рівень рекурсії
    """
    if level == 0:
        return

    # стовбур
    t.forward(branch_len)
    # направо для першої гілки
    t.right(45)
    # рекурсія
    draw_pythagoras_tree(t, branch_len * 0.7, level - 1)
    # наліво
    t.left(90)
    # рекурсія
    draw_pythagoras_tree(t, branch_len * 0.7, level - 1)
    # вихідне положення
    t.right(45)
    # Пназад по стовбуру)
    t.backward(branch_len)


def main():
    try:
        recursion_level = int(input("Введіть рівень рекурсії (рекомендовано 6-10): "))
    except ValueError:
        print("Будь ласка, введіть ціле число.")
        return

    window = turtle.Screen()
    window.bgcolor("white")
    window.title("Фрактал 'Дерево Піфагора'")

    t = turtle.Turtle()
    t.speed("fastest")
    t.color("brown")

    t.left(90)
    t.up()
    t.goto(0, -200)
    t.down()

    draw_pythagoras_tree(t, 100, recursion_level)

    print("Малювання завершено. Клікніть на вікно, щоб закрити.")
    window.exitonclick()


if __name__ == "__main__":
    main()
