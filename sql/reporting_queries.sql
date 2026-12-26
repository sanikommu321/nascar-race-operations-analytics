-- Dashboard query: driver consistency. The 10-race minimum prevents tiny
-- samples from producing misleading 100% top-five rates.
select
    d.driver_name,
    t.team_name,
    count(*) as races,
    round(avg(f.finish_position), 2) as average_finish,
    round(avg(case when f.finish_position <= 5 then 1.0 else 0.0 end), 4) as top_five_rate,
    round(avg(f.position_change), 2) as average_position_change,
    round(avg(f.laps_led), 2) as average_laps_led,
    round(avg(case when f.did_not_finish then 1.0 else 0.0 end), 4) as dnf_rate
from fact_race_results f
join dim_driver d on d.driver_key = f.driver_key
join dim_team t on t.team_key = f.team_key
group by d.driver_name, t.team_name
having count(*) >= 10
order by top_five_rate desc, average_finish asc;

-- Dashboard query: surface-level reliability review.
select
    tr.surface_code,
    round(avg(case when f.did_not_finish then 1.0 else 0.0 end), 4) as dnf_rate,
    round(avg(f.laps_completed), 2) as average_laps_completed,
    count(*) as driver_results
from fact_race_results f
join dim_track tr on tr.track_key = f.track_key
group by tr.surface_code
order by dnf_rate desc;

