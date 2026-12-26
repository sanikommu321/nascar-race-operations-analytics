-- Dashboard query: driver performance and operational efficiency.
select
    d.driver_name,
    t.team_name,
    count(*) as races,
    sum(f.points) as total_points,
    round(avg(f.finish_position), 2) as average_finish,
    round(avg(case when f.finish_position <= 5 then 1.0 else 0.0 end), 4) as top_five_rate,
    round(avg(f.avg_pit_stop_seconds), 2) as average_pit_stop_seconds,
    sum(case when f.operational_alert then 1 else 0 end) as operational_alerts
from fact_race_results f
join dim_driver d on d.driver_key = f.driver_key
join dim_team t on t.team_key = f.team_key
group by d.driver_name, t.team_name
order by total_points desc, average_finish asc;

-- Dashboard query: track-level operational review.
select
    tr.track_name,
    tr.track_type,
    round(avg(f.avg_pit_stop_seconds), 2) as average_pit_stop_seconds,
    round(avg(f.caution_rate), 4) as average_caution_rate,
    count(*) as driver_results
from fact_race_results f
join dim_track tr on tr.track_key = f.track_key
group by tr.track_name, tr.track_type
order by average_pit_stop_seconds desc;

