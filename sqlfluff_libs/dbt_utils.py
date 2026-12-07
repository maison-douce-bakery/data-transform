"""Stand-ins for the dbt_utils macros the models call, for sqlfluff only."""


def generate_surrogate_key(field_list):
    return "md5(concat(" + ", ".join(field_list) + "))"


def date_spine(datepart, start_date, end_date):
    return f"select generate_series({start_date}, {end_date}, '1 {datepart}') as date_{datepart}"
