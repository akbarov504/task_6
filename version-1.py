import ffmpeg
import os
import time

input_file = "save_videos/video.mp4"
output_dir = "cuts"
segment_time = 10

os.makedirs(output_dir, exist_ok=True)

start_time = time.time()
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

end_time = time.time()
elapsed_time = end_time - start_time
print(f"Bajarilish vaqti: {elapsed_time:.2f} sekund")
