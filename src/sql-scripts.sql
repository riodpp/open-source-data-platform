create table videos_cleaned
PRIMARY KEY (video_id,trending_date)
partition by (trending_date)
DISTRIBUTED BY HASH (video_id)
order by (region_id, category_id)
as 
SELECT
    video_id,
    STR_TO_DATE(trending_date, '%y.%m.%d'),
    region as region_id,
    concat(region,category_id) as category_id,
    title,
    channel_title,
    publish_time,
    date(publish_time) as publish_date,
    views,
    likes,
    dislikes,
    comment_count
from videos;

CREATE TABLE aggregate_tbl (
    trending_date VARCHAR(20) NOT NULL COMMENT "date of trending event",
    category VARCHAR(50) COMMENT "category",
    region VARCHAR(2) COMMENT "city_code of user",
    total_views BIGINT SUM DEFAULT "0" COMMENT "total video views",
    total_likes BIGINT SUM DEFAULT "0" COMMENT "total video likes",
    total_dislikes BIGINT SUM DEFAULT "0" COMMENT "total video dislikes",
    total_comments BIGINT SUM DEFAULT "0" COMMENT "total video comments"
)
AGGREGATE KEY(trending_date, category, region)
DISTRIBUTED BY HASH(region);

insert into aggregate_tbl
SELECT
    trending_date,
    category_title,
    region_id,
    views,
    likes,
    dislikes,
    comment_count
FROM videos_cleaned v
left JOIN categories c
    ON v.category_id = c.id;