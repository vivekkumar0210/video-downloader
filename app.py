from flask import Flask, render_template, request, jsonify
import yt_dlp

app = Flask(__name__)

@app.route('/')
def home():
    # Yeh aapke templates/index.html file ko load karega
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download_video():
    data = request.get_json()
    video_url = data.get('url')

    if not video_url:
        return jsonify({'error': 'URL missing!'}), 400

    # yt-dlp ki settings taaki sirf best quality video ka direct MP4 URL mile
    ydl_opts = {
        'format': 'best',
        'quiet': True,
        'no_warnings': True,
        # Social media sites ke anti-bot blocking ko bypass karne ke liye generic user-agent
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Video ki information extract kar rahe hain bina use download kiye
            info = ydl.extract_info(video_url, download=False)
            
            # Direct downloadable URL nikalna
            download_url = info.get('url')
            
            if download_url:
                return jsonify({'download_url': download_url})
            else:
                return jsonify({'error': 'Direct link nahi mila!'}), 404

    except Exception as e:
        # Agar link private ho ya invalid ho
        print(f"Error occurred: {str(e)}")
        return jsonify({'error': 'Video fetch karne me dikkat aayi. Link check karein!'}), 500

if __name__ == '__main__':
    # Local server start karne ke liye (http://127.0.0.1:5000)
    app.run(debug=True)