import ffmpeg
import os

input_file = "save_videos/video.mp4"
output_dir = "cuts"
segment_time = 10

os.makedirs(output_dir, exist_ok=True)

(
    ffmpeg
    .input(input_file)
    .output(
        os.path.join(output_dir, "part_%03d.mp4"),
        f="segment",
        segment_time=segment_time,
        c="copy",
        reset_timestamps=1
    )
    .run()
)
