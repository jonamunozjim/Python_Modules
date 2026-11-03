def ft_count_harvest_aux(current_day: int, days: int) -> None:
    if current_day > days:
        print("Harvest time!")
    else:
        print(f"Day {current_day}")
        ft_count_harvest_aux(current_day + 1, days)


def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    ft_count_harvest_aux(1, days)
