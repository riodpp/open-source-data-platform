import pandas as pd
import os
import glob

folder_path = 'data/archive'

csv_files = glob.glob(os.path.join(folder_path, '*videos.csv'))

keep_columns = [
    "video_id", "trending_date", "title", "channel_title",
    "category_id", "publish_time", "tags", "views", "likes",
    "dislikes", "comment_count", "thumbnail_link",
    "comments_disabled", "ratings_disabled", "video_error_or_removed"
]

all_data = []

for file in csv_files:
    region = os.path.basename(file).split('videos.csv')[0]
    df = pd.read_csv(file, encoding='Windows-1252', usecols=lambda c: c != 'description')
    # if "description" in df.columns:
    #     df = df.drop(columns=["description"])
    df["region"] = region
    # df = df[keep_columns + ["region"]]
    all_data.append(df)

final_df = pd.concat(all_data, ignore_index=True)
final_df.to_csv("data/unified_videos.csv", index=False)
