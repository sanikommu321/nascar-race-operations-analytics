-- PostgreSQL/Snowflake-compatible conceptual warehouse model.
create table if not exists dim_driver (
    driver_key integer generated always as identity primary key,
    driver_id varchar(20) not null unique,
    driver_name varchar(100) not null
);

create table if not exists dim_team (
    team_key integer generated always as identity primary key,
    team_name varchar(100) not null unique
);

create table if not exists dim_track (
    track_key integer generated always as identity primary key,
    track_name varchar(150) not null unique,
    track_type varchar(50) not null
);

create table if not exists fact_race_results (
    race_result_key integer generated always as identity primary key,
    race_id varchar(20) not null,
    race_date date not null,
    driver_key integer not null references dim_driver(driver_key),
    team_key integer not null references dim_team(team_key),
    track_key integer not null references dim_track(track_key),
    starting_position integer not null,
    finish_position integer not null,
    points numeric(10,2) not null,
    pit_stop_count integer not null,
    avg_pit_stop_seconds numeric(10,2) not null,
    cautions_laps integer not null,
    scheduled_laps integer not null,
    position_change integer not null,
    caution_rate numeric(8,4) not null,
    operational_alert boolean not null,
    unique (race_id, driver_key)
);

