import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Default values for variables
monday_initial = [
    {"time": "02:00 - 04:30", "name": "History"},
    {"time": "04:30 - 06:30", "name": "Geography"},
]
tuesday_initial = [
    {"time": "03:00 - 06:30", "name": "Maths"},
]
wednesday_initial = [
    {"time": "04:30 - 06:30", "name": "English (sec A)"},
]
thursday_initial = [
    {"time": "02:00 - 04:30", "name": "PE"},
    {"time": "04:30 - 06:30", "name": "Logic"},
    {"time": "07:30 - 09:30", "name": "English (sec B & C)"},
]
friday_initial = [
    {"time": "04:30 - 06:30", "name": "Physics"},
    {"time": "07:30 - 09:30", "name": "More Physics"},
]
# initial setup
monday = monday_initial
tuesday = tuesday_initial
wednesday = wednesday_initial
thursday = thursday_initial
friday = friday_initial

# Variable dictionary
config = {
    "monday": monday,
    "tuesday": tuesday,
    "wednesday": wednesday,
    "thursday": thursday,
    "friday": friday,
}


def main() -> None:
    logger.info("Script started.")
    print(schedule_maker(monday))
    print(schedule_maker(wednesday))
    schedule_updater(monday, wednesday, "History", "03:00 - 04:30", "reschedule")
    print(schedule_maker(monday))
    print(schedule_maker(wednesday_initial))


def schedule_maker(date: dict) -> list:
    schedule_table = []
    for course in date:
        schedule_table.append([course["time"], course["name"]])

    # schedule_table.sort(key=lambda x: x["time"])
    return schedule_table


def date_corrector(name: str):
    return config[name]


def schedule_updater(
    initial_date: str,
    final_date: str,
    course_name: str,
    new_time: str,
    update_type: str,
):

    initial_date, final_date = date_corrector(initial_date), date_corrector(final_date)

    course = next(
        (course for course in initial_date if course["name"] == course_name), None
    )

    initial_date.remove(course)
    if update_type == "reschedule":
        course["time"] = new_time
        final_date.append(course)


if __name__ == "__main__":
    main()
